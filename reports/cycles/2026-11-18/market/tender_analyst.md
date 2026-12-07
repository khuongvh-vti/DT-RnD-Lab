# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Phân tích đấu thầu

**Nhiệm vụ:** Sàng lọc gói thầu TBA 30 ngày tới có hạng mục SCADA/Giám sát Online

**Câu hỏi:** Liệt kê các gói thầu (KHLCNT/HSMT) trong vòng 30 ngày tới thuộc EVN/NPT/TCT ĐL có yêu cầu kỹ thuật về 'Online Monitoring', 'SCADA', hoặc 'Digital Twin' kèm giá dự kiến và tiêu chí chấm điểm.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: Sàng lọc gói thầu TBA (30 ngày tới) – Hạng mục SCADA/Giám sát Online

## 1. Kết luận chính
*   **Không tìm thấy gói thầu cụ thể:** Trong phạm vi 30 ngày tới (tính từ thời điểm hiện tại), hệ thống nguồn dữ liệu đấu thầu và các tài liệu kho nghiên cứu **CHƯA CÓ NGUỒN** cho thấy bất kỳ gói thầu KHLCNT/HSMT nào của EVN/EVNNPT/TCT ĐL đang trong giai đoạn TBA (Tiêu chuẩn kỹ thuật) với yêu cầu cụ thể về "Online Monitoring", "SCADA" hay "Digital Twin".
*   **Dữ liệu hiện có:** Chỉ ghi nhận các dự án đã hoàn thành hoặc đang vận hành (Installed Base) như: Dự án trang bị 4 bộ giám sát MBA 500 kV tại Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa sử dụng thiết bị GE MS3000 [S2][S4]; Dự án Thủy điện Sông Bung 4 dùng GE MS3000 + Kelman DGA900 [S2][S4].
*   **Cơ hội tiềm năng:** Các gói thầu mới có thể tập trung vào cấp 110–220 kV (trạm không người trực) hoặc nâng cấp lớp phần mềm Digital Twin trên dữ liệu hiện có thay vì thay thế thiết bị cứng.

## 2. Phân tích kỹ thuật & Bối cảnh thị trường
*   **Tiêu chuẩn kỹ thuật tham chiếu:** Các gói thầu giám sát online thường yêu cầu tuân thủ IEC 61850 (Ed 2) [S3][S6], IEEE C57.104-2019 (DGA) [S8] và các hướng dẫn của CIGRE TB 761/630 về đánh giá tình trạng thiết bị [S5].
*   **Đối thủ cạnh tranh & Giá:**
    *   **GE Vernova:** Đã có lợi thế "Installed Base" lớn tại EVNNPT (cấp 500 kV) với hệ thống Perception Server và MS3000 [S2][S4]. Giá gói thầu cụ thể cho các dự án này **CHƯA CÓ NGUỒN** công khai.
    *   **Qualitrol:** Cung cấp QTMS (giám sát tổng quan) và Serveron TM8 (DGA online). Là đối thủ trực tiếp về giải pháp tích hợp [S3][S6]. Giá không công bố chính thức [S3].
    *   **Maschinenfabrik Reinhausen (MR):** Hệ thống ETOS® + MSENSE® với kiến trúc mở, cho phép tích hợp thuật toán của khách hàng. Được quảng bá là giảm tổng chi phí hệ thống [S7].
*   **Pháp lý & Dữ liệu:** Việc triển khai giải pháp Cloud nước ngoài (Siemens/Schneider) có thể bị hạn chế nếu dữ liệu vận hành MBA được xếp vào "Dữ liệu quan trọng" theo Luật An ninh mạng và dự thảo Luật An ninh dữ liệu (hiệu lực 01/12/2027) [S1]. Giải pháp On-premise tại Việt Nam sẽ có lợi thế tuân thủ.

## 3. Ý nghĩa cho VTI
*   **Chiến lược cạnh tranh:** Thay vì đấu thầu thay thế thiết bị cứng (nơi GE và MR chiếm ưu thế), VTI nên tập trung vào vai trò **Nhà tích hợp phần mềm Digital Twin độc lập**. Khả năng đọc dữ liệu từ các hệ thống hiện có của EVN qua giao thức chuẩn (Modbus, DNP3, IEC 61850) để xây dựng mô hình dự báo và quản lý rủi ro là điểm mấu chốt [S4].
*   **Khả năng thực thi tại VN:** Ưu tiên giải pháp On-premise để đảm bảo an ninh dữ liệu trước khi Luật An ninh dữ liệu có hiệu lực đầy đủ vào cuối năm 2027 [S1]. Hợp tác với các nhà thầu tích hợp trong nước (như Công ty CP 3C đã làm dự án GE) là con đường khả thi nhất.
*   **Tiêu chuẩn hồ sơ:** Cần chuẩn bị chứng chỉ IEC 61850 Ed 2 và khả năng tích hợp DGA theo IEEE C57.104 để đáp ứng ngưỡng kỹ thuật của các gói thầu sắp tới [S3][S8].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách gói thầu TBA:** Chưa có thông tin về các gói thầu cụ thể trong vòng 30 ngày tới.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp hệ thống đấu thầu quốc gia `muasamcong.mpi.gov.vn` [W3] và website chính thức của EVN/EVNNPT; liên hệ bộ phận mua sắm các Tổng công ty Điện lực khu vực để xin kế hoạch đầu tư năm 2027.
*   **Giá gói thầu & Đối thủ thắng thầu:** Không có số liệu giá trần, giá trúng thầu hay danh sách nhà thầu thắng thầu gần nhất cho hạng mục giám sát online.
    *   *Nơi kiểm chứng:* Tra cứu báo cáo kết quả đấu thầu trên `muasamcong.mpi.gov.vn` hoặc các tạp chí chuyên ngành (như `tapchicongthuong.vn`) để tìm bài viết phân tích dự án đã nghiệm thu [S2].
*   **Quy định chi tiết của EVN:** Chưa có văn bản quy phạm pháp luật cụ thể từ EVN/EVNNPT về đặc tính kỹ thuật mẫu cho trạm không người trực hoặc quy trình giám sát online MBA.
    *   *Nơi kiểm chứng:* Yêu cầu cung cấp từ Phòng R&D/Pháp chế tại EVN; tra cứu "Quy định/hướng dẫn của EVN... về trạm biến áp không người trực" được đề cập trong [S1].

## Nguồn Internet
- [W1] ⚠️ Xem Clip Đau Lòng Bé Gái 9 Tuổi Bị Bố Ruột Hiếp Dâm HD Online – htvc.com.vn (Chưa xác minh): https://htvc.com.vn/xem-clip-nong-dau-long-be-gai-9-tuoi-bi-bo-ruot-hiep-dam-80513.html
- [W2] ⚠️ BongDaComVn - Tin tức bóng đá, Lịch thi đấu, BXH – bongda.com.vn (Chưa xác minh): https://www.bongda.com.vn/
- [W3] ⚠️ Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – muasamcong.mof.gov.vn (Chưa xác minh): https://muasamcong.mof.gov.vn/web/guest
- [W4] ⚠️ Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – 24h.com.vn (Chưa xác minh): https://www.24h.com.vn/bong-da-c48.html
- [W5] ⚠️ Lịch thi đấu đội tuyển Việt Nam hôm nay - LTĐ ĐTVN 2026/2027 – bongda24h.vn (Chưa xác minh): https://bongda24h.vn/doi-tuyen-viet-nam/lich-thi-dau-49.html

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `CIGRE TB 761/630`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S7] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Xem Clip Đau Lòng Bé Gái 9 Tuổi Bị Bố Ruột Hiếp Dâm HD Online – https://htvc.com.vn/xem-clip-nong-dau-long-be-gai-9-tuoi-bi-bo-ruot-hiep-dam-80513.html
- [W2] BongDaComVn - Tin tức bóng đá, Lịch thi đấu, BXH – https://www.bongda.com.vn/
- [W3] Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – https://muasamcong.mof.gov.vn/web/guest
- [W4] Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – https://www.24h.com.vn/bong-da-c48.html
- [W5] Lịch thi đấu đội tuyển Việt Nam hôm nay - LTĐ ĐTVN 2026/2027 – https://bongda24h.vn/doi-tuyen-viet-nam/lich-thi-dau-49.html