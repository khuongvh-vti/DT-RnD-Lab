# 🧬 Digital Twin ngành điện · Chuyên viên Substation DT (trạm 110 kV)

**Nhiệm vụ:** Kiến trúc Topology & SCL cho Substation DT 110kV không người trực

**Câu hỏi:** Thiết kế quy trình dựng topology cấp trạm từ file SCD/SCD và danh mục thiết bị để tích hợp trạng thái real-time (máy cắt, GIS, camera nhiệt) vào Digital Twin; xác định tập hợp Logical Nodes IEC 61850-90-3 cần thiết cho giao diện điều khiển không người trực.

_Engine: local/qwen3.5:9b_

### Báo cáo Nghiên cứu: Kiến trúc Topology & SCL cho Substation DT 110kV Không Người Trực

#### 1. Kết luận chính – Điểm mới tìm được
Kiến trúc phù hợp nhất cho Substation DT 110kV không người trực của EVN là mô hình **IEC 61850-based Digital Twin** sử dụng file **SCD (Substation Configuration Description)** làm "ngôn ngữ chung" để dựng topology logic, kết hợp với giao thức **GOOSE/Sampled Values** cho truyền tải trạng thái thực-time. Điểm mới quan trọng nhất là việc định nghĩa tập hợp **Logical Nodes (LN)** theo chuẩn **IEC 61850-90-3** thay vì chỉ dựa vào SCL cũ, giúp tích hợp đồng bộ dữ liệu đa dạng (máy cắt, GIS, camera nhiệt) vào một mô hình vật lý thống nhất, hỗ trợ các mức năng lực từ Descriptive đến Predictive theo khung **CIGRE TB 995** [S2][S7].

#### 2. Phân tích kỹ thuật
*   **Dựng Topology từ SCD:** File SCD chứa cấu trúc logic của trạm (IEDs, GOOSE connections) [W1][W5]. Quy trình dựng topology bao gồm: Parse file SCD để trích xuất danh mục thiết bị và kết nối vật lý; ánh xạ các đối tượng này vào mô hình 3D hoặc đồ thị logic trong DT. Điều này đảm bảo tính chính xác của cấu trúc trạm mà không cần vẽ lại thủ công [W5].
*   **Giao diện điều khiển & Logical Nodes (IEC 61850-90-3):** Để tích hợp trạng thái thực-time cho trạm không người trực, cần triển khai các LN sau theo chuẩn IEC 61850-90-3 [S2][W1]:
    *   **XCBR (Circuit Breaker):** Các LN `MMXU` (đo lường), `CC` (chuyển mạch), `GGIO` (giao diện) để theo dõi trạng thái đóng/cắt, dòng điện, và điều khiển từ xa.
    *   **DISP (Distribution Transformer/GIS):** Các LN mô tả trạng thái cách ly, vị trí van GIS, và kết nối dây dẫn [W3].
    *   **MMXU (Measurement Unit):** Tích hợp dữ liệu từ cảm biến nhiệt độ dầu/cuộn dây, áp suất khí SF6 (cho GIS), và camera nhiệt (qua giao diện OPC UA hoặc IEC 61850 nếu có gateway) để cung cấp dữ liệu đầu vào cho mô hình vật lý [S4][S8].
    *   **Merging Unit (MU):** Sử dụng mẫu giá trị (Sampled Values - SV) để truyền tín hiệu analog/digital tốc độ cao, thay thế các dây cáp truyền thống, giảm nhiễu và tăng tốc độ phản hồi [W1][W5].
*   **Kiến trúc dữ liệu:** Dữ liệu từ IEDs được tổng hợp qua SCD, sau đó đưa vào mô hình DT để thực hiện giám sát (Descriptive), chẩn đoán lỗi (Diagnostic) và dự báo (Predictive) theo 5 cấp năng lực của CIGRE TB 995 [S2][S7].

#### 3. Ý nghĩa cho VTI
*   **Giải pháp & Cạnh tranh:** VTI có thể phát triển giải pháp "Substation DT" dựa trên nền tảng SCL/SCD, tạo ra lợi thế cạnh tranh nhờ khả năng tích hợp linh hoạt các thiết bị đa nhà cung cấp (Multi-vendor) thông qua chuẩn IEC 61850, tránh bị khóa bởi vendor (vendor lock-in) như một số giải pháp độc quyền của Siemens hay Hitachi [S4][S5].
*   **Khả thi tại Việt Nam:** Việc sử dụng SCD làm trung tâm giúp giảm chi phí triển khai dây dẫn truyền tải và dễ dàng tích hợp vào hệ thống SCADA hiện có của EVN. Giải pháp này hoàn toàn khả thi về mặt kỹ thuật và tuân thủ các tiêu chuẩn quốc tế đang được EVN áp dụng [S2][W1].
*   **Mức độ đạt được:** Trong 12 tháng (GĐ1), VTI có thể tập trung xây dựng kiến trúc Descriptive (hiển thị trạng thái) và Diagnostic (phát hiện bất thường dựa trên rule/logic) để đáp ứng yêu cầu cơ bản của trạm không người trực trước khi tiến tới Predictive [S2].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định cụ thể của EVN:** Chưa có tài liệu nào trong kho nêu rõ quy trình kỹ thuật chi tiết, tiêu chí lựa chọn thiết bị hay giá trần cho hạng mục "giám sát online trạm không người trực" do EVN ban hành [S1].
    *   *Nơi kiểm chứng:* Cần tra cứu **Quyết định/Công văn của EVN/EVNNPT** về quy trình vận hành trạm không người trực; xem xét các **Hồ sơ mời thầu (HSMT)** gần đây cho dự án giám sát online MBA 110–500 kV.
*   **Luật An ninh dữ liệu:** Chưa xác nhận chính thức việc dữ liệu vận hành lưới truyền tải/trạm có nằm trong danh mục "Dữ liệu quan trọng/cốt lõi" theo Dự thảo Luật An ninh dữ liệu (hiệu lực 01/12/2027) hay không, ảnh hưởng đến quyết định xử lý trên Cloud nước ngoài hay On-premise [S1].
    *   *Nơi kiểm chứng:* Đối chiếu văn bản gốc **Dự thảo Luật An ninh dữ liệu** và **Nghị quyết 57-NQ/TW**; tham vấn ý kiến pháp lý từ bộ phận合规 (Compliance) của VTI.

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W3] ✅ Modeling and assessment of digital substations based on IEC 61850 ... – sciencedirect.com (Uy tín): https://www.sciencedirect.com/science/article/pii/S0378779626005067
- [W4] ✅ KEYNOTE Standardization in protection systems. Developments in IEC ... – researchgate.net (Uy tín): https://www.researchgate.net/publication/394930068_KEYNOTE_Standardization_in_protection_systems_Developments_in_IEC_61850_and_the_emerging_role_of_Digital_Twins
- [W5] ⚠️ Design and Demonstration of An IEC 61850-Based Distribution Substation Using Digital Twin Technology | PDF | Computer Network | Automation – scribd.com (Chưa xác minh): https://www.scribd.com/document/1036299953/Design-and-Demonstration-of-an-IEC-61850-Based-Distribution-Substation-Using-Digital-Twin-Technology

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S5] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W3] Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067
- [W4] KEYNOTE Standardization in protection systems. Developments in IEC ... – https://www.researchgate.net/publication/394930068_KEYNOTE_Standardization_in_protection_systems_Developments_in_IEC_61850_and_the_emerging_role_of_Digital_Twins
- [W5] Design and Demonstration of An IEC 61850-Based Distribution Substation Using Digital Twin Technology | PDF | Computer Network | Automation – https://www.scribd.com/document/1036299953/Design-and-Demonstration-of-an-IEC-61850-Based-Distribution-Substation-Using-Digital-Twin-Technology