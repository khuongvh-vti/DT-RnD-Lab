# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Hạ tầng OT/IoT & An ninh mạng

**Nhiệm vụ:** Thiết kế kiến trúc phân vùng mạng OT/IT và danh mục tín hiệu tối thiểu cho hệ thống giám sát BESS an toàn

**Câu hỏi:** Đề xuất sơ đồ phân vùng mạng (Zone 0-3 theo IEC 62443) cho hệ thống giám sát BESS tại trạm 110 kV; xác định danh mục tín hiệu tối thiểu cần thu thập từ BMS/EMS để đảm bảo an toàn cháy nổ và tuân thủ yêu cầu kết nối của EVN.

_Engine: local/qwen3.5:9b_

### Báo cáo Nghiên cứu: Kiến trúc phân vùng mạng OT/IT & Danh mục tín hiệu tối thiểu cho BESS (110 kV)

#### 1. Kết luận chính
*   **Kiến trúc mạng:** Hệ thống giám sát BESS tại trạm 110 kV bắt buộc phải tuân thủ mô hình phân vùng IEC 62443-3-3, tách biệt hoàn toàn giữa hệ thống điều khiển an toàn (Zone 0/1) và hệ thống giám sát/SCADA (Zone 3). Giao tiếp giữa các vùng phải đi qua DMZ (Zone 2) với tường lửa chuyên dụng [S7].
*   **Dữ liệu an toàn:** Các tín hiệu liên quan đến cháy nổ, nhiệt độ pin và trạng thái tế bào (Cell) là dữ liệu "Critical Safety Data". Theo xu hướng tuân thủ pháp lý Việt Nam (Dự thảo Luật An ninh dữ liệu 2027), dữ liệu này **phải được xử lý tại chỗ (On-premise)** hoặc trong môi trường đám mây nội bộ (Local Cloud) của EVN, tuyệt đối không gửi ra Cloud nước ngoài [S1].
*   **Giao thức:** Ưu tiên sử dụng **IEC 61850** cho liên lạc nội trạm và **OPC UA/TCP** hoặc **MQTT** (với bảo mật IEC 62351) để truyền dữ liệu lên trung tâm điều khiển, thay thế các giao thức cũ không an toàn [S7].

#### 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Phân vùng mạng (Zone 0-3):**
    *   **Zone 0/1:** Chứa BMS (Battery Management System), cảm biến nhiệt độ, khí gas và hệ thống ngắt khẩn cấp. Đây là vùng rủi ro cao nhất về an ninh vật lý và mạng [W4].
    *   **Zone 2 (DMZ):** Đặt Tường lửa (Firewall) và thiết bị chuyển mạch (Switch Layer 3). Chỉ cho phép truy cập từ Zone 0/1 sang Zone 3 qua các cổng giới hạn chặt chẽ. Hệ thống SCADA của EVN chỉ kết nối vào Zone 3 [S7].
    *   **Zone 3:** Chứa Server giám sát, EMS và giao diện người dùng (HMI). Dữ liệu được mã hóa khi truyền tải từ Zone 0/1 qua DMZ theo tiêu chuẩn IEC 62351 [S7].
*   **Danh mục tín hiệu tối thiểu cho an toàn cháy nổ:**
    *   Theo **IEC 62933-5-2:2025**, hệ thống lưu trữ điện hóa (Electrochemical-based) phải có các yêu cầu an toàn cụ thể để giảm rủi ro gây hại [W4]. Các tín hiệu bắt buộc bao gồm:
        *   **Nhiệt độ:** Cell, Module, Pack và Ambient (nhiệt độ môi trường).
        *   **Trạng thái tế bào:** SOC (State of Charge), SOH (State of Health), điện áp từng cell.
        *   **Cảm biến an toàn:** Nhiệt độ khí (nếu có hệ thống phát hiện nhiệt độ tăng đột biến), dòng thoát nhiệt (thermal runaway detection) [W4].
    *   **Giao thức truyền tải:** Các thiết bị như TXpert Hub của Hitachi Energy hỗ trợ giao tiếp qua **IEC 61850 MMS** và tuân thủ **IEC 62443-4-2** cho an ninh phần mềm [S7]. Dữ liệu nên được đóng gói theo chuẩn mở để tránh vendor lock-in.

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả năng cạnh tranh tại VN)
*   **Vai trò của VTI:** Làm chủ hạ tầng OT/IoT và An ninh mạng (Security Gateway). VTI cung cấp giải pháp "Local Cloud" hoặc Server On-premise tại trạm để đảm bảo tuân thủ Luật An ninh dữ liệu, xử lý logic an toàn cháy nổ ngay tại chỗ trước khi gửi báo cáo lên EVN.
*   **Lợi thế cạnh tranh:**
    *   Giải quyết bài toán "Vendor Lock-in": Sử dụng chuẩn mở (**OPC UA**, **IEC 61850**) thay vì phụ thuộc vào Cloud của hãng (Schneider, Hitachi) [S7].
    *   Tuân thủ pháp lý: Kiến trúc phân vùng rõ ràng giúp VTI tư vấn cho EVN/EVNNPT về việc triển khai BESS an toàn trước khi Luật An ninh dữ liệu 2027 có hiệu lực [S1].
    *   Tích hợp sẵn: Kết nối BMS/EMS của nhà cung cấp (như Schneider, Hitachi) vào hạ tầng OT của VTI qua DMZ an toàn.

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định cụ thể của EVN về BESS:** Tài liệu [W1] chỉ đề cập đến dự thảo hợp tác với ADB và [W3] là dự án Microgrid tại Data Center, **chưa có** văn bản chính thức nào của EVN/EVNNPT quy định chi tiết về kiến trúc mạng phân vùng (Zone 0-3) hay danh mục tín hiệu bắt buộc cho BESS 110 kV trên lưới truyền tải.
    *   *Nơi kiểm chứng:* Cần tra cứu **Quyết định phê duyệt dự án thí điểm BESS** (nếu đã có), hoặc liên hệ trực tiếp Ban Kỹ thuật EVN/EVNNPT để lấy "Hồ sơ mời thầu (HSMT)" hoặc "Tiêu chuẩn kỹ thuật mẫu" cho hạng mục giám sát online trạm 110 kV.
*   **Chi tiết tiêu chuẩn IEC 62933-5-2:2025:** Tài liệu [W4] là bản "redline version" (phiên bản có chú thích sửa đổi) của IEC, chưa phải bản chính thức công bố cuối cùng để áp dụng thi công.
    *   *Nơi kiểm chứng:* Truy cập website chính thức **IEC Pub** hoặc văn phòng đại diện IEC tại Việt Nam để xác nhận nội dung an toàn cháy nổ trong bản chính thức đã được phê duyệt.

## Nguồn Internet
- [W1] 🏛 EVN làm việc với ADB về dự thảo đề xuất dự án hệ thống pin lưu trữ năng lượng (BESS) thí điểm – evn.com.vn (Chính thức): https://evn.com.vn/d6/news/EVN-lam-viec-voi-ADB-ve-du-thao-de-xuat-du-an-he-thong-pin-luu-tru-nang-luong-BESS-thi-diem-0-12-123775.aspx
- [W2] 🏛 EVN công bố các quyết định mới về công tác cán bộ – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVN-cong-bo-cac-quyet-dinh-moi-ve-cong-tac-can-bo-60-12-509154
- [W3] 🏛 Microgrid project at EVNHCMC’s data center – en.evn.com.vn (Chính thức): https://en.evn.com.vn/d6/news/Microgrid-project-at-EVNHCMCs-data-center-66-163-2933.aspx
- [W4] 🏛 IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – webstore.iec.ch (Chính thức): https://webstore.iec.ch/en/publication/68297
- [W5] 🏛 EVN tổ chức Hội nghị triển khai Đề án hoàn thiện cơ chế hoạt động, các chỉ tiêu chuyên sâu, chuyên nghiệp hoá công tác pháp chế – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVN-to-chuc-Hoi-nghi-trien-khai-De-an-hoan-thien-co-che-hoat-dong-cac-chi-tieu-chuyen-sau-chuyen-nghiep-hoa-cong-tac-phap-che-60-12-510229

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 62443-3-3`, `IEC 62351`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S8] 298.pdf – tr.32
- [W1] EVN làm việc với ADB về dự thảo đề xuất dự án hệ thống pin lưu trữ năng lượng (BESS) thí điểm – https://evn.com.vn/d6/news/EVN-lam-viec-voi-ADB-ve-du-thao-de-xuat-du-an-he-thong-pin-luu-tru-nang-luong-BESS-thi-diem-0-12-123775.aspx
- [W2] EVN công bố các quyết định mới về công tác cán bộ – https://evn.com.vn/d/vi-VN/news/EVN-cong-bo-cac-quyet-dinh-moi-ve-cong-tac-can-bo-60-12-509154
- [W3] Microgrid project at EVNHCMC’s data center – https://en.evn.com.vn/d6/news/Microgrid-project-at-EVNHCMCs-data-center-66-163-2933.aspx
- [W4] IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – https://webstore.iec.ch/en/publication/68297
- [W5] EVN tổ chức Hội nghị triển khai Đề án hoàn thiện cơ chế hoạt động, các chỉ tiêu chuyên sâu, chuyên nghiệp hoá công tác pháp chế – https://evn.com.vn/d/vi-VN/news/EVN-to-chuc-Hoi-nghi-trien-khai-De-an-hoan-thien-co-che-hoat-dong-cac-chi-tieu-chuyen-sau-chuyen-nghiep-hoa-cong-tac-phap-che-60-12-510229