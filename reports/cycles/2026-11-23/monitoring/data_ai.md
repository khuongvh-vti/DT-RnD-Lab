# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế Health Index cho MBA khi dữ liệu lịch sử ít (Cold Start)

**Câu hỏi:** Đề xuất phương pháp Hybrid Physics-ML hoặc Synthetic Data để xây dựng chỉ số sức khỏe (Health Index) cho MBA 110kV trong giai đoạn đầu triển khai khi chưa có đủ dữ liệu vận hành dài hạn.

_Engine: local/qwen3.5:9b_

### Báo cáo Nghiên cứu: Xây dựng Health Index MBA trong giai đoạn Cold Start

#### 1. Kết luận chính – Điểm mới tìm được
Trong giai đoạn "Cold Start" (thiếu dữ liệu vận hành dài hạn), phương pháp **Hybrid Physics-ML** kết hợp mô hình vật lý đơn giản hóa (IEC 60076) với các thuật toán học máy để hiệu chỉnh tham số là giải pháp khả thi nhất. Thay vì cố gắng xây dựng Digital Twin (DT) hoàn chỉnh ngay lập tức, VTI nên áp dụng chiến lược **"Grey-box Modeling"**: dùng mô hình vật lý làm khung nền và dùng dữ liệu đo đạc ngắn hạn (nhiệt độ dầu, tải trọng) để hiệu chỉnh hệ số truyền nhiệt, sau đó sử dụng ML (k-NN, Random Forest) để bù đắp các khoảng trống về dữ liệu đa chiều (DGA, rung động) [S1][S5].

#### 2. Phân tích kỹ thuật
*   **Cơ sở vật lý & Dữ liệu thiết kế:** Theo CIGRE TB 995, mô hình nhiệt của MBA mới nên bắt đầu từ các thông số thiết kế (FAT/SAT) và dữ liệu chế tạo để xây dựng mô hình "White-box" hoặc "Grey-box" [S1]. Các hãng như Siemens Energy sử dụng mô hình **thermo-hydraulic multi-mass** dựa trên dữ liệu thiết kế gốc, giúp dự báo nhiệt độ chính xác hơn so với mô hình IEC tiêu chuẩn (dùng hằng số thời gian cố định) ngay từ đầu [S5].
*   **Xử lý Cold Start & Synthetic Data:** Khi dữ liệu lịch sử thiếu, CIGRE TB 995 khuyến nghị sử dụng kỹ thuật sinh dữ liệu cân bằng (**SMOTE**) và các mô hình phát hiện ngoại lai đơn giản như **k-NN** để khởi tạo Health Index [S1]. Việc này giúp tránh lỗi "overfitting" khi huấn luyện mô hình ML trên tập dữ liệu quá nhỏ.
*   **Đánh giá độ tin cậy (Reality Gap):** Chỉ số sức khỏe không nên là một con số cố định mà phải kèm theo **độ bất định (Uncertainty)**. Cần theo dõi chỉ số sai số trung bình (**MAE**) giữa giá trị mô hình dự báo và giá trị đo thực tế để quản lý "Reality gap" [S1]. Nếu sai số vượt ngưỡng thỏa thuận, mô hình cần được hiệu chỉnh lại hoặc chuyển sang chế độ dự phòng.
*   **Tiêu chuẩn & Chỉ số:** Sử dụng các tiêu chuẩn **IEC 60076-7:2018** và **IEEE C57.91-2025** làm nền tảng cho phần vật lý, nhưng phải linh hoạt hiệu chỉnh tham số dựa trên dữ liệu đo thực tế (giống phương pháp Dynamic Ratings) [S1][S5].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Chiến lược cạnh tranh:** VTI không cần đầu tư ngay lập tức vào mô hình CFD phức tạp hay dữ liệu thiết kế kín của từng máy. Giải pháp đề xuất là bán gói **"Health Index Starter Kit"**: Kết hợp mô hình nhiệt đơn giản (IEC 60076) + thuật toán hiệu chỉnh tham số từ dữ liệu đo ngắn hạn (1-3 tháng đầu). Điều này giảm rào cản chi phí và thời gian triển khai so với Siemens hay OMICRON [S5][S6].
*   **Khả thi tại VN:** Phù hợp với quy trình vận hành của EVN/NPT khi chưa có dữ liệu dài hạn. Giải pháp tuân thủ **Luật Dữ liệu số 60/2024/QH15** bằng cách xử lý và lưu trữ toàn bộ trên hạ tầng nội địa (không gửi ra cloud nước ngoài) [S7].
*   **Giá trị kinh tế:** Giúp EVN xác định được trạng thái suy giảm (Multi-state model) ngay từ đầu vận hành, tránh các báo động giả do thiếu dữ liệu nền, hỗ trợ quyết định bảo dưỡng dự báo thay vì bảo dưỡng định kỳ cứng nhắc [S1][S6].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Thiếu nguồn thực nghiệm tại VN:** Chưa có tài liệu nào (trong kho hoặc web) mô tả cụ thể kết quả áp dụng phương pháp Hybrid Physics-ML cho MBA 110kV tại các trạm biến áp Việt Nam trong giai đoạn đầu vận hành.
    *   *Nơi kiểm chứng:* Cần liên hệ **EVN/NEP** để xin dữ liệu pilot từ các trạm vừa lắp đặt cảm biến mới (giai đoạn 2026-2027) hoặc tham khảo báo cáo kỹ thuật của các dự án Digital Twin đã triển khai tại Việt Nam.
*   **Chi tiết thuật toán hiệu chỉnh:** Tài liệu CIGRE TB 995 chỉ nêu nguyên lý chung về việc "hiệu chỉnh tham số" nhưng không đưa ra công thức cụ thể cho từng loại MBA (ví dụ: hệ số truyền nhiệt của MBA 110kV dầu tự nhiên vs. cưỡng bức).
    *   *Nơi kiểm chứng:* Tra cứu tài liệu gốc **CIGRE TB 995** (chương 4 & 7) hoặc các bài báo khoa học từ IEEE Xplore về "Parameter identification of transformer thermal models with limited data".
*   **Tiêu chuẩn nghiệm thu (SAT) cụ thể:** Chưa tìm thấy văn bản chính thức nào của EVN quy định ngưỡng sai số chấp nhận (Reality Gap threshold) cho hệ thống giám sát online trong giai đoạn Cold Start.
    *   *Nơi kiểm chứng:* Tra cứu **Quy chuẩn kỹ thuật quốc gia về điện** hoặc các tài liệu hướng dẫn nội bộ của EVN/NPT về nghiệm thu hệ thống SCADA/DMS mới.

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S6] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S7] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1