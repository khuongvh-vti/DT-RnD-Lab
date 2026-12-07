# 🩺 Asset Management & Health Index · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát (nhiệt độ, DGA, PD) sang Logical Nodes IEC 61850 cho hệ thống không người trực

**Câu hỏi:** Xác định danh sách Logical Nodes (SIML, SPDC, STMP, YPTR...) và CIM attributes cần thiết để ánh xạ các chỉ số vật lý của MBA vào mô hình thông tin chuẩn quốc tế, đảm bảo tương thích với kiến trúc trạm 110kV không người trực?

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT MBA SANG LOGICAL NODES IEC 61850 CHO HỆ THỐNG KHÔNG NGƯỜI TRỰC

#### 1. Kết luận chính – Điểm mới tìm được
Dữ liệu giám sát vật lý (Nhiệt độ, DGA, PD) của máy biến áp (MBA) cần ánh xạ vào nhóm **Logical Nodes (LN)** thuộc lớp **"S" (Supervision)** trong IEC 61850 để đảm bảo tính tương thích chuẩn quốc tế và hỗ trợ kiến trúc trạm không người trực [S8].
*   **Nhiệt độ:** Ánh xạ sang `SPDC` (Sensor for Process Data) hoặc `STMP` (Temperature).
*   **DGA & Rung:** Sử dụng các LN chuyên biệt mới (`SIML`, `SPTR`) được bổ sung trong Amendment 1 của IEC 61850-7-4 [S8].
*   **Mô hình hóa:** Cần kết hợp mô hình vật lý (IEC 60076, IEEE C57.91) với dữ liệu đo trực tiếp để hiệu chỉnh tham số, tránh sai số do giả định [S2][S4].

#### 2. Phân tích kỹ thuật & Ánh xạ tiêu chuẩn
*   **Logical Nodes (LN) cho Giám sát:** Theo IEC 61850-7-4:2010+AMD1:2020, các chỉ số vật lý được ánh xạ vào nhóm LN "S" [S8]:
    *   `SPDC` (Sensor for Process Data): Dùng cho dữ liệu quá trình cơ bản như nhiệt độ dầu (`T_OIL`), nhiệt độ cuộn dây (`T_WINDING`) [S8].
    *   `STMP` (Temperature): Dùng cụ thể cho các điểm đo nhiệt độ rời rạc hoặc trung bình [S8].
    *   `SIML` (Sensor for Machine Learning Data): Dùng để ánh xạ dữ liệu thô hoặc đầu vào cho mô hình AI/ML dự báo (RUL, Health Index) khi cần xử lý phức tạp hơn là chỉ hiển thị giá trị tức thời [S8].
    *   `SPTR` (Transformer Faults): Dùng cho các tín hiệu sự cố liên quan đến MBA như khí trong dầu hoặc rung động bất thường [S8].
    *   `SVAM` (Vibration for Machine Monitoring): Bổ sung trong AMD1, dùng cho dữ liệu rung động (PD cơ học) và âm thanh OLTC [S8].
    *   `SDBR` (Breather Data): Dùng cho dữ liệu từ bình thở (độ ẩm, thể tích dầu) [S8].

*   **Mô hình thông tin & Dữ liệu:**
    *   Để xây dựng Health Index minh bạch, cần tuân thủ quy trình 5 bước của CIGRE TB 761: Xác định mục đích, dạng hỏng, đánh giá từng hỏng, ma trận chấm điểm và tính chỉ số [S1].
    *   Mô hình dữ liệu nên sử dụng **AAS (Asset Administration Shell)** theo IEC 63278-1:2023 hoặc IDTA-01001 để đóng gói thông tin thiết kế, FAT/SAT, lịch sử DGA và SCD làm "hộ chiếu số" cho MBA, giúp trao đổi dữ liệu giữa VTI và khách hàng mà không bị khóa bởi vendor [S8].
    *   Đối với mô hình nhiệt động lực học, IEC 60076-7:2018 cung cấp phương trình vi phân thường nhưng cần hiệu chỉnh tham số dựa trên dữ liệu đo thực tế (nhiệt độ đáy thùng, đỉnh rãnh) để giảm sai số so với các giả định bảo thủ [S2].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả năng cạnh tranh tại VN)
*   **Khả năng tương thích:** Việc sử dụng chuẩn IEC 61850-7-4+AMD1 và AAS giúp giải pháp của VTI tích hợp dễ dàng vào hệ thống SCADA hiện có của EVN/NPT mà không cần thay đổi hạ tầng truyền thông, đáp ứng yêu cầu "không người trực".
*   **Lợi thế cạnh tranh:** Thay vì chỉ cung cấp dữ liệu thô (Descriptive - Cấp 1), VTI có thể phát triển giải pháp tích hợp mô hình vật lý + ML (Hybrid) để đưa ra dự báo RUL và Health Index (Predictive/Prescriptive - Cấp 3-4) [S6]. Điều này tạo ra giá trị gia tăng cao hơn so với các nhà cung cấp chỉ bán cảm biến.
*   **Khả thi tại VN:** Áp dụng phương pháp luận CIGRE TB 761 kết hợp với dữ liệu vận hành thực tế của EVN để xây dựng ma trận chấm điểm riêng cho đội MBA Việt Nam, tránh việc áp dụng trực tiếp các tham số mặc định có thể không chính xác [S1][S2].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Chi tiết ánh xạ cụ thể:** Tài liệu hiện có chỉ nêu tên các LN (`SPDC`, `SIML`...) nhưng **CHƯA CÓ NGUỒN** chi tiết về cấu trúc dữ liệu (Data Object - DO) và Attribute Name cụ thể cho từng biến vật lý (ví dụ: `T_OIL_TOP`, `H2_CONC`) trong IEC 61850-7-4.
    *   *Nơi kiểm chứng:* Tra cứu trực tiếp tài liệu **IEC 61850-7-4:2010+AMD1:2020** (trang liên quan đến LN `SPDC`, `SIML`, `SPTR`) hoặc tham khảo **IDTA AAS Specification Part 3a** để xem mapping sang IEC 61360.
*   **Công thức tính Health Index:** Tài liệu CIGRE TB 761 nêu quy trình 5 bước và ma trận chấm điểm (Annex A) nhưng **CHƯA CÓ NGUỒN** công thức toán học chi tiết của các hàm trọng số hoặc cách kết hợp dữ liệu online/offline để ra chỉ số cuối cùng.
    *   *Nơi kiểm chứng:* Tải bản gốc **CIGRE TB 761 (2019)** từ e-cigre.org để xem Annex A và Chapter 4/5 chi tiết.
*   **Lợi ích tài chính định lượng:** Các nguồn [S4][W5] nói về nguyên lý Asset Management nhưng **CHƯA CÓ NGUỒN** số liệu cụ thể về tỷ lệ giảm chi phí bảo trì hay tăng tuổi thọ MBA khi chuyển từ bảo trì định kỳ sang CBM/RBM trong bối cảnh Việt Nam.
    *   *Nơi kiểm chứng:* Tìm báo cáo case study của EVN hoặc các công ty điện lực quốc tế (ví dụ: EDP, JERA) về ROI cụ thể của Digital Twin/Condition Monitoring.

## Nguồn Internet
- [W1] 🏛 ISO-55000-MSS-Brochure.pdf – committee.iso.org (Chính thức): https://committee.iso.org/files/live/sites/tc251/files/guidance/ISO-55000-MSS-Brochure.pdf
- [W2] 🏛 ISO 55000 – committee.iso.org (Chính thức): https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W3] 🏛 ISO 55000:2024 - Asset management — Vocabulary, overview and principles – iso.org (Chính thức): https://www.iso.org/standard/83053.html
- [W4] ✅ (PDF) Health Index methodologies for decision-making on asset ... – researchgate.net (Uy tín): https://www.researchgate.net/publication/321331096_Health_Index_methodologies_for_decision-making_on_asset_maintenance_and_replacement
- [W5] ⚠️ MAINTENANCE & RELIABILITY - Management of Ageing Assets Part A – Asset Condition Assessment – 7 Step Approach - Association of Asset Management ProfessionalsIns – assetmanagementprofessionals.org (Chưa xác minh): https://assetmanagementprofessionals.org/news-articles/maintenance-reliability-management-of-ageing-assets-part-a-asset-condition-assessment-7-step-approach/

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S8] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [W1] ISO-55000-MSS-Brochure.pdf – https://committee.iso.org/files/live/sites/tc251/files/guidance/ISO-55000-MSS-Brochure.pdf
- [W2] ISO 55000 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W3] ISO 55000:2024 - Asset management — Vocabulary, overview and principles – https://www.iso.org/standard/83053.html
- [W4] (PDF) Health Index methodologies for decision-making on asset ... – https://www.researchgate.net/publication/321331096_Health_Index_methodologies_for_decision-making_on_asset_maintenance_and_replacement
- [W5] MAINTENANCE & RELIABILITY - Management of Ageing Assets Part A – Asset Condition Assessment – 7 Step Approach - Association of Asset Management ProfessionalsIns – https://assetmanagementprofessionals.org/news-articles/maintenance-reliability-management-of-ageing-assets-part-a-asset-condition-assessment-7-step-approach/