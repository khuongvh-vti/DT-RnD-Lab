# 🧬 Digital Twin ngành điện · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế Health Index & Xử lý Cold Start

**Câu hỏi:** Đề xuất công thức tính Health Index giải thích được cho MBA dựa trên dữ liệu online + lịch sử thí nghiệm, và phương pháp phát hiện bất thường khi thiếu dữ liệu lịch sử (Cold Start).

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Thiết kế Health Index & Xử lý Cold Start cho Digital Twin MBA

## 1. Kết luận chính – Điểm mới tìm được
*   **Công thức Health Index (HI):** Không nên dùng "Accuracy" để đánh giá mô hình dự báo do dữ liệu sự cố cực hiếm [S5]. Cần chuyển sang chỉ số **Matthews Correlation Coefficient (MCC)** hoặc xây dựng HI dạng **Multi-state** dựa trên ma trận chấm điểm tích hợp nhiều nguồn lỗi (nhiệt, DGA, OLTC) thay vì một con số duy nhất [S7][S6].
*   **Giải pháp Cold Start:** Khi thiếu dữ liệu lịch sử, không thể dùng thuần túy Data-driven. Cần áp dụng mô hình **Hybrid Physics-ML**: Dùng mô hình vật lý đơn giản (như IEC 60076-7) làm "xương sống" để ước lượng trạng thái ban đầu, sau đó tinh chỉnh bằng ML khi có dữ liệu thực tế [S4][S5].
*   **Mức độ khả thi:** VTI có thể đạt mức năng lực **Descriptive (Cấp 1)** ngay lập tức và tiến tới **Diagnostic (Cấp 2)** trong 6-12 tháng nếu tập trung vào tích hợp dữ liệu đa miền (nhiệt + DGA + OLTC) thay vì chỉ hiển thị số liệu [S3][S5].

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
### A. Công thức Health Index (HI) giải thích được cho Ban Giám đốc
Để thuyết phục MBA, HI cần là một chỉ số tổng hợp phản ánh "sức khỏe còn lại" chứ không phải xác suất lỗi đơn lẻ.
*   **Cơ sở lý thuyết:** CIGRE TB 761 đề xuất phương pháp **Transformer Assessment Index (TAI)** dựa trên 5 bước: Xác định mục đích, dạng hỏng, cách đánh giá, ma trận chấm điểm hiệu chuẩn và tính toán tổng hợp [S7].
*   **Công thức đề xuất:** HI được xây dựng từ sự kết hợp của các chỉ số con (Sub-indices) theo trọng số ($w_i$):
    $$HI = \sum_{i=1}^{n} w_i \cdot f(\text{State}_i)$$
    Trong đó:
    *   $\text{State}_i$: Trạng thái của từng dạng hỏng (Nhiệt độ, DGA, OLTC, Rung).
    *   $f(\dots)$: Hàm chuyển đổi trạng thái (ví dụ: dựa trên Duval Triangle cho DGA [S7] hoặc đường cong nhiệt IEC 60076-7 [S4]).
    *   $w_i$: Trọng số quan trọng của từng phần tử (ví dụ: lỗi cách điện dầu có thể có $w$ cao hơn lỗi làm mát).
*   **Đánh giá mô hình:** Thay vì dùng Accuracy (vô dụng với dữ liệu mất cân bằng), sử dụng **Matthews Correlation Coefficient (MCC)** để đo lường chất lượng dự báo [S5].

### B. Xử lý Cold Start (Thiếu dữ liệu lịch sử)
*   **Vấn đề:** Dữ liệu vận hành thường không có sự cố, khiến mô hình ML học được 99% "bình thường" nhưng vô dụng [S5].
*   **Giải pháp Hybrid Physics-ML:**
    *   **Giai đoạn đầu (Cold Start):** Sử dụng mô hình vật lý đơn giản (Lumped parameter thermal model theo IEC 60076-7) để ước lượng nhiệt độ và trạng thái cơ bản dựa trên thông số thiết kế và dữ liệu môi trường hiện tại [S4].
    *   **Giai đoạn tinh chỉnh:** Khi có dữ liệu đo đạc thực tế, dùng thuật toán ML (ví dụ: k-NN hoặc Random Forest) để hiệu chỉnh các tham số vật lý, thu hẹp "Reality gap" (khoảng cách thực tế) [S5].
    *   **Xử lý thiếu dữ liệu:** Áp dụng kỹ thuật sinh dữ liệu cân bằng (**SMOTE**) hoặc dùng mô hình đa trạng thái (**Multi-state modeling**) để biểu diễn sức khỏe qua các mức rời rạc thay vì nhị phân [S6][S7].

## 3. Ý nghĩa cho VTI (Giải pháp, Cạnh tranh, Khả thi tại VN)
*   **Chiến lược cạnh tranh:** VTI không cần bán "Black-box AI" ngay lập tức. Điểm mạnh là giải pháp **Hybrid** (Vật lý + Dữ liệu), giúp khách hàng tin tưởng hơn khi thiếu dữ liệu lịch sử – một rào cản lớn của các nhà cung cấp nước ngoài tại Việt Nam [S5].
*   **Khả năng tích hợp:** Kiến trúc phải tuân thủ tiêu chuẩn mở (**IEC 61850**, CIGRE TB 995) để tránh bị khóa bởi vendor (vendor lock-in), cho phép VTI tích hợp cảm biến của nhiều hãng khác nhau vào hệ sinh thái Digital Twin [S4][S8].
*   **Phù hợp bối cảnh EVN:** Với quy định về an ninh dữ liệu và xu hướng chuyển đổi số, giải pháp chạy **On-premise** (tại Việt Nam) kết hợp mô hình Hybrid là lựa chọn tối ưu để đảm bảo tuân thủ Luật An ninh dữ liệu (dự kiến 2027) và đáp ứng yêu cầu giám sát trạm không người trực [S3][S5].
*   **Mục tiêu 12 tháng:** Tập trung xây dựng hệ thống ở mức năng lực **Descriptive** (hiển thị thời gian thực, giám sát từ xa) và tiến tới **Diagnostic** (phát hiện bất thường sớm) thay vì cố gắng đạt ngay Predictive/Autonomous [S3][S5].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy định pháp lý cụ thể:** Chưa có văn bản chính thức từ EVN/EVNNPT quy định chi tiết về "hệ thống điều khiển máy tính" hay "quy trình giám sát online" cho trạm không người trực; cũng chưa rõ danh mục dữ liệu quan trọng/cốt lõi (do Thủ tướng ban hành) có bao gồm cụ thể dữ liệu vận hành MBA hay không.
    *   *Nơi kiểm chứng:* Tra cứu **Luật Điện lực 2024**, **Nghị quyết 57-NQ/TW**, và các văn bản hướng dẫn thi hành của EVN/EVNNPT về trạm biến áp không người trực; liên hệ bộ phận Pháp chế để xác nhận danh mục dữ liệu quan trọng.
*   **Hồ sơ mời thầu (HSMT):** Chưa có thông tin về các HSMT gần đây của EVN cho hạng mục giám sát online MBA (110–500 kV) để biết tiêu chí kỹ thuật và giá trần thực tế.
    *   *Nơi kiểm chứng:* Truy cập cổng đấu thầu điện tử hoặc yêu cầu bộ phận kinh doanh cung cấp dữ liệu HSMT gần nhất.
*   **Thống kê sự cố:** Chưa có số liệu thống kê cụ thể về tần suất và loại sự cố MBA của EVN/EVNNPT để hiệu chuẩn trọng số ($w_i$) trong công thức HI.
    *   *Nơi kiểm chứng:* Yêu cầu báo cáo nội bộ từ EVN hoặc các đơn vị vận hành lưới điện.

## Nguồn Internet
- [W1] 🏛 Design and Demonstration of an IEC 61850-Based Distribution Substation ... – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/document/10969000
- [W2] 🏛 A Health Index Construction Framework for Prognostics Based on Feature Fusion and Constrained Optimization | IEEE Journals & Magazine | IEEE Xplore – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/abstract/document/9512068
- [W3] 🏛 Digital twins for power transformers – Concept and future perspectives | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] 🏛 Application of digital twin technology in the field of substation equipment operation and maintenance - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/a3-10286-2022-application-of-digital-twin-technology-in-the-field-of-substation-equipment-operation-and-maintenance.html
- [W5] 🏛 Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [W1] Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- [W2] A Health Index Construction Framework for Prognostics Based on Feature Fusion and Constrained Optimization | IEEE Journals & Magazine | IEEE Xplore – https://ieeexplore.ieee.org/abstract/document/9512068
- [W3] Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- [W4] Application of digital twin technology in the field of substation equipment operation and maintenance - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/a3-10286-2022-application-of-digital-twin-technology-in-the-field-of-substation-equipment-operation-and-maintenance.html
- [W5] Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html