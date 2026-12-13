# Báo cáo 3 ngày Phòng R&D (Claude) – 13/12/2026

> Chu kỳ 11–13/12/2026. Module **active**: 🧬 Digital Twin (GĐ1 – Nền tảng tri thức, ngày 33/40; chồng lấn GĐ2 – Mổ xẻ thị trường, ngày 7/49) và 📊 Thị trường (GĐ1 – Bản đồ khách hàng & kênh thông tin, ngày 33/51). Module **standby**: 📡 Monitoring, 🩺 Asset Health, 🔋 BESS.
> Đã đối chiếu `CLOUD_3NGAY.md` 10/12, `BAO_CAO_3_NGAY.md` (Qwen) 04/12 và bản tin 11–13/12. Các tin đã đưa (Pleiku 2, SPEN/Alliander, KEPCO–Reinhausen, IEC 62351‑7/‑8, BESS EVNNPC GĐ1, HMAX Energy, Hải Hậu, Nam Định…) chỉ nhắc khi có chi tiết mới. Chu kỳ này **không có** `BAO_CAO_3_NGAY.md` mới từ Qwen local.

## Tóm tắt điều hành – điểm mới trong 3 ngày

1. **[🧬 DT – Tiêu chuẩn] IEC 61850‑90‑3 đang được viết lại thành PAS (~287 trang)** – bản dự thảo "PRECD PAS 61850‑90‑3 ED1" của IEC TC 57 lấy **MBA lực làm use case chính**, liệt kê ≥17 LN cho MBA và OLTC (SPTR, SPTW, SPTC, SIML; SLTC, SVAM, SDBR, SPRD, SBHR, SDIV, SFIL, SNPS, SMDU, STRQ, SMCI, SVIN, YLTC). → Bảng ánh xạ tín hiệu của VTI phải bám bộ LN mới này thay vì chỉ TR 61850‑90‑3:2016. [W1]
2. **[🧬 DT – Benchmark] Hydro‑Québec công bố khung DT MBA đa ngành (CIGRE A2‑11862, 2026, 14 tác giả, có M. Duval):** mô hình đa trạng thái cho chẩn đoán/tiên lượng, virtual sensing, deep learning cho OLTC từ vibro‑acoustic, DGA cho phần tác dụng – sứ – OLTC, nhiệt/ẩm/lão hóa, đánh giá sứ. Đây là "bản thiết kế utility" gần nhất với phạm vi Transformer DT của VTI. [W2]
3. **[🧬 DT – Mô hình vật lý] PINN cho mô hình nhiệt dầu (Univ. Queensland, IEEE PES GM 2026):** trên MBA 1,4 MVA của nhà máy PV (dữ liệu 15 phút, 20 tháng), PINN đạt MAE 1,45 °C / R² 0,93 cho nhiệt dầu đỉnh, so với mô hình IEEE 2,49 °C / 0,82. Củng cố hướng "vật lý hiệu chỉnh → lai ML" trong cold‑start ladder. [W3]
4. **[📊 Thị trường] EVNNPC gói BESS GĐ3‑G05 (3 tỉnh, TBA 110 kV): ACIT trúng 272,8 tỷ đồng qua đấu thầu quốc tế (10/12)** – Chint Electric đạt kỹ thuật nhưng xếp sau; liên danh Trung Quốc bị loại vì hồ sơ thử nghiệm IEC 62619 / UL 9540A và RMU. ACIT (Kỹ thuật Công nghiệp Á Châu) xuất hiện lần thứ ba liên tiếp → đầu mối hợp tác số 1 cho phần giám sát/SCADA nếu kích hoạt 🔋 BESS. [W4]
5. **[📊 Đối thủ] Reinhausen có kênh tại Việt Nam qua đối tác GSES** (Customer Day Vietnam 2023 có phiên "chiến lược CBM cho EVN", giới thiệu DGA/bushing monitoring, TESSA FLEETSCAN, ETOS). Kết hợp với "phương pháp KEPCO" trong TESSA APM 2.0 → đối thủ trực tiếp khi chào DT/APM cho EVNNPT. [W5]

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 Digital Twin ngành điện

**Giai đoạn:** GĐ1 – Nền tảng tri thức (11/11 → 20/12), ngày 33/40, ước ~62% (10/12: ~55%). GĐ2 – Mổ xẻ thị trường (07/12 → 24/01/2027), ngày 7/49, ước ~10%. Để đóng GĐ1 trước 20/12 còn 3 sản phẩm: (i) bảng ánh xạ tín hiệu → LN (nay có bộ LN dự thảo PAS 90‑3), (ii) "DGA alarm policy" bản nháp, (iii) kiến trúc tham chiếu 1 trang. Cả ba **chưa hoàn thành** trong chu kỳ này – mới đủ đầu vào.

**Chuyên viên Mô hình vật lý thiết bị (physics)**
- *PINN cho nhiệt dầu đỉnh – Bhattarai, Abeysekara, Ekanayake, Ma, Saha (UQ), PESGM2026‑001074* [W3]:
  - Mạng nhỏ (2 lớp ẩn 16/10 nơ‑ron), hàm mất mát cộng phần dư của mô hình nhiệt Susa; đầu vào: tải, bức xạ, nhiệt độ môi trường, hoạt độ nước trong dầu.
  - Kết quả nhiệt dầu đỉnh: IEEE MAE 2,49 / RMSE 3,23 / R² 0,82 → ANN 1,99 / 2,60 / 0,88 → **PINN 1,45 / 2,00 / 0,93**; suy luận ~2 ms/mẫu trên CPU (chạy được trên edge).
  - Giới hạn: dữ liệu chủ yếu vận hành bình thường, **chưa thử quá tải/sự cố**; MBA 1,4 MVA, không phải 110 kV.
  - Ý nghĩa cho VTI: cùng kết luận với SPEN (chu kỳ trước) – sai số của mô hình chuẩn có cấu trúc, phần ML nên học phần dư. Mục tiêu khả thi cho pilot: **nhiệt dầu MAE ≤ 2 °C** sau hiệu chỉnh + lai; hot‑spot vẫn kèm biên an toàn.
- *Online DGA alarm – Das & Grisaru Part I (Transformers Magazine Vol.13 SE1, tr.100–107, 07/05/2026)* [W6]: xác nhận khung 3 tầng **baseline riêng từng máy + thống kê quần thể + ROC chống nhiễu**, căn cứ IEC 60599, IEEE C57.104‑2019, CIGRE TB 771/783. Trang tóm tắt không có ngưỡng số – phải đọc toàn văn Part I + II trước khi viết policy. Reinhausen cũng có tài liệu so sánh cách tính xu hướng offline vs online [W7] – nên đọc kèm.
- *Hydro‑Québec A2‑11862* [W2] cho thêm 2 mảng mô hình mà danh mục của physics chưa có: **di chuyển ẩm** (moisture migration) và **giám sát hệ thống làm mát** → đề xuất đưa vào phạm vi GĐ3.

**Chuyên viên Substation DT (trạm 110 kV)**
- *Robot tự hành giám sát TBA 110 kV không người trực – Công ty Điện lực Huế (EVNCPC), Tạp chí KH&CN Việt Nam A số 1+2A/2026* [W8]: robot IoT + AI, camera, cảm biến nhiệt, âm thanh, hình ảnh; tuần tra theo lịch hoặc theo lệnh. Đây là **nguồn dữ liệu cấp trạm đã có ở Việt Nam** mà Substation DT cần thu nhận (sự kiện nhiệt/âm thanh gắn với ngăn lộ). Bản tóm tắt không có kết quả thử nghiệm.
- *EVNHANOI (Tạp chí Công Thương, 25/06/2026)* [W9]: có SCADA/DAS/OMS, >1.500 thiết bị đóng cắt tự động trung thế; robot AI tuần tra TBA 110 kV Thanh Xuân; camera nhiệt cho TBA không người trực. Không nêu số TBA 110 kV không người trực → CHƯA CÓ NGUỒN.
- Khung dự thảo PAS 90‑3 [W1] gồm cả **switchgear, cáp ngầm, đường dây, vibration** → mô hình dữ liệu Substation DT nên dùng cùng họ LN "S…" cho mọi thiết bị, không tự đặt tên tín hiệu.
- Tìm SCD mẫu: chưa tìm được file SCD công khai cho trạm 110 kV; các nghiên cứu tự sinh topology/cyber range từ mô hình IEC 61850 (Auto‑SGCR, SG‑ML) [W10] có thể dùng làm tham chiếu cách parse SCL → topology.

**Khối dùng chung – Tiêu chuẩn & Kiến trúc**
- *Dự thảo PAS 61850‑90‑3 ED1* [W1]: chưa có thời điểm công bố; là PAS nên có thể ra nhanh hơn IS. Bản 2016 (TR) vẫn là văn bản hiện hành. Ghi chú: danh sách LN lấy từ blog của K. Schwarz (thành viên TC 57), **chưa phải văn bản IEC chính thức** – ý nghĩa từng LN mới (SPTW, SPTC, SVAM, SDBR…) cần kiểm chứng khi có bản CD.
- Bảng ánh xạ v0.1 (khung, để physics/ot_cyber điền):

| Nhóm tín hiệu MBA 110 kV | LN hiện hành (IEC 61850‑7‑4 / TR 90‑3:2016) | LN trong dự thảo PAS 90‑3 | Ghi chú |
|---|---|---|---|
| Khí hòa tan, ẩm trong dầu | SIML | SIML | Giữ nguyên tên |
| Nhiệt dầu, hot‑spot, môi trường | STMP / YPTR | SPTR, SPTW, SPTC (*nghĩa cần kiểm chứng*) | Chờ bản CD |
| Bushing (C1, tanδ) | CHƯA CÓ NGUỒN – tra bản TR 2016 | Không có trong danh sách blog | Kiểm chứng |
| OLTC (vị trí, mô‑men, dòng động cơ) | YLTC, SLTC | YLTC, SLTC + 11 LN mới (SVAM, SDBR, SPRD, SBHR, SDIV, SFIL, SNPS, SMDU, STRQ, SMCI, SVIN) | OLTC được chi tiết hóa mạnh nhất |
| PD | SPDC | Có trong phần switchgear/cáp (chưa rõ tên) | Kiểm chứng |

**Khối dùng chung – Dữ liệu & AI**
- OLTC là điểm nóng AI 2026: ngoài Hydro‑Québec (vibro‑acoustic + deep learning) [W2], CIGRE A2‑11095 (ENGING, Bồ Đào Nha) dùng **Siamese CNN so ảnh trở kháng tín hiệu điện** + thời gian chuyển nấc → chỉ số mức độ nghiêm trọng tổng hợp [W11]. Phương pháp chữ ký điện chỉ cần dòng/áp → **không phải lắp cảm biến rung**, hợp với retrofit trạm 110 kV.
- Cập nhật cold‑start ladder: tháng 1 hiệu chỉnh Δθor/τo (SPEN + Alliander) → tháng 3 PINN/residual (UQ) → OLTC: baseline chữ ký từ các lần chuyển nấc đầu.

**Khối dùng chung – OT/IoT & An ninh mạng**
- Không có tiêu chuẩn mới trong chu kỳ. Checklist IEC 62443 + 62351‑8/‑7 vẫn nằm trong kế hoạch (chưa làm).

**Khối dùng chung – Benchmark**
- Hydro‑Québec bổ sung vào bảng utility (cạnh KEPCO SEDA, State Grid Tianjin South) [W2]. Đặc điểm: utility **tự xây** DT với viện nghiên cứu nội bộ, không mua trọn gói – mô hình gần với cách EVN có thể làm cùng đối tác trong nước.
- Optics11 OptiFender: PD bằng cảm biến âm sợi quang thụ động, AI phân loại & định vị ~15 cm, retrofit được; thương mại tại châu Âu từ 07/2025 (tin hãng) [W12]. Bài 10/12 trong bản tin chỉ là cập nhật cùng dòng sản phẩm.

**Trả lời câu hỏi nghiên cứu (cập nhật)**
- *Kiến trúc cho trạm 110 kV không người trực:* thêm nguồn "robot/camera tuần tra" ở lớp thu thập; lớp mô hình dữ liệu bám họ LN của PAS 90‑3.
- *Mức DT trong 12 tháng:* giữ Descriptive + Diagnostic; Predictive nhiệt dầu (MAE ≤ 2 °C) có bằng chứng thứ hai [W3]; OLTC diagnostic bằng chữ ký điện là ứng viên "tính năng khác biệt" thứ hai sau nhiệt.

### 📊 Thị trường, Đấu thầu & Cơ hội VTI

**Giai đoạn:** GĐ1 – Bản đồ khách hàng & kênh thông tin (11/11 → 31/12), ngày 33/51, ước ~55%. Bổ sung chu kỳ này: hồ sơ sơ bộ EVNHANOI, kênh Reinhausen–GSES, danh sách nhà thầu BESS EVNNPC. Còn thiếu: EVNNPC (phần lưới 110 kV), EVNHCMC, danh sách đầu mối kỹ thuật.

**Chuyên viên Phân tích đấu thầu**
- *EVNNPC – NPCBA1.BESS.GĐ3.G05* (TBA 110 kV tại Hưng Yên, Thanh Hóa, Ninh Bình) [W4]: giá gói 274,9 tỷ, ACIT trúng 272,8 tỷ (tiết kiệm 0,76%), 120 ngày, đấu thầu quốc tế 1 giai đoạn 1 túi; phát hành HSMT 19/09 → 24/10/2026. Bài không nêu hạng mục giám sát/SCADA/PCCC. Đáng chú ý: tiêu chí loại thầu là **hồ sơ thử nghiệm cell IEC 62619, UL 9540A** – tức EVNNPC đã chấm kỹ tiêu chuẩn an toàn BESS.
- *EVNNPC – 13 gói công tơ & thiết bị đọc từ xa 2027* (672,9 tỷ; duyệt 22/11) [W13]: Hữu Hồng, EMIC (Gelex), một công ty cung ứng KHCN chia nhau, mỗi gói chỉ 1 nhà thầu, giá trúng sát dự toán – không liên quan trực tiếp VTI, nhưng cho thấy **mảng đo đếm đã khép kín**, không nên đầu tư theo hướng này.
- Rà Báo Đấu thầu/dauthau.asia 11–13/12: **không thấy gói giám sát online MBA hay DT mới**. Có các gói sửa chữa TBA 110 kV (Bình Đại – Giao Long; Duyên Trà – Cầu Ngang – Long Đức) [W14] – cần đọc HSMT xem có hạng mục thay thế thiết bị giám sát.

**Chuyên viên Theo dõi đối thủ & đối tác**
- **Reinhausen ↔ GSES (Việt Nam)** [W5]: kênh phân phối đã có từ ít nhất 2023, có phiên thảo luận CBM với EVN; danh mục: DGA/bushing monitoring (MSENSE), ETOS, TESSA FLEETSCAN. Kết hợp TESSA APM 2.0 + phương pháp KEPCO [W15] → khả năng cao Reinhausen/GSES sẽ chào Pleiku 2 hoặc các TBA 500 kV mới.
- **ACIT** – thắng liên tiếp các gói BESS EVNNPC [W4]; **Chint Electric** đạt kỹ thuật – hãng Trung Quốc đang vào thị trường BESS lưới phân phối VN.
- Pleiku 2: tìm lại theo tên dự án, chỉ ra tin nâng công suất (1.350 → 1.800 MVA) [W16]; **vẫn chưa có nguồn** về đơn vị thực hiện DT.

**Khối dùng chung – Thị trường VN (vn_market)**
- EVNHANOI: hồ sơ sơ bộ từ [W9] (SCADA/DAS/OMS, robot TBA 110 kV Thanh Xuân, camera nhiệt). Thiếu số liệu MBA 110 kV và tình trạng giám sát online.
- EVNCPC: có năng lực tự chế robot tuần tra (PC Huế) [W8] → khách hàng "tự làm" mạnh, VTI nên chào phần nền tảng/tích hợp dữ liệu hơn là phần cứng.

## Tài liệu nên bổ sung vào kho

| # | Tài liệu | Thư mục | Truy cập |
|---|---|---|---|
| 1 | CIGRE A2‑11862 (2026) – Development of digital twin technologies for power transformers (Hydro‑Québec) | 02_cigre_ieee | Trả phí – 30 € (20 € hội viên) [W2] |
| 2 | CIGRE A2‑11095 (2026) – AI‑enhanced online condition monitoring of OLTC based on electrical signature | 02_cigre_ieee | Trả phí – 30 € (20 € hội viên) [W11] |
| 3 | Bhattarai et al. – Physics‑informed NN for Transformer Thermal Modelling (PESGM2026‑001074) | 05_papers | Miễn phí – [W3] |
| 4 | Das & Grisaru – Beyond fixed limits Part I (Transformers Magazine, 05/2026) | 02_cigre_ieee | Tóm tắt miễn phí; toàn văn cần đăng ký – [W6] |
| 5 | Reinhausen – Calculation of DGA trends Offline vs. Online | 03_vendor | Shop Reinhausen, kiểm tra điều kiện tải – [W7] |
| 6 | IEC 61850‑90‑3 – preview TR 2016 (để so với PAS) | 01_standards | Preview miễn phí – [W17] |
| 7 | Robot tuần tra TBA 110 kV không người trực (PC Huế, 2026) | 04_vietnam | Miễn phí – [W8] |

## Cơ hội & tin đáng chú ý cho VTI

1. **[🧬 DT / 📊] Pleiku 2 – đối thủ đã rõ hơn:** Reinhausen/GSES có kênh EVN và câu chuyện KEPCO. One‑pager của VTI nên nhấn 3 điểm khác biệt: (i) bám **PAS 61850‑90‑3** mới (mở, không khóa hãng), (ii) mô hình nhiệt hiệu chỉnh tại chỗ + VVUQ, (iii) tích hợp PMIS/CDE theo kế hoạch EVNNPT 2027. [W1][W5][W15]
2. **[🧬] Tính năng OLTC bằng chữ ký điện** – không thêm cảm biến, hợp retrofit; có 2 bài CIGRE 2026 làm căn cứ. Có thể đưa vào đề xuất Pleiku 2 dưới dạng "giai đoạn 2". [W2][W11]
3. **[📊 / 🔋 standby] ACIT** – nhà tích hợp BESS thắng liên tiếp tại EVNNPC; còn GĐ2–3 nhiều trạm 110 kV: VTI có thể đề xuất làm thầu phụ giám sát nhiệt/MBA/tích hợp SCADA. [W4]
4. **[🧬 / 📊] EVNCPC – PC Huế** đã có robot tuần tra: cơ hội hợp tác "robot + DT cấp trạm" (VTI làm lớp nền tảng dữ liệu). [W8]

## Rủi ro, mâu thuẫn & điều cần kiểm chứng

1. **Danh sách LN của PAS 90‑3 lấy từ blog** (dù tác giả là thành viên TC 57): có lỗi biên tập (ghi nhầm "51850", mục SNPS lẫn chữ); không dùng làm căn cứ HSMT cho đến khi có bản CD/PAS chính thức của IEC. [W1]
2. **Kết quả PINN** trên MBA 1,4 MVA, chỉ vận hành bình thường – không chuyển thẳng con số sang MBA 110 kV 63 MVA. [W3]
3. **Bản tin 13/12 ghi "Optics11 nâng cấp giám sát PD (10/12)"** – em chỉ tìm thấy thông cáo OptiFender 06/2025 và các webinar; chưa xác nhận được nội dung bài 10/12. [W12]
4. **Kênh Reinhausen–GSES** dựa trên tài liệu 2023; chưa xác nhận còn hiệu lực năm 2026.
5. **Tồn đọng từ chu kỳ trước:** DGA alarm policy, ánh xạ LN, checklist IEC 62443/62351, one‑pager Pleiku 2 (hạn đề xuất 15/12) – chưa có sản phẩm hoàn chỉnh; GĐ1 DT có nguy cơ trễ sau 20/12.
6. Tất cả nhận định không nguồn trong `BAO_CAO_3_NGAY.md` 04/12 (Qwen) vẫn ở trạng thái CHƯA KIỂM CHỨNG.

## Quyết định cần anh Khương duyệt

1. **One‑pager Pleiku 2 (nhắc lại, hạn 15/12):** duyệt nội dung 3 điểm khác biệt ở mục Cơ hội #1 và chọn đầu mối (Ban KHCN EVNNPT hay PTC3). Nếu chưa có đầu mối, em đề xuất lùi hạn sang 22/12 để kịp gộp bảng ánh xạ PAS 90‑3.
2. **Mua 2 bài CIGRE 2026** (A2‑11862 Hydro‑Québec, A2‑11095 OLTC) – tổng 60 € (40 € nếu có hội viên CIGRE). Em đề xuất duyệt ngay vì liên quan trực tiếp đến đề xuất Pleiku 2.
3. **Gia hạn GĐ1 DT thêm 7 ngày (20/12 → 27/12)** để hoàn thành 3 sản phẩm còn thiếu; GĐ2 vẫn chạy song song, không ảnh hưởng mốc GĐ3 (25/01/2027).
4. **Kích hoạt 📡 Monitoring** (đề xuất lần 4): đầu vào đã đủ (OLTC chữ ký điện, Optics11 PD sợi quang, DGA ROC, PV Power CM2). Nếu anh chưa muốn mở cả module, em đề xuất cho mượn riêng chuyên viên *dga_oil* sang 🧬 DT đến hết GĐ1 để viết DGA alarm policy.
5. **🔋 BESS:** chưa đề xuất kích hoạt; em theo dõi ACIT/EVNNPC qua 📊 Thị trường và báo lại khi có gói có hạng mục giám sát/SCADA.

## Kế hoạch 3 ngày tới (14–16/12/2026)

**🧬 Digital Twin**
- *physics:* đọc toàn văn Das & Grisaru Part I + II, viết "DGA alarm policy" v0.1 (baseline + ROC + 2 mức ngưỡng, đối chiếu IEEE C57.104‑2019); chạy thử Alliander cho MBA 110 kV 63 MVA với tải giả lập, so sánh với cách làm PINN.
- *substation:* luồng dữ liệu SCD → topology → CIM ↔ PMIS; thêm "robot/camera tuần tra" làm nguồn sự kiện; thử parse một file SCL mẫu bằng OpenSCD/thư viện mã nguồn mở.
- *standards:* hoàn thiện bảng ánh xạ v0.2; tìm thêm nguồn về nghĩa LN mới của PAS 90‑3 (IEC TC 57 WG10, nettedautomation).
- *data_ai:* cold‑start ladder 1 trang (SPEN → Alliander → PINN/residual → OLTC baseline).
- *ot_cyber:* checklist IEC 62443 + 62351‑8 (vai trò chỉ đọc) + 62351‑7 (NSM).
- *benchmark:* bảng so sánh utility: Hydro‑Québec, KEPCO SEDA, State Grid Tianjin South, TenneT/Statnett.

**📊 Thị trường**
- *tender_analyst:* đọc HSMT các gói sửa chữa TBA 110 kV (Bình Đại – Giao Long, Duyên Trà – Cầu Ngang – Long Đức); theo dõi gói BESS EVNNPC GĐ3 còn lại; hạn Quảng Trạch III 24/12.
- *competitor_watch:* xác nhận GSES còn là đối tác Reinhausen; hồ sơ ACIT (dự án, đối tác thiết bị).
- *vn_market:* hồ sơ EVNNPC (lưới 110 kV), EVNHCMC; danh sách đầu mối EVNNPT/PTC3 phục vụ one‑pager Pleiku 2.

## Nguồn

- [W1] Netted Automation (K. Schwarz) – IEC 61850‑90‑3: Using IEC 61850 for condition monitoring diagnosis and analysis (06/08/2026) – https://blog.nettedautomation.com/2026/08/iec-61850-90-3-using-iec-61850-for.html
- [W2] e‑cigre – A2‑11862 (2026) Development of digital twin technologies for power transformers: a multi‑disciplinary initiative at a large utility – https://www.e-cigre.org/publications/detail/a2-11862-2026-development-of-digital-twin-technologies-for-power-transformers-a-multi-disciplinary-initiative-at-a-large-utility.html
- [W3] IEEE PES GM 2026 – Physics‑informed Neural Network for Transformer Thermal Modelling – https://index.mirasmart.com/PESGM2026/PDFfiles/PESGM2026-001074.pdf
- [W4] Báo Đấu thầu – ACIT trúng gói thầu BESS gần 273 tỷ đồng tại EVNNPC (10/12/2026) – https://baodauthau.vn/acit-trung-goi-thau-bess-gan-273-ty-dong-tai-evnnpc-qua-dau-thau-quoc-te-post215160.html
- [W5] Reinhausen – Customer Day Vietnam (MR & GSES, 2023) – https://www.reinhausen.com/fileadmin/downloadcenter/mrcademy/customerday_vietnam.pdf
- [W6] Hrčak / Transformers Magazine – Beyond fixed limits, Part I – https://hrcak.srce.hr/en/347231
- [W7] Reinhausen Shop – Calculation of DGA trends Offline vs. Online – https://shop.reinhausen.com/Resources/Calculation-of-DGA-trends-Offline-vs.-Online/
- [W8] VJOL – Robot tự hành phục vụ giám sát trạm biến áp không người trực (2026) – https://vjol.info.vn/khcn/article/view/131077
- [W9] Tạp chí Công Thương – EVNHANOI đưa Nghị quyết 57 vào từng khâu vận hành lưới điện Thủ đô (25/06/2026) – https://tapchicongthuong.vn/magazine/emagazine--evnhanoi-dua-nghi-quyet-57-vao-tung-khau-van-hanh-luoi-dien-thu-do-548289.htm
- [W10] arXiv – Auto‑SGCR (2507.18249) – https://arxiv.org/pdf/2507.18249 ; SG‑ML (2509.10568) – https://arxiv.org/html/2509.10568v1
- [W11] e‑cigre – A2‑11095 (2026) AI‑enhanced online condition monitoring of OLTC based on electrical signature – https://www.e-cigre.org/publications/detail/a2-11095-2026-artificial-intelligence-enhanced-online-condition-monitoring-of-on-load-tap-changers-in-power-transformers-based-on-electrical-signature.html
- [W12] Transformers Magazine – OptiFender by Optics11 advances ultra‑early PD monitoring – https://transformer-magazine.com/news/optifender-by-optics11-advances-ultra-early-pd-monitoring/
- [W13] Báo Đấu thầu – Đấu thầu mua sắm thiết bị đo đếm điện năng tại EVNNPC (01/12/2026) – https://baodauthau.vn/dau-thau-mua-sam-thiet-bi-do-dem-dien-nang-tai-evnnpc-ba-nha-cung-cap-noi-trung-lon-post214134.html
- [W14] dauthau.asia – TBMT sửa chữa TBA 110 kV Bình Đại, Giao Long – https://dauthau.asia/thongbao/moithau/cung-cap-vat-tu-thiet-bi-va-thi-cong-sua-chua-cac-tram-bien-ap-110kv-binh-dai-giao-long-1774060.html ; Duyên Trà, Cầu Ngang, Long Đức – https://dauthau.asia/thongbao/moithau/cung-cap-vat-tu-thiet-bi-va-thi-cong-sua-chua-kien-truc-cac-tram-bien-ap-110kv-duyen-tra-cau-ngang-long-duc-1757946.html
- [W15] Reinhausen – KEPCO and Reinhausen agree on technology transfer in asset evaluation – https://www.reinhausen.com/newsroom/news/kepco-and-reinhausen-agree-on-technology-transfer-in-asset-evaluation
- [W16] EVN – Pleiku 2 500 kV Substation upgraded to 1,800 MVA – https://en.evn.com.vn/d/en-US/news/Pleiku-2-500kV-Substation-upgraded-to-1800MVA-60-202-501157
- [W17] ANSI Webstore – preview IEC TR 61850‑90‑3 Ed.1.0 – https://webstore.ansi.org/preview-pages/IEC/preview_iec61850-90-3%7Bed1.0%7Den.pdf
