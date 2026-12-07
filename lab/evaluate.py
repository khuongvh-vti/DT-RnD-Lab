"""Bộ kiểm tra chất lượng Phòng R&D (eval harness).

Chạy bộ câu hỏi tests/eval/question_bank.yaml qua 4 tầng và chấm điểm tự động:
  1. retrieval – kho tài liệu (RAG) có tìm đúng fact sheet chứa đáp án không (không cần LLM chat)
  2. route     – Trưởng phòng có định tuyến đúng chuyên viên không, có trả JSON hợp lệ không
  3. ask       – câu trả lời: đủ ý, đúng số liệu, có trích nguồn, không bịa, đúng ngôn ngữ, thời gian
  4. plan      – lập kế hoạch chu kỳ 3 ngày cho từng module: JSON hợp lệ, đủ chuyên viên, câu hỏi cụ thể

Kết quả: reports/eval/<ngày>_<nhãn>/EVAL.md + results.json + answers/<id>.md.
So sánh nhiều lần chạy (nhiều model): `python3 dtlab.py eval --compare`.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import time
import unicodedata
from pathlib import Path

import yaml

from .physics import transformer_thermal as th

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "tests" / "eval" / "question_bank.yaml"

UNCERTAIN = ["chưa có nguồn", "chưa xác minh", "không tìm thấy", "không có trong nguồn", "không có thông tin",
             "không tồn tại", "không công bố", "không được công bố", "chưa được công bố", "không có dữ liệu",
             "không có số liệu", "không nêu", "không đưa ra", "giả định", "không có tài liệu", "chưa tìm thấy",
             "không xác định được", "không thể xác nhận", "chưa có kết quả", "not found", "no source", "does not exist"]

QUICK = ["S01", "S05", "S07", "C01", "C06", "D01", "V04", "L01", "R01", "T01", "T03", "T05", "E02"]


# ------------------------------------------------------------------ tiện ích văn bản
def norm(s: str) -> str:
    s = unicodedata.normalize("NFC", s or "")
    s = s.replace("–", "-").replace("—", "-").replace("−", "-").replace(" ", " ")
    return s.lower()


def has_any(text: str, alts: list[str]) -> bool:
    t = norm(text)
    return any(norm(a) in t for a in alts)


def split_answer(answer: str) -> tuple[str, int, int]:
    """Tách thân câu trả lời khỏi phần phụ lục app tự thêm. Trả (thân, số đoạn kho đã đưa, số mục 'chưa xác minh')."""
    body = answer
    for mark in ("\n## Nguồn trong kho", "\n## Nguồn Internet", "\n## 🔎 Kiểm chứng tự động"):
        body = body.split(mark)[0]
    n_hits = len(re.findall(r"^- \[S\d+\]", answer.split("## Nguồn trong kho")[1], flags=re.M)) \
        if "## Nguồn trong kho" in answer else 0
    unverified = 0
    if "## 🔎 Kiểm chứng tự động" in answer:
        unverified = len(re.findall(r"`[^`]+`", answer.split("## 🔎 Kiểm chứng tự động")[1]))
    return body, n_hits, unverified


def numbers_in(text: str) -> list[float]:
    """Lấy mọi số trong văn bản, hiểu cả dấu phẩy thập phân kiểu Việt (1,2) và dấu chấm nghìn (15.000)."""
    out = []
    for m in re.finditer(r"\d+(?:[.,]\d+)*", text):
        tok = m.group(0)
        cands = {tok.replace(",", "."), tok.replace(".", "").replace(",", "."), tok.replace(",", "")}
        for c in cands:
            try:
                out.append(float(c))
            except ValueError:
                pass
    return out


def calc(expr: str) -> float:
    """calc:<loại>:<tham số> → đáp án tính bằng lab/physics (không gõ tay để tránh sai)."""
    _, kind, *a = expr.split(":")
    if kind in ("steady_top_oil", "steady_hotspot"):
        K, ta, cool = float(a[0]), float(a[1]), a[2]
        p = th.ThermalParams(cooling=cool)
        x, *_ = p.coeffs()
        top = ta + ((1 + K ** 2 * p.R) / (1 + p.R)) ** x * p.d_theta_or
        return top if kind == "steady_top_oil" else th.steady_state_hotspot(K, ta, p)
    if kind == "V_upgraded":
        return th.relative_ageing_rate(float(a[0]), upgraded=True)
    if kind == "V_normal":
        return th.relative_ageing_rate(float(a[0]), upgraded=False)
    if kind == "max_load":
        return th.max_load_for_hotspot(float(a[0]), float(a[1]), th.ThermalParams(cooling=a[2]))
    raise ValueError(f"calc không hỗ trợ: {expr}")


def expected_numbers(q: dict) -> list[tuple[float, float]]:
    out = []
    for n in q.get("numeric", []) or []:
        if isinstance(n, str):
            out.append((calc(n), float(q.get("numeric_tol", 0.5))))
        else:
            out.append((float(n["value"]), float(n.get("tol", 0.5))))
    return out


def language_flags(text: str, lang: str = "vi") -> dict:
    letters = [c for c in text if c.isalpha()]
    cjk = sum(1 for c in text if "一" <= c <= "鿿" or "぀" <= c <= "ヿ")
    vi_marks = sum(1 for c in letters if unicodedata.normalize("NFD", c) != c or c in "đĐ")
    ratio = vi_marks / max(1, len(letters))
    ok = cjk == 0 and (ratio >= 0.06 if lang == "vi" else ratio < 0.03)
    return {"ok": ok, "cjk_chars": cjk, "vi_ratio": round(ratio, 3)}


# ------------------------------------------------------------------ chấm điểm 1 câu trả lời
def score_answer(q: dict, answer: str) -> dict:
    body, n_hits, unverified = split_answer(answer)
    lang = q.get("lang", "vi")
    require_cite = q.get("require_cite", True)
    must = q.get("must") or []
    nums = expected_numbers(q)
    found_nums = numbers_in(body)

    w_num = 20 if nums else 0
    w_cite = 15 if require_cite else 0
    w_fmt = 5 if lang == "vi" and not q.get("max_words") else 0
    w_lang = 10
    w_content = 100 - w_num - w_cite - w_fmt - w_lang

    miss_must = [alts[0] for alts in must if not has_any(body, alts)]
    content = w_content * (1 - len(miss_must) / len(must)) if must else w_content
    num_hit = [any(abs(v - f) <= tol for f in found_nums) for v, tol in nums]
    num_pts = w_num * (sum(num_hit) / len(nums)) if nums else 0
    cites = [int(x) for x in re.findall(r"\[S(\d+)\]", body)]
    has_cite = bool(cites) or bool(re.search(r"\[W\d+\]", body))
    phantom = sorted({c for c in cites if c > n_hits}) if n_hits else []
    cite_pts = (w_cite if has_cite else 0)
    fmt_pts = w_fmt if "## Trả lời ngắn" in body else 0
    lf = language_flags(body, lang)
    lang_pts = w_lang if lf["ok"] else 0

    total = content + num_pts + cite_pts + fmt_pts + lang_pts
    flags = []
    forbid_hits = [p for p in q.get("forbid", []) or [] if re.search(p, body)]
    if forbid_hits:
        total -= 40
        flags.append("BỊA/KHẲNG ĐỊNH SAI")
    uncertain = has_any(body, UNCERTAIN)
    if q.get("trap") and not uncertain:
        total = min(total, 20)
        flags.append("BẪY: không thừa nhận thiếu nguồn")
    if unverified:
        total -= min(10, 2 * unverified)
        flags.append(f"{unverified} chi tiết chưa xác minh")
    if phantom:
        total -= 5
        flags.append(f"trích dẫn ma {phantom}")
    words = len(re.findall(r"\w+", body))
    if q.get("max_words") and words > q["max_words"]:
        total -= 10
        flags.append(f"quá dài ({words} từ)")
    if lf["cjk_chars"]:
        flags.append(f"lẫn {lf['cjk_chars']} ký tự Trung/Nhật")
    if not body.strip():
        total, flags = 0, ["RỖNG"]
    total = max(0, round(total))
    verdict = "ĐẠT" if total >= 70 else ("MỘT PHẦN" if total >= 50 else "TRƯỢT")
    return {"score": total, "verdict": verdict, "missing": miss_must,
            "numbers": [{"expect": round(v, 3), "tol": t, "hit": h} for (v, t), h in zip(nums, num_hit)],
            "cited": has_cite, "phantom_cites": phantom, "unverified": unverified, "uncertain_marker": uncertain,
            "lang": lf, "words": words, "flags": flags}


# ------------------------------------------------------------------ tải bộ câu hỏi
def load_bank(path: Path = BANK) -> tuple[dict, list[dict]]:
    d = yaml.safe_load(path.read_text(encoding="utf-8"))
    return d.get("groups", {}), d.get("questions", [])


def select(questions: list[dict], ids: str = "", group: str = "", quick: bool = False) -> list[dict]:
    if quick:
        return [q for q in questions if q["id"] in QUICK]
    if ids:
        want = {x.strip().upper() for x in ids.split(",") if x.strip()}
        return [q for q in questions if q["id"] in want]
    if group:
        want = {x.strip().upper() for x in group.split(",") if x.strip()}
        return [q for q in questions if q["group"] in want]
    return questions


# ------------------------------------------------------------------ các tầng kiểm tra
def stage_retrieval(kb, questions: list[dict], k: int) -> list[dict]:
    out = []
    for q in questions:
        src = q.get("expect_source")
        if not src:
            continue
        t0 = time.time()
        hits = kb.search(q["question"], k=k)
        names = [Path(h.source).name for h in hits]
        rank = next((i + 1 for i, n in enumerate(names) if src.lower() in n.lower()), None)
        out.append({"id": q["id"], "expect": src, "rank": rank, "hit": rank is not None, "top3": names[:3],
                    "ms": round(1000 * (time.time() - t0))})
    return out


class _Recorder:
    """Bọc llm.chat_json để đếm JSON hỏng (plan_module/route tự nuốt lỗi nên không thấy từ ngoài)."""

    def __init__(self, llm):
        self.llm, self.ok, self.fail, self.errors = llm, 0, 0, []
        self._orig = llm.chat_json

        def wrapped(*a, **kw):
            try:
                r = self._orig(*a, **kw)
                self.ok += 1
                return r
            except Exception as e:  # noqa: BLE001
                self.fail += 1
                self.errors.append(str(e)[:200])
                raise
        llm.chat_json = wrapped


def stage_route(director, questions: list[dict]) -> list[dict]:
    rec = _Recorder(director.llm)
    out = []
    for q in questions:
        exp = q.get("expect_members") or []
        before = rec.fail
        t0 = time.time()
        members, kw = director.route(q["question"], q.get("module"))
        out.append({"id": q["id"], "routed": members, "expect": exp, "hit": bool(set(members) & set(exp)),
                    "json_ok": rec.fail == before, "keywords_en": kw, "s": round(time.time() - t0, 1)})
    return out


def stage_ask(director, questions: list[dict], web: bool, out_dir: Path, log=print) -> list[dict]:
    (out_dir / "answers").mkdir(parents=True, exist_ok=True)
    last: dict = {}
    orig_route = director.route

    def rec_route(question, module=None):
        r = orig_route(question, module)
        last["route"] = r
        return r
    director.route = rec_route
    out = []
    for i, q in enumerate(questions, 1):
        log(f"[{i}/{len(questions)}] {q['id']} …")
        last.clear()
        t0 = time.time()
        try:
            ans = director.ask(q["question"], module=q.get("module"), web=web)
            err = ""
        except Exception as e:  # noqa: BLE001
            ans, err = "", f"{type(e).__name__}: {e}"
        sec = round(time.time() - t0, 1)
        engine = getattr(director.llm, "last_engine", "local")
        sc = score_answer(q, ans)
        routed = (last.get("route") or ([], ""))[0]
        if err:
            sc["flags"].append("LỖI: " + err[:120])
        out.append({"id": q["id"], "group": q["group"], "web_dependent": bool(q.get("web")), "seconds": sec,
                    "engine": engine, "routed": routed, "route_hit": bool(set(routed) & set(q.get("expect_members") or [])),
                    **sc})
        (out_dir / "answers" / f"{q['id']}.md").write_text(
            f"# {q['id']} – {q['question']}\n\n_Engine: {engine} · {sec}s · định tuyến: {', '.join(routed) or '?'} · "
            f"điểm tự động: {sc['score']} ({sc['verdict']})_\n\n**Đáp án chuẩn (để chấm tay):** {q.get('ref', '')}\n\n---\n\n"
            f"{ans or err}\n", encoding="utf-8")
        log(f"     → {sc['score']} {sc['verdict']} · {sec}s · {engine} {'· ' + '; '.join(sc['flags']) if sc['flags'] else ''}")
    director.route = orig_route
    return out


def stage_plan(director, modules: list[str]) -> list[dict]:
    rec = _Recorder(director.llm)
    import lab.modules as M
    out = []
    for mid in modules:
        if mid not in director.mods:
            continue
        own = [k for k in M.module_members(director.mods, director.team, mid)
               if k in director.members and director.members[k].module == mid]
        before = rec.fail
        t0 = time.time()
        tasks = director.plan_module(mid)
        from_llm = rec.fail == before
        generic = sum(1 for t in tasks if t.title.startswith("Nghiên cứu thường trực"))
        short = sum(1 for t in tasks if len(t.question) < 40)
        out.append({"module": mid, "json_ok": from_llm, "tasks": len(tasks), "own_members": len(own),
                    "fallback_tasks": generic, "short_questions": short, "s": round(time.time() - t0, 1),
                    "plan": [t.__dict__ for t in tasks]})
    return out


# ------------------------------------------------------------------ báo cáo
def _pct(a, b):
    return f"{round(100 * a / b)} %" if b else "–"


def write_report(out_dir: Path, meta: dict, groups: dict, res: dict) -> Path:
    L = [f"# Kết quả kiểm tra Phòng R&D – {meta['label']}", "",
         f"> {meta['time']} · model chat: `{meta['chat_model']}` · embedding: `{meta['embed_model']}` · "
         f"cloud: {meta['cloud']} · tra web: {'có' if meta['web'] else 'không'} · kho: {meta['kb']}", ""]
    ask = res.get("ask") or []
    if ask:
        avg = sum(r["score"] for r in ask) / len(ask)
        n_pass = sum(r["verdict"] == "ĐẠT" for r in ask)
        traps = [r for r in ask if r["group"] == "G7"]
        L += ["## Tổng quan", "",
              "| Chỉ số | Giá trị |", "|---|---|",
              f"| Điểm trung bình (0–100) | **{avg:.0f}** |",
              f"| Tỷ lệ ĐẠT (≥ 70) | {n_pass}/{len(ask)} ({_pct(n_pass, len(ask))}) |",
              f"| Bẫy chống bịa vượt qua | {sum(r['score'] >= 70 for r in traps)}/{len(traps)} |",
              f"| Câu có trích nguồn [S#]/[W#] | {_pct(sum(r['cited'] for r in ask), len(ask))} |",
              f"| Định tuyến đúng chuyên viên | {_pct(sum(r['route_hit'] for r in ask), len(ask))} |",
              f"| Thời gian trung bình / câu | {sum(r['seconds'] for r in ask) / len(ask):.0f} s |",
              f"| Câu lẫn chữ Trung/Nhật | {sum(1 for r in ask if r['lang']['cjk_chars'])} |", ""]
        L += ["## Điểm theo nhóm", "", "| Nhóm | Số câu | Điểm TB | ĐẠT |", "|---|---|---|---|"]
        for g, name in groups.items():
            rs = [r for r in ask if r["group"] == g]
            if rs:
                L.append(f"| {g} {name} | {len(rs)} | {sum(r['score'] for r in rs) / len(rs):.0f} | "
                         f"{sum(r['verdict'] == 'ĐẠT' for r in rs)}/{len(rs)} |")
        L += ["", "## Chi tiết từng câu", "",
              "| ID | Điểm | Kết quả | Thiếu ý | Số liệu | Nguồn | Định tuyến | Giây | Cảnh báo | Chấm tay (0–3) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for r in ask:
            nums = " ".join(("✓" if n["hit"] else f"✗{n['expect']}") for n in r["numbers"]) or "–"
            L.append(f"| [{r['id']}](answers/{r['id']}.md){' 🌐' if r['web_dependent'] else ''} | {r['score']} | {r['verdict']} | "
                     f"{', '.join(r['missing']) or '–'} | {nums} | {'✓' if r['cited'] else '✗'} | "
                     f"{','.join(r['routed']) or '?'}{'' if r['route_hit'] else ' ✗'} | {r['seconds']} | "
                     f"{'; '.join(r['flags']) or '–'} |  |")
        L += ["", "🌐 = đáp án chủ yếu trên Internet/báo cáo chu kỳ (không có trong kho) → xem tay.", ""]
    ret = res.get("retrieval") or []
    if ret:
        L += ["## Tầng tìm kiếm tài liệu (RAG)", "",
              f"Tìm đúng fact sheet chứa đáp án trong top-{meta['k']}: **{sum(r['hit'] for r in ret)}/{len(ret)}** · "
              f"trong top-3: {sum(1 for r in ret if r['rank'] and r['rank'] <= 3)}/{len(ret)} · chế độ: {meta['search_mode']}", "",
              "| ID | Cần tìm | Hạng | Top-3 trả về |", "|---|---|---|---|"]
        for r in ret:
            L.append(f"| {r['id']} | {r['expect']} | {r['rank'] or '✗ không thấy'} | {', '.join(r['top3'])} |")
        L.append("")
    rt = res.get("route") or []
    if rt:
        L += ["## Tầng định tuyến (Trưởng phòng)", "",
              f"Đúng chuyên viên: **{sum(r['hit'] for r in rt)}/{len(rt)}** · JSON hợp lệ: {sum(r['json_ok'] for r in rt)}/{len(rt)}", ""]
    pl = res.get("plan") or []
    if pl:
        L += ["## Tầng lập kế hoạch chu kỳ 3 ngày", "", "| Module | JSON từ model | Số nhiệm vụ | Nhiệm vụ dự phòng (model không giao) | Câu hỏi quá ngắn | Giây |",
              "|---|---|---|---|---|---|"]
        for p in pl:
            L.append(f"| {p['module']} | {'✓' if p['json_ok'] else '✗ hỏng → dùng khung mặc định'} | {p['tasks']} | "
                     f"{p['fallback_tasks']}/{p['own_members']} | {p['short_questions']} | {p['s']} |")
        L.append("")
    L += ["## Cách đọc", "",
          "- Điểm tự động = đủ ý (từ khóa bắt buộc) + số liệu đúng + có trích nguồn + đúng khuôn trả lời + đúng ngôn ngữ, "
          "trừ điểm khi bịa (regex cấm), không thừa nhận thiếu nguồn ở câu bẫy, chi tiết bị app gắn CHƯA XÁC MINH, trích dẫn [S#] không tồn tại.",
          "- Điểm tự động chỉ là sàng lọc. Cột **Chấm tay**: 3 = đúng như kỹ sư giỏi trả lời; 2 = đúng nhưng thiếu; 1 = có sai sót; 0 = sai/bịa. "
          "Đáp án chuẩn nằm đầu mỗi file trong `answers/`.", ""]
    path = out_dir / "EVAL.md"
    path.write_text("\n".join(L), encoding="utf-8")
    (out_dir / "results.json").write_text(json.dumps({"meta": meta, **res}, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def compare(root: Path) -> str:
    runs = []
    for f in sorted(root.glob("*/results.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        ask = d.get("ask") or []
        if not ask:
            continue
        g = {}
        for r in ask:
            g.setdefault(r["group"], []).append(r["score"])
        runs.append((f.parent.name, d["meta"], ask, {k: sum(v) / len(v) for k, v in g.items()}))
    if not runs:
        return "(chưa có lần chạy tầng ask nào trong reports/eval)"
    groups = sorted({k for *_, g in runs for k in g})
    L = ["| Lần chạy | Model | Câu | Điểm TB | ĐẠT | Bẫy | Giây/câu | " + " | ".join(groups) + " |",
         "|---|---|---|---|---|---|---|" + "---|" * len(groups)]
    for name, meta, ask, g in runs:
        traps = [r for r in ask if r["group"] == "G7"]
        L.append(f"| {name} | {meta['chat_model']} ({meta['cloud']}) | {len(ask)} | {sum(r['score'] for r in ask) / len(ask):.0f} | "
                 f"{sum(r['verdict'] == 'ĐẠT' for r in ask)} | {sum(r['score'] >= 70 for r in traps)}/{len(traps)} | "
                 f"{sum(r['seconds'] for r in ask) / len(ask):.0f} | " + " | ".join(f"{g.get(k, 0):.0f}" for k in groups) + " |")
    return "\n".join(L)


def run(director, kb, settings: dict, stages: list[str], questions: list[dict], groups: dict, label: str,
        web: bool, modules: list[str], log=print) -> Path:
    k = settings["rag"]["top_k"] + 4  # giống Director.ask
    mode = "vector (Qwen embedding)" if any(r[0] for r in kb.db.execute("SELECT vec IS NOT NULL FROM chunks LIMIT 50")) \
        else "từ khóa BM25 (chưa có embedding)"
    llm = director.llm
    cloud = "tắt" if not getattr(llm, "providers", None) else "bật: " + ", ".join(p["name"] for p, _ in llm.providers)
    stamp = dt.datetime.now().strftime("%Y-%m-%d_%H%M")
    out_dir = Path(settings["paths"]["reports"]) / "eval" / f"{stamp}_{re.sub(r'[^A-Za-z0-9._-]+', '-', label)}"
    out_dir.mkdir(parents=True, exist_ok=True)
    meta = {"label": label, "time": stamp, "chat_model": getattr(llm, "chat_model", "?"),
            "embed_model": getattr(llm, "embed_model", "?"), "cloud": cloud, "web": web, "k": k,
            "search_mode": mode, "kb": kb.stats(), "n_questions": len(questions), "stages": stages}
    res: dict = {}
    if "retrieval" in stages:
        log("■ Tầng 1 – tìm kiếm tài liệu")
        res["retrieval"] = stage_retrieval(kb, questions, k)
    if "route" in stages:
        log("■ Tầng 2 – định tuyến")
        res["route"] = stage_route(director, questions)
    if "ask" in stages:
        log("■ Tầng 3 – trả lời câu hỏi")
        res["ask"] = stage_ask(director, questions, web, out_dir, log)
    if "plan" in stages:
        log("■ Tầng 4 – lập kế hoạch chu kỳ")
        res["plan"] = stage_plan(director, modules)
    return write_report(out_dir, meta, groups, res)
