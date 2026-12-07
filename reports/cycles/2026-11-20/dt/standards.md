# 🧬 Digital Twin ngành điện · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát sang IEC 61850 & CIM

**Câu hỏi:** Xác định danh mục Logical Nodes (SIML, SPDC, STMP, YPTR...) và cấu trúc CIM cần thiết để ánh xạ các tín hiệu nhiệt độ, DGA, PD từ MBA vào hệ thống tuân thủ IEC 61850-90-3.

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT MBA SANG IEC 61850 & CIM CHO DIGITAL TWIN

#### 1. Kết luận chính – Điểm mới tìm được
Việc xây dựng Digital Twin (DT) cho máy biến áp (MBA) tại Việt Nam cần dựa trên **kiến trúc lai ghép**: Sử dụng **IEC 61850-90-3** làm "ngôn ngữ giao tiếp" chuẩn hóa cho dữ liệu giám sát thời gian thực (nhiệt độ, DGA, PD) và **CIM/ISO 30173** để quản lý vòng đời tài sản. Điểm mới quan trọng là việc chuẩn bị cho các Logical Node (LN) bổ sung trong tương lai (SVAM, SDBR, SPRD) theo dự thảo IEC TR 61850-90-3 ED1 [S1] để tránh bị "khóa" bởi nhà cung cấp (vendor lock-in). Kiến trúc này cho phép VTI xây dựng DT mô hình hóa vật lý (thermal/hydraulic) độc lập với hệ thống SCADA hiện có, đảm bảo tính mở rộng và tuân thủ an ninh mạng.

#### 2. Phân tích kỹ thuật & Ánh xạ tiêu chuẩn
*   **Mô hình thông tin (Information Model):**
    *   Theo **IEC TR 61850-90-3:2016**, các tín hiệu giám sát MBA được ánh xạ vào các Logical Node (LN) cụ thể [S1]:
        *   **Nhiệt độ & Lão hóa:** `SPDC` (giám sát nhiệt độ), `SIML` (khí/ẩm trong dầu), `SIMS` (lão hóa cách điện rắn). Các cảm biến phụ như `TTMP` (nhiệt độ), `TFLW` (lưu lượng) cũng được định nghĩa rõ [S1].
        *   **Phóng điện cục bộ:** `SPDC` (Partial Discharge) và `STMP` (thời gian/độ trễ PD) [S1].
        *   **Giám sát tổng thể & Rung động:** `SPTR` (giám sát tổng thể), `SVAM` (rung–âm OLTC - *chưa có trong ED2 nhưng là mục tiêu bổ sung*) [S1].
    *   Để tích hợp với hệ thống quản lý tài sản, cần sử dụng **IEC 63278 (AAS)** làm "hộ chiếu số" chứa thông tin nameplate, lịch sử FAT/SAT và kết quả DGA [S1]. AAS cho phép ánh xạ dữ liệu giám sát vào các Submodel cụ thể mà không phụ thuộc vào vendor.
    *   **CIM & ISO:** Sử dụng **ISO/IEC 30173** để định nghĩa khái niệm DT và **ISO/IEC 30188** (đang soạn) cho kiến trúc tham chiếu, kết hợp với **CIM (IEC 61970/61968)** để đồng bộ hóa dữ liệu vận hành vào lưới điện [S1].

*   **Kiến trúc triển khai:**
    *   Dữ liệu giám sát cần được thu thập theo chuẩn **IEC 61850-90-3** (giao diện IEC 62470) để đảm bảo tương tác giữa thiết bị đo (IED) và hệ thống DT [S1].
    *   Mô hình vật lý trong DT nên dựa trên phương trình vi phân thường của **IEC 60076-7:2018** hoặc **IEEE C57.91-2025** để mô phỏng nhiệt độ điểm nóng cuộn dây và hệ số tải [S3].
    *   Việc sử dụng **AAS (IEC 63278)** giúp quản lý dữ liệu đa nguồn (DGA, PD, Rung) trong một cấu trúc thống nhất, hỗ trợ phân tích đa trạng thái (multi-state model) theo **CIGRE TB 995** [S1][S6].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả năng cạnh tranh tại VN)
*   **Tránh Vendor Lock-in:** Việc tuân thủ ngay từ đầu các LN chuẩn (SIML, SPDC...) và chuẩn bị cho ED1 (SVAM, SDBR) giúp VTI xây dựng giải pháp độc lập, không phụ thuộc vào nhà cung cấp thiết bị đo hay phần mềm SCADA của EVN [S1].
*   **Khả năng cạnh tranh:** Giải pháp DT của VTI có thể định vị là "nền tảng trung gian" (middleware) tích hợp dữ liệu đa miền (DGA + PD + Nhiệt) theo mô hình Hybrid (White-box vật lý + Grey-box AI), đáp ứng yêu cầu của **CIGRE TB 995** về việc giảm khoảng cách thực tế (reality gap) và báo cáo dưới dạng khoảng giá trị thay vì con số tuyệt đối [S6][S7].
*   **Tuân thủ & An ninh:** Áp dụng AAS làm "hộ chiếu số" giúp quản lý vòng đời tài sản minh bạch. Đồng thời, việc xử lý dữ liệu quan trọng (vận hành lưới) trên hạ tầng nội bộ (on-premise/cloud Việt Nam) là lợi thế lớn trước khi Luật An ninh dữ liệu hiệu lực [S2].
*   **Khả thi tại VN:** Có thể triển khai theo lộ trình: Giai đoạn 1 (2026-2027) xây dựng DT mô tả (Descriptive) dựa trên DGA/Nhiệt độ chuẩn IEC 60076-7; Giai đoạn 2 mở rộng sang chẩn đoán dự báo với các LN mới.

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định nội bộ EVN/EVNNPT:** Chưa có văn bản cụ thể về quy trình, đặc tính kỹ thuật mẫu cho trạm không người trực hoặc danh mục dữ liệu quan trọng cần lưu trữ trong nước [S2].
    *   *Nơi kiểm chứng:* Bộ Giao thông Vận tải (nếu liên quan hạ tầng), EVN, EVNNPT; tra cứu **Nghị định 356/2025/NĐ-CP** và **Dự thảo Luật An ninh dữ liệu**.
*   **Hồ sơ mời thầu (HSMT):** Chưa có số liệu thực tế về tiêu chí kỹ thuật và giá trần cho hạng mục giám sát online MBA trong các HSMT gần đây.
    *   *Nơi kiểm chứng:* Phòng Đấu thầu EVN, Cổng thông tin điện tử của Tổng công ty Điện lực miền/địa phương.
*   **Thống kê sự cố:** Chưa có báo cáo nội bộ thống kê tỷ lệ sự cố MBA theo nguyên nhân (cuộn dây vs sứ) để hiệu chỉnh mô hình DT.
    *   *Nơi kiểm chứng:* Phòng Kỹ thuật hệ thống, Ban Quản lý vận hành của EVN/EVNNPT.

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 PDF SICAM Q200 IEC 61850 Logical Nodes and Data Objects – support.industry.siemens.com (Chính thức): https://support.industry.siemens.com/cs/attachments/109744900/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf
- [W3] 🏛 SICAM_Q200_IEC61850_Logical_Nodes_US.pdf – cache.industry.siemens.com (Chính thức): https://cache.industry.siemens.com/dl/files/900/109744900/att_1013664/v1/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf
- [W4] 🏛 3D Design/BIM/Digital Twin for Electrical Substation - Exaggerated Expectations, Current Realities, and Future Opportunities - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/b3-301-2020-3d-designbimdigital-twin-for-electrical-substation-exaggerated-expectations-current-realities-and-future-opportunities.html
- [W5] 🏛 Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61970/61968`, `IEC 62470`

## Nguồn trong kho
- [S1] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S5] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] 995 (2).pdf – tr.39
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] PDF SICAM Q200 IEC 61850 Logical Nodes and Data Objects – https://support.industry.siemens.com/cs/attachments/109744900/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf
- [W3] SICAM_Q200_IEC61850_Logical_Nodes_US.pdf – https://cache.industry.siemens.com/dl/files/900/109744900/att_1013664/v1/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf
- [W4] 3D Design/BIM/Digital Twin for Electrical Substation - Exaggerated Expectations, Current Realities, and Future Opportunities - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b3-301-2020-3d-designbimdigital-twin-for-electrical-substation-exaggerated-expectations-current-realities-and-future-opportunities.html
- [W5] Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html