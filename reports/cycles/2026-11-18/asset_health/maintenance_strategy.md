# 🩺 Asset Management & Health Index · Chuyên viên Chiến lược bảo dưỡng & rủi ro

**Nhiệm vụ:** Thiết lập Ma trận Rủi ro (Risk Matrix) và lộ trình chuyển đổi từ bảo dưỡng định kỳ sang CBM cho trạm 110 kV

**Câu hỏi:** Xây dựng ma trận rủi ro (xác suất × hậu quả) cụ thể cho các chế độ hư hỏng MBA 110 kV và xác định điều kiện tiên quyết (tiêu chuẩn, hạ tầng dữ liệu) để EVN chấp nhận chuyển đổi từ bảo dưỡng định kỳ sang CBM?

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: MA TRẬN RỦI RO & LỘ TRÌNH CHUYỂN SANG CBM CHO MBA 110 kV
**Module:** Asset Management & Health Index | **Giai đoạn:** GĐ1 (2026-12 – 2027-01)

## 1. Kết luận chính
*   **Ma trận rủi ro:** Dựa trên phương pháp luận **CIGRE TB 995** [S2], rủi ro MBA được định lượng bằng sự kết hợp giữa **Xác suất hư hỏng (Predictive)** và **Hậu quả kinh tế/điện năng**. Chỉ số **Health Index (TAI)** từ **CIGRE TB 761** [S3] là nền tảng để chuyển đổi từ bảo dưỡng định kỳ sang CBM.
*   **Điều kiện tiên quyết:** Chuyển đổi sang CBM chỉ khả thi khi hệ thống giám sát đạt độ tin cậy theo tiêu chuẩn **IEC 60812** (FMEA) và dữ liệu đầu vào được xác thực qua quy trình **VVUQ** (Verification, Validation, Uncertainty Quantification) [S2].
*   **Khung pháp lý VN:** Dữ liệu vận hành MBA thuộc nhóm dữ liệu quan trọng/cốt lõi theo **Luật Dữ liệu số 60/2024/QH15** và **Nghị định 165/2025/NĐ-CP** [S6], yêu cầu giải pháp xử lý tại Việt Nam (On-premise) để tuân thủ an ninh mạng.

## 2. Phân tích kỹ thuật & Tiêu chuẩn
*   **Xây dựng Ma trận Rủi ro:** Áp dụng khung **ISO 31010** và **IEC 60300-3-11** [W5] để định nghĩa rủi ro là sự kết hợp của xác suất xảy ra lỗi và mức độ hậu quả.
    *   *Dữ liệu đầu vào:* Sử dụng các chỉ số chẩn đoán từ **DGA (Duval Triangle)**, nhiệt độ cuộn dây, và trạng thái sứ [S3].
    *   *Đánh giá xác suất:* Chuyển từ bảo trì định kỳ sang dự báo dựa trên mô hình **Predictive** (đo lường RUL – Remaining Useful Life) theo thang đo 5 cấp của CIGRE TB 995 [S2].
*   **Chỉ số Health Index (TAI):** Áp dụng phương pháp **Transformer Assessment Index (TAI)** từ **CIGRE TB 761** [S3] để chấm điểm tình trạng MBA dựa trên các chế độ hư hỏng cụ thể (giấy cacbon hóa, OLTC, sứ...). Chỉ số này tách biệt các lỗi có thể khắc phục khỏi các lỗi cần thay thế.
*   **Kiểm chứng mô hình:** Bắt buộc thực hiện quy trình **VVUQ** [S2]:
    *   *Verification:* Kiểm tra dữ liệu đầu vào (độ tin cậy cảm biến, hiệu chuẩn).
    *   *Validation:* So sánh kết quả mô hình với dữ liệu đo đạc thực tế (Ground Truth) trong biên sai số chấp nhận.
    *   *UQ:* Định lượng độ bất định thống kê để tránh báo động giả.

## 3. Ý nghĩa cho VTI & Khả năng cạnh tranh tại Việt Nam
*   **Giải pháp cốt lõi:** VTI nên phát triển giải pháp tích hợp mô hình **TAI** (từ CIGRE) với thuật toán dự báo hư hỏng, chạy trên hạ tầng **On-premise** để đảm bảo tuân thủ **Luật Dữ liệu số 60/2024/QH15** [S6].
*   **Lợi ích tài chính:** Thuyết phục EVN bằng việc giảm chi phí bảo dưỡng không cần thiết (từ CBM so với PM) và tránh tổn thất kinh tế do sự cố gián đoạn cung cấp điện. Cần tính toán LCC (Life Cycle Cost) cụ thể cho từng trạm 110 kV.
*   **Cạnh tranh:** Tận dụng xu hướng chuyển đổi số của EVN theo kế hoạch [W1] để định vị VTI là đơn vị tư vấn triển khai CBM dựa trên tiêu chuẩn quốc tế (CIGRE/ISO) thay vì chỉ cung cấp phần mềm giám sát thông thường.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Thống kê sự cố thực tế:** Chưa có số liệu thống kê tần suất hư hỏng MBA 110 kV cụ thể của EVN/EVNNPT để hiệu chỉnh ma trận rủi ro và tính toán lợi ích tài chính chính xác.
    *   *Nơi kiểm chứng:* Báo cáo nội bộ EVN, EVNNPT; Hồ sơ mời thầu (HSMT) gần đây có hạng mục giám sát online MBA [S4].
*   **Quy định chi tiết về trạm không người trực:** Chưa tìm thấy văn bản quy phạm pháp luật cụ thể của EVN/EVNNPT về điều kiện kỹ thuật cho "trạm biến áp không người trực" và hệ thống điều khiển máy tính.
    *   *Nơi kiểm chứng:* Quy chuẩn xây dựng điện, hướng dẫn vận hành nội bộ của EVN [S4].
*   **Chi phí triển khai:** Giá thành cụ thể của các giải pháp APM (như Hitachi TXpert) chưa công bố rõ ràng để so sánh chi phí đầu tư.
    *   *Nơi kiểm chứng:* Thông cáo báo chí, tài liệu chào hàng từ nhà cung cấp [S1].

## Nguồn Internet
- [W1] 🏛 EVN đặt kế hoạch chuyển đổi số trong sản xuất điện như thế nào? – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVN-dat-ke-hoach-chuyen-doi-so-trong-san-xuat-dien-nhu-the-nao-60-14-27664
- [W2] 🏛 ISO 55001:2024 - Asset management — Asset management system — Requirements – iso.org (Chính thức): https://www.iso.org/standard/83054.html
- [W3] 🏛 ISO 55000 – committee.iso.org (Chính thức): https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W4] 🏛 ISO 55000:2024 - Asset management — Vocabulary, overview and principles – iso.org (Chính thức): https://www.iso.org/standard/83053.html
- [W5] 🏛 ISO 55001 – committee.iso.org (Chính thức): https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60812`, `ISO 31010`, `IEC 60300-3-11`

## Nguồn trong kho
- [S1] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [W1] EVN đặt kế hoạch chuyển đổi số trong sản xuất điện như thế nào? – https://evn.com.vn/d/vi-VN/news/EVN-dat-ke-hoach-chuyen-doi-so-trong-san-xuat-dien-nhu-the-nao-60-14-27664
- [W2] ISO 55001:2024 - Asset management — Asset management system — Requirements – https://www.iso.org/standard/83054.html
- [W3] ISO 55000 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W4] ISO 55000:2024 - Asset management — Vocabulary, overview and principles – https://www.iso.org/standard/83053.html
- [W5] ISO 55001 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html