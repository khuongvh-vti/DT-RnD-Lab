"""Kiểm thử các thay đổi 12/2026: công cụ tính trước LLM, DGA Điều 9a, tìm kiếm song ngữ, lọc web rác, trích nguồn tổng hợp."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lab import tools, web as W  # noqa: E402
from lab.knowledge import KnowledgeBase  # noqa: E402
from lab.physics import dga  # noqa: E402
from lab.team import resolve_cites  # noqa: E402


def test_dga_clause_9a_normal_first():
    r = dga.diagnose(100, 120, 1, 50, 65)
    assert r["status"] == "normal" and "BÌNH THƯỜNG" in r["conclusion"]
    r = dga.diagnose(200, 50, 60, 70, 10)
    assert r["status"] == "fault_interpretation" and r["duval"] == "D2" and r["iec60599"] == "D2"


def test_tools_dga_and_oltc_parsing():
    out = tools.run_tools("MBA không có OLTC thông dầu, DGA (ppm): H2 = 200, CH4 = 50, C2H2 = 60, C2H4 = 70, C2H6 = 10")
    assert "D2" in out and "OLTC thông dầu với thùng chính: không" in out
    out = tools.run_tools("H₂ 100 ppm, CH₄ 120, C₂H₂ 1, C₂H₄ 50, C₂H₆ 65; có OLTC thông dầu với thùng chính")
    assert "BÌNH THƯỜNG" in out and "thùng chính: có" in out
    assert "CO2/CO = 2.50" in tools.run_tools("CO = 1200 ppm, CO2 = 3000 ppm")


def test_tools_thermal():
    out = tools.run_tools("ONAF, R = 6, Δθor = 45 K, Δθhr = 35 K, K = 1,2 pu, nhiệt độ môi trường 35 °C, giấy nâng cấp nhiệt")
    assert "93.1 °C" in out and "137.5 °C" in out and "1.05 pu" in out and "GIẢ ĐỊNH" not in out
    out = tools.run_tools("giấy thường, điểm nóng 110 °C trong 6 giờ")
    assert "4.00" in out and "24.0 h" in out
    assert tools.run_tools("Kiến trúc Transformer DT cho trạm 110 kV không người trực?") == ""


def test_bilingual_search_reaches_english_standard(tmp_path):
    lib = tmp_path / "library"
    (lib / "a").mkdir(parents=True)
    vi = "# Fact sheet tiếng Việt\n" + ("Hiệu chỉnh mô hình nhiệt cho máy biến áp tại trạm Việt Nam, dữ liệu vận hành thực tế. " * 30)
    en = ("Loading guide. The hot-spot temperature rise and thermal time constant of the winding are derived from the "
          "extended temperature rise test; difference equations for top-oil temperature. " * 30)
    (lib / "a" / "FS_vi.md").write_text(vi, encoding="utf-8")
    (lib / "a" / "IEC_loading_guide.txt").write_text(en, encoding="utf-8")
    kb = KnowledgeBase(str(tmp_path / "kb.sqlite"), None)
    kb.ingest(str(lib), log=lambda *_: None, internal_globs=[])
    hits = kb.search("Hiệu chỉnh mô hình nhiệt cho máy biến áp tại trạm Việt Nam hot-spot thermal time constant", 4)
    assert any("IEC_loading_guide" in h.source for h in hits)


def test_web_junk_filtered():
    cfg = W.load_cfg()
    junk = W.Result("PARTIAL nghĩa là gì? | Từ điển", "https://dictionary.cambridge.org/x")
    junk2 = W.Result("Xổ số miền Bắc hôm nay", "https://random-site.vn/a")
    good = W.Result("IEC 60076-7 loading guide", "https://webstore.iec.ch/x")
    assert W.blocked(junk, cfg) and W.blocked(junk2, cfg) and not W.blocked(good, cfg)


def test_resolve_cites_for_director():
    body = "Sai số > 50 % ở < 10 ppm [S6]; thêm [S1][W2] và [S1, S6]."
    src = ["[S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1", "[S6] 783.pdf – tr.57",
           "[W2] IEEE C57.143 – https://standards.ieee.org/ieee/C57.143/x"]
    out = resolve_cites(body, src)
    assert "[783 tr.57]" in out and "[standards.ieee.org]" in out and "[S" not in out
