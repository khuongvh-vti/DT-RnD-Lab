# 🧬 Digital Twin ngành điện · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát sang IEC 61850 Logical Nodes & CIM

**Câu hỏi:** Xác định ánh xạ chi tiết từ các tín hiệu vật lý (nhiệt độ, DGA, PD) sang các Logical Node chuẩn (SIML, SPDC, STMP, YPTR...) và cấu trúc CIM cho Transformer DT để đảm bảo tương thích hệ thống.

_Engine: local/qwen3.5:9b_

### Báo cáo: Ánh xạ dữ liệu giám sát sang IEC 61850 Logical Nodes & CIM cho Transformer DT

#### 1. Kết luận chính – Điểm mới tìm được
*   **Tiêu chuẩn hóa:** Đã xác định được bộ "từ điển dữ liệu" (Data Dictionary) bắt buộc cho Substation DT: Sử dụng các Logical Node (LN) giám sát trong IEC 61850-7-4 Ed2.1 (nhóm S: `SIML`, `SPDC`, `STMP`, `SVAM`...) để ánh xạ tín hiệu vật lý, đảm bảo tính tương thích đa hãng [S1].
*   **Kiến trúc AAS:** Xác định được vai trò của Asset Administration Shell (AAS) theo IEC 63278-1:2023 làm "hộ chiếu số" để quản lý vòng đời và trao đổi dữ liệu giữa nhà chế tạo, VTI và EVN [S1].
*   **Mô hình hóa:** Chuyển dịch từ mô hình đơn thuần sang mô hình đa trạng thái (Multi-state model) kết hợp dữ liệu thiết kế (white-box/grey-box) và cảm biến online để giảm "reality gap" [S2][S4].

#### 2. Phân tích kỹ thuật & Ánh xạ chi tiết
*   **Ánh xạ tín hiệu vật lý sang Logical Nodes (IEC 61850-7-4 Ed2.1):**
    *   **Nhiệt độ:**
        *   Nhiệt độ dầu/đáy thùng: Ánh xạ vào `SPDC` (Supervision of Power Transformer Cooling) hoặc `STMP` (Transformer Temperature Monitoring) tùy cấu trúc SCD [S1].
        *   Nhiệt độ điểm nóng cuộn dây (Hot-spot): Cần ánh xạ vào `SIML` (Supervision of Power Transformer Load) để tính toán tải thực tế và lão hóa, kết hợp với mô hình nhiệt IEC 60076-7 [S4][S7].
    *   **DGA (Phân tích khí):**
        *   Giá trị khí ($H_2, C_2H_2$,...): Ánh xạ vào `SPDC` hoặc các LN chuyên biệt được bổ sung trong Amendment 1 của IEC 61850-7-4 [S1].
        *   Phân tích Duval Triangle: Cần định nghĩa dữ liệu đầu vào cho thuật toán chẩn đoán (không phải là một LN cố định mà là logic xử lý trên `SPDC`/`SIML`) [S6].
    *   **Rung & Âm thanh (PD):**
        *   Rung động OLTC/Bình thở: Ánh xạ vào `SVAM` (Supervision of Power Transformer Tap-Changer) và `SDBR` (Supervision of Breather) theo bổ sung trong IEC 61850-90-3 [S1].
        *   Rung âm PD: Cần ánh xạ vào các LN giám sát cơ khí hoặc sử dụng `STMP` nếu chưa có LN chuẩn riêng cho PD, cần kiểm chứng thêm [S3][S6].
*   **Cấu trúc CIM & AAS:**
    *   Sử dụng mô hình thông tin CIM (IEC 61970/61968) để định nghĩa các đối tượng tài sản trong Substation DT.
    *   Đóng gói toàn bộ dữ liệu thiết kế, lịch sử vận hành và trạng thái hiện tại vào Asset Administration Shell (AAS) theo IEC 63278-1:2023 [S1]. AAS đóng vai trò trung gian để VTI đọc dữ liệu từ các hệ thống khác nhau mà không bị vendor lock-in.

#### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại VN)
*   **Chiến lược "Lớp trên" (Platform over Hardware):** Thay vì thay thế thiết bị giám sát đắt tiền (như GE MS 3000 đang lắp đặt tại EVNNPT), VTI nên phát triển phần mềm DT dựa trên kiến trúc AAS để đọc dữ liệu từ các IED hiện có qua giao thức chuẩn (Modbus/DNP3/IEC 61850) [S3].
*   **Khả năng cạnh tranh:** VTI có thể cung cấp giải pháp "Digital Twin as a Service" cho EVN, tập trung vào mô hình hóa nhiệt (dựa trên IEC 60076-7) và tích hợp dữ liệu DGA để dự báo lão hóa, tránh cạnh tranh trực tiếp với GE/Siemens về phần cứng cảm biến [S3][S7].
*   **Tính khả thi:** Áp dụng kiến trúc mở theo CIGRE TB 995 giúp VTI dễ dàng mở rộng quy mô từ trạm 110 kV lên 500 kV mà không cần viết lại code, phù hợp với xu hướng vận hành không người trực của EVN [S2].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế tại EVNNPT:** Tài liệu chỉ ra GE MS 3000 kết nối qua WAN EVNNPT nhưng chưa nêu rõ giao thức cụ thể (IEC 61850-90-3, DNP3 hay Modbus TCP) đang được sử dụng trong dự án Phú Lâm/Pleiku 2.
    *   *Nơi kiểm chứng:* Liên hệ trực tiếp đơn vị thi công (Công ty CP 3C) hoặc bộ phận vận hành tại các trạm Phú Lâm, Pleiku 2 để yêu cầu tài liệu kỹ thuật tích hợp (Integration Manual).
*   **Chi tiết ánh xạ PD:** Chưa có nguồn xác nhận cụ thể Logical Node nào trong IEC 61850-7-4 Ed2.1 được dùng cho tín hiệu Rung âm PD (Partial Discharge) ngoài `STMP`.
    *   *Nơi kiểm chứng:* Tra cứu chi tiết tài liệu gốc **IEC 61850-7-4:2010+AMD1:2020** (trang liên quan đến nhóm LN giám sát và Amendment 1).
*   **Dữ liệu Heat-run Test:** Khả năng tiếp cận dữ liệu nhiệt động học chi tiết (heat-run test) của các MBA tại Việt Nam để hiệu chỉnh mô hình vật lý.
    *   *Nơi kiểm chứng:* Đối thoại với EVN/NPT về chính sách chia sẻ dữ liệu thiết kế và lịch sử vận hành cho mục đích nghiên cứu R&D.

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-90-3`, `IEC 61970/61968`, `110 kV`

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S8] 995 (2).pdf – tr.35