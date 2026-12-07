# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Phân tích đấu thầu

**Nhiệm vụ:** Sàng lọc gói thầu TBA 30 ngày tới có hạng mục SCADA/Giám sát Online

**Câu hỏi:** Liệt kê các gói thầu (KHLCNT/HSMT) trong vòng 30 ngày tới tại EVN/NPT/TCT ĐL có yêu cầu kỹ thuật về 'Online Monitoring', 'Digital Twin' hoặc 'SCADA' cho trạm biến áp/thủy điện, kèm hạn nộp hồ sơ và giá dự toán.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: Sàng lọc gói thầu TBA 30 ngày tới có hạng mục SCADA/Giám sát Online

## 1. Kết luận chính
Hiện tại, **CHƯA CÓ NGUỒN** xác nhận bất kỳ gói thầu KHLCNT/HSMT nào trong vòng 30 ngày tới (tính từ thời điểm hiện tại) thuộc phạm vi EVN/NPT/TCT ĐL có yêu cầu kỹ thuật cụ thể về 'Online Monitoring', 'Digital Twin' hoặc 'SCADA' cho trạm biến áp/thủy điện.
*   Các nguồn chính thức đang công bố ([W1], [W4]) chỉ tập trung vào gói thầu thi công xây lắp cơ bản (đường dây, trạm 35kV/220kV) chưa đề cập chi tiết hạng mục giám sát số hóa.
*   Hệ thống quản lý đấu thầu nội bộ của EVN ([W2], [W5]) là kênh duy nhất để truy xuất danh sách này nhưng yêu cầu quyền truy cập trực tiếp (NSD/Nhà thầu), không công khai danh sách TBA rộng rãi cho bên thứ ba theo thời gian thực.

## 2. Phân tích kỹ thuật & Bối cảnh thị trường
Mặc dù chưa có gói thầu TBA cụ thể, phân tích từ các nguồn [S#] và [W#] chỉ ra xu hướng và tiêu chuẩn kỹ thuật sẽ áp dụng:

*   **Xu hướng triển khai:** EVN đang chuyển dịch mạnh sang trạm không người trực và giám sát online.
    *   EVNNPT đã thí điểm thành công hệ thống giám sát tổng quan MBA 500 kV (Phú Lâm, Pleiku 2...) với thiết bị GE MS 3000 + Perception Server [S2][S3].
    *   Trạm 220kV Móng Cái được xây dựng theo định hướng "kỹ thuật số, không người trực" [W4], dự kiến hoàn thành quý II/2027. Điều này ngụ ý các gói thầu mở rộng hoặc nâng cấp SCADA cho trạm này có thể phát sinh sau khi cơ sở vật chất hoàn thiện.
    *   EVN đang kiểm tra đầu tư xây dựng và vận hành trạm biến áp kỹ thuật số tại EVNHANOI [W3].

*   **Tiêu chuẩn & Yêu cầu kỹ thuật (Dựa trên đối thủ):** Các gói thầu tương lai sẽ yêu cầu khả năng tích hợp đa giao thức.
    *   Thiết bị giám sát cần hỗ trợ IEC 61850, DNP3, Modbus [S4][S5].
    *   Tiêu chuẩn phân tích rủi ro MBA dựa trên IEEE C57.104-2019 (phân loại Status 1/2/3) và CIGRE Technical Brochures [S8].
    *   Giải pháp Digital Twin cần xử lý dữ liệu tại chỗ để tuân thủ Luật An ninh mạng và quy định về dữ liệu quan trọng của Chính phủ [S1].

*   **Đối thủ cạnh tranh:** GE Vernova (MS 3000), Qualitrol (QTMS), Maschinenfabrik Reinhausen (ETOS) đang nắm lợi thế installed base hoặc công nghệ cao cấp [S2][S4][S5].

## 3. Ý nghĩa cho VTI
*   **Cơ hội:** Thị trường giám sát online tại Việt Nam mới mở, đặc biệt ở các trạm 110–220 kV và thủy điện (chưa có nhiều dự án quy mô lớn như cấp 500 kV của EVNNPT). VTI có thể tập trung vào giải pháp tích hợp dữ liệu từ thiết bị đa hãng (Interoperability) thay vì cạnh tranh trực tiếp về phần cứng cảm biến cao cấp.
*   **Chiến lược:** Cần chuẩn bị hồ sơ năng lực chứng minh khả năng tích hợp giao thức IEC 61850 và tuân thủ quy định an ninh dữ liệu (xử lý on-premise tại VN) để đáp ứng các gói thầu sắp tới [S1].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách gói thầu TBA 30 ngày:** Chưa có danh sách công khai.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp hệ thống IMIS của EVN qua link `help.evn.com.vn/imis/GoithuDTXDDan.html` hoặc `GoithuDTPT.html` với quyền truy cập của Nhà thầu độc lập/Nhà thầu liên danh [W2][W5].
*   **Tiêu chí kỹ thuật chi tiết trong HSMT:** Chưa có bản HSMT mẫu cho hạng mục giám sát online.
    *   *Nơi kiểm chứng:* Tra cứu các báo cáo đấu thầu đã kết quả gần đây của EVNNPT hoặc EVNHANOI liên quan đến "giám sát", "SCADA" trên `muasamcong.mpi.gov.vn` để trích xuất tiêu chí kỹ thuật thực tế [S1].
*   **Giá dự toán:** Chưa có số liệu giá cụ thể cho các gói thầu này.
    *   *Nơi kiểm chứng:* Theo dõi kết quả đấu thầu của các dự án tương tự (ví dụ: dự án GE MS 3000) để ước lượng mức giá tham chiếu [S2].

## Nguồn Internet
- [W1] 🏛 Thông báo mời thầu: Gói thầu thi công xây lắp đường dây 35kV và Trạm biến áp cấp điện thi công - Dự án Thủy điện Thượng Kon Tum (chi tiết xem file đính kèm). – vshpc.evn.com.vn (Chính thức): https://vshpc.evn.com.vn/d6/vi-VN/news/Thong-bao-moi-thau-Goi-thau-thi-cong-xay-lap-duong-day-35kV-va-Tram-bien-ap-cap-dien-thi-cong-Du-an-Thuy-dien-Thuong-Kon-Tum-chi-tiet-xem-file-dinh-kem-24-822-4262
- [W2] 🏛 Gói thầu ĐTXD (Dự án) – help.evn.com.vn (Chính thức): https://help.evn.com.vn/imis/GoithuDTXDDan.html
- [W3] 🏛 Trang thông tin điện tử tổng hợp - Tập đoàn Điện lực Việt Nam – evn.com.vn (Chính thức): https://evn.com.vn/
- [W4] 🏛 EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- [W5] 🏛 Gói thầu ĐTPT – help.evn.com.vn (Chính thức): https://help.evn.com.vn/imis/GoithuDTPT.html

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S6] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S7] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Thông báo mời thầu: Gói thầu thi công xây lắp đường dây 35kV và Trạm biến áp cấp điện thi công - Dự án Thủy điện Thượng Kon Tum (chi tiết xem file đính kèm). – https://vshpc.evn.com.vn/d6/vi-VN/news/Thong-bao-moi-thau-Goi-thau-thi-cong-xay-lap-duong-day-35kV-va-Tram-bien-ap-cap-dien-thi-cong-Du-an-Thuy-dien-Thuong-Kon-Tum-chi-tiet-xem-file-dinh-kem-24-822-4262
- [W2] Gói thầu ĐTXD (Dự án) – https://help.evn.com.vn/imis/GoithuDTXDDan.html
- [W3] Trang thông tin điện tử tổng hợp - Tập đoàn Điện lực Việt Nam – https://evn.com.vn/
- [W4] EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- [W5] Gói thầu ĐTPT – https://help.evn.com.vn/imis/GoithuDTPT.html