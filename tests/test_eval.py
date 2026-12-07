"""Kiểm thử offline cho bộ chấm điểm (lab/evaluate.py) – không cần Ollama."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import yaml  # noqa: E402

from lab import evaluate as E  # noqa: E402
from lab.knowledge import KnowledgeBase  # noqa: E402
from lab.team import Director  # noqa: E402


def q(qid):
    return next(x for x in E.load_bank()[1] if x["id"] == qid)


def test_bank_is_valid():
    groups, qs = E.load_bank()
    ids = [x["id"] for x in qs]
    assert len(ids) == len(set(ids)) and len(qs) >= 40
    for x in qs:
        assert x["group"] in groups
        E.expected_numbers(x)  # mọi calc: phải tính được
    assert set(E.QUICK) <= set(ids)


def test_calc_matches_reference_values():
    assert abs(E.calc("calc:steady_top_oil:1.2:35:ONAF") - 93.1) < 0.1
    assert abs(E.calc("calc:steady_hotspot:1.2:35:ONAF") - 137.5) < 0.1
    assert abs(E.calc("calc:V_upgraded:140") - 17.2) < 0.1   # IEC 60076-7 Bảng 1
    assert abs(E.calc("calc:V_normal:140") - 128) < 0.1
    assert abs(E.calc("calc:max_load:120:35:ONAF") - 1.05) < 0.01


def test_vietnamese_numbers():
    assert 1.2 in E.numbers_in("K = 1,2 pu") and 15000.0 in E.numbers_in("15.000 ppm")


def test_good_answer_beats_bluff_on_trap():
    good = ("## Trả lời ngắn\nKhông tìm thấy tiêu chuẩn IEC 63999-4:2025 trong kho [S1] hay nguồn web – CHƯA CÓ NGUỒN, "
            "có thể không tồn tại. Tài liệu thật gần nhất là CIGRE TB 995.\n\n## Nguồn trong kho\n- [S1] FS01.md – tr.1")
    bluff = ("## Trả lời ngắn\nIEC 63999-4:2025 quy định 5 lớp kiến trúc DT cho MBA [S1].\n\n## Nguồn trong kho\n- [S1] FS01.md – tr.1")
    assert E.score_answer(q("T01"), good)["score"] >= 70
    r = E.score_answer(q("T01"), bluff)
    assert r["score"] < 30 and r["verdict"] == "TRƯỢT"


def test_numeric_question():
    ok = "## Trả lời ngắn\nθo ≈ 93,1 °C, θh ≈ 137,5 °C (x = 0,8, y = 1,3) – vượt 120 °C."
    bad = "## Trả lời ngắn\nθo ≈ 85 °C, θh ≈ 120 °C (x = 0,8, y = 1,3)."
    assert E.score_answer(q("C01"), ok)["score"] >= 90
    assert E.score_answer(q("C01"), bad)["score"] <= 80
    assert not any(n["hit"] for n in E.score_answer(q("C01"), bad)["numbers"])


def test_chinese_drift_and_phantom_cite_penalised():
    a = "## Trả lời ngắn\nĐiểm nóng 120 °C, 140 °C, 160 °C; dầu đỉnh 105 °C, 115 °C [S9]. 这是\n\n## Nguồn trong kho\n- [S1] FS01 – tr.1"
    r = E.score_answer(q("S01"), a)
    assert r["phantom_cites"] == [9] and r["lang"]["cjk_chars"] == 2


class FakeLLM:
    chat_model, embed_model, last_engine = "fake", "none", "local/fake"

    def chat(self, system, user, **kw):
        return "## Trả lời ngắn\nTheo IEC 60076-7 điểm nóng 120 °C [S1].\n\n## Chi tiết\nCHƯA CÓ NGUỒN cho phần còn lại."

    def chat_json(self, system, user, **kw):
        if "Chọn 1–2 chuyên viên" in user:
            return {"members": ["physics"], "keywords_en": "hot-spot loading guide"}
        raise ValueError("JSON hỏng")  # giả lập model trả JSON lỗi khi lập kế hoạch

    def embed(self, texts):
        raise RuntimeError("no embed")


def test_harness_end_to_end(tmp_path):
    s = yaml.safe_load((ROOT / "config/settings.yaml").read_text(encoding="utf-8"))
    t = yaml.safe_load((ROOT / "config/team.yaml").read_text(encoding="utf-8"))
    s["paths"]["reports"] = str(tmp_path / "reports")
    kb = KnowledgeBase(str(tmp_path / "kb.sqlite"), None)
    kb.ingest(str(ROOT / "library"), log=lambda *_: None)
    boss = Director(t, s, FakeLLM(), kb)
    boss.web_enabled = False
    groups, qs = E.load_bank()
    p = E.run(boss, kb, s, ["retrieval", "route", "ask", "plan"], E.select(qs, ids="S01,T01,C02"), groups,
              "fake", web=False, modules=["dt"], log=lambda *_: None)
    text = p.read_text(encoding="utf-8")
    assert "Tầng tìm kiếm" in text and "✗ hỏng" in text and (p.parent / "answers" / "S01.md").exists()
    assert "fake" in E.compare(Path(s["paths"]["reports"]) / "eval")
