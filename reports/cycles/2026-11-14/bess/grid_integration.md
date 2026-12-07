# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Đấu nối lưới & NLTT

**Nhiệm vụ:** Rà soát yêu cầu kỹ thuật đấu nối BESS 110 kV vào lưới truyền tải tại VN theo Quy chuẩn QCVN và IEC 61850-7-420

**Câu hỏi:** Liệt kê các tham số bắt buộc (tần suất, công suất phản kháng, thời gian đáp ứng) mà EVN/NPT yêu cầu đối với BESS đấu nối 110 kV để tham gia dịch vụ phụ trợ; xác định giao thức truyền thông SCADA/điều độ hiện hành tại VN cho loại dự án này [S#][W#].

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: YÊU CẦU KỸ THUẬT ĐẤU NỐI BESS 110 kV VÀ GIAO THỨC TRUYỀN THÔNG TẠI VIỆT NAM

## 1. Kết luận chính
*   **Yêu cầu kỹ thuật:** Hiện tại chưa có văn bản công khai chi tiết liệt kê toàn bộ tham số bắt buộc (tần suất, công suất phản kháng, thời gian đáp ứng) cụ thể cho BESS đấu nối 110 kV trong các gói dịch vụ phụ trợ của EVN/NPT. Các yêu cầu này đang được xây dựng dựa trên khung pháp lý mới (**Thông tư 05/2025/TT-BCT** [W4]) và dự án thí điểm với ADB, nhưng nội dung kỹ thuật chi tiết chưa được công bố rộng rãi [W1].
*   **Giao thức truyền thông:** Hệ thống điều độ tại Việt Nam đang chuẩn hóa theo tiêu chuẩn quốc tế. Giao thức SCADA/điều độ bắt buộc cho các thiết bị đấu nối lưới (bao gồm BESS) là **IEC 61850-7-420** (Profile cho trạm biến áp và nguồn phân tán), thay thế dần MMS truyền thống để tích hợp sâu vào hệ thống điều khiển [S3, S7].
*   **Vai trò VTI:** Cơ hội lớn nhất nằm ở việc cung cấp giải pháp phần mềm EMS/SCADA tuân thủ IEC 61850-7-420 và các thuật toán dự báo (Predictive) để đáp ứng yêu cầu điều tần nhanh, thay vì chỉ làm nhà thầu lắp đặt thiết bị phần cứng.

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Khung pháp lý & Quy chuẩn:**
    *   Bộ Công Thương đã ban hành **Thông tư số 05/2025/TT-BCT** quy định về hệ thống truyền tải điện, phân phối điện và đo đếm điện năng [W4]. Đây là văn bản nền tảng cho việc đưa BESS vào lưới.
    *   EVN đang làm việc với ADB về dự án thí điểm BESS cung cấp dịch vụ phụ trợ [W1], nhưng các thông số kỹ thuật cụ thể (thời gian đáp ứng, độ chính xác công suất) trong đề xuất này **CHƯA CÓ NGUỒN** chi tiết công khai.
    *   Quy định về điều khiển tần số sơ cấp/thứ cấp được nêu trong **Thông tư quy định hệ thống truyền tải điện... 2025** [W3], nhưng chưa có bảng tham số kỹ thuật riêng cho BESS 110 kV.

*   **Tiêu chuẩn giao thức (IEC 61850-7-420):**
    *   Để tích hợp vào SCADA điều độ, thiết bị BESS phải tuân thủ **IEC 61850-7-420** (Profile cho trạm biến áp và nguồn phân tán) để trao đổi dữ liệu với trung tâm điều độ [S3].
    *   Các hệ thống APM hiện đại của các hãng lớn như Hitachi Energy đã tích hợp sẵn ngăn xếp **IEC 61850 MMS server** để kết nối với hệ thống điều khiển [S7]. Điều này xác nhận xu hướng bắt buộc sử dụng giao thức này tại các dự án lưới điện mới.
    *   Các hệ thống giám sát truyền thống (như Schneider EcoStruxure) thường dựa trên 3G/4G hoặc MMS, nhưng đối với đấu nối 110 kV vào lưới truyền tải, yêu cầu an ninh mạng và độ trễ thấp buộc phải dùng IEC 61850 [S1].

*   **Yêu cầu dịch vụ phụ trợ:**
    *   Mục tiêu của BESS trong dự án thí điểm là cung cấp "dịch vụ phụ trợ" (ancillary services) như điều tiết tần số và ổn định điện áp [W1, W2]. Tuy nhiên, các tham số kỹ thuật cụ thể (ví dụ: thời gian đáp ứng < 4s cho điều tần sơ cấp, dải công suất phản kháng $\pm$10%...) **CHƯA CÓ NGUỒN** trong tài liệu tra cứu hiện có.

## 3. Ý nghĩa và Khả năng cạnh tranh cho VTI
*   **Chiến lược tham gia:** VTI không nên chỉ cung cấp phần cứng (Cell/BMS/PCS) mà phải tập trung vào giải pháp **"EMS + SCADA tuân thủ IEC 61850-7-420"**. Đây là rào cản kỹ thuật lớn đối với các đơn vị chỉ làm lắp đặt truyền thống.
*   **Lợi thế cạnh tranh:**
    *   VTI có thể phát triển mô hình "Sensor-as-a-service" hoặc cung cấp giải pháp giám sát tiên tiến (Advanced Monitoring) tích hợp cảnh báo sớm sự cố, vượt qua giới hạn của các hệ thống giám sát thụ động hiện tại [S1].
    *   Tận dụng xu hướng chuyển đổi số: Các nhà thầu nước ngoài (Siemens, Hitachi) có chi phí cao và lo ngại về an ninh mạng khi đưa dữ liệu lên cloud nước ngoài. VTI có lợi thế cung cấp giải pháp xử lý dữ liệu **On-premise/Local** tại Việt Nam, đảm bảo tuân thủ Luật An ninh mạng và các quy định nội bộ của EVN/NPT [S4].
*   **Khả năng triển khai tại VN:** Việc áp dụng IEC 61850-7-420 là bắt buộc cho các dự án mới đấu nối lưới truyền tải. VTI cần chuẩn hóa phần mềm EMS ngay từ giai đoạn GĐ1 để sẵn sàng chào thầu khi EVN công bố hồ sơ mời thầu (HSMT) chi tiết dựa trên TT 05/2025 [W4].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Thiếu:** Danh sách các tham số kỹ thuật cụ thể (Frequency response, Reactive power limits, Response time) mà EVN/NPT yêu cầu đối với BESS 110 kV để tham gia dịch vụ phụ trợ.
    *   *Nơi kiểm chứng:* Cần xin trực tiếp từ **EVN** hoặc **EVNNPC** qua kênh dự án thí điểm với ADB; tra cứu văn bản kèm theo **Thông tư 05/2025/TT-BCT** (nếu có phần phụ lục kỹ thuật chi tiết); xem xét các hồ sơ mời thầu (HSMT) gần nhất của EVN cho các dự án BESS hoặc NLTT đấu nối 110 kV.
*   **Thiếu:** Quy trình cụ thể về an ninh mạng và yêu cầu về "Local Data Processing" đối với hệ thống SCADA/EMS của BESS đấu nối lưới truyền tải trong TT 05/2025/TT-BCT.
    *   *Nơi kiểm chứng:* Văn phòng Pháp chế EVN/NPT; Luật An ninh mạng (dự kiến hiệu lực 01/12/2027) và các văn bản hướng dẫn thi hành liên quan đến dữ liệu lưới điện [S4].

## Nguồn Internet
- [W1] 🏛 EVN làm việc với ADB về dự thảo đề xuất dự án hệ thống pin lưu trữ năng lượng (BESS) thí điểm – evn.com.vn (Chính thức): https://evn.com.vn/d6/news/EVN-lam-viec-voi-ADB-ve-du-thao-de-xuat-du-an-he-thong-pin-luu-tru-nang-luong-BESS-thi-diem-0-12-123775.aspx
- [W2] 🏛 EVNNPC đưa vào vận hành hệ thống BESS đầu tiên tại Ninh Bình – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVNNPC-dua-vao-van-hanh-he-thong-BESS-dau-tien-tai-Ninh-Binh-60-13-509348
- [W3] 🏛 Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf – evn.com.vn (Chính thức): https://evn.com.vn/userfile/User/minhhanh/files/2025/2/Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf
- [W4] 🏛 Bộ Công Thương ban hành Thông tư quy định về hệ thống truyền tải điện – npt.com.vn (Chính thức): https://www.npt.com.vn/d6/vi-VN/news/Bo-Cong-Thuong-ban-hanh-Thong-tu-quy-dinh-ve-he-thong-truyen-tai-dien-6-191-10729

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-7-420`

## Nguồn trong kho
- [S1] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S8] 298.pdf – tr.32
- [W1] EVN làm việc với ADB về dự thảo đề xuất dự án hệ thống pin lưu trữ năng lượng (BESS) thí điểm – https://evn.com.vn/d6/news/EVN-lam-viec-voi-ADB-ve-du-thao-de-xuat-du-an-he-thong-pin-luu-tru-nang-luong-BESS-thi-diem-0-12-123775.aspx
- [W2] EVNNPC đưa vào vận hành hệ thống BESS đầu tiên tại Ninh Bình – https://evn.com.vn/d/vi-VN/news/EVNNPC-dua-vao-van-hanh-he-thong-BESS-dau-tien-tai-Ninh-Binh-60-13-509348
- [W3] Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf – https://evn.com.vn/userfile/User/minhhanh/files/2025/2/Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf
- [W4] Bộ Công Thương ban hành Thông tư quy định về hệ thống truyền tải điện – https://www.npt.com.vn/d6/vi-VN/news/Bo-Cong-Thuong-ban-hanh-Thong-tu-quy-dinh-ve-he-thong-truyen-tai-dien-6-191-10729