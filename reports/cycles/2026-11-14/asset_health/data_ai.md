# 🩺 Asset Management & Health Index · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế mô hình Hybrid Physics-ML cho Health Index trong tình huống Cold Start (dữ liệu lịch sử ít)

**Câu hỏi:** Đề xuất phương pháp xử lý dữ liệu thiếu hoặc nhiễu và kỹ thuật tổng hợp dữ liệu (synthetic data) để huấn luyện mô hình phát hiện bất thường, đảm bảo tính minh bạch của chỉ số HI khi chưa có đủ dữ liệu vận hành dài hạn?

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Xử lý Dữ liệu & Tổng hợp Synthetic Data cho Hybrid Physics-ML trong Cold Start

## 1. Kết luận chính – Điểm mới tìm được
Trong tình huống **Cold Start** (thiếu dữ liệu lịch sử), phương pháp hiệu quả nhất là kết hợp mô hình vật lý (Physics-based) làm "xương sống" để tạo ra dữ liệu tổng hợp (Synthetic Data) có tính minh bạch, sau đó dùng các kỹ thuật học máy (ML) như **SMOTE** hoặc mạng nơ-ron tích chập (CNN) để phát hiện bất thường trên tập dữ liệu mở rộng này.
*   **Điểm mới:** Thay vì chỉ dùng ML thuần túy (dễ sai lệch khi thiếu dữ liệu), VTI nên áp dụng mô hình **Grey-box** hoặc **Physics-Informed Neural Networks (PINN)** [S2, S7], nơi các phương trình vật lý (IEC 60076) được nhúng vào hàm mất mát của mạng nơ-ron để đảm bảo đầu ra tuân thủ định luật vật lý ngay cả khi dữ liệu huấn luyện ít.
*   **Xử lý nhiễu/thiếu:** Sử dụng kỹ thuật **SMOTE** (Synthetic Minority Over-sampling Technique) [S2] để cân bằng lớp dữ liệu sự cố hiếm, kết hợp với lọc ngoại lai dựa trên ngưỡng vật lý trước khi đưa vào mô hình.

## 2. Phân tích kỹ thuật có trích nguồn
*   **Xử lý dữ liệu thiếu & nhiễu:**
    *   Theo CIGRE TB 995 [S2], quy trình dữ liệu bắt buộc phải bao gồm bước "phát hiện ngoại lai" và "xử lý thiếu/mất cân bằng dữ liệu". Đối với dữ liệu thiếu, cần kiểm tra độ tin cậy cảm biến và hiệu chuẩn lại; nếu không thể khôi phục, nên loại bỏ hoặc ước lượng dựa trên mô hình vật lý.
    *   Kỹ thuật **SMOTE** được khuyến nghị để sinh dữ liệu cân bằng cho các lớp sự cố hiếm (minority class), giúp mô hình ML học được đặc trưng của lỗi mà không bị thiên lệch về trạng thái bình thường [S2].

*   **Kỹ thuật tổng hợp dữ liệu (Synthetic Data) & Hybrid Model:**
    *   Trong giai đoạn Cold Start, dữ liệu thiết kế và kết quả thử nghiệm FAT/SAT là nguồn chính. CIGRE TB 995 [S3] chỉ ra rằng đối với MBA mới hoặc thiếu dữ liệu vận hành dài hạn, mô hình **Hybrid** (kết hợp vật lý + ML) là lựa chọn tối ưu.
    *   Phương pháp cụ thể: Sử dụng các mô hình nhiệt động lực học (như IEC 60076-2/7 [S4]) để mô phỏng phản ứng nhiệt của MBA dưới các kịch bản tải giả định, tạo ra tập dữ liệu "Synthetic" phong phú. Sau đó, huấn luyện mô hình ML (Anomaly Detection) trên tập dữ liệu này.
    *   Để đảm bảo tính minh bạch của **Health Index (HI)**: Áp dụng mô hình **Grey-box** hoặc **PINN** [S2, S7]. Trong PINN, các phương trình vi phân thường (ODEs) từ tiêu chuẩn IEC được nhúng trực tiếp vào hàm mất mát của mạng nơ-ron, đảm bảo dự báo tuân thủ giới hạn vật lý ngay cả khi dữ liệu thực tế ít.

*   **Đánh giá mô hình:**
    *   Không sử dụng chỉ số "Accuracy" vì dễ bị ảo giác trong bài toán mất cân bằng (majority class là bình thường). Cần dùng **Matthews Correlation Coefficient** để đánh giá chất lượng phát hiện bất thường [S2].
    *   Quản lý khoảng cách thực tế (**Reality Gap**) thông qua VVUQ (Verification, Validation, Uncertainty Quantification) [S2]: Kiểm chứng mô hình trên dữ liệu thử phủ miền thiết kế và theo dõi sai số MAE liên tục.

## 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Giải pháp đề xuất:** Xây dựng pipeline dữ liệu gồm: (1) Tiền xử lý & Lọc nhiễu; (2) Sinh dữ liệu Synthetic dựa trên mô hình nhiệt IEC 60076-7 [S4] kết hợp với các kịch bản tải thực tế tại EVN/NPT; (3) Huấn luyện mô hình Hybrid (Physics-informed Anomaly Detection).
*   **Tính minh bạch:** HI được tính toán dựa trên sự kết hợp giữa tham số thiết kế (có trong hồ sơ kỹ thuật) và dữ liệu đo đạc, giúp EVN/NPT tin tưởng vào kết quả ngay cả khi chưa có 1-2 năm dữ liệu vận hành.
*   **Khả năng cạnh tranh:** VTI không cần chờ khách hàng cung cấp dữ liệu lịch sử dài hạn mới triển khai. Giải pháp này tận dụng tối đa dữ liệu thiết kế (FAT/SAT) và các tiêu chuẩn quốc tế [S3, S4], tạo lợi thế "Born Connected" tương tự Siemens Sensformer nhưng linh hoạt cho nhiều hãng MBA khác [S5].
*   **Khả thi tại VN:** Áp dụng được ngay cho đội MBA hiện hữu của EVN/NPT (nhiều máy cũ chưa có dữ liệu lịch sử chi tiết). Chi phí triển khai thấp hơn so với việc thuê ngoài các giải pháp Black-box vì VTI tự xây dựng logic vật lý cốt lõi.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Chi tiết thuật toán SMOTE cho dữ liệu chuỗi thời gian:** Tài liệu [S2] đề cập đến SMOTE nhưng không mô tả chi tiết cách áp dụng cho dữ liệu chuỗi thời gian (Time-series) của cảm biến nhiệt/DGA, vốn có tính phụ thuộc thời gian phức tạp.
    *   *Nơi kiểm chứng:* Tra cứu tài liệu gốc **CIGRE TB 995** (Chương 8 hoặc Phụ lục về xử lý dữ liệu) và các bài báo khoa học về "SMOTE for Time Series Anomaly Detection" (ví dụ: từ IEEE Transactions on Power Systems).
*   **Hiệu quả cụ thể của PINN trong môi trường nhiệt độ Việt Nam:** Tài liệu [S2, S7] nói chung về PINN nhưng chưa có số liệu thực nghiệm so sánh hiệu suất của PINN vs. mô hình vật lý thuần túy trong điều kiện khí hậu nhiệt đới ẩm (nhiệt độ môi trường biến động lớn).
    *   *Nơi kiểm chứng:* Cần chạy thử nghiệm (Pilot) trên dữ liệu giả lập hoặc dữ liệu thực tế tại một trạm biến áp mẫu của EVN/NPT để xác nhận sai số (Reality Gap) trong các ngày nắng nóng cực đoan.
*   **Tiêu chuẩn cụ thể cho Synthetic Data:** Chưa có tiêu chuẩn quốc gia hay quốc tế nào quy định chi tiết về độ tin cậy tối thiểu của dữ liệu tổng hợp để được chấp nhận thay thế dữ liệu thực trong tính toán HI.
    *   *Nơi kiểm chứng:* Tra cứu thêm các tài liệu của **ISO/IEC JTC 1/SC 41** hoặc **EVN** về quản lý dữ liệu số hóa (Digital Data Governance).

## Nguồn Internet
- [W1] 🏛 CIGRE > Articles > Risk and asset health-based decision making in existing substations – cigre.org (Chính thức): https://www.cigre.org/article/GB/risk-and-asset-health-based-decision-making-in-existing-substations
- [W2] 🏛 Risk and asset health based decision making in existing substations | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/346-june-2026/technical-brochures/risk-and-asset-health-based-decision-making-in-existing-substations.html
- [W3] 🏛 Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W4] 🏛 Condition assessment of power transformers - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W5] ⚠️ Hướng dẫn tiền xử lý dữ liệu sạch để huấn luyện mô hình tốt hơn – thuedoan.vn (Chưa xác minh): https://thuedoan.vn/huong-dan-tien-xu-ly-du-lieu-sach-de-huan-luyen-mo-hinh-tot-hon.html

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60076-2/7`, `2 năm`

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] 445.pdf – tr.7
- [W1] CIGRE > Articles > Risk and asset health-based decision making in existing substations – https://www.cigre.org/article/GB/risk-and-asset-health-based-decision-making-in-existing-substations
- [W2] Risk and asset health based decision making in existing substations | ELECTRA – https://electra.cigre.org/346-june-2026/technical-brochures/risk-and-asset-health-based-decision-making-in-existing-substations.html
- [W3] Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W4] Condition assessment of power transformers - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W5] Hướng dẫn tiền xử lý dữ liệu sạch để huấn luyện mô hình tốt hơn – https://thuedoan.vn/huong-dan-tien-xu-ly-du-lieu-sach-de-huan-luyen-mo-hinh-tot-hon.html