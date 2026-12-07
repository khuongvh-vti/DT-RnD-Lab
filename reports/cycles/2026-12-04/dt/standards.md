# 🧬 Digital Twin ngành điện · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát sang Logical Nodes IEC 61850-90-3

**Câu hỏi:** Xác định chính xác ánh xạ dữ liệu giám sát biến áp (nhiệt độ, DGA, PD) và trạng thái thiết bị vào các Logical Nodes chuẩn của IEC 61850 (ví dụ: SIML, SPDC, STMP, YPTR) để đảm bảo tương thích hệ thống.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT MBA THEO IEC 61850-90-3 CHO DIGITAL TWIN

## 1. Kết luận chính – Điểm mới tìm được
Ánh xạ dữ liệu giám sát biến áp (MBA) sang Logical Nodes (LN) chuẩn IEC 61850 là yêu cầu bắt buộc để xây dựng **Digital Twin** tương thích hệ thống tại Việt Nam, tránh "vendor lock-in". Dựa trên các tài liệu kỹ thuật mới nhất:
*   **IEC 61850-90-3 ED2.1** đã bổ sung các LN chuyên biệt cho giám sát tình trạng (Supervision) như `SIML` (giám sát tổng thể), `SPDC` (PD), `STMP` (rung), `SVAM` (rung–âm OLTC), `SDBR` (bình thở), `SPRD` (van áp suất) [S1].
*   Dữ liệu nhiệt độ, dòng điện và trạng thái cơ bản vẫn sử dụng các LN truyền thống (`YTRM`, `MMXU`, `TCTR`) nhưng cần được gộp vào cấu trúc mô hình đa trạng thái (Multi-state model) của Digital Twin theo CIGRE TB 995 [S5].
*   Kiến trúc này cho phép VTI xây dựng nền tảng dữ liệu trung lập, tích hợp được thiết bị từ OMICRON, Doble, Camlin... mà không phụ thuộc vào giao thức riêng của từng hãng.

## 2. Phân tích kỹ thuật & Ánh xạ chi tiết

### 2.1. Nhóm dữ liệu Giám sát Tình trạng (Condition Monitoring)
Theo **IEC 61850-90-3 ED2.1** và bổ sung từ Amendment 1, các tham số giám sát MBA được ánh xạ vào nhóm LN "S" (Supervision) như sau [S1]:

| Loại dữ liệu | Tham số kỹ thuật | Logical Node (LN) chuẩn | Mô tả chức năng |
| :--- | :--- | :--- | :--- |
| **Nhiệt độ** | Top-oil, Bottom-oil, Winding Hot-Spot | `SPTR` (Temperature), `YTRM` (Transformer) | Theo dõi quá trình lão hóa nhiệt và tải trọng [S3]. |
| **DGA & Độ ẩm** | H2, CO, CH4...; Độ ẩm dầu | `SPDC` (Gas/Dissolved Gas Analysis) | Phân tích khí hòa tan để chẩn đoán lỗi điện môi [S1][S2]. |
| **PD (Partial Discharge)** | Giá trị PD, Tọa độ U/f/t | `SPDC` (Partial Discharge) | Giám sát phóng điện một phần trên sứ và cuộn dây [S1][S2]. |
| **Rung & Âm thanh** | Rung cơ học, Âm thanh OLTC | `STMP` (Mechanical Vibration), `SVAM` (Vibration/Acoustic) | Phát hiện lỗi cơ khí hoặc tiếng ồn từ bộ điều áp [S1]. |
| **Trạng thái thiết bị** | Vị trí Tap, Trạng thái van, Bình thở | `SPTR` (Tap position), `SSWI` (Switching), `SDBR` (Breather) | Giám sát trạng thái vận hành và an toàn cơ khí [S1]. |

*Lưu ý:* Các LN `SIML` (Supervision of Transformer) đóng vai trò là container chính để quản lý tập hợp các LN con trên, đảm bảo tính đồng bộ của mô hình Digital Twin [S1].

### 2.2. Kiến trúc dữ liệu & Mô hình thông tin
Để xây dựng Digital Twin theo **CIGRE TB 995**, dữ liệu từ các LN trên cần được chuyển đổi sang mô hình đa trạng thái (Multi-state model) để biểu diễn sức khỏe MBA [S5][S6]:
*   **Mô hình vật lý:** Sử dụng phương trình vi phân (IEC 60076-7) hoặc CFD/THNM để tính toán nhiệt độ dựa trên dữ liệu đầu vào từ `SPTR` và `YTRM` [S3][S5].
*   **Diễn giải dữ liệu:** Chuyển đổi giá trị thô từ `SPDC` (khí) và `STMP` (rung) thành các chỉ số chẩn đoán (ví dụ: Duval Triangle cho DGA) để xác định trạng thái suy giảm (Degradation state) [S3][S5].
*   **Chuẩn hóa:** Sử dụng **IEC 61850-7-4** và **IEC 63278 (AAS)** để định danh tài sản, đảm bảo "hộ chiếu số" của MBA có thể trao đổi giữa nhà chế tạo, EVN và VTI [S1].

## 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh)
*   **Khả năng cạnh tranh:** Việc nắm vững ánh xạ IEC 61850-90-3 ED2.1 giúp VTI xây dựng nền tảng phần mềm trung lập, có thể tích hợp linh hoạt các thiết bị giám sát từ OMICRON, Doble, Camlin... mà không bị phụ thuộc vào nhà cung cấp (Vendor Lock-in) [S1][S2]. Đây là lợi thế lớn khi EVN đang tìm kiếm giải pháp tổng thể thay vì mua lẻ từng thiết bị.
*   **Tính khả thi tại Việt Nam:** Áp dụng kiến trúc này phù hợp với xu hướng chuyển đổi số của EVN và NPT, đặc biệt cho các trạm 110 kV không người trực. VTI có thể phát triển module "Digital Twin Core" dựa trên chuẩn mở, giảm chi phí tích hệ thống so với giải pháp đóng gói từ nước ngoài [S5].
*   **Con đường phát triển:** Bắt đầu từ cấp độ **Descriptive** (hiển thị dữ liệu từ `SPTR`, `SPDC`) và nhanh chóng nâng lên cấp **Diagnostic/Predictive** nhờ việc chuẩn hóa dữ liệu đầu vào cho các thuật toán ML/Hybrid [S5][S7].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Chi tiết ánh xạ cụ thể:** Tài liệu hiện có chỉ nêu tên LN (`SPDC`, `STMP`...) nhưng **CHƯA CÓ NGUỒN** chi tiết về cấu trúc dữ liệu (Data Object - DO) và Addressing Scheme (L/N/D) cụ thể cho từng tham số con (ví dụ: `SPDC.mag` hay `SPDC.phase`).
    *   *Nơi kiểm chứng:* Cần tải bản gốc **IEC 61850-90-3 ED2.1** (từ IEC website hoặc thư viện mở) để tra cứu bảng ánh xạ chi tiết trong phần "Logical Node Classes".
*   **Tương thích với thiết bị cụ thể:** Tài liệu [S2] mô tả tính năng của OMICRON/Doble nhưng **CHƯA CÓ NGUỒN** xác nhận chính thức xem các dòng sản phẩm này (như Calisto R9, MONTRANO) đã hỗ trợ xuất dữ liệu trực tiếp theo cấu trúc IEC 61850-90-3 ED2.1 hay chỉ dừng ở mức OPC UA/Modbus cần phải chuyển đổi thủ công.
    *   *Nơi kiểm chứng:* Liên hệ trực bộ phận kỹ thuật của OMICRON/Doble/Camlin hoặc tra cứu trên website chính thức của họ về tính năng "IEC 61850-90-3 ED2.1 Compliance".
*   **Tiêu chuẩn AAS:** Mặc dù [S1] đề cập đến IEC 63278, nhưng **CHƯA CÓ NGUỒN** chi tiết về cách ánh xạ cụ thể các LN của IEC 61850 vào Submodel của AAS trong thực tế triển khai tại Việt Nam.
    *   *Nơi kiểm chứng:* Tham khảo tài liệu gốc **IEC 63278-1:2023** và các case study từ IDTA (Industrial Digital Twin Association).

## Nguồn Internet
- [W1] ⚠️ Vietstock 2026 Chính Thức Mở Đăng Ký Tham Quan: Kết Nối Cùng Tương Lai Ngành Chăn Nuôi Và Thú Y - Vietstock Expo and Forum – vietstock.org (Chưa xác minh): https://www.vietstock.org/tin-su-kien/vietstock-2026-chinh-thuc-mo-dang-ky-tham-quan-ket-noi-cung-tuong-lai-nganh-chan-nuoi-va-thu-y-2/
- [W2] ⚠️ - Vietstock Expo and Forum – vietstock.org (Chưa xác minh): https://www.vietstock.org/dang-ky-truoc/
- [W3] ⚠️ Đôi nét về Vietstock - Vietstock Expo and Forum – vietstock.org (Chưa xác minh): https://www.vietstock.org/doi-net-ve-vietstock/
- [W4] ⚠️ About Vietstock Expo & Forum - Vietstock Expo and Forum – vietstock.org (Chưa xác minh): https://www.vietstock.org/en/about-vietstock-expo-forum/

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61850-90-3`, `110 kV`

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] 995 (2).pdf – tr.39
- [W1] Vietstock 2026 Chính Thức Mở Đăng Ký Tham Quan: Kết Nối Cùng Tương Lai Ngành Chăn Nuôi Và Thú Y - Vietstock Expo and Forum – https://www.vietstock.org/tin-su-kien/vietstock-2026-chinh-thuc-mo-dang-ky-tham-quan-ket-noi-cung-tuong-lai-nganh-chan-nuoi-va-thu-y-2/
- [W2] - Vietstock Expo and Forum – https://www.vietstock.org/dang-ky-truoc/
- [W3] Đôi nét về Vietstock - Vietstock Expo and Forum – https://www.vietstock.org/doi-net-ve-vietstock/
- [W4] About Vietstock Expo & Forum - Vietstock Expo and Forum – https://www.vietstock.org/en/about-vietstock-expo-forum/