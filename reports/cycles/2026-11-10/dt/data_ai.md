# 🧬 Digital Twin ngành điện · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế Health Index giải thích được cho MBA với dữ liệu online + lịch sử

**Câu hỏi:** Phương pháp thiết kế Health Index nào kết hợp hiệu quả giữa mô hình vật lý và dữ liệu giám sát online/lịch sử để tạo ra chỉ số sức khỏe thiết bị có thể giải thích được (explainable AI) cho vận hành viên?

_Engine: local/qwen3.5:9b_

# Báo cáo: Thiết kế Health Index giải thích được (Explainable AI) cho Digital Twin MBA

## 1. Kết luận chính
Để xây dựng chỉ số sức khỏe thiết bị (Health Index) có thể giải thích được cho vận hành viên tại Việt Nam, VTI nên áp dụng kiến trúc **Hybrid Physics-ML** kết hợp giữa mô hình vật lý chuẩn (IEC 60076-7/IEEE C57.91) và dữ liệu giám sát online. Phương pháp này tận dụng độ tin cậy của mô hình vật lý để đảm bảo tính giải thích (Explainability) và dùng ML để bù đắp khi thiếu dữ liệu hoặc hiệu chỉnh tham số theo hiện trường [S4], [S7]. Chỉ số nên được thiết kế dưới dạng **Multi-state** (đa trạng thái rời rạc) thay vì giá trị liên tục, phù hợp với quy trình ra quyết định của EVN [S4].

## 2. Phân tích kỹ thuật
*   **Kiến trúc Hybrid Physics-ML:** Thay vì dùng thuần túy Data-driven (dễ "hộp đen"), VTI nên kết hợp mô hình vật lý (White-box/Grey-box) để tính toán nhiệt độ và lão hóa, kết hợp với ML (Data-driven) để phát hiện bất thường trong dữ liệu DGA hoặc rung động. CIGRE TB 995 khuyến nghị tiếp cận Hybrid khi thiếu dữ liệu thiết kế độc quyền [S4].
*   **Xử lý dữ liệu & Thiếu hụt:** Sử dụng kỹ thuật Synthetic Data (SMOTE) để cân bằng tập dữ liệu huấn luyện cho các trường hợp lỗi hiếm, và áp dụng mô hình đa trạng thái (Multi-state modeling) dựa trên FMEA để xác định ngưỡng chuyển đổi từ "Bình thường" sang "Suy giảm" [S4].
*   **Giải thích kết quả (Explainability):** Sử dụng các phương pháp SHAP hoặc LIME để giải thích đầu ra của mô hình ML, đồng thời ưu tiên hiển thị kết quả dưới dạng khoảng giá trị (bounded ranges) thay vì một con số tuyệt đối để giảm rủi ro sai lệch [S4].
*   **Chuẩn hóa:** Đảm bảo tích hợp theo chuẩn IEC 60076-7 cho tính toán nhiệt và IEC 61850-90-3 cho truyền thông dữ liệu, tránh Vendor lock-in [S1], [S4].

## 3. Ý nghĩa cho VTI (Khả năng cạnh tranh & Thị trường VN)
*   **Lợi thế cạnh tranh:** Trong khi các hãng quốc tế (Siemens, Hitachi) có lợi thế về dữ liệu thiết kế gốc ("born connected") của MBA tự sản xuất [S3], [S8], VTI có cơ hội bứt phá bằng việc cung cấp giải pháp **Hiệu chuẩn tham số vật lý** dựa trên dữ liệu đo đạc thực tế tại Việt Nam (giống cách Dynamic Ratings làm) và khả năng xử lý đa nguồn dữ liệu từ các hãng khác nhau [S5].
*   **Tính khả thi tại VN:**
    *   **Tuân thủ pháp lý:** Giải pháp chạy On-premise hoặc Hybrid Cloud tại Việt Nam là bắt buộc để đảm bảo an ninh mạng trước khi Luật An ninh dữ liệu (dự kiến 2027) có hiệu lực và dữ liệu vận hành lưới được xếp vào danh mục quan trọng [S6].
    *   **Phù hợp tổ chức:** Mô hình "chạy DT offline song song" trước khi đưa vào vận hành thật giúp kiểm soát rủi ro và Reality Gap, phù hợp với văn hóa quản lý chặt chẽ của EVN/NPT [S1].
*   **Chiến lược triển khai:** Bắt đầu từ Use Case giá trị cao (Quá tải có kiểm soát, Bảo dưỡng dự báo) theo 5 cấp năng lực DT, tập trung vào mô hình Descriptive/Predictive trước khi tiến tới Prescriptive [S4], [S1].

## 4. Câu hỏi mở / Dữ liệu cần bổ sung
*   **Dữ liệu thiết kế:** Cần thu thập hồ sơ thiết kế chi tiết (heat-run test, thông số cuộn dây) của các MBA đang vận hành tại EVN để hiệu chỉnh mô hình vật lý; hiện tại đây là dữ liệu độc quyền của nhà chế tạo [S3].
*   **Thống kê sự cố:** Cần báo cáo thống kê nội bộ về tần suất và nguyên nhân hư hỏng MBA (đặc biệt là cuộn dây chiếm >40% theo Camlin) để xây dựng ma trận chấm điểm FMEA chính xác cho Health Index [S5], [S7].
*   **Tiêu chuẩn pháp lý:** Cần đối chiếu văn bản gốc Luật Điện lực 2024 và Nghị quyết 57-NQ/TW để xác nhận danh mục dữ liệu quan trọng cụ thể [S6].

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1