# 🧬 Digital Twin ngành điện · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế Health Index giải thích được cho MBA dựa trên dữ liệu online + lịch sử

**Câu hỏi:** Phát triển phương pháp xây dựng Health Index (Chỉ số sức khỏe) cho biến áp 110 kV kết hợp mô hình vật lý và Machine Learning, đảm bảo chỉ số này có thể giải thích được nguyên nhân suy giảm dựa trên dữ liệu giám sát trực tuyến và lịch sử thí nghiệm.

_Engine: local/qwen3.5:9b_

### BÁO CÁO: PHƯƠNG PHÁP XÂY DỰNG HEALTH INDEX (HI) CHO MBA 110 kV KẾT HỢP PHYSICS-ML

#### 1. Kết luận chính – Điểm mới tìm được
Không nên xây dựng Health Index (HI) dựa trên "Accuracy" hay độ lệch trung bình (MAE) vì mô hình luôn đoán "bình thường" sẽ đạt accuracy >99% nhưng vô dụng trong bài toán mất cân bằng dữ liệu sự cố [S1]. Thay vào đó, cần áp dụng **Mô hình lai (Hybrid Physics-ML)**: dùng mô hình vật lý (IEC 60076-7/IEEE C57.91) làm khung nền cho các MBA mới có dữ liệu thiết kế, và dùng ML (Grey-box) để hiệu chỉnh tham số cho MBA cũ/cải tạo [S1][S6]. Kết quả HI phải được trình bày dưới dạng **khoảng giá trị (bounded ranges)** thay vì một con số tuyệt đối để quản lý "Reality gap" [S1].

#### 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Kiến trúc mô hình:** Theo CIGRE TB 995, ưu tiên kiến trúc Hybrid (kết hợp vật lý + ML) khi thiếu dữ liệu thiết kế độc quyền của nhà chế tạo [S1][S3]. Sử dụng mô hình vật lý (mạch nhiệt thông số tập trung hoặc IEC 60076-7) để mô phỏng hành vi cơ bản, kết hợp với ML để bù đắp sai số và dự báo RUL.
*   **Xử lý dữ liệu & Bất thường:**
    *   Dữ liệu giám sát trực tuyến (nhiệt, DGA, OLTC) cần được hợp nhất đa miền để giảm báo động giả [S1].
    *   Đối với bài toán phát hiện bất thường (Anomaly Detection), thay vì dùng Accuracy, phải dùng **Matthews Correlation Coefficient (MCC)** làm chỉ số đánh giá chính xác [S1].
    *   Sử dụng kỹ thuật sinh dữ liệu cân bằng (**SMOTE**) để xử lý thiếu dữ liệu sự cố (failure data) vốn rất hiếm so với dữ liệu bình thường [S1].
*   **Tiêu chuẩn hóa & Diễn giải:**
    *   Áp dụng quy trình 5 bước của CIGRE TB 761 để xây dựng chỉ số đánh giá: Xác định mục đích -> Dạng hỏng -> Cách đánh giá -> Ma trận chấm điểm -> Tính điểm TAI [S4].
    *   Kết hợp với IEEE C57.104-2019 để phân loại trạng thái khí hòa tan (DGA Status 1, 2, 3) làm đầu vào cho mô hình HI [S6].
    *   Đảm bảo tính giải thích được (Explainable AI - XAI) thông qua các công cụ như SHAP hoặc LIME để MBA hiểu nguyên nhân suy giảm [S1].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Chiến lược cạnh tranh:** VTI không thể cạnh tranh về dữ liệu thiết kế gốc (như Siemens Energy) nên phải tập trung vào giải pháp **Hybrid** và khả năng hiệu chỉnh tham số từ đo đạc hiện trường [S7]. Đây là điểm mạnh để thâm nhập thị trường các MBA của nhiều hãng khác nhau tại EVN.
*   **Giải pháp triển khai:**
    *   Xây dựng DT chạy song song (Offline) trước khi đưa vào vận hành thật để kiểm soát "Reality gap" và hiệu chuẩn cảm biến định kỳ [S1].
    *   Cung cấp HI dưới dạng khoảng giá trị (ví dụ: 85-92%) thay vì con số cố định, giúp EVN/NPT chấp nhận rủi ro trong điều kiện thiếu dữ liệu lịch sử dài hạn.
    *   Tích hợp các tiêu chuẩn mở (IEC/IEEE) để tránh Vendor Lock-in và dễ dàng tích hợp vào hệ thống SCADA hiện có của EVN [S1].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Dữ liệu Heat-run test:** Tài liệu chỉ ra rằng mô hình nhiệt chính xác cao cần dữ liệu từ thử nghiệm phát nóng (heat-run test) và thông số thiết kế gốc, điều mà VTI có thể không sở hữu đối với MBA của các hãng khác [S7].
    *   *Nơi kiểm chứng:* Cần liên hệ trực tiếp với nhà chế tạo (Siemens, Hitachi, ABB...) hoặc tra cứu trong hồ sơ kỹ thuật (Nameplate/Technical Data Sheet) cụ thể của từng máy biến áp tại lưới 110 kV Việt Nam để xác minh sự sẵn có của dữ liệu này.
*   **Hiệu chuẩn tham số ML:** Cần xác nhận lại các tham số vật lý mặc định trong IEC 60076-2:2011 và IEC 60076-7:2018 (hệ số mũ dầu/cuộn dây) có phù hợp với điều kiện khí hậu đặc thù tại Việt Nam hay không.
    *   *Nơi kiểm chứng:* Tra cứu thêm trong **CIGRE TB 659** hoặc các báo cáo thực địa của EVN về ảnh hưởng nhiệt độ môi trường đối với MBA dầu tại miền Nam/Trung Bộ.

## Nguồn Internet
- [W1] ⚠️ Làm chủ Notepad: Hướng dẫn sửa lỗi và tìm trợ giúp trên Windows – baonghean.vn (Chưa xác minh): https://baonghean.vn/lam-chu-notepad-huong-dan-sua-loi-va-tim-tro-giup-tren-windows-10316738.html
- [W2] ⚠️ 7 cách khắc phục lỗi Notepad không mở trên Windows - QuanTriMang.com – quantrimang.com (Chưa xác minh): https://quantrimang.com/cong-nghe/khac-phuc-loi-notepad-khong-mo-tren-windows-194612
- [W3] ⚠️ Giả lập máy tính Casio 580VN X & 880BTG online | CalcESMathDaMathDaMathDaMathDa – mathda.com (Chưa xác minh): https://mathda.com/calculator/vi
- [W4] ⚠️ Máy tính | Máy Tính Trực Tuyến – w3calc.com (Chưa xác minh): https://w3calc.com/vi/
- [W5] ⚠️ Máy tính trực tuyến – okcalc.com (Chưa xác minh): https://okcalc.com/vi/

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [W1] Làm chủ Notepad: Hướng dẫn sửa lỗi và tìm trợ giúp trên Windows – https://baonghean.vn/lam-chu-notepad-huong-dan-sua-loi-va-tim-tro-giup-tren-windows-10316738.html
- [W2] 7 cách khắc phục lỗi Notepad không mở trên Windows - QuanTriMang.com – https://quantrimang.com/cong-nghe/khac-phuc-loi-notepad-khong-mo-tren-windows-194612
- [W3] Giả lập máy tính Casio 580VN X & 880BTG online | CalcESMathDaMathDaMathDaMathDa – https://mathda.com/calculator/vi
- [W4] Máy tính | Máy Tính Trực Tuyến – https://w3calc.com/vi/
- [W5] Máy tính trực tuyến – https://okcalc.com/vi/