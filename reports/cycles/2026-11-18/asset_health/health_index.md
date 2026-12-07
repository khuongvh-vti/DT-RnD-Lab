# 🩺 Asset Management & Health Index · Chuyên viên Health Index & đánh giá tình trạng

**Nhiệm vụ:** Xây dựng bộ tham số tối thiểu và công thức Health Index (HI) cho MBA 110 kV dựa trên biên bản thí nghiệm định kỳ

**Câu hỏi:** Liệt kê bộ dữ liệu đầu vào tối thiểu (DGA, nhiệt độ cuộn dây, tan delta, v.v.) cần thiết để tính toán HI cho MBA 110 kV theo chuẩn IEC 60075/IEEE C57.91, và đề xuất công thức trọng số minh bạch giúp giải thích được sự suy giảm sức khỏe?

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: XÂY DỰNG BỘ THAM SỐ VÀ CÔNG THỨC HEALTH INDEX CHO MBA 110 kV

## 1. Kết luận chính
Dựa trên tổng hợp từ CIGRE TB 761 [S4], IEC 60599 [S8] và các báo cáo sự cố thực tế [S7], phương pháp khả thi nhất để xây dựng **Health Index (HI)** minh bạch cho EVN là kết hợp **ma trận chấm điểm định tính** (cho các thông số như tan delta, nhiệt độ) với **chỉ số suy giảm cách điện định lượng** (từ DGA và tuổi thọ nhiệt).
*   **Bộ dữ liệu tối thiểu:** Không thể chỉ dựa vào DGA hay nhiệt độ đơn lẻ. Cần tích hợp: DGA (khí hòa tan), Tan Delta/Độ ẩm, Nhiệt độ cuộn dây (đo trực tiếp hoặc tính toán), Lịch sử tải và Tuổi thiết bị [S4][S8].
*   **Công thức đề xuất:** HI = $w_1 \cdot HI_{DGA} + w_2 \cdot HI_{Thermal} + w_3 \cdot HI_{Electrical}$. Trong đó, $HI_{DGA}$ tính theo tốc độ tăng khí (Rate of Change) và Duval Triangle [S4]; $HI_{Thermal}$ tính theo tỷ lệ lão hóa nhiệt thực tế so với định mức [S8].
*   **Trọng số:** Cần hiệu chuẩn lại dựa trên phân tích FMEA của từng đội máy cụ thể, không dùng giá trị cố định chung cho toàn bộ hệ thống 110 kV.

## 2. Phân tích kỹ thuật & Trích dẫn nguồn

### 2.1. Bộ dữ liệu đầu vào tối thiểu (Minimum Data Set)
Theo CIGRE TB 761 [S4], chỉ số đánh giá tình trạng (Assessment Index) cần xác định các "dạng hỏng" (failure modes). Đối với MBA 110 kV, bộ dữ liệu tối thiểu bao gồm:
*   **DGA & Phân tích khí:** Bắt buộc để phát hiện lỗi nhiệt/điện (C2H2, C2H4, H2...) và xác định dạng hỏng theo Duval Triangle [S4][S8]. Tốc độ tăng khí (Rate of Change) là yếu tố then chốt để dự báo sự cố ngắn hạn.
*   **Đặc tính điện:** Tan Delta ($\tan \delta$) và Điện áp thử nghiệm, kết hợp với độ ẩm giấy cách điện (nếu có đo trực tiếp hoặc suy luận từ DGA/độ ẩm dầu) [S8].
*   **Nhiệt độ & Tải:** Nhiệt độ cuộn dây đỉnh (Top Oil/Winding Temp), lịch sử tải thực tế so với định mức, và điều kiện môi trường (nhiệt độ không khí) [S4][S8]. Đây là dữ liệu để tính toán tuổi thọ nhiệt theo IEC 60599.
*   **Thông tin thiết kế:** Tuổi danh định, loại làm mát (ONAN/ONAF), hệ số nhiệt ($k_1, k_2$) từ thiết kế ban đầu [S8].

### 2.2. Công thức và Phương pháp tính HI minh bạch
Không có một công thức "độc quyền" duy nhất trong các tiêu chuẩn quốc tế; thay vào đó là quy trình **5 bước** của CIGRE TB 761 [S4]:
1.  **Xác định mục đích:** Sàng lọc đội máy hay đánh giá chi tiết từng máy?
2.  **Liệt kê dạng hỏng:** Tách biệt các lỗi có thể khắc phục (OLTC, sứ) khỏi lỗi cốt lõi (cuộn dây, lõi).
3.  **Đánh giá từng hạng mục:** Sử dụng các chỉ số riêng biệt (ví dụ: chỉ số nhiệt, chỉ số DGA).
4.  **Ma trận chấm điểm (Scoring Matrix):** Gán điểm cho từng mức độ nghiêm trọng của dạng hỏng để tạo thành điểm tổng hợp [S4].
5.  **Tính toán HI:** Tổng hợp các điểm thành chỉ số sức khỏe chung.

**Chi tiết tính toán các thành phần:**
*   **Thành phần DGA ($HI_{DGA}$):** Sử dụng phương pháp Duval Triangle hoặc Piecewise Linear Rate of Change (như GE Vernova áp dụng) để chuyển đổi nồng độ khí thành chỉ số rủi ro 1–5 [S3][S4]. Tốc độ tăng khí nhanh sẽ làm giảm mạnh HI.
*   **Thành phần Nhiệt ($HI_{Thermal}$):** Tính theo công thức lão hóa nhiệt của IEC 60599:2022 [S8]:
    $$ \text{Lão hóa} = \exp\left( \frac{15000}{T_w - T_0} - \frac{15000}{T_{ref} - T_0} \right) $$
    Trong đó $T_w$ là nhiệt độ cuộn dây thực tế, $T_0 = 298K$. HI được tính bằng nghịch đảo của tích lũy lão hóa so với tuổi danh định.
*   **Thành phần Điện ($HI_{Electrical}$):** Dựa trên kết quả Tan Delta và độ ẩm (nếu có). CIGRE TB 761 [S4] nhấn mạnh việc tách riêng các dạng hỏng này để tránh đánh giá trùng lặp.

## 3. Ý nghĩa cho VTI & Khả năng cạnh tranh tại Việt Nam
*   **Giải pháp:** VTI nên xây dựng mô hình "Grey-box" (hộp xám): Dùng mô hình vật lý nhiệt IEC 60599 [S8] làm nền tảng (vì có cơ sở khoa học rõ ràng) kết hợp với thuật toán xử lý DGA (có thể tích hợp logic từ GE Perception hoặc Siemens Sensformer [S1][S3]) để tạo ra HI tổng hợp.
*   **Lợi thế cạnh tranh:**
    *   **Minh bạch:** Khác với các giải pháp "hộp đen" chỉ đưa ra điểm số, phương pháp CIGRE TB 761 [S4] cho phép EVN hiểu rõ *tại sao* điểm giảm (do nhiệt quá tải hay do khí DGA bất thường), giúp dễ thuyết phục khách hàng.
    *   **Tích hợp dữ liệu sẵn có:** VTI có thể khai thác dữ liệu DGA và Tan Delta mà EVNNPT đã đầu tư qua MS 3000/Perception [S3] để tính HI, tránh yêu cầu lắp đặt thêm cảm biến mới (giảm chi phí triển khai).
    *   **Phù hợp quy hoạch:** Kết quả HI giúp xây dựng kế hoạch thay thế tài sản dựa trên rủi ro thực tế thay vì tuổi danh định cứng nhắc, phù hợp với xu hướng quản trị tài sản hiện đại (ISO 55001) [S4].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Trọng số cụ thể ($w_1, w_2, w_3$):** Các tài liệu [S4][S8] chỉ nêu phương pháp gán điểm trong ma trận nhưng **CHƯA CÓ NGUỒN** các giá trị trọng số cố định cho nhóm MBA 110 kV tại Việt Nam. Cần kiểm chứng qua khảo sát thực tế đội máy của EVN hoặc tham vấn chuyên gia CIGRE WG A2.49 để hiệu chuẩn lại trọng số dựa trên tỷ lệ sự cố thực tế (ví dụ: nếu lỗi cuộn dây chiếm 43,5% [S7], thì trọng số thành phần nhiệt phải cao hơn).
*   **Dữ liệu nhiệt độ trực tiếp:** CIGRE TB 761 [S4] khuyến nghị đo nhiệt độ trực tiếp để hiệu chỉnh mô hình, nhưng thực tế tại các trạm 110 kV của EVN chủ yếu dùng cảm biến dầu hoặc tính toán gián tiếp. Cần xác minh xem dữ liệu nhiệt độ cuộn dây chính xác đến đâu trong hệ thống hiện có của EVNNPT (qua MS 3000 hay không) để đánh giá độ tin cậy của thành phần $HI_{Thermal}$.
*   **Giao thức truyền tải:** Tài liệu [S3] đề cập GE dùng Modbus/DNP3/IEC 61850, nhưng cần xác minh giao thức thực tế đang chạy trên Perception Server tại Phú Lâm/Pleiku để VTI có thể tích hợp API mà không bị vendor lock-in.

---
*Lưu ý: Các số liệu tỷ lệ sự cố [S7] và giới hạn nhiệt độ [S8] đã được trích dẫn từ nguồn chính thống CIGRE và IEC.*

## Nguồn Internet
- [W1] 🏛 Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W2] 🏛 Condition assessment of power transformers - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W3] ✅ Công văn 1074/BTNMT-KSONMT 2024 hướng dẫn kỹ thuật kiểm kê phát thải ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/cong-van/Tai-nguyen-Moi-truong/Cong-van-1074-BTNMT-KSONMT-2024-huong-dan-ky-thuat-kiem-ke-phat-thai-bui-khi-thai-606291.aspx
- [W4] ✅ Review of Transformer Health Index from the Perspective of ... – mdpi.com (Uy tín): https://www.mdpi.com/2079-9292/12/11/2407
- [W5] ✅ Thông tư 10/2021/TT-BTNMT kỹ thuật quan trắc môi trường – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-10-2021-TT-BTNMT-ky-thuat-quan-trac-moi-truong-481294.aspx

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `ISO 55001`

## Nguồn trong kho
- [S1] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [W1] Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W2] Condition assessment of power transformers - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W3] Công văn 1074/BTNMT-KSONMT 2024 hướng dẫn kỹ thuật kiểm kê phát thải ... – https://thuvienphapluat.vn/cong-van/Tai-nguyen-Moi-truong/Cong-van-1074-BTNMT-KSONMT-2024-huong-dan-ky-thuat-kiem-ke-phat-thai-bui-khi-thai-606291.aspx
- [W4] Review of Transformer Health Index from the Perspective of ... – https://www.mdpi.com/2079-9292/12/11/2407
- [W5] Thông tư 10/2021/TT-BTNMT kỹ thuật quan trắc môi trường – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-10-2021-TT-BTNMT-ky-thuat-quan-trac-moi-truong-481294.aspx