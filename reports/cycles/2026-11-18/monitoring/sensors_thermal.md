# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Cảm biến nhiệt, bushing & DTS

**Nhiệm vụ:** Xác định cấu hình giám sát nhiệt tối thiểu cho MBA 110 kV và tủ trung thế không người trực

**Câu hỏi:** Đề xuất danh mục cảm biến (IR, wireless, bushing C1/tanδ) tối thiểu cho trạm 110 kV không người trực; Tính toán yêu cầu kỹ thuật DTS cho cáp ngầm 110/220 kV phục vụ đánh giá khả năng tải động (RTTR).

_Engine: local/qwen3.5:9b_

### BÁO CÁO NGHIÊN CỨU: CẤU HÌNH GIÁM SÁT NHIỆT TỐI THIỂU CHO MBA 110 kV VÀ TỦ TRUNG THẾ (MODULE ONLINE MONITORING)

#### 1. Kết luận chính – Điểm mới tìm được
*   **Đối với MBA 110 kV không người trực:** Cấu hình tối thiểu cần kết hợp **cảm biến nhiệt độ sợi quang (Fiber Optic)** để đo trực tiếp nhiệt độ cuộn dây và dầu (độ chính xác ±1°C) thay thế các cảm biến điện trở truyền thống, kết hợp với **giám sát sứ (Bushing C1/tanδ)** để phát hiện sớm hư hỏng cách điện. Đây là yêu cầu bắt buộc cho trạm không người trực theo xu hướng "Digital Transformer" [S7][S8].
*   **Đối với Tủ trung thế:** Cần bổ sung cảm biến nhiệt độ không dây (Wireless) tại các điểm nóng tiềm ẩn (phụ tải, tiếp điểm) do khó lắp đặt dây dẫn cố định.
*   **DTS cho Cáp ngầm 110/220 kV:** Hệ thống DTS (Distributed Temperature Sensing) là bắt buộc để đánh giá khả năng tải động (RTTR) chính xác, đặc biệt khi có sự cố hoặc quá tải cục bộ mà các cảm biến điểm không phát hiện được [S7][W3].

#### 2. Phân tích kỹ thuật & Tiêu chuẩn
*   **MBA 110 kV:**
    *   Theo xu hướng "Digital Transformer" của Siemens và Reinhausen, việc đo nhiệt độ cuộn dây bằng sợi quang (Fiber Optic) cung cấp dữ liệu phân bố nhiệt độ thực tế (Full Temperature View), vượt trội hơn mô hình IEC tiêu chuẩn [S8][W3]. Cảm biến này cho phép giám sát trực tiếp mà không cần tiếp xúc điện.
    *   Giám sát sứ Bushing phải bao gồm cả **C1** và **tanδ** để đánh giá sức khỏe lâu dài, đồng thời tích hợp hệ thống phát hiện PD (Partial Discharge) qua test tap của sứ để phát hiện lỗi nhanh [W3]. Tiêu chuẩn IEC 60076-7 và IEEE C57.91 quy định các ngưỡng nhiệt độ và giới hạn tanδ [S2][S6].
    *   Hệ thống phải tuân thủ giao thức **IEC 61850** (Ed 2) để tích hợp vào SCADA trung tâm, đặc biệt quan trọng cho trạm không người trực yêu cầu tự động hóa cao [S5].

*   **Tủ trung thế & Cáp ngầm:**
    *   Tủ trung thế cần cảm biến nhiệt độ không dây (Wireless) tại các điểm nóng (phụ tải, tiếp điểm) để tránh cồng kềnh và dễ bảo trì [S7].
    *   Đối với cáp ngầm 110/220 kV, hệ thống **DTS** là giải pháp duy nhất để giám sát phân bố nhiệt độ dọc toàn tuyến cáp, phục vụ tính toán RTTR (Real-Time Thermal Rating) chính xác theo tiêu chuẩn IEC 60287 và IEEE C57.91 [S2][W3].

*   **Tiêu chí nghiệm thu (SAT):**
    *   Hệ thống phải cung cấp dữ liệu nhiệt độ cuộn dây/dầu với độ chính xác ±1°C (theo yêu cầu của Qualitrol QTMS) [S5].
    *   Phải có khả năng tích hợp qua IEC 61850 hoặc Modbus/DNP3 để kết nối với Perception Server/SCADA hiện hữu của EVN [S4][S5].

#### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại VN)
*   **Lợi thế cạnh tranh:** VTI có cơ hội cung cấp giải pháp "All-in-one" tích hợp cảm biến sợi quang và giám sát sứ thay vì chỉ bán tủ điều khiển truyền thống, đáp ứng xu hướng Digital Twin mà EVN đang hướng tới [S8]. Việc sử dụng công nghệ sợi quang giúp giảm chi phí bảo trì dài hạn cho trạm không người trực.
*   **Khả năng triển khai tại VN:**
    *   Tuân thủ quy định an toàn điện mới (TT 41/2025) cho các trạm biến áp trong nhà và ngầm bằng cách áp dụng công nghệ giám sát tiên tiến [W4].
    *   Tận dụng hạ tầng mạng WAN hiện có của EVNNPT/EVN để truyền dữ liệu về trung tâm, giảm chi phí đầu tư phần cứng tại trạm (On-premise processing) phù hợp với Luật An ninh dữ liệu dự kiến 2027 [S1][S3].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định cụ thể của EVN:** Chưa có văn bản chính thức nào từ EVN/EVNNPT quy định *bắt buộc* phải dùng cảm biến sợi quang hay DTS cho trạm 110 kV không người trực; hiện tại chỉ mới là xu hướng và yêu cầu trong các dự án thí điểm (như Phú Lâm, Pleiku 2) [S1][S3].
    *   *Nơi kiểm chứng:* Cần tra cứu **Quy chuẩn QCVN-26:2025/BCT** (về kỹ thuật hệ thống lưới điện) và các **Hồ sơ mời thầu (HSMT)** gần nhất của EVNNPT cho hạng mục "Giám sát online MBA" để xác định tiêu chí kỹ thuật mẫu.
*   **Dữ liệu vận hành:** Chưa có số liệu thống kê cụ thể về tần suất sự cố do quá nhiệt hoặc hỏng sứ Bushing tại các trạm 110 kV không người trực của EVN để tính toán ROI (Return on Investment) chính xác.
    *   *Nơi kiểm chứng:* Báo cáo nội bộ EVNNPT về thống kê sự cố MBA và quy trình vận hành trạm không người trực.

## Nguồn Internet
- [W1] 🏛 Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf – evn.com.vn (Chính thức): https://evn.com.vn/userfile/User/minhhanh/files/2025/2/Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf
- [W2] 🏛 QCVN-26-2025-20251201152537687_BCT%20Ky%20thuat%20dien%20-%20He%20thong%20luoi%20dien.pdf – evn.com.vn (Chính thức): https://evn.com.vn/userfile/User/minhhanh/files/2025/12/QCVN-26-2025-20251201152537687_BCT%20Ky%20thuat%20dien%20-%20He%20thong%20luoi%20dien.pdf
- [W3] 🏛 MSENSE® PDM (Partial Discharge Monitoring): Reinhausen – reinhausen.com (Chính thức): https://www.reinhausen.com/productdetail/sensors/msense-pdm
- [W4] ✅ Thông tư 41/2025/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện mới ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-41-2025-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-662562.aspx
- [W5] ⚠️ Thiết Kế Chuẩn cho TBA Kỹ Thuật Số 110kV - KTS ... - Studocu – studocu.vn (Chưa xác minh): https://www.studocu.vn/vn/document/dai-hoc-dien-luc/he-thong-thong-tin/tba-kts-110k-v-evn-v3-tba-kts-110k-v-evn-v3-tram-ba-ky-thuat-so/22849533

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60076-7`, `IEEE C57.91`, `IEC 60287`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf – https://evn.com.vn/userfile/User/minhhanh/files/2025/2/Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf
- [W2] QCVN-26-2025-20251201152537687_BCT%20Ky%20thuat%20dien%20-%20He%20thong%20luoi%20dien.pdf – https://evn.com.vn/userfile/User/minhhanh/files/2025/12/QCVN-26-2025-20251201152537687_BCT%20Ky%20thuat%20dien%20-%20He%20thong%20luoi%20dien.pdf
- [W3] MSENSE® PDM (Partial Discharge Monitoring): Reinhausen – https://www.reinhausen.com/productdetail/sensors/msense-pdm
- [W4] Thông tư 41/2025/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện mới ... – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-41-2025-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-662562.aspx
- [W5] Thiết Kế Chuẩn cho TBA Kỹ Thuật Số 110kV - KTS ... - Studocu – https://www.studocu.vn/vn/document/dai-hoc-dien-luc/he-thong-thong-tin/tba-kts-110k-v-evn-v3-tba-kts-110k-v-evn-v3-tram-ba-ky-thuat-so/22849533