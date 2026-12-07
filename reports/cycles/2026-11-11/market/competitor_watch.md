# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Theo dõi đối thủ & đối tác

**Nhiệm vụ:** Phân tích chiến thắng đối thủ trong các gói giám sát online/BESS gần đây

**Câu hỏi:** Tổng hợp danh sách 5-10 nhà thầu (trong nước & quốc tế) vừa trúng thầu các gói 'Online Monitoring' hoặc 'BESS' tại Việt Nam trong 6 tháng qua, kèm cấu hình giải pháp đề xuất và mức giá trúng thầu.

_Engine: local/qwen3.5:9b_

# Báo cáo: Phân tích chiến thắng đối thủ trong gói giám sát online/BESS (6 tháng gần nhất)

## 1. Kết luận chính – Điểm mới tìm được
Dựa trên dữ liệu hiện có, **CHƯA CÓ NGUỒN** xác nhận danh sách cụ thể 5-10 nhà thầu vừa trúng thầu các gói "Online Monitoring" hoặc "BESS" tại Việt Nam trong 6 tháng qua kèm mức giá trúng thầu. Các nguồn [W#] (vpa.com.vn, Wikipedia, Rung.vn) chỉ là trang tổng hợp hoặc từ điển, không cung cấp dữ liệu đấu thầu thực tế.

Tuy nhiên, có bằng chứng xác thực về việc triển khai thành công các giải pháp giám sát online tại EVNNPT và một số nhà máy thủy điện trong giai đoạn trước đó (2024-2026), cho thấy xu hướng thị trường đang chuyển dịch từ mua thiết bị đơn lẻ sang tích hợp hệ thống tổng thể.

## 2. Phân tích kỹ thuật & Đối thủ tiềm năng
Dựa trên các dự án đã triển khai và hồ sơ thầu tham chiếu, các đối thủ chính và giải pháp của họ được xác định như sau:

*   **GE Vernova (Đối thủ Quốc tế - Đã thắng thầu):**
    *   **Dự án:** Trang bị giám sát tổng quan MBA 500 kV tại Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa; Thủy điện Sông Bung 4 [S2][S3].
    *   **Giải pháp:** Hệ thống **MS 3000** (giám sát tổng quan bản thể) kết hợp với **Kelman DGA900** (phân tích khí dầu). Phần mềm trung tâm là **Perception™ Fleet Server** để quản lý đội máy [S2][S3].
    *   **Điểm mạnh:** Đã có "installed base" (cơ sở hạ tầng đã lắp đặt) tại EVNNPT cấp 500 kV, lợi thế tích hợp dữ liệu từ các dự án trước.

*   **Qualitrol (Đối thủ Quốc tế - Giải pháp thay thế):**
    *   **Sản phẩm:** Hệ thống **QTMS** (giám sát MBA module) và máy phân tích khí **Serveron® TM8**.
    *   **Tính năng:** Hỗ trợ tới 196 đầu vào số, giám sát DGA online bằng sắc ký khí (GC), nhiệt độ sợi quang, PD. Có chứng nhận **IEC 61850 Ed 2** (UCA IUG #2649) [S4][S5].
    *   **Vị thế:** Là đối thủ trực tiếp về phần cứng giám sát tích hợp cao cấp.

*   **Maschinenfabrik Reinhausen (Đối thủ Quốc tế - Giải pháp điều khiển):**
    *   **Sản phẩm:** Hệ thống **ETOS®** (Embedded Transformer Operating System) kết hợp cảm biến **MSENSE®**.
    *   **Tính năng:** Tích hợp giám sát, điều khiển OLTC và làm mát trong một hệ thống duy nhất, độc lập hãng MBA [S8].

*   **Nhà thầu tích hợp trong nước (Đối tác/Đối thủ):**
    *   **Công ty CP 3C:** Được ghi nhận là nhà thầu nghiệm thu và đóng điện bộ cuối cùng cho dự án MS 3000 tại Hiệp Hòa do EVNNPT giao [S2]. Đây là đối tác triển khai quan trọng.

*   **TTECH:** Đã chào bán thiết bị Dynamic Ratings (đánh giá tải động) nhưng chưa thấy thông tin trúng thầu cụ thể trong kho dữ liệu hiện có [S2].

*Lưu ý:* Các nguồn tài liệu kỹ thuật [S1]-[S8] và internet [W#] **không cung cấp** con số giá trúng thầu cụ thể (VND/USD) hay tên các nhà thầu khác ngoài 3C, GE Vernova.

## 3. Ý nghĩa cho VTI (Chiến lược & Khả năng cạnh tranh tại VN)
*   **Cơ hội:** Thị trường đang mở rộng từ cấp 500 kV xuống các trạm 110–220 kV và nhà máy điện mới, nơi GE chưa phủ sóng hoàn toàn [S2]. VTI có cơ hội cung cấp giải pháp "Digital Twin" độc lập hoặc tích hợp dữ liệu từ thiết bị của đối thủ (Modbus/DNP3/IEC 61850) thay vì cạnh tranh trực tiếp về phần cứng cảm biến đắt tiền.
*   **Rào cản pháp lý:** Dữ liệu vận hành MBA có thể được xếp vào "dữ liệu quan trọng" hoặc "cốt lõi" theo Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP. Giải pháp xử lý trên Cloud nước ngoài (như Siemens Sensformer, GE Perception cloud) sẽ gặp rủi ro tuân thủ nếu không có đánh giá tác động [S1][S6]. VTI cần nhấn mạnh giải pháp **On-premise/Local** để cạnh tranh về mặt an ninh dữ liệu.
*   **Tiêu chuẩn kỹ thuật:** Các gói thầu sẽ yêu cầu chứng nhận **IEC 61850 Ed 2** và khả năng tích hợp giao thức IEC 61850, DNP3 [S4][S5]. VTI cần đảm bảo phần mềm đáp ứng các tiêu chuẩn này để đủ điều kiện hồ sơ.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Danh sách trúng thầu 6 tháng qua:** Chưa có dữ liệu cụ thể về tên nhà thầu và giá trị gói thầu trong 6 tháng gần nhất.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp trang đấu thầu của **VPA** (https://vpa.com.vn/) hoặc cổng thông tin mua bán công thương **muasamcong.gov.vn**, lọc từ khóa "giám sát online", "Digital Twin", "BESS".
*   **Giá trúng thầu:** Không tìm thấy số liệu giá trong các tài liệu kỹ thuật [S#].
    *   *Nơi kiểm chứng:* Báo cáo tổng kết dự án của EVNNPT hoặc các bài báo phân tích chi phí trên tạp chí chuyên ngành (ví dụ: tapchicongthuong.vn).
*   **Tiêu chuẩn dữ liệu quan trọng:** Cần xác nhận danh mục cụ thể do Thủ tướng ban hành có bao gồm "dữ liệu vận hành hệ thống điện" hay không.
    *   *Nơi kiểm chứng:* Văn phòng Chính phủ, Bộ Công Thương để đối chiếu với Nghị định 165/2025/NĐ-CP và Danh mục dữ liệu quan trọng/cốt lõi.

## Nguồn Internet
- [W1] ⚠️ Công ty Đấu giá Hợp danh Việt Nam – vpa.com.vn (Chưa xác minh): https://vpa.com.vn/
- [W2] ⚠️ Tổng – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/T%E1%BB%95ng
- [W3] ⚠️ Tổng là gì, Nghĩa của từ Tổng | Từ điển Việt - Việt - Rung.vn – rung.vn (Chưa xác minh): https://www.rung.vn/dict/vn_vn/T%E1%BB%95ng
- [W4] ⚠️ Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – hoidap247.com (Chưa xác minh): https://hoidap247.com/cau-hoi/2018558
- [W5] ⚠️ Top 12+ cách tính tổng trong Excel chính xác nhất kèm ví dụ – kingofficehcm.com (Chưa xác minh): https://kingofficehcm.com/cac-cach-tinh-tong-trong-excel/

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [W1] Công ty Đấu giá Hợp danh Việt Nam – https://vpa.com.vn/
- [W2] Tổng – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/T%E1%BB%95ng
- [W3] Tổng là gì, Nghĩa của từ Tổng | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/T%E1%BB%95ng
- [W4] Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- [W5] Top 12+ cách tính tổng trong Excel chính xác nhất kèm ví dụ – https://kingofficehcm.com/cac-cach-tinh-tong-trong-excel/