# 🧬 Digital Twin ngành điện · Chuyên viên Substation DT (trạm 110 kV)

**Nhiệm vụ:** Xây dựng topology DT cấp trạm từ SCD & xác định chức năng giá trị nhất

**Câu hỏi:** Thiết kế quy trình dựng Topology Substation DT 110 kV từ file SCD và danh mục thiết bị để hiển thị trạng thái real-time; đồng thời đánh giá các chức năng DT (giám sát, dự báo, điều khiển) có giá trị cao nhất cho trạm không người trực.

_Engine: local/qwen3.5:9b_

### BÁO CÁO NHIỆM VỤ: XÂY DỰNG TOPOLOGY DT CẤP TRẠM TỪ SCD & XÁC ĐỊNH GIÁ TRỊ CHỨC NĂNG

#### 1. Kết luận chính – Điểm mới tìm được
*   **Kiến trúc Topology:** Có thể dựng topology Substation DT từ file SCD (IEC 61850-6) bằng cách ánh xạ cấu trúc logic trong `SCL` sang mô hình vật lý thực tế, sử dụng Knowledge Graph để liên kết các IED và Asset [W2].
*   **Chức năng giá trị cao nhất cho Trạm 110 kV không người trực:** Không phải là "tự động hóa điều khiển" (Autonomous), mà là **"Chẩn đoán & Dự báo rủi ro tích hợp đa nguồn"** (Descriptive + Predictive). Cụ thể: Tổng hợp cảnh báo từ nhiều lớp (nhiệt, DGA, môi trường) để giảm báo động giả và đề xuất kế hoạch bảo dưỡng chủ động [S3], [S6].
*   **Mức độ VTI có thể đạt:** Trong 12 tháng (GĐ1), VTI hoàn toàn khả thi để đạt cấp **Descriptive** (hiển thị trạng thái) và bước đầu **Predictive** (dự báo đơn giản dựa trên luật/đường cong) cho các trạm 110 kV, nhờ vào việc tích hợp dữ liệu từ thiết bị giám sát hiện có thay vì tự xây dựng mô hình vật lý phức tạp [S4], [S7].

#### 2. Phân tích kỹ thuật
*   **Quy trình dựng Topology từ SCD:**
    *   File SCD chứa cấu trúc hệ thống (Topology) và thông tin IED theo chuẩn IEC 61850-6 [W1].
    *   Phương pháp: Phân tích cấu trúc file SCD để trích xuất mối quan hệ logic giữa các thiết bị (Switch, GIS, Transformer), sau đó ánh xạ sang mô hình vật lý thực tế (Physical Model) và kết nối với dữ liệu thời gian thực (Real-time data) từ IED [W2].
    *   Kết quả: Tạo ra bản đồ số (Digital Map) phản ánh topology thực và trạng thái vận hành của trạm.

*   **Xác định chức năng giá trị cao:**
    *   Theo CIGRE TB 995, cấp độ DT từ Descriptive đến Autonomous được phân định rõ ràng [S3].
    *   Đối với trạm 110 kV không người trực, rào cản lớn nhất là "dữ liệu thiếu/kém chất lượng" và "báo động giả" [S6]. Do đó, giá trị cốt lõi nằm ở việc **tổng hợp cảnh báo** (hợp nhất dữ liệu nhiệt, DGA, OLTC) để đưa ra quyết định bảo trì chủ động thay vì chỉ hiển thị trạng thái đơn thuần.
    *   Các giải pháp thương mại hiện tại (Siemens Sensformer, GE Perception) tập trung mạnh vào mô hình vật lý chi tiết và dự báo quá tải [S4], [S7]. Tuy nhiên, đối với trạm 110 kV đa dạng nguồn gốc thiết bị, việc xây dựng mô hình vật lý từ đầu là không khả thi về chi phí.

#### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại VN)
*   **Chiến lược cạnh tranh:** VTI nên tập trung vào vai trò **"Lớp tích hợp & Phân tích"** (Integration & Analytics Layer) thay vì cố gắng làm thay thế toàn bộ phần cứng giám sát hoặc xây dựng mô hình vật lý phức tạp cho từng máy biến áp.
    *   Giải pháp: Sử dụng công cụ trích xuất SCD để dựng Topology, sau đó kết nối với các hệ thống giám sát đang có (GE MS3000, Qualitrol QTMS, hoặc tủ giám sát nội bộ) qua giao thức IEC 61850/Modbus [S7], [S8].
    *   Giá trị mang lại: Giảm báo động giả bằng cách chéo kiểm tra dữ liệu đa miền (ví dụ: nhiệt độ tăng + DGA bất thường = cảnh báo sớm), hỗ trợ ra quyết định cho trạm không người trực.
*   **Tính khả thi tại VN:**
    *   EVN đang có xu hướng chuyển đổi số và triển khai trạm không người trực [S2].
    *   VTI có lợi thế nếu tập trung vào các trạm 110 kV (thị trường lớn hơn 500 kV) nơi thiết bị đa dạng, cần giải pháp linh hoạt hơn là mô hình "born connected" của Siemens/GE chỉ dành cho thiết bị cùng hãng [S4].
    *   Tuân thủ an ninh dữ liệu: Xử lý DT tại Việt Nam (On-premise) để đáp ứng yêu cầu về dữ liệu quan trọng trước khi Luật An ninh dữ liệu có hiệu lực (dự kiến 01/12/2027) [S2].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế của EVN:** Tài liệu chỉ rõ GE sử dụng Perception Server và kết nối qua WAN EVNNPT, nhưng chưa nêu cụ thể giao thức truyền tải (IEC 61850 MMS/GOOSE hay Modbus TCP) giữa MS3000 và Perception Server.
    *   *Nơi kiểm chứng:* Cần yêu cầu PTC3 hoặc đơn vị triển khai dự án tại Phú Lâm, Pleiku 2 để xác minh giao thức thực tế đang dùng [S7].
*   **Tiêu chí kỹ thuật & Giá trần:** Chưa có Hồ sơ mời thầu (HSMT) cụ thể của EVN/EVNNPT cho hạng mục giám sát online MBA 110–500 kV để biết tiêu chí kỹ thuật mẫu và giá trần.
    *   *Nơi kiểm chứng:* Cần anh Khương bổ sung từ bộ phận kinh doanh hoặc truy cập các trang đấu thầu công khai [S2].
*   **Quy định EVN về trạm không người trực:** Chưa có văn bản quy phạm pháp lý cụ thể của EVN/EVNNPT về đặc tính kỹ thuật mẫu cho hệ thống điều khiển máy tính và giám sát online tại trạm không người trực.
    *   *Nơi kiểm chứng:* Cần tra cứu các quy trình nội bộ hoặc hướng dẫn kỹ thuật mới nhất từ EVN [S2].

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 Multi-dimensional Visualization Method of SCD File Information of ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10166509
- [W3] 🏛 IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W4] ✅ Modeling and assessment of digital substations based on IEC 61850 ... – sciencedirect.com (Uy tín): https://www.sciencedirect.com/science/article/pii/S0378779626005067
- [W5] ⚠️ THIẾT KẾ HỆ THỐNG WEB GIÁM SÁT THỜI GIAN THỰC CHO TRẠM 110 KV ỨNG DỤNG TRONG ĐÀO TẠO KỸ SƯ ĐIỆN
							| Tạp chí Thiết bị Giáo dục – vjol.info.vn (Chưa xác minh): https://vjol.info.vn/tctbgd/article/view/135209

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-6`

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S5] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S8] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] Multi-dimensional Visualization Method of SCD File Information of ... – https://ieeexplore.ieee.org/document/10166509
- [W3] IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W4] Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067
- [W5] THIẾT KẾ HỆ THỐNG WEB GIÁM SÁT THỜI GIAN THỰC CHO TRẠM 110 KV ỨNG DỤNG TRONG ĐÀO TẠO KỸ SƯ ĐIỆN
							| Tạp chí Thiết bị Giáo dục – https://vjol.info.vn/tctbgd/article/view/135209