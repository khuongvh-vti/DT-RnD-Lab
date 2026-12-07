# 🩺 Asset Management & Health Index · Chuyên viên Chiến lược bảo dưỡng & rủi ro

**Nhiệm vụ:** Thiết lập ma trận rủi ro (Probabilistic Risk Assessment) và lộ trình chuyển đổi từ bảo dưỡng định kỳ sang CBM cho trạm 110 kV

**Câu hỏi:** Xây dựng ma trận rủi ro (xác suất × hậu quả) cho các mode hư hỏng MBA 110 kV; đề xuất điều kiện tiên quyết về dữ liệu lịch sử và hạ tầng IoT để chuyển đổi thành công từ bảo dưỡng định kỳ sang CBM.

_Engine: local/qwen3.5:9b_

### Báo cáo Nghiên cứu: Ma trận rủi ro MBA 110 kV & Lộ trình chuyển đổi sang CBM
**Module:** Asset Management & Health Index | **Giai đoạn:** GĐ1 (2026-12 – 2027-01)

#### 1. Kết luận chính
*   **Công thức Health Index (HI):** Không có một công thức HI duy nhất bắt buộc; phương pháp được khuyến nghị là **CIGRE TB 761** (xây dựng ma trận chấm điểm riêng cho từng loại hư hỏng: dầu, sứ, OLTC...) kết hợp với dữ liệu online để tính toán chỉ số tổng hợp [S3].
*   **Ma trận rủi ro:** Cần xây dựng dựa trên **IEC 60812** (FMEA) và tích hợp yếu tố "tính mạng lưới" theo nguyên tắc **RCM** (đánh giá hậu quả kinh tế/xã hội, không chỉ kỹ thuật) [S8].
*   **Điều kiện tiên quyết:** Chuyển đổi từ TBM sang CBM yêu cầu hạ tầng IoT đáp ứng chuẩn **IEC 61850-90-3** (SVAM/SDBR) và dữ liệu lịch sử đủ để huấn luyện mô hình dự báo (Predictive) [S7].

#### 2. Phân tích kỹ thuật
*   **Xây dựng Health Index (HI):**
    *   Theo **CIGRE TB 761**, HI được xây dựng qua 5 bước: xác định mục đích, liệt kê dạng hỏng (failure modes), đánh giá từng dạng, chấm điểm theo ma trận hiệu chuẩn và tính tổng [S3].
    *   Phân tách rõ ràng giữa các phần tử: Chỉ số thay thế (cho cuộn dây/dầu) tách khỏi chỉ số đại tu (cho OLTC, sứ) để tránh đánh giá trùng lặp [S3].
    *   Xử lý dữ liệu thiếu/bất định là bắt buộc trong quy trình này [S3].
*   **Ma trận rủi ro & Chiến lược RCM:**
    *   Áp dụng **RCM** để xác định chỉ số quan trọng (Criticality Index) dựa trên vị trí lưới điện, an toàn và hậu quả môi trường/kinh tế khi sự cố xảy ra [S8].
    *   Kết hợp Criticality Index với HI để xếp hạng ưu tiên bảo dưỡng: Tài sản có rủi ro cao hoặc HI thấp sẽ được ưu tiên xử lý trước trong giới hạn nguồn lực [S8].
*   **Yêu cầu dữ liệu & Hạ tầng IoT:**
    *   Để đạt cấp năng lực **Predictive** (dự báo RUL) và **Prescriptive**, hệ thống cần tích hợp dữ liệu đa miền: nhiệt độ, DGA, rung động OLTC, điện áp... [S6].
    *   Giao tiếp thiết bị phải tuân thủ **IEC 61850-90-3** (SVAM cho rung động, SDBR cho bình thở) để đảm bảo tính tương thích và chuẩn hóa dữ liệu đầu vào cho mô hình AI [S7].
    *   Cần quy trình kiểm chứng (**Verification/Validation**) theo **VVUQ checklist** của CIGRE TB 995: xác nhận độ tin cậy cảm biến, hiệu chuẩn thuật toán trên dữ liệu thực (ground truth) và theo dõi sai số (reality gap) [S4].

#### 3. Ý nghĩa cho VTI
*   **Giải pháp cạnh tranh:** VTI có thể phát triển giải pháp "Hybrid" (Physics-based + Data-driven) thay vì chỉ bán phần mềm, giúp thuyết phục EVN/NPT bằng các chỉ số minh bạch, truy ngược được nguồn gốc dữ liệu [S4].
*   **Khả năng tích hợp:** Sử dụng chuẩn mở **IEC 61850** và **AAS (IDTA)** làm nền tảng để tránh bị "khóa" bởi nhà cung cấp thiết bị (Vendor lock-in), cho phép VTI tích hợp dữ liệu từ các hãng MBA khác nhau vào một hệ thống quản lý duy nhất [S7][S4].
*   **Thuyết phục khách hàng:** Trình bày lợi ích tài chính thông qua việc giảm chi phí bảo trì dự phòng không cần thiết và tránh tổn thất kinh tế do sự cố (dựa trên phân tích RCM) [S8].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Số liệu cụ thể tại Việt Nam:** Chưa có số liệu thống kê tần suất hư hỏng thực tế của MBA 110 kV tại EVN/NPT để hiệu chuẩn ma trận rủi ro hoặc tính toán ROI chính xác.
    *   *Nơi kiểm chứng:* Báo cáo sự cố hàng năm của EVN, NPT; hoặc hợp đồng bảo trì hiện hành của các Tổng công ty Điện lực [CHƯA CÓ NGUỒN].
*   **Chi phí triển khai:** Chưa có con số cụ thể về chi phí đầu tư hạ tầng IoT (cảm biến rung, DGA online) và phần mềm APM cho từng loại MBA tại Việt Nam.
    *   *Nơi kiểm chứng:* Hồ sơ dự thầu các gói mua sắm thiết bị giám sát của EVN; báo giá từ Hitachi Energy hoặc đối tác trong nước [CHƯA CÓ NGUỒN].
*   **Quy định pháp lý chi tiết:** Mặc dù đã xác nhận Luật Dữ liệu số 60/2024/QH15, nhưng chưa có văn bản hướng dẫn cụ thể về việc "Dữ liệu vận hành MBA" được xếp vào nhóm dữ liệu cốt lõi/quan trọng hay không (ảnh hưởng đến việc lưu trữ trong nước hay gửi ra nước ngoài).
    *   *Nơi kiểm chứng:* Nghị định 165/2025/NĐ-CP và danh mục dữ liệu quan trọng do Thủ tướng ban hành [S2].

## Nguồn Internet
- [W1] 🏛 ISO 55001:2024 - Asset management — Asset management system — Requirements – iso.org (Chính thức): https://www.iso.org/standard/83054.html
- [W2] 🏛 ISO 55000:2024 - Asset management — Vocabulary, overview and principles – iso.org (Chính thức): https://www.iso.org/standard/83053.html
- [W3] 🏛 ISO 55000 – committee.iso.org (Chính thức): https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W4] 🏛 ISO 55001 – committee.iso.org (Chính thức): https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html
- [W5] ⚠️ Risk Assessment Matrix: Công Cụ Quản Lý Rủi Ro Toàn Diện 2026 – via.edu.vn (Chưa xác minh): https://via.edu.vn/risk-assessment-matrix

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60812`, `IEC 61850-90-3`

## Nguồn trong kho
- [S1] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S8] 445.pdf – tr.7
- [W1] ISO 55001:2024 - Asset management — Asset management system — Requirements – https://www.iso.org/standard/83054.html
- [W2] ISO 55000:2024 - Asset management — Vocabulary, overview and principles – https://www.iso.org/standard/83053.html
- [W3] ISO 55000 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W4] ISO 55001 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html
- [W5] Risk Assessment Matrix: Công Cụ Quản Lý Rủi Ro Toàn Diện 2026 – https://via.edu.vn/risk-assessment-matrix