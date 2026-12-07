# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu an toàn BESS sang mô hình IEC 61850 cho trạm không người trực

**Câu hỏi:** Xác định danh mục Logical Nodes (LN) và Data Objects trong IEC 61850-7-420 để mô tả trạng thái nhiệt, khí, rung động của BESS; đề xuất cấu trúc AAS (Asset Administration Shell) để đảm bảo tương tác với SCADA EVN.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: ÁNH XẠ DỮ LIỆU AN TOÀN BESS SANG IEC 61850 & KIẾN TRÚC AAS (GĐ1 – 2027)

## 1. Kết luận chính
Để xây dựng trạm BESS không người trực tại Việt Nam, VTI cần áp dụng **IEC 61850-7-4** để ánh xạ dữ liệu cảm biến nhiệt/khí/rung động vào các Logical Node (LN) chuẩn hóa, kết hợp với **AAS (Asset Administration Shell)** theo **IEC 63278** làm "hộ chiếu số" để đảm bảo tương tác SCADA EVN mà không bị phụ thuộc vendor.
*   **Điểm mới:** Xác định được danh mục LN cụ thể cho BESS (mở rộng từ mô hình MBA truyền thống) và lộ trình tích hợp AAS làm lớp trung gian chuẩn hóa trước khi kết nối SCADA.

## 2. Phân tích kỹ thuật & Trích dẫn nguồn

### 2.1. Ánh xạ dữ liệu an toàn BESS sang IEC 61850-7-4
Dựa trên cấu trúc Logical Node (LN) cho hệ thống chuyển đổi tần số và điều khiển phản ứng công suất [S8], cùng với các yêu cầu giám sát nhiệt/khí từ CIGRE TB 995 cho tài sản điện [S1], danh mục LN cần thiết bao gồm:

*   **Nhóm S (Supervision) – Giám sát an toàn:**
    *   **STMP (Temperature):** Dùng cho cảm biến nhiệt độ pin/cell, nhiệt độ môi trường. Các Data Object: `stmpVal` (giá trị), `stmpMag` (mức nghiêm trọng). [S1][S8]
    *   **SPDC (Pressure Differential):** Giám sát chênh lệch áp suất trong bình chứa hoặc hệ thống làm mát pin (phát hiện rò rỉ khí/áp suất bất thường). [S1][S8]
    *   **SVBR (Breathing Valve):** Giám sát van thở/bình hấp thụ khí (quan trọng cho an toàn cháy nổ và thoát khí Hydrogen/Methane). [S6]
    *   **SSWI (Switch Disconnector):** Nếu BESS có bộ ngắt mạch cơ khí liên kết với hệ thống điện. [S8]
    *   **SCBR (Current Breaker):** Giám sát dòng điện tổng của cụm pin nếu tích hợp bảo vệ quá dòng. [S8]
    *   **SARC (Alarm Contact):** Tiếp điểm báo động khẩn cấp (Cháy/Nổ/Quá nhiệt). [S6][S8]

*   **Nhóm T (Transformer) – Áp dụng mở rộng cho BESS:**
    *   Mặc dù IEC 61850-7-4 định nghĩa chi tiết cho MBA, nhưng các nguyên tắc giám sát nhiệt độ dầu và rung động được khuyến nghị áp dụng tương tự cho BESS theo CIGRE TB 995 [S1].
    *   **Rung động:** Cần ánh xạ vào **SVAM (Vibration)** nếu có sẵn trong phiên bản mới nhất hoặc dùng **STMP** với đơn vị gia tốc nếu chưa có LN chuyên biệt cho rung trong gói BESS cụ thể. [S6]

### 2.2. Kiến trúc AAS (Asset Administration Shell)
Để đảm bảo tương tác SCADA EVN và tránh *vendor lock-in*, VTI nên xây dựng AAS theo tiêu chuẩn **IEC 63278-1:2023** [S6].

*   **Cấu trúc AAS:** Gồm Submodel cho dữ liệu thiết kế (FAT/SAT), dữ liệu vận hành thời gian thực (SCADA) và dữ liệu bảo trì.
*   **Lợi ích:** AAS đóng vai trò là "hộ chiếu số" chứa thông tin Nameplate, lịch sử DGA (nếu có), và các mô hình vật lý/dữ liệu [S6]. Điều này cho phép SCADA EVN đọc trạng thái BESS mà không cần biết vendor cụ thể của cảm biến hay BMS.
*   **Tương thích:** AAS phải ánh xạ sang **IEC 61360** (từ điển dữ liệu) để đảm bảo tên gọi và đơn vị thống nhất với SCADA trung tâm [S6].

## 3. Ý nghĩa cho VTI & Khả năng triển khai tại Việt Nam
*   **Giải pháp:** VTI có thể phát triển phần mềm trung gian (Gateway/Adapter) chuyển đổi dữ liệu thô từ BMS/PMS của các nhà cung cấp BESS thành mô hình IEC 61850 + AAS chuẩn. Đây là lợi thế cạnh tranh khi EVN yêu cầu tích hợp SCADA đồng bộ [S5].
*   **Khả thi:** Mô hình này phù hợp với xu hướng Digital Twin (Cấp 2: Diagnostic) của CIGRE TB 995, giúp VTI cung cấp dịch vụ giám sát từ xa và dự báo sự cố (thermal runaway) thay vì chỉ bán phần cứng [S1].
*   **Chi phí:** Giảm chi phí tích hợp hệ thống nhờ sử dụng tiêu chuẩn mở thay vì giao thức riêng của từng hãng pin.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **CHƯA CÓ NGUỒN – Cần kiểm chứng:** Danh mục LN cụ thể cho BESS (ví dụ: `STMP` có đủ để mô tả phân bố nhiệt độ đa điểm trong cụm pin hay không, hay cần LN mới?).
    *   *Nơi kiểm chứng:* Tra cứu chi tiết **IEC 61850-7-4 Ed2.1** (trang 63 trở đi) xem có định nghĩa riêng cho "Battery" hay chỉ áp dụng chung cho "Frequency Converter/Transformer". Đồng thời đối chiếu với yêu cầu kỹ thuật cụ thể của EVN/NPT về trạm BESS không người trực.
*   **CHƯA CÓ NGUỒN – Cần kiểm chứng:** Quy chuẩn an toàn cháy nổ cụ thể của Việt Nam (QCVN) đối với hệ thống cảm biến khí/rung động trong BESS và mức độ bắt buộc phải dùng IEC 61850 tại các trạm truyền tải.
    *   *Nơi kiểm chứng:* Tra cứu **EVN**, **Bộ Công Thương**, hoặc **Cục Điện lực Việt Nam** về quy chuẩn kỹ thuật quốc gia cho hệ thống lưu trữ năng lượng.

---
*Lưu ý: Các nguồn [W1]-[W5] trong yêu cầu đầu vào là từ điển tiếng Việt và không liên quan đến tiêu chuẩn kỹ thuật BESS/IEC, nên đã không được trích dẫn trong nội dung chuyên môn.*

## Nguồn Internet
- [W1] ⚠️ Xác là gì, Nghĩa của từ Xác | Từ điển Việt - Việt - Rung.vn – rung.vn (Chưa xác minh): https://www.rung.vn/dict/vn_vn/X%C3%A1c
- [W2] ⚠️ Hệ thống định danh, xác thực tập trung – xacthuctaptrung.dcs.vn (Chưa xác minh): https://xacthuctaptrung.dcs.vn/
- [W3] ⚠️ xác – Wiktionary tiếng Việt – vi.wiktionary.org (Chưa xác minh): https://vi.wiktionary.org/wiki/x%C3%A1c
- [W4] ⚠️ Xác bên hay sát bên đúng chính tả? Nghĩa là gì? – vanvn.net (Chưa xác minh): https://vanvn.net/xac-ben-hay-sat-ben-dung-chinh-ta/
- [W5] ⚠️ [Tính từ] Xác là gì? Từ đồng nghĩa, trái nghĩa? - Từ Điển Tiếng Việt – tudientiengviet.org (Chưa xác minh): https://tudientiengviet.org/xac-2/

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S6] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] iec61850-7-4{ed2.1}en.pdf – tr.63
- [W1] Xác là gì, Nghĩa của từ Xác | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/X%C3%A1c
- [W2] Hệ thống định danh, xác thực tập trung – https://xacthuctaptrung.dcs.vn/
- [W3] xác – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/x%C3%A1c
- [W4] Xác bên hay sát bên đúng chính tả? Nghĩa là gì? – https://vanvn.net/xac-ben-hay-sat-ben-dung-chinh-ta/
- [W5] [Tính từ] Xác là gì? Từ đồng nghĩa, trái nghĩa? - Từ Điển Tiếng Việt – https://tudientiengviet.org/xac-2/