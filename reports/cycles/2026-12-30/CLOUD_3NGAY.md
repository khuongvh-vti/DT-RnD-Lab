# Báo cáo tuần Phòng nghiên cứu phát triển – 30/12/2026

Phòng nghiên cứu phát triển · Phiên tự động sáng Thứ 4 · Kỳ 24–30/12/2026 · Người viết: Minh – Trưởng phòng (Claude)

Quy ước: **[Cn]/[Mn]/[Rn]** có nguồn · **[MP]** mô phỏng của phòng · **[SL]** suy luận. Mức đọc: TV toàn văn · MP-1 một phần · TT tóm tắt · TC thứ cấp. Hạng case theo quy định chung mục 4.

Giả định của phiên (không có người theo dõi):
- Báo cáo trước: `claude/bao-cao-tuan-2026-12-23.md` và `reports/cycles/2026-12-23`. Báo cáo này chỉ nêu điều mới từ 24/12.
- Hồ sơ đề tài vẫn không có mục "Thông tin cần anh Khương"; coi như anh chưa điền gì. Hai quyết định tuần trước chưa có lệnh, nên em giữ lại.
- Đã dùng khoảng 49/60 lần gọi web: CSV khoảng 24, động cơ khoảng 22, rung 1, còn lại tra chung. Các trang doaj.org, scdljs và manualshive vẫn không đọc được.
- Digital Twin tạm dừng. Không có nội dung DT.

---

## 1. Tóm tắt

1. **CSV – mô phỏng [MP] cho thấy H2 có hai điểm yếu phải xử lý trước khi đưa vào sản phẩm.** (a) CSV 4 đoạn (500 kV): ẩm 50% ở một đoạn cho H2 = 0,80, **trên ngưỡng 0,75, tức bỏ sót**. (b) Nhiễu pha bên 5% làm H2 của CSV khỏe tụt xuống 0,48–0,69, **tức báo ẩm giả**, nếu không hiệu chuẩn tại chỗ. Hiệu chuẩn H2 lúc lắp đặt giảm được lỗi này, nhưng vùng khỏe (0,82–1,17) và vùng ẩm 50% (0,49–0,79) vẫn sát nhau.
2. **CSV – có bằng chứng độc lập cho tiền đề của H2.** Tridelta (Đức) đổ nước vào CSV trong phòng thí nghiệm: dòng đỉnh tăng lên trên 14 mA sau khi gia nhiệt 40 °C, còn dòng điện trở hài bậc 3 gần như không đổi (khoảng 140 µA so với 130 µA khi khô) [C60]. Nghĩa là thiết bị chỉ dùng B2 sẽ bỏ sót ẩm. Hạng C (nguồn của hãng, thử trong phòng thí nghiệm).
3. **CSV – POWERGRID (Ấn Độ) đưa chỉ số THD dòng rò ra CIGRE 2026** (A3-10267) [C61]. Mô phỏng của phòng [MP] cho thấy THD dòng tổng hầu như không đổi khi ẩm dưới 400% và bị 1% hài lưới lấn át. Kết luận: THD chỉ bắt được ẩm nặng, không thay được H2. Ý tưởng này cũng **không làm H2 mất tính mới thêm**.
4. **CSV – tiêu chuẩn TQ mới: JB/T 10492-2025** (thiết bị giám sát CSV ô-xít kim loại), ban hành 09/05/2025, hiệu lực 01/11/2025, thay bản 2011 [C62]. Đây là tiêu chuẩn sản phẩm mà hàng TQ sẽ ghi trong catalog.
5. **Động cơ – có đối thủ trực tiếp cho DCL: GE Vernova AIS Smart Disconnector (bộ SWatch)** đo dòng, áp, thời gian thao tác và số lần thao tác của động cơ DCL, kèm nhiệt độ tiếp điểm, góc nghiêng, IEC 61850, lắp được cho trạm cũ [M46]. Thêm IEEE C57.131-2024 (có bao gồm cơ cấu truyền động động cơ của OLTC) [M47]. **Vẫn 0 case A phát hiện sớm bằng dòng/công suất động cơ.**

---

## 2. Quyết định cần anh ra lệnh

| # | Quyết định | Đề xuất | Lý do | Hạn |
|---|---|---|---|---|
| 1 | Mua IEC 60099-5:2018 (Ed 3) | **Mua ngay** | Annex D là căn cứ của R1–R4. Tuần này mô phỏng cho thấy phải xem kỹ cách IEC xử lý nhiễu pha bên và quy đổi. Ed 4 chưa có ngày ban hành [C54] | 15/01/2027 |
| 2 | Tìm một bộ OLTC cũ (kèm tủ truyền động) làm bệ thử | **Cho phép tìm**, ưu tiên máy thanh lý của khách quen | Sau 3 tuần tìm vẫn 0 case A phát hiện sớm bằng động cơ trên tài liệu công khai. Bệ thử là đường duy nhất có bằng chứng trong 2027 | 31/01/2027 |

Không có quyết định mới. Hai việc trên đã nêu từ 18/12, chưa có lệnh.

---

## 3. Kết quả mới theo từng đề tài

### 3.1 Đề tài chính 1 – Dòng rò điện trở chống sét van

**a) Mô phỏng mở rộng [MP]** (`reports/cycles/2026-12-30/csv_sim_nsec_h5.py`). Mô hình mới: N đoạn nối tiếp, mỗi đoạn C // R(u), α = 8; ẩm là nhánh tuyến tính ở đoạn 1; field probe lý tưởng; phân bố áp đều (chưa có điện dung ký sinh xuống đất).

*CSV nhiều đoạn, ẩm hoặc lão hóa ở đoạn 1:*

| Số đoạn | Ẩm 50% | Ẩm 100% | Ẩm 200% | Lão hóa đoạn 1 × 3 |
|---|---|---|---|---|
| 1 (≈110 kV) | tham chiếu +97%, H2 0,51 | +193%, 0,34 | +387%, 0,21 | +200%, 1,00 |
| 2 (≈220 kV) | +48%, 0,67 | +97%, 0,51 | +195%, 0,34 | +94%, 0,98 |
| 4 (≈500 kV) | +24%, **0,80** | +49%, 0,67 | +97%, 0,51 | +45%, 0,98 |

- Tín hiệu ẩm giảm theo số đoạn đúng như dự báo tuần trước [SL]. Với 4 đoạn, ẩm 50% **không vượt ngưỡng 0,75**.
- Lão hóa một đoạn vẫn giữ H2 khoảng 1, nhưng tín hiệu tham chiếu áp chỉ còn +45%.
- **Hệ quả cho thiết kế:** với CSV 500 kV, H2 chỉ bắt được ẩm từ khoảng 100% trở lên ở một đoạn. Kênh nhiệt (R6) vẫn bắt buộc. Thị trường đầu tiên vẫn là 110 kV.

*B2 dùng hài bậc 5 thay bậc 3 (lưới có 3% bậc 3 và 2% bậc 5, quét pha):* H2 khi khỏe: bậc 3 là 0,99–1,04; bậc 5 là 0,95–1,23. Ẩm 50%: bậc 3 là 0,45–0,56; bậc 5 là 0,47–0,66. **Bậc 5 kém hơn bậc 3** trong mô hình này vì I_R bậc 5 nhỏ. Em bỏ ý dùng bậc 5 làm kênh chính (đã đưa vào kế hoạch từ 19/12 theo [C42]). Bậc 5 chỉ giữ làm chỉ số phụ.

*Nhiễu pha bên 5% cùng hài bậc 3 3%:* tham chiếu áp lệch +56% đến +87%, H2 của CSV khỏe tụt về 0,48–0,69, **báo ẩm giả**. Nếu hiệu chuẩn H2 lúc lắp đặt (coi CSV mới lắp là khỏe): khỏe 0,82–1,17, ẩm 50% 0,49–0,79. Hai vùng gần chạm nhau.
- **Hệ quả cho thiết kế (yêu cầu mới R11):** H2 phải chuẩn hóa theo giá trị lúc lắp đặt; phải bù nhiễu pha bên (cách bù cần đọc trong IEC 60099-5 Annex D); ngưỡng H2 đề xuất đổi thành **0,8 lần giá trị lúc lắp đặt**, chỉ dùng khi hài bậc 3 ≤ 3%. Chưa phải cam kết; chờ bệ thử.

*THD dòng tổng (ý của POWERGRID [C61]):* CSV khỏe 4,2%; ẩm 50–100% vẫn 4,2%; ẩm 400% 3,7%; lão hóa × 3 là 12,5%. Với 1% hài lưới, THD dao động 1,8–7,1% chỉ do góc pha. **Hệ quả:** THD không phát hiện được ẩm nhẹ; không dùng.

**b) Bằng chứng ngoài cho tiền đề H2** [C60] (Raschke, Tridelta Meidensha; INMR, bản biên tập từ bài VDE ETG 2018 [C63]):
- Thử ẩm: đổ 4 cl nước vào CSV. Nhiệt độ phòng: dòng đỉnh khoảng 1000 µA, dòng điện trở khoảng 140 µA (khô: 130 µA). Sau 5 giờ ở 40 °C: dòng đỉnh trên 14 mA, dao động; dòng điện trở thay đổi ít.
- Thử suy giảm khối ZnO 4 giai đoạn: giai đoạn 3 dòng điện trở trên 500% danh định; giai đoạn 4 khoảng 900% kèm mất ổn định nhiệt.
- 30 thiết bị lắp hiện trường nhiều nước; mưa sương làm dòng đỉnh tăng ngắn hạn, dòng điện trở ít bị ảnh hưởng; bẩn vỏ sứ làm tăng dòng đỉnh, vỏ silicone không đổi; bù nhiệt độ bị sai khi nắng chiếu, khuyến nghị đo ban đêm.
- **Hệ quả cho thiết kế:** (1) xác nhận B2 mù với ẩm, đúng như H2 giả định; (2) **dòng đỉnh/dòng tổng lại là kênh thấy ẩm** khi ẩm đã nặng và nóng, nên giữ dòng tổng làm kênh phụ, không bỏ hẳn; (3) R3, R10: ưu tiên dữ liệu ban đêm và trời khô cho xu hướng.

**c) Itaipu: đã đọc lại toàn văn [C55].** Bài không gán tên hãng cho thiết bị A, B. Cả hai và máy chuẩn đều dùng B2. Thêm số mới: thiết bị A ở phòng thí nghiệm đo dòng tổng đỉnh 800 µA so với 701 µA của máy chuẩn, dòng điện trở 45 µA so với 52 µA. Tác giả chọn thiết bị B để triển khai rộng; thiết bị A cần cải tiến, và hãng của thiết bị A hỗ trợ kỹ thuật kém. **Bài học thương mại:** khách lớn chấm cả độ tin cậy truyền thông và hỗ trợ của hãng, không chỉ độ chính xác.

**d) Case Việt Nam.** Thêm 1 bài trong nước (ĐH Điện lực 2018, EMTP-RV, vị trí CSV 110 kV) [C64]: mô phỏng, không có dòng rò. Tìm tin sự cố CSV 220 kV trên báo: không ra case có số liệu. **Vẫn 0 case Việt Nam.**

### 3.2 Đề tài chính 2 – Giám sát động cơ OLTC, máy cắt, DCL

**a) Đối thủ mới cho DCL: GE Vernova AIS Smart Disconnector** [M46]. Bộ SWatch-M đo dòng, áp động cơ, thời gian thao tác, số lần thao tác, **không điều khiển DCL**. Thêm 3 cặp nhiệt tiếp điểm (−50 đến +200 °C, ±2 °C), góc nghiêng 3 trục (±90°, 0,1°), dòng rò bề mặt sứ (0–1 A), trạm thời tiết tùy chọn. Cổng SWatch-C: IEC 61850, DNP3, Modbus, GSM, Wi-Fi. Lắp mới hoặc retrofit. Không có số liệu hiện trường trong brochure. **Ý nghĩa:** sản phẩm C của VTI (module DCL) không còn khoảng trống "chưa ai làm". Điểm khác của VTI chỉ còn: công suất/mô-men thay vì chỉ dòng, một nền tảng cho OLTC + máy cắt + DCL, trung lập hãng.

**b) Case mới:**
- **CIGRE Serbia 2025, A2.05** [M48]: 2 sự cố cơ khí OLTC trong 2 năm, gãy tại chỗ yếu ở phần diverter/selector trong thùng MBA. Lỗi đã xác nhận khi mở máy. Bài **không** nói tới tín hiệu động cơ. Hạng A (lỗi đã xảy ra), mức đọc TT. Dùng cho chương 1: lỗi cơ khí OLTC nằm trong thùng, chỉ thấy khi mở máy, nên cần giám sát gián tiếp.
- **CIGRE 2026, A3-11664 (Thổ Nhĩ Kỳ)** [M49]: 4 case máy cắt đo cắt điện (DCRM, thời gian, hành trình, dòng cuộn cắt) tìm ra bánh răng lệch, khe hở hành trình, đóng chậm từng lúc, chốt hỏng, không cần tháo toàn bộ. Hạng B (chưa thấy biên bản tháo), mức đọc TC (qua Special Report).

**c) Tài liệu chưa xếp hạng (ghi nhận):** CIGRE 2026 A2-11095 (Bồ Đào Nha): giám sát OLTC bằng chữ ký điện + mạng Siamese, chỉ số mức nặng từ thời điểm và độ dài quá độ chuyển nấc; trang tóm tắt không nói đo dòng động cơ hay dòng MBA [M50]. Special Report A3 2026 còn có 12425 (Đức, đo thời gian và mô-men động cơ máy cắt bằng cảm biến quang) và 12306 (Malaysia, hệ giám sát máy cắt online kiểm chứng tại nhiều trạm) [M49]. Cần đọc toàn văn để xếp hạng.

**d) Tiêu chuẩn:** IEEE C57.131-2024, *Performance Requirements and Test Methods for Tap-Changers*, thay bản 2012; phạm vi gồm cơ cấu truyền động động cơ [M47]. Mức đọc: TC. Dùng cho chương 4 và yêu cầu kỹ thuật module OLTC.

**e) Việc chưa làm được:** yêu cầu bảo hộ US 9,704,661 (tìm 2 lượt không ra trang đọc được); thông số MR TAPMOTION ED (trang tài liệu chặn truy cập); bài OLTC Thành Đô [M42] (PDF rỗng); DL/T 574 (lượt tìm trả về sai tiêu chuẩn). Không có mô phỏng mới cho động cơ tuần này vì chưa có thông số thật.

### 3.3 Đề tài phụ – Rung MBA (chỉ ghi nhận)
- Không có tiêu chuẩn hoặc case mới. DL/T 1540-2026: 1 lượt tìm, chưa thấy toàn văn hay mục lục.

---

## 4. Tiêu chuẩn mới bổ sung

| Đề tài | Tài liệu | Năm / hiệu lực | Dùng cho | Mức đọc |
|---|---|---|---|---|
| CSV | **JB/T 10492-2025**, Monitoring devices for metal-oxide surge arresters (TQ) [C62] | Ban hành 09/05/2025, hiệu lực 01/11/2025; thay JB/T 10492-2011 | Tiêu chuẩn sản phẩm bộ giám sát CSV của hãng TQ; đối chiếu với datasheet đối thủ | Chỉ thấy thông tin |
| CSV | **DL/T 846.13** (thiết bị thử bộ giám sát CSV) [C65] | Năm cần đối chiếu | Kiểm định thiết bị đo; định nghĩa thuật ngữ | Chỉ thấy viện dẫn |
| CSV | DIN EN 60099-4:2025-06 (bản sửa lỗi, vẫn là IEC 60099-4:2014) [C66] | 06/2025, hiện hành | Xác nhận IEC 60099-4 Ed 3 (2014) vẫn là bản hiện hành tại châu Âu; **không tính là tiêu chuẩn mới** | Thông tin |
| Động cơ | **IEEE C57.131-2024** [M47] | 2024, thay 2012 | Yêu cầu, phương pháp thử OLTC và cơ cấu truyền động động cơ | TC |

**Tổng: CSV 21 tài liệu (0 TV) · Động cơ 18 tài liệu (0 TV) · Rung 8 (0 TV).**

---

## 5. Case study mới bổ sung

| Đề tài | # | Đối tượng | Kết quả | Mức đọc | Hạng |
|---|---|---|---|---|---|
| CSV | 23 | Tridelta Meidensha (Đức): thử ẩm, bẩn, suy giảm khối ZnO trong phòng thí nghiệm + 30 thiết bị hiện trường | Ẩm làm dòng đỉnh > 14 mA khi nóng, dòng điện trở gần như không đổi; suy giảm khối: dòng điện trở 500–900% [C60][C63] | MP-1 | C |
| CSV | 24 | POWERGRID, CSV EHV, CIGRE 2026 A3-10267 | CSV có điện trở cách điện thấp (đoạn trên) có THD dòng rò thấp bất thường so với CSV khỏe cùng ngăn; xác nhận bằng đo IR cắt điện [C61] | TT | B |
| Động cơ | 20 | CIGRE Serbia 2025, 2 OLTC | Gãy cơ khí phần diverter/selector; xác nhận khi mở máy; không có tín hiệu động cơ [M48] | TT | A (lỗi đã xảy ra) |
| Động cơ | 21 | CIGRE 2026 A3-11664, Thổ Nhĩ Kỳ, 4 máy cắt | Đo cắt điện tìm bánh răng lệch, chốt hỏng, đóng chậm [M49] | TC | B |

**Tổng sau tuần này:**
- CSV 24: **A 10 · B 6 · C 6 · D 1 · chưa xếp hạng 1**. 0 case Việt Nam có số liệu.
- Động cơ 21: **A 6 · B 6 · C 6 · chưa xếp hạng 3**. 0 case A phát hiện sớm bằng dòng/công suất động cơ; 0 case Việt Nam.
- Rung 7: **A 1 · B 4 · C 2**. Không đổi.

---

## 6. Tiến độ so với lộ trình

Giai đoạn 1 kết thúc 31/01/2027, còn khoảng 1 tháng.

| Đề tài | Cổng đi tiếp giai đoạn 1 | Hiện trạng 30/12 | Đánh giá |
|---|---|---|---|
| CSV | H1 đạt trên mô phỏng; có ≥ 1 nguồn OEM cảm biến | Mô phỏng 6.1 gần đủ: còn điện dung ký sinh xuống đất và sai số cảm biến. H2 phải sửa thành chỉ số chuẩn hóa lúc lắp đặt. OEM: chưa liên hệ | Mô phỏng đúng tiến độ; **OEM chậm** |
| Động cơ | Không vướng sáng chế; chi phí vật tư chấp nhận được | US 9,704,661 vẫn chưa đọc; CN113533841A chờ luật sư; giá vật tư chưa có nguồn | **Chậm**, nguy cơ trễ cổng |
| Rung | DL/T 1540-2026 toàn văn; Broadsens xác nhận | Không đổi | Đứng yên (đúng tỷ lệ 10%) |

---

## 7. Đối thủ và thị trường của đề tài

- **CSV:** Tridelta Meidensha có bộ giám sát đo dòng đỉnh + dòng điện trở hài bậc 3, đã thử 30 thiết bị hiện trường [C60]. Hãng TQ sẽ chứng nhận theo JB/T 10492-2025 [C62]. Itaipu chọn thiết bị theo độ chính xác **và** độ tin cậy truyền thông, hỗ trợ của hãng [C55].
- **Động cơ:** GE Vernova bán giám sát DCL retrofit có dòng động cơ, IEC 61850 [M46]. Ba đối thủ lớn nay đều có mảnh riêng: MR (OLTC), Dynamic Ratings (OLTC, máy cắt), GE Vernova (DCL). Chưa ai công bố một nền tảng trung lập cho cả ba loại thiết bị.
- Giá: không nguồn nào công bố. Không nêu giá.

---

## 8. Rủi ro và điều cần kiểm chứng

| Rủi ro / điều cần kiểm chứng | Mức | Xử lý |
|---|---|---|
| H2 báo ẩm giả khi có nhiễu pha bên, nếu không hiệu chuẩn tại chỗ [MP] | **Cao (mới)** | R11: chuẩn hóa H2 lúc lắp đặt; bù nhiễu pha bên theo IEC 60099-5 (cần đọc); kiểm chứng trên bệ thử 3 pha |
| CSV 4 đoạn: ẩm 50% một đoạn không qua ngưỡng H2 [MP] | Cao | Kênh nhiệt bắt buộc; không chào H2 cho 500 kV |
| Thiết bị chỉ B2 bỏ sót ẩm [C60] | Cao (đã xác nhận ngoài) | Giữ dòng tổng làm kênh phụ; H2 là điểm khác biệt |
| GE Vernova đã có giám sát DCL retrofit [M46] | Trung bình | Sản phẩm C phải khác bằng mô-men và nền tảng chung; hạ ưu tiên C xuống sau B |
| US 9,704,661 chưa đọc yêu cầu bảo hộ (tuần thứ 3) | Trung bình | Chuyển cho luật sư sở hữu trí tuệ khi có lệnh giai đoạn 2; phòng ngừng tìm |
| Mô hình CSV chưa có điện dung ký sinh xuống đất | Trung bình | Thêm vào mô phỏng tuần tới |

---

## 9. Kế hoạch tuần tới (31/12/2026 – 06/01/2027)

| Đề tài | Việc | Kết quả mong đợi |
|---|---|---|
| CSV | Thêm điện dung ký sinh xuống đất và sai số CT/probe (±1%, ±0,2°) vào mô phỏng; thử thuật toán bù nhiễu pha bên bằng so 3 pha | Chốt R11 và giới hạn H2 cho 220 kV |
| CSV | Viết đặc tả kỹ thuật OEM cảm biến (dải, sai số, chịu xung) dựa trên Itaipu, T/QGCML 2928, JB/T 10492 | Bản nháp gửi được cho 2–3 nhà cung cấp |
| CSV | Tìm toàn văn CIGRE A3-10267 và bài VDE 2018 của Tridelta | Số liệu THD, ngưỡng; xác nhận hạng |
| Động cơ | Đọc toàn văn CIGRE A2-11095, A3-12425, A3-12306 (nếu mở được) | Xếp hạng case; xem có đo dòng động cơ không |
| Động cơ | Lập danh mục vật tư module v0.1 có nguồn giá công khai (Hall, ADC, IEPE) | Đáp ứng cổng "chi phí vật tư" |
| Động cơ | Mô phỏng OLTC dùng thông số động cơ trong IEEE C57.131 hoặc catalog động cơ hộp số công nghiệp cùng dải | Thay tham số giả định |
| Rung | Theo dõi DL/T 1540-2026 | Toàn văn hoặc mục lục |

---

## 10. Nhật ký phản biện của phiên

| # | Vai | Câu hỏi | Trả lời | Đã sửa |
|---|---|---|---|---|
| 1 | Khoa học | Mô hình 4 đoạn chia áp đều có lạc quan quá không? | Có. Điện dung ký sinh làm đoạn trên chịu áp cao hơn, có thể làm tín hiệu yếu hơn hoặc mạnh hơn tùy đoạn ẩm | Ghi giới hạn; đưa vào kế hoạch |
| 2 | Khoa học | Nhiễu pha bên mô hình bằng 5% dòng dung của pha −120° có hợp lý? | Là giả định; cùng mức với mô phỏng 18/12. Hài bậc 3 cùng thứ tự không nên cộng thẳng vào kênh đo | Kết luận ghi "cần bệ thử 3 pha" |
| 3 | Đo lường | Bỏ hài bậc 5 có vội không? | Chỉ trong mô hình α = 8, probe lý tưởng. Đủ để không ưu tiên | Giữ làm chỉ số phụ |
| 4 | Tiêu chuẩn | JB/T 10492-2025 có đọc nội dung? | Không, chỉ thấy thông tin ban hành và thay thế | Mức đọc "chỉ thấy thông tin" |
| 5 | Tiêu chuẩn | DIN EN 60099-4:2025-06 có phải bản IEC mới? | Không, vẫn IEC 60099-4:2014 | Không tính vào tổng |
| 6 | Khoa học | Kết luận "THD không dùng được" có mâu thuẫn với POWERGRID? | Không hẳn: POWERGRID thấy THD thấp ở CSV IR thấp, tức rò nặng; mô phỏng cũng thấy THD giảm khi ẩm 400% | Câu chữ: "chỉ bắt ẩm nặng" |
| 7 | Hạng bằng chứng | Case Tridelta là tài liệu của hãng, sao không xếp D? | Có số liệu thí nghiệm cụ thể, đăng trên INMR/VDE; nhưng do hãng thực hiện | Xếp C, ghi rõ nguồn là hãng |
| 8 | Hạng bằng chứng | Case Serbia hạng A có giúp đề tài động cơ? | Chỉ cho chương 1 (nhu cầu); không chứng minh phương pháp | Ghi rõ "không có tín hiệu động cơ" |
| 9 | Giám đốc kinh doanh | GE Vernova có làm hỏng sản phẩm C? | Làm hẹp khoảng trống. Khách đã có nhiều hãng DCL vẫn cần bộ trung lập | Hạ ưu tiên C, giữ B (OLTC) là sản phẩm online đầu tiên |
| 10 | Hội đồng | Động cơ có tiến bộ thật không? | Ít. 3 tuần không đọc được US 9,704,661 | Đề nghị chuyển việc này cho luật sư, phòng thôi tìm |

---

## Nguồn

- [C54] DKE, dự án IEC 60099-5 Ed 4 – https://din.de/en/getting-involved/standards-committees/dke/projects/wdc-proj:din21:383887620
- [C55] dos Santos và cộng sự (Itaipu Binacional), INMR 2026 – https://www.inmr.com/comparative-evaluation-of-monitoring-systems-for-surge-arresters/
- [C60] Raschke (Tridelta Meidensha), Practical Experience with State-of-the-Art Surge Arrester Monitoring Devices, INMR – https://www.inmr.com/?p=50323
- [C61] Srivatsa, Sharat C (POWERGRID), CIGRE 2026 A3-10267 – https://www.e-cigre.org/publications/detail/a3-10267-2026-novel-method-of-assessment-of-healthiness-of-ehv-lightning-arrestors-using-total-harmonic-distortion-analysis-of-leakage-current.html
- [C62] JB/T 10492-2011 và bản thay thế 2025 – https://www.chinesestandard.net/Related.aspx/JBT10492-2011
- [C63] Raschke, VDE ETG Hochspannungstechnik 2018 – https://www.vde-verlag.de/proceedings-de/454807059.html
- [C64] Đặng Thu Huyền, ĐH Điện lực 2018 – https://vjol.info.vn/TCDHDL/article/download/35902/29301
- [C65] T/QGCML 2928-2024 (viện dẫn DL/T 846.13, JB/T 10492) – https://www.ttbz.org.cn/Home/PdfFileStreamGet/c3QsMTAwOTQ3
- [C66] DIN EN 60099-4:2025-06 – https://www.dinmedia.de/en/standard/din-en-60099-4/391849165
- [M46] GE Vernova, AIS Smart Disconnector Brochure – https://www.gevernova.com/electrification/sites/default/files/2026-08/AIS-Smart-Disconnector-Brochure.pdf
- [M47] IEEE C57.131-2024 (ANSI Webstore) – https://webstore.ansi.org/standards/ieee/ieeec571312024
- [M48] Filipović, Antonić, Spremić, CIGRE Serbia 2025, A2.05 – https://doi.ub.kg.ac.rs/?p=101727
- [M49] CIGRE Session 2026, A3 Special Report – https://session.cigre.org/fileadmin/cru-1781386573/Session_2026/Special_reports/A3_2026_Special_ReportV2.pdf
- [M50] Abrantes và cộng sự, CIGRE 2026 A2-11095 – https://www.e-cigre.org/publications/detail/a2-11095-2026-artificial-intelligence-enhanced-online-condition-monitoring-of-on-load-tap-changers-in-power-transformers-based-on-electrical-signature.html
- Tham khảo chung: CIGRE 2024 A2 Special Report (không có bài về dòng động cơ OLTC) – https://session.cigre.org/fileadmin/cru-1725973228/user_upload/A2_2024_Special_Report.pdf

Mã mô phỏng: `reports/cycles/2026-12-30/csv_sim_nsec_h5.py`.

Minh – Trưởng phòng nghiên cứu phát triển (Claude)
