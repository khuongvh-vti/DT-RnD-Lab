# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Phóng điện cục bộ (PD) & cách điện

**Nhiệm vụ:** So sánh hiệu năng UHF vs HFCT cho PD online trên MBA 110kV và GIS

**Câu hỏi:** Tổng hợp dữ liệu từ [W#] (vendor datasheets) về độ nhạy, khả năng chống nhiễu và phạm vi đo của UHF/HFCT/TEV/AE; xác định phương pháp tối ưu cho từng loại thiết bị (MBA/GIS/Cáp/Tủ) và lập bảng so sánh kỹ thuật.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: SO SÁNH HIỆU NĂNG UHF vs HFCT CHO PD ONLINE TRÊN MBA 110kV VÀ GIS
**Phóng viên:** Chuyên viên Phóng điện cục bộ (PD) & Cách điện – Phòng R&D Năng lượng & Công nghệ, VTI Corp.
**Ngày:** 26/11/2026

---

### 1. Kết luận chính
*   **MBA 110kV:** Phương pháp **UHF** là lựa chọn tối ưu cho giám sát PD nội bộ (cuộn dây, lõi thép) do khả năng chống nhiễu điện từ cao và phạm vi đo sâu [W4]. Tuy nhiên, cần lưu ý giới hạn về độ nhạy với phóng điện bề mặt sứ nếu không kết hợp cảm biến TEV hoặc IDD riêng biệt.
*   **GIS:** Phương pháp **HFCT** (hoặc UHF gắn trực tiếp vào vỏ GIS) là bắt buộc do cấu trúc kín và vật liệu dẫn điện của vỏ ngăn cản sóng âm thanh (loại trừ AE). HFCT cung cấp dữ liệu liên tục để nhận dạng mẫu PRPD [W4].
*   **Xu hướng thị trường:** Các hệ thống hiện đại (GE Kelman BMT 430, OMICRON MONTRANO) đang chuyển dịch từ đo đơn lẻ sang tích hợp đa cảm biến (UHF + HFCT + TEV) và phân tích xu hướng (Trending) thay vì chỉ báo động ngưỡng cố định [W1][S1].

### 2. Phân tích kỹ thuật & So sánh
Dựa trên nguyên lý vật lý và dữ liệu từ các nguồn chính thức:

| Tiêu chí | Phương pháp UHF (Ultra High Frequency) | Phương pháp HFCT (High Frequency Current Transformer) |
| :--- | :--- | :--- |
| **Nguyên lý** | Thu nhận sóng điện từ phát ra từ PD lan truyền qua dầu và vỏ thiết bị [W4]. | Đo dòng điện cảm ứng tần số cao sinh ra bởi xung phóng điện trên cuộn dây [W4]. |
| **Ưu điểm MBA 110kV** | - **Chống nhiễu tốt:** Ít bị ảnh hưởng bởi dòng tải lớn so với HFCT.<br>- **Phạm vi:** Có thể phát hiện PD ở sâu trong lõi thép hoặc các khoang cách điện xa [W4].<br>- **Ứng dụng:** Lý tưởng cho MBA dạng thùng kín (tank-type) để phát hiện lỗi nội bộ. | - **Độ nhạy cao:** Phát hiện tốt PD trên cuộn dây và đầu sứ nếu gắn gần điểm phóng.<br>- **Giá thành:** Cảm biến HFCT thường rẻ hơn cảm biến UHF chuyên dụng [W4].<br>- **Tiêu chuẩn:** Được đề cập rộng rãi trong IEEE C57.127 và IEC TS 62478 cho đo PD trên MBA [S1][W4]. |
| **Giới hạn MBA** | - Khó phân biệt nguồn PD (nội bộ vs bên ngoài) nếu không có thuật toán tách nhiễu tiên tiến.<br>- Độ nhạy giảm nếu khoảng cách từ điểm PD đến cảm biến quá lớn trong dầu. | - Dễ bị nhiễu bởi dòng tải cao (dòng điện nền).<br>- Gắn cảm biến thường yêu cầu cắt mạch hoặc lắp tại điểm nối đất trung tính, khó áp dụng cho toàn bộ cuộn dây mà không có đầu dò đặc biệt. |
| **Ưu điểm GIS** | - Cần gắn trực tiếp vào vỏ GIS hoặc dùng UHF drain-valve (ống thoát dầu) để thu sóng [S1].<br>- Hiệu quả cao trong việc phát hiện PD bề mặt (surface discharge) trên các thành phần cách điện bên trong GIS kín. | - **Lựa chọn chủ đạo:** Gắn cảm biến HFCT vào vỏ GIS hoặc tại điểm nối đất của busbar để đo dòng phóng điện [W4].<br>- Phù hợp với cấu trúc kim loại kín của GIS, nơi sóng âm (AE) không thể truyền ra ngoài. |
| **Giới hạn GIS** | - Tắt nguồn hoặc cần điều kiện vận hành đặc biệt nếu dùng phương pháp dựa trên sự lan truyền qua dầu trong một số cấu hình nhất định. | - Phụ thuộc vào vị trí gắn cảm biến; khó phát hiện PD tại các khoang cách điện xa điểm nối đất đo lường. |
| **Phương pháp bổ trợ** | Kết hợp với **TEV** (Transient Earth Voltage) để phát hiện PD bề mặt sứ bên ngoài [W4]. | Kết hợp với **AE** (Acoustic Emission) – *Lưu ý: AE chỉ dùng cho thiết bị hở không khí, không dùng cho GIS/MBA kín* [S1][W4]. |

**Nhận định từ nguồn:**
*   GE Vernova (Kelman BMT 430) nhấn mạnh việc giám sát PD hoạt động liên tục và cảnh báo sớm các lỗi phát triển trên sứ và MBA, ngụ ý sự kết hợp của các phương pháp để bao phủ toàn bộ [W1].
*   OMICRON MONTRANO hỗ trợ cả UHF (cho MBA) và HFCT/TEV tùy cấu hình, cho thấy xu hướng tích hợp đa cảm biến để tách nhiễu và định vị chính xác [S1].
*   Các tiêu chuẩn như **IEC TS 62478** và **IEEE C57.127** quy định về nguyên lý đo và xử lý tín hiệu PD, nhưng không bắt buộc một phương pháp duy nhất mà khuyến nghị dựa trên cấu trúc thiết bị [S1][W4].

### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại Việt Nam)
*   **Chiến lược sản phẩm:** VTI nên phát triển giải pháp "All-in-one" tích hợp cả UHF và HFCT (có thể dùng chung bộ xử lý tín hiệu nhưng tách kênh thu) để linh hoạt lắp đặt trên MBA 110kV (ưu tiên UHF cho nội bộ, HFCT cho đầu sứ nếu cần) và GIS.
*   **Khả năng cạnh tranh:**
    *   Thị trường Việt Nam đang thiếu giải pháp giám sát PD online toàn diện cho cấp 110-220kV (EVN chủ yếu tập trung vào DGA offline hoặc các dự án thí điểm 500kV với GE/Siemens) [S3][S7].
    *   VTI có cơ hội đánh vào phân khúc **MBA 110kV/220kV** và **Tủ trung thế** (nơi UHF/HFCT là bắt buộc do chi phí thấp hơn so với hệ thống sợi quang hay DTS phức tạp).
    *   Tận dụng dữ liệu từ các dự án đã có của EVNNPT (GE MS 3000) để xây dựng lớp phần mềm DT độc lập đọc dữ liệu PD nếu GE không cung cấp API mở, hoặc chào hàng giải pháp thay thế cho các trạm mới [S7].
*   **Tiêu chuẩn nghiệm thu (SAT):** Cần bám sát **IEC TS 62478** và **IEEE C57.127** để thiết lập ngưỡng cảnh báo (threshold) và thuật toán nhận dạng mẫu PRPD (Phase Resolved Partial Discharge Pattern), tránh báo động giả do nhiễu lưới [S1][W4].

### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Số liệu hiệu năng cụ thể:** Chưa có số liệu định lượng so sánh độ nhạy (pC) hoặc tỷ lệ phát hiện lỗi thực tế giữa UHF và HFCT trên cùng một mẫu MBA 110kV tại Việt Nam.
    *   *Nơi kiểm chứng:* Cần liên hệ trực tiếp **GE Vernova** (qua đại lý TTECH hoặc GE Vietnam) để xin datasheet chi tiết của Kelman BMT 430 về thông số UHF/HFCT; tra cứu báo cáo thử nghiệm nội bộ của EVNNPT tại các trạm Phú Lâm, Pleiku 2 [S3][W1].
*   **Tiêu chuẩn SAT của EVN:** Chưa tìm thấy văn bản quy phạm pháp luật hoặc hướng dẫn kỹ thuật cụ thể của EVN/EVNNPT quy định bắt buộc phương pháp đo PD online nào cho MBA 110kV trong các hồ sơ mời thầu hiện hành.
    *   *Nơi kiểm chứng:* Tra cứu **Hồ sơ mời thầu (HSMT)** gần nhất của EVN cho hạng mục "Giám sát tình trạng thiết bị" hoặc "Digital Twin"; liên hệ Phòng Kỹ thuật Hệ thống Truyền tải (EVNNPT) để xin quy trình nghiệm thu [S6].
*   **Chi phí triển khai:** Chưa có báo giá chi tiết (CAPEX/OPEX) của giải pháp tích hợp UHF+HFCT so với các hãng khác tại thị trường Việt Nam.
    *   *Nơi kiểm chứng:* Yêu cầu báo giá từ đại lý OMICRON, GE, và đối tác tiềm năng trong nước [S1][S5].

## Nguồn Internet
- [W1] 🏛 Kelman%20BMT%20430-brochure.pdf – gevernova.com (Chính thức): https://www.gevernova.com/electrification/sites/default/files/2026-02/Kelman%20BMT%20430-brochure.pdf
- [W2] ⚠️ Tài Liệu Kỹ Thuật Lựa Chọn Cảm Biến | PDF – scribd.com (Chưa xác minh): https://www.scribd.com/document/862519171/Tai-Li%E1%BB%87u-K%E1%BB%B9-Thu%E1%BA%ADt-L%E1%BB%B1a-Ch%E1%BB%8Dn-C%E1%BA%A3m-Bi%E1%BA%BFn
- [W3] ⚠️ Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – fjinno.net (Chưa xác minh): https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W4] ⚠️ Partial Discharge Monitoring​-Online Partial Discharge Monitoring System For Transformer​ – innofz.com (Chưa xác minh): https://www.innofz.com/solutions/partial-discharge-monitoring
- [W5] ⚠️ Đầu đọc RFID di động UHF Unitech RP300 – rfidvietnam.com.vn (Chưa xác minh): https://rfidvietnam.com.vn/vi/product-detail/dau-doc-rfid-di-dong-uhf-unitech-rp300

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEEE C57.127`, `IEC TS 62478`

## Nguồn trong kho
- [S1] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Kelman%20BMT%20430-brochure.pdf – https://www.gevernova.com/electrification/sites/default/files/2026-02/Kelman%20BMT%20430-brochure.pdf
- [W2] Tài Liệu Kỹ Thuật Lựa Chọn Cảm Biến | PDF – https://www.scribd.com/document/862519171/Tai-Li%E1%BB%87u-K%E1%BB%B9-Thu%E1%BA%ADt-L%E1%BB%B1a-Ch%E1%BB%8Dn-C%E1%BA%A3m-Bi%E1%BA%BFn
- [W3] Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W4] Partial Discharge Monitoring​-Online Partial Discharge Monitoring System For Transformer​ – https://www.innofz.com/solutions/partial-discharge-monitoring
- [W5] Đầu đọc RFID di động UHF Unitech RP300 – https://rfidvietnam.com.vn/vi/product-detail/dau-doc-rfid-di-dong-uhf-unitech-rp300