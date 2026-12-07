"""Công cụ trước, LLM sau: nhận diện số liệu kỹ thuật trong câu hỏi, tính bằng lab/physics (đã kiểm chứng theo
IEC 60076-7 / IEC 60599) rồi đưa KẾT QUẢ vào prompt. Model chỉ diễn giải, không tự tính – model 9B hay sai số học.

Hỗ trợ:
  - DGA: H2, CH4, C2H2, C2H4, C2H6 (+ CO, CO2) → quy trình Điều 9 IEC 60599 (điển hình → Duval 1 / tỷ số), CO2/CO.
  - Nhiệt MBA: K (pu hoặc %), θa, kiểu làm mát, R, Δθor, Δθhr → θo, θh xác lập, V, tải tối đa cho θh 120/140 °C.
  - Lão hóa: "điểm nóng X °C" (+ "Y giờ") → V và hao mòn tuổi thọ cho giấy thường và giấy nâng cấp nhiệt.
"""
from __future__ import annotations

import re
import unicodedata

from .physics import dga
from .physics import transformer_thermal as th

_SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
_NUM = r"(\d+(?:[.,]\d+)?)"


def _f(s: str) -> float:
    return float(s.replace(",", "."))


def _clean(text: str) -> str:
    t = unicodedata.normalize("NFC", text).translate(_SUB)
    return t.replace("−", "-").replace("–", "-")


# ------------------------------------------------------------------ DGA
_GAS = re.compile(r"(?<![A-Za-z0-9])(C2H2|C2H4|C2H6|CH4|H2|CO2|CO)(?![A-Za-z0-9])\s*(?:\([^)]*\))?\s*[=:≈]?\s*" + _NUM, re.I)


def parse_dga(text: str) -> dict:
    out = {}
    for m in _GAS.finditer(_clean(text)):
        out.setdefault(m.group(1).upper(), _f(m.group(2)))
    return out


def dga_block(text: str) -> str:
    g = parse_dga(text)
    t = _clean(text).lower()
    lines = []
    basic = ("H2", "CH4", "C2H2", "C2H4", "C2H6")
    if all(k in g for k in basic):
        oltc = bool(re.search(r"oltc[^.;\n]{0,15}thông dầu|communicating oltc", t)) and not re.search(r"không\s+(có\s+)?oltc", t)
        r = dga.diagnose(*(g[k] for k in basic), co=g.get("CO"), co2=g.get("CO2"), oltc_communicating=oltc)
        lines += [f"- Số liệu đọc từ câu hỏi (ppm): " + ", ".join(f"{k} {g[k]:g}" for k in g),
                  f"- OLTC thông dầu với thùng chính: {'có' if oltc else 'không (mặc định)'}",
                  f"- KẾT LUẬN theo Điều 9 IEC 60599: {r['conclusion']}",
                  f"- Duval 1: vùng {r['duval']} ({r['duval_desc']}); %CH4 {r['duval_pct']['CH4']}, %C2H4 {r['duval_pct']['C2H4']}, "
                  f"%C2H2 {r['duval_pct']['C2H2']}",
                  f"- Tỷ số IEC 60599: " + ", ".join(f"{k} = {v}" for k, v in r["ratios"].items()) + f" → {r['iec60599']}"]
        lines += [f"- Lưu ý: {n}" for n in r["notes"]]
    elif "CO" in g and "CO2" in g and g["CO"] > 0:
        ratio = g["CO2"] / g["CO"]
        lines.append(f"- CO = {g['CO']:g} ppm, CO2 = {g['CO2']:g} ppm → CO2/CO = {ratio:.2f}")
        if ratio < 3 and g["CO"] >= 1000:
            lines.append("- IEC 60599 mục 5.5: CO cao kèm CO2/CO < 3 → có thể giấy tham gia sự cố; không kết luận chỉ từ CO/CO2, "
                         "cần xác nhận bằng khí khác/furan.")
        elif ratio > 10 and g["CO2"] > 10000:
            lines.append("- IEC 60599 mục 5.5: CO2 > 10 000 ppm kèm CO2/CO > 10 → có thể quá nhiệt nhẹ giấy (< 160 °C) hoặc oxy hóa dầu.")
        else:
            lines.append("- CO2/CO không rơi vào hai trường hợp mục 5.5 IEC 60599 → chưa đủ cơ sở về giấy.")
    return "\n".join(lines)


# ------------------------------------------------------------------ nhiệt & lão hóa
def _grab(pattern: str, t: str):
    m = re.search(pattern, t, re.I)
    return _f(m.group(1)) if m else None


def parse_thermal(text: str) -> dict:
    t = _clean(text)
    p: dict = {}
    k = _grab(r"(?:\bK\s*=\s*|hệ số tải\s*(?:K\s*)?(?:=|là)?\s*|tải\s*(?:xác lập\s*)?)" + _NUM + r"\s*(?:pu|p\.u)", t) \
        or _grab(r"\bK\s*=\s*" + _NUM, t)
    if k is None:
        pct = _grab(r"(?:tải|load)\D{0,12}" + _NUM + r"\s*%", t)
        k = pct / 100 if pct else None
    p["K"] = k
    p["ta"] = _grab(r"(?:θa|theta_a|nhiệt độ môi trường|môi trường|ambient)\D{0,8}" + _NUM + r"\s*°?\s*C", t) \
        or _grab(_NUM + r"\s*°\s*C\s*(?:nhiệt độ\s*)?(?:môi trường|ambient)", t)
    m = re.search(r"\b(ONAN|ONAF|OFAF|ODAF|OF|OD)\b", t)
    p["cooling"] = {"OFAF": "OF", "ODAF": "OD"}.get(m.group(1).upper(), m.group(1).upper()) if m else None
    p["R"] = _grab(r"\bR\s*=\s*" + _NUM, t)
    p["dor"] = _grab(r"Δ\s*θ\s*or\s*=\s*" + _NUM, t)
    p["dhr"] = _grab(r"Δ\s*θ\s*hr\s*=\s*" + _NUM, t)
    p["hotspot"] = _grab(r"(?:điểm nóng|hot-?spot|θh)\D{0,25}?" + _NUM + r"\s*°?\s*C", t)
    p["hours"] = _grab(r"" + _NUM + r"\s*(?:giờ|h\b|hours?)", t)
    low = t.lower()
    p["paper"] = ("upgraded" if re.search(r"nâng cấp nhiệt|thermally upgraded", low) and not re.search(r"không nâng cấp", low)
                  else "normal" if re.search(r"giấy thường|không nâng cấp|non-upgraded|kraft thường", low) else None)
    return p


def thermal_block(text: str) -> str:
    p = parse_thermal(text)
    lines = []
    if p["K"] and p["ta"] is not None:
        tp = th.ThermalParams(cooling=p["cooling"] or "ONAF")
        if p["R"]:
            tp.R = p["R"]
        if p["dor"]:
            tp.d_theta_or = p["dor"]
        if p["dhr"]:
            tp.d_theta_hr = p["dhr"]
        tp.thermally_upgraded_paper = p["paper"] != "normal"
        x, y, *_ = tp.coeffs()
        top = p["ta"] + ((1 + p["K"] ** 2 * tp.R) / (1 + tp.R)) ** x * tp.d_theta_or
        hs = th.steady_state_hotspot(p["K"], p["ta"], tp)
        V = th.relative_ageing_rate(hs, tp.thermally_upgraded_paper)
        assumed = [n for n, v in (("làm mát ONAF", p["cooling"]), ("R = 6", p["R"]), ("Δθor = 45 K", p["dor"]),
                                  ("Δθhr = 35 K", p["dhr"]), ("giấy nâng cấp nhiệt", p["paper"])) if not v]
        lines += [f"- IEC 60076-7 trạng thái xác lập: K = {p['K']:g} pu, θa = {p['ta']:g} °C, {tp.cooling} (x = {x}, y = {y}), "
                  f"R = {tp.R:g}, Δθor = {tp.d_theta_or:g} K, Δθhr = {tp.d_theta_hr:g} K"
                  + (f" – GIẢ ĐỊNH mặc định cho: {', '.join(assumed)}" if assumed else ""),
                  f"- θo (dầu đỉnh) = θa + [(1 + K²R)/(1 + R)]^x · Δθor = {top:.1f} °C",
                  f"- θh (điểm nóng) = θo + Δθhr · K^y = {hs:.1f} °C",
                  f"- Tốc độ lão hóa V = {V:.2f} ({'giấy nâng cấp nhiệt' if tp.thermally_upgraded_paper else 'giấy thường'})",
                  f"- So giới hạn Bảng 2 (MBA trung/lớn): θh 120 °C chu kỳ bình thường / 140 °C sự cố dài hạn; dầu đỉnh 105 / 115 °C",
                  f"- Tải xác lập tối đa: θh ≤ 120 °C → {th.max_load_for_hotspot(120, p['ta'], tp):.2f} pu; "
                  f"θh ≤ 140 °C → {th.max_load_for_hotspot(140, p['ta'], tp):.2f} pu"]
    elif p["ta"] is not None and p["hotspot"] is not None and (p["cooling"] or p["dor"] or p["R"]):
        tp = th.ThermalParams(cooling=p["cooling"] or "ONAF")
        for attr, key in (("R", "R"), ("d_theta_or", "dor"), ("d_theta_hr", "dhr")):
            if p[key]:
                setattr(tp, attr, p[key])
        lines.append(f"- IEC 60076-7: tải xác lập tối đa để θh ≤ {p['hotspot']:g} °C ở θa = {p['ta']:g} °C ({tp.cooling}, R = {tp.R:g}, "
                     f"Δθor = {tp.d_theta_or:g} K, Δθhr = {tp.d_theta_hr:g} K) = "
                     f"{th.max_load_for_hotspot(p['hotspot'], p['ta'], tp):.2f} pu")
    if p["hotspot"] is not None and not lines:
        h = p["hotspot"]
        vn, vu = th.relative_ageing_rate(h, False), th.relative_ageing_rate(h, True)
        lines.append(f"- IEC 60076-7 mục 6.3 tại θh = {h:g} °C: V giấy thường = 2^(({h:g} − 98)/6) = {vn:.2f}; "
                     f"V giấy nâng cấp nhiệt = {vu:.2f}")
        if p["hours"]:
            lines.append(f"- Hao mòn tuổi thọ L = V × t với t = {p['hours']:g} h: giấy thường {vn * p['hours']:.1f} h; "
                         f"giấy nâng cấp {vu * p['hours']:.1f} h")
    return "\n".join(lines)


def run_tools(text: str) -> str:
    """Khối 'KẾT QUẢ CÔNG CỤ' chèn vào prompt; rỗng nếu câu hỏi không có số liệu nhận diện được."""
    blocks = [b for b in (dga_block(text), thermal_block(text)) if b]
    if not blocks:
        return ""
    return ("KẾT QUẢ CÔNG CỤ TÍNH TOÁN (lab/physics, đã kiểm chứng theo IEC 60076-7 / IEC 60599 – DÙNG NGUYÊN các số này, "
            "KHÔNG tự tính lại; nếu câu hỏi có tiền đề trái với kết quả này thì nói rõ):\n" + "\n".join(blocks))
