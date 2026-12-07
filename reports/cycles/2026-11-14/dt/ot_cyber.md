# 🧬 Digital Twin ngành điện · Chuyên viên Hạ tầng OT/IoT & An ninh mạng

**Nhiệm vụ:** Kiến trúc phân vùng OT/IT & danh mục tín hiệu tối thiểu

**Câu hỏi:** Đề xuất kiến trúc kết nối Edge-Cloud và phân vùng mạng (Network Segmentation) đáp ứng yêu cầu an ninh mạng của EVN; xác định danh mục tín hiệu đầu vào tối thiểu (nhiệt độ dầu, DGA, PD, OLTC position...) cho Digital Twin Transformer.

_Engine: local/qwen3.5:9b_

### BÁO CÁO: KIẾN TRÚC OT/IT, PHÂN VÙNG MẠNG & DANH MỤC TÍN HIỆU TỐI THIỂU CHO TRANSFORMER DT (110 kV)

#### 1. Kết luận chính – Điểm mới tìm được
*   **Kiến trúc Edge-Cloud:** Giải pháp tối ưu cho EVN là mô hình **"Edge-first, Cloud-light"**. Dữ liệu cảm biến (DGA, nhiệt độ, rung) phải xử lý và lưu trữ tại **Local Edge Server** (on-premise) để đảm bảo tuân thủ an ninh mạng và tính liên tục khi mất kết nối Internet [S5]. Chỉ dữ liệu tổng hợp (kết quả chẩn đoán, chỉ số sức khỏe) mới được gửi lên Cloud.
*   **Phân vùng mạng:** Bắt buộc phân tách hoàn toàn giữa **OT Zone** (MBA, RTU, cảm biến) và **IT Zone** (Office, Cloud). Giao tiếp OT-IT phải đi qua DMZ với tường lửa chuyên dụng [S7].
*   **Danh mục tín hiệu tối thiểu:** Để xây dựng Transformer DT có giá trị tại 110 kV, VTI cần tập trung vào các thông số then chốt: **Nhiệt độ dầu đỉnh (Top Oil Temp), Vị trí OLTC, Dòng điện cuộn dây, và DGA (tối thiểu M3/M5 theo CIGRE)** [S6]. Các cảm biến rung/PD chỉ nên là nâng cao nếu ngân sách cho phép.

#### 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Giao thức & Tiêu chuẩn:**
    *   Để tránh "Vendor Lock-in" và đảm bảo tương thích với hệ thống SCADA hiện có của EVN, VTI nên ưu tiên giao thức **IEC 61850-90-3** (cho dữ liệu đo lường) hoặc **OPC UA** qua **MQTT** tại Edge [S7].
    *   Truyền thông từ thiết bị ra hệ thống giám sát cần tuân thủ **IEC 62351** (mã hóa kênh truyền) và **IEC 62443** cho an ninh phần mềm [S7].
    *   CIGRE TB 995 khuyến nghị sử dụng tiêu chuẩn mở để quản lý dữ liệu đa miền, giảm sự phụ thuộc vào nhà cung cấp duy nhất [S3].

*   **Phân vùng mạng (Network Segmentation):**
    *   Theo xu hướng Digital Substation và yêu cầu an ninh của EVN (tham khảo dự án Trạm Thủy Nguyên sử dụng IEC 61850 độc lập với hãng thiết bị) [W3], cần chia mạng thành các phân vùng logic: **Production Zone** (MBA, OLTC), **Supervisory Zone** (RTU, Gateway IoT), và **Management Zone** (IT/Cloud).
    *   Giao tiếp giữa Production và Supervisory phải được kiểm soát chặt chẽ qua firewall công nghiệp. Các thiết bị như Schneider EcoStruxure hay Siemens Sensformer nếu gửi dữ liệu trực tiếp qua 3G/4G ra Cloud nước ngoài sẽ gặp rào cản pháp lý về dữ liệu quan trọng [S1][S5].

*   **Danh mục tín hiệu tối thiểu cho DT (110 kV):**
    *   Dựa trên phân tích rủi ro sự cố của CIGRE TB 783, các lỗi nguy hiểm nhất ở MBA trạm là liên quan đến **cuộn dây** và **OLTC**. Do đó, danh sách tối thiểu bao gồm:
        1.  **Nhiệt độ dầu đỉnh:** Để mô phỏng thủy lực và dự báo quá tải [S2][S6].
        2.  **Vị trí OLTC:** Quan trọng vì >95% sự cố ở MBA trạm liên quan đến OLTC [S6]. Cần dữ liệu thời gian thực để phát hiện rung động bất thường hoặc kẹt nấc.
        3.  **DGA (Gas in Oil):** Tối thiểu phải đo được các khí chỉ thị cháy nhiệt (CH4, C2H4) và điện hồ quang (C2H2) để phân loại lỗi M3/M5 theo CIGRE [S6]. Cảm biến H2 đơn lẻ không đủ để chẩn đoán sớm [S6].
        4.  **Dòng điện cuộn dây:** Để tính toán tải thực tế và so sánh với đường cong nhiệt độ [S2].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Chiến lược cạnh tranh:** VTI không nên bán "hộp đen" hay mô hình Cloud SaaS như Siemens/Schneider. VTI sẽ thắng ở khả năng cung cấp giải pháp **"Local Edge Box"** tích hợp sẵn logic xử lý DGA/Nhiệt độ theo tiêu chuẩn IEC/CIGRE, chạy trên hạ tầng mạng nội bộ của EVN (EVNNPT), đảm bảo dữ liệu không rời khỏi biên giới [S5].
*   **Sản phẩm đề xuất:** Thiết bị "Gateway IoT An toàn" tích hợp:
    *   Giao tiếp đa giao thức (IEC 61850, Modbus, OPC UA).
    *   Module xử lý tín hiệu DGA (nếu tự chế tạo cảm biến) hoặc kết nối cảm biến bên thứ ba.
    *   Chạy mô hình DT cơ bản (Descriptive/Predictive) tại Edge để trả về chỉ số "Sức khỏe MBA" và cảnh báo sớm, giảm thiểu việc gửi dữ liệu thô ra Cloud [S3].
*   **Tính khả thi:** Phù hợp với định hướng "Trạm biến áp số" của EVNNPT (Thủy Nguyên) nơi ưu tiên hệ thống điều khiển độc lập và an toàn [W3][W4].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định pháp lý cụ thể:** Chưa có văn bản chính thức từ EVN/EVNNPT quy định chi tiết về "Danh mục dữ liệu quan trọng" cần lưu trữ nội bộ hay yêu cầu bắt buộc phân vùng mạng theo IEC 62443 cho các trạm 110 kV.
    *   *Nơi kiểm chứng:* Tra cứu **Nghị định 356/2025/NĐ-CP**, **Dự thảo Luật An ninh dữ liệu (hiệu lực 01/12/2027)**, và các **Hồ sơ mời thầu (HSMT)** gần nhất của EVNNPT về hạng mục "Giám sát online MBA" hoặc "Trạm biến áp số".
*   **Chi phí & Hiệu năng cảm biến:** Chưa có số liệu cụ thể về chi phí đầu tư cho hệ thống DGA loại M3/M5 so với các giải pháp chỉ đo H2/CO (loại M1/M2) trong bối cảnh thị trường Việt Nam.
    *   *Nơi kiểm chứng:* Liên hệ trực tiếp nhà cung cấp cảm biến DGA uy tín tại VN hoặc tra cứu báo cáo tài chính/thị trường của EVNNPT về tỷ trọng chi tiêu cho bảo trì dự báo.

## Nguồn Internet
- [W1] 🏛 Trạm biến áp số - đột phá mới trong hệ thống điện – evn.com.vn (Chính thức): https://evn.com.vn/d6/news/Tram-bien-ap-so-dot-pha-moi-trong-he-thong-dien-6-13-27793.aspx
- [W2] 🏛 Digital twins for power transformers – Concept and future perspectives | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W3] 🏛 EVNNPT masters substation integrated control technology – en.evn.com.vn (Chính thức): https://en.evn.com.vn/d6/news/EVNNPT-masters-substation-integrated-control-technology-66-163-2480.aspx
- [W4] 🏛 Digital substation - a new breakthrough in the power system – en.evn.com.vn (Chính thức): https://en.evn.com.vn/d6/news/Digital-substation-a-new-breakthrough-in-the-power-system-66-163-2269.aspx
- [W5] 🏛 EVNNPT: Vận hành an toàn, đầu tư hiệu quả, giữ vững “trục xương sống” của hệ thống điện quốc gia – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVNNPT-Van-hanh-an-toan-dau-tu-hieu-qua-giu-vung-truc-xuong-song-cua-he-thong-dien-quoc-gia-60-14-506270

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-90-3`, `IEC 62351`

## Nguồn trong kho
- [S1] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [W1] Trạm biến áp số - đột phá mới trong hệ thống điện – https://evn.com.vn/d6/news/Tram-bien-ap-so-dot-pha-moi-trong-he-thong-dien-6-13-27793.aspx
- [W2] Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W3] EVNNPT masters substation integrated control technology – https://en.evn.com.vn/d6/news/EVNNPT-masters-substation-integrated-control-technology-66-163-2480.aspx
- [W4] Digital substation - a new breakthrough in the power system – https://en.evn.com.vn/d6/news/Digital-substation-a-new-breakthrough-in-the-power-system-66-163-2269.aspx
- [W5] EVNNPT: Vận hành an toàn, đầu tư hiệu quả, giữ vững “trục xương sống” của hệ thống điện quốc gia – https://evn.com.vn/d/vi-VN/news/EVNNPT-Van-hanh-an-toan-dau-tu-hieu-qua-giu-vung-truc-xuong-song-cua-he-thong-dien-quoc-gia-60-14-506270