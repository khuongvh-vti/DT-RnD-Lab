# 🧬 Digital Twin ngành điện · Chuyên viên Mô hình vật lý thiết bị

**Nhiệm vụ:** Hiệu chỉnh mô hình nhiệt IEC 60076-7 cho MBA 110kV tại VN

**Câu hỏi:** Xây dựng quy trình hiệu chỉnh tham số mô hình nhiệt (hot-spot temperature) dựa trên dữ liệu đo điểm nóng thực tế từ cảm biến RTD/PTC và so sánh với kết quả tính toán lý thuyết theo IEC 60076-7; xác định bộ dữ liệu đầu vào tối thiểu cần thu thập tại các trạm mẫu của EVN.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NHIỆM VỤ: HIỆU CHỈNH MÔ HÌNH NHIỆT IEC 60076-7 CHO MBA 110kV TẠI VIỆT NAM

## 1. Kết luận chính – Điểm mới tìm được
*   **Quy trình hiệu chỉnh:** Không thể dùng tham số định mức từ thiết kế (FAT/SAT) cho mô hình vận hành thực tế của các hãng khác nhau. Phải áp dụng quy trình **"Grey-box calibration"** (Hiệu chỉnh hộp xám): Sử dụng dữ liệu đo nhiệt độ trực tiếp ($\theta_{oil}$, $\theta_{w}$) để tối ưu hóa các hệ số truyền nhiệt và hệ số mũ trong phương trình vi phân của IEC 60076-7 [S1], [S7].
*   **Dữ liệu đầu vào tối thiểu:** Để mô hình chạy chính xác, cần thu thập đồng bộ: Tải thực tế ($P_{load}$), Nhiệt độ môi trường ($\theta_a$), Nhiệt độ dầu đo trực tiếp ($\theta_{oil}$) và Nhiệt độ cuộn dây (hoặc nhiệt độ trung bình cuộn dây nếu chỉ có RTD ở đáy thùng) [S1], [S7].
*   **Mục tiêu VTI:** Trong 12 tháng (GĐ1), VTI tập trung xây dựng mô hình **Descriptive/Predictive** (mô tả & dự báo ngắn hạn) với sai số chấp nhận được ($\le \pm 5^\circ C$ so với đo thực) thay vì cố gắng đạt mức Autonomous ngay lập tức [S3].

## 2. Phân tích kỹ thuật
*   **Cơ sở lý thuyết:** Mô hình nhiệt theo IEC 60076-7:2018 sử dụng phương trình vi phân thường (ODE) để tính toán nhiệt độ điểm nóng, dựa trên tổn hao đồng ($P_{cu}$), tổn hao sắt ($P_{fe}$) và hệ số truyền nhiệt [S7]. Tuy nhiên, các hệ số này thay đổi tùy theo cấu trúc cuộn dây và vật liệu cách điện cụ thể của từng nhà chế tạo.
*   **Phương pháp hiệu chỉnh:** Theo CIGRE TB 995, đối với MBA đang vận hành (không có dữ liệu thử phát nóng mở rộng), cần "học" các thông số từ dữ liệu đo $\theta_o$ (nhiệt độ dầu) và $\theta_h$ (nhiệt độ điểm nóng) thực tế để thu hẹp **Reality Gap** [S1], [S3].
    *   Sử dụng thuật toán tối ưu hóa (ví dụ: Least Squares hoặc Genetic Algorithm) để điều chỉnh hệ số truyền nhiệt sao cho giá trị tính toán khớp với dữ liệu đo tại các điểm vận hành đa dạng (tải cao, tải thấp, biến đổi nhanh) [S1], [S7].
    *   Lưu ý quan trọng: Không hiệu chỉnh các đại lượng đo trực tiếp ở định mức (tỷ số tổn hao), chỉ hiệu chỉnh các tham số mô hình động học nhiệt [S1].
*   **So sánh với IEEE C57.91:** Mô hình mới của IEEE C57.91-2025 bổ sung tính toán nhiệt độ đáy thùng và đỉnh rãnh làm mát, nhưng yêu cầu nhiều thông số đặc thù hơn IEC 60076-7 [S6], [S7]. Tại Việt Nam, ưu tiên bắt đầu với IEC 60076-7 do tính phổ biến trong thiết kế trạm 110kV.

## 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Giải pháp đề xuất:** Xây dựng quy trình **"Digital Twin Calibration Kit"** bao gồm:
    1.  Thu thập dữ liệu lịch sử vận hành từ SCADA/RTU của EVN (tải, nhiệt độ dầu, nhiệt độ môi trường).
    2.  Chạy mô hình IEC 60076-7 song song với dữ liệu thực tế để tìm bộ tham số tối ưu cho từng loại MBA cụ thể (theo nhà chế tạo/năm sản xuất) [S3].
    3.  Triển khai thử nghiệm trên 1-2 trạm mẫu tại EVN (có cảm biến RTD/PTC đầy đủ) trong giai đoạn GĐ1 (11/2026 – 12/2026).
*   **Khả năng cạnh tranh:** VTI có thể cung cấp giải pháp "Mô hình nhiệt hiệu chỉnh sẵn" cho các trạm 110kV, khác biệt so với các đối thủ chỉ cung cấp mô hình định mức cứng nhắc. Đây là lợi thế khi EVN cần tối ưu hóa tải và dự báo quá tải chính xác [S2], [S8].
*   **Tính khả thi:** Chi phí thấp (dùng dữ liệu có sẵn + hiệu chỉnh tham số) thay vì phải làm thử nghiệm phát nóng tốn kém cho từng trạm. Phù hợp với chiến lược "Pilot trước, mở rộng sau" của CIGRE TB 995 [S3], [S8].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Giá trị sai số chấp nhận (Reality Gap):** Tài liệu chỉ nêu nguyên tắc thu hẹp khoảng cách thực tế nhưng **CHƯA CÓ NGUỒN** cụ thể về ngưỡng sai số nhiệt độ ($\Delta \theta$) được EVN hoặc CIGRE công nhận là "đạt chuẩn" cho vận hành thương mại.
    *   *Nơi kiểm chứng:* Tra cứu trực tiếp tiêu chuẩn **CIGRE TB 995 (2026)** bản gốc (trang liên quan đến Validation/UQ) và hỏi kỹ EVN về quy chuẩn chấp nhận sai số nhiệt độ trong hợp đồng giám sát hiện hành.
*   **Dữ liệu đầu vào cụ thể cho mô hình IEC:** Tài liệu [S7] nhắc đến "chuỗi nhiệt độ môi trường" nhưng **CHƯA CÓ NGUỒN** chi tiết danh sách các biến đầu vào bắt buộc (input variables) để chạy code mô hình IEC 60076-7 trong thực tế (ví dụ: có cần độ ẩm không? tần số dòng điện?).
    *   *Nơi kiểm chứng:* Đọc kỹ phần "Input Data Requirements" trong **IEC 60076-7:2018** và **IEEE C57.91-2025**.
*   **Chi phí triển khai:** Tài liệu [S8] ghi giá Qualitrol "không công bố". Cần xác minh mức đầu tư thực tế cho giải pháp tương tự tại thị trường Việt Nam để tính toán ROI cho VTI.
    *   *Nơi kiểm chứng:* Liên hệ đại lý phân phối thiết bị giám sát điện tại VN hoặc khảo sát báo giá dự thầu của các gói cung cấp tủ giám sát MBA 110kV gần đây.

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `110kV`

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] FS14_Qualitrol_QTMS_TM8.md – tr.1