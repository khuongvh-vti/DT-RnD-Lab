# 🩺 Asset Management & Health Index · Chuyên viên Health Index & đánh giá tình trạng

**Nhiệm vụ:** Xây dựng bộ tham số tối thiểu và công thức tính Health Index (HI) cho MBA 110 kV dựa trên biên bản thí nghiệm định kỳ

**Câu hỏi:** Liệt kê các biến đầu vào bắt buộc từ biên bản thí nghiệm (DGA, nhiệt độ cuộn dây, điện áp ngắn mạch, v.v.) để tính HI theo phương pháp luận IEC 60076-2 hoặc CIGRE TB148, đồng thời đề xuất hàm trọng số cho từng tham số để đảm bảo tính minh bạch khi trình bày với EVN.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: XÂY DỰNG HEALTH INDEX (HI) CHO MBA 110 kV DƯỚI GÓC NHÌN ASSET MANAGEMENT

## 1. Kết luận chính – Điểm mới tìm được
*   **Công thức HI minh bạch:** Không nên dùng một công thức duy nhất cứng nhắc mà áp dụng mô hình **phân vùng (zoning)** theo CIGRE TB 761 [S2], tách riêng các phần tử quan trọng nhất là **Cuộn dây** và **OLTC**.
*   **Trọng số động:** Trọng số của từng tham số trong biên bản thí nghiệm phải dựa trên xác suất hư hỏng thực tế tại Việt Nam (EVN) và mức độ hậu quả, thay vì chỉ dựa trên tiêu chuẩn quốc tế chung chung.
*   **Dữ liệu đầu vào tối thiểu:** Cần tập trung vào 3 nhóm biến: Nhiệt độ điểm nóng ($\theta_h$), Khí DGA (nhóm nguy hiểm C, D1, D2), và Rung động OLTC.

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
### 2.1. Xác định các biến đầu vào bắt buộc từ biên bản thí nghiệm
Dựa trên phân tích rủi ro của CIGRE TB 761 [S2] và tiêu chuẩn lão hóa IEC 60076-7 [S7], bộ tham số tối thiểu cho MBA 110 kV bao gồm:

| Nhóm biến | Tham số cụ thể (Biên bản thí nghiệm) | Cơ sở kỹ thuật & Tiêu chuẩn |
| :--- | :--- | :--- |
| **Nhiệt độ & Lão hóa** | Nhiệt độ điểm nóng cuộn dây ($\theta_h$), Nhiệt độ dầu đỉnh. | Theo IEC 60076-7 [S7], tốc độ lão hóa $V = 2^{(\theta_h - 98)/6}$ (giấy thường). Cần dữ liệu này để tính hao mòn tuổi thọ tích lũy $L$. |
| **DGA (Chẩn đoán)** | Nồng độ khí: $C_2H_2, C_2H_4, CH_4, H_2, CO, CO_2$. | Theo CIGRE TB 783 [S3] & TB 771 [S6], cần đủ các khí này để phân loại lỗi nguy hiểm: <br>- **Lỗi cuộn dây (D2):** $C_2H_2$ cao. <br>- **Lỗi giấy/Cacbon hóa (C, D1):** $CO/CO_2$ cao. <br>- *Lưu ý:* Monitor M2 chỉ phát hiện lỗi, cần M3/M5/M6 để nhận diện loại lỗi [S3]. |
| **Cơ cấu OLTC** | Số lần thao tác, Rung động (nếu có), DGA riêng cho OLTC. | CIGRE TB 761 [S2] nhấn mạnh: >95% sự cố bắt nguồn từ sứ hoặc OLTC. Sự cố cuộn dây thường dẫn đến loại bỏ máy, trong khi OLTC có thể sửa chữa. Cần tách biệt chỉ số sức khỏe của phần tác dụng và cuộn dây. |
| **Điện áp ngắn mạch** | Điện áp ngắn mạch ($U_k$). | Dùng để đánh giá khả năng chịu đựng cơ học (mô men điện từ) so với thiết kế, hỗ trợ xác định rủi ro hư hỏng cơ học [S2]. |

### 2.2. Đề xuất hàm trọng số cho Health Index (HI)
Để đảm bảo tính minh bạch khi trình bày với EVN, đề xuất công thức HI dạng tổng hợp theo CIGRE TB 761 [S2]:

$$HI = \sum_{i=1}^{n} w_i \times S_i$$

Trong đó:
*   $S_i$: Điểm số tình trạng của phần tử $i$ (0 - Hỏng nặng, 100 - Tốt).
    *   **Cuộn dây:** Tính dựa trên $\theta_h$ và DGA ($C_2H_2, CO/CO_2$) [S7][S6].
    *   **OLTC:** Tính dựa trên số lần thao tác và rung động.
    *   **Sứ & Làm mát:** Tính dựa trên kiểm tra định kỳ (leakage, nhiệt độ).
*   $w_i$: Trọng số tương ứng với xác suất hư hỏng ($P$) $\times$ Hậu quả ($Consequence$).

**Đề xuất trọng số sơ bộ cho MBA 110 kV tại VN:**
*   **Cuộn dây:** $w_{cuon} \approx 0.45$ (Chiếm ~44% sự cố, hậu quả nghiêm trọng nhất: thay thế máy) [S2][S4].
*   **OLTC:** $w_{oltc} \approx 0.34$ (Chiếm ~34% sự cố, hậu quả vừa phải: sửa chữa) [S2][S4].
*   **Các phần tử khác (Sứ, làm mát...):** $w_{khac} \approx 0.21$.

## 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Khả năng cạnh tranh:** VTI có thể phát triển giải pháp "Health Index Dashboard" minh bạch, không bị phụ thuộc vào vendor lock-in của Siemens hay OMICRON [S1][S4]. Việc tách riêng chỉ số OLTC và Cuộn dây giúp khách hàng (EVN) tin tưởng hơn vào dự báo chính xác.
*   **Chiến lược bán hàng:** Sử dụng mô hình này để thuyết phục EVN chuyển từ bảo dưỡng định kỳ (TBM) sang bảo dưỡng theo tình trạng (CBM). Tính toán lợi ích tài chính: Giảm chi phí thay thế MBA toàn bộ do phát hiện sớm lỗi cuộn dây; giảm thời gian ngừng điện do sửa chữa OLTC nhanh chóng.
*   **Khả thi tại VN:** Dữ liệu đầu vào (DGA, nhiệt độ) là dữ liệu sẵn có từ quy trình kiểm định định kỳ của EVN và NPT [S7]. Không cần đầu tư quá lớn cho cảm biến online ngay lập tức mà có thể dùng dữ liệu offline để huấn luyện mô hình ban đầu.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Số liệu thống kê cụ thể tại VN:** Tài liệu CIGRE TB 761 [S2] và Camlin Energy [S4] đưa ra tỷ lệ sự cố (Cuộn dây 44%, OLTC 34%) dựa trên dữ liệu toàn cầu. **CHƯA CÓ NGUỒN** số liệu thống kê cụ thể về tỷ lệ này tại hệ thống lưới điện 110 kV của EVN/NPT trong giai đoạn gần đây.
    *   *Nơi kiểm chứng:* Tra cứu báo cáo thường niên của EVN, NPT hoặc các bài nghiên cứu từ Đại học Bách Khoa Hà Nội/ĐHQG TP.HCM về độ tin cậy hệ thống truyền tải 110 kV (URL: evn.com.vn, npt.gov.vn).
*   **Hàm trọng số tối ưu:** Đề xuất trọng số $w_i$ ở trên là ước lượng dựa trên dữ liệu toàn cầu. **CHƯA CÓ NGUỒN** nghiên cứu thực nghiệm xác nhận lại các trọng số này cho điều kiện vận hành cụ thể của Việt Nam (tần suất quá tải, chất lượng dầu...).
    *   *Nơi kiểm chứng:* Cần tổ chức hội thảo hoặc khảo sát với bộ phận Vận hành & Bảo trì của EVN để lấy dữ liệu lịch sử sự cố thực tế.

## Nguồn Internet
- [W1] ⚠️ Các loại liệt và những điều cần biết | Vinmec – vinmec.com (Chưa xác minh): https://www.vinmec.com/vie/bai-viet/cac-loai-liet-va-nhung-dieu-can-biet-vi
- [W2] ⚠️ Liệt là gì? Các loại liệt thường gặp, nguyên nhân và cách điều trị – pharmacity.vn (Chưa xác minh): https://www.pharmacity.vn/liet.htm
- [W3] ⚠️ Tra từ: liệt - Từ điển Hán Nôm – hvdic.thivien.net (Chưa xác minh): https://hvdic.thivien.net/hv/li%e1%bb%87t
- [W4] ⚠️ Liệt: Tổng quan, Nguyên nhân, Triệu chứng và Điều trị - VICAS.VN – vicas.vn (Chưa xác minh): https://vicas.vn/liet-tong-quan-nguyen-nhan-trieu-chung-va-dieu-tri/
- [W5] ⚠️ Liệt – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/Li%E1%BB%87t

## Nguồn trong kho
- [S1] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S8] 445.pdf – tr.7
- [W1] Các loại liệt và những điều cần biết | Vinmec – https://www.vinmec.com/vie/bai-viet/cac-loai-liet-va-nhung-dieu-can-biet-vi
- [W2] Liệt là gì? Các loại liệt thường gặp, nguyên nhân và cách điều trị – https://www.pharmacity.vn/liet.htm
- [W3] Tra từ: liệt - Từ điển Hán Nôm – https://hvdic.thivien.net/hv/li%e1%bb%87t
- [W4] Liệt: Tổng quan, Nguyên nhân, Triệu chứng và Điều trị - VICAS.VN – https://vicas.vn/liet-tong-quan-nguyen-nhan-trieu-chung-va-dieu-tri/
- [W5] Liệt – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/Li%E1%BB%87t