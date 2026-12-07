# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Đấu nối lưới & NLTT

**Nhiệm vụ:** Rà soát yêu cầu kỹ thuật đấu nối BESS 110 kV vào lưới EVN và dịch vụ phụ trợ

**Câu hỏi:** Liệt kê các quy chuẩn kỹ thuật (QCVN, QĐ của EVN) về kết nối BESS 110 kV; xác định danh mục tín hiệu SCADA/EMS bắt buộc để tham gia thị trường điện (điều độ tần số, dự phòng công suất) và yêu cầu giao tiếp IEC 61850-7-420 với trung tâm điều độ [S#][W#].

_Engine: local/qwen3.5:9b_

**BÁO CÁO NGHIÊN CỨU: YÊU CẦU KỸ THUẬT ĐẤU NỐI BESS 110 kV VÀ DỊCH VỤ PHỤ TRỢ (GĐ1)**

### 1. Kết luận chính – Điểm mới tìm được
- **Quy chuẩn đấu nối:** Hiện tại chưa có văn bản QCVN hay Quyết định cụ thể của EVN/EVNPT quy định chi tiết kỹ thuật đấu nối BESS 110 kV vào lưới truyền tải trong kho dữ liệu [S#] và nguồn web công khai [W#]. Các yêu cầu hiện hành chủ yếu dựa trên **Quy hoạch điện VIII điều chỉnh** (nêu vai trò chiến lược) và các tiêu chuẩn quốc tế (**IEEE 1547, IEC 61850**) đang được áp dụng tham chiếu hoặc trong giai đoạn xây dựng quy định mới.
- **Dịch vụ phụ trợ:** BESS tại Việt Nam được kỳ vọng cung cấp dịch vụ **Điều tần nhanh (Frequency Regulation)** và **Dự phòng công suất quay** để bù đắp sự thiếu hụt quán tính từ NLTT, thay thế dần các nhà máy nhiệt điện [W2].
- **Giao tiếp SCADA/EMS:** Các hệ thống BESS chuẩn quốc tế yêu cầu tuân thủ giao thức **IEC 61850-7-420** (Profile for Energy Storage Systems) để tích hợp vào trung tâm điều độ, đảm bảo khả năng tương tác với các thiết bị khác và hỗ trợ chẩn đoán [S6].

### 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Yêu cầu đấu nối & Tiêu chuẩn:**
    *   Chưa tìm thấy văn bản pháp lý cụ thể của EVN quy định chi tiết cho BESS 110 kV trong kho [S#] hay trên web chính thức [W1], [W2]. Tuy nhiên, **Quy hoạch điện VIII điều chỉnh** xác định rõ nhu cầu cấp thiết về lưu trữ năng lượng để ổn định lưới khi tỷ lệ NLTT > 15% [W2].
    *   Về mặt kỹ thuật, BESS phải tuân thủ các tiêu chuẩn an toàn và kết nối quốc tế: **NFPA 855** (an toàn pin), **UL 1973/IEC 62619** (an toàn cell) và quy định hòa lưới như **IEEE 1547** hoặc tương đương cho cấp truyền tải [W5].
    *   Giao tiếp điều khiển: Để tham gia thị trường điện và cung cấp dịch vụ phụ trợ, hệ thống BESS cần tuân thủ mô hình dữ liệu mở. Tài liệu **[S6]** (IEC TR 61850-90-3) khuyến nghị sử dụng **IEC 61850-7-420** làm "từ điển dữ liệu" cho các thiết bị lưu trữ, giúp trung tâm điều độ đọc tín hiệu giám sát (SCADA) và ra lệnh mà không phụ thuộc vào nhà cung cấp cụ thể.

*   **Dịch vụ phụ trợ & Vai trò trên lưới:**
    *   BESS đóng vai trò then chốt trong việc ổn định tần số và dự phòng quay khi tỷ trọng NLTT cao [W2].
    *   Các hệ thống điều khiển (EMS) phải thực thi các setpoint từ trung tâm điều độ, giới hạn SOC (State of Charge) và đáp ứng yêu cầu **Grid Code** về phản hồi tức thời (frequency response) [W5].

*   **Giám sát & An toàn cháy:**
    *   Đối với BESS 110 kV, việc giám sát nhiệt độ và khí thoát ra là bắt buộc để phát hiện sớm **Thermal Runaway**. Các cảm biến cần đo H2, CO, CH4... theo tiêu chuẩn DGA (Dissolved Gas Analysis) nhưng áp dụng cho pin [S7].
    *   Tuy nhiên, kho dữ liệu [S#] và nguồn web [W3], [W4] chỉ đề cập đến tiêu chuẩn **NFPA 855** (chủ yếu cho quy mô phân phối/nhà máy nhỏ) mà chưa có văn bản cụ thể của EVN về yêu cầu giám sát khí/ nhiệt cho trạm BESS 110 kV trên lưới truyền tải.

### 3. Ý nghĩa cho VTI & Khả năng cạnh tranh tại Việt Nam
*   **Cơ hội tham gia:** VTI có cơ hội cung cấp giải pháp **EMS tích hợp SCADA** tuân thủ chuẩn mở (**IEC 61850-7-420**) thay vì chỉ bán phần cứng. Điều này giúp khách hàng (EVN, các Tổng công ty điện lực) tránh bị "khóa nhà cung cấp" (vendor lock-in) và dễ dàng tích hợp vào hệ thống điều độ quốc gia [S6].
*   **Giải pháp an toàn:** VTI có thể phát triển module cảnh báo sớm cháy nổ dựa trên dữ liệu nhiệt độ và khí (nếu có cảm biến phù hợp), đáp ứng xu hướng an toàn cao cấp theo chuẩn quốc tế (**NFPA 855**, **IEC 62619**) [W3], [S7].
*   **Khả năng thực hiện:** Việc tuân thủ các tiêu chuẩn quốc tế (IEEE, IEC) là bắt buộc để BESS được chấp nhận đấu nối vào lưới truyền tải trong tương lai gần. VTI cần tập trung nghiên cứu khả năng tích hợp giao thức này và mô hình hóa hành vi BESS cho điều độ tần số.

### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Văn bản pháp lý cụ thể:** Chưa tìm thấy Quyết định/Thông tư của EVN/EVNPT quy định chi tiết kỹ thuật đấu nối BESS 110 kV (voltage level, protection settings, communication protocols).
    *   *Nơi kiểm chứng:* Văn phòng Tổng công ty Điện lực Quốc gia (EVN), Phòng Quy hoạch & Phát triển hệ thống điện; hoặc tra cứu trực tiếp trên website **evn.com.vn** mục "Quy chuẩn kỹ thuật" và "Văn bản pháp luật". Cần đối chiếu với **Thông tư 62/2025/TT-BCT** (nếu đã ban hành) để xem có quy định riêng cho BESS hay không.
*   **Yêu cầu giám sát khí cụ thể:** Chưa có tài liệu nào nêu rõ EVN yêu cầu loại cảm biến khí cụ thể nào (GC, quang âm, hay chất rắn) cho trạm BESS 110 kV trên lưới truyền tải.
    *   *Nơi kiểm chứng:* Hồ sơ mời thầu (HSMT) gần đây của EVN/EVNPT cho các dự án đấu nối BESS hoặc dự án thí điểm lưu trữ năng lượng; hoặc tham vấn trực tiếp với Trung tâm Điều độ Hệ thống điện Quốc gia (EVNSPC).
*   **Tiêu chuẩn áp dụng:** Chưa xác minh xem EVN đã chính thức thay thế **IEEE 1547** bằng một quy chuẩn nội bộ nào cho cấp truyền tải hay chưa.
    *   *Nơi kiểm chứng:* Bộ Công Thương, Cơ quan quản lý điện lực quốc gia.

## Nguồn Internet
- [W1] 🏛 Lưu trữ năng lượng BESS: Tiềm năng và thách thức – moit.gov.vn (Chính thức): https://moit.gov.vn/tin-tuc/phat-trien-nang-luong/luu-tru-nang-luong-bess-tiem-nang-va-thach-thuc.html
- [W2] ✅ Lưu trữ năng lượng bằng pin (BESS) - Hiện trạng toàn cầu, khả năng ứng dụng tại Việt Nam | Tạp chí Năng lượng Việt Nam – nangluongvietnam.vn (Uy tín): https://nangluongvietnam.vn/luu-tru-nang-luong-bang-pin-bess-hien-trang-toan-cau-kha-nang-ung-dung-tai-viet-nam-34822.html
- [W3] ⚠️ Hệ Thống BESS Là Gì? Cấu Tạo, Nguyên Lý & Tiêu Chuẩn NFPA – kth-electric.com (Chưa xác minh): https://kth-electric.com/he-thong-bess-la-gi/
- [W4] ⚠️ Bess là gì? Lưu trữ năng lượng battery energy storage system – datsolar.com (Chưa xác minh): https://datsolar.com/bess-la-gi/
- [W5] ⚠️ What is a BESS? (Battery Energy Storage System) – bess.courses (Chưa xác minh): https://bess.courses/glossary/bess/

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] 298.pdf – tr.32
- [W1] Lưu trữ năng lượng BESS: Tiềm năng và thách thức – https://moit.gov.vn/tin-tuc/phat-trien-nang-luong/luu-tru-nang-luong-bess-tiem-nang-va-thach-thuc.html
- [W2] Lưu trữ năng lượng bằng pin (BESS) - Hiện trạng toàn cầu, khả năng ứng dụng tại Việt Nam | Tạp chí Năng lượng Việt Nam – https://nangluongvietnam.vn/luu-tru-nang-luong-bang-pin-bess-hien-trang-toan-cau-kha-nang-ung-dung-tai-viet-nam-34822.html
- [W3] Hệ Thống BESS Là Gì? Cấu Tạo, Nguyên Lý & Tiêu Chuẩn NFPA – https://kth-electric.com/he-thong-bess-la-gi/
- [W4] Bess là gì? Lưu trữ năng lượng battery energy storage system – https://datsolar.com/bess-la-gi/
- [W5] What is a BESS? (Battery Energy Storage System) – https://bess.courses/glossary/bess/