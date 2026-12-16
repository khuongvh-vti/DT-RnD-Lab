# Báo cáo 3 ngày Phòng R&D (Claude) – 16/12/2026

> Chu kỳ 14–16/12/2026. Module **active**: 🧬 Digital Twin (GĐ1 – Nền tảng tri thức, ngày 36/40; chồng lấn GĐ2 – Mổ xẻ thị trường, ngày 10/49) và 📊 Thị trường (GĐ1 – Bản đồ khách hàng & kênh thông tin, ngày 36/51). Module **standby**: 📡 Monitoring, 🩺 Asset Health, 🔋 BESS.
> Đã đối chiếu `CLOUD_3NGAY.md` 10/12 và 13/12, `BAO_CAO_3_NGAY.md` (Qwen) 04/12 và bản tin 14–16/12. Chu kỳ này không có báo cáo mới từ Qwen local.
> Chu kỳ này em ưu tiên **trả nợ sản phẩm GĐ1**: 4 bản nháp v0.1–v0.2 nằm ngay trong báo cáo (mô hình nhiệt chạy thử, DGA alarm policy, ánh xạ LN, kiến trúc tham chiếu).

## Tóm tắt điều hành – điểm mới trong 3 ngày

1. **[🧬 DT – Mô hình vật lý] Đã chạy được mô hình nhiệt IEC 60076‑7 cho MBA 110 kV – 63 MVA** bằng thư viện mở của Alliander (v0.7.0). Trên **dữ liệu giả lập**, hiệu chỉnh 2 tham số giảm sai số nhiệt dầu từ MAE 4,7 °C còn khoảng 0,5 °C. Bài học quan trọng: nếu chỉ hiệu chỉnh khi máy **non tải** (đỉnh 20–35%), mô hình đoán sai đỉnh nhiệt dầu 4,5–4,7 °C khi quá tải 110%. Pilot phải chọn máy có tải cao. [Tính toán nội bộ; W1]
2. **[🧬 DT – Benchmark] TenneT và Alliander (CIGRE A2‑10270, 2026) xác nhận đúng hướng này trên MBA thật 370 MVA:** nhiệt dầu đỉnh thường lệch 2–6 K, hot‑spot thường bị ước cao hơn thực tế; mức sử dụng MBA tăng từ khoảng 50% lên 65–70%. Đây là luận điểm kinh doanh mạnh nhất hiện có cho DT nhiệt. [W2]
3. **[🧬 DT – DGA] Đã có "DGA alarm policy" v0.1** từ toàn văn Das & Grisaru Part I (trước đây mới đọc tóm tắt): baseline riêng từng máy 30–90 ngày, vượt ngưỡng bền vững 7–14 ngày mới báo động, kèm bảng ngưỡng sàng lọc 2 mức. [W3]
4. **[📊 Thị trường] Xác định được gói có "hệ thống giám sát dầu online":** Gói 05, dự án Trạm cắt 500 kV Hòa Bình 2 (kháng điện, 345,2 tỷ đồng, đấu thầu rộng rãi quốc tế, lựa chọn nhà thầu từ quý IV/2026). Đây là gói duy nhất em tìm thấy nêu rõ hạng mục giám sát online. Tình trạng phát hành HSMT hiện nay chưa kiểm chứng được. [W4]
5. **[📊 Đối thủ] Siemens Energy đã đổi thương hiệu thành Omterra (ra mắt đầu tháng 12/2026) và đang mua Camlin Group**, dự kiến hoàn tất trước cuối 2026. Hãng sản xuất MBA lớn sẽ có luôn mảng giám sát, nên Camlin có thể không còn là lựa chọn "trung lập" cho VTI. [W5][W6]

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 Digital Twin ngành điện

**Tiến độ:** GĐ1 ước ~80% (13/12: ~62%) vì 3 sản phẩm còn thiếu nay đều có bản nháp. GĐ2 ước ~15%. Còn phải làm để đóng GĐ1: anh Khương góp ý các bản nháp, physics đối chiếu ngưỡng DGA với IEEE C57.104‑2019 bản đầy đủ.

**Chuyên viên Mô hình vật lý thiết bị (physics) – chạy thử mô hình nhiệt**

*Thiết lập:* `transformer-thermal-model` 0.7.0 (MPL‑2.0) [W1]; MBA 63 MVA, 115/23 kV, ONAF; Δθor 60 K, gradient 17 K, H 1,3, τo 150 phút (mặc định của thư viện). Tổn hao P₀ 35 kW / Pk 230 kW là **giả định của em**, chưa phải số liệu máy thật. Đã tự kiểm trạng thái xác lập bằng tay: 30 °C môi trường, tải 100% cho dầu 90,0 °C và hot‑spot 112,1 °C, khớp thư viện.

*Kết quả A – ngày hè nóng (28–38 °C), biểu đồ tải 2 đỉnh 14h và 20h30:*

| Đỉnh tải | Dầu đỉnh (°C) | Hot‑spot (°C) | Già hóa giấy thường (ngày/ngày) | Giấy nâng cấp nhiệt (TUP) |
|---|---|---|---|---|
| 60% | 68,1 | 79,6 | 0,04 | 0,01 |
| 80% | 80,5 | 97,3 | 0,22 | 0,06 |
| 100% | 95,3 | 117,7 | 1,79 | 0,44 |
| 110% | 103,4 | 128,8 | 5,83 | 1,20 |
| 120% | 112,1 | 140,5 | 20,4 | 3,28 |

Cách đọc: cùng một ngày tải 110%, giấy thường già đi gần 6 ngày, giấy TUP hơn 1 ngày. **Loại giấy cách điện là dữ liệu bắt buộc phải hỏi** khi khảo sát MBA. Các mức trên 100% chỉ để thấy độ nhạy, không phải khuyến nghị vận hành; từ khoảng 120% hot‑spot đã vượt 140 °C, vùng có nguy cơ sinh bọt khí.

*Kết quả B – hiệu chỉnh Δθor và τo, kiểm tra trên 30 ngày không dùng để hiệu chỉnh:*

| Dữ liệu dùng hiệu chỉnh | MAE nhiệt dầu | Sai đỉnh khi ngoại suy lên tải 110% |
|---|---|---|
| Không hiệu chỉnh (mặc định) | 4,7 °C | – (MAE 7,5 °C) |
| 3 ngày, tải đỉnh 55–95% | 0,56 °C | – |
| 7 ngày, tải đỉnh 55–95% | 0,51 °C | – |
| 30 ngày, tải đỉnh 55–95% | 0,49 °C | +0,8 đến +0,9 °C |
| 30 ngày, tải đỉnh 35–50% | – | +3,3 đến +3,5 °C |
| 30 ngày, tải đỉnh 20–35% | – | +4,5 đến +4,7 °C |

- **Giới hạn phải nói rõ:** "máy thật" ở đây là mô hình giả lập (Δθor 48 K, τ nóng/nguội 200/300 phút, thêm nhiệt bức xạ và nhiễu 0,5 °C), cùng họ phương trình với mô hình cần hiệu chỉnh. Vì vậy 0,5 °C là **cận lạc quan**, không được dùng làm cam kết. Số từ máy thật: 2–6 K (TenneT) [W2], MAE 1,45 °C với PINN (UQ, báo cáo 13/12).
- **Kết luận dùng được:** (i) số ngày dữ liệu ít quan trọng hơn **dải tải**; (ii) khoảng 1–2 tuần có tải đỉnh trên 55% đủ cho hiệu chỉnh đầu tiên; (iii) máy dự phòng N‑1 chạy non tải cần gắn nhãn "chưa xác nhận cho quá tải" trong DT. Đây là quy tắc VVUQ cụ thể đầu tiên của phòng.
- *TenneT/Alliander/Royal SMIT – A2‑10270* [W2]: mở rộng IEC 60076‑7 cho MBA 3 cuộn dây, kiểm chứng bằng heat‑run nhà máy và SCADA. Pha nguội vẫn lệch lớn hơn, trùng với kết luận của SP Energy Networks (báo cáo 10/12).
- *Siemens Energy Austria và Austrian Power Grid – A2‑11987* [W7]: DT nhiệt cho MBA 300 MVA, 400 kV đang là điểm nghẽn khi gió phát cao. Tóm tắt không có số liệu.

**DGA alarm policy v0.1 (MBA dầu khoáng 110 kV) – bản nháp để góp ý** [W3][W8]

| Bước | Quy tắc đề xuất | Căn cứ |
|---|---|---|
| 1. Kiểm thiết bị đo | Đối chiếu từng monitor với phòng thí nghiệm theo CIGRE TB 783; độ lệch lab–online có thể quá ±20–30% từng khí, không trộn hai nguồn khi chưa biết độ lệch | [W3] |
| 2. Baseline | 30–90 ngày vận hành ổn định, loại giai đoạn đóng điện và xử lý dầu; dùng trung vị, phân vị 10% và 90% (T90) | [W3] |
| 3. Cảnh báo (nội bộ asset) | Vượt T90 của chính máy nhưng dưới mức 90% của IEEE | [W3] |
| 4. Alert | Vượt cả T90 và IEEE 90%, ROC tăng, **kéo dài 7–14 ngày** | [W3] |
| 5. Alarm mức 1 / mức 2 | Theo bảng ngưỡng dưới, kèm ROC tăng | [W3] |
| 6. Chẩn đoán | Chỉ chạy Duval / IEC ratio **sau khi** xác nhận xu hướng bất thường | [W3] |
| 7. Quyết định lớn | Lấy mẫu dầu phòng thí nghiệm trước khi giảm tải hoặc cắt máy; DGA online không phải thiết bị bảo vệ | [W3] |

| Khí (ppm) | H₂ | CH₄ | C₂H₆ | C₂H₄ | C₂H₂ | CO | CO₂ |
|---|---|---|---|---|---|---|---|
| Mức 1 (tạm thời) | 100 | 120 | 150 | 80 | 5 | 1200 | 13000 |
| Mức 2 (tạm thời) | 250 | 180 | 300 | 200 | 40 | 2000 | 20000 |

- Đây là **ngưỡng sàng lọc của tác giả bài báo**, không phải giới hạn của IEC hay IEEE, và không áp dụng cho dầu ester.
- CO, CO₂, TDCG là nguồn báo động giả phổ biến: hiển thị xu hướng, không đẩy về trung tâm điều khiển. GE Vernova cũng khuyến nghị tách báo động "bảo trì monitor" khỏi báo động "sức khỏe MBA" và phân luồng theo người nhận. [W3][W8]
- *Hai nguồn khác nhau về baseline:* GE Vernova nêu tối thiểu 5–14 ngày [W8], Das & Grisaru 30–90 ngày [W3]. Em đề xuất đặt ngưỡng tạm sau 14 ngày, chốt sau 90 ngày.
- Với C₂H₂, mức 5 ppm vẫn cao hơn mức 90% của IEEE (1–2 ppm) [W3]. Em đề xuất: C₂H₂ tăng liên tục thì kiểm tra ngay, không chờ đủ 7 ngày. Điểm này là ý kiến của em, cần anh duyệt.

**Chuyên viên Substation DT (trạm 110 kV)**
- *SCD → topology → CIM:* dự án CoMPAS (LF Energy) đã công khai ví dụ ánh xạ CIM ↔ IEC 61850 của RTE cho Substation, VoltageLevel, Bay, Breaker, Disconnector, ConnectivityNode, Terminal, PowerTransformer. Tài liệu tự nêu **còn thiếu** TapChanger, Line, GeneralEquipment, Function; khuyên đối chiếu IEC TS 62361‑102:2018. VTI dùng được phần khung, nhưng OLTC phải tự bổ sung. [W9]
- *HMV (Colombia) – B3‑12207* [W10]: DT hỗ trợ vận hành trạm cao áp, nối với hệ SCADA, mô phỏng thay đổi tải, nhiệt và thao tác. Tác giả thừa nhận giới hạn nằm ở **độ sẵn có và độ tin cậy dữ liệu**. Đây là tham chiếu gần nhất với Substation DT cấp vận hành của mình.
- *CIGRE SC B3 2026* [W11]: ML trên số đo PD bề mặt ở hơn 500 trạm phân phối 24 kV cho thấy **87% vấn đề nằm ở đầu cáp** (bài 11425). Với tủ trung thế trong trạm 110 kV, nên ưu tiên đo PD/nhiệt ở khoang đầu cáp trước.
- Không có bài SC B3 nào chuyên về trạm không người trực. Đây là chỗ Việt Nam có thể có tiếng nói riêng.

**Khối dùng chung – Tiêu chuẩn & Kiến trúc: bảng ánh xạ tín hiệu v0.2**

Bổ sung nghĩa các LN mà bản v0.1 (13/12) để ngỏ:

| Tín hiệu | IEC 61850‑7‑4 | TR 61850‑90‑3:2016 | Dự thảo PAS 90‑3 (theo blog TC 57) |
|---|---|---|---|
| Khí hòa tan, ẩm trong dầu | SIML | SIMLExt; SIMS (ẩm trong cách điện rắn) | SIML |
| Nhiệt dầu, cuộn dây, lõi | STMP, SPTR | SPTRExt | SPTR; **SPTW = cuộn dây; SPTC = lõi từ** |
| Già hóa cách điện | – | SEAM; SSTP (nhiệt độ bão hòa) | Chưa thấy trong danh sách |
| Làm mát | CCGR (điều khiển), KFAN, KPMP | SCGR | Chưa thấy trong danh sách |
| Bushing | ZBSH | ZBSHExt | Chưa thấy trong danh sách |
| PD | SPDC | TUHF (cảm biến UHF) | Chưa thấy trong danh sách |
| OLTC | YLTC, SLTC | SLTCExt, TTRQ (mô‑men) | SLTC, YLTC, SVAM (rung‑âm), SDIV (diverter), SMDU (động cơ), STRQ (mô‑men), SMCI (dòng động cơ), SVIN (buồng chân không), SFIL (lọc dầu) |
| Phụ trợ, bảo vệ cơ | – | – | SDBR (bình thở tự sấy), SPRD (van áp lực), SBHR (Buchholz), SNPS (bảo quản nitơ) |

Nguồn: [W12] (7‑4), [W13] (TR 2016, chỉ từ mục lục bản preview), [W14] (dự thảo PAS). Danh sách trên blog kết thúc bằng "....", nên "chưa thấy" **không có nghĩa** là bị bỏ. Đề xuất: cấu hình gateway theo 7‑4 và TR 2016 ngay bây giờ, chừa bảng chuyển đổi sang PAS.

**Khối dùng chung – OT/IoT & An ninh mạng: checklist v0.1 cho gateway DT**

| Hạng mục | Yêu cầu đề xuất | Căn cứ |
|---|---|---|
| Luồng dữ liệu | Một chiều từ trạm ra; DT không gửi lệnh điều khiển trong pilot | Đề xuất của phòng |
| Quyền truy cập IED | Vai trò chỉ đọc | IEC 62351‑8 (báo cáo 10/12) |
| Sự kiện an ninh | Xuất sang SOC | IEC 62351‑7 (báo cáo 10/12) |
| Lưu log | **Tối thiểu 12 tháng**, truy xuất được | Nghị định 333/2026/NĐ‑CP, hiệu lực 19/08/2026 [W15] |
| Cấp độ hệ thống | Xác định cấp 1–5 cùng chủ quản **trước khi** thiết kế | Luật An ninh mạng 2025, hiệu lực 01/07/2026 [W16] |

Mốc 12 tháng và 5 cấp độ là điểm mới so với các checklist trước. Em **chưa tìm được** văn bản nói SCADA/TBA thuộc cấp nào, và chưa đọc hết Nghị định 333 (bản tiếng Anh bị cắt). Cần pháp chế xác nhận phạm vi áp dụng.

**Khối dùng chung – Kiến trúc tham chiếu Transformer DT v0.1 (trạm 110 kV không người trực)**

| Lớp | Thành phần | Chuẩn |
|---|---|---|
| 1. Cảm biến & IED | Nhiệt dầu, môi trường, dòng tải, vị trí OLTC (bắt buộc); DGA/H₂ + ẩm, bushing, PD (tùy chọn) | IEC 60076‑7, IEC 60599, IEC 60270 |
| 2. Edge tại trạm | Gateway chỉ đọc, lưu đệm, mô hình nhiệt chạy tại chỗ | IEC 61850, IEC 60870‑5‑104, IEC 62443 |
| 3. Mô hình & dữ liệu | Nhiệt/già hóa, DGA policy, topology từ SCD, nhãn VVUQ | CIGRE TB 995, IEC TS 62361‑102 |
| 4. Tích hợp & hiển thị | PMIS, SCADA/trung tâm giám sát, SOC | CIM, IEC 62351 |

**Khối dùng chung – Dữ liệu & AI, Benchmark**
- *Báo cáo đặc biệt CIGRE SC A2 2026* [W17]: 7 bài về DT/nền tảng số (Ấn Độ, Mỹ, Úc, Ý, Hàn Quốc, Canada, Áo), **hầu hết tóm lược không kèm số liệu hiệu quả**. Câu hỏi của ban chuyên môn xoay quanh: cách kiểm chứng đầu ra (Q2.01), tránh khóa hãng (Q2.03), cân bằng chuyên gia và AI khi đọc DGA (Q2.04), an ninh mạng (Q2.06). → Đề xuất của VTI nên trả lời thẳng 4 câu này, vì chính các utility đang hỏi.
- *A2‑11508 (Anh, Đức)* [W17]: ngưỡng DGA từ 5.500 MBA ester tổng hợp của điện gió, dùng phân vị 90/95/98%. Cùng triết lý với alarm policy ở trên.
- *A2‑11269 (Nam Phi)* [W17]: DGA phát hiện được bất thường OLTC nhưng **không xác định chắc loại và mức lỗi**. Củng cố lựa chọn chữ ký điện cho OLTC (báo cáo 13/12).

**Trả lời câu hỏi nghiên cứu (cập nhật)**
- *Kiến trúc cho trạm 110 kV không người trực:* có bản v0.1 ở trên; lõi bắt buộc chỉ gồm 4 tín hiệu thường đã có sẵn (cần khảo sát xác nhận).
- *Mức DT trong 12 tháng:* giữ Descriptive + Diagnostic; Predictive về nhiệt dầu khả thi với mục tiêu sai số **2–6 K** theo TenneT, siết dần về MAE ≤ 2 °C.

### 📊 Thị trường, Đấu thầu & Cơ hội VTI

**Tiến độ:** GĐ1 ước ~70% (13/12: ~55%). Đã có hồ sơ sơ bộ cả EVNNPT và 5 tổng công ty điện lực; còn thiếu danh sách đầu mối kỹ thuật (cần anh hỗ trợ, không tra được từ nguồn mở).

**Khối dùng chung – Thị trường VN: bản đồ khách hàng lưới 110 kV**

| Đơn vị | Số liệu mới | Ý nghĩa cho VTI |
|---|---|---|
| EVNNPC | 381 TBA 110 kV nối SCADA, 100% không người trực (27/05/2026) [W18]; 39.100 MVA cuối 2025, kế hoạch 2026 thêm khoảng 2.600 MVA [W19]; định hướng bảo trì theo tình trạng thiết bị 2026–2030 [W18] | Đội MBA lớn; "bảo trì theo tình trạng" là cửa vào cho DT và Health Index |
| EVNHCMC (Công ty Lưới điện Cao thế) | Không người trực: TP.HCM cũ 54/57, Bình Dương 29/35, **Bà Rịa–Vũng Tàu 5/21** (13/10/2026) [W20] | 25 trạm còn lại đang chuyển đổi, trong đó 16 trạm ở Bà Rịa–Vũng Tàu: thời điểm tốt để chào giám sát |
| EVNSPC | Khoảng 400 dự án 110 kV theo kế hoạch, tổng vốn lưới khoảng 85.000 tỷ đồng [W21] | Chào từ khâu thiết kế trạm mới |
| EVNCPC | 21 dự án 110 kV tại Đà Nẵng 2026–2030, 11 dự án là trạm mới hoặc nâng công suất [W22] | Quy mô nhỏ, thuận lợi làm pilot |

**Chuyên viên Phân tích đấu thầu**
- **Trạm cắt 500 kV Hòa Bình 2** [W4] (làm rõ tin bản tin 15/12, vốn chưa nêu tên dự án): tổng mức khoảng 1.876 tỷ, khởi công đầu 2027, đóng điện 2028. Gói 05 kháng điện + **giám sát dầu online** 345,2 tỷ (quốc tế); Gói 07 nhị thứ + SCADA 163,9 tỷ (nội khối EVN, từ quý I/2027); Gói 16 thí nghiệm hiệu chỉnh hơn 7 tỷ. Tại 27/08 HSMT chưa phát hành.
- **TBA 500 kV Bắc Ninh, Gói 10 nhị thứ + thông tin** [W23]: Công ty CP Hệ thống kỹ thuật ứng dụng trúng 98,4 tỷ, thời gian 180 ngày. Bài không nhắc giám sát online. Đây là đầu mối tích hợp để hỏi phần kết nối monitoring cho trạm này.
- **Đồng Nai 2 (500 kV)** [W24]: gói MBA 190,8 tỷ có EDH và Shandong Taikai dự; gói kháng điện 73,2 tỷ có 5 nhà thầu. Bài 19/08, chưa rõ kết quả.
- Không tìm thấy gói DT hay gói giám sát online độc lập nào mới trong 3 ngày.

**Chuyên viên Theo dõi đối thủ & đối tác**
- **Omterra (tên mới của Siemens Energy) và Camlin** [W5][W6]: thương vụ công bố đầu tháng 6/2026, còn chờ phê duyệt; em chưa thấy tin hoàn tất. Kết hợp DT nhiệt với Austrian Power Grid [W7], hãng này có đủ MBA + cảm biến + phần mềm.
- **EDH** (CP Phát triển kỹ thuật công nghệ) [W24][W25]: trúng 129,2 tỷ thiết bị cho TBA Phú Lâm và Hóc Môn, dự cả gói MBA và kháng điện Đồng Nai 2. Nhà cung cấp thiết bị chính loại này là **kênh đưa monitoring vào hồ sơ** tốt hơn chào trực tiếp EVNNPT.
- **Nền tảng DT lưới điện** [W26]: bài tổng hợp 03/12 liệt kê 10 hãng (Siemens, Schneider/ETAP, GE Vernova, Bentley, Hitachi Energy, ABB, Hexagon, Oracle, AspenTech, IBM). Trọng tâm là lưới và vận hành, không phải DT sâu cho MBA, nên VTI không đối đầu trực tiếp ở phân khúc này.
- GSES – Reinhausen: tìm lại không thấy nguồn 2026 xác nhận quan hệ còn hiệu lực.

### Module standby – tin đáng chú ý nếu kích hoạt

- **🔋 BESS:** EVNNPC giai đoạn 2 có kết quả 6 gói: ACIT thắng 4 gói, 722,3 trên 957,4 tỷ đồng (khoảng 75%); ENTEC và CYG Sunri mỗi bên 1 gói. [W27]
- **📡 Monitoring:** PD đầu cáp trung thế (87%, B3‑11425) và DGA alarm policy ở trên là đầu vào trực tiếp. [W11]
- **🩺 Asset Health:** A2‑11263 (Israel) cho thấy Health Index đặt độ nhạy cao bắt lỗi sớm hơn nhưng báo giả nhiều hơn. [W17]

## Tài liệu nên bổ sung vào kho

| # | Tài liệu | Thư mục | Truy cập |
|---|---|---|---|
| 1 | CIGRE A2‑10270 (2026) – Dynamic Transformer Rating, TenneT/Alliander | 02_cigre_ieee | Trả phí 30 € (hội viên 20 €) [W2] – **ưu tiên 1** |
| 2 | CIGRE A2‑11987 (2026) – Transformer thermal digital twin, APG | 02_cigre_ieee | Trả phí 30 € (hội viên 20 €) [W7] |
| 3 | CIGRE B3‑12207 (2026) – DT vận hành trạm cao áp, HMV | 02_cigre_ieee | Trả phí 30 € (hội viên 20 €) [W10] |
| 4 | Das & Grisaru – Beyond fixed limits, Part I (toàn văn) | 02_cigre_ieee | Miễn phí [W3] |
| 5 | CIGRE Special Report SC A2 2026 | 02_cigre_ieee | Miễn phí [W17] |
| 6 | CIGRE Special Report SC B3 2026 | 02_cigre_ieee | Miễn phí [W11] |
| 7 | CoMPAS – CIM ↔ IEC 61850 mapping | 01_standards | Miễn phí [W9] |
| 8 | Nghị định 333/2026/NĐ‑CP | 04_vietnam | Trang tra cứu, một phần cần tài khoản [W15] |

## Cơ hội & tin đáng chú ý cho VTI

1. **[📊] Hòa Bình 2 – Gói 05 (345,2 tỷ):** VTI không dự trực tiếp mà chào module giám sát dầu online cho nhà cung cấp kháng điện. Bắt đầu từ các nhà thầu đã dự gói kháng điện Đồng Nai 2 (BTW‑Hamatra, Lilama, EDH, TOJI). Phải làm trước khi HSMT đóng. [W4][W24]
2. **[📊 / 🧬] EVNHCMC – Bà Rịa–Vũng Tàu:** 16 trạm 110 kV chưa chuyển sang không người trực. Chào gói "giám sát tối thiểu + mô hình nhiệt" theo kiến trúc v0.1. [W20]
3. **[🧬] Pleiku 2:** nay có đủ chất liệu cho one‑pager: kết quả TenneT (65–70% tải), quy tắc VVUQ, alarm policy, ánh xạ LN mở. Vẫn chưa có nguồn nêu đơn vị thực hiện DT. [W2]
4. **[📊] Thông điệp "trung lập hãng":** khi Camlin về Omterra, VTI có thể định vị là bên tích hợp đọc được dữ liệu của nhiều hãng qua IEC 61850. [W5]

## Rủi ro, mâu thuẫn & điều cần kiểm chứng

1. **Mâu thuẫn về "100% không người trực":** Tạp chí Công Thương 05/12 (bản tin 15/12) viết EVN đã chuyển toàn bộ TBA 110–220 kV, nhưng EVNHCMC ngày 13/10 mới đạt 88/113 trạm [W20]. Hai thời điểm khác nhau, khó hoàn tất 25 trạm trong chưa đầy 2 tháng. Không trích con số 100% toàn EVN trong hồ sơ chào hàng.
2. **Kết quả mô hình nhiệt là giả lập**, tổn hao là giả định. Cần ít nhất một bộ dữ liệu MBA 110 kV thật để có số dùng được với khách hàng.
3. **DGA policy v0.1 dựa chủ yếu vào một bài báo.** Chưa đọc được toàn văn Part II (cách tính ROC) và chưa đối chiếu bảng IEEE C57.104‑2019 gốc.
4. **LN của dự thảo PAS 90‑3** vẫn chỉ từ blog; không đưa vào HSMT hay cam kết kỹ thuật.
5. **Trạng thái các gói thầu** (Hòa Bình 2, Đồng Nai 2) dựa trên bài tháng 8; em không truy cập được muasamcong.
6. **Phạm vi pháp lý an ninh mạng** cho hệ giám sát trạm chưa rõ (xem checklist).
7. Nhận định không nguồn trong `BAO_CAO_3_NGAY.md` 04/12 (Qwen) vẫn ở trạng thái CHƯA KIỂM CHỨNG.

## Quyết định cần anh Khương duyệt

1. **Cung cấp một bộ dữ liệu MBA 110 kV thật** (nhiệt dầu, dòng tải, nhiệt môi trường, 2–4 tuần, kèm biên bản FAT heat‑run nếu có; có thể ẩn danh). Đây là điều kiện để mô hình nhiệt đi tiếp.
2. **One‑pager Pleiku 2:** hạn 15/12 đã qua mà chưa có đầu mối. Em đề xuất chốt hạn **22/12**, gửi Ban KHCN EVNNPT trước, PTC3 sau. Anh duyệt đầu mối.
3. **Tiếp cận Gói 05 Hòa Bình 2** qua nhà cung cấp kháng điện; nhờ anh cho tra muasamcong xem HSMT đã phát hành chưa.
4. **Mua bài CIGRE A2‑10270** (30 €) ngay. Hai bài đề xuất 13/12 (A2‑11862, A2‑11095) vẫn chờ duyệt; tổng 3 bài là 90 € (hội viên 60 €).
5. **Đóng GĐ1 DT ngày 27/12** thay vì 20/12 để hoàn thiện 4 bản nháp sau góp ý; không ảnh hưởng mốc GĐ3 (25/01/2027).
6. **Kích hoạt 📡 Monitoring** (đề xuất lần 5): alarm policy và PD đầu cáp thực chất đã là việc của module này. 🩺 và 🔋 giữ standby; chưa có lý do mở module mới.

## Kế hoạch 3 ngày tới (17–19/12/2026)

**🧬 Digital Twin**
- *physics:* alarm policy v0.2 (ROC, ngưỡng C₂H₂, đối chiếu IEEE C57.104‑2019); thêm chuyển mạch ONAN/ONAF vào mô hình nhiệt.
- *substation:* parse một file SCL mẫu thành topology theo khung CoMPAS, bổ sung OLTC.
- *standards:* kiểm lại bảng LN v0.2 với bản TR 61850‑90‑3:2016 đầy đủ nếu kho có.
- *data_ai:* cold‑start ladder 1 trang, thêm quy tắc "dải tải khi hiệu chỉnh".
- *ot_cyber:* đọc phần còn lại của Nghị định 333/2026; tìm văn bản phân cấp độ cho SCADA/TBA.
- *benchmark:* bảng so sánh utility (TenneT, APG, Hydro‑Québec, KEPCO, State Grid).

**📊 Thị trường**
- *tender_analyst:* theo dõi HSMT Hòa Bình 2, kết quả Đồng Nai 2, gói SCADA Krông Buk; mốc Quảng Trạch III 24/12.
- *competitor_watch:* hồ sơ EDH và Công ty CP Hệ thống kỹ thuật ứng dụng; theo dõi việc hoàn tất Omterra – Camlin.
- *vn_market:* hoàn thiện bản đồ khách hàng trước 31/12, bổ sung EVNHANOI.

## Nguồn

- [W1] PyPI – transformer-thermal-model (Alliander, MPL‑2.0) – https://pypi.org/project/transformer-thermal-model/
- [W2] e‑cigre – A2‑10270 (2026) Dynamic Transformer Rating, TenneT – https://www.e-cigre.org/publications/detail/a2-10270-2026-dynamic-transformer-rating-dtr-on-large-three-winding-power-transformers-in-the-transmission-grid-of-the-netherlands.html
- [W3] Das & Grisaru – Beyond fixed limits, Part I (toàn văn, Hrčak) – https://hrcak.srce.hr/file/501125
- [W4] Báo Đấu thầu – Trạm cắt 500 kV Hòa Bình 2 (27/08/2026) – https://baodauthau.vn/du-an-tram-cat-500-kv-hoa-binh-2-gan-1876-ty-dong-nha-thau-rong-cua-canh-tranh-post206030.html
- [W5] Baker McKenzie – Siemens Energy acquisition of Camlin Group (06/2026) – https://www.bakermckenzie.com/de/newsroom/2026/06/siemens-energy-acquisition-of-camlin-group
- [W6] Power Engineering – Siemens Energy, Siemens Gamesa unite under Omterra (01/12/2026) – https://www.power-eng.com/energy-storage/siemens-energy-gamesa-omterra-rebranding-power/
- [W7] e‑cigre – A2‑11987 (2026) Grid load optimization with transformer thermal digital twin – https://www.e-cigre.org/publications/detail/a2-11987-2026-grid-load-optimization-with-transformer-thermal-digital-twin.html
- [W8] Transformer Technology – DGA Monitoring Alarm Strategies (GE Vernova) – https://transformer-technology.com/article-hub/navigating-the-complexities-of-dga-monitoring-alarm-strategies/
- [W9] CoMPAS (LF Energy) – CIM 61850 mapping – https://www.github.com/com-pas/compas-architecture/blob/main/CIM_61850_MAPPING.md
- [W10] e‑cigre – B3‑12207 (2026) Digital twin for operational optimization of HV substations – https://www.e-cigre.org/publications/detail/b3-12207-2026-digital-twin-for-operational-optimization-of-high-voltage-electrical-substations.html
- [W11] CIGRE – Special Report SC B3, Session 2026 – https://session.cigre.org/fileadmin/cru-1781386573/Session_2026/Special_reports/B3_2026_Special_Report.pdf
- [W12] iTeh – IEC 61850‑7‑4:2010 (bản xem trước) – https://cdn.standards.iteh.ai/samples/14993/a66bf05a8f56455fb3d04e5418529745/IEC-61850-7-4-2010.pdf
- [W13] ANSI Webstore – preview IEC TR 61850‑90‑3:2016 – https://webstore.ansi.org/preview-pages/IEC/preview_iec61850-90-3%7Bed1.0%7Den.pdf
- [W14] Netted Automation – IEC 61850‑90‑3 (06/08/2026) – https://blog.nettedautomation.com/2026/08/iec-61850-90-3-using-iec-61850-for.html
- [W15] Thư viện Pháp luật – Nghị định 333/2026/NĐ‑CP (bản tiếng Anh) – https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Decree-333-2026-ND-CP-elaborating-on-Law-on-Cybersecurity/726903/tieng-anh.aspx
- [W16] Thư viện Pháp luật – Cấp độ hệ thống thông tin từ 01/07/2026 – https://thuvienphapluat.vn/hoi-dap-phap-luat/co-may-cap-do-he-thong-thong-tin-tu-172026-138080672.html
- [W17] CIGRE – Special Report SC A2, Session 2026 (V2) – https://session.cigre.org/fileadmin/cru-1781386573/Session_2026/Special_reports/A2_2026_Special_ReportV2.pdf
- [W18] Nông nghiệp & Môi trường – EVNNPC đổi mới sáng tạo và công nghệ số (27/05/2026) – https://nongnghiepmoitruong.vn/evnnpc-doi-moi-sang-tao-va-cong-nghe-so-d813384.html
- [W19] EVN – EVNNPC: 110 kV substations expected to add about 2,600 MVA in 2026 – https://en.evn.com.vn/d/en-US/news/EVNNPC-110kV-substations-expected-to-add-about-2600MVA-in-2026-60-202-501240
- [W20] Báo Đấu thầu – Công ty Lưới điện Cao thế TP.HCM (15/10/2026) – https://baodauthau.vn/cong-ty-luoi-dien-cao-the-tp-ho-chi-minh-no-luc-phan-dau-hoan-thanh-nhiem-vu-2026-post210014.html
- [W21] Nhân Dân – EVNSPC chủ động kịch bản bảo đảm điện 2027 (13/11/2026) – https://nhandan.vn/post-1002384.html
- [W22] EVN – EVNCPC: 21 dự án 110 kV tại Đà Nẵng (06/08/2026) – https://en.evn.com.vn/d/en-US/news/EVNCPC-to-implement-21-110kV-power-grid-projects-in-Da-Nang-City-during-2026-2030-60-163-501608
- [W23] Báo Đấu thầu – Gói 10 TBA 500 kV Bắc Ninh (13/11/2026) – https://baodauthau.vn/cong-ty-he-thong-ky-thuat-ung-dung-trung-goi-thau-vat-tu-thiet-bi-dien-98-ty-dong-post212696.html
- [W24] Báo Đấu thầu – TBA 500 kV Đồng Nai 2 (19/08/2026) – https://baodauthau.vn/du-an-tram-bien-ap-500kv-dong-nai-2-va-duong-day-dau-noi-nong-canh-tranh-tai-nhieu-goi-thau-thiet-bi-post205355.html
- [W25] Báo Đấu thầu – EDH trúng gói 129 tỷ đồng (23/04/2026) – https://baodauthau.vn/edh-trung-goi-thau-thiet-bi-tram-bien-ap-129-ty-dong-tai-evnnpt-post197692.html
- [W26] GreentechLead – Top grid digital twin platforms (03/12/2026) – https://greentechlead.com/power/top-grid-digital-twin-software-platforms-in-2027-customers-projects-and-implementation-challenges-56923
- [W27] Báo Đấu thầu – Nhà thầu nội chiếm ưu thế tại các gói BESS (21/10/2026) – https://baodauthau.vn/nha-thau-noi-chiem-uu-the-tai-cac-goi-thau-bess-post210524.html
