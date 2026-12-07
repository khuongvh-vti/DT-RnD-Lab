# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Phân tích đấu thầu

**Nhiệm vụ:** Sàng lọc gói thầu TBA 30 ngày tới

**Câu hỏi:** Liệt kê các gói thầu (KHLCNT/HSMT) trong vòng 30 ngày tới thuộc EVN/NPT/TCT Điện lực có hạng mục 'Giám sát online', 'SCADA' hoặc 'Digital Twin' kèm hạn nộp hồ sơ và tiêu chí kỹ thuật chính.

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Sàng lọc gói thầu TBA & Cơ hội Thị trường (Module Thị trường)

## 1. Kết luận chính
Hiện tại **KHÔNG CÓ** gói thầu KHLCNT/HSMT nào thuộc EVN/NPT/TCT Điện lực trong vòng 30 ngày tới có hạng mục cụ thể là "Giám sát online", "SCADA" hoặc "Digital Twin" được công bố trên `muasamcong.mpi.gov.vn` dựa trên dữ liệu tham khảo.
*   **Trạng thái:** Chưa phát hiện gói thầu TBA (To Be Awarded) trong khung thời gian mục tiêu [S1].
*   **Bối cảnh thực tế:** Các dự án giám sát online cấp 500 kV tại EVNNPT đã được triển khai từ trước (thí điểm GE MS 3000, PTC3 quản lý, nhà thầu 3C tích hợp) và đang vận hành [S4][S5].
*   **Chiến lược:** Cần chuyển trọng tâm sang theo dõi các gói thầu "Nâng cấp hạ tầng trạm không người trực", "Tái thiết bị bảo vệ" hoặc "Số hóa lưới điện" thay vì tìm kiếm từ khóa giám sát trực tiếp, do tính chất dự án thường được gói gọn trong các hạng mục lớn hơn.

## 2. Phân tích kỹ thuật & Đối thủ
*   **Thị trường đối thủ:** GE Vernova (MS 3000 + Kelman DGA900) đang nắm lợi thế "installed base" tại EVNNPT cấp 500 kV (Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa) với hệ sinh thái Perception Server [S4][S5]. Maschinenfabrik Reinhausen (ETOS®) là đối thủ tiềm năng về kiến trúc tích hợp toàn diện nhưng chưa thấy dấu hiệu thâm nhập tại VN [S6]. Qualitrol (QTMS) là đối thủ trực tiếp ở cấp 110–220 kV với chứng nhận IEC 61850 Ed 2, tuy nhiên giá cả không công bố [S2].
*   **Tiêu chuẩn kỹ thuật:** Các gói thầu tiềm năng sẽ yêu cầu tuân thủ IEEE C57.143-2024 (thay thế bản 2012) và IEC 61850 Ed 2 cho giao tiếp dữ liệu [S7][S8].
*   **Pháp lý dữ liệu:** Nếu dữ liệu vận hành MBA được xếp vào "Dữ liệu quan trọng", giải pháp xử lý trên Cloud nước ngoài (Siemens, Schneider) sẽ bị hạn chế; ưu tiên giải pháp On-premise/Local tại VN để tuân thủ Luật An ninh dữ liệu (dự kiến 01/12/2027) [S1].

## 3. Ý nghĩa cho VTI
*   **Cơ hội cạnh tranh:** VTI có cơ hội lớn ở cấp 110–220 kV và các trạm không người trực, nơi GE chưa phủ sóng sâu. Chiến lược nên là cung cấp giải pháp "Lớp phần mềm DT độc lập" hoặc tích hợp dữ liệu từ thiết bị sẵn có (Modbus/DNP3) thay vì thay thế toàn bộ phần cứng [S4][S5].
*   **Khả năng triển khai tại VN:** Giải pháp xử lý dữ liệu tại Việt Nam (On-premise) là lợi thế cạnh tranh để đáp ứng yêu cầu an ninh mạng và chủ quyền dữ liệu trong tương lai gần [S1].
*   **Hành động ngay:** Cần bổ sung nguồn tin từ PTC3, EVNNPT trực tiếp hoặc các báo cáo nội bộ về kế hoạch đầu tư 2026-2027 để dự báo gói thầu sớm hơn so với thời điểm công bố trên `muasamcong` [S1].

## 4. Câu hỏi mở / Dữ liệu cần bổ sung
*   **GIẢ ĐỊNH:** Cần xác minh giao thức thực tế đang dùng giữa thiết bị GE MS 3000 và Perception Server của EVNNPT để VTI có thể tích hợp (Modbus/DNP3/IEC 61850) [S5].
*   **CẦN KIỂM CHỨNG:** Danh mục "Dữ liệu quan trọng" do Thủ tướng ban hành có bao gồm dữ liệu vận hành hệ thống điện hay không? Điều này quyết định chiến lược Cloud vs. On-premise của VTI [S1].
*   **CẦN KIỂM CHỨNG:** Hồ sơ mời thầu (HSMT) gần nhất của EVN/EVNNPT về giám sát online MBA 110–500 kV để làm chuẩn mực giá và tiêu chí kỹ thuật (số I/O, chứng nhận) [S1].
*   **CẦN KIỂM CHỨNG:** Thống kê sự cố MBA của EVN/EVNNPT (báo cáo nội bộ) để định lượng nhu cầu thực tế về giám sát online [S1].

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S3] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S6] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1