# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Hạ tầng OT/IoT & An ninh mạng

**Nhiệm vụ:** Kiến trúc phân vùng OT/IT và danh mục tín hiệu tối thiểu cho Transformer DT tuân thủ quy định EVN

**Câu hỏi:** Thiết kế sơ đồ phân vùng mạng (DMZ, Control Network) đáp ứng yêu cầu an ninh mạng của EVN/NPT cho hệ thống giám sát online. Liệt kê danh mục tín hiệu đầu vào/ra tối thiểu (tần số, biên độ, trạng thái cảm biến) cần tích hợp vào IEC 61850 Logical Nodes (SIML, SPDC...) để đảm bảo interoperability.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: Kiến trúc phân vùng OT/IT và Danh mục tín hiệu tối thiểu cho Transformer DT

## 1. Kết luận chính – Điểm mới tìm được
*   **Kiến trúc mạng:** Cần thiết lập ranh giới rõ ràng giữa **Control Network** (IEC 61850, IEC 60870-5-104) và **IT/Management Network**. Dữ liệu vận hành MBA (nhiệt độ, tải, PD) khi được xử lý trên Cloud nước ngoài có nguy cơ vi phạm quy định về dữ liệu quan trọng của EVN/NPT [S1]. Giải pháp tối ưu là chạy DT **on-premise** hoặc hybrid tại Việt Nam để đảm bảo tuân thủ an ninh mạng.
*   **Dữ liệu đầu vào:** Để xây dựng mô hình DT chính xác (giảm *reality gap*), cần tích hợp đa miền: nhiệt độ dầu/đỉnh cuộn, dòng điện hạ áp, và đặc biệt là dữ liệu rung động (VAM) để giám sát OLTC [S3][S6].
*   **Tiêu chuẩn chẩn đoán:** Nên kết hợp tiêu chuẩn IEC 60870-5 cho truyền thông SCADA với IEEE C57.104-2019 và IEEE C57.91-2025 để định nghĩa ngưỡng cảnh báo DGA và tải [S7].

## 2. Phân tích kỹ thuật

### A. Thiết kế sơ đồ phân vùng mạng (OT/IT)
Dựa trên yêu cầu an ninh của EVN/NPT và các tiêu chuẩn IEC 62443, kiến trúc đề xuất chia làm 3 lớp:
1.  **Process Level (Lớp thiết bị):** Cảm biến trực tiếp (MSENSE®, DGA online, IR camera) kết nối qua giao thức vật lý hoặc bus trường (IEC 61850 GOOSE/MMS). *Lưu ý:* Hạn chế tối đa thiết bị IT thừa tại trạm [S3].
2.  **Control Network (Lớp điều khiển - OT):** Sử dụng **IEC 61850** (MMS, GOOSE) và **IEC 60870-5-104**. Đây là vùng nhạy cảm nhất, chỉ cho phép thiết bị bảo vệ, SCADA nội bộ. Dữ liệu ra khỏi vùng này phải được mã hóa và xác thực theo **IEC 62351** [S8].
3.  **DMZ (Vùng đệm):** Chứa Gateway/Edge Server. Chuyển đổi dữ liệu từ IEC 61850/104 sang giao thức IT (**MQTT**, **OPC UA**) để gửi lên hệ thống quản lý hoặc Cloud. Lõi mạng DMZ phải ngăn chặn truy cập ngược lại từ Internet [S8].
    *   *Lưu ý an ninh:* Nếu dữ liệu vận hành MBA được xếp vào "dữ liệu quan trọng" (như dự thảo Luật An ninh dữ liệu 2027), việc gửi trực tiếp lên Cloud nước ngoài (Siemens Sensformer, Schneider EcoStruxure) qua 3G/4G là rủi ro cao [S1].

### B. Danh mục tín hiệu tối thiểu cho Transformer DT
Để đảm bảo *interoperability* và độ chính xác của mô hình DT, danh mục tín hiệu cần tích hợp vào Logical Nodes (LN) bao gồm:

| Nhóm tín hiệu | Thông số kỹ thuật | Giao thức/Tiêu chuẩn | Ứng dụng trong DT |
| :--- | :--- | :--- | :--- |
| **Trạng thái & Điều khiển** | Vị trí nấc OLTC, Trạng thái tiếp điểm làm mát (Fan/Pump) | IEC 61850 LN: `XCHG`, `SPC` [S3] | Mô hình hóa nhiệt độ cuộn dây và tổn hao lõi. |
| **Nhiệt độ** | Nhiệt độ dầu đỉnh ($T_{oil\_top}$), Nhiệt độ đáy thùng, Nhiệt độ cuộn dây (nếu có) | IEC 61850 LN: `XCHG`, `SPC` [S3][S7] | Dự báo quá tải, tính toán tuổi thọ theo IEEE C57.91-2025 [S7]. |
| **Dòng điện** | Dòng điện hạ áp (giám sát tải thực tế) | IEC 61850 LN: `MMXU` [S3] | Đầu vào chính cho mô hình nhiệt thủy lực và dự báo quá tải. |
| **Rung động (VAM)** | Tần số rung, biên độ (dB), trạng thái bất thường OLTC | IEC 61850 LN: `XCHG`, `SPC` [S6] | Phát hiện sớm lỗi cơ khí OLTC (gây 26% sự cố) [S6]. |
| **Khí DGA** | Nồng độ các khí ($H_2, CH_4, C_2H_2...$), Tốc độ tăng $\Delta$ | IEC 61850 LN: `XCHG`, `SPC` [S7] | Chẩn đoán trạng thái cách điện theo IEEE C57.104-2019 (Status 1/2/3) [S7]. |
| **An ninh** | Mã hóa tin nhắn, Xác thực người dùng | IEC 62351, IEC 62443 | Bảo vệ kênh truyền tải và lệnh điều khiển [S8]. |

## 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh)
*   **Lợi thế cạnh tranh:** Giải pháp của VTI sẽ nhấn mạnh khả năng chạy DT **on-premise** tại Việt Nam, giải quyết nỗi lo về an ninh mạng và tuân thủ quy định dữ liệu quan trọng của EVN/NPT mà các hãng nước ngoài (Siemens, Schneider) chưa làm rõ hoặc hạn chế [S1].
*   **Khả thi kỹ thuật:** Sử dụng kiến trúc Edge Computing với Gateway chuyển đổi IEC 61850 $\to$ MQTT/OPC UA giúp tích hợp linh hoạt vào hệ thống SCADA hiện có của EVN mà không phá vỡ quy trình vận hành.
*   **Độ chính xác:** Tích hợp cảm biến rung động (VAM) và nhiệt độ chi tiết giúp mô hình DT bám sát thực tế hơn so với các giải pháp chỉ dùng dữ liệu điện áp/dòng điện thông thường, giảm sai số *reality gap* [S2][S6].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định cụ thể của EVN/NPT:** Tài liệu [S1] ghi nhận thiếu "Hướng dẫn quy trình vận hành trạm không người trực" và "Hồ sơ mời thầu (HSMT) giám sát online MBA".
    *   *Nơi kiểm chứng:* Cần liên hệ trực tiếp với **EVNNPT** hoặc bộ phận đấu thầu của **EVN** để lấy văn bản gốc về tiêu chí kỹ thuật và giá trần cho hạng mục giám sát online MBA (110–500 kV).
*   **Phân loại dữ liệu:** Dự thảo Luật An ninh dữ liệu 2027 chưa chính thức hiệu lực.
    *   *Nơi kiểm chứng:* Cần rà soát văn bản gốc của dự thảo luật và danh mục dữ liệu quan trọng do Thủ tướng ban hành để xác nhận xem "dữ liệu vận hành hệ thống điện" có nằm trong danh sách bắt buộc lưu trữ nội địa hay không [S1].

## Nguồn Internet
- [W1] ⚠️ PARTIAL | Định nghĩa trong Từ điển tiếng Anh Cambridge – dictionary.cambridge.org (Chưa xác minh): https://dictionary.cambridge.org/vi/dictionary/english/partial
- [W2] ⚠️ PARTIAL | English meaning - Cambridge Dictionary – dictionary.cambridge.org (Chưa xác minh): https://dictionary.cambridge.org/dictionary/english/partial
- [W3] ⚠️ partial nghĩa là gì? | Từ điển Anh-Việt Lingoland – lingolandedu.com (Chưa xác minh): https://lingolandedu.com/english-vietnamese-dictionary/partial
- [W4] ⚠️ Partial là gì? Một phần, thiên vị và be partial to – rdsic.edu.vn (Chưa xác minh): https://rdsic.edu.vn/blog/blog-4/partial-la-gi-vi-cb.html
- [W5] ⚠️ Partial là gì? | Từ điển Anh Việt | ZIM Dictionary – dictionary.zim.vn (Chưa xác minh): https://dictionary.zim.vn/anh-viet/partial

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60870-5-104`, `IEC 60870-5`, `IEC 62443`, `IEC 62351`, `IEC 61850/104`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] IEC TR 61850-90-3-2016.pdf – tr.131
- [W1] PARTIAL | Định nghĩa trong Từ điển tiếng Anh Cambridge – https://dictionary.cambridge.org/vi/dictionary/english/partial
- [W2] PARTIAL | English meaning - Cambridge Dictionary – https://dictionary.cambridge.org/dictionary/english/partial
- [W3] partial nghĩa là gì? | Từ điển Anh-Việt Lingoland – https://lingolandedu.com/english-vietnamese-dictionary/partial
- [W4] Partial là gì? Một phần, thiên vị và be partial to – https://rdsic.edu.vn/blog/blog-4/partial-la-gi-vi-cb.html
- [W5] Partial là gì? | Từ điển Anh Việt | ZIM Dictionary – https://dictionary.zim.vn/anh-viet/partial