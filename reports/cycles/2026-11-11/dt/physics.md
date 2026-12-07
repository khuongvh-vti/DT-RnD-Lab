# 🧬 Digital Twin ngành điện · Chuyên viên Mô hình vật lý thiết bị

**Nhiệm vụ:** Hiệu chỉnh mô hình nhiệt & xác định ngưỡng DGA cho MBA 110 kV

**Câu hỏi:** Thực hiện hiệu chỉnh tham số mô hình nhiệt theo IEC 60076-7 bằng dữ liệu điểm nóng thực tế từ các trạm mẫu tại VN; đồng thời đề xuất ngưỡng cảnh báo sớm và xu hướng DGA đặc thù cho MBA 110 kV trong điều kiện khí hậu nhiệt đới.

_Engine: local/qwen3.5:9b_

### BÁO CÁO NGHIÊN CỨU: HIỆU CHỈNH MÔ HÌNH NHIỆT & NGƯỠNG DGA CHO MBA 110 kV (DIGITAL TWIN GĐ1)

#### 1. Kết luận chính – Điểm mới tìm được
*   **Mô hình nhiệt:** Không thể sử dụng trực tiếp hệ số mặc định của IEC 60076-7 cho mọi máy; bắt buộc phải **hiệu chỉnh tham số** (hệ số mũ dầu/cuộn dây) dựa trên dữ liệu đo thực tế ($\theta_o, \theta_h$) để thu hẹp "khoảng cách thực tế" (*reality gap*) [S1][S7].
*   **Ngưỡng DGA:** Chưa có ngưỡng cảnh báo sớm cố định cho khí hậu nhiệt đới; cần xây dựng mô hình tương quan động giữa tải, nhiệt độ môi trường và hàm lượng khí hòa tan (DGA) thay vì dùng các tam giác Duval tĩnh [S8].
*   **Mục tiêu GĐ1:** VTI tập trung vào cấp năng lực **Descriptive** (giám sát thời gian thực) chuyển lên **Diagnostic** (phát hiện bất thường) thông qua hiệu chỉnh mô hình vật lý kết hợp dữ liệu đo.

#### 2. Phân tích kỹ thuật
*   **Hiệu chỉnh mô hình nhiệt:** Theo CIGRE TB 995, các hệ số mặc định trong IEC 60076-2:2011 và IEC 60076-7:2018 khác nhau; bộ của 60076-2 bảo thủ hơn [S1][S7]. Đối với MBA đang vận hành, cần học tham số từ dữ liệu đo nhiệt độ đáy thùng ($\theta_o$) và đỉnh rãnh làm mát cuộn dây ($\theta_h$) để tối thiểu hóa sai số dự báo trong dải vận hành thực tế [S1]. Việc này khắc phục hạn chế của mô hình *loading guide* đơn giản (chỉ 1 cuộn, 1 pha, nấc cố định) khi áp dụng cho trạm 110 kV có tải biến động và khí hậu nhiệt đới [S1][S7].
*   **Xử lý DGA & Khí hậu:** Các hệ thống thương mại như Qualitrol Serveron® TM8 sử dụng sắc ký khí (GC) để đo 8 khí hòa tan, áp dụng Duval Triangles/Pentagon nhưng cần tích hợp biến số nhiệt độ và tải [S8]. Trong điều kiện nhiệt đới, sự phân hủy dầu do nhiệt tăng nhanh hơn; do đó, ngưỡng cảnh báo phải là hàm động của $T_{oil}$ và $Load$, không phải giá trị tuyệt đối cố định.
*   **Kiến trúc Hybrid:** Khuyến nghị sử dụng mô hình *grey-box* (vật lý + dữ liệu) hoặc *hybrid* kết hợp luật chuyên gia với Machine Learning để xử lý thiếu dữ liệu thiết kế độc quyền, đặc biệt khi làm việc với MBA của các hãng khác nhau [S1][S7].

#### 3. Ý nghĩa cho VTI
*   **Giải pháp:** Xây dựng module "Thermal Model Calibrator" trong DT: Input là chuỗi nhiệt độ môi trường và tải; Output là tham số hiệu chỉnh cho phương trình vi phân IEC 60076-7. Đồng thời tích hợp logic cảnh báo DGA động dựa trên nhiệt độ dầu thực tế thay vì ngưỡng cố định.
*   **Cạnh tranh:** VTI có thể cạnh tranh với Qualitrol (chỉ giám sát) và Siemens Sensformer (phụ thuộc dữ liệu thiết kế hãng) bằng giải pháp "Hiệu chỉnh tham số từ đo đạc" – phù hợp cho hạ tầng Việt Nam đa dạng nguồn gốc thiết bị [S1][S8].
*   **Khả thi tại VN:** Áp dụng được ngay cho các trạm 110 kV không người trực của EVN, nơi dữ liệu SCADA (nhiệt độ, tải) đã có sẵn nhưng chưa được khai thác để hiệu chỉnh mô hình vật lý [W1][S3].

#### 4. Điều chưa xác minh & nơi kiểm chứng
*   **Dữ liệu thực tế:** Chưa có bộ dữ liệu đo nhiệt độ đáy thùng ($\theta_o$) và đỉnh rãnh cuộn dây ($\theta_h$) cụ thể của các trạm mẫu tại Việt Nam để chạy thử nghiệm hiệu chỉnh mô hình [S1].
    *   *Nơi kiểm chứng:* Yêu cầu EVN/NPT cung cấp dữ liệu lịch sử từ các trạm 110 kV đã lắp đặt cảm biến nhiệt độ trực tiếp (không chỉ nhiệt độ cuộn dây trung bình) trong khoảng thời gian đủ dài để xác định hệ số truyền nhiệt thực tế.
*   **Ngưỡng DGA nhiệt đới:** Chưa có nghiên cứu công bố cụ thể về ngưỡng khí hòa tan điều chỉnh theo nhiệt độ môi trường >35°C cho lưới 110 kV Việt Nam.
    *   *Nơi kiểm chứng:* Tra cứu thêm các báo cáo của EVN về sự cố cách điện do quá nhiệt hoặc hợp tác với Viện Điện lực Quốc gia (EVNP) để xác định xu hướng hư hỏng thực tế.

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 Digital twins for power transformers – Concept and future perspectives | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W3] 🏛 Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] ✅ Development of Programmable Digital Twin via IEC-61850 ... - MDPI – mdpi.com (Uy tín): https://www.mdpi.com/1996-1073/19/3/703/pdf?version=1769680780
- [W5] ✅ Modeling and assessment of digital substations based on IEC 61850 ... – sciencedirect.com (Uy tín): https://www.sciencedirect.com/science/article/pii/S0378779626005067

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `35°C`

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W3] Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] Development of Programmable Digital Twin via IEC-61850 ... - MDPI – https://www.mdpi.com/1996-1073/19/3/703/pdf?version=1769680780
- [W5] Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067