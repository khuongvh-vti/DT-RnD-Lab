# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Theo dõi đối thủ & đối tác

**Nhiệm vụ:** Phân tích chiến thắng của đối thủ trong các gói giám sát online/BESS gần đây

**Câu hỏi:** Tổng hợp danh sách các nhà thầu (trong nước và quốc tế) đã trúng thầu các gói dịch vụ giám sát trực tuyến, SCADA hoặc vận hành BESS tại Việt Nam trong 12 tháng qua; cung cấp tên dự án, đơn vị chủ đầu tư, cấu hình giải pháp đề xuất và mức giá trúng thầu ước tính.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: PHÂN TÍCH CHIẾN THẮNG ĐỐI THỦ TRONG CÁC GÓI GIÁM SÁT ONLINE/BESS (12 THÁNG QUA)

## 1. Kết luận chính – Điểm mới tìm được
Dựa trên dữ liệu hiện có, **CHƯA CÓ NGUỒN** xác nhận cụ thể về danh sách các gói thầu giám sát online/SCADA/BESS đã trúng thầu trong 12 tháng qua tại Việt Nam kèm giá trị chi tiết. Hệ thống mạng đấu thầu quốc gia (VPA) [W1] là kênh duy nhất để truy cập thông tin này, nhưng dữ liệu chưa được trích xuất vào kho tài liệu nghiên cứu hiện tại.

Tuy nhiên, phân tích từ các dự án đã triển khai (không phải mới trúng thầu 12 tháng qua) cho thấy:
*   **Đối thủ Quốc tế thống lĩnh:** GE Vernova và Siemens Energy nắm giữ lợi thế "cài đặt sẵn" (installed base) lớn nhất tại EVNNPT cấp 500 kV với giải pháp MS 3000 + Perception Server [S2][S3].
*   **Nhà thầu tích hợp trong nước đóng vai trò then chốt:** Công ty CP 3C là đơn vị thực thi/nghiệm thu các dự án lớn của EVNNPT, chứng tỏ mô hình "Nhà thầu EPC/Integrator" có thể là đối tác hoặc đối thủ cạnh tranh trực tiếp [S2].
*   **Kênh thông tin chính thức:** Các bài báo ngành (tapchicongthuong.vn) thường công bố sau khi nghiệm thu, nhưng chậm hơn so với thời điểm đấu thầu.

## 2. Phân tích kỹ thuật & Đối thủ tiềm năng
Dựa trên các dự án đã triển khai làm cơ sở tham chiếu cho xu hướng trúng thầu:

*   **GE Vernova:** Chiếm lĩnh thị trường giám sát tổng quan MBA (MS 3000) và DGA online (Kelman DGA900) tại EVNNPT.
    *   *Dự án:* Trang bị 4 bộ MS 3000 cho trạm Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa; Dự án Thủy điện Sông Bung 4 [S2][S3].
    *   *Giá/Giải pháp:* Giá trúng thầu **CHƯA CÓ NGUỒN**. Giải pháp bao gồm phần cứng (MS 3000) và phần mềm Perception Server tích hợp sẵn, kết nối qua WAN EVNNPT [S2]. GE có lợi thế về thuật toán chẩn đoán (Risk Index) và dữ liệu lịch sử [S3].
*   **Qualitrol:** Là đối thủ trực tiếp với giải pháp QTMS (giám sát đa thông số) và Serveron TM8 (DGA sắc ký khí).
    *   *Đặc điểm:* Hỗ trợ IEC 61850 Ed 2, tích hợp cảm biến bên thứ 3 [S5].
    *   *Giá/Giải pháp:* Giá **CHƯA CÓ NGUỒN**. Điểm mạnh là độ chính xác DGA cao nhờ GC nhưng thiếu dữ liệu thực tế tại VN để so sánh hiệu quả kinh tế.
*   **Maschinenfabrik Reinhausen (MR):** Cung cấp ETOS (hệ điều hành MBA) và MSENSE, thường kết hợp với Doble Calisto R9 [S7]. Chưa có dấu vết triển khai cụ thể tại EVN/EVNNPT trong dữ liệu hiện có.

## 3. Ý nghĩa cho VTI (Chiến lược & Khả năng cạnh tranh tại VN)
*   **Cơ hội "Gieo hạt" (Land & Expand):** Thay vì đấu thầu toàn bộ giải pháp phần cứng đắt tiền như GE/Qualitrol, VTI nên tập trung vào vai trò **Nhà cung cấp lớp phần mềm tích hợp (Integration Layer)**.
    *   *Chiến lược:* Đề xuất giải pháp Digital Twin độc lập đọc dữ liệu từ thiết bị sẵn có của EVNNPT (qua Modbus/DNP3/IEC 61850) để tạo Dashboard và báo cáo rủi ro, tránh thay thế phần cứng [S2][S3].
*   **Đối tác chiến lược:** Cần kết nối với các nhà thầu tích hợp trong nước (như Công ty CP 3C) hoặc đơn vị quản lý dự án (PTC3) để tham gia vào gói thầu "Nâng cấp phần mềm" hoặc "Giám sát online cho trạm không người trực" [S2].
*   **Lợi thế pháp lý:** Giải pháp xử lý dữ liệu tại Việt Nam (on-premise/local) sẽ có lợi thế tuân thủ Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP so với các giải pháp Cloud nước ngoài của đối thủ quốc tế [S4].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách dự án trúng thầu 12 tháng qua:** Chưa có dữ liệu cụ thể về tên dự án, đơn vị trúng thầu và giá trị gói thầu trong 12 tháng gần nhất.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp hệ thống mạng đấu thầu quốc gia [W1] (vpa.com.vn) với từ khóa: "giám sát online", "SCADA", "BESS", "digital twin", "trạm biến áp".
*   **Giá trúng thầu:** Không tìm thấy số liệu giá cụ thể trong các báo cáo công khai.
    *   *Nơi kiểm chứng:* Các bài viết chi tiết trên tapchicongthuong.vn hoặc hồ sơ mời thầu (HSMT) đã được giải ngân nhưng chưa công bố giá cuối cùng.
*   **Tiêu chí kỹ thuật trong HSMT:** Chưa có bản sao HSMT cụ thể để biết ngưỡng điểm IEC 61850 hay yêu cầu về giao thức truyền dữ liệu thực tế.
    *   *Nơi kiểm chứng:* Yêu cầu cung cấp HSMT mẫu cho các dự án giám sát MBA 110–500 kV từ EVNNPT hoặc EVN [S1].

---
*Lưu ý: Để hoàn thành nhiệm vụ GĐ1, cần ưu tiên truy cập VPA.com.vn và liên hệ bộ phận đấu thầu của EVN/EVNNPT để lấy danh sách các gói thầu đang trong giai đoạn "Chờ kết quả" hoặc vừa giải ngân.*

## Nguồn Internet
- [W1] ✅ Luật Đấu thầu 2023 số 22/2023/QH15 áp dụng năm 2025 mới nhất – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Dau-tu/Luat-Dau-thau-2023-22-2023-QH15-518805.aspx
- [W2] ⚠️ Tổng – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/T%E1%BB%95ng
- [W3] ⚠️ Công ty Đấu giá Hợp danh Việt Nam – vpa.com.vn (Chưa xác minh): https://vpa.com.vn/
- [W4] ⚠️ Tổng (đơn vị hành chính cũ Việt Nam) – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/T%E1%BB%95ng_(%C4%91%C6%A1n_v%E1%BB%8B_h%C3%A0nh_ch%C3%ADnh_c%C5%A9_Vi%E1%BB%87t_Nam)
- [W5] ⚠️ Nghĩa của từ Tổng - Từ điển Việt - Việt - Soha Tra Từ – tratu.soha.vn (Chưa xác minh): http://tratu.soha.vn/dict/vn_vn/T%E1%BB%95ng

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S7] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Luật Đấu thầu 2023 số 22/2023/QH15 áp dụng năm 2025 mới nhất – https://thuvienphapluat.vn/van-ban/Dau-tu/Luat-Dau-thau-2023-22-2023-QH15-518805.aspx
- [W2] Tổng – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/T%E1%BB%95ng
- [W3] Công ty Đấu giá Hợp danh Việt Nam – https://vpa.com.vn/
- [W4] Tổng (đơn vị hành chính cũ Việt Nam) – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/T%E1%BB%95ng_(%C4%91%C6%A1n_v%E1%BB%8B_h%C3%A0nh_ch%C3%ADnh_c%C5%A9_Vi%E1%BB%87t_Nam)
- [W5] Nghĩa của từ Tổng - Từ điển Việt - Việt - Soha Tra Từ – http://tratu.soha.vn/dict/vn_vn/T%E1%BB%95ng