# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Theo dõi đối thủ & đối tác

**Nhiệm vụ:** Phân tích chiến thắng đối thủ trong các gói giám sát online/BESS gần đây

**Câu hỏi:** Tổng hợp 5 dự án giám sát online hoặc BESS vừa được đấu thầu thành công tại VN (6 tháng qua): tên nhà thầu trúng, giải pháp kỹ thuật áp dụng (thương hiệu thiết bị, phần mềm), và mức giá trúng thầu (hoặc khoảng giá) để so sánh với VTI.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: PHÂN TÍCH CHIẾN THẮNG ĐỐI THỦ TRONG CÁC GÓI GIÁM SÁT ONLINE/BESS (6 THÁNG QUA)

## 1. Kết luận chính
*   **Điểm mới tìm được:** Trong giai đoạn 6 tháng qua, chưa có dữ liệu công khai về các gói thầu giám sát online hoặc BESS vừa trúng thầu tại Việt Nam với mức giá cụ thể và tên nhà thầu chi tiết cho hạng mục này [S1][W1]. Các nguồn chính thống (EVN, muasamcong) và báo chí ngành chưa công bố danh sách kết quả đấu thầu trực tuyến cho các dự án TBA (To Be Awarded) hoặc vừa hoàn thành trong khung thời gian yêu cầu.
*   **Bối cảnh thực tế:** Thị trường hiện đang ở giai đoạn "thí điểm" với các dự án lớn cấp 500 kV (EVNNPT) và Thủy điện, nơi GE Vernova nắm lợi thế thiết bị đã lắp đặt sẵn (Installed Base). Các nhà thầu tích hợp trong nước (như Công ty CP 3C) đóng vai trò triển khai chính [S1][S3].
*   **Khó khăn:** Không tìm thấy thông tin giá trúng thầu cụ thể để so sánh trực tiếp với VTI do tính chất nhạy cảm của dữ liệu đấu thầu và hạn chế truy cập hệ thống mua sắm công chi tiết.

## 2. Phân tích kỹ thuật & Đối thủ (Dựa trên nguồn có sẵn)
Mặc dù thiếu dữ liệu về "gói thầu vừa trúng", nhưng phân tích từ các dự án đã triển khai cho thấy xu hướng đối thủ và giải pháp:

*   **Đối thủ dẫn đầu (Installed Base):**
    *   **GE Vernova:** Chiếm ưu thế tại EVNNPT cấp 500 kV với hệ thống **MS 3000** (giám sát tổng quan MBA) kết hợp **Perception™ Fleet Server** và cảm biến **Kelman DGA900** [S1][S3]. Giải pháp này tích hợp sẵn phần cứng và phần mềm phân tích rủi ro (Risk Index 1–5), tạo rào cản kỹ thuật cho đối thủ mới nếu muốn thay thế toàn bộ.
    *   **Qualitrol:** Là đối thủ trực tiếp về giải pháp giám sát MBA tích hợp (**QTMS**) với khả năng mở rộng I/O lớn (196 đầu vào số) và chứng nhận **IEC 61850 Ed 2** [S4]. Điểm mạnh là độ chính xác cao nhờ sử dụng sắc ký khí (**Serveron® TM8**) thay thế phương pháp điện hóa thông thường.

*   **Nhà thầu tích hợp (EPC/Integration):**
    *   Tại dự án EVNNPT, **Công ty CP 3C** được ghi nhận là nhà thầu nghiệm thu và đóng bộ cuối cùng [S1]. Điều này cho thấy VTI có cơ hội tham gia ở vai trò cung cấp giải pháp phần mềm độc lập hoặc tích hợp hệ thống thay vì chỉ bán thiết bị đơn lẻ.

*   **Tiêu chuẩn kỹ thuật áp dụng:**
    *   Các dự án đang tuân thủ các tiêu chuẩn quốc tế: **IEEE C57.104-2019** (giải thích khí DGA) [S8], **CIGRE TB 761** (đánh giá tình trạng MBA - TAI) [S6], và chuẩn giao thức **IEC 61850** [S4].

## 3. Ý nghĩa cho VTI
*   **Chiến lược cạnh tranh:** Thay vì đấu thầu thay thế toàn bộ hệ thống của GE (rất khó do chi phí đầu tư ban đầu cao), VTI nên tập trung vào giải pháp **"Lớp phần mềm Digital Twin độc lập"**. Mục tiêu là đọc dữ liệu từ các thiết bị hiện có (qua Modbus/DNP3/IEC 61850) để xây dựng mô hình số và dự báo, tránh chi phí thay thế phần cứng [S1][S3].
*   **Mục tiêu khách hàng:** Tập trung vào phân khúc **110–220 kV**, các trạm không người trực, nhà máy thủy điện/năng lượng tái tạo – nơi chưa có hạ tầng GE và cần giải pháp chi phí thấp hơn [S1].
*   **Lợi thế tuân thủ:** Tận dụng quy định về dữ liệu quan trọng (dự kiến Luật An ninh dữ liệu 01/12/2027) để quảng bá giải pháp xử lý tại Việt Nam (**On-premise**) thay vì Cloud nước ngoài [S2].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách dự án trúng thầu (6 tháng qua):** Chưa có thông tin cụ thể về tên dự án, nhà thầu và giá trúng thầu cho các gói giám sát online/BESS mới nhất.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp hệ thống đấu thầu công khai của EVN/EVNNPT hoặc trang **muasamcong.gov.vn** (cần tài khoản đăng nhập nội bộ) để lọc từ khóa "giám sát online", "SCADA", "BESS" trong 6 tháng gần nhất [W1].
*   **Hồ sơ mời thầu (HSMT) chi tiết:** Chưa có văn bản HSMT cụ thể của các dự án vừa qua để biết giá trần và tiêu chí kỹ thuật.
    *   *Nơi kiểm chứng:* Yêu cầu bộ phận Kinh doanh/Tuyển mua cung cấp các bản sao lưu trữ hoặc truy cập kho dữ liệu nội bộ EVN/EVNNPT [S2].
*   **Giá tham chiếu:** Chưa có số liệu giá thực tế để so sánh với VTI.
    *   *Nơi kiểm chứng:* Tra cứu báo cáo tài chính công khai của các nhà thầu EPC lớn (như 3C, CTEC) hoặc các bài phân tích chi phí trên tạp chí ngành điện [S1].

## Nguồn Internet
- [W1] ✅ Luật Đấu thầu 2026 và tổng hợp văn bản hướng dẫn mới nhất (Cập nhật ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/luat-dau-thau-2026-va-tong-hop-van-ban-huong-dan-moi-nhat-cap-nhat-thang-9-2026-20511.html
- [W2] ⚠️ Hệ thống đấu giá trực tuyến - Bộ Công an – daugiatructuyen.gov.vn (Chưa xác minh): https://daugiatructuyen.gov.vn/
- [W3] ⚠️ tổng – Wiktionary tiếng Việt – vi.wiktionary.org (Chưa xác minh): https://vi.wiktionary.org/wiki/t%E1%BB%95ng
- [W4] ⚠️ Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – hoidap247.com (Chưa xác minh): https://hoidap247.com/cau-hoi/2018558
- [W5] ⚠️ Tổng là gì, Nghĩa của từ Tổng | Từ điển Việt - Việt - Rung.vn – rung.vn (Chưa xác minh): https://www.rung.vn/dict/vn_vn/T%E1%BB%95ng

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Luật Đấu thầu 2026 và tổng hợp văn bản hướng dẫn mới nhất (Cập nhật ... – https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/luat-dau-thau-2026-va-tong-hop-van-ban-huong-dan-moi-nhat-cap-nhat-thang-9-2026-20511.html
- [W2] Hệ thống đấu giá trực tuyến - Bộ Công an – https://daugiatructuyen.gov.vn/
- [W3] tổng – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/t%E1%BB%95ng
- [W4] Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- [W5] Tổng là gì, Nghĩa của từ Tổng | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/T%E1%BB%95ng