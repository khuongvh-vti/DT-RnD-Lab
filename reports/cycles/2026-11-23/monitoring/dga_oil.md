# 📡 Online Monitoring & Chẩn đoán · Chuyên viên DGA & dầu cách điện

**Nhiệm vụ:** Đánh giá độ chính xác DGA online theo CIGRE TB 783 so với lấy mẫu truyền thống

**Câu hỏi:** Liệt kê các hệ thống DGA online thương mại đáp ứng tiêu chuẩn CIGRE TB 783; so sánh sai số đo lường và quy trình hiệu chuẩn tại hiện trường so với phương pháp lấy mẫu thủ công.

_Engine: local/qwen3.5:9b_

### BÁO CÁO NGHIÊN CỨU: ĐÁNH GIÁ ĐỘ CHÍNH XÁC DGA ONLINE THEO CIGRE TB 783

#### 1. Kết luận chính – Điểm mới tìm được
*   **Độ chính xác thực tế:** Theo thử nghiệm của CIGRE (2003-2019), đa số monitor DGA online đạt độ chính xác ±15% theo IEC, nhưng ở nồng độ khí thấp (<10 ppm), sai số có thể lên tới >50% hoặc ≥75%, khiến chẩn đoán bằng tam giác Duval trở nên không khả thi [S6].
*   **Giới hạn công nghệ:** Cảm biến chất rắn (H2/CO) và phương pháp hồng ngoại/quang âm thường gặp nhiễu từ hơi dầu, gây trôi hiệu chuẩn. Sai số hệ thống ảnh hưởng trực tiếp đến tính toán tốc độ tăng khí ($\Delta$), dẫn đến báo động giả hoặc bỏ sót sự cố [S6].
*   **Tiêu chuẩn nghiệm thu:** Chưa có tiêu chuẩn quốc gia (VN) hay quy trình SAT cụ thể của EVN cho DGA online. Các nhà cung cấp thương mại (OMICRON, Doble, Siemens) tự đề xuất quy trình hiệu chuẩn tại hiện trường nhưng thiếu cơ sở pháp lý bắt buộc [S2][S8].

#### 2. Phân tích kỹ thuật & So sánh
*   **Phân loại Monitor theo CIGRE TB 783:** Hệ thống được chia làm các nhóm dựa trên khí đo:
    *   Nhóm M1/M1*: Chỉ đo H2 hoặc tổng hợp (phát hiện lỗi nhưng không nhận diện chi tiết) [S6].
    *   Nhóm M5/M6/M7/M8: Đo đủ 6-9 khí (H2, CH4, C2H4, C2H2, CO, CO2, O2, N2), cho phép phân tích Duval Triangle và nhận diện các lỗi nhỏ như S, O, C [S6].
*   **So sánh với phương pháp lấy mẫu thủ công:**
    *   *Lấy mẫu (Offline/GC):* Là "Ground Truth" chuẩn xác nhất. Các phòng thí nghiệm đạt ISO 17025/17034 là bắt buộc để làm chuẩn [S6].
    *   *DGA Online:* Công nghệ GC online (cần khí mang) và cảm biến quang âm/hồng ngoại đang được tích hợp vào các hệ thống như **OMICRON MONTRANO/MONTESTO 200** [S2] và **Doble Calisto R9** (công nghệ DIPAS, tự hiệu chuẩn bằng hơi nước) [S2]. Tuy nhiên, CIGRE cảnh báo sai số ±30% vẫn phổ biến ở nồng độ thường gặp (>10 ppm), đặc biệt với phương pháp head-space [S6].
*   **Quy trình hiệu chuẩn:** CIGRE khuyến nghị kiểm chứng monitor và phòng thí nghiệm bằng mẫu chuẩn *gas-in-oil* (Phụ lục F của TB 783) thay vì chỉ dùng khí chuẩn. Hiệu chuẩn tại hiện trường cần đảm bảo độ tin cậy cảm biến và phát hiện sự trôi [S6].

#### 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại VN)
*   **Chiến lược chào hàng:** VTI nên đề xuất giải pháp DGA Online là công cụ **"Giám sát xu hướng" (Trend Monitoring)** thay vì "Chẩn đoán tuyệt đối" để tránh rủi ro sai số. Kết hợp với lấy mẫu định kỳ (theo IEEE C57.104-2019) để hiệu chuẩn lại hệ thống [S3][S6].
*   **Lợi thế cạnh tranh:** Tận dụng xu hướng "Bảo dưỡng theo tình trạng" (CBM) thay vì bảo dưỡng theo thời gian, ưu tiên giám sát các bộ phận nguy hiểm nhất của MBA 110kV tại VN là OLTC (34%) và Cuộn dây (44%) thông qua DGA [S6].
*   **Tuân thủ pháp lý:** Do chưa có quy chuẩn kỹ thuật quốc gia về DGA online, VTI cần xây dựng tiêu chí nghiệm thu (SAT) nội bộ dựa trên CIGRE TB 783 và IEEE C57.104, đồng thời nhấn mạnh khả năng xử lý dữ liệu **On-premise** tại Việt Nam để tuân thủ Luật An ninh dữ liệu dự kiến [S7].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Quy chuẩn EVN/EVNNPT:** Chưa tìm thấy văn bản quy định cụ thể về tiêu chí kỹ thuật, ngưỡng cảnh báo và quy trình SAT cho hệ thống DGA online của EVN.
    *   *Nơi kiểm chứng:* Phòng Kỹ thuật Hệ thống điện (EVN), Ban Quản lý dự án các công trình điện lực; Hồ sơ mời thầu (HSMT) gần đây của EVN/EVNNPT cho hạng mục giám sát online MBA 110–500 kV.
*   **Chi tiết thử nghiệm CIGRE:** Cần xem bản gốc CIGRE TB 783 để lấy bảng số liệu chi tiết về sai số cụ thể theo từng loại cảm biến và nồng độ khí, thay vì chỉ dựa vào tóm tắt trong Fact sheet [S6].
    *   *Nơi kiểm chứng:* Thư viện tài liệu kỹ thuật của CIGRE (cigre.org) hoặc kho dữ liệu nội bộ VTI nếu có bản gốc.

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1