# 🧬 Digital Twin ngành điện · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát sang IEC 61850 Logical Nodes & CIM

**Câu hỏi:** Thiết lập bản ánh xạ chi tiết từ các dòng dữ liệu giám sát vật lý (nhiệt độ, DGA, PD) sang các Logical Node chuẩn IEC 61850-90-3 (SIML, SPDC, STMP, YPTR...) và mô hình thông tin CIM cho hệ thống DT.

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT SANG IEC 61850 LOGICAL NODES & CIM CHO TRANSFORMER DT

#### 1. Kết luận chính – Điểm mới tìm được
Việc ánh xạ dữ liệu giám sát (nhiệt độ, DGA, PD) sang **IEC 61850-90-3** cho phép xây dựng mô hình thông tin chuẩn hóa, độc lập với hãng thiết bị, là nền tảng bắt buộc để đạt cấp năng lực **Descriptive** và tiến tới **Diagnostic/Predictive** theo **CIGRE TB 995** [S2].
*   **Điểm mới:** Xác định được bộ Logical Nodes (LN) cụ thể cho các cảm biến vật lý (SIML, SPDC, STMP...) thay vì chỉ dùng chung chung, đồng thời tích hợp mô hình thông tin **CIM** để quản lý vòng đời tài sản (Asset Health) trong Digital Twin.
*   **Khả năng cạnh tranh:** VTI có cơ hội trở thành "lớp trung gian" (middleware) tích hợp dữ liệu từ các hệ thống hiện hữu của EVNNPT (như GE MS3000 [S4]) mà không cần thay thế phần cứng, nhờ khả năng ánh xạ chuẩn IEC 61850.

#### 2. Phân tích kỹ thuật & Ánh xạ chi tiết

**A. Ánh sang Logical Nodes (IEC 61850-90-3) cho các dòng dữ liệu vật lý:**
Dựa trên **IEC 61850-7-4:2010+AMD1:2020** [S1], ánh xạ cụ thể như sau để Substation DT đọc tín hiệu không phụ thuộc hãng:

| Dữ liệu giám sát (Physical Data) | Logical Node (LN) chuẩn | Data Object (DO) / Attribute | Ý nghĩa kỹ thuật & Tiêu chuẩn liên quan |
| :--- | :--- | :--- | :--- |
| **Nhiệt độ** (Dầu, Cuộn dây, Môi trường) | **SPDC** (Sensor for Temperature) | `measValue` (Nhiệt độ đo), `measUnit` (°C) | Theo dõi quá trình lão hóa nhiệt. Liên quan đến mô hình nhiệt trong **IEC 60076-7** [S2]. |
| **DGA** (Khí hòa tan) | **SPDC** (Sensor for Gas Analysis) | `measValue` (Nồng độ khí), `measUnit` (ppm, µL/L) | Phân tích theo **IEC 60599** [S2] và Duval Triangle để chẩn đoán lỗi. |
| **PD** (Phóng điện một phần) | **SPDC** (Sensor for Partial Discharge) | `measValue` (Độ lớn PD), `measUnit` (pC, dBµV) | Giám sát cách điện sứ và cuộn dây. |
| **Rung/Âm thanh** (OLTC, Sứ) | **SVAM** (Sensor for Vibration/Acoustic) | `measValue`, `measUnit` | Phát hiện rung động cơ học bất thường [S1]. |
| **Áp suất/Van dầu** | **SPRD** (Sensor for Pressure/Differential) | `measValue` | Giám sát hệ thống làm mát và van áp suất [S1]. |
| **Độ ẩm trong dầu** | **SPDC** hoặc **SVBR** (nếu có cảm biến riêng biệt) | `measValue` | Theo dõi độ ẩm để đánh giá nguy cơ phóng điện. |

*Lưu ý:* Nhóm LN "S" (Supervision) như **SIML** (Monitoring), **STMP** (Temperature) cũng được bổ sung trong Amendment 1 [S1], nhưng **SPDC/SVAM** là lựa chọn ưu tiên cho dữ liệu đo lường vật lý trực tiếp để đảm bảo tính nhất quán với IEC 61850-90-3.

**B. Mô hình thông tin CIM (Common Information Model):**
Để Digital Twin quản lý trạng thái tài sản (Asset Health) xuyên suốt vòng đời, cần ánh xạ các LN trên vào mô hình **CIM** theo chuẩn **IEC 61970/61968**:
*   **Transformer Asset:** Ánh xạ thành đối tượng `Equipment` hoặc `Substation` trong CIM.
*   **Trạng thái (State):** Sử dụng các thuộc tính của LN (ví dụ: `SPDC.measValue`) để cập nhật trạng thái thời gian thực vào mô hình CIM, phục vụ cho việc tính toán chỉ số **TAI** (Transformer Assessment Index) theo **CIGRE TB 761** [S6].
*   **Hộ chiếu số (AAS):** Kết hợp với **IEC 63278-1:2023** [S1] để đóng gói thông tin Nameplate, lịch sử DGA, và kết quả chẩn đoán vào Asset Administration Shell (AAS), tạo thành "hộ chiếu số" cho MBA.

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả năng tại VN)
*   **Chiến lược cạnh tranh:** Thay vì phát triển phần cứng cảm biến (chi phí cao, khó thâm nhập thị trường nhanh), VTI tập trung vào **lớp tích hợp dữ liệu (Data Integration Layer)**. Giải pháp này cho phép VTI kết nối với các hệ thống đang có của EVNNPT (như GE MS3000 [S4], OMICRON [S3]) thông qua giao thức IEC 61850 hoặc Modbus/DNP3, sau đó ánh xạ lên mô hình chuẩn để chạy thuật toán DT.
*   **Tính khả thi tại Việt Nam:**
    *   EVNNPT đang triển khai giám sát online cho MBA 500 kV (Phú Lâm, Pleiku...) [S4]. Việc áp dụng chuẩn IEC 61850 giúp VTI dễ dàng tích hợp vào hạ tầng WAN hiện có mà không bị "vendor lock-in".
    *   Đạt được cấp năng lực **Descriptive** (hiển thị thời gian thực) ngay lập tức; tiến tới **Diagnostic** (chẩn đoán lỗi dựa trên DGA/PD) trong 12 tháng đầu theo lộ trình **CIGRE TB 995** [S7].
*   **Mô hình kinh doanh:** Cung cấp dịch vụ "Digital Twin as a Service" hoặc bán phần mềm quản lý đội máy (giống **INSIDEVIEW** của Camlin [S3]) dựa trên dữ liệu đã được chuẩn hóa.

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế tại EVNNPT:** Tài liệu [S4] khẳng định GE MS3000 đang hoạt động nhưng không nêu rõ giao thức truyền tải cụ thể (Modbus, DNP3 hay IEC 61850) giữa thiết bị và Perception Server.
    *   *Nơi kiểm chứng:* Cần liên hệ trực tiếp **EVNNPT (Ban quản lý dự án PTC3)** hoặc nhà thầu tích hợp **Công ty CP 3C** để xác nhận giao thức đầu ra của GE MS3000 tại các trạm Phú Lâm, Pleiku.
*   **Chi tiết mô hình nhiệt:** Tài liệu [S2] đề cập đến các mức mô hình (từ mạch tập trung đến CFD) nhưng chưa có số liệu cụ thể về tham số vật lý cần thu thập cho từng loại MBA 110 kV tại VN để chọn đúng mức mô hình phù hợp.
    *   *Nơi kiểm chứng:* Cần rà soát hồ sơ thiết kế và kết quả FAT/SAT của các MBA 110 kV đang vận hành trong hệ thống EVN để xác định liệu có đủ dữ liệu đầu vào cho mô hình nhiệt động lực học hay chỉ dừng ở mức thông số tập trung.

## Nguồn Internet
- [W1] 🏛 IEC 61850 based substation automation systems – Users expectations and stakeholders interactions - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/819-iec-61850-based-substation-automation-systems-users-expectations-and-stakeholders-interactions.html
- [W2] 🏛 Recent developments on the interpretation of dissolved gas analysis in transformers. - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/296-recent-developments-on-the-interpretation-of-dissolved-gas-analysis-in-transformers.html
- [W3] ✅ Thông tư 68/2015/TT-BTNMT kỹ thuật đo đạc trực tiếp địa hình thành lập ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-68-2015-TT-BTNMT-ky-thuat-do-dac-truc-tiep-dia-hinh-thanh-lap-ban-do-co-so-du-lieu-nen-dia-ly-300575.aspx
- [W4] ✅ First digital substation in TransGrid - Australia: a journey, business ... – ietresearch.onlinelibrary.wiley.com (Uy tín): https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/joe.2018.0171
- [W5] ⚠️ Cấu hình Quy tắc Ánh xạ (Data Mapping) - MOBIO – help.mobio.io (Chưa xác minh): https://help.mobio.io/articles/cau-hinh-quy-tac-anh-xa-data-mapping/

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61970/61968`, `110 kV`

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] 995 (2).pdf – tr.39
- [W1] IEC 61850 based substation automation systems – Users expectations and stakeholders interactions - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/819-iec-61850-based-substation-automation-systems-users-expectations-and-stakeholders-interactions.html
- [W2] Recent developments on the interpretation of dissolved gas analysis in transformers. - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/296-recent-developments-on-the-interpretation-of-dissolved-gas-analysis-in-transformers.html
- [W3] Thông tư 68/2015/TT-BTNMT kỹ thuật đo đạc trực tiếp địa hình thành lập ... – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-68-2015-TT-BTNMT-ky-thuat-do-dac-truc-tiep-dia-hinh-thanh-lap-ban-do-co-so-du-lieu-nen-dia-ly-300575.aspx
- [W4] First digital substation in TransGrid - Australia: a journey, business ... – https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/joe.2018.0171
- [W5] Cấu hình Quy tắc Ánh xạ (Data Mapping) - MOBIO – https://help.mobio.io/articles/cau-hinh-quy-tac-anh-xa-data-mapping/