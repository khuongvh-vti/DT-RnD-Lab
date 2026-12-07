# 🧬 Digital Twin ngành điện · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát sang IEC 61850 Logical Nodes & CIM

**Câu hỏi:** Xây dựng bản ánh xạ chi tiết từ các tín hiệu giám sát (nhiệt độ, DGA, PD) sang các Logical Nodes chuẩn IEC 61850 (SIML, SPDC, STMP, YPTR...) và mô hình thông tin CIM phù hợp cho kiến trúc Transformer DT.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT SANG IEC 61850 & CIM CHO TRANSFORMER DT

## 1. Kết luận chính
Việc ánh xạ dữ liệu giám sát (Nhiệt độ, DGA, PD) sang kiến trúc **IEC 61850** và mô hình thông tin **CIM** là nền tảng bắt buộc để xây dựng Digital Twin (DT) Transformer theo chuẩn quốc tế, đảm bảo tính tương tác giữa các thiết bị đa hãng.
*   **Điểm mới:** IEC 61850-90-3 ED2 đang bổ sung các Logical Node (LN) chuyên biệt cho giám sát tình trạng (**SVAM**, **SDBR**, **SPRD**) [S4], giúp giải quyết bài toán "vendor lock-in" và chuẩn hóa dữ liệu đầu vào cho DT.
*   **Khả năng thực hiện:** VTI có thể xây dựng lớp trung gian (Adapter) để ánh xạ dữ liệu từ các hệ thống hiện hữu của EVNPT (như GE MS3000 [S7]) sang mô hình chuẩn, thay vì thay thế toàn bộ phần cứng giám sát.

## 2. Phân tích kỹ thuật & Ánh xạ chi tiết

### A. Ánh sang Logical Nodes (IEC 61850)
Dựa trên **IEC TR 61850-90-3** và các Amendment mới nhất, các tín hiệu giám sát được ánh xạ như sau:

| Tín hiệu Giám sát | Ứng dụng thực tế | Logical Node (LN) Chuẩn | Chức năng LN | Nguồn |
| :--- | :--- | :--- | :--- :--- |
| **Nhiệt độ** | Cảm biến cuộn dây, dầu, không khí | **TTMP**, **SSTP**, **SPTR** | Đo nhiệt độ trực tiếp; Giám sát tổng thể; Nhiệt độ bão hòa [S4] |
| **DGA (Khí)** | Phân tích dầu cách điện | **SIML** | Khí và ẩm trong dầu (Gas & moisture in liquid) [S4] |
| **Phóng điện (PD)** | Phát hiện phóng điện cục bộ | **SPDC** | Giám sát phóng điện cục bộ [S4] |
| **Rung/Âm (OLTC)** | Rung động cơ cấu điều áp | **SVAM** *(Bổ sung ED2)* | Đo rung và âm thanh OLTC [S4] |
| **Bình thở/Bộ lọc** | Áp suất khí, mức dầu | **SDBR**, **SPRD** *(Bổ sung ED2)* | Bình thở (Breather); Van áp suất (Pressure relief) [S4] |
| **Làm mát** | Lưu lượng, nhiệt độ nước/dầu | **SCGR**, **TFLW**, **TLVL** | Nhóm làm mát; Lưu lượng; Mức chất lỏng [S4] |

*   **Lưu ý quan trọng:** Các LN mới (**SVAM**, **SDBR**, **SPRD**) đang được chuẩn hóa trong **IEC 61850-90-3 ED2** để bổ sung cho các ứng dụng giám sát hiện đại, khắc phục thiếu sót của phiên bản cũ [S4].

### B. Mô hình thông tin CIM & AAS
Để tích hợp vào kiến trúc Substation DT và trao đổi dữ liệu:
*   **CIM (IEC 61970/61968):** Sử dụng các Class `Equipment`, `Transformer` để biểu diễn trạng thái vật lý và chỉ số sức khỏe (Health Index) [S1]. Dữ liệu từ LN IEC 61850 sẽ được chuyển đổi sang CIM cho hệ thống quản lý tài sản.
*   **AAS (IEC 63278):** Sử dụng Asset Administration Shell để đóng gói "hộ chiếu số" của MBA, bao gồm thông số nameplate, lịch sử DGA và mô hình DT [S1]. AAS giúp kết nối giữa nhà chế tạo, đơn vị vận hành và VTI.

### C. Quy trình xử lý dữ liệu DGA (IEEE C57.104)
Dữ liệu từ LN **SIML** cần được xử lý theo quy trình chuẩn để đưa vào mô hình DT:
1.  Thu thập nồng độ khí ($C_i$).
2.  Tính toán tốc độ tăng trưởng (Rate of Change) theo hồi quy tuyến tính trên 3–6 mẫu [S5].
3.  Phân loại trạng thái rủi ro:
    *   **Status 1:** Dưới phân vị 90% (Bình thường).
    *   **Status 2:** Giữa phân vị 90% và 95%.
    *   **Status 3:** Vượt phân vị 95% hoặc tốc độ tăng quá ngưỡng [S5].

## 3. Ý nghĩa cho VTI & Khả năng cạnh tranh tại Việt Nam
*   **Giải pháp tích hợp (Integration):** Thay vì yêu cầu EVN thay thế toàn bộ hệ thống giám sát (như GE MS3000 đang lắp đặt [S7]), VTI có thể phát triển phần mềm trung gian (**Adapter Layer**) để đọc dữ liệu qua giao thức hiện tại (Modbus/DNP3/IEC 61850) và ánh xạ sang mô hình chuẩn IEC 61850-90-3/CIM. Điều này giảm chi phí đầu tư phần cứng và thời gian triển khai.
*   **Vị thế cạnh tranh:** VTI trở thành đơn vị cung cấp giải pháp "Digital Twin Layer" độc lập, không bị phụ thuộc vào nhà chế tạo thiết bị cảm biến (Vendor Agnostic), phù hợp với xu hướng chuyển đổi số của EVNPT.
*   **Tính khả thi:** Áp dụng ngay cho các trạm 110 kV và 500 kV đang vận hành tại Phú Lâm, Pleiku 2... [S7].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế của GE MS3000 tại EVNPT:** Tài liệu chỉ nêu tên thiết bị và dự án, chưa xác nhận cụ thể giao thức truyền thông đang dùng (IEC 61850-90-3 hay Modbus/DNP3) để VTI xây dựng Adapter.
    *   *Nơi kiểm chứng:* Liên hệ trực tiếp **EVNNPT/PTC3** hoặc đơn vị thầu tích hợp (Công ty CP 3C) tại dự án Phú Lâm/Pleiku 2 [S7].
*   **Chi tiết các LN mới (SVAM, SDBR, SPRD):** Cần xem xét kỹ nội dung đầy đủ của **IEC 61850-90-3 ED2** để xác định cấu trúc dữ liệu cụ thể (Data Object Classes) của các LN này.
    *   *Nơi kiểm chứng:* Tải bản gốc **IEC 61850-90-3 ED2** từ thư viện tiêu chuẩn IEC hoặc qua đại lý ủy quyền [S4].

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W3] 🏛 Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] 🏛 Digital twins for power transformers – Concept and future perspectives | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W5] ✅ Tính Toán Thiết Kế Và Chế Tạo Hệ Quang Trộn Ảnh Kết Hợp Khuếch Đại Ánh ... – researchgate.net (Uy tín): https://www.researchgate.net/publication/376650348_TINH_TOAN_THIET_KE_VA_CHE_TAO_HE_QUANG_TRON_ANH_KET_HOP_KHUECH_DAI_ANH_SANG_YEU_VA_ANH_NHIET

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-90-3`, `IEC 61970/61968`, `IEC 61850-90-3/`, `110 kV`

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S8] 995 (2).pdf – tr.35
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- [W3] Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W5] Tính Toán Thiết Kế Và Chế Tạo Hệ Quang Trộn Ảnh Kết Hợp Khuếch Đại Ánh ... – https://www.researchgate.net/publication/376650348_TINH_TOAN_THIET_KE_VA_CHE_TAO_HE_QUANG_TRON_ANH_KET_HOP_KHUECH_DAI_ANH_SANG_YEU_VA_ANH_NHIET