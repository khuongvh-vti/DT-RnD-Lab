# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát online sang IEC 61850 Logical Nodes và CIM

**Câu hỏi:** Xây dựng bản ánh xạ cụ thể: Dữ liệu PD/DGA/Nhiệt độ từ cảm biến online cần được gán vào các Logical Node nào (SIML, SPDC, STMP, YPTR...) trong mô hình IEC 61850 để tương thích với SCADA/DT của EVN.

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT ONLINE SANG IEC 61850 LOGICAL NODES (LN) VÀ CIM

#### 1. Kết luận chính – Điểm mới tìm được
Dữ liệu giám sát online (PD, DGA, Nhiệt độ) không nên chỉ là giá trị thô mà phải được ánh xạ vào các **Logical Node (LN)** chuẩn theo IEC 61850-7-4 [S4] để đảm bảo tương thích với SCADA/DT của EVN.
*   **Dữ liệu PD:** Ánh xạ vào nhóm LN `SPDC` (Partial Discharge) hoặc `SIML` (Supervision of Machine/Losses) tùy mức độ chi tiết, kèm theo các thuộc tính `mAGC` (magnitude), `pGCT` (phase).
*   **Dữ liệu DGA:** Ánh xạ vào LN `SPDC` (xử lý như tín hiệu giám sát liên tục) hoặc tạo nhóm `SARC` (Supervision of Asset/Condition) mới nếu cần mô tả trạng thái tổng hợp, kết hợp với các giá trị khí cụ thể trong `Y2P0` (nếu có chuẩn hóa).
*   **Dữ liệu Nhiệt độ:** Ánh xạ vào LN `STMP` (Temperature) cho cảm biến rời hoặc `SPTR` (Transformer Temperature) cho cuộn dây/tấm chắn.
*   **Mô hình AAS:** Sử dụng IEC 63278 [S4] để đóng gói thông tin Asset (Nameplate, lịch sử DGA) làm "hộ chiếu số", hỗ trợ tích hợp với Digital Twin mà không phụ thuộc vào vendor cụ thể.

#### 2. Phân tích kỹ thuật & Ánh xạ tiêu chuẩn
*   **Cơ sở dữ liệu Logic (IEC 61850-7-4):** Theo [S4], các LN giám sát (`SARC`, `SCBR`, `SIMG`, `SPDC`, `STMP`) được định nghĩa rõ ràng.
    *   **PD:** Dữ liệu từ cảm biến UHF/HFCT/TEV (đo độ lớn, pha) nên ánh xạ vào **`SPDC`** (Supervision of Partial Discharge). Các thuộc tính cần thiết: `mAGC` (magnitude), `pGCT` (phase angle), `tPST` (time since last discharge) [S4]. Nếu chỉ giám sát sự kiện (có/không có PD), có thể dùng **`SWWI`** hoặc **`SSWI`**.
    *   **Nhiệt độ:**
        *   Nhiệt độ dầu/đầu sứ: Ánh xạ vào **`STMP`** (Supervision of Temperature) với thuộc tính `tVal` [S4].
        *   Nhiệt độ cuộn dây (trực tiếp hoặc suy ra): Ánh xạ vào **`SPTR`** (Transformer Temperature) hoặc **`SPDC`** nếu coi là tham số giám sát liên tục của máy biến áp [S4].
    *   **DGA:** Dữ liệu khí (H2, CO, C2H2...) thường không có LN chuẩn riêng trong 61850-7-4 cho từng loại khí. Cách tiếp cận được khuyến nghị bởi TB 995 và các vendor là ánh xạ vào **`SPDC`** với thuộc tính `mAGC` (nồng độ) hoặc tạo nhóm dữ liệu tùy chỉnh (`SARC`) để mô tả chỉ số rủi ro tổng hợp [S7][S4].
*   **Mô hình Thông tin & Asset Administration Shell:**
    *   Sử dụng **IEC 63278-1:2023** (AAS) để định nghĩa cấu trúc dữ liệu của MBA, bao gồm thông tin nameplate, lịch sử DGA và kết quả chẩn đoán [S4].
    *   Áp dụng **ISO/IEC 30173** [S4] để xác định các khái niệm thực thể trong Digital Twin.
    *   Sử dụng **CIM (IEC 61970/61968)** cho dữ liệu vận hành lưới và kết nối với SCADA của EVN thông qua giao diện chuẩn [S4].

#### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại VN)
*   **Khả năng tích hợp:** VTI có thể xây dựng lớp trung gian (Adapter) để đọc dữ liệu từ các thiết bị hiện hữu của EVNNPT (như GE MS 3000 [S5], OMICRON MONTRANO [S3]) và ánh xạ chúng vào mô hình IEC 61850/CIM chuẩn, giúp hệ thống DT của VTI tương thích với SCADA/DT quốc gia mà không cần thay thế phần cứng.
*   **Lợi thế cạnh tranh:** Thay vì bán thiết bị đo (như GE/Siemens), VTI có cơ hội cung cấp giải pháp **"Digital Twin Layer"** tích hợp dữ liệu đa nguồn (DGA, PD, Nhiệt) vào một mô hình thống nhất dựa trên AAS [S4], hỗ trợ ra quyết định cho EVN theo quy định về an ninh dữ liệu (xử lý on-premise tại VN) [S6].
*   **Tiêu chuẩn nghiệm thu:** Dựa trên CIGRE TB 995 và IEEE C57.104 [S1][S2] để xây dựng các ngưỡng cảnh báo (Status 1/2/3) làm cơ sở cho hợp đồng nghiệm thu SAT.

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giao thức thực tế tại EVNNPT:** Tài liệu [S5] chỉ nêu GE MS 3000 kết nối qua WAN, nhưng không rõ giao thức cụ thể (Modbus TCP, DNP3 hay IEC 61850 SCL) đang được dùng trong dự án Phú Lâm/Pleiku 2.
    *   *Nơi kiểm chứng:* Yêu cầu EVNNPT hoặc nhà thầu tích hợp (Công ty CP 3C) cung cấp tài liệu kỹ thuật hệ thống Perception Server hiện tại.
*   **Chi tiết ánh xạ DGA:** IEC 61850-7-4 chưa định nghĩa LN riêng cho từng loại khí DGA. Cần xác nhận xem EVN chấp nhận ánh xạ vào `SPDC` hay yêu cầu mở rộng chuẩn.
    *   *Nơi kiểm chứng:* Tra cứu thêm tài liệu **IEC 62271-202** (nếu có cập nhật mới về monitoring) hoặc tham vấn trực tiếp với đơn vị vận hành EVNNPT về quy chuẩn dữ liệu đầu vào cho SCADA/DT.
*   **Luật An ninh dữ liệu:** Dự thảo Luật An ninh dữ liệu [S6] chưa chính thức hiệu lực (dự kiến 01/12/2027). Cần xác nhận danh mục dữ liệu quan trọng có bao gồm cụ thể "dữ liệu vận hành MBA" hay không.
    *   *Nơi kiểm chứng:* Văn phòng Chính phủ hoặc Bộ TT&TT để đối chiếu văn bản gốc và danh mục dữ liệu quan trọng/cốt lõi.

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61970/61968`, `IEC 62271-202`

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S4] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S5] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1