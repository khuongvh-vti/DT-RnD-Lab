# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Thị trường, Chính sách & Triển khai VN

**Nhiệm vụ:** Đánh giá tiềm năng Pilot Transformer DT

**Câu hỏi:** Xác định danh sách khách hàng/đơn vị tại VN (EVN/NPT/TCT) có nhu cầu hoặc kế hoạch pilot Transformer Digital Twin trong Q1/2027 và các điều kiện nghiệm thu cụ thể.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: TIỀM NĂNG PILOT TRANSFORMER DIGITAL TWIN Q1/2027 – KHỐI THỊ TRƯỜNG & CHÍNH SÁCH

## 1. Kết luận chính
*   **Khách hàng mục tiêu:** Tập trung vào **EVNNPT** (đã có hạ tầng GE MS3000 tại Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa) và các TCT Điện lực đang triển khai trạm không người trực/nhà máy thủy điện (Sông Bung 4). Q1/2027 là thời điểm vàng để chào giải pháp tích hợp lớp DT độc lập thay vì thay thế phần cứng.
*   **Cơ hội cạnh tranh:** VTI có lợi thế lớn nếu xây dựng mô hình DT chạy **on-premise** tại VN để tuân thủ Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP, tránh rủi ro chuyển dữ liệu cốt lõi ra nước ngoài.
*   **Điều kiện nghiệm thu:** Cần đạt chuẩn IEC 61850 (Ed 2) và tích hợp được giao thức Modbus/DNP3 từ thiết bị hiện hữu; khả năng dự báo RUL (Remaining Useful Life) theo tiêu chuẩn IEEE C57.91-2025 hoặc CIGRE TB 995.

## 2. Phân tích kỹ thuật & Bối cảnh thị trường
*   **Trạng thái triển khai:** EVNNPT đang thí điểm giám sát tổng quan MBA 500 kV với thiết bị GE MS3000 + Perception Server qua mạng WAN [S2][S5]. Thủy điện Sông Bung 4 đã lắp GE MS3000 + Kelman DGA900 [S2][S5].
*   **Mức độ trưởng thành:** Theo khảo sát CIGRE TB 995, 60% tổ chức đang có dự án DT, nhưng chỉ 24% đã vận hành; rào cản lớn nhất là chất lượng dữ liệu (84%) và tích hợp hệ thống (71%) [S6].
*   **Tiêu chuẩn kỹ thuật:**
    *   Giám sát DGA online: Cần tuân thủ IEEE C57.104-2019 (phân loại Status 1/2/3 dựa trên phân vị 90th/95th) [S8].
    *   Mô hình nhiệt/lão hóa: Hướng tới tiêu chuẩn mới **IEEE C57.91-2025** (phát hành 05/03/2026) để tính toán chính xác hơn so với IEC [S8].
    *   Giao thức: Thiết bị đối thủ (Qualitrol, GE) hỗ trợ IEC 61850, DNP3, Modbus [S3][S5].

## 3. Ý nghĩa cho VTI (Chiến lược & Khả thi tại VN)
*   **Giải pháp đề xuất:** Không cạnh tranh thay thế phần cứng giám sát (MS3000) mà tập trung vào **Lớp phần mềm DT độc lập**. Tích hợp dữ liệu từ GE/Qualitrol qua Modbus/DNP3 để chạy mô hình dự báo trên server nội bộ của EVN/NPT.
*   **Lợi thế pháp lý & Kinh tế:**
    *   Tuân thủ tuyệt đối Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP: Giải pháp on-premise tránh rủi ro chuyển dữ liệu cốt lõi ra nước ngoài (cloud Siemens/Schneider) [S1][S4].
    *   Giảm chi phí đầu tư ban đầu (CAPEX) cho khách hàng do tận dụng hạ tầng cảm biến và mạng WAN đã có sẵn.
*   **Đối tác triển khai:** Hợp tác với các nhà thầu tích hợp trong nước (ví dụ: Công ty CP 3C, PTC3) đang quản lý dự án GE để đưa giải pháp DT vào gói thầu mở rộng hoặc bảo trì [S2][S5].

## 4. Câu hỏi mở / Dữ liệu cần bổ sung
*   **GIẢ ĐỊNH:** Cần xác minh giao thức thực tế của Perception Server (GE) tại EVNNPT có hỗ trợ trực tiếp Modbus/DNP3 để VTI tích hợp hay không, hay cần trung gian chuyển đổi [S5].
*   **CẦN KIỂM CHỨNG:** Danh mục "Dữ liệu quan trọng/cốt lõi" do Thủ tướng ban hành có bao gồm cụ thể dữ liệu vận hành hệ thống điện (nhiệt độ cuộn dây, tải) hay không để định hình mức độ an ninh mạng [S1][S4].
*   **CẦN KIỂM CHỨNG:** Hồ sơ mời thầu (HSMT) gần nhất của EVN/EVNNPT cho hạng mục "Giám sát online MBA" hoặc "Bảo trì dự đoán" để biết giá trần và tiêu chí kỹ thuật cụ thể.
*   **CẦN KIỂM CHỨNG:** Thống kê tần suất sự cố MBA của EVN trong 5 năm gần nhất để tính toán ROI (Return on Investment) cho khách hàng.

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1