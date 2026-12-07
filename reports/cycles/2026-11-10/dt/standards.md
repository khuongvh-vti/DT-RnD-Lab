# 🧬 Digital Twin ngành điện · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát sang Logical Nodes IEC 61850-90-3

**Câu hỏi:** Cách thức ánh xạ cụ thể các tín hiệu giám sát Transformer (nhiệt độ, DGA, PD) vào các Logical Nodes chuẩn IEC 61850 (SIML, SPDC, STMP, YPTR...) để đảm bảo interoperability?

_Engine: local/qwen3.5:9b_

### Báo cáo: Ánh xạ dữ liệu giám sát Transformer sang Logical Nodes IEC 61850-90-3

#### 1. Kết luận chính
Để đảm bảo tính tương tác (interoperability) cho Digital Twin (DT) tại trạm 110 kV, việc ánh xạ tín hiệu giám sát phải tuân thủ **IEC TR 61850-90-3** và chuẩn bị cho các bổ sung trong **IEC 61850-7-4:2010+AMD1:2020**. Các tín hiệu vật lý (nhiệt độ, DGA, PD) cần được quy đổi thành các Logical Node (LN) chuẩn để Substation DT có thể đọc dữ liệu không phụ thuộc vào hãng thiết bị. Mức độ chi tiết của DT tại Việt Nam trong giai đoạn 1 (2026-2027) nên tập trung vào mức **Descriptive** và **Diagnostic**, sử dụng mô hình thông tin dựa trên **IEC 63278 (AAS)** làm "hộ chiếu số" để tích hợp dữ liệu từ các nhà cung cấp khác nhau.

#### 2. Phân tích kỹ thuật & Ánh xạ tiêu chuẩn
Theo **IEC TR 61850-90-3**, cấu trúc ánh xạ cụ thể cho các tín hiệu giám sát Transformer như sau:

*   **Nhiệt độ (Hot-spot, Dầu, Môi trường):**
    *   Sử dụng Logical Node **SPTR** (Supervision of Power Transformer) để quản lý tổng quan.
    *   Chi tiết hóa qua LN **TTMP** (Temperature Measurement) cho các cảm biến nhiệt độ trực tiếp hoặc mô phỏng.
    *   Đối với nhiệt độ cuộn dây (Hot-spot), nếu có đo trực tiếp, ánh xạ vào **SPTR**; nếu tính toán từ dòng tải/nhiệt độ dầu, cần định nghĩa rõ ràng trong mô hình thông tin để tránh nhầm lẫn với dữ liệu cảm biến vật lý [S2].

*   **Phân tích khí hòa tan (DGA):**
    *   Sử dụng Logical Node **SIML** (Supervision of Moisture and Gas in Oil) làm container chính cho dữ liệu khí.
    *   Các đối tượng dữ liệu (Data Objects) cụ thể bao gồm: `SimlGas` (cho các khí H2, CH4, C2H4, C2H6, CO, CO2, C2H2). Giá trị này được ánh xạ từ kết quả phân tích GC hoặc cảm biến trực tuyến [S1][S2].
    *   Đối với OLTC (bộ điều áp có tải), nếu có đo rung–âm để phát hiện lỗi cơ khí, chuẩn mới bổ sung LN **SVAM** (Vibration and Acoustic Monitoring) trong tương lai gần [S1].

*   **Phóng điện cục bộ (PD):**
    *   Sử dụng Logical Node **SPDC** (Supervision of Partial Discharge).
    *   Dữ liệu bao gồm biên độ PD, tần số và thời gian phát sinh. Đây là tín hiệu quan trọng để đánh giá sự cố cuộn dây hoặc sứ [S2].

*   **Các thành phần phụ trợ:**
    *   **Bình thở (Breather):** Chuẩn mới bổ sung LN **SDBR** để giám sát mức dầu và độ ẩm trong bình thở, thay thế các phương thức truyền thống không chuẩn hóa [S1].
    *   **Van áp suất (Pressure Relief Valve):** Sử dụng LN **SPRD**.
    *   **Làm mát:** Sử dụng nhóm LN **SCGR** (Cooling Group) kết hợp với **TFLW** (Flow Measurement) và **TLVL** (Level Measurement) [S2].

*   **Mô hình thông tin & Interoperability:**
    *   Để đảm bảo DT có thể tích hợp dữ liệu từ nhiều nguồn (Qualitrol, MR, Camlin...), cần sử dụng cấu trúc **AAS (Asset Administration Shell)** theo **IEC 63278-1:2023**. AAS đóng vai trò là "hộ chiếu số" chứa metadata (nameplate, lịch sử DGA, SCD) và ánh xạ sang các giao diện tiêu chuẩn như XML, JSON, OPC UA [S1].
    *   Việc tuân thủ **IEC 61850-90-3** giúp Substation DT thực hiện chẩn đoán (Diagnostic) dựa trên dữ liệu thống nhất, không bị giới hạn bởi giao thức riêng của từng hãng thiết bị [S2][S7].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả năng tại VN)
*   **Chiến lược cạnh tranh:** VTI nên xây dựng nền tảng phần mềm DT dựa trên mô hình thông tin chuẩn hóa (IEC 61850-90-3 + AAS). Điều này cho phép VTI tích hợp linh hoạt các cảm biến/thiết bị từ nhiều nhà cung cấp (Qualitrol, MR, Camlin...) mà không cần viết lại code cho từng hãng, giảm chi phí phát triển và tăng khả năng mở rộng [S4][S5][S6].
*   **Tính khả thi tại EVN/NPT:**
    *   Các trạm 110 kV không người trực của EVN đang dần được trang bị hệ thống giám sát online. Việc áp dụng chuẩn này giúp VTI cung cấp giải pháp "mở" thay thế các tủ giám sát độc quyền (như ETOS, QTMS) với chi phí vận hành thấp hơn nhờ khả năng tái sử dụng phần cứng cảm biến sẵn có [S4][S6].
    *   Mức độ DT phù hợp cho giai đoạn 1 là **Descriptive** (ghi chép đầy đủ dữ liệu theo chuẩn) và bước đầu **Diagnostic** (chẩn đoán dựa trên luật/rules như Duval Triangle), phù hợp với năng lực hiện tại của các tổng công ty điện lực [S2][S4].
*   **Lợi ích kinh tế:** Sử dụng AAS làm trung gian giúp VTI tham gia vào chuỗi giá trị toàn cầu, cung cấp dịch vụ quản lý đội máy (Asset Health) thay vì chỉ bán phần cứng đơn lẻ, mô hình hóa theo hướng "dịch vụ giám sát trọn gói" như Doble hay Camlin [S5].

#### 4. Câu hỏi mở / Dữ liệu cần bổ sung
*   **Cần kiểm chứng:** Quy trình cụ thể để ánh xạ dữ liệu từ các cảm biến nhiệt độ sợi quang (FO) hoặc đo trực tiếp Hot-spot sang LN **SPTR** khi chưa có chuẩn đo lường quốc gia tương ứng tại Việt Nam.
*   **Dữ liệu thực tế:** Cần thu thập mẫu SCD (Substation Configuration Description) và dữ liệu DGA thực tế từ các trạm 110 kV của EVN để xác nhận độ khớp với các Logical Node đề xuất (đặc biệt là trường hợp OLTC có/không có).
*   **Tiêu chuẩn bổ sung:** Cần theo dõi tiến độ soạn thảo PAS 61850-90-3 ED1 của TC 57 để cập nhật các LN mới (SVAM, SDBR) vào kiến trúc hệ thống trước khi triển khai thực tế [S1].

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] 995 (2).pdf – tr.35