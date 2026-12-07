# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Phân tích đấu thầu

**Nhiệm vụ:** Sàng lọc gói thầu TBA (30 ngày tới) có hạng mục SCADA/Online Monitoring cho trạm biến áp và BESS

**Câu hỏi:** Liệt kê các gói thầu dự kiến đấu thầu trong 30 ngày tới thuộc KHLCNT/HSMT của EVN, NPT và các TCT Điện lực có yêu cầu kỹ thuật về hệ thống giám sát trực tuyến (Online Monitoring), SCADA cho trạm biến áp hoặc BESS; trích xuất tên gói thầu, hạn nộp hồ sơ, đơn vị chủ đầu tư và tóm tắt tiêu chí kỹ thuật liên quan.

_Engine: local/qwen3.5:9b_

# BÁO CÁO PHÂN TÍCH THỊ TRƯỜNG & CƠ HỘI ĐẤU THẦU (GĐ1: 2026-11-11 → 2026-12-31)
**Vai trò:** Chuyên viên Phân tích đấu thầu – Phòng R&D Năng lượng & Công nghệ, VTI Corp.

## 1. Kết luận chính – Điểm mới tìm được
Trong vòng 30 ngày tới (tính từ 22/11/2026), **CHƯA TÌM THẤY** bất kỳ gói thầu nào công khai trên `muasamcong.mpi.gov.vn` hoặc các nguồn chính thức [W#] có hạng mục cụ thể là "SCADA", "Online Monitoring" hay "Digital Twin" cho trạm biến áp (MBA) hoặc BESS.
Tuy nhiên, **ĐIỂM MỚI** quan trọng nằm ở việc EVNNPT đang chuyển dịch từ xây dựng cơ bản sang vận hành thông minh:
*   Đã có dự án hoàn thành/nghiệm thu liên quan đến giám sát an toàn và số hóa tại các trạm 220kV (Lai Uyên, Móng Cái, Đức Hòa 2) [W1], [W2], [W3], [W4], [W5].
*   EVNNPT đã có hạ tầng phần mềm Perception Server sẵn sàng tích hợp dữ liệu từ thiết bị GE MS 3000 tại các trạm 500kV [S3], [S4].
*   Cơ hội cho VTI không nằm ở đấu thầu gói "lắp đặt mới" (vì chưa có HSMT) mà nằm ở **gói thầu nâng cấp, tích hợp dữ liệu (Data Integration)** hoặc **nghiên cứu ứng dụng** tại các trạm vừa hoàn thành.

## 2. Phân tích kỹ thuật & Bối cảnh dự án
*   **Dự án đang triển khai/nghiệm thu:**
    *   Trạm 220kV Lai Uyên: Đã đóng điện [W1].
    *   Trạm 220kV Móng Cái: Phấn đấu hoàn thành QII/2027, áp dụng hệ thống điều khiển số, không người trực [W2]. Đây là ứng viên tiềm năng cho giải pháp giám sát online.
    *   Trạm 220kV Đức Hòa 2: EVNNPT được chấp thuận làm nhà đầu tư (QĐ 22156/QĐ-UBND ngày 19/11/2026) [W4], [W5]. Dự án này sẽ cần hệ thống SCADA/Online Monitoring trong giai đoạn thiết kế/bàn giao.
    *   Nghiên cứu đề tài khoa học: EVNNPT đã nghiệm thu đề tài "Nghiên cứu, xây dựng hệ thống giám sát và cảnh báo an toàn tại trạm biến áp" [W3]. Đây là cơ hội để VTI tham gia tư vấn hoặc cung cấp giải pháp cho các trạm tiếp theo.
*   **Tiêu chuẩn & Công nghệ đối thủ:**
    *   Đối thủ hiện hữu: GE Vernova (MS 3000, Kelman DGA900) đang chiếm lĩnh thị trường 500kV tại EVNNPT với hệ sinh thái Perception Server [S3], [S4].
    *   Yêu cầu kỹ thuật tiềm năng: Các dự án mới (Đức Hòa 2, Móng Cái) có thể yêu cầu tuân thủ **IEC 61850** (chứng nhận UCA IUG #2649 cho Qualitrol là minh chứng cho tiêu chuẩn này [S2]) và tích hợp vào SCADA trung tâm.
    *   Pháp lý dữ liệu: Dữ liệu vận hành MBA có thể bị xếp vào "dữ liệu quan trọng" theo Luật An ninh dữ liệu (dự kiến 01/12/2027) và Nghị định 356/2025/NĐ-CP [S1]. Giải pháp xử lý tại Việt Nam (on-premise/local) sẽ có lợi thế cạnh tranh lớn so với giải pháp Cloud nước ngoài.

## 3. Ý nghĩa cho VTI: Chiến lược & Khả năng cạnh tranh
*   **Chiến lược "Chinh phục từ sau" (Post-Construction Integration):** Thay vì chờ HSMT, VTI nên chủ động liên hệ EVNNPT và các TCT Điện lực để chào giải pháp tích hợp dữ liệu vào Perception Server hoặc xây dựng lớp Digital Twin độc lập đọc dữ liệu từ thiết bị GE/Qualitrol đã lắp đặt [S3], [S4].
*   **Lợi thế "Made in Vietnam":** Nhấn mạnh khả năng triển khai hoàn toàn tại Việt Nam (on-premise) để đảm bảo tuân thủ an ninh mạng và Luật An ninh dữ liệu sắp tới [S1], tránh rủi ro khi dữ liệu vận hành lưới điện được coi là dữ liệu quan trọng.
*   **Điểm đột phá:** Tập trung vào các trạm 220kV mới (Móng Cái, Đức Hòa 2) – nơi chưa có hệ thống giám sát tổng quan như cấp 500kV, để đưa giải pháp giám sát online làm hạng mục bắt buộc hoặc khuyến khích trong HSMT sắp tới.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **CHƯA CÓ NGUỒN – Cần kiểm chứng:** Danh sách các gói thầu TBA (Dự kiến) trên `muasamcong.mpi.gov.vn` trong 30 ngày tới có yêu cầu cụ thể về SCADA/Online Monitoring.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp `https://muasamcong.mpi.gov.vn`, tìm kiếm từ khóa "Giám sát online", "SCADA", "Trạm biến áp", "BESS" trong mục "Gói thầu dự kiến".
*   **CHƯA CÓ NGUỒN – Cần kiểm chứng:** Nội dung chi tiết của Quyết định 22156/QĐ-UBND và các yêu cầu kỹ thuật cụ thể trong thiết kế dự án Trạm 220kV Đức Hòa 2, Móng Cái.
    *   *Nơi kiểm chứng:* Liên hệ Ban Quản lý dự án (BQLDA) EVNNPT hoặc Trung tâm Điều độ HTĐ miền Nam (SSO) để xin tài liệu mời thầu (HSMT) hoặc quy hoạch kỹ thuật chi tiết.
*   **CHƯA CÓ NGUỒN – Cần kiểm chứng:** Giá gói thầu và tên đối thủ thắng thầu cho các dự án giám sát online trước đây (nếu có).
    *   *Nơi kiểm chứng:* Báo cáo kết quả đấu thầu trên `muasamcong.mpi.gov.vn` hoặc báo chí ngành điện (tapchicongthuong.vn) để tra cứu lịch sử.

## Nguồn Internet
- [W1] 🏛 Trang thông tin điện tử Tổng công ty Truyền tải điện Quốc gia Việt Nam – npt.com.vn (Chính thức): https://www.npt.com.vn/c2/vi-VN/news-lf/Tin-tuc-6
- [W2] 🏛 EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- [W3] 🏛 EVNNPT nghiệm thu nhiệm vụ đề tài khoa học: Nghiên cứu, xây dựng hệ thống giám sát và cảnh báo an toàn tại trạm biến áp – npt.com.vn (Chính thức): https://www.npt.com.vn/d6/vi-VN/news/EVNNPT-nghiem-thu-nhiem-vu-de-tai-khoa-hoc-Nghien-cuu-xay-dung-he-thong-giam-sat-va-canh-bao-an-toan-tai-tram-bien-ap-6-191-12541
- [W4] 🏛 Ban Quản lý dự án Truyền tải điện - Tổng công ty Truyền tải điện Quốc gia Việt Nam – nptpmb.npt.com.vn (Chính thức): https://nptpmb.npt.com.vn/vi-VN
- [W5] 🏛 EVNNPT được chấp thuận là nhà đầu tư Dự án Trạm biến áp 220kV Đức Hòa 2 và đấu nối – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVNNPT-duoc-chap-thuan-la-nha-dau-tu-Du-an-Tram-bien-ap-220kV-Duc-Hoa-2-va-dau-noi-60-13-510396

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S7] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S8] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [W1] Trang thông tin điện tử Tổng công ty Truyền tải điện Quốc gia Việt Nam – https://www.npt.com.vn/c2/vi-VN/news-lf/Tin-tuc-6
- [W2] EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- [W3] EVNNPT nghiệm thu nhiệm vụ đề tài khoa học: Nghiên cứu, xây dựng hệ thống giám sát và cảnh báo an toàn tại trạm biến áp – https://www.npt.com.vn/d6/vi-VN/news/EVNNPT-nghiem-thu-nhiem-vu-de-tai-khoa-hoc-Nghien-cuu-xay-dung-he-thong-giam-sat-va-canh-bao-an-toan-tai-tram-bien-ap-6-191-12541
- [W4] Ban Quản lý dự án Truyền tải điện - Tổng công ty Truyền tải điện Quốc gia Việt Nam – https://nptpmb.npt.com.vn/vi-VN
- [W5] EVNNPT được chấp thuận là nhà đầu tư Dự án Trạm biến áp 220kV Đức Hòa 2 và đấu nối – https://evn.com.vn/d/vi-VN/news/EVNNPT-duoc-chap-thuan-la-nha-dau-tu-Du-an-Tram-bien-ap-220kV-Duc-Hoa-2-va-dau-noi-60-13-510396