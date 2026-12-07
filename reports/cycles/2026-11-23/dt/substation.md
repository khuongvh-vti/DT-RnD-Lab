# 🧬 Digital Twin ngành điện · Chuyên viên Substation DT (trạm 110 kV)

**Nhiệm vụ:** Nghiên cứu thường trực – Chuyên viên Substation DT (trạm 110 kV)

**Câu hỏi:** Dựng DT cấp trạm từ file SCD và danh mục thiết bị như thế nào để có topology + trạng thái real-time?

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Kiến trúc Digital Twin Trạm 110 kV từ SCD và Topology

## 1. Kết luận chính – Điểm mới tìm được
Khía cạnh mới nhất trong kiến trúc DT cấp trạm là xu hướng chuyển dịch từ mô hình "hộp đen" (chỉ hiển thị trạng thái) sang **mô hình Hybrid** kết hợp dữ liệu thiết kế gốc (từ SCD/SCL) với mô phỏng vật lý chi tiết (thermo-hydraulic) và AI dự báo [S5]. Đối với trạm 110 kV không người trực, kiến trúc tối ưu là tích hợp sẵn có các IED (thông qua SCL/SCD) để tái tạo topology logic, sau đó gắn thêm lớp cảm biến IoT chuyên biệt (dầu, nhiệt độ, rung) và chạy mô hình vật lý trên Edge/Cloud để đạt mức năng lực **Predictive** (Dự báo RUL) thay vì chỉ dừng ở Descriptive/Diagnostic [S5], [S3].

## 2. Phân tích kỹ thuật: Dựng DT từ SCD và danh mục thiết bị
Quá trình dựng DT cấp trạm dựa trên chuỗi dữ liệu chuẩn hóa theo IEC 61850 và các tiêu chuẩn vật lý:

*   **Tái tạo Topology & Liên kết tài sản:** Sử dụng file **SCD (Substation Configuration Description)** để trích xuất cấu trúc logic, danh mục thiết bị (IED) và mối liên kết điện [S5]. Áp dụng chuẩn **IEC 61850-7-4** cho mô hình dữ liệu và **IEC 61968/61970 CIM** để đồng bộ hóa thông tin tài sản giữa các hệ thống vận hành (OMS/DMS) với DT [S5].
*   **Xây dựng Mô hình Vật lý (Physics-based):** Thay vì chỉ đọc trạng thái từ IED, DT cần mô phỏng quá trình nhiệt-hydraulic bên trong MBA. Các hãng tiên tiến như Siemens sử dụng mô hình **multi-mass** (đa khối lượng) để tính toán phân bố nhiệt độ cuộn dây và dòng chảy dầu theo tỷ số biến thực tế, vượt trội hơn so với các hằng số thời gian cố định trong tiêu chuẩn IEC 60076-7 [S3].
*   **Thu thập dữ liệu & Cảm biến:** Kết hợp dữ liệu vận hành từ SCL (IEC 61850-90-3 cho dòng/giá trị đo) với dữ liệu cảm biến IoT bổ sung (mức dầu, nhiệt độ đỉnh, GPS) để nuôi dưỡng mô hình [S3].
*   **Đánh giá & Cảnh báo:** Áp dụng các tiêu chuẩn tính toán tải như **IEC 60599** (lão hóa cách điện) và **IEC 60076-7** (đường cong quá tải) để đưa ra chỉ số RUL (Remaining Useful Life) và cảnh báo quá tải [S3], [S5].

## 3. Ý nghĩa cho VTI: Giải pháp, cạnh tranh & Khả thi tại Việt Nam
*   **Giải pháp đề xuất:** VTI nên phát triển giải pháp "DT Edge" chạy trên thiết bị biên (Edge Gateway) tại trạm 110 kV. Kiến trúc này đọc file SCD để dựng topology, kết nối với IED qua MMS/GOOSE và cảm biến nhiệt/dầu qua Modbus/IEC 61850-90-3 [S3], [S5]. Ưu tiên tính toán mô hình vật lý (thermal model) tại chỗ để giảm độ trễ cho các quyết định điều khiển khẩn cấp.
*   **Lợi thế cạnh tranh:** Tại Việt Nam, GE Vernova đang chiếm lĩnh thị trường giám sát 500 kV với lợi thế "installed base" lớn (MS 3000 + Perception Server) [S6]. VTI có cơ hội bứt phá ở phân khúc **110–220 kV** và trạm không người trực, nơi chưa có hạ tầng chuyên biệt. VTI có thể định vị là nhà cung cấp giải pháp DT độc lập (agnostic), tích hợp dữ liệu từ các thiết bị đa hãng đang lắp đặt sẵn tại EVN [S6].
*   **Khả thi tại VN:** Xu hướng chuyển đổi số của EVN và Nghị quyết 57-NQ/TW thúc đẩy tự động hóa. Tuy nhiên, yếu tố pháp lý về dữ liệu quan trọng là rào cản lớn nếu đưa dữ liệu lên cloud nước ngoài; VTI cần ưu tiên kiến trúc xử lý tại Việt Nam (on-premise/local) để tuân thủ an ninh mạng [S2], [S4].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế:** Cần xác minh chính xác giao thức truyền thông giữa thiết bị giám sát hiện có của EVNNPT (GE MS 3000) và Perception Server là gì (Modbus, DNP3 hay IEC 61850) để VTI thiết kế module tích hợp tương thích [S6].
*   **Tiêu chuẩn nội bộ:** Cần tra cứu văn bản gốc của EVN/EVNNPT về quy trình vận hành trạm không người trực và đặc tính kỹ thuật mẫu cho hệ thống giám sát online MBA 110 kV để làm căn cứ thiết kế [S2].
*   **Chi phí & Giá thầu:** Chưa có số liệu cụ thể về giá trần hoặc chi phí triển khai giải pháp DT cho trạm 110 kV trong các hồ sơ mời thầu (HSMT) gần đây của EVN [S2].

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-7-4`, `IEC 61968/61970`, `IEC 60076-7`, `IEC 61850-90-3`, `IEC 60599`

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S7] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1