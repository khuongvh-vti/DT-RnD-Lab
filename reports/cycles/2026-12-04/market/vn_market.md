# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Thị trường, Chính sách & Triển khai VN

**Nhiệm vụ:** Đánh giá tiềm năng Pilot Transformer DT cho EVN/NPT Q1/2027

**Câu hỏi:** Xác định các đơn vị (EVN, NPT, TCT Điện lực) đang có quy hoạch hoặc dự án cụ thể về chuyển đổi số trạm biến áp trong Q1/2027 và điều kiện nghiệm thu kỹ thuật đối với giải pháp Transformer Digital Twin.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: TIỀM NĂNG PILOT TRANSFORMER DIGITAL TWIN – Q1/2027

## 1. Kết luận chính (Key Findings)
*   **Cơ hội thị trường:** EVNNPT đã có "installed base" thiết bị giám sát tổng quan MBA 500 kV (GE MS 3000 + Perception Server) tại 4 trạm [S2][S4]. Đây là điểm vào chiến lược cho VTI: không thay thế phần cứng mà phát triển lớp **Digital Twin độc lập** tích hợp dữ liệu từ hệ thống hiện có để mở rộng sang cấp 110–220 kV và các TCT Điện lực.
*   **Rào cản pháp lý:** Dữ liệu vận hành MBA (nhiệt độ, tải, DGA) thuộc nhóm **dữ liệu quan trọng/cốt lõi** theo Luật Dữ liệu số 60/2024/QH15 [S3]. Giải pháp DT xử lý trên Cloud nước ngoài (Siemens/Schneider) sẽ gặp rủi ro tuân thủ; giải pháp On-premise tại VN là bắt buộc.
*   **Tiêu chuẩn nghiệm thu:** Hạng mục giám sát online yêu cầu chứng nhận **IEC 61850 Ed 2** [S5] và khả năng phân tích theo tiêu chuẩn **IEEE C57.91-2025** (tính toán nhiệt độ) & **IEEE C57.104-2019** (giới hạn khí DGA) [S8].

## 2. Phân tích kỹ thuật & Tiêu chuẩn
*   **Phân loại dữ liệu:** Theo Luật Dữ liệu số 60/2024/QH15, dữ liệu vận hành lưới điện có thể bị xếp vào danh mục "dữ liệu quan trọng" do ảnh hưởng đến an ninh năng lượng [S3]. Điều này đòi hỏi đánh giá tác động trước khi chuyển dữ liệu ra nước ngoài.
*   **Yêu cầu kỹ thuật cho DT:**
    *   **Mô hình hóa:** Cần tuân theo khung 5 cấp năng lực của CIGRE TB 995 (Descriptive → Autonomous) [S7].
    *   **Chẩn đoán & Dự báo:** Phải áp dụng các tiêu chuẩn quốc tế:
        *   Phân tích khí DGA theo **IEEE C57.104-2019** (xếp trạng thái 1/2/3 dựa trên phân vị 90th/95th) [S8].
        *   Tính toán nhiệt độ cuộn dây/rãnh làm mát theo **IEEE C57.91-2025** (phiên bản mới nhất, có mã nguồn mở) [S8].
    *   **Giao tiếp:** Hệ thống phải hỗ trợ giao thức **IEC 61850 Ed 2** (chứng nhận UCA IUG #2649) để tích hợp với SCADA hiện hữu [S5].

## 3. Ý nghĩa cho VTI (Chiến lược & Khả thi tại VN)
*   **Vị thế cạnh tranh:** GE Vernova đang nắm lợi thế "installed base" lớn nhất tại EVNNPT cấp 500 kV [S4]. VTI không thể cạnh tranh trực tiếp ở cấp độ phần cứng giám sát hiện tại mà nên tập trung vào **lớp phần mềm tích hợp (Integration Layer)** hoặc giải pháp DT cho các trạm 110–220 kV chưa có hệ thống này.
*   **Mô hình kinh doanh:** Hợp tác với các nhà thầu tích hợp trong nước (như Công ty CP 3C đã làm dự án GE) để cung cấp giải pháp "Chìa khóa trao tay" bao gồm cả phần cứng cảm biến và mô hình DT, đảm bảo xử lý dữ liệu nội địa.
*   **Khả thi tại VN:** Phù hợp với Quy hoạch điện VIII điều chỉnh (tăng cường số hóa trạm không người trực) [S1]. Giải pháp On-premise giúp VTI vượt qua rào cản an ninh mạng và tuân thủ Luật Dữ liệu số.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Hồ sơ mời thầu (HSMT):** Chưa có thông tin cụ thể về HSMT Q1/2027 cho hạng mục "Giám sát online MBA" hoặc "Digital Twin".
    *   *Nơi kiểm chứng:* Hệ thống mạng đấu thầu quốc gia mới (**muasamcong.mof.gov.vn**) – lưu ý hệ thống cũ đã ngừng hoạt động [W1]. Cần truy cập trực tiếp để tìm các gói thầu của EVNNPT/TCT Điện lực trong giai đoạn 2026-2027.
*   **Tiêu chuẩn nghiệm thu chi tiết:** Chưa có văn bản hướng dẫn cụ thể của EVN/EVNNPT về đặc tính kỹ thuật mẫu cho hệ thống giám sát online MBA (110–500 kV) hay quy trình nghiệm thu Digital Twin.
    *   *Nơi kiểm chứng:* Văn phòng EVN, EVNNPT; hoặc tra cứu các văn bản nội bộ chưa công khai trên báo chí [S1].
*   **Danh mục dữ liệu quan trọng:** Cần xác nhận chính xác xem "dữ liệu vận hành MBA" có nằm trong danh mục cụ thể do Thủ tướng ban hành hay không.
    *   *Nơi kiểm chứng:* Văn phòng Chính phủ hoặc Bộ Công an (cơ quan quản lý dữ liệu cốt lõi) để đối chiếu với Nghị định 165/2025/NĐ-CP [S3].

## Nguồn Internet
- [W1] ⚠️ Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – muasamcong.mof.gov.vn (Chưa xác minh): http://muasamcong.mof.gov.vn/
- [W2] ⚠️ Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – 24h.com.vn (Chưa xác minh): https://www.24h.com.vn/bong-da-c48.html
- [W3] ⚠️ DỊCH THUẬT sang tiếng Anh, tiếng Tây Ban Nha, tiếng Pháp và hơn thế nữa ... – dictionary.cambridge.org (Chưa xác minh): https://dictionary.cambridge.org/vi/translate/
- [W4] ⚠️ Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – vio.edu.vn (Chưa xác minh): https://vio.edu.vn/arena
- [W5] ⚠️ Lịch thi đấu Bóng Đá Anh, Ý, TBN, Pháp, Đức, C1 mới nhất – 24h.com.vn (Chưa xác minh): https://www.24h.com.vn/lich-thi-dau-bong-da-c287.html

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – http://muasamcong.mof.gov.vn/
- [W2] Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – https://www.24h.com.vn/bong-da-c48.html
- [W3] DỊCH THUẬT sang tiếng Anh, tiếng Tây Ban Nha, tiếng Pháp và hơn thế nữa ... – https://dictionary.cambridge.org/vi/translate/
- [W4] Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – https://vio.edu.vn/arena
- [W5] Lịch thi đấu Bóng Đá Anh, Ý, TBN, Pháp, Đức, C1 mới nhất – https://www.24h.com.vn/lich-thi-dau-bong-da-c287.html