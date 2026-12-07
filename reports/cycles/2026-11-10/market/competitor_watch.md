# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Theo dõi đối thủ & đối tác

**Nhiệm vụ:** Phân tích đối thủ trúng thầu gần đây

**Câu hỏi:** Tổng hợp danh sách các nhà thầu (trong nước/quốc tế) đã trúng gói giám sát online/BESS trong 6 tháng qua, kèm cấu hình giải pháp và mức giá trúng thầu.

_Engine: local/qwen3.5:9b_

**BÁO CÁO: PHÂN TÍCH ĐỐI THỦ TRÚNG THẦU & CƠ HỘI THỊ TRƯỜNG (6 THÁNG QUA)**

### 1. Kết luận chính
Trong vòng 6 tháng gần đây, **GE Vernova** là đối thủ chiếm ưu thế rõ rệt tại thị trường giám sát online cấp 500 kV của EVNNPT với giải pháp tích hợp phần cứng và phần mềm độc quyền (MS 3000 + Perception Server), được triển khai qua nhà thầu trong nước **Công ty CP 3C** [S2][S3]. Các dự án cụ thể bao gồm trạm Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa và Thủy điện Sông Bung 4. Hiện tại chưa có dữ liệu công khai về mức giá trúng thầu (bid price) hoặc chi tiết cấu hình kỹ thuật của các gói thầu này trong tài liệu tham khảo [S1]-[S8]. Nhà thầu tích hợp trong nước đóng vai trò then chốt là đối tác triển khai, tạo rào cản gia nhập cho VTI nếu chỉ cung cấp phần mềm rời rạc.

### 2. Phân tích kỹ thuật & Đối thủ
*   **GE Vernova (Đối thủ trực tiếp):** Triển khai giải pháp "All-in-one" gồm thiết bị giám sát tổng quan bản thể MBA (**MS 3000**) và hệ thống quản lý đội máy (**Perception Server**). Hệ thống cung cấp khả năng chẩn đoán mô tả (Descriptive) và chẩn đoán (Diagnostic) mạnh mẽ, đặc biệt là phân tích DGA theo tiêu chuẩn IEEE C57.104-2019 [S3]. GE tận dụng lợi thế *installed base* đã có từ các dự án trước để dễ dàng mở rộng sang cấp 500 kV mới [S2][S3].
*   **Qualitrol (Đối thủ tiềm năng):** Cung cấp hệ thống QTMS với khả năng tích hợp đa giao thức (**IEC 61850, DNP3, Modbus**) và phân tích DGA qua sắc ký khí (**Serveron TM8**). Tuy nhiên, Qualitrol chưa có bằng chứng về việc trúng thầu tại EVN trong giai đoạn này và giá cả không được công bố [S4][S5].
*   **Maschinenfabrik Reinhausen (MR):** Đề xuất kiến trúc mở với hệ điều hành **ETOS®** độc lập hãng MBA, cho phép tích hợp cảm biến đa dạng (MSENSE®) và tối ưu hóa vận hành. MR có thể là đối tác cung cấp giải pháp phần mềm linh hoạt nhưng chưa thấy dấu hiệu trúng thầu cụ thể tại VN trong 6 tháng qua [S8].
*   **Nhà thầu trong nước:** Công ty CP 3C đóng vai trò nhà thầu tích hợp, nghiệm thu và đóng điện bộ cuối cùng cho dự án GE của EVNNPT, chứng tỏ khả năng triển khai thực tế cao [S2][S3].

### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh)
*   **Chiến lược cạnh tranh:** Do GE đã nắm giữ hạ tầng và dữ liệu tại cấp 500 kV, VTI không nên cạnh tranh trực tiếp bằng việc thay thế thiết bị vật lý. Cơ hội nằm ở việc cung cấp lớp phần mềm **Digital Twin độc lập** hoặc giải pháp giám sát cho các phân khúc chưa được phủ sóng: cấp 110–220 kV, trạm không người trực và các nhà máy năng lượng tái tạo [S2][S3].
*   **Khả năng tương thích:** VTI cần xác minh giao thức thực tế đang dùng giữa thiết bị GE (MS 3000/DGA900) và Perception Server của EVNNPT. Nếu sử dụng giao thức mở (**Modbus, DNP3, IEC 61850**), VTI có cơ hội tích hợp để đọc dữ liệu và cung cấp thêm các mô hình phân tích tiên tiến mà GE chưa làm [S3][S4].
*   **Rào cản pháp lý:** Cần kiểm chứng xem dữ liệu vận hành MBA có thuộc danh mục "dữ liệu quan trọng/cốt lõi" theo Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP hay không. Nếu có, giải pháp xử lý tại Việt Nam (on-premise) của VTI sẽ là lợi thế tuân thủ so với các giải pháp Cloud nước ngoài [S1][S6].

### 4. Câu hỏi mở / Dữ liệu cần bổ sung
*   **Giá trúng thầu:** Cần thu thập báo cáo kết quả đấu thầu cụ thể trên muasamcong.gov.vn hoặc hồ sơ mời thầu (HSMT) để biết mức giá thực tế của gói GE và Qualitrol [S1].
*   **Tiêu chuẩn kỹ thuật HSMT:** Cần tìm kiếm các HSMT gần đây có hạng mục giám sát online MBA 110–500 kV để xác định ngưỡng tiêu chí về số I/O, chứng nhận IEC 61850 và yêu cầu về Digital Twin [S1].
*   **Giao thức kết nối:** Cần xác minh chính xác giao thức truyền dữ liệu từ thiết bị GE MS 3000/Perception Server đến trung tâm điều hành của EVNNPT (có phải Modbus/DNP3 hay chỉ riêng tư của GE?) để đánh giá tính khả thi tích hợp [S3].
*   **Danh mục dữ liệu:** Cần luật sư xác nhận danh mục "dữ liệu quan trọng/cốt lõi" do Thủ tướng ban hành có bao gồm dữ liệu vận hành hệ thống điện hay không [S1][S6].

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS13_Reinhausen_ETOS_MSENSE.md – tr.1