# 🧬 Digital Twin ngành điện · Chuyên viên Substation DT (trạm 110 kV)

**Nhiệm vụ:** Xây dựng Topology DT cấp trạm từ SCD và danh mục thiết bị

**Câu hỏi:** Quy trình kỹ thuật nào để dựng Digital Twin cấp trạm (Substation DT) từ file SCD và danh mục thiết bị nhằm tái tạo chính xác topology + trạng thái real-time cho trạm 110 kV không người trực?

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Xây dựng Topology DT cấp trạm từ SCD và Danh mục Thiết bị

## 1. Kết luận chính
Quy trình kỹ thuật để dựng **Substation Digital Twin (DT)** cho trạm 110 kV không người trực bắt buộc phải khai thác file cấu hình chuẩn **IEC 61850-6 (SCD/ICD)** làm nền tảng logic, kết hợp với danh mục thiết bị vật lý để ánh xạ tài sản. Kiến trúc tối ưu là mô hình **"Hybrid DT"**: sử dụng mô hình vật lý chi tiết cho MBA (theo CIGRE TB 995) và mô hình logic topo cho toàn trạm. Mức độ thành tựu trong 12 tháng tới của VTI tập trung vào mức **Descriptive** (Tái tạo trạng thái) và bước đầu **Diagnostic** (Chẩn đoán), với rào cản lớn nhất là tính khả thi pháp lý về dữ liệu vận hành tại Việt Nam [S1].

## 2. Phân tích kỹ thuật
*   **Nền tảng Logic & Topo:** File **SCD (Substation Configuration Description)** theo chuẩn **IEC 61850-6** chứa cấu trúc hệ thống, logic liên kết và dữ liệu mô tả thiết bị [S4]. Đây là nguồn duy nhất để tái tạo chính xác topology điện mà không cần vẽ lại thủ công. Quy trình bao gồm: Parse SCD $\rightarrow$ Tách biệt các Logical Node (LN) theo chức năng (cảm biến, điều khiển) $\rightarrow$ Ánh xạ với danh mục thiết bị vật lý (GIS, máy cắt, cáp).
*   **Mô hình Vật lý (Transformer DT):** Đối với MBA 110 kV, cần áp dụng mô hình đa trạng thái. CIGRE TB 995 định nghĩa 5 mức năng lực; để đạt mức **Descriptive/Diagnostic**, hệ thống phải tích hợp dữ liệu thời gian thực từ cảm biến nhiệt độ, dòng điện và phân tích dầu (DGA) theo tiêu chuẩn **IEC 60599** (tính toán khí trong dầu) và **IEC 60076-7** (lão hóa cách điện) [S4]. Các đối thủ như Siemens (**Sensformer**) sử dụng mô hình nhiệt-hydraulic chi tiết để dự báo quá tải, trong khi GE Vernova (**MS 3000 + Perception**) tập trung vào giám sát tổng quan và chỉ số rủi ro (Risk Index) cho đội máy [S5][S7].
*   **Kiến trúc tích hợp:** Hệ thống cần một lớp trung gian để chuyển đổi dữ liệu đa nguồn (MMS, Modbus, IEC 61850-90-3) về mô hình DT chung. Hitachi Energy (**TXpert Hub**) minh chứng cho khả năng tích hợp thiết bị đa hãng thông qua giao diện chuẩn [S8].

## 3. Ý nghĩa cho VTI
*   **Giải pháp & Cạnh tranh:** VTI không nên cạnh tranh trực tiếp với các nhà sản xuất thiết bị cảm biến (GE, Siemens) mà tập trung vào vai trò **"Nhà tích hợp kiến trúc DT"**. Lợi thế nằm ở việc phát triển phần mềm độc lập có khả năng đọc SCD và kết nối với hạ tầng giám sát dầu online đã đầu tư sẵn của EVNNPT/EVN [S2][S7].
*   **Khả thi tại Việt Nam:**
    *   **Pháp lý:** Dữ liệu vận hành trạm 110 kV có thể bị xếp vào "dữ liệu quan trọng". Giải pháp DT bắt buộc phải chạy **On-premise** hoặc Cloud nội bộ để tuân thủ Luật An ninh dữ liệu (dự kiến 01/12/2027) và Nghị định 356/2025/NĐ-CP [S1].
    *   **Thị trường:** Cơ hội lớn tại các trạm 110–220 kV chưa có giám sát tổng quan, nơi GE chưa phủ sóng như cấp 500 kV. VTI có thể hợp tác với các nhà thầu tích hợp (như 3C) để triển khai [S2].
*   **Mục tiêu 12 tháng:** Đạt mức năng lực **Descriptive** (hiển thị trạng thái thực, topology động) và bước đầu **Diagnostic** (cảnh báo lỗi dựa trên DGA/Nhiệt độ). Mức **Predictive/Prescriptive** cần thêm dữ liệu lịch sử dài hạn.

## 4. Câu hỏi mở / Dữ liệu cần bổ sung
*   **Giao thức thực tế:** Cần xác minh chính xác giao thức truyền thông hiện tại của hệ thống giám sát dầu online và cảm biến nhiệt độ đang dùng tại EVN (Modbus TCP? IEC 61850-90-3 qua MMS?) để thiết kế lớp kết nối [S7].
*   **Tiêu chuẩn nội bộ:** Cần thu thập quy trình/hướng dẫn cụ thể của EVN/EVNNPT về trạm không người trực và hệ thống điều khiển máy tính để đảm bảo tuân thủ quy định vận hành [S1].
*   **Hồ sơ mời thầu (HSMT):** Cần tìm kiếm HSMT gần đây của EVN cho hạng mục giám sát online MBA 110–500 kV để biết tiêu chí kỹ thuật và giá trần, từ đó định vị sản phẩm VTI [S1].

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1