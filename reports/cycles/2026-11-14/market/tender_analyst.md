# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Phân tích đấu thầu

**Nhiệm vụ:** Sàng lọc gói thầu TBA 30 ngày tới có hạng mục SCADA/Giám sát Online

**Câu hỏi:** Liệt kê các gói thầu (KHLCNT/HSMT) trong vòng 30 ngày tới thuộc EVN/NPT/TCT ĐL có yêu cầu kỹ thuật về 'Online Monitoring', 'Digital Twin', hoặc 'SCADA' cho trạm biến áp, đường dây hoặc BESS; kèm tên gói, hạn nộp, và tiêu chí điểm giá liên quan đến năng lực VTI.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: Sàng lọc gói thầu TBA 30 ngày tới có hạng mục SCADA/Giám sát Online

## 1. Kết luận chính – Điểm mới tìm được
*   **Không phát hiện gói thầu KHLCNT/HSMT cụ thể nào** trong vòng 30 ngày tới (tính từ thời điểm hiện tại) thuộc EVN/EVNNPT/TCT ĐL có yêu cầu kỹ thuật trực tiếp về 'Online Monitoring', 'Digital Twin' hoặc 'SCADA' cho trạm biến áp, đường dây hoặc BESS trong dữ liệu tra cứu [W1]–[W5].
*   **Phát hiện dự án triển khai thực tế:** EVNNPT đang tiến hành thi công Trạm 220kV Móng Cái với yêu cầu hệ thống điều khiển theo định hướng kỹ thuật số, không người trực [W1]. Đây là tín hiệu thị trường rõ ràng nhất cho nhu cầu giám sát online cấp độ trạm.
*   **Cạnh tranh hiện tại:** GE Vernova (MS 3000) đã có lợi thế "installed base" lớn tại EVNNPT (cấp 500kV) và các dự án thí điểm [S3][S4]. Các đối thủ tiềm năng khác là Qualitrol (QTMS) với chứng nhận IEC 61850 [S2] và Schneider Electric (EcoStruxure) [S7].

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Tiêu chuẩn kỹ thuật:** Các gói thầu giám sát online hiện đại thường yêu cầu tuân thủ **IEC TR 61850-90-3** để đọc tín hiệu (SIML, SPDC, SPTR...) một cách không phụ thuộc hãng [S6]. Giao thức phổ biến là IEC 61850, DNP3, Modbus [S2][S4].
*   **Yêu cầu thực tế tại EVN:** Dự án Trạm 220kV Móng Cái yêu cầu "hệ thống điều khiển theo định hướng kỹ thuật số, không người trực" [W1], ngụ ý bắt buộc phải có hệ thống giám sát tình trạng thiết bị (Asset Health) và SCADA tích hợp.
*   **Đối thủ & Giải pháp:**
    *   **GE Vernova:** Hệ thống MS 3000 + Perception Server đã được EVNNPT triển khai tại Phú Lâm, Pleiku 2, Đà Nẵng [S3][S4].
    *   **Qualitrol:** QTMS hỗ trợ tới 196 đầu vào số, tích hợp cảm biến DGA online (Serveron TM8) và có chứng nhận IEC 61850 Ed 2 [S2].
    *   **Schneider Electric:** Giải pháp EcoStruxure Transformer Expert với mô hình "sensor-as-a-service" qua mạng di động [S7].

## 3. Ý nghĩa cho VTI (Chiến lược & Khả năng cạnh tranh)
*   **Cơ hội:** Với giai đoạn GĐ1 (2026-11-11 → 2026-12-31), VTI cần tập trung vào dự án **Trạm 220kV Móng Cái** [W1] và các trạm không người trực tương lai. VTI có thể định vị là nhà cung cấp giải pháp tích hợp (Integration) hoặc Digital Twin độc lập thay vì thay thế toàn bộ thiết bị cảm biến của GE.
*   **Lợi thế cạnh tranh:** Tận dụng tiêu chuẩn **IEC TR 61850-90-3** [S6] để xây dựng phần mềm đọc dữ liệu đa nguồn (Multi-vendor), giúp VTI có thể tích hợp dữ liệu từ thiết bị GE, Qualitrol hoặc cảm biến thứ 3 vào nền tảng DT của mình mà không bị "khóa" bởi hãng thiết bị gốc.
*   **Khả năng thực thi tại VN:** Giải pháp xử lý dữ liệu tại Việt Nam (On-premise/Local) sẽ có lợi thế tuân thủ an ninh mạng so với các giải pháp Cloud nước ngoài (Schneider, GE Sensformer) khi Luật An ninh dữ liệu dự kiến hiệu lực 01/12/2027 [S1].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách gói thầu cụ thể:** Chưa có danh sách HSMT/KHLCNT công khai trong 30 ngày tới với từ khóa "Online Monitoring" hoặc "Digital Twin".
    *   *Nơi kiểm chứng:* Truy cập trực tiếp hệ thống IMIS của EVN tại [W3] và trang đấu thầu quốc gia `muasamcong.mpi.gov.vn` (cần truy cập thực tế để lọc theo từ khóa kỹ thuật).
*   **Tiêu chí giá & điểm số:** Chưa có thông tin về giá trần, tiêu chí chấm điểm kỹ thuật cụ thể cho hạng mục giám sát online trong các gói thầu gần nhất.
    *   *Nơi kiểm chứng:* Tra cứu chi tiết HSMT của dự án "Trạm 220kV Móng Cái" hoặc các dự án tương tự đã hoàn thành nghiệm thu để xem cấu trúc điểm giá [W1].
*   **Giao thức thực tế:** Chưa xác minh chính xác giao thức truyền thông (Modbus vs IEC 61850) đang được EVNNPT sử dụng cho hệ thống Perception Server hiện tại của GE.
    *   *Nơi kiểm chứng:* Yêu cầu RFI hoặc tham khảo báo cáo nghiệm thu dự án GE MS 3000 tại Phú Lâm/Đà Nẵng [S3].

## Nguồn Internet
- [W1] 🏛 EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- [W2] 🏛 Thông báo mời thầu: Gói thầu thi công xây lắp đường dây 35kV và Trạm biến áp cấp điện thi công - Dự án Thủy điện Thượng Kon Tum (chi tiết xem file đính kèm). – vshpc.evn.com.vn (Chính thức): https://vshpc.evn.com.vn/d6/vi-VN/news/Thong-bao-moi-thau-Goi-thau-thi-cong-xay-lap-duong-day-35kV-va-Tram-bien-ap-cap-dien-thi-cong-Du-an-Thuy-dien-Thuong-Kon-Tum-chi-tiet-xem-file-dinh-kem-24-822-4262
- [W3] 🏛 Gói thầu ĐTXD (Dự án) – help.evn.com.vn (Chính thức): https://help.evn.com.vn/imis/GoithuDTXDDan.html
- [W4] 🏛 Gói thầu SCL – help.evn.com.vn (Chính thức): https://help.evn.com.vn/imis/GoithuSCL.html
- [W5] 🏛 Web đấu thầu – dauthau.evn.com.vn (Chính thức): https://dauthau.evn.com.vn/danh-sach-ke-hoach-dau-thau/245582

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S7] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- [W2] Thông báo mời thầu: Gói thầu thi công xây lắp đường dây 35kV và Trạm biến áp cấp điện thi công - Dự án Thủy điện Thượng Kon Tum (chi tiết xem file đính kèm). – https://vshpc.evn.com.vn/d6/vi-VN/news/Thong-bao-moi-thau-Goi-thau-thi-cong-xay-lap-duong-day-35kV-va-Tram-bien-ap-cap-dien-thi-cong-Du-an-Thuy-dien-Thuong-Kon-Tum-chi-tiet-xem-file-dinh-kem-24-822-4262
- [W3] Gói thầu ĐTXD (Dự án) – https://help.evn.com.vn/imis/GoithuDTXDDan.html
- [W4] Gói thầu SCL – https://help.evn.com.vn/imis/GoithuSCL.html
- [W5] Web đấu thầu – https://dauthau.evn.com.vn/danh-sach-ke-hoach-dau-thau/245582