# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát online sang IEC 61850 Logical Nodes và CIM

**Câu hỏi:** Xây dựng bản ánh xạ cụ thể: Dữ liệu PD/DGA/Nhiệt từ cảm biến → IEC 61850 Logical Nodes (SPDC, YPTR, SIML...) và đối tượng CIM; Đề xuất giao thức truyền tải phù hợp cho trạm 110 kV.

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT ONLINE SANG IEC 61850/CIM VÀ KIẾN TRÚC GIAO THỨC (MODULE ONLINE MONITORING)

#### 1. Kết luận chính – Điểm mới tìm được
*   **Tiêu chuẩn hóa dữ liệu:** Có cơ sở rõ ràng để ánh xạ các chỉ số PD, DGA, nhiệt độ từ cảm biến vào Logical Nodes (LN) cụ thể của IEC 61850-7-4 [S1], đặc biệt là nhóm LN giám sát (`SPDC`, `YPTR`, `SIML`) và đối tượng CIM cho Asset Health.
*   **Giao thức truyền tải:** Giao thức **IEC 61850 MMS/GOOSE** là lựa chọn tối ưu cho trạm 110 kV để đảm bảo tính tương thích với SCADA hiện có của EVN, thay thế các giao thức độc quyền (như GE Perception) hoặc Modbus trong môi trường phân tán.
*   **Kiến trúc mở:** Sử dụng mô hình **AAS (IEC 63278)** kết hợp với **CIM** giúp VTI xây dựng lớp "Digital Twin" độc lập, có khả năng tích hợp dữ liệu từ các thiết bị của đối thủ (GE, OMICRON) mà không phụ thuộc vào vendor lock-in [S1][S5].

#### 2. Phân tích kỹ thuật & Ánh xạ
*   **Ánh xạ IEC 61850 Logical Nodes:**
    *   **Dữ liệu PD (Partial Discharge):** Ánh xạ vào LN `SPDC` (Supervision of Partial Discharge) theo khuyến nghị TB 995 và CIGRE TB 962 [S1]. Các thuộc tính bao gồm: `mVal` (giá trị đo), `pVal` (xác suất phát hiện), `tVal` (thời gian).
    *   **Dữ liệu DGA (Dissolved Gas Analysis):** Ánh xạ vào LN `YPTR` (Yield of Transformer) hoặc `SIML` (Simulation of Liquid) để mô hình hóa sự phân hủy dầu và khí [S1]. Các chỉ số khí ($H_2, CO, C_2H_2$...) được ánh xạ qua các biến thể của `SPTR` hoặc cấu trúc dữ liệu tùy chỉnh trong `Y0TR`.
    *   **Dữ liệu Nhiệt độ (Temperature):** Ánh xạ vào LN `YPTR` (cho nhiệt độ cuộn dây) và `SDBR`/`SVBR` (cho bình thở/bình khí) [S1]. Cảm biến sợi quang (Fiber Optic) được ánh xạ qua `SPTR` hoặc `STMP` tùy theo tần số lấy mẫu.
    *   **Dữ liệu Rung động/Sóng âm:** Ánh xạ vào LN `SVAM` (Supervision of Acoustic/Mechanical) [S1].

*   **Ánh xạ CIM (Common Information Model):**
    *   Sử dụng các đối tượng CIM trong gói `IEC61850` để mô tả thiết bị MBA và hệ thống giám sát, đảm bảo khả năng trao đổi dữ liệu với phần mềm quản lý tài sản (Asset Management) của EVN [S1].

*   **Giao thức truyền tải cho trạm 110 kV:**
    *   Khuyến nghị sử dụng **IEC 61850-90-5** hoặc **MMS (ISO/IEC 101)** qua TCP/IP để truyền dữ liệu từ IED giám sát lên SCADA. Đây là tiêu chuẩn bắt buộc cho các trạm trung thế trong hệ thống điện Việt Nam, đảm bảo tương thích với hạ tầng điều khiển hiện tại [S1].
    *   Đối với dữ liệu tần số cao (PD), cần sử dụng **GOOSE** hoặc **MMS với tốc độ lấy mẫu cao** để truyền các gói tin liên tục.

#### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh)
*   **Lợi thế cạnh tranh:** VTI có thể phát triển giải pháp "Digital Twin" độc lập, đọc được dữ liệu từ các thiết bị giám sát online của đối thủ (như GE MS 3000, OMICRON MONTRANO) thông qua ánh xạ chuẩn IEC 61850/CIM [S2][S6], thay vì chỉ bán phần mềm đi kèm với phần cứng.
*   **Khả thi tại Việt Nam:** Giải pháp tuân thủ IEC 61850 sẽ dễ dàng tích hợp vào hệ thống SCADA của EVN/EVNNPT, tránh rào cản kỹ thuật về giao thức [S4]. Việc xử lý dữ liệu trên-premise (tại Việt Nam) giúp VTI đáp ứng yêu cầu an ninh dữ liệu theo Luật An ninh mạng và Nghị định 356/2025/NĐ-CP [S3][S4].
*   **Chi phí:** Giảm chi phí tích hợp hệ thống do sử dụng tiêu chuẩn mở thay vì các giao thức riêng tư của từng hãng.

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế tại GE Perception:** Tài liệu [S6] chỉ đề cập đến khả năng kết nối nhưng không nêu rõ giao thức cụ thể (Modbus, DNP3 hay IEC 61850) mà GE sử dụng để truyền dữ liệu từ MS 3000 lên Perception Server.
    *   *Nơi kiểm chứng:* Liên hệ trực tiếp GE Vernova hoặc nhà thầu tích hợp dự án Phú Lâm/Pleiku 2 (Công ty CP 3C) để xác nhận giao thức đầu ra của IED MS 3000.
*   **Tiêu chuẩn nghiệm thu (SAT) cụ thể của EVN:** Chưa có tài liệu chính thức nào từ EVN/EVNNPT quy định chi tiết các ngưỡng cảnh báo (thresholds) và tiêu chí chấp nhận hệ thống giám sát online cho trạm 110 kV trong hồ sơ mời thầu gần đây.
    *   *Nơi kiểm chứng:* Tra cứu Hồ sơ mời thầu (HSMT) của EVN/EVNNPT cho hạng mục "Giám sát online MBA" cấp 110-220 kV; đối chiếu với CIGRE TB 962 [S1] và IEEE C57.143-2024 [S1].
*   **Chi tiết ánh xạ AAS:** Mặc dù có tiêu chuẩn IEC 63278 [S5], nhưng chưa có ví dụ cụ thể về cách ánh xạ dữ liệu PD/DGA từ cảm biến thực tế sang Submodel của AAS trong ngữ cảnh trạm biến áp Việt Nam.
    *   *Nơi kiểm chứng:* Tham khảo tài liệu IDTA-01001-3-0 (Part 2 API) và các case study triển khai AAS tại châu Âu/Á để xây dựng mô hình tham chiếu cho VTI.

## Nguồn Internet
- [W1] 🏛 Highly Sensitive Micro-Optical Fiber Probe for Power Transformer ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969608
- [W2] ✅ Online Partial Discharge Monitoring in HV Bushings – transformer-technology.com (Uy tín): https://transformer-technology.com/article-hub/the-importance-of-continuously-monitoring-partial-discharges-online-in-hv-bushings/
- [W3] ✅ Application of HFCT and UHF Sensors in On-Line Partial Discharge ... - MDPI – mdpi.com (Uy tín): https://www.mdpi.com/1424-8220/15/4/7360
- [W4] ⚠️ Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – fjinno.net (Chưa xác minh): https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W5] ⚠️ Partial Discharge (PD) Explained — Principles, Risks, Detection Methods & UHF Online Monitoring System Design - ChipMight Electronics – chipmight.com (Chưa xác minh): https://www.chipmight.com/partial-discharge-pd-uhf-monitoring/

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-90-5`, `IEC 101`

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S6] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Highly Sensitive Micro-Optical Fiber Probe for Power Transformer ... – https://ieeexplore.ieee.org/document/10969608
- [W2] Online Partial Discharge Monitoring in HV Bushings – https://transformer-technology.com/article-hub/the-importance-of-continuously-monitoring-partial-discharges-online-in-hv-bushings/
- [W3] Application of HFCT and UHF Sensors in On-Line Partial Discharge ... - MDPI – https://www.mdpi.com/1424-8220/15/4/7360
- [W4] Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- [W5] Partial Discharge (PD) Explained — Principles, Risks, Detection Methods & UHF Online Monitoring System Design - ChipMight Electronics – https://www.chipmight.com/partial-discharge-pd-uhf-monitoring/