# 🧬 Digital Twin ngành điện · Chuyên viên Substation DT (trạm 110 kV)

**Nhiệm vụ:** Xây dựng Topology DT cấp trạm từ SCD

**Câu hỏi:** Phát triển quy trình tự động hóa việc dựng topology Digital Twin cấp trạm 110 kV (bao gồm máy cắt, GIS, cáp) từ file SCD và danh mục thiết bị để hiển thị trạng thái real-time.

_Engine: local/qwen3.5:9b_

### BÁO CÁO NGHIÊN CỨU: XÂY DỰNG TOPOLOGY DT CẤP TRẠM TỪ SCD (110 kV)

#### 1. Kết luận chính
Việc tự động hóa dựng Topology Digital Twin từ file **SCD** là bước nền tảng bắt buộc để đạt được cấp năng lực **Descriptive (Cấp 1)** theo khung **CIGRE TB 995** [S5]. Quy trình này không chỉ hiển thị trạng thái thiết bị mà còn phải tái tạo logic liên kết vật lý (cáp, máy cắt) và chức năng (SCADA) để hỗ trợ các cấp cao hơn. Tại Việt Nam, giải pháp này khả thi cao nếu xử lý đúng chuẩn **IEC 61850-6** và tích hợp với hạ tầng hiện có của EVN, nhưng cần lưu ý về an ninh mạng khi kết nối lên Cloud [S4].

#### 2. Phân tích kỹ thuật
*   **Cơ sở dữ liệu Topology (SCD):** File SCD (Substation Configuration Description) chứa định nghĩa cấu trúc trạm theo chuẩn **IEC 61850-6** [W1, W2]. Nó bao gồm mô tả các đối tượng logic (LNode), thiết bị vật lý (IEDs) và quan hệ kết nối. Để dựng Topology DT, cần một trình phân tích (Parser) đọc SCD để trích xuất:
    *   Danh mục tài sản: Máy cắt, GIS, Cáp, MBA [S1].
    *   Logic liên kết: Mối quan hệ giữa IED và điểm đo lường (DO/AI), cấu hình **SCL** (Substation Configuration Language) [W1].
*   **Kiến trúc tích hợp:** Hệ thống DT cần ánh xạ dữ liệu từ SCD vào mô hình 3D hoặc đồ thị logic để hiển thị trạng thái thực-time. Các nguồn [W1, W4] xác nhận việc sử dụng nền tảng tuân thủ **IEC 61850** cho phép tạo ra "Programmable Digital Twin" có thể lập trình và triển khai linh hoạt.
*   **Mức độ đạt được:** Từ SCD, VTI có thể dễ dàng đạt **Cấp 1 (Descriptive)**: Hiển thị trạng thái đóng/mở, nhiệt độ, dòng điện theo thời gian thực [S5]. Để lên cấp 2 (**Diagnostic**), cần bổ sung dữ liệu vận hành và thuật toán phát hiện bất thường; từ SCD chỉ là đầu vào cấu trúc, chưa đủ để chẩn đoán lỗi sâu nếu thiếu dữ liệu lịch sử hoặc mô hình vật lý chi tiết.
*   **Tiêu chuẩn liên quan:** Quy trình phải đảm bảo tính nhất quán với **IEC 61850-7-4** (tiêu chuẩn hóa thông tin) và các yêu cầu về an ninh mạng như **IEC 62443** [S4].

#### 3. Ý nghĩa cho VTI
*   **Giải pháp:** VTI có thể phát triển module "SCD-to-Topology" làm lõi của giải pháp DT cấp trạm, giúp khách hàng (EVN) tự động hóa việc cập nhật mô hình khi có thay đổi thiết kế hoặc nâng cấp phần cứng, giảm thiểu sai sót thủ công.
*   **Cạnh tranh:** Đây là điểm mạnh so với các đối thủ chỉ cung cấp phần mềm giám sát đơn lẻ. VTI sẽ bán được giải pháp "End-to-End" từ cấu trúc (SCD) đến vận hành.
*   **Khả thi tại VN:** Phù hợp với xu hướng chuyển đổi số của EVN và yêu cầu về trạm không người trực [S1]. Giải pháp nên chạy **On-premise** hoặc Hybrid Cloud để tuân thủ Luật An ninh dữ liệu, tránh rủi ro khi gửi SCD/SCD lên Cloud nước ngoài nếu dữ liệu được xếp vào danh mục quan trọng [S1].

#### 4. Điều chưa xác minh & nơi kiểm chứng
*   **Quy trình chi tiết từ SCD:** Các tài liệu hiện có [W1, W2, W4] chỉ đề cập đến khái niệm và lợi ích của việc dùng IEC 61850 cho DT, nhưng **CHƯA CÓ NGUỒN** quy trình cụ thể (step-by-step algorithm) để chuyển đổi file SCD thành Topology DT hoàn chỉnh với đầy đủ các loại cáp, GIS và máy cắt như yêu cầu đề bài.
    *   *Nơi kiểm chứng:* Cần tra cứu tài liệu kỹ thuật của IEC 61850-6:2019 (Ed.2) về phần "Topology Management" hoặc các whitepaper chuyên sâu từ Siemens/Hitachi về quy trình tích hợp SCD vào SCADA/DT cụ thể cho trạm 110 kV.
*   **Yêu cầu của EVN:** Chưa có văn bản chính thức nào trong kho [S#] quy định chi tiết kỹ thuật về "Topology DT" mà EVN yêu cầu trong các dự án giám sát online hiện tại (chỉ có thông tin chung về dự án 500 kV).
    *   *Nơi kiểm chứng:* Cần liên hệ trực tiếp với Ban Kỹ thuật Dự án hoặc tra cứu Hồ sơ mời thầu (HSMT) gần nhất của EVN/EVNNPT cho hạng mục "Giám sát online trạm biến áp".

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W3] 🏛 Digital twins for power transformers – Concept and future perspectives | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] ✅ Development of Programmable Digital Twin via IEC-61850 ... - MDPI – mdpi.com (Uy tín): https://www.mdpi.com/1996-1073/19/3/703
- [W5] ✅ Modeling and assessment of digital substations based on IEC 61850 ... – sciencedirect.com (Uy tín): https://www.sciencedirect.com/science/article/pii/S0378779626005067

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-6`, `IEC 61850-7-4`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W3] Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] Development of Programmable Digital Twin via IEC-61850 ... - MDPI – https://www.mdpi.com/1996-1073/19/3/703
- [W5] Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067