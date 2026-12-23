# Báo cáo tuần Phòng nghiên cứu phát triển – 23/12/2026

Phòng nghiên cứu phát triển · Phiên tự động sáng Thứ 4 · Kỳ 17–23/12/2026 · Người viết: Minh – Trưởng phòng (Claude)

Quy ước: **[Cn]/[Mn]/[Rn]** có nguồn · **[MP]** mô phỏng của phòng · **[SL]** suy luận. Mức đọc: TV toàn văn · MP-1 một phần · TT tóm tắt · TC thứ cấp. Hạng case theo quy định chung mục 4.

Giả định của phiên (không có người theo dõi):
- Báo cáo gần nhất là `claude/bao-cao-tien-do-2026-12-19.md` (hồ sơ v1.1). Trong repo, báo cáo gần nhất là `reports/cycles/2026-12-16`. Báo cáo này chỉ nêu điều mới kể từ 19/12.
- Hồ sơ không có mục "Thông tin cần anh Khương"; coi như anh chưa điền gì mới.
- Đã dùng 56/60 lần gọi web: CSV khoảng 25, động cơ khoảng 29, rung MBA 2. Nhiều trang doaj.org, scdljs và bản PDF sáng chế USPTO không đọc được trong tuần này, nên một số việc của kế hoạch chưa xong (ghi rõ ở mục Tiến độ).
- Digital Twin tạm dừng theo lệnh anh. Không có nội dung DT trong báo cáo này.

---

## 1. Tóm tắt

1. **CSV – IEC 60099-5 đang được soạn lại thành Ed 4** (DKE bắt đầu dự án 28/08/2024, đi cùng IEC 60099-4 Ed 4 và IEC/IEEE 60099-11 Ed 1) [C54]. Ed 4 chưa có ngày ban hành. Em vẫn đề nghị mua Ed 3:2018 ngay, vì Annex D là thứ phòng cần bây giờ.
2. **CSV – mô phỏng mở rộng [MP]: ngưỡng H2 khoảng 0,75 tách được ẩm và hài lưới đến 5%** với CSV một đoạn. Với CSV hai đoạn, ẩm ở một đoạn chỉ cho tín hiệu bằng khoảng một nửa. Kết quả này hợp với nhận định của các nguồn TQ [C34][C53] và củng cố quyết định ưu tiên CSV 110 kV một đoạn.
3. **CSV – case mới quan trọng: Itaipu Binacional (06/2026)** so sánh 2 bộ giám sát online thương mại với máy đo B2 [C55]. Dòng tổng khớp tốt. Dòng điện trở lệch lớn: một thiết bị đọc 9–15 µA trong khi máy B2 đọc khoảng 37 µA. Nghĩa là **thiết bị trên thị trường đang đo dòng điện trở chưa đáng tin**. Đây là cơ hội cho dịch vụ đo đối chứng của VTI, đồng thời là rủi ro nếu VTI OEM phần cứng chưa kiểm chứng.
4. **Động cơ – sáng chế CN113533841A (đo công suất động cơ DCL, so với đường chuẩn) có sự kiện "bác đơn sau công bố"** trên Google Patents, nhưng trang vẫn ghi "Pending" [M38]. Nếu bị bác thật, rủi ro cho R7 giảm. Cần luật sư đối chiếu.
5. **Động cơ – tuần này không có case hạng A mới.** Vẫn 0 case A phát hiện sớm bằng dòng/công suất động cơ; vẫn 0 case Việt Nam. Thêm IEEE C37.10.1-2018 (đang hiệu lực, đang có dự án sửa) vào bảng tiêu chuẩn [M43].

---

## 2. Quyết định cần anh ra lệnh

| # | Quyết định | Đề xuất | Lý do | Hạn |
|---|---|---|---|---|
| 1 | Mua IEC 60099-5:2018 (Ed 3) | **Mua ngay** | Annex D (B1, B2, quy đổi) là căn cứ của R1–R4. Ed 4 mới ở giai đoạn soạn, chưa có ngày ban hành [C54]. Chờ Ed 4 sẽ trễ giai đoạn 2 | 15/01/2027 |
| 2 | Tìm một bộ OLTC cũ (kèm tủ truyền động) làm bệ thử | **Cho phép tìm**, ưu tiên máy thanh lý của khách quen | Là con đường khả thi duy nhất để có bằng chứng hạng A/C cho động cơ trong 2027. Bệ thử bắt đầu 02/2027 | 31/01/2027 |

Không có quyết định mới ngoài hai việc trên (đều đã nêu từ 18/12).

---

## 3. Kết quả mới theo từng đề tài

### 3.1 Đề tài chính 1 – Dòng rò điện trở chống sét van

**a) Mô phỏng 6.1 mở rộng [MP]** (`reports/cycles/2026-12-23/csv_sim_b2_h2.py`). Mô hình: khối ZnO C // R(u) phi tuyến, I_C đỉnh 1 mA, I_R đỉnh 0,12 mA; B2 dùng field probe lý tưởng, hiệu chuẩn lúc khỏe; chỉ số H2 = I_R(B2) / I_R(tham chiếu áp).

*Quét α (một đoạn):*

| α | H2 khi ẩm (nhánh tuyến tính = 100% I_R) | H2 khi lão hóa (I_R × 2) |
|---|---|---|
| 5 | 0,38 | 1,00 |
| 8 | 0,34 | 1,00 |
| 12 | 0,30 | 1,00 |
| 20 | 0,26 | 1,00 |
| 30 | 0,22 | 1,00 |

*Hài bậc 3 lưới, quét 12 góc pha (α = 8):*

| Hài bậc 3 | H2 khi khỏe | H2 khi ẩm 50% |
|---|---|---|
| 1% | 0,97–1,02 | 0,47–0,54 |
| 3% | 0,91–1,07 | 0,41–0,61 |
| 5% | 0,85–1,11 | 0,34–0,67 |

*CSV hai đoạn, ẩm ở đoạn 1 (nhánh tuyến tính tính theo I_R của một đoạn):*

| Mức rò | Hai đoạn: tham chiếu áp / H2 | Một đoạn: tham chiếu áp / H2 |
|---|---|---|
| 50% | +48% / 0,68 | +97% / 0,51 |
| 100% | +96% / 0,51 | +193% / 0,34 |
| 200% | +192% / 0,34 | +387% / 0,21 |

Đọc kết quả:
- Kết luận H2 không phụ thuộc α trong dải 5–30. Ẩm luôn kéo H2 xuống, lão hóa giữ H2 = 1.
- Với hài đến 5%, khỏe không xuống dưới 0,85, ẩm 50% không vượt 0,67. **Ngưỡng H2 khoảng 0,75** tách được hai nhóm. Bản 19/12 đề ≤ 0,7; nay đề xuất 0,75, chờ bệ thử.
- Hai đoạn: tín hiệu ẩm giảm khoảng một nửa. Ẩm nhẹ (50%) ở một đoạn gần ngưỡng. Suy luận [SL]: với CSV 4 đoạn (500 kV), tín hiệu còn khoảng 1/4, nên đo điện đơn thuần dễ bỏ sót. Kênh nhiệt bắt buộc cho CSV nhiều đoạn là đúng.
- Giới hạn: field probe lý tưởng, không có nhiễu pha bên, không có phân bố điện áp không đều do điện dung ký sinh. Kết quả dùng để chọn ngưỡng ban đầu, không dùng làm cam kết.

**b) Kiểm chứng độ đúng của thiết bị thương mại (Itaipu, 2026)** [C55]. Phòng thí nghiệm (CSV 60 kV, đặt 40 kV): dòng tổng của thiết bị B là 486 µA so với 490–496 µA của các máy chuẩn. Dòng điện trở: thiết bị B 9–15 µA, máy B2 khoảng 37 µA, phân tích dao động ký 11–17 µA. Hiện trường 240 kV và 420 kV: thiết bị A có sai lệch chưa giải thích được và hay mất kết nối. Bài không gắn tên hãng cho thiết bị A, B.
- **Hệ quả cho thiết kế:** cần một quy trình kiểm chứng dòng điện trở có nhiều phương pháp chuẩn (B2, tham chiếu áp, dao động ký). Cùng một CSV, các phương pháp cho kết quả lệch nhau 2–3 lần ở mức chục µA.
- **Hệ quả cho thương mại:** củng cố Sản phẩm 1 (dịch vụ đo, xếp hạng). Không chọn OEM phần cứng khi chưa tự thử độ chính xác dòng điện trở.

**c) Tìm case Việt Nam.** Đã đọc 3 bài trong nước (TNU 2022, ĐH Điện lực 2024, ĐH Công nghiệp Hà Nội 2020). Cả ba là mô phỏng quá điện áp hoặc chống sét đường dây, **không có số liệu dòng rò hay case hỏng CSV** [C57]. Kết luận tuần này: vẫn chưa thấy case Việt Nam công khai có số liệu.

**d) Toàn văn [C33][C34][C36].** Chưa đọc được: doaj.org trả lỗi trong phiên này. Chưa có số µA trước/sau.

### 3.2 Đề tài chính 2 – Giám sát động cơ OLTC, máy cắt, DCL

**a) Sáng chế.**
- **CN113533841A** (Cục cung điện Hồng Hà, Lưới điện Vân Nam; số đơn CN202110640229.1) [M38]. Yêu cầu bảo hộ 1: đo dòng 2 pha (kẹp CT) và điện áp dây tại contactor, khi dòng > 0,1 A thì ghi, tính công suất, vẽ công suất theo thời gian, so với đường lúc cơ khí bình thường. Tỉ số công đóng/cắt chỉ ở yêu cầu phụ thuộc 4 (DCL tay gập). Trang ghi "Pending" nhưng có sự kiện "bác đơn sau công bố". **Cần luật sư xác nhận tình trạng.** Ý nghĩa: R7 của VTI trùng gần như hoàn toàn với yêu cầu 1; nếu đơn bị bác thì tại TQ không vướng. Tại Việt Nam: vẫn chưa tra.
- **US 9,704,661:** PDF của USPTO không có lớp chữ, Google Patents không truy cập được trong phiên. Yêu cầu bảo hộ **chưa đọc**. Vẫn mở.

**b) Tiêu chuẩn mới:** IEEE C37.10.1-2018, *Guide for the Selection of Monitoring for Circuit Breakers*, Active, duyệt 05/12/2018, phát hành 09/05/2019, thay bản 2000; đang có dự án sửa PC37.10.1 [M43]. Dùng cho: chọn thông số giám sát máy cắt theo kiểu hỏng (FMEA). Mức đọc: TC (trang IEEE). Chưa thấy nội dung về động cơ nạp lò xo.

**c) Tài liệu tổng quan mới:** Wetzer (DNV GL), Transformers Magazine 2019 [M44]: dẫn khảo sát CIGRE 2015, OLTC gây khoảng 30% sự cố MBA trạm ở châu Âu và khoảng 22% sự cố có cháy nổ. Bài nêu đo công suất/dòng động cơ phát hiện được ma sát, mất bôi trơn, lỗi nạp lò xo, nhưng **không có case hiện trường**. Dùng bổ sung chương 1.

**d) Case mới:** DCL GW4-126, Nam Kinh (State Grid Giang Tô + ĐH Hà Hải), 2025 [M45]: chẩn đoán kẹt, lỏng, lệch pha bằng rung, đúng > 97% trên lỗi tạo trên bệ thử. Hạng C. Không dùng dòng động cơ.

**e) Tìm case A phát hiện sớm.** 6 lượt tìm EN/ZH/VI, không thấy case mới. Bài OLTC Thành Đô 2024 [M42] vẫn không đọc được toàn văn. Thông số MR TAPMOTION ED vẫn chưa lấy được.

### 3.3 Đề tài phụ – Rung MBA (chỉ ghi nhận)
- **Case mới:** CEPRI (Viện NC Điện lực TQ), tin Khoa học Kỹ thuật nhật báo 26/10/2026 [R15]: đánh giá tại 10 trạm chuyển đổi HVDC; đo âm–rung mang điện trên vỏ MBA chuyển đổi, mỗi điểm ≥ 300 s; 8 trạm tìm 266 rủi ro (A 3, B 94, C 169); phát hiện bất thường bơm dầu ở 1 trạm. Hạng B (thiết bị thật, chưa thấy tháo xác nhận). Ghi chú: đơn vị đo gồm gia tốc RMS và dịch chuyển đỉnh-đỉnh, hợp với R4 của hồ sơ.
- Tiêu chuẩn: không có mới. DL/T 1540-2026 vẫn hiệu lực từ 26/12/2026 theo [R1]; chưa có toàn văn.

---

## 4. Tiêu chuẩn mới bổ sung

| Đề tài | Tài liệu | Năm / hiệu lực | Dùng cho | Mức đọc |
|---|---|---|---|---|
| CSV | **TCVN 8097-1** (tương đương IEC 60099-1:1999, CSV có khe hở, thay TCVN 5717:1993) [C56] | 2010 theo bản văn; một trang khác ghi 2012 → **cần đối chiếu** | Căn cứ Việt Nam; xác nhận phép thử chỉ là phóng điện, điện áp dư. Không có dòng rò hay dòng điện trở | MP-1 |
| CSV | **GB/T 11032-2020**, CSV ô-xít kim loại không khe hở (TQ) [C58] | Ngày 14/12/2020; tình trạng hiệu lực cần đối chiếu | Tiêu chuẩn sản phẩm TQ, đối chiếu với IEC 60099-4 | Chỉ thấy viện dẫn |
| CSV | **DL/T 393-2021**, quy trình thử nghiệm bảo dưỡng theo trạng thái thiết bị truyền tải (TQ) [C59] | Ban hành 22/12/2021, hiệu lực 22/03/2022, Valid; thay DL/T 393-2010 | Chu kỳ, tiêu chí thử MOA mang điện (chưa thấy nội dung) | Chỉ thấy thông tin |
| CSV | IEC 60099-5 **Ed 4** (dự án) [C54] | Bắt đầu 28/08/2024, chưa ban hành | Theo dõi để cập nhật khi ban hành | Thông tin dự án |
| Động cơ | **IEEE C37.10.1-2018** [M43] | Active; đang sửa (PC37.10.1) | Chọn thông số giám sát máy cắt | TC |

Không tìm thấy TCVN tương đương IEC 60099-4 hoặc IEC 60099-5. DL/T 574 (OLTC): 3 lượt tìm không ra trang có số hiệu đúng; chưa bổ sung.

**Tổng: CSV 19 tài liệu (0 TV) · Động cơ 17 tài liệu (0 TV) · Rung 8 (0 TV).**

---

## 5. Case study mới bổ sung

| Đề tài | # | Đối tượng | Kết quả | Mức đọc | Hạng |
|---|---|---|---|---|---|
| CSV | 22 | Itaipu Binacional (Brazil), 2024–2026: CSV 240 kV, 420 kV, GIS 444 kV; 2 bộ giám sát online thương mại so với máy B2 | Dòng tổng khớp; dòng điện trở lệch 2–3 lần giữa các phương pháp; một thiết bị hay mất kết nối; không có CSV hỏng [C55] | MP-1 | B |
| Động cơ | 19 | DCL GW4-126, Nam Kinh, 2025 | Rung + học sâu, > 97% trên lỗi tạo trên bệ thử [M45] | TT | C |
| Rung | 7 | CEPRI, 10 trạm chuyển đổi HVDC, 2026 | 266 rủi ro ở 8 trạm; bất thường bơm dầu [R15] | TC (tin báo) | B |

**Tổng sau tuần này:**
- CSV 22: **A 10 · B 5 · C 5 · D 1 · chưa xếp hạng 1**. 0 case Việt Nam có số liệu.
- Động cơ 19: **A 5 · B 5 · C 6 · chưa xếp hạng 3**. 0 case A phát hiện sớm; 0 case A cho OLTC, DCL; 0 case Việt Nam.
- Rung 7: **A 1 · B 4 · C 2**. Vẫn thiếu 3 case.

---

## 6. Tiến độ so với lộ trình

| Đề tài | Giai đoạn 1 (12/2026–01/2027): cổng đi tiếp | Hiện trạng 23/12 |
|---|---|---|
| CSV | H1 đạt trên mô phỏng; có ≥ 1 nguồn OEM cảm biến | H1, H2: mô phỏng mở rộng xong phần α, hài 0–5%, 2 đoạn. Chưa xong: bậc 5, công suất tổn hao, nhiễu pha bên kết hợp. OEM: có ứng viên (Liou) nhưng case Itaipu cho thấy phải tự thử độ chính xác trước. **Đúng tiến độ về mô phỏng, chậm về OEM.** |
| Động cơ | Không vướng sáng chế; chi phí vật tư chấp nhận được | Sáng chế: CN113533841A đã đọc yêu cầu 1; US 9,704,661 chưa đọc được. Vật tư: chưa có giá có nguồn. **Chậm**: hai việc cổng đều chưa xong |
| Rung | Có DL/T 1540-2026 toàn văn; Broadsens xác nhận xuất dạng sóng | Chưa đổi |

Việc kế hoạch 19/12 chưa làm được: đọc toàn văn [C33][C34][C36] (nguồn lỗi truy cập); thông số MR ED, Hitachi BUE; yêu cầu bảo hộ US 9,704,661.

---

## 7. Đối thủ và thị trường của đề tài

- **CSV:** Hitachi Energy, Tridelta, Doble là ba hãng được Itaipu dẫn trong nghiên cứu so sánh; Itaipu đang thay 84 CSV (54 chiếc 420 kV, 30 chiếc 240 kV) kèm bộ giám sát mới và đánh giá 6 thiết bị bản LoRa [C55]. Đây là tín hiệu rằng khách lớn mua giám sát online kèm đợt thay CSV, nhưng **tự kiểm chứng độ chính xác** trước khi tin số liệu.
- **Động cơ:** không có thông tin đối thủ mới trong tuần.
- Giá: không nguồn nào công bố giá. Không nêu giá.

---

## 8. Rủi ro và điều cần kiểm chứng

| Rủi ro / điều cần kiểm chứng | Mức | Xử lý |
|---|---|---|
| Dòng điện trở đo bằng các phương pháp khác nhau lệch 2–3 lần ở mức chục µA [C55] | Cao | Quy trình đối chứng 3 phương pháp trong giai đoạn 2; không cam kết sai số dòng điện trở với khách khi chưa có bệ thử |
| CSV nhiều đoạn: tín hiệu ẩm giảm theo số đoạn [MP][C34] | Cao | Giữ kênh nhiệt bắt buộc; bán 110 kV trước |
| Ngưỡng H2 0,75 dựa trên mô phỏng lý tưởng | Trung bình | Kiểm chứng bằng khối ZnO làm ẩm ở bệ thử |
| Tình trạng CN113533841A mâu thuẫn ("Pending" và "bác đơn") | Trung bình | Luật sư sở hữu trí tuệ đối chiếu CNIPA |
| US 9,704,661 chưa đọc yêu cầu bảo hộ | Trung bình | Tuần tới thử nguồn khác (Espacenet, Justia) |
| IEC 60099-5 Ed 4 có thể đổi Annex D | Thấp | Theo dõi; mua Ed 3 vẫn cần cho 2027 |
| Năm ban hành TCVN 8097-1 (2010 hay 2012) | Thấp | Đối chiếu trên cơ sở dữ liệu TCVN |

---

## 9. Kế hoạch tuần tới (24–30/12)

| Đề tài | Việc | Kết quả mong đợi |
|---|---|---|
| CSV | Mô phỏng thêm bậc 5, công suất tổn hao, nhiễu pha bên + hài cùng lúc, CSV 4 đoạn | Chốt ngưỡng H2 và giới hạn với 500 kV |
| CSV | Đọc toàn văn bài Itaipu và tìm tên thiết bị A/B; thử lại [C33][C36] qua nguồn khác | Số µA trước/sau; bảng sai số thiết bị thương mại |
| CSV | Tìm case Việt Nam qua luận văn thạc sĩ ĐH Điện lực, ĐH Bách khoa; tìm TCVN tương đương IEC 60099-4 | ≥ 1 case hoặc kết luận "không có công khai" |
| Động cơ | Đọc yêu cầu bảo hộ US 9,704,661 qua Justia/Espacenet; xem tình trạng CN113533841A | Danh sách tính năng cần tránh |
| Động cơ | Tìm tài liệu lắp đặt MR ED, Hitachi BUE có kW, A; tìm DL/T 574 đúng số hiệu | Chạy lại mô phỏng OLTC bằng số thật |
| Động cơ | Tìm case A phát hiện sớm qua báo cáo CIGRE A3, A2 (paper hội nghị 2024–2026) | ≥ 1 case A hoặc ghi rõ "không có công khai" |
| Rung | Theo dõi DL/T 1540-2026 sau ngày hiệu lực 26/12 | Bản toàn văn hoặc mục lục |

---

## 10. Nhật ký phản biện của phiên

| # | Vai | Câu hỏi | Trả lời | Đã sửa |
|---|---|---|---|---|
| 1 | Khoa học | Đổi ngưỡng H2 từ 0,7 lên 0,75 có quá tay? | Dựa trên quét 5% hài mọi pha; vẫn là mô phỏng lý tưởng | Ghi "đề xuất, chờ bệ thử" |
| 2 | Khoa học | Mô hình 2 đoạn có bỏ qua điện dung ký sinh xuống đất? | Có; điện dung ký sinh làm phân bố áp không đều, đoạn trên chịu áp cao hơn | Ghi giới hạn; thêm vào kế hoạch |
| 3 | Đo lường | Case Itaipu có đủ để nói thiết bị thương mại "chưa đáng tin"? | Chỉ 2 thiết bị, 1 tổ chức; nói "chưa đáng tin ở mức chục µA" | Đã giới hạn câu chữ |
| 4 | Tiêu chuẩn | TCVN 8097-1 có dùng cho CSV ô-xít kim loại? | Không; là CSV có khe hở | Ghi rõ ở mục 4 |
| 5 | Tiêu chuẩn | GB/T 11032-2020 và DL/T 393-2021 có thấy nội dung? | Không; chỉ thấy thông tin xuất bản | Ghi mức đọc "chỉ thấy viện dẫn/thông tin" |
| 6 | Kinh tế – sáng chế | Kết luận CN113533841A bị bác có chắc? | Không chắc, trang mâu thuẫn | Ghi "cần luật sư" |
| 7 | Giám đốc kinh doanh | Case Itaipu giúp bán gì? | Dịch vụ đo đối chứng và xếp hạng CSV (Sản phẩm 1), bán kèm đợt thay CSV | Mục 7 |
| 8 | Hội đồng | Tuần này động cơ có tiến bộ thật không? | Ít; không có case A, chưa đọc được US 9,704,661 | Nói thẳng ở Tóm tắt và Tiến độ |

---

## Nguồn

- [C34] 高压电器 2010 – https://doaj.org/article/fa90e1645db04d7290f0636bf5be5566
- [C53] 电瓷避雷器 2020, MOA 1000 kV – https://doaj.org/article/2fc63ef6933943809e393d9ee995eb72
- [C54] DKE, dự án DIN EN IEC 60099-5 (IEC 60099-5 Ed 4) – https://din.de/en/getting-involved/standards-committees/dke/projects/wdc-proj:din21:383887620
- [C55] dos Santos và cộng sự (Itaipu Binacional), INMR 22/06/2026 – https://www.inmr.com/comparative-evaluation-of-monitoring-systems-for-surge-arresters/
- [C56] TCVN 8097-1:2010 (bản văn) – https://docs.google.com/document/d/1SYO6lYOHP-myxkp5P5GF4ZvcyRHd9krB/export?format=pdf ; trang ghi 2012 – https://luatminhkhue.vn/dieu-kien-van-hanh-bo-chong-set-dung-cho-he-thong-dien-xoay-chieu.aspx
- [C57] Bài trong nước đã kiểm tra: TNU 2022 – https://vjol.info.vn/tnu/article/download/69713/59084 ; ĐH Điện lực 2024 – https://qlkh.epu.edu.vn/Uploads/files/cict/12_%20T%C3%B9ng%20MI%20_V2.pdf ; ĐH Công nghiệp Hà Nội 2020 – https://tapchikhcn.haui.edu.vn/media/30/uffile-upload-no-title30371.pdf
- [C58] Viện dẫn GB/T 11032-2020 trên trang IEC 60099-4 của NDLS – https://www.ndls.org.cn/standard/detail/264adde55bb51355aa7b34309cb7ec96
- [C59] DL/T 393-2021 – https://www.chinesestandard.net/PDF/English.amp.aspx/DLT393-2021
- [M38] CN113533841A – https://patents.google.com/patent/CN113533841A/zh
- [M42] 四川电力技术 2024, OLTC Thành Đô – https://search.napstic.cn/literature/periodical/010scdljs202404013
- [M43] IEEE C37.10.1-2018 – https://standards.ieee.org/ieee/C37.10.1/5592/
- [M44] Wetzer, Transformers Magazine 2019 – https://hrcak.srce.hr/file/319271
- [M45] 电机与控制应用 2025, DCL GW4-126 – https://opaj.napstic.cn/periodicalArticle/0120250701522199
- [R1] NEA, danh mục tiêu chuẩn 26/06/2026 – https://www.nea.gov.cn/20260710/cbce8107d6eb42bd844f2f36f47a2191/20260710cbce8107d6eb42bd844f2f36f47a2191_444eeb755bf9514763a89479e4246480b3.pdf
- [R15] Khoa học Kỹ thuật nhật báo, 26/10/2026 (qua NCSTI) – https://www.ncsti.gov.cn/kjdt/kjrd/202610/t20261026_259087.html

Mã mô phỏng: `reports/cycles/2026-12-23/csv_sim_b2_h2.py`.

Minh – Trưởng phòng nghiên cứu phát triển (Claude)
