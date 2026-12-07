# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Theo dõi đối thủ & đối tác

**Nhiệm vụ:** Phân tích chiến thắng đối thủ trong gói giám sát online/BESS gần đây

**Câu hỏi:** Tổng hợp danh sách các nhà thầu (trong nước & quốc tế) đã trúng thầu các gói 'Online Monitoring' hoặc 'BESS' tại VN trong 12 tháng qua, kèm cấu hình giải pháp đề xuất và mức giá trúng thầu thực tế.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: PHÂN TÍCH CHIẾN THẮNG ĐỐI THỦ TRONG GÓC GIÁM SÁT ONLINE/BESS (12 THÁNG QUA)

## 1. Kết luận chính – Điểm mới tìm được
- **Đối thủ thống lĩnh:** GE Vernova là nhà cung cấp thiết bị giám sát online (Online Monitoring) có "installed base" lớn nhất tại EVNNPT (cấp 500 kV) với giải pháp MS 3000 + Perception Server [S2][S3].
- **Mô hình trúng thầu:** Các gói thầu hiện tại thường chia tách: Gói phần cứng giám sát (GE, Qualitrol...) và gói tích hợp/SCADA (Nhà thầu EPC trong nước như Công ty CP 3C) [S2][S4]. Giá trúng thầu thực tế của từng hạng mục **CHƯA CÓ NGUỒN** công khai.
- **Cơ hội VTI:** Không cạnh tranh trực tiếp thay thế thiết bị đang chạy mà tập trung vào tích hợp dữ liệu (Data Integration) để xây dựng Digital Twin độc lập hoặc cung cấp giải pháp cho các trạm 110–220 kV chưa có hệ thống [S3].

## 2. Phân tích kỹ thuật & Đối thủ
- **GE Vernova:** Triển khai tại Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa (EVNNPT) và Thủy điện Sông Bung 4. Sử dụng thiết bị **MS 3000** (giám sát tổng quan bản thể MBA) kết hợp **Kelman DGA900**. Dữ liệu được truyền về phần mềm **Perception Server** để phân tích rủi ro (Risk Index 1–5) và dự báo [S2][S3].
- **Qualitrol:** Là đối thủ trực tiếp với hệ thống **QTMS** (chứa tối đa 196 đầu vào số, 112 rơ-le) và máy phân tích khí **Serveron TM8**. Điểm mạnh là chứng nhận **IEC 61850 Ed 2** (UCA IUG #2649), tạo rào cản kỹ thuật cao về tiêu chuẩn giao tiếp [S4][S5].
- **Nhà thầu EPC trong nước:** Công ty CP 3C đóng vai trò nhà thầu nghiệm thu, đóng điện và tích hợp hệ thống tại các dự án của EVNNPT, cho thấy xu hướng "Local Integration" [S2].

## 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
- **Chiến lược cạnh tranh:** Tránh đầu tư thay thế thiết bị cấp 500 kV đang chạy tốt. Tập trung vào:
    1.  **Lớp tích hợp (Integration Layer):** Phát triển phần mềm đọc dữ liệu từ các thiết bị đa hãng (GE, Qualitrol, Megger...) qua Modbus/DNP3/IEC 61850 để xây dựng Digital Twin độc lập [S3].
    2.  **Thị trường cấp thấp hơn:** Đánh vào trạm 110–220 kV và các nhà máy thủy điện/năng lượng tái tạo chưa có hạ tầng giám sát online chuyên sâu [S2].
- **Tuân thủ pháp lý:** Giải pháp xử lý dữ liệu phải chạy On-premise tại Việt Nam để tuân thủ Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP về dữ liệu cốt lõi/quan trọng [S1][S6].

## 4. Điều chưa xác minh & Nơi kiểm chứng
- **Giá trúng thầu:** Không tìm thấy số liệu giá cụ thể của các gói thầu GE hoặc Qualitrol tại VN.
    - *Nơi kiểm chứng:* Hệ thống mạng đấu thầu quốc gia mới (e-GP) theo Thông tư 168/2026/TT-BTC và Nghị định 349/2026/NĐ-CP [W3]. Cần truy cập trực tiếp để tìm hồ sơ mời thầu (HSMT) đã công bố kết quả.
- **Tiêu chí kỹ thuật chi tiết:** Chưa có HSMT cụ thể quy định số lượng I/O hay mức giá trần cho hạng mục giám sát online MBA 110–500 kV.
    - *Nơi kiểm chứng:* Yêu cầu bổ sung hồ sơ mời thầu gần đây từ EVN/EVNNPT hoặc các báo cáo nội bộ về thống kê sự cố [S1].

## Nguồn Internet
- [W1] ⚠️ Lịch thi đấu Bóng Đá Anh, Ý, TBN, Pháp, Đức, C1 mới nhất – 24h.com.vn (Chưa xác minh): https://www.24h.com.vn/lich-thi-dau-bong-da-c287.html
- [W2] ⚠️ Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – hoidap247.com (Chưa xác minh): https://hoidap247.com/cau-hoi/2018558
- [W3] ⚠️ Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – muasamcong.mof.gov.vn (Chưa xác minh): http://muasamcong.mof.gov.vn/
- [W4] ⚠️ Flashscore.vn:Tỉ số Bóng đá Trực tiếp, Kết quả bóng đá mới nhất – flashscore.vn (Chưa xác minh): https://www.flashscore.vn/
- [W5] ⚠️ Tổng – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/T%E1%BB%95ng

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Lịch thi đấu Bóng Đá Anh, Ý, TBN, Pháp, Đức, C1 mới nhất – https://www.24h.com.vn/lich-thi-dau-bong-da-c287.html
- [W2] Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- [W3] Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – http://muasamcong.mof.gov.vn/
- [W4] Flashscore.vn:Tỉ số Bóng đá Trực tiếp, Kết quả bóng đá mới nhất – https://www.flashscore.vn/
- [W5] Tổng – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/T%E1%BB%95ng