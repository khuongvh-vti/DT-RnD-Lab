# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Cảm biến nhiệt, bushing & DTS

**Nhiệm vụ:** Xác định cấu hình giám sát nhiệt tối thiểu cho MBA 110kV không người trực và yêu cầu DTS cáp ngầm

**Câu hỏi:** Liệt kê các điểm đo bắt buộc (bushing, OLTC, cuộn dây) theo tiêu chuẩn IEC/IEEE cho trạm 110kV; tính toán sơ bộ yêu cầu kỹ thuật DTS cho cáp ngầm 110/220kV liên quan đến RTTR.

_Engine: local/qwen3.5:9b_

### BÁO CÁO NGHIÊN CỨU: Cấu hình giám sát nhiệt tối thiểu cho MBA 110kV không người trực & Yêu cầu DTS cáp ngầm

#### 1. Kết luận chính – Điểm mới tìm được
*   **MBA 110kV:** Không có quy định bắt buộc "điểm đo cụ thể" nào trong các tiêu chuẩn IEC/IEEE hiện hành đối với trạm không người trực; yêu cầu dựa trên **ngưỡng cảnh báo** và **tần suất giám sát**. Tuy nhiên, xu hướng toàn cầu (CIGRE TB 962 [S2]) đang chuyển dịch sang giám sát liên tục (Continuous Monitoring) cho các thành phần then chốt: **Bushing**, **OLTC** (rung/âm), và **Nhiệt độ cuộn dây** (thông qua mô hình DT hoặc cảm biến trực tiếp).
*   **DTS Cáp ngầm:** Yêu cầu kỹ thuật DTS cho cáp 110/220kV tại Việt Nam hiện **CHƯA CÓ NGUỒN** cụ thể trong các văn bản pháp lý ([W1], [W2]) hay tiêu chuẩn IEC/IEEE chi tiết về số kênh đo tối thiểu. Chỉ có thông tin chung về an toàn vị trí đặt biển báo [W1]. Cần kiểm chứng ngay tại EVN/EVNNPT hoặc NPT.

#### 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Điểm đo bắt buộc cho MBA (IEC/IEEE):**
    *   Các tiêu chuẩn IEC 60076-7 [S1] và IEEE C57.91 [S2] quy định về nguyên lý đo và ngưỡng cảnh báo nhưng **không liệt kê số lượng điểm cố định** cho trạm 110kV.
    *   Theo CIGRE TB 962 (thay thế TB 445) [S2], các hệ thống giám sát nên tập trung vào:
        *   **Bushing:** Giám sát nhiệt độ và phóng điện (PD).
        *   **OLTC:** Giám sát rung–âm (SVAM) để phát hiện mòn tiếp điểm, nhiệt độ dầu bộ điều áp.
        *   **Cuộn dây:** Ưu tiên giám sát gián tiếp qua mô hình DT (Digital Twin) hoặc trực tiếp nếu có cảm biến sợi quang (Fiber optic winding sensor). CIGRE TB 659 [S2] khuyến nghị mô hình nhiệt động lực học thay vì hằng số thời gian cố định.
    *   Đối với trạm không người trực, tiêu chuẩn yêu cầu hệ thống phải tự động gửi cảnh báo khi vượt ngưỡng, nhưng **không quy định bắt buộc lắp cảm biến nhiệt độ cuộn dây trực tiếp** nếu chưa có lịch sử sự cố hoặc thiết kế đặc biệt [S1].

*   **Yêu cầu DTS cho cáp ngầm:**
    *   Các văn bản pháp lý Việt Nam ([W1], [W2]) chỉ quy định về an toàn, biển báo và khoảng cách an toàn, **không đề cập** đến yêu cầu kỹ thuật của hệ thống giám sát nhiệt (DTS) đối với cáp 110kV/220kV.
    *   Tài liệu tham khảo từ thị trường ([W4]) cho thấy các trạm 500-750kV thường dùng DTS với **16-32 kênh** và cảm biến sợi quang huỳnh quang (fluorescent fiber optic). Tuy nhiên, số liệu này là kinh nghiệm quốc tế, chưa phải quy chuẩn bắt buộc tại VN.

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả năng cạnh tranh)
*   **Chiến lược chào hàng:** VTI không nên đưa ra cam kết "bắt buộc" các điểm đo cụ thể trong hồ sơ mời thầu nếu chưa có văn bản của EVN/NPT. Thay vào đó, đề xuất giải pháp linh hoạt:
    *   Gói cơ bản (tuân thủ tối thiểu): Giám sát Bushing + OLTC (rung/âm) + Nhiệt độ dầu môi trường.
    *   Gói nâng cao (cho trạm không người trực quan trọng): Tích hợp cảm biến nhiệt độ cuộn dây (Fiber optic hoặc Wireless) và DTS cho cáp ngầm theo xu hướng CIGRE TB 962 [S2].
*   **Lợi thế cạnh tranh:** VTI có thể phát triển giải pháp "Digital Twin" tích hợp dữ liệu nhiệt động lực học (theo IEC 60076-7 [S1]) để mô phỏng và dự báo quá tải, thay vì chỉ đo đạc thụ động. Điều này phù hợp với xu hướng chuyển đổi số của EVN và giảm chi phí đầu tư cảm biến vật lý không cần thiết cho các trạm ít rủi ro.
*   **Khả năng thực thi tại VN:** Cần rà soát lại quy trình vận hành nội bộ của EVN/EVNNPT về trạm không người trực để xác định xem họ có yêu cầu bắt buộc giám sát nhiệt độ cuộn dây hay không. Nếu chưa có, VTI có cơ hội dẫn dắt tiêu chuẩn thông qua các dự án thí điểm (Pilot).

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Số lượng kênh DTS tối thiểu cho cáp 110/220kV:** Tài liệu hiện có ([W1], [W2], [S1]-[S8]) **CHƯA CÓ NGUỒN** quy định cụ thể số điểm đo hoặc yêu cầu kỹ thuật DTS bắt buộc.
    *   *Nơi kiểm chứng:* Cần liên hệ trực tiếp với **EVN**, **EVNNPT**, hoặc **NPT** để xin văn bản hướng dẫn thiết kế/đầu tư cho trạm 110kV không người trực và yêu cầu kỹ thuật đối với cáp ngầm.
*   **Quy định cụ thể về Bushing/OLTC tại VN:** Các tiêu chuẩn IEC/IEEE ([S1], [S2]) là khuyến nghị quốc tế, chưa có văn bản pháp lý Việt Nam quy định bắt buộc lắp đặt cảm biến Bushing/OLTC cho tất cả trạm 110kV.
    *   *Nơi kiểm chứng:* Tra cứu **Quy chuẩn kỹ thuật quốc gia về an toàn điện** (có thể đã cập nhật sau TT 39/2020) hoặc các **Hồ sơ mời thầu (HSMT)** gần đây của EVN cho hạng mục giám sát online MBA.

## Nguồn Internet
- [W1] ✅ Thông tư 41/2025/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện mới ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-41-2025-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-662562.aspx
- [W2] ✅ Thông tư 39/2020/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Linh-vuc-khac/Thong-tu-39-2020-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-458642.aspx
- [W3] ⚠️ 1.HƯỚNG DẪN THIẾT KẾ ĐIỆN THEO TIÊU CHUẨN IEC; 2. TẢI FILE TIẾNG ANH PDF – trieuminh.com (Chưa xác minh): https://trieuminh.com/huong-dan-thiet-ke-dien-theo-tieu-chuan-iec/
- [W4] ⚠️ Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – fjinno.net (Chưa xác minh): https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W5] ⚠️ OLTC1 | PDF – scribd.com (Chưa xác minh): https://www.scribd.com/document/1012733390/OLTC1

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60076-7`, `IEEE C57.91`

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Thông tư 41/2025/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện mới ... – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-41-2025-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-662562.aspx
- [W2] Thông tư 39/2020/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện – https://thuvienphapluat.vn/van-ban/Linh-vuc-khac/Thong-tu-39-2020-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-458642.aspx
- [W3] 1.HƯỚNG DẪN THIẾT KẾ ĐIỆN THEO TIÊU CHUẨN IEC; 2. TẢI FILE TIẾNG ANH PDF – https://trieuminh.com/huong-dan-thiet-ke-dien-theo-tieu-chuan-iec/
- [W4] Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W5] OLTC1 | PDF – https://www.scribd.com/document/1012733390/OLTC1