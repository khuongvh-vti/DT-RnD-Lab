# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế Health Index giải thích được cho MBA với dữ liệu online + lịch sử thí nghiệm

**Câu hỏi:** Phát triển mô hình Health Index tích hợp dữ liệu thời gian thực (online) và dữ liệu tĩnh (thí nghiệm); Giải pháp xử lý 'cold start' khi thiếu dữ liệu lịch sử dài hạn.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: THIẾT KẾ HEALTH INDEX TÍCH HỢP ONLINE + THÍ NGHIỆM & GIẢI PHÁP COLD START

## 1. Kết luận chính – Điểm mới tìm được
*   **Khung Health Index (HI) lai (Hybrid):** HI không chỉ dựa trên dữ liệu lịch sử mà phải tích hợp **dữ liệu thiết kế gốc** (tham số nhiệt-hydraulic, cấu trúc cuộn dây) và **kết quả thí nghiệm FAT/SAT** để hiệu chuẩn mô hình vật lý ban đầu [S1].
*   **Xử lý Cold Start:** Khi thiếu dữ liệu lịch sử dài hạn, VTI nên áp dụng mô hình **Grey-box** (vật lý tham số hóa bằng đo hiện trường) thay vì Data-driven thuần túy, kết hợp kỹ thuật sinh dữ liệu tổng hợp (**Synthetic Data/SMOTE**) để huấn luyện ban đầu [S1].
*   **Độ tin cậy:** Sử dụng chỉ số **Matthews Correlation Coefficient (MCC)** thay vì Accuracy để đánh giá mô hình trong bài toán mất cân bằng (lỗi hiếm gặp) [S1].

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
### a. Kiến trúc Hybrid Physics-ML cho Health Index
*   **Cơ sở vật lý:** Mô hình nhiệt-hydraulic chi tiết (multi-mass, CFD/FEM) được dùng làm "xương sống" để dự báo nhiệt độ và suy giảm cách điện dựa trên tải trọng và môi trường [S1]. Các mô hình này bám sát dữ liệu thiết kế hơn là các hằng số cố định của IEC [S8].
*   **Cơ sở dữ liệu (ML):** Dùng cho phát hiện bất thường (Anomaly Detection) và chẩn đoán nguyên nhân. Tuy nhiên, do MBA rất tin cậy nên dữ liệu sự cố cực hiếm, khiến mô hình ML dễ "đoán bình thường" với độ chính xác ảo cao [S1].
*   **Tích hợp:** Kết hợp cả hai để giảm *Reality Gap* (khoảng cách thực tế). Dữ liệu online (nhiệt, PD, DGA) dùng để cập nhật liên tục và hiệu chỉnh tham số vật lý theo thời gian thực [S6][W2].

### b. Giải pháp xử lý 'Cold Start'
*   **Dữ liệu đầu vào đa chiều:** HI cần dữ liệu thiết kế, kết quả FAT/SAT (đặc biệt là thử nghiệm phát nóng), hồ sơ bảo dưỡng và môi trường để khởi tạo trạng thái ban đầu [S1].
*   **Kỹ thuật Synthetic Data & SMOTE:** Khi thiếu dữ liệu lịch sử dài hạn hoặc sự cố, áp dụng kỹ thuật sinh dữ liệu cân bằng (**SMOTE**) và mô phỏng chu kỳ tải để tạo tập dữ liệu huấn luyện giả lập [S1][W4].
*   **Mô hình Grey-box:** Với MBA cũ/cải tạo không có hồ sơ thiết kế chi tiết, dùng mô hình vật lý tham số hóa (Grey-box) kết hợp với đo đạc hiện trường để hiệu chỉnh hệ số truyền nhiệt và tổn hao [S1].

### c. Cảm biến & Đo lường PD Online
*   **Công nghệ:** Sử dụng cảm biến UHF/HFCT/TEV/AE. Đối với sứ cao thế, công nghệ phát xạ âm thanh bằng sợi quang (**FOAE**) cho độ nhạy cao (phát hiện từ 80–85 kV, ~1 nC) và không bị nhiễu điện từ [W1].
*   **Độ tin cậy:** Kết hợp nhiều loại dữ liệu (nhiệt + PD + DGA) để giảm báo động giả; ví dụ: kết hợp tăng H2 trong DGA với nhiệt độ cuộn dây bất thường và hoạt động PD [W4].

## 3. Ý nghĩa cho VTI
*   **Giải pháp cạnh tranh:** VTI có thể phát triển phần mềm DT độc lập, đọc dữ liệu từ các thiết bị đã lắp đặt (như GE MS3000 của EVNNPT) hoặc tích hợp cảm biến FOAE tiên tiến để tạo ra HI chi tiết hơn đối thủ chỉ dùng SCADA cơ bản [S7][W1].
*   **Khả thi tại Việt Nam:**
    *   Tuân thủ an ninh dữ liệu: Xử lý toàn bộ trên hạ tầng nội địa (On-premise) tránh rủi ro khi Luật An ninh dữ liệu 2027 có hiệu lực [S3].
    *   Phù hợp thị trường: Tập trung vào cấp 110–220 kV và trạm không người trực, nơi EVN đang cần giải pháp giám sát tổng quan nhưng chưa phủ rộng như cấp 500 kV [S7].
*   **Tiêu chuẩn nghiệm thu (SAT):** Áp dụng tiêu chuẩn mở, yêu cầu mô hình phải có khả năng kiểm chứng (Verification/Validation) và cung cấp độ bất định rõ ràng thay vì chỉ một con số "chính xác" [S1][S6].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định EVN/EVNNPT:** Chưa tìm thấy văn bản cụ thể về quy trình nghiệm thu (SAT) và đặc tính kỹ thuật mẫu cho hệ thống giám sát online MBA trong các tài liệu công khai của EVN/EVNNPT.
    *   *Nơi kiểm chứng:* Cần tra cứu **Quy trình vận hành/kiểm định thiết bị điện** nội bộ EVN, **Hồ sơ mời thầu (HSMT)** gần đây của EVNNPT cho hạng mục giám sát online MBA 110–500 kV, và báo cáo thống kê sự cố MBA nội bộ.
*   **Chi tiết mô hình Dynamic Ratings:** Thông tin về bằng sáng chế US9419430B1 và khả năng tăng tải 10–20% của Dynamic Ratings cần được kiểm chứng kỹ thuật cụ thể để đưa vào tính toán HI cho VTI.
    *   *Nơi kiểm chứng:* Tra cứu văn bản bằng sáng chế US9419430B1 và tài liệu kỹ thuật chi tiết từ đại lý TTECH tại Việt Nam [S5].

## Nguồn Internet
- [W1] 🏛 Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- [W2] 🏛 MSENSE® PDM (Partial Discharge Monitoring): Reinhausen – reinhausen.com (Chính thức): https://www.reinhausen.com/productdetail/sensors/msense-pdm
- [W3] 🏛 Partial Discharge Testing & Monitoring Accessories - OMICRON electronics GmbH – omicronenergy.com (Chính thức): https://www.omicronenergy.com/en/products/partial-discharge-testing-monitoring-accessories
- [W4] ⚠️ Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – fjinno.net (Chưa xác minh): https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W5] ⚠️ Xây dựng Sở Y tế thông minh: Chuẩn hóa dữ liệu để quản trị bằng dữ liệu thực – vietnamnet.vn (Chưa xác minh): https://vietnamnet.vn/xay-dung-so-y-te-thong-minh-chuan-hoa-du-lieu-de-quan-tri-bang-du-lieu-thuc-2537675.html

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- [W2] MSENSE® PDM (Partial Discharge Monitoring): Reinhausen – https://www.reinhausen.com/productdetail/sensors/msense-pdm
- [W3] Partial Discharge Testing & Monitoring Accessories - OMICRON electronics GmbH – https://www.omicronenergy.com/en/products/partial-discharge-testing-monitoring-accessories
- [W4] Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W5] Xây dựng Sở Y tế thông minh: Chuẩn hóa dữ liệu để quản trị bằng dữ liệu thực – https://vietnamnet.vn/xay-dung-so-y-te-thong-minh-chuan-hoa-du-lieu-de-quan-tri-bang-du-lieu-thuc-2537675.html