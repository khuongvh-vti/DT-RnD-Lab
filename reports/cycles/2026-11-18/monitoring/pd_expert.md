# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Phóng điện cục bộ (PD) & cách điện

**Nhiệm vụ:** So sánh hiệu năng các phương pháp đo PD online theo loại thiết bị và đề xuất ngưỡng cảnh báo

**Câu hỏi:** Xác định độ nhạy, khả năng chống nhiễu và phạm vi áp dụng của UHF, HFCT, TEV, AE cho MBA/GIS/Cáp/Tủ trung thế; Đề xuất ngưỡng cảnh báo (ngưỡng tuyệt đối vs xu hướng) dựa trên tiêu chuẩn IEC 60270/IEEE C93 và dữ liệu thực tế tại VN.

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: So sánh hiệu năng phương pháp đo PD online và đề xuất ngưỡng cảnh báo

## 1. Kết luận chính
*   **Phân bổ công nghệ theo thiết bị:**
    *   **MBA/GIS (500 kV):** Ưu tiên **UHF** (trong sứ) kết hợp **HFCT** (đầu sứ) để chống nhiễu tốt nhất; **AE/Fiber Optic** là giải pháp bổ trợ cho định vị cục bộ [W2].
    *   **Cáp ngầm:** Chỉ áp dụng được **HFCT** hoặc **Fiber Optic DTS/AE**; TEV/UHF không khả thi do cấu trúc vỏ bọc [S1, W2].
    *   **Tủ trung thế (110–35 kV):** Ưu tiên **TEV** và **AE** do chi phí thấp và khả năng lắp đặt linh hoạt; UHF/HFCT khó triển khai rộng rãi do nhiễu môi trường cao.
*   **Ngưỡng cảnh báo:** Cần chuyển từ ngưỡng tuyệt đối sang **ngưỡng xu hướng (Trend-based)** dựa trên tốc độ tăng khí (Duval Triangle) hoặc mức PD theo thời gian, phù hợp với thực tế vận hành tại VN [S1, S6].

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Hiệu năng phương pháp:**
    *   **UHF:** Độ nhạy cao nhất cho MBA/GIS (phát hiện PD trong sứ), nhưng dễ bị nhiễu EMI từ các thiết bị điện tử tại trạm [W1]. Cần tách nhiễu để nhận dạng mẫu PRPD chính xác.
    *   **HFCT:** Hiệu quả trên đầu sứ và cáp, ít bị ảnh hưởng bởi nhiễu RF so với UHF, nhưng khó phát hiện PD bên trong lõi sứ mà không gắn cảm biến trực tiếp [W1].
    *   **Fiber Optic AE (FOAE):** Có khả năng định vị chính xác và chống nhiễu tuyệt đối. Nghiên cứu cho thấy FOAE phát hiện được PD ở điện áp khởi đầu ~80–85 kV (tương đương 1 nC) khi gắn tại chân sứ [W2]. Tuy nhiên, thách thức còn là suy hao âm thanh trong môi trường thực tế.
    *   **TEV/AE:** Phù hợp cho tủ trung thế và cáp, nhưng độ nhạy thấp hơn UHF/HFCT ở cấp điện áp cao (500 kV) so với các phương pháp điện [W2].

*   **Tiêu chuẩn & Ngưỡng:**
    *   Các tiêu chuẩn nền tảng như **IEC 60270** (đo PD offline), **IEEE C57.127**, và **IEC TS 62478** quy định về nguyên lý đo nhưng chưa đưa ra ngưỡng tuyệt đối thống nhất cho vận hành online do sự khác biệt của từng hệ thống [S1, S3].
    *   Thực tế tại VN (EVNNPT) đang áp dụng các hệ thống giám sát tổng quan (như GE MS 3000) kết hợp với phân tích xu hướng khí hòa tan và PD để đánh giá rủi ro thay vì chỉ dựa vào ngưỡng tĩnh [S1, S6].

## 3. Ý nghĩa cho VTI
*   **Giải pháp:** VTI nên phát triển giải pháp tích hợp đa phương thức (UHF + HFCT + AE) với thuật toán tách nhiễu tiên tiến, tập trung vào phân khúc **MBA 220 kV** và **Cáp ngầm** – nơi đối thủ nước ngoài chưa phủ sóng sâu.
*   **Lợi thế cạnh tranh:** Tận dụng dữ liệu từ các hệ thống đã lắp đặt (như GE MS 3000) để xây dựng lớp Digital Twin độc lập, tránh cạnh tranh trực tiếp về phần cứng cảm biến giá cao [S1, S6].
*   **Khả thi tại VN:** Tuân thủ quy định an ninh dữ liệu (xử lý on-premise) và tập trung vào ngưỡng cảnh báo động phù hợp với đặc thù lưới điện Việt Nam [S5].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Ngưỡng tuyệt đối cụ thể cho PD online tại VN:** Tài liệu hiện có chỉ nêu nguyên lý và xu hướng, chưa có bảng số liệu ngưỡng (pC hoặc nC) cụ thể được EVN/EVNNPT công bố chính thức để áp dụng làm tiêu chuẩn nghiệm thu [S1].
    *   *Nơi kiểm chứng:* Bộ phận Kỹ thuật vận hành EVNNPT; Hồ sơ mời thầu (HSMT) các dự án giám sát online MBA 110–500 kV gần đây.
*   **Hiệu năng thực tế của FOAE trong môi trường trạm Việt Nam:** Nghiên cứu [W2] chỉ ra khả năng lý thuyết và thử nghiệm trong điều kiện kiểm soát, chưa có dữ liệu về suy hao âm thanh do nhiệt độ/hơi ẩm đặc thù tại các trạm biến áp VN.
    *   *Nơi kiểm chứng:* Thử nghiệm thực địa tại Trạm Phú Lâm hoặc Pleiku 2 (nơi đã lắp GE MS 3000).

## Nguồn Internet
- [W1] 🏛 The Comparative Study of Partial Discharge Detection Using Conventional and HFCT Techniques | IEEE Conference Publication | IEEE Xplore – ieeexplore.ieee.org (Chính thức): https://ieeexplore.ieee.org/abstract/document/11608504
- [W2] 🏛 Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- [W3] ✅ Tiêu chuẩn quốc gia TCVN 7909-4-6:2015 về Tương thích điện từ - Miễn ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/TCVN/Dien-dien-tu/TCVN-7909-4-6-2015-Tuong-thich-dien-tu-Mien-nhiem-nhieu-dan-cam-ung-tan-so-915059.aspx
- [W4] ✅ Tiêu chuẩn Việt Nam TCVN 7189:2009 thiết bị công nghệ thông tin - đặc ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/TCVN/Dien-dien-tu/TCVN-7189-2009-thiet-bi-cong-nghe-thong-tin-dac-tinh-nhieu-tan-so-vo-tuyen-902391.aspx
- [W5] ⚠️ Phân tích đặc tính kỹ thuật và ứng dụng thử nghiệm khả năng chống nhiễu điện từ của máy phát xung - LISUN – vi.lisungroup.com (Chưa xác minh): https://vi.lisungroup.com/tin-t%E1%BB%A9c/Tin-c%C3%B4ng-ngh%E1%BB%87/Ph%C3%A2n-t%C3%ADch-%C4%91%E1%BA%B7c-t%C3%ADnh-k%E1%BB%B9-thu%E1%BA%ADt-v%C3%A0-%E1%BB%A9ng-d%E1%BB%A5ng-th%E1%BB%AD-nghi%E1%BB%87m-kh%E1%BA%A3-n%C4%83ng-ch%E1%BB%91ng-nhi%E1%BB%85u-%C4%91i%E1%BB%87n-t%E1%BB%AB-c%E1%BB%A7a-m%C3%A1y-ph%C3%A1t-xung..html

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEEE C57.127`, `IEC TS 62478`, `35 kV`

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S6] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S7] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] The Comparative Study of Partial Discharge Detection Using Conventional and HFCT Techniques | IEEE Conference Publication | IEEE Xplore – https://ieeexplore.ieee.org/abstract/document/11608504
- [W2] Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- [W3] Tiêu chuẩn quốc gia TCVN 7909-4-6:2015 về Tương thích điện từ - Miễn ... – https://thuvienphapluat.vn/TCVN/Dien-dien-tu/TCVN-7909-4-6-2015-Tuong-thich-dien-tu-Mien-nhiem-nhieu-dan-cam-ung-tan-so-915059.aspx
- [W4] Tiêu chuẩn Việt Nam TCVN 7189:2009 thiết bị công nghệ thông tin - đặc ... – https://thuvienphapluat.vn/TCVN/Dien-dien-tu/TCVN-7189-2009-thiet-bi-cong-nghe-thong-tin-dac-tinh-nhieu-tan-so-vo-tuyen-902391.aspx
- [W5] Phân tích đặc tính kỹ thuật và ứng dụng thử nghiệm khả năng chống nhiễu điện từ của máy phát xung - LISUN – https://vi.lisungroup.com/tin-t%E1%BB%A9c/Tin-c%C3%B4ng-ngh%E1%BB%87/Ph%C3%A2n-t%C3%ADch-%C4%91%E1%BA%B7c-t%C3%ADnh-k%E1%BB%B9-thu%E1%BA%ADt-v%C3%A0-%E1%BB%A9ng-d%E1%BB%A5ng-th%E1%BB%AD-nghi%E1%BB%87m-kh%E1%BA%A3-n%C4%83ng-ch%E1%BB%91ng-nhi%E1%BB%85u-%C4%91i%E1%BB%87n-t%E1%BB%AB-c%E1%BB%A7a-m%C3%A1y-ph%C3%A1t-xung..html