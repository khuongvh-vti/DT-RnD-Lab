# 🧬 Digital Twin ngành điện · Chuyên viên Substation DT (trạm 110 kV)

**Nhiệm vụ:** Xây dựng Topology & Trạng thái Real-time từ SCD

**Câu hỏi:** Thiết kế quy trình dựng Topology cấp trạm 110 kV và liên kết trạng thái thiết bị (máy cắt, GIS, MBA) từ file SCD/SCD để phục vụ hiển thị trên Digital Twin.

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Xây dựng Topology & Trạng thái Real-time từ SCD cho Substation DT 110 kV

## 1. Kết luận chính (Key Findings)
*   **Cơ sở dữ liệu nền tảng:** File **SCD** (System Configuration Description) theo chuẩn **IEC 61850-6** là nguồn duy nhất để trích xuất topology logic và liên kết thiết bị (IED, CB, GIS, CT/PT) một cách chính xác cho Digital Twin [W4].
*   **Quy trình kỹ thuật:** Cần quy trình "Parse SCD $\rightarrow$ Map Logic Node $\rightarrow$ Link Real-time Data" để đồng bộ trạng thái vật lý lên mô hình ảo.
*   **Mục tiêu 12 tháng:** VTI có thể đạt mức **Descriptive (Cấp 1)** và một phần **Diagnostic (Cấp 2)** theo khung năng lực CIGRE TB 995 [S3] trong giai đoạn GĐ1, tập trung vào hiển thị trạng thái và cảnh báo cơ bản thay vì dự báo tiên tiến.

## 2. Phân tích kỹ thuật
*   **Trích xuất Topology từ SCD:** Theo **IEC 61850-6**, file SCD chứa cấu trúc logic của trạm (Logical Nodes, Data Objects) [W4]. Để dựng Substation DT, hệ thống phải giải mã SCD để xác định mối quan hệ kết nối giữa các thiết bị (ví dụ: Máy cắt CB1 nằm trên nhánh nào của GIS, CT/PT phục vụ cho dòng nào). Đây là bước bắt buộc trước khi tích hợp dữ liệu đo đạc.
*   **Liên kết Trạng thái Real-time:** Dữ liệu thời gian thực từ IED (Máy cắt, MBA) cần được ánh xạ ngược lại vào các Logical Node trong mô hình SCD để cập nhật trạng thái (Open/Close, Faulted, Load) trên Digital Twin [W1].
*   **Kiến trúc đề xuất:** Sử dụng kiến trúc phân tầng:
    1.  *Data Acquisition:* Thu thập dữ liệu từ IED qua GOOSE/MMS hoặc Merging Units (MU).
    2.  *Topology Engine:* Giải tích SCD để dựng cây topology trạm 110 kV.
    3.  *State Estimation/Sync:* Đồng bộ trạng thái vật lý vào mô hình ảo dựa trên ID thiết bị trong SCD [W5].

## 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh)
*   **Chiến lược cạnh tranh:** Thay vì bán phần cứng giám sát riêng lẻ, VTI có thể cung cấp giải pháp **"Open Substation DT"** – một lớp phần mềm độc lập đọc file SCD của các nhà thầu thiết kế trạm (EVN, NPT) để dựng mô hình 3D và trạng thái logic, giảm rào cản "Vendor Lock-in" so với Hitachi/Siemens [S1][S2].
*   **Khả năng triển khai tại VN:** Phù hợp cho các trạm 110 kV không người trực đang được EVN đầu tư. VTI có thể tích hợp vào hạ tầng hiện có (nếu đã có SCD chuẩn) hoặc yêu cầu nhà thầu thiết kế cung cấp file SCD làm đầu vào bắt buộc [W4].
*   **Đánh giá năng lực:** Trong 12 tháng, VTI tập trung xây dựng module "Topology Parser" và "State Sync" để đạt mức **Descriptive** (hiển thị trạng thái thực) và bước đầu **Diagnostic** (cảnh báo lỗi dựa trên logic topology) theo CIGRE TB 995 [S3].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Chi tiết thuật toán Map SCD:** Tài liệu chỉ nêu khái niệm trích xuất từ SCD, chưa có công thức hoặc thư viện cụ thể để ánh xạ Logical Node sang Asset ID cho Substation DT chi tiết (cần kiểm chứng trên tài liệu kỹ thuật của IEC 61850-7-2 hoặc các bài báo về "IED-to-DT mapping" [W4][W5]).
*   **Hiệu năng xử lý SCD lớn:** Chưa có số liệu về thời gian xử lý file SCD cho trạm 110 kV phức tạp (nhiều GIS, nhiều nhánh) để đảm bảo tính Real-time (cần kiểm chứng trên benchmark phần mềm giải tích SCL).
*   **Quy chuẩn nội bộ EVN/NPT:** Chưa xác định được quy trình cụ thể của EVN về việc quản lý và cung cấp file SCD cho các đơn vị bên thứ ba (cần kiểm chứng tại EVNNPT hoặc NPT về chính sách dữ liệu thiết kế số hóa).

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 CIGRE > Articles > Transforming Transformers: The Power of Digitalisation – cigre.org (Chính thức): https://www.cigre.org/article/transforming-transformers-the-power-of-digitalisation
- [W3] 🏛 Digital twins for power transformers – Concept and future perspectives | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] 🏛 IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W5] ✅ Modeling and assessment of digital substations based on IEC 61850 ... – sciencedirect.com (Uy tín): https://www.sciencedirect.com/science/article/pii/S0378779626005067

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-6`, `IEC 61850-7-2`

## Nguồn trong kho
- [S1] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] CIGRE > Articles > Transforming Transformers: The Power of Digitalisation – https://www.cigre.org/article/transforming-transformers-the-power-of-digitalisation
- [W3] Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W5] Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067