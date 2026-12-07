# Báo cáo 3 ngày Phòng R&D – 18/11/2026

> Module trong chu kỳ: Digital Twin ngành điện, Online Monitoring & Chẩn đoán, Asset Management & Health Index, BESS & Tích hợp năng lượng tái tạo, Thị trường, Đấu thầu & Cơ hội VTI

Chào anh Khương,

Dưới đây là báo cáo tổng hợp và phản biện chéo các đầu việc nghiên cứu của Phòng R&D Năng lượng & Công nghệ (VTICorp) trong chu kỳ 3 ngày qua. Báo cáo tập trung vào những kết quả mới đã được xác minh nguồn và các lỗ hổng cần giải quyết ngay để đảm bảo tính chính xác trước khi đưa ra quyết định chiến lược.

---

# BÁO CÁO TỔNG HỢP NGHIÊN CỨU – CHU KỲ 3 NGÀY
**Người lập:** Trưởng phòng R&D Năng lượng & Công nghệ (VTICorp)
**Ngày báo cáo:** [Ngày hiện tại]
**Phạm vi:** Các Module Digital Twin, Online Monitoring, Asset Health, BESS & Thị trường.

## Tóm tắt điều hành – điểm mới trong 3 ngày (3–5 ý)
1.  **Xác định phương pháp luận cốt lõi:** Đã thống nhất phương pháp **"Grey-box Modeling"** (Kết hợp vật lý IEC + ML hiệu chỉnh tham số) làm nền tảng cho toàn bộ giải pháp Digital Twin MBA tại VN, thay vì mô hình Black-box thuần túy để đảm bảo tính giải thích được (Explainability).
2.  **Chiến lược thị trường:** Xác định rõ VTI không cạnh tranh trực tiếp với GE Vernova/Siemens về phần cứng cảm biến cấp cao (500kV), mà tập trung vào vai trò **"Lớp tích hợp độc lập" (Aggregator)** cho các trạm 110–220 kV, tận dụng dữ liệu từ thiết bị hiện có của EVN.
3.  **Rào cản pháp lý & Dữ liệu:** Xác nhận yêu cầu bắt buộc chạy giải pháp **On-premise** tại VN do tính chất nhạy cảm của dữ liệu vận hành MBA (Luật Dữ liệu số), đồng thời thiếu nguồn xác minh cụ thể về quy chuẩn đấu thầu BESS 110 kV trong 30 ngày tới.
4.  **Kế hoạch triển khai:** Đề xuất Pilot Q1/2027 tại các trạm 110–220 kV chưa có giám sát online hoặc đang dùng thiết bị cũ, ưu tiên tích hợp lớp DT lên hệ thống SCADA hiện hữu.

---

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 Digital Twin ngành điện – GĐ1 Nền tảng tri thức
*   **Mô hình nhiệt MBA (Chuyên viên Mô hình vật lý):**
    *   **Kết quả mới:** Xác nhận không nên dùng thử nghiệm phát nóng mở rộng cho MBA đang vận hành. Giải pháp khả thi là hiệu chỉnh hệ số truyền nhiệt và đặc tính dầu dựa trên dữ liệu đo thực tế ($\theta_o$, $\theta_h$) theo phương pháp "Grey-box" [S1].
    *   **Bối cảnh VN:** Bắt buộc tích hợp mô hình dự báo nhiệt độ môi trường (Ambient forecasting) thay vì dùng giá trị trung bình cố định do xu hướng nắng nóng cực đoan tại VN [W3].
*   **Topology DT cấp trạm (Chuyên viên Substation DT):**
    *   **Kết quả mới:** Xác định quy trình tự động hóa dựng Topology từ file **SCD** (IEC 61850-6) là bước bắt buộc để đạt cấp năng lực Descriptive (Cấp 1). Đây là nền tảng cho các cấp cao hơn [W1, W2].
*   **Tiêu chuẩn & Kiến trúc (Chuyên viên Tiêu chuẩn):**
    *   **Kết quả mới:** Xác định danh mục Logical Nodes (LN) cụ thể: `SPDC` (Nhiệt/DGA/PD), `SVAM` (Rung), `STMP` (Nhiệt). Giao thức khuyến nghị cho trạm 110 kV là **IEC 61850 MMS/GOOSE** để tương thích SCADA EVN [W4, W5].

### 📡 Online Monitoring & Chẩn đoán
*   **Phóng điện cục bộ (PD) (Chuyên viên PD):**
    *   **Kết quả mới:** Phân bổ công nghệ theo thiết bị: MBA/GIS 500 kV ưu tiên **UHF + HFCT**; Cáp ngầm chỉ dùng được **HFCT/Fiber Optic**; Tủ trung thế ưu tiên **TEV/AE** [W1, W2].
    *   **Lưu ý:** Ngưỡng cảnh báo cần chuyển từ tuyệt đối sang "Trend-based" (dựa trên tốc độ tăng khí/xu hướng) [S1, S6].
*   **DGA & Dầu cách điện (Chuyên viên DGA):**
    *   **Kết quả mới:** Xác nhận tiêu chuẩn **CIGRE TB 783** là tài liệu duy nhất định nghĩa quy trình kiểm chứng độ chính xác DGA online (so sánh trực tiếp với Lab Offline). Đa số hệ thống thương mại có sai số >50% ở nồng độ khí thấp (<10 ppm) [W4].
    *   **Cấu hình tối thiểu:** MBA 110 kV không người trực cần cảm biến nhiệt sợi quang (Fiber Optic, ±1°C) thay thế điện trở truyền thống và giám sát sứ Bushing (C1/tanδ) [W3].

### 🩺 Asset Management & Health Index
*   **Xây dựng Health Index (HI) (Chuyên viên HI):**
    *   **Kết quả mới:** Đề xuất công thức HI tổng hợp: $HI = w_1 \cdot HI_{DGA} + w_2 \cdot HI_{Thermal} + w_3 \cdot HI_{Electrical}$, với trọng số ($w$) được hiệu chuẩn theo FMEA của từng đội máy [S4].
    *   **Cold Start:** Khi thiếu dữ liệu lịch sử, bắt buộc dùng mô hình vật lý làm khung và kỹ thuật sinh dữ liệu tổng hợp (**SMOTE**) để huấn luyện ban đầu [S1].
*   **Benchmark & Đối thủ (Chuyên viên Benchmark):**
    *   **Kết quả mới:** GE Vernova (MS 3000 + Kelman) đang nắm lợi thế "Installed Base" tại EVNNPT cấp 500 kV. VTI nên định vị là đơn vị tích hợp độc lập đọc dữ liệu từ các thiết bị này để xây dựng mô hình DT chi tiết hơn [S2, S3].

### 🔋 BESS & Tích hợp NLTT
*   **Kiến trúc giám sát (Chuyên viên Công nghệ BESS):**
    *   **Trạng thái:** **CHƯA CÓ NGUỒN** cụ thể về kiến trúc Cell-BMS-PCS-EMS cho cảnh báo sớm Thermal Runaway trong kho tài liệu hiện có. Chỉ có thể suy luận dựa trên nguyên lý tương đồng với MBA [W1-W5].
    *   **Tiêu chuẩn:** Cần kiểm chứng ngay các tiêu chuẩn **UL 9540A**, **NFPA 855**, **IEC 62933** về ngưỡng cảnh báo khí H2/CO trong pin.

### 📊 Thị trường, Đấu thầu & Cơ hội VTI
*   **Phân tích đấu thầu (Chuyên viên Phân tích):**
    *   **Kết quả mới:** Trong 30 ngày tới, **CHƯA CÓ NGUỒN** gói thầu TBA/HSMT cụ thể của EVN/EVNNPT yêu cầu SCADA/Digital Twin cho MBA. Chỉ ghi nhận các dự án đã hoàn thành (GE MS3000 tại Phú Lâm, Pleiku 2...) [W1-W5].
*   **Khả năng triển khai Pilot:**
    *   **Kết quả mới:** Q4/2026 – Q1/2027 là thời điểm vàng để triển khai Pilot tại các trạm 110–220 kV. Rào cản lớn nhất là thiếu dữ liệu lịch sử và tích hợp hệ thống [S5].

---

## Tài liệu mới vào kho
*   **Không có tài liệu mới** được cập nhật vào kho kiến thức trong chu kỳ này (dữ liệu vẫn dựa trên kho [S#] và nguồn web [W#] từ các chu kỳ trước).

---

## Cơ hội & tin đáng chú ý cho VTI
1.  **Cơ hội thị trường:** Xu hướng chuyển đổi số của EVN (Thông tư quy định hệ thống truyền tải phân phối) đang thúc đẩy yêu cầu về trạm không người trực và giám sát online, tạo nhu cầu cấp thiết cho giải pháp DT tích hợp [W1, W2].
2.  **Tin tức dự án:** Tỉnh Hà Tĩnh đã chấp thuận đầu tư dự án đường dây và trạm biến áp 110kV tại Khu công nghiệp Bắc Thạch Hà (Nguồn: Google News RSS) – Đây là tín hiệu mở rộng quy mô cho các trạm cấp điện áp này, nơi VTI có thể thâm nhập thị trường [Tin mới].
3.  **Lợi thế pháp lý:** Yêu cầu xử lý dữ liệu quan trọng **On-premise** tại VN (Luật Dữ liệu số 60/2024/QH15) là lợi thế cạnh tranh so với các giải pháp Cloud SaaS của Siemens/Schneider [S5].

---

## Rủi ro, mâu thuẫn & điều cần kiểm chứng
### ⚠️ Mâu thuẫn & Thiếu nguồn nghiêm trọng (Cần xử lý ngay)
1.  **Về BESS:** Cả chuyên viên Công nghệ BESS và Đấu nối lưới đều ghi nhận **CHƯA CÓ NGUỒN** cụ thể về kiến trúc giám sát, tiêu chuẩn UL/NFPA/IEC cho pin LFP/NMC và quy định đấu thầu BESS 110 kV.
    *   *Hậu quả:* Không thể đưa ra cam kết kỹ thuật hay pháp lý chính xác cho khách hàng về giải pháp BESS ngay lúc này.
    *   *Hành động:* **BẮT BUỘC** phải tra cứu trực tiếp: Website của Vaisala/Sensirion (cảm biến khí), Tiêu chuẩn UL 9540A/NFPA 855, và Hồ sơ mời thầu (HSMT) mới nhất của EVN/EVNNPT liên quan đến BESS.
2.  **Về Giá & Đối thủ:** Không tìm thấy bất kỳ nguồn nào công bố giá trúng thầu cụ thể của GE Vernova hay Qualitrol tại VN trong 6 tháng qua.
    *   *Hành động:* Cần xác minh lại thông tin này từ các báo cáo tài chính công khai hoặc đối tác phân phối độc lập để có con số ước tính cho Business Case, tránh đưa ra dự toán sai lệch.

### ⚠️ Nhận định cần thận trọng (Chưa khẳng định)
1.  **Tiêu chuẩn IEC 62443:** Chuyên viên Tiêu chuẩn đề cập đến an ninh mạng theo IEC 62443 nhưng không có nguồn web cụ thể nào trong danh mục [W#] hỗ trợ chi tiết yêu cầu này cho trạm 110 kV tại VN.
    *   *Hành động:* Kiểm chứng lại trên website chính thức của CIGRE hoặc diễn giải từ các tài liệu an ninh mạng hiện hành của EVN.
2.  **Giao thức BESS:** Chuyên viên Tiêu chuẩn đề xuất ánh xạ dữ liệu BESS sang IEC 61850 nhưng dựa trên suy luận mở rộng từ MBA.
    *   *Hành động:* Cần xác nhận xem SCADA điều độ EVN có chấp nhận giao thức IEC 61850 cho trạm lưu trữ (BESS) hay vẫn ưu tiên Modbus/DNP3 trong giai đoạn đầu.

---

## Quyết định cần anh Khương duyệt
1.  **Phê duyệt phương pháp luận "Grey-box Modeling":** Đồng ý với đề xuất sử dụng mô hình vật lý IEC làm khung và dùng ML để hiệu chỉnh tham số cho toàn bộ giải pháp Digital Twin MBA tại VN (thay vì Black-box). Đây là nền tảng kỹ thuật an toàn nhất cho giai đoạn đầu.
2.  **Phê duyệt chiến lược "Tích hợp độc lập" (Aggregator):** Đồng ý với định hướng VTI không bán phần cứng cảm biến cạnh tranh trực tiếp với GE/Siemens, mà tập trung vào vai trò tích hợp dữ liệu và xây dựng mô hình DT độc lập cho các trạm 110–220 kV.
3.  **Duyệt kế hoạch kiểm chứng BESS:** Phê duyệt việc cử chuyên viên (hoặc mượn thêm chuyên viên từ khối khác) đi tra cứu trực tiếp các tiêu chuẩn UL 9540A, NFPA 855 và HSMT BESS của EVN trong vòng 1 tuần tới để làm rõ rủi ro pháp lý và kỹ thuật.

---

## Kế hoạch 3 ngày tới
| STT | Nhiệm vụ cụ thể | Module chịu trách nhiệm | Người thực hiện (Đề xuất) | Mục tiêu đầu ra |
| :-- | :--- | :--- | :--- | :--- |
| 1 | **Tra cứu & Xác minh BESS:** Tìm kiếm chi tiết UL 9540A, NFPA 855 và HSMT BESS EVN; Cập nhật kiến trúc giám sát. | BESS & Đấu nối | Chuyên viên Công nghệ BESS + Mượn chuyên viên An ninh mạng | Báo cáo kỹ thuật BESS có nguồn xác thực (có/không có tiêu chuẩn). |
| 2 | **Kiểm chứng giá đối thủ:** Tìm kiếm báo cáo tài chính/HSMT đã trúng thầu của GE Vernova, Qualitrol tại VN. | Thị trường & Đối thủ | Chuyên viên Phân tích đấu thầu | Cập nhật bảng so sánh giá tham khảo (hoặc ghi rõ "Chưa có số liệu"). |
| 3 | **Xây dựng quy trình VVUQ:** Chi tiết hóa quy trình Verification, Validation, Uncertainty Quantification cho mô hình nhiệt MBA theo CIGRE TB 995. | Digital Twin & Tiêu chuẩn | Chuyên viên Mô hình vật lý + Tiêu chuẩn | Sơ đồ quy trình kiểm chứng mô hình (Flowchart). |
| 4 | **Phản biện chéo nội bộ:** Họp ngắn (1 tiếng) để rà soát lại các nhận định "CHƯA CÓ NGUỒN" và loại bỏ các giả thuyết chưa được chứng minh. | Toàn phòng | Trưởng phòng R&D | Danh sách các điểm cần bổ sung trước khi báo cáo anh Khương lần sau. |

---

## Phản biện nội bộ
*   **Về chuyên viên Dữ liệu & AI:** Nhận định về việc dùng "Synthetic Data/SMOTE" cho Cold Start là hợp lý, nhưng cần lưu ý rằng dữ liệu sinh ra chỉ có giá trị nếu mô hình vật lý nền tảng (Physics-based) đã được hiệu chỉnh tốt. Nếu mô hình vật lý sai lệch lớn, dữ liệu tổng hợp cũng sẽ sai lệch theo. -> *Đã thống nhất: Phải ưu tiên hiệu chỉnh tham số vật lý trước khi huấn luyện ML.*
*   **Về chuyên viên Tiêu chuẩn:** Việc ánh xạ BESS sang IEC 61850 có thể gặp rủi ro nếu SCADA EVN chưa hỗ trợ đầy đủ các Logical Node mới cho pin. -> *Đã điều chỉnh: Ưu tiên Modbus/DNP3 làm lớp truyền tải, chỉ dùng IEC 61850 nếu yêu cầu từ khách hàng hoặc dự án mới.*
*   **Về chuyên viên Thị trường:** Việc không tìm thấy gói thầu TBA trong 30 ngày tới có thể do dữ liệu chưa cập nhật kịp thời gian thực. -> *Đã bổ sung: Cần theo dõi sát các trang thông tin đấu thầu trực tiếp (muasamcong.mof.gov.vn) và liên hệ bộ phận quy hoạch EVN để xác nhận dự án Hà Tĩnh.*

## Nguồn Internet đã tra trong chu kỳ
- (PDF) Resolving the Fermi Paradox: Technological Horizons, Iterative ... – https://www.researchgate.net/publication/391851348_Resolving_the_Fermi_Paradox_Technological_Horizons_Iterative_Inquiry_and_the_Possibility_of_Cosmic_Solitude
- 10 cách nhận trợ giúp về File Explorer trong Windows 11/10 nhanh chóng – https://tinhn.com/cach-nhan-tro-giup-ve-file-explorer-trong-windows/
- 1709.01149 – https://arxiv.org/pdf/1709.01149
- 8 thủ thuật giúp bạn làm chủ File Explorer trên Windows 10 | GEARVN – https://gearvn.com/blogs/cong-nghe/8-thu-thuat-giup-ban-lam-chu-file-explorer-tren-windows-10
- Application of HFCT and UHF Sensors in On-Line Partial Discharge ... - MDPI – https://www.mdpi.com/1424-8220/15/4/7360
- Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- Bong da 24h - Lịch thi đấu, Kết quả, BXH báo bóng đá hôm nay – https://bongda24h.vn/
- BongDaComVn - Tin tức bóng đá, Lịch thi đấu, BXH – https://www.bongda.com.vn/
- Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – https://www.24h.com.vn/bong-da-c48.html
- CIGRE > Articles > Transforming Transformers: The Power of Digitalisation – https://www.cigre.org/article/transforming-transformers-the-power-of-digitalisation
- Condition assessment of power transformers - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- Cách Nhận Trợ Giúp Trong Windows: 10 Mẹo Cực Hay Giải Quyết Mọi Trục Trặc – https://tinhn.com/cach-nhan-tro-giup-trong-windows/
- Cách khắc phục sự cố File Explorer trên Windows 11 – https://vietnetwork.vn/operating-system/cach-khac-phuc-su-co-file-explorer-tren-windows-11/
- Công văn 1074/BTNMT-KSONMT 2024 hướng dẫn kỹ thuật kiểm kê phát thải ... – https://thuvienphapluat.vn/cong-van/Tai-nguyen-Moi-truong/Cong-van-1074-BTNMT-KSONMT-2024-huong-dan-ky-thuat-kiem-ke-phat-thai-bui-khi-thai-606291.aspx
- Cấu hình Quy tắc Ánh xạ (Data Mapping) - MOBIO – https://help.mobio.io/articles/cau-hinh-quy-tac-anh-xa-data-mapping/
- DGA monitoring systems - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/783-dga-monitoring-systems.html
- Daily Themed Crossword March 6 2025 Answers – https://dailythemedcrosswordanswers.com/daily-themed-crossword-july-2-2021-answers/
- Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- Development of Programmable Digital Twin via IEC-61850 ... - MDPI – https://www.mdpi.com/1996-1073/19/3/703
- Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- EVN đặt kế hoạch chuyển đổi số trong sản xuất điện như thế nào? – https://evn.com.vn/d/vi-VN/news/EVN-dat-ke-hoach-chuyen-doi-so-trong-san-xuat-dien-nhu-the-nao-60-14-27664
- First digital substation in TransGrid - Australia: a journey, business ... – https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/joe.2018.0171
- Google Health – https://www.healthapp.google/
- HEALTH | English meaning - Cambridge Dictionary – https://dictionary.cambridge.org/dictionary/english/health
- HEALTH: Longevity for All – https://www.health.com/
- Health - Wikipedia – https://en.wikipedia.org/wiki/Health
- Health Index for Transformer Condition Assessment – https://ieeexplore.ieee.org/document/8804247
- Health | Definition & Importance | Britannica – https://www.britannica.com/topic/health
- Highly Sensitive Micro-Optical Fiber Probe for Power Transformer ... – https://ieeexplore.ieee.org/document/10969608
- Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – https://muasamcong.mof.gov.vn/web/guest
- Hệ thống định danh, xác thực tập trung – https://xacthuctaptrung.dcs.vn/
- IEC 61850 based substation automation systems – Users expectations and stakeholders interactions - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/819-iec-61850-based-substation-automation-systems-users-expectations-and-stakeholders-interactions.html
- IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- ISO 55000 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- ISO 55000:2024 - Asset management — Vocabulary, overview and principles – https://www.iso.org/standard/83053.html
- ISO 55001 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html
- ISO 55001:2024 - Asset management — Asset management system — Requirements – https://www.iso.org/standard/83054.html
- Is the apparent absence of extraterrestrial technological civilizations down to the zoo hypothesis or nothing? | Nature AstronomyClose bannerClose banner – https://www.nature.com/articles/s41550-023-02134-2
- Khắc phục lỗi File Explorer không hoạt động trên Windows 10 - QuanTriMang.com – https://quantrimang.com/cong-nghe/khac-phuc-loi-file-explorer-khong-hoat-dong-tren-windows-10-147260
- Khắc phục sự cố File Explorer không mở hoặc không bắt đầu | Microsoft SupportBiểu tượng Chọn không tham gia lựa chọn quyền riêng tư của bạnBiểu tượng Chọn không – https://support.microsoft.com/vi-vn/windows/experience/fileexplorer/fix-file-explorer-if-it-won-t-open-or-start
- Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- Lịch thi đấu đội tuyển Việt Nam hôm nay - LTĐ ĐTVN 2026/2027 – https://bongda24h.vn/doi-tuyen-viet-nam/lich-thi-dau-49.html
- MSENSE® PDM (Partial Discharge Monitoring): Reinhausen – https://www.reinhausen.com/productdetail/sensors/msense-pdm
- Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067
- Online Partial Discharge Monitoring in HV Bushings – https://transformer-technology.com/article-hub/the-importance-of-continuously-monitoring-partial-discharges-online-in-hv-bushings/
- PDF Dự Ti ́nh Số Nga ̀y Nắng Nóng Cho Việt Nam Bằng Tổ Hợp Số Liệu Hiệu ... – https://www.researchgate.net/profile/Nam-Pham-Quang-2/publication/332642488_Projection_of_hot_days_over_Vietnam_by_multi-model_ensemble_with_quantitative_mapping_correction/links/5cc1af8b4585156cd7b01fa6/Projection-of-hot-days-over-Vietnam-by-multi-model-ensemble-with-quantitative-mapping-correction.pdf
- Partial Discharge (PD) Explained — Principles, Risks, Detection Methods & UHF Online Monitoring System Design - ChipMight Electronics – https://www.chipmight.com/partial-discharge-pd-uhf-monitoring/
- Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- Partial Discharge Testing & Monitoring Accessories - OMICRON electronics GmbH – https://www.omicronenergy.com/en/products/partial-discharge-testing-monitoring-accessories
- Phân tích đặc tính kỹ thuật và ứng dụng thử nghiệm khả năng chống nhiễu điện từ của máy phát xung - LISUN – https://vi.lisungroup.com/tin-t%E1%BB%A9c/Tin-c%C3%B4ng-ngh%E1%BB%87/Ph%C3%A2n-t%C3%ADch-%C4%91%E1%BA%B7c-t%C3%ADnh-k%E1%BB%B9-thu%E1%BA%ADt-v%C3%A0-%E1%BB%A9ng-d%E1%BB%A5ng-th%E1%BB%AD-nghi%E1%BB%87m-kh%E1%BA%A3-n%C4%83ng-ch%E1%BB%91ng-nhi%E1%BB%85u-%C4%91i%E1%BB%87n-t%E1%BB%AB-c%E1%BB%A7a-m%C3%A1y-ph%C3%A1t-xung..html
- QCVN-26-2025-20251201152537687_BCT%20Ky%20thuat%20dien%20-%20He%20thong%20luoi%20dien.pdf – https://evn.com.vn/userfile/User/minhhanh/files/2025/12/QCVN-26-2025-20251201152537687_BCT%20Ky%20thuat%20dien%20-%20He%20thong%20luoi%20dien.pdf
- Recent developments on the interpretation of dissolved gas analysis in transformers. - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/296-recent-developments-on-the-interpretation-of-dissolved-gas-analysis-in-transformers.html
- Reconfiguring SETI in the microbial context: Panspermia as a solution ... – https://www.sciencedirect.com/science/article/pii/S0303264721000964
- Review of Transformer Health Index from the Perspective of ... – https://www.mdpi.com/2079-9292/12/11/2407
- So là gì? | Từ điển Anh Việt | ZIM Dictionary – https://dictionary.zim.vn/anh-viet/so
- TOR-JWG%20A2_D1_67_Guideline%20for%20online%20dissolved%20gas%20analysis%20monitoring.pdf – https://www.cigre.org/userfiles/files/News/2022/TOR-JWG%20A2_D1_67_Guideline%20for%20online%20dissolved%20gas%20analysis%20monitoring.pdf
- The Comparative Study of Partial Discharge Detection Using Conventional and HFCT Techniques | IEEE Conference Publication | IEEE Xplore – https://ieeexplore.ieee.org/abstract/document/11608504
- Thiết Kế Chuẩn cho TBA Kỹ Thuật Số 110kV - KTS ... - Studocu – https://www.studocu.vn/vn/document/dai-hoc-dien-luc/he-thong-thong-tin/tba-kts-110k-v-evn-v3-tba-kts-110k-v-evn-v3-tram-ba-ky-thuat-so/22849533
- Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf – https://evn.com.vn/userfile/User/minhhanh/files/2025/2/Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf
- Thông tư 10/2021/TT-BTNMT kỹ thuật quan trắc môi trường – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-10-2021-TT-BTNMT-ky-thuat-quan-trac-moi-truong-481294.aspx
- Thông tư 41/2025/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện mới ... – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-41-2025-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-662562.aspx
- Thông tư 68/2015/TT-BTNMT kỹ thuật đo đạc trực tiếp địa hình thành lập ... – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-68-2015-TT-BTNMT-ky-thuat-do-dac-truc-tiep-dia-hinh-thanh-lap-ban-do-co-so-du-lieu-nen-dia-ly-300575.aspx
- Tiêu chuẩn Việt Nam TCVN 7189:2009 thiết bị công nghệ thông tin - đặc ... – https://thuvienphapluat.vn/TCVN/Dien-dien-tu/TCVN-7189-2009-thiet-bi-cong-nghe-thong-tin-dac-tinh-nhieu-tan-so-vo-tuyen-902391.aspx
- Tiêu chuẩn quốc gia TCVN 7909-4-6:2015 về Tương thích điện từ - Miễn ... – https://thuvienphapluat.vn/TCVN/Dien-dien-tu/TCVN-7909-4-6-2015-Tuong-thich-dien-tu-Mien-nhiem-nhieu-dan-cam-ung-tan-so-915059.aspx
- Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- Two new technical brochures from the CIGRE working group on DGA | Vaisala – https://www.vaisala.com/en/blog/2019-11/two-new-technical-brochures-cigre-working-group-dga
- Tổng (đơn vị hành chính cũ Việt Nam) – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/T%E1%BB%95ng_(%C4%91%C6%A1n_v%E1%BB%8B_h%C3%A0nh_ch%C3%ADnh_c%C5%A9_Vi%E1%BB%87t_Nam)
- XSMN - Kết Quả Xổ Số Miền Nam Hôm nay - SXMN Hàng Ngày - KQXSMN – https://xoso.com.vn/xo-so-mien-nam/xsmn-p1.html
- Xem Clip Đau Lòng Bé Gái 9 Tuổi Bị Bố Ruột Hiếp Dâm HD Online – https://htvc.com.vn/xem-clip-nong-dau-long-be-gai-9-tuoi-bi-bo-ruot-hiep-dam-80513.html
- Xmegadrive.com - Is It Safe? [Malware Check] – https://sensorstechforum.com/xmegadrive-com/
- Xác bên hay sát bên đúng chính tả? Nghĩa là gì? – https://vanvn.net/xac-ben-hay-sat-ben-dung-chinh-ta/
- Xác là gì, Nghĩa của từ Xác | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/X%C3%A1c
- Xây dựng Sở Y tế thông minh: Chuẩn hóa dữ liệu để quản trị bằng dữ liệu thực – https://vietnamnet.vn/xay-dung-so-y-te-thong-minh-chuan-hoa-du-lieu-de-quan-tri-bang-du-lieu-thuc-2537675.html
- [Tính từ] Xác là gì? Từ đồng nghĩa, trái nghĩa? - Từ Điển Tiếng Việt – https://tudientiengviet.org/xac-2/
- eCIGRE: Technical Publications on Electric Power Systems – https://www.e-cigre.org/
- tổng – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/t%E1%BB%95ng
- xác – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/x%C3%A1c
- Đề tổng, tổng đề 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 gồm có những con số nào? – https://www.xn--qunh-w25a.vn/so-hoc/de-tong.html

## Trạng thái các module
| Module | Trạng thái | Giai đoạn |
|---|---|---|
| 🧬 Digital Twin ngành điện | Đang nghiên cứu | GĐ1 Nền tảng tri thức |
| 📡 Online Monitoring & Chẩn đoán | Đang nghiên cứu | GĐ1 Hệ thống hóa công nghệ & tiêu chuẩn |
| 🩺 Asset Management & Health Index | Đang nghiên cứu | GĐ1 Phương pháp luận & tiêu chuẩn |
| 🔋 BESS & Tích hợp năng lượng tái tạo | Đang nghiên cứu | GĐ1 Công nghệ & tiêu chuẩn an toàn |
| 📊 Thị trường, Đấu thầu & Cơ hội VTI | Đang nghiên cứu | GĐ1 Bản đồ khách hàng & kênh thông tin |
