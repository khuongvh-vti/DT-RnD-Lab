# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Thị trường, Chính sách & Triển khai VN

**Nhiệm vụ:** Đánh giá tiềm năng Pilot Transformer Digital Twin tại các TCT Điện lực Q1/2027

**Câu hỏi:** Xác định danh sách các Tổng công ty Điện lực (TCT) hoặc nhà máy điện có kế hoạch đầu tư, nâng cấp trạm biến áp trong Q1/2027 và đánh giá mức độ sẵn sàng chấp nhận nghiệm thu giải pháp Transformer Digital Twin; tổng hợp các quy định pháp lý hiện hành về nghiệm thu phần mềm số hóa tài sản.

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Tiềm năng Pilot Transformer Digital Twin – Q1/2027

## 1. Kết luận chính
Dựa trên dữ liệu hiện có, **CHƯA CÓ NGUỒN** xác nhận danh sách cụ thể các TCT Điện lực hoặc nhà máy điện có kế hoạch đầu tư nâng cấp trạm biến áp trong quý I/2027 (tức là khoảng tháng 3/2027). Hệ thống mạng đấu thầu quốc gia [W3] đang cập nhật quy trình theo Nghị định 349/2026/NĐ-CP và Thông tư 168/2026/TT-BTC, nhưng chưa công bố danh mục dự án chi tiết cho giai đoạn này.

Tuy nhiên, **EVNNPT** đã có hạ tầng sẵn sàng (Perception Server, GE MS3000) tại các trạm 500 kV [S1][S3], tạo cơ hội lớn cho VTI triển khai giải pháp Digital Twin độc lập (lớp phần mềm trên) thay vì thay thế thiết bị cứng.

## 2. Phân tích kỹ thuật & Pháp lý
*   **Hạ tầng & Đối thủ:** EVNNPT đang vận hành hệ thống giám sát tổng quan MBA với GE MS3000 và Perception Server tại Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa [S1][S3]. GE có lợi thế "installed base" lớn. Hitachi Energy cung cấp TXpert Ecosystem (TXpert Hub/CoreTec) hỗ trợ tích hợp đa hãng [S5]. Qualitrol QTMS là đối thủ trực tiếp về phần cứng giám sát [S7].
*   **Tiêu chuẩn kỹ thuật:** Các giải pháp DT cần tuân thủ IEEE C57.104-2019 (giải thích khí DGA) [S8] và CIGRE TB 761 (chỉ số TAI đánh giá tình trạng) [S4]. Giao thức tích hợp ưu tiên IEC 61850 Ed 2 (đã chứng nhận bởi Qualitrol) [S7].
*   **Pháp lý & Dữ liệu:**
    *   Luật Điện lực 61/2024/QH15 và Nghị quyết 57-NQ/TW là nền tảng quản lý tài sản [S1][S6].
    *   **Rủi ro pháp lý cao:** Theo Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP, dữ liệu vận hành lưới điện có thể bị xếp vào "dữ liệu cốt lõi/quan trọng" [S6]. Việc xử lý trên Cloud nước ngoài (Siemens/Schneider) sẽ yêu cầu đánh giá tác động an ninh quốc gia trước khi triển khai [S6]. Giải pháp On-premise tại Việt Nam là lợi thế cạnh tranh.
    *   **Nghiệm thu phần mềm:** Luật Đấu thầu 2023 số 22/2023/QH15 quy định về đấu thầu qua mạng nhưng chưa có văn bản hướng dẫn chi tiết riêng về tiêu chuẩn nghiệm thu phần mềm số hóa tài sản (Digital Twin) [W1].

## 3. Ý nghĩa cho VTI
*   **Chiến lược:** Tập trung vào mô hình "Integrator" hoặc "Layer on top". Thay vì bán thiết bị cảm biến, VTI nên phát triển lớp Digital Twin độc lập đọc dữ liệu từ GE MS3000/Perception Server hiện có của EVNNPT qua giao thức Modbus/DNP3/IEC 61850 [S3].
*   **Điểm khác biệt:** Tận dụng quy định an ninh dữ liệu để đề xuất giải pháp xử lý tại chỗ (On-premise) thay vì SaaS quốc tế, phù hợp với xu hướng "dữ liệu cốt lõi" của Việt Nam [S6].
*   **Thị trường mục tiêu:** Ưu tiên các trạm 110–220 kV chưa có giám sát online và các nhà máy thủy điện/năng lượng tái tạo (EVNNPT đã thí điểm tại Sông Bung 4) [S1].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách dự án Q1/2027:** CHƯA CÓ NGUỒN cụ thể về kế hoạch đầu tư nâng cấp trạm biến áp trong quý này.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp **Hệ thống mạng đấu thầu quốc gia** (muasamcong.mof.gov.vn) sau ngày 21/11/2026 để xem danh mục dự án mới [W3]; liên hệ bộ phận kế hoạch đầu tư của EVNNPT hoặc các TCT Điện lực khu vực.
*   **Hồ sơ mời thầu (HSMT):** CHƯA CÓ NGUỒN chi tiết về HSMT gần đây có hạng mục giám sát online MBA 110–500 kV để biết tiêu chí kỹ thuật và giá trần.
    *   *Nơi kiểm chứng:* Theo dõi các gói thầu trên **muasamcong.mof.gov.vn** hoặc hệ thống đấu thầu nội bộ của EVN/EVNNPT [W3].
*   **Quy trình nghiệm thu phần mềm số:** CHƯA CÓ NGUỒN văn bản quy phạm pháp lý cụ thể của EVN/EVNNPT về tiêu chuẩn nghiệm thu phần mềm Digital Twin.
    *   *Nơi kiểm chứng:* Yêu cầu bộ phận Pháp chế/Đầu tư của EVNNPT hoặc tham khảo các quy trình nội bộ chưa công khai [S2].

## Nguồn Internet
- [W1] ✅ Luật Đấu thầu 2023 số 22/2023/QH15 áp dụng năm 2025 mới nhất – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Dau-tu/Luat-Dau-thau-2023-22-2023-QH15-518805.aspx
- [W2] ⚠️ Công ty Đấu giá Hợp danh Việt Nam – vpa.com.vn (Chưa xác minh): https://vpa.com.vn/
- [W3] ⚠️ Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – muasamcong.mof.gov.vn (Chưa xác minh): https://muasamcong.mof.gov.vn/
- [W4] ⚠️ Xác là gì, Nghĩa của từ Xác | Từ điển Việt - Việt - Rung.vn – rung.vn (Chưa xác minh): https://www.rung.vn/dict/vn_vn/X%C3%A1c
- [W5] ⚠️ Hệ thống đấu giá trực tuyến - Bộ Công an – daugiatructuyen.gov.vn (Chưa xác minh): https://daugiatructuyen.gov.vn/

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Luật Đấu thầu 2023 số 22/2023/QH15 áp dụng năm 2025 mới nhất – https://thuvienphapluat.vn/van-ban/Dau-tu/Luat-Dau-thau-2023-22-2023-QH15-518805.aspx
- [W2] Công ty Đấu giá Hợp danh Việt Nam – https://vpa.com.vn/
- [W3] Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – https://muasamcong.mof.gov.vn/
- [W4] Xác là gì, Nghĩa của từ Xác | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/X%C3%A1c
- [W5] Hệ thống đấu giá trực tuyến - Bộ Công an – https://daugiatructuyen.gov.vn/