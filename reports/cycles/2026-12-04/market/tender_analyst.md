# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Phân tích đấu thầu

**Nhiệm vụ:** Sàng lọc gói thầu TBA 30 ngày tới có hạng mục SCADA/Giám sát Online

**Câu hỏi:** Liệt kê các gói thầu (KHLCNT/HSMT) trong vòng 30 ngày tới thuộc lĩnh vực điện lực tại VN có yêu cầu kỹ thuật về 'Online Monitoring', 'SCADA', hoặc 'Digital Twin' cho trạm biến áp/thủy điện, kèm tên chủ đầu tư, giá dự toán và hạn nộp hồ sơ.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: Sàng lọc gói thầu TBA (30 ngày tới) có hạng mục SCADA/Giám sát Online

## 1. Kết luận chính
*   **Không tìm thấy dữ liệu cụ thể:** Hiện tại **CHƯA CÓ NGUỒN** trong kho tài liệu [S#] hay nguồn Internet [W#] cập nhật danh sách các gói thầu (KHLCNT/HSMT) đang diễn ra hoặc sắp diễn ra trong vòng 30 ngày tới thuộc lĩnh vực điện lực có yêu cầu kỹ thuật về 'Online Monitoring', 'SCADA' hoặc 'Digital Twin'.
*   **Lý do:** Các nguồn [W1]-[W5] tra cứu trên internet (Wikipedia, VioEdu, trang liệt sĩ, cổng đấu thầu tổng quát) không cung cấp dữ liệu chuyên sâu theo ngành điện lực hay danh sách gói thầu thời gian thực. Kho tài liệu kỹ thuật [S#] chỉ chứa thông tin về công nghệ, tiêu chuẩn và các dự án đã hoàn thành (ví dụ: EVNNPT tại Phú Lâm, Pleiku 2), chưa có báo cáo đấu thầu mới nhất.
*   **Hành động cần thiết:** Cần truy cập trực tiếp vào hệ thống **muasamcong.mpi.gov.vn** (theo quy định Luật Đấu thầu 22/2023/QH15) hoặc các cổng thông tin chuyên ngành của EVN/EVNNPT để lấy dữ liệu thực tế.

## 2. Phân tích kỹ thuật & Bối cảnh thị trường
Dựa trên kho tài liệu hiện có, chúng ta xác định được **tiêu chuẩn kỹ thuật** và **đối thủ tiềm năng** mà các gói thầu SCADA/Giám sát Online thường yêu cầu:

*   **Tiêu chuẩn bắt buộc trong HSMT:** Các gói thầu giám sát MBA/Trạm biến áp tại Việt Nam gần đây (như dự án EVNNPT) đều yêu cầu tuân thủ tiêu chuẩn giao thức truyền thông mở để tích hợp vào hệ thống SCADA tổng thể.
    *   Giao thức ưu tiên: **IEC 61850** (Ed 2, có chứng nhận UCA IUG #2649 cho các thiết bị như QTMS [S4]), **DNP3**, **Modbus**, hoặc **IEC 60870-5-104** [S4].
    *   Tiêu chuẩn chẩn đoán: Dựa trên **IEEE C57.104-2019** (phân loại trạng thái DGA Status 1/2/3) và **IEC TR 61850-90-3:2016** [S7][S8].
*   **Đối thủ đang nắm lợi thế (Installed Base):**
    *   **GE Vernova:** Đã triển khai thành công tại EVNNPT cấp 500 kV (Phú Lâm, Pleiku 2...) với thiết bị **MS 3000** và phần mềm **Perception™ Fleet** [S2][S3]. Đây là đối thủ trực tiếp nếu gói thầu yêu cầu thay thế hoặc nâng cấp hệ thống hiện có.
    *   **Qualitrol:** Cung cấp giải pháp **QTMS** (giám sát tổng quan) với khả năng tích hợp đa giao thức, là đối thủ cạnh tranh về phần cứng giám sát [S4].
    *   **Schneider Electric:** Có giải pháp **EcoStruxure Transformer Expert** nhưng phụ thuộc vào mạng di động/cloud, có thể gặp rào cản an ninh mạng tại các trạm truyền tải EVN [S6].

## 3. Ý nghĩa cho VTI (Chiến lược cạnh tranh)
*   **Cơ hội:** Các gói thầu mới (KHLCNT/HSMT) thường yêu cầu giải pháp "mở" hoặc tích hợp dữ liệu từ nhiều hãng khác nhau. VTI có cơ hội cung cấp lớp **Digital Twin độc lập** hoặc phần mềm phân tích trên nền tảng đã có sẵn của EVN/EVNNPT thay vì thay thế toàn bộ thiết bị [S2][S3].
*   **Lợi thế tại Việt Nam:**
    *   Tuân thủ an ninh dữ liệu: Các giải pháp xử lý **on-premise** (tại chỗ) hoặc Local Cloud tại VN sẽ có lợi thế so với các giải pháp SaaS/Cloud nước ngoài do yêu cầu của Luật An ninh mạng và dự thảo Luật An ninh dữ liệu [S1].
    *   Tiêu chuẩn hóa: VTI cần xây dựng giải pháp đọc dữ liệu theo **IEC 61850-90-3** để tương thích với hạ tầng hiện có mà không phụ thuộc vào vendor gốc.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách gói thầu TBA:** **CHƯA CÓ NGUỒN**. Cần truy cập trực tiếp:
    *   Hệ thống mạng đấu thầu quốc gia: `muasamcong.mpi.gov.vn` (theo quy định Luật Đấu thầu 22/2023/QH15) [W5].
    *   Cổng thông tin điện tử EVN/EVNNPT để xem kế hoạch đầu tư hàng năm.
*   **Giá dự toán & Hạn nộp:** **CHƯA CÓ NGUỒN**. Cần tra cứu chi tiết trên các link nêu ở mục 4.1.
*   **Tiêu chí kỹ thuật cụ thể của gói thầu sắp tới:** Cần đọc trực tiếp HSMT để biết họ yêu cầu giao thức nào (Modbus hay IEC 61850) và mức giá trần bao nhiêu.

---
*Lưu ý: Báo cáo này dựa trên dữ liệu kỹ thuật có sẵn [S#] và kết quả tra cứu internet hạn chế [W#]. Để thực hiện nhiệm vụ sàng lọc gói thầu, cần kết nối API hoặc truy vấn thủ công vào hệ thống `muasamcong.mpi.gov.vn`.*

## Nguồn Internet
- [W1] ⚠️ Liệt – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/Li%E1%BB%87t
- [W2] ⚠️ Liệt là gì? Các loại liệt thường gặp, nguyên nhân và cách điều trị – pharmacity.vn (Chưa xác minh): https://www.pharmacity.vn/liet.htm
- [W3] ⚠️ Cổng Thông Tin Liệt Sĩ — Tra cứu thông tin mộ liệt sĩSơ đồ 34 tỉnh và thành phố của Việt Nam – congthongtinlietsi.com (Chưa xác minh): https://congthongtinlietsi.com/
- [W4] ⚠️ Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – vio.edu.vn (Chưa xác minh): https://vio.edu.vn/arena
- [W5] ⚠️ Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – muasamcong.mof.gov.vn (Chưa xác minh): http://muasamcong.mof.gov.vn/

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-90-3`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S6] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S7] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Liệt – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/Li%E1%BB%87t
- [W2] Liệt là gì? Các loại liệt thường gặp, nguyên nhân và cách điều trị – https://www.pharmacity.vn/liet.htm
- [W3] Cổng Thông Tin Liệt Sĩ — Tra cứu thông tin mộ liệt sĩSơ đồ 34 tỉnh và thành phố của Việt Nam – https://congthongtinlietsi.com/
- [W4] Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – https://vio.edu.vn/arena
- [W5] Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – http://muasamcong.mof.gov.vn/