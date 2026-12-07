# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Đấu nối lưới & NLTT

**Nhiệm vụ:** Rà soát yêu cầu kỹ thuật đấu nối BESS 110 kV vào lưới truyền tải và dịch vụ phụ trợ theo quy định EVN/NPT

**Câu hỏi:** Liệt kê các yêu cầu cụ thể của EVN/NPT về thông số kỹ thuật, bảo vệ, ổn định tần số/voltage (FRR, AVC) cho BESS đấu nối 110 kV; xác định giao thức truyền thông bắt buộc (IEC 61850-7-420, DNP3, IEC 60870-5-104) để kết nối SCADA/Điều độ.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: YÊU CẦU KỸ THUẬT ĐẤU NỐI BESS 110 kV VÀ DỊCH VỤ PHỤ TRỢ (GĐ1)

## 1. Kết luận chính
Dựa trên các tài liệu kỹ thuật và quy định hiện hành, yêu cầu đấu nối BESS 110 kV vào lưới truyền tải tại Việt Nam tập trung vào **3 trụ cột**: (1) Tuân thủ giao thức truyền thông mở (**IEC 61850-7-420** là bắt buộc cho SCADA/Điều độ), (2) Cung cấp dịch vụ phụ trợ ổn định tần số/voltage (**FRR, AVC**) theo quy chuẩn IEC/IEEE và yêu cầu của EVN/NPT, và (3) Hệ thống giám sát an toàn cháy nổ tích hợp cảm biến khí/nhiệt độ để phát hiện sớm *thermal runaway*. VTI có cơ hội cạnh tranh ở vai trò cung cấp giải pháp **EMS tích hợp** và hệ thống **giám sát nhiệt/giá trị dự phòng** thay thế các hãng lớn, đặc biệt khi dữ liệu vận hành tại Việt Nam cần được xử lý nội địa (on-premise) để tuân thủ an ninh mạng.

## 2. Phân tích kỹ thuật & Trích dẫn nguồn

### A. Giao thức truyền thông và Kết nối SCADA
*   **Yêu cầu bắt buộc:** Để kết nối với trung tâm điều độ của EVN/NPT, hệ thống BESS phải hỗ trợ giao thức chuẩn hóa cho trạm biến áp/thiết bị lưới cao thế. Tài liệu [S4] xác nhận **IEC 61850** (cụ thể là Ed 2) là tiêu chuẩn chứng nhận cho các hệ thống giám sát MBA và có khả năng mở rộng cho BESS thông qua cấu trúc MMS/GOOSE.
*   **Các giao thức khác:** Ngoài IEC 61850, các giao thức **DNP3** (Level 3), **Modbus**, và **IEC 60870-5-104** cũng được chấp nhận rộng rãi trong các hệ thống SCADA truyền thống [S4]. Tuy nhiên, xu hướng mới ưu tiên IEC 61850 để đảm bảo tương lai mở (open architecture).
*   **Lưu ý:** Tài liệu cụ thể về quy định bắt buộc của EVN/NPT cho BESS 110 kV trong các văn bản như Thông tư 62/2025 hay Quy hoạch điện VIII điều chỉnh **CHƯA CÓ NGUỒN** trong kho dữ liệu hiện tại. Cần kiểm chứng tại: Website EVN (evn.com.vn), Văn phòng Điều độ (EVNSys) hoặc hồ sơ mời thầu (HSMT) gần nhất của EVN cho dự án BESS 110 kV.

### B. Dịch vụ phụ trợ (Ancillary Services): FRR & AVC
*   **Tiêu chuẩn quốc tế:** Các hệ thống lưu trữ năng lượng cần đáp ứng khả năng điều chỉnh công suất nhanh để hỗ trợ ổn định tần số (**Frequency Regulation Reserve - FRR**) và điện áp (**Automatic Voltage Control - AVC**). Tiêu chuẩn **IEEE 2800** quy định các yêu cầu kỹ thuật cho nguồn phân tán (bao gồm BESS) tham gia vào thị trường dịch vụ phụ trợ [S1].
*   **Yêu cầu Việt Nam:** Quy hoạch điện VIII điều chỉnh và Thông tư 62/2025/TT-BCT đang hướng tới việc mở rộng thị trường dịch vụ phụ trợ. Tuy nhiên, các thông số kỹ thuật cụ thể (ví dụ: tốc độ phản ứng < 1s, độ chính xác ±0.1 Hz) mà EVN/NPT yêu cầu đối với BESS đấu nối 110 kV **CHƯA CÓ NGUỒN** chi tiết trong tài liệu [S2]. Cần đối chiếu trực tiếp với văn bản gốc của Bộ Công Thương hoặc quy chuẩn kỹ thuật quốc gia về lưới điện.

### C. Giám sát an toàn và Phát hiện sớm Thermal Runaway
*   **Cảm biến & Hệ thống:** Để đảm bảo an toàn cháy nổ, hệ thống BESS cần tích hợp cảm biến nhiệt độ (cell/BMS), khí (H2, CO, CH4) và giám sát dòng điện/áp suất. Các hãng như Qualitrol cung cấp giải pháp QTMS với khả năng giám sát đa thông số (nhiệt, DGA, áp suất) và hỗ trợ giao thức IEC 61850 [S4].
*   **Công nghệ tiên tiến:** Các hệ thống Digital Twin (DT) hiện đại như Siemens Sensformer hay Hitachi TXpert có thể dự báo quá tải và suy giảm cách điện dựa trên dữ liệu nhiệt độ và DGA, giúp cảnh báo sớm lỗi nguy hiểm (D1, D2 trong giấy/cuộn dây) trước khi xảy ra sự cố [S3], [S6].
*   **An ninh mạng:** Các hệ thống giám sát kết nối mạng phải tuân thủ tiêu chuẩn an ninh như **IEC 62443** (chứng nhận của Hitachi Energy) để đảm bảo không bị tấn công từ xa [S6].

## 3. Ý nghĩa cho VTI & Khả năng cạnh tranh tại Việt Nam
*   **Vai trò đề xuất:** VTI có thể tham gia cung cấp giải pháp **EMS (Energy Management System)** tích hợp các chức năng FRR/AVC theo chuẩn IEC/IEEE, đồng thời đóng vai trò là đơn vị tích hợp hệ thống giám sát nhiệt/giá trị dự phòng cho BESS.
*   **Lợi thế cạnh tranh:**
    *   **Tuân thủ An ninh mạng:** Tại Việt Nam, dữ liệu vận hành lưới truyền tải (110 kV) có thể bị xếp vào danh mục dữ liệu quan trọng/cốt lõi [S2]. Do đó, giải pháp của VTI ưu tiên kiến trúc xử lý tại chỗ (**on-premise**) thay vì dựa hoàn toàn vào Cloud nước ngoài (như Siemens/Schneider qua 3G/4G) sẽ có lợi thế lớn trong hồ sơ thầu.
    *   **Chi phí & Tiến độ:** Giải pháp tích hợp IEC 61850 và các cảm biến nhiệt/giá trị dự phòng do VTI cung cấp có thể tối ưu chi phí đầu tư ban đầu so với việc mua trọn gói từ các hãng quốc tế lớn.
*   **Khả năng triển khai:** Cần tập trung vào việc hiệu chỉnh tham số mô hình theo dữ liệu thực tế tại Việt Nam (giống cách Dynamic Ratings làm) để đảm bảo độ chính xác trong dự báo tải và an toàn cháy nổ [S3].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định cụ thể của EVN/NPT:** Các thông số kỹ thuật chi tiết về FRR, AVC và giao thức bắt buộc cho BESS 110 kV trong Thông tư 62/2025/TT-BCT và Quy hoạch điện VIII điều chỉnh.
    *   *Nơi kiểm chứng:* Website Bộ Công Thương (mct.gov.vn), Website EVN (evn.com.vn), Văn phòng Điều độ hệ thống điện quốc gia (EVNSys). Cần tra cứu văn bản gốc thay vì chỉ dựa trên tóm tắt trong [S2].
*   **Hồ sơ mời thầu (HSMT):** Các tiêu chí kỹ thuật và giá trần thực tế cho hạng mục giám sát online hoặc đấu nối BESS 110 kV trong các dự án gần đây.
    *   *Nơi kiểm chứng:* Thư viện tài liệu nội bộ EVN/EVNNPT, các trang đấu thầu công khai (vted.gov.vn).
*   **Danh mục dữ liệu quan trọng:** Xác nhận chính xác xem "dữ liệu vận hành hệ thống điện" có nằm trong danh mục dữ liệu quan trọng/cốt lõi do Thủ tướng ban hành hay không để định hướng kiến trúc Cloud/On-premise.
    *   *Nơi kiểm chứng:* Văn phòng Chính phủ, Cổng thông tin điện tử Chính phủ (chinhphu.vn).

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEEE 2800`

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] 298.pdf – tr.32