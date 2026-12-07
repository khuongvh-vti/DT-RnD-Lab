# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Theo dõi đối thủ & đối tác

**Nhiệm vụ:** Phân tích đối thủ thắng thầu giám sát online/BESS gần đây

**Câu hỏi:** Tổng hợp 5-10 dự án giám sát online/BESS đã trúng thầu tại VN trong 6 tháng qua: tên nhà thầu, giải pháp đề xuất (vendor), và mức giá trúng thầu.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: PHÂN TÍCH ĐỐI THỦ & CƠ HỘI THỊ TRƯỜNG GIÁM SÁT ONLINE/BESS (6 THÁNG QUA)

## 1. Kết luận chính – Điểm mới tìm được
*   **Không có dữ liệu trúng thầu cụ thể:** Trong kho tài liệu [S#] và kết quả tra cứu Internet [W#], **CHƯA CÓ NGUỒN** về danh sách các gói thầu giám sát online/BESS đã trúng thầu tại Việt Nam trong 6 tháng qua kèm tên nhà thầu, giải pháp chi tiết và mức giá trúng thầu. Các nguồn [W1]-[W5] chủ yếu là từ điển toán học hoặc tin tức bóng đá, không liên quan đến đấu thầu điện lực.
*   **Đối thủ đang nắm lợi thế "Installed Base":** GE Vernova (MS 3000) và Qualitrol đang có mặt thực tế tại EVNNPT cấp 500 kV và thủy điện [S1][S3]. Nhà thầu tích hợp trong nước (ví dụ: Công ty CP 3C) đóng vai trò triển khai, tạo cơ hội cho VTI làm đối tác cung cấp phần mềm/lớp phân tích độc lập thay vì chỉ bán phần cứng.
*   **Thiếu dữ liệu giá:** Không tìm thấy báo cáo công bố giá trúng thầu của các dự án trên [S1]-[S5].

## 2. Phân tích kỹ thuật & Đối thủ (Dựa trên nguồn có)
*   **GE Vernova (Đối thủ trực tiếp cấp cao):**
    *   Đã triển khai tại EVNNPT: Trạm Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa (4 bộ MS 3000) và Thủy điện Sông Bung 4 [S1][S3].
    *   Giải pháp: Hệ thống giám sát tổng quan bản thể MBA (IED), tích hợp cảm biến đa dạng. Sử dụng phần mềm **Perception™ Fleet** để phân tích rủi ro (Risk Index 1–5) và xu hướng khí DGA theo Piecewise Linear Rate of Change [S3].
    *   Hạ tầng: Đã có Perception Server đầu tư từ trước, kết nối qua WAN EVNNPT [S1][S3].
*   **Qualitrol (Đối thủ cấp thiết bị giám sát):**
    *   Sản phẩm: Tủ giám sát tích hợp **QTMS** (hỗ trợ tới 196 đầu vào số) và máy phân tích DGA online **Serveron® TM8** [S4][S5].
    *   Tiêu chuẩn: Có chứng nhận **IEC 61850 Ed 2** (UCA IUG #2649), giao thức Modbus, DNP3, TCP/IP [S4][S5]. Đây là ngưỡng kỹ thuật quan trọng trong hồ sơ thầu.
*   **Maschinenfabrik Reinhausen (MR):**
    *   Giải pháp: Hệ điều hành mở **ETOS®** tích hợp cảm biến **MSENSE®**, có khả năng tích hợp mới hoặc cải tạo [S6].
    *   Hợp tác: Làm đại lý bán lại thiết bị của Doble.

## 3. Ý nghĩa & Khả năng cạnh tranh cho VTI tại Việt Nam
*   **Chiến lược "Tích hợp trên nền tảng sẵn có" (Integration Strategy):** Thay vì đấu thầu thay thế phần cứng đắt tiền của GE/Qualitrol, VTI nên tập trung vào việc xây dựng lớp **Digital Twin độc lập** hoặc phần mềm phân tích tiên tiến đọc dữ liệu từ các thiết bị đang chạy (qua Modbus/DNP3/IEC 61850) [S1][S3].
    *   *Lợi thế:* Giảm chi phí đầu tư ban đầu cho khách hàng, tận dụng hạ tầng WAN của EVNNPT đã có.
*   **Cơ hội thị trường:**
    *   Mở rộng xuống cấp 110–220 kV và các trạm không người trực (EVNNPT đang thí điểm cấp 500 kV) [S1].
    *   Phát triển giải pháp cho nhà máy thủy điện/năng lượng tái tạo (như mô hình tại Sông Bung 4) [S1][S3].
*   **Yếu tố pháp lý:** Cần rà soát dữ liệu vận hành MBA có thuộc danh mục "dữ liệu quan trọng" theo Luật An ninh dữ liệu (dự kiến 01/12/2027) để ưu tiên giải pháp xử lý On-premise tại Việt Nam [S2].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách dự án trúng thầu & Giá:**
    *   *Trạng thái:* CHƯA CÓ NGUỒN trong kho [S#] và kết quả tìm kiếm web [W#].
    *   *Nơi kiểm chứng:* Cần truy cập trực tiếp trang **Mua sắm công (muasamcong.gov.vn)**, lọc từ khóa "giám sát online", "SCADA", "BESS" trong 6 tháng qua; hoặc liên hệ bộ phận đấu thầu của EVNNPT/EVN để xin báo cáo thống kê.
*   **Tiêu chí kỹ thuật cụ thể trong HSMT:**
    *   *Trạng thái:* CHƯA CÓ NGUỒN chi tiết về ngưỡng số I/O hay giá trần trong các hồ sơ mời thầu (HSMT) gần đây.
    *   *Nơi kiểm chứng:* Tải xuống các HSMT mẫu của EVNNPT hoặc EVN liên quan đến nâng cấp trạm biến áp 110–500 kV để phân tích yêu cầu kỹ thuật.
*   **Giao thức thực tế đang dùng:**
    *   *Trạng thái:* CHƯA CÓ NGUỒN xác nhận giao thức cụ thể (Modbus/DNP3/IEC 61850) mà GE MS 3000 tại EVNNPT đang sử dụng để kết nối với Perception Server.
    *   *Nơi kiểm chứng:* Phỏng vấn kỹ thuật triển khai dự án tại Công ty CP 3C hoặc PTC3 (đơn vị quản lý).

## Nguồn Internet
- [W1] ⚠️ Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – hoidap247.com (Chưa xác minh): https://hoidap247.com/cau-hoi/2018558
- [W2] ⚠️ tổng – Wiktionary tiếng Việt – vi.wiktionary.org (Chưa xác minh): https://vi.wiktionary.org/wiki/t%E1%BB%95ng
- [W3] ⚠️ Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – 24h.com.vn (Chưa xác minh): https://www.24h.com.vn/bong-da-c48.html
- [W4] ⚠️ BongDaComVn - Tin tức bóng đá, Lịch thi đấu, BXH – bongda.com.vn (Chưa xác minh): https://www.bongda.com.vn/
- [W5] ⚠️ Đề tổng, tổng đề 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 gồm có những con số nào? – xn--qunh-w25a.vn (Chưa xác minh): https://www.xn--qunh-w25a.vn/so-hoc/de-tong.html

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- [W2] tổng – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/t%E1%BB%95ng
- [W3] Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – https://www.24h.com.vn/bong-da-c48.html
- [W4] BongDaComVn - Tin tức bóng đá, Lịch thi đấu, BXH – https://www.bongda.com.vn/
- [W5] Đề tổng, tổng đề 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 gồm có những con số nào? – https://www.xn--qunh-w25a.vn/so-hoc/de-tong.html