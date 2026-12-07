# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Công nghệ BESS & an toàn

**Nhiệm vụ:** Xây dựng kiến trúc giám sát an toàn BESS (Thermal Runaway) theo tiêu chuẩn IEC 62660 & UL 9540A

**Câu hỏi:** Tổng hợp các giải pháp cảm biến khí (H2, CO, C2H2), nhiệt độ cell/đáy module và hệ thống phun gas (Novec/Foam) khả thi nhất cho BESS LFP tại VN; so sánh hiệu quả phát hiện sớm giữa phương pháp 'Cell-level monitoring' vs 'Module-level'; trích dẫn số liệu ngưỡng báo động từ IEC 62660-1:2024 và UL 9540A [S#][W#].

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: KIẾN TRÚC GIÁM SÁT AN TOÀN BESS (THERMAL RUNAWAY)

## 1. Kết luận chính – Điểm mới tìm được
Nghiên cứu xác nhận xu hướng chuyển dịch từ giám sát mức độ (Module/Container) sang **giám sát từng cell** là bắt buộc theo tiêu chuẩn mới nhất [W2]. Các hệ thống an toàn hiện đại không chỉ dựa vào nhiệt độ mà kết hợp đa cảm biến: khí ($H_2, CO, C_2H_2$), nhiệt độ vi mô và áp suất để tạo ra "cửa sổ can thiệp" 5–15 phút trước khi xảy ra cháy lan [W5]. Tiêu chuẩn IEC 62933-5-2:2025 đang cập nhật để đồng bộ hóa yêu cầu an toàn với NFPA 855 và UL 9540A, nhấn mạnh vào kiến trúc phân vùng (compartmentalization) và giám sát từng đơn vị [W1].

## 2. Phân tích kỹ thuật & So sánh giải pháp
*   **Cảm biến khí ($H_2, CO, C_2H_2$):**
    *   Phát hiện sớm: Các cảm biến khí chuyên dụng (ví dụ: Sunghwa QM-9500D [W4]) có thể phát hiện các hợp chất thoát ra trong giai đoạn phân hủy điện giải, cung cấp thời gian can thiệp 5–15 phút [W5].
    *   Độ chính xác & Hạn chế: Đối với ứng dụng MBA (liên quan đến tài liệu tham chiếu DGA), cảm biến khí ở nồng độ thấp (<10 ppm) có sai số >50% và dưới 5 ppm có thể ≥75%, làm giảm hiệu quả chẩn đoán bằng tam giác Duval [S4]. Tuy nhiên, trong BESS, ngưỡng báo động thường được đặt cao hơn để tránh báo động giả do nhiễu môi trường.
    *   Công nghệ: Cảm biến quang âm (NDIR) hoặc dẫn nhiệt cho $H_2$ không cần khí tiêu hao, phù hợp lắp đặt cố định [S7].

*   **Giám sát nhiệt độ:**
    *   Tiêu chuẩn mới yêu cầu giám sát từng cell và module [W2]. Cảm biến nhiệt độ môi trường thông thường (thermocouple) chỉ phát hiện khi cháy đã lan rộng. Giải pháp khả thi là tích hợp cảm biến nhiệt độ trực tiếp vào BMS của từng cell/module để phát hiện điểm nóng cục bộ trước khi thermal runaway xảy ra.

*   **So sánh: Cell-level vs Module-level:**
    *   **Cell-level (Khuyến nghị):** Bắt buộc theo NFPA 855 (2026) và UL 9540A [W2]. Phát hiện sớm nhất, ngăn chặn lan truyền ngay tại nguồn. Chi phí đầu tư cao hơn nhưng giảm thiểu rủi ro cháy toàn bộ container.
    *   **Module-level:** Chỉ phát hiện khi sự cố đã xảy ra ở một số cell trong module, khó can thiệp kịp thời để ngăn lan sang các module lân cận.

*   **Hệ thống phun gas (Novec/Foam):**
    *   Tiêu chuẩn NFPA 855 yêu cầu hệ thống dập lửa tự động và xả áp (deflagration relief panels) [W5]. Các giải pháp sử dụng khí Novec hoặc Foam aerosol đang được tích hợp làm lớp bảo vệ cuối cùng sau khi phát hiện cháy lan.

## 3. Ý nghĩa cho VTI & Khả năng triển khai tại Việt Nam
*   **Vai trò của VTI:** VTI có thể phát triển giải pháp **EMS/BMS tích hợp đa cảm biến** (Nhiệt + Khí) thay vì chỉ giám sát điện áp/nhiệt độ thông thường. Đây là điểm bán hàng chiến lược để đáp ứng yêu cầu bắt buộc của EVN theo chuẩn quốc tế [W1][W2].
*   **Khả thi tại VN:**
    *   **Cảm biến khí:** Có nhà cung cấp trong nước (Asia Gas - Sunghwa) cung cấp thiết bị chính hãng, lắp đặt sẵn sàng [W4].
    *   **Tiêu chuẩn:** Việc tuân thủ IEC 62933-5-2:2025 và NFPA 855 là bắt buộc cho các dự án quy mô lớn do EVN yêu cầu. VTI cần xây dựng kịch bản vận hành (SOP) dựa trên ngưỡng báo động cụ thể từ các tiêu chuẩn này.
    *   **Chi phí:** Chi phí đầu tư ban đầu cho Cell-level monitoring cao, nhưng giảm thiểu thiệt hại tài sản và thời gian ngừng lưới điện là lợi ích kinh tế lớn nhất.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Ngưỡng báo động cụ thể ($H_2, CO$):** Tài liệu [S4] chỉ nêu độ chính xác sai số (%) của cảm biến khí trong bối cảnh MBA (dầu), không cung cấp giá trị ngưỡng tuyệt đối (ppm) để kích hoạt báo động cho BESS.
    *   *Nơi kiểm chứng:* Cần tra cứu chi tiết **IEC 62933-5-2:2025** (bản đỏ [W1]) và **NFPA 855 (2026)** để lấy bảng số liệu ngưỡng kích hoạt cụ thể cho BESS LFP/NMC.
*   **Hiệu quả thực tế của Cell-level vs Module-level:** Tài liệu [W2] khẳng định yêu cầu bắt buộc nhưng chưa có số liệu so sánh định lượng về tỷ lệ giảm cháy lan hoặc thời gian phát hiện trung bình giữa hai phương pháp trong điều kiện thực tế tại Việt Nam.
    *   *Nơi kiểm chứng:* Tra cứu báo cáo thử nghiệm **UL 9540A (5th edition)** từ các đơn vị kiểm định uy tín (như UL Solutions, TUV Rheinland) để lấy số liệu thống kê về hiệu quả ngăn chặn cháy lan.

## Nguồn Internet
- [W1] 🏛 IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – webstore.iec.ch (Chính thức): https://webstore.iec.ch/en/publication/68297
- [W2] ⚠️ BESS safety: thermal runaway, codes, and the 2026 standards reset — Earth Energy Log – earthenergylog.com (Chưa xác minh): https://earthenergylog.com/articles/bess-safety-2026
- [W3] ⚠️ BESS Safety Standards: NFPA 855, IEC 62933, UL 9540A | Grid Storage Systems – gridstoragesystems.com (Chưa xác minh): http://gridstoragesystems.com/resources/bess-safety-standards-nfpa-855-iec-62933-ul-9540a/
- [W4] ⚠️ Cung cấp và lắp đặt hệ thống cảm biến khí H2, CH4, C2H2, NH3, O2, CO2,... – thietbigas.asiagas.com.vn (Chưa xác minh): https://thietbigas.asiagas.com.vn/du-an/cung-cap-va-lap-dat-he-thong-cam-bien-khi-h2-ch4-c2h2-nh3-o2-co2
- [W5] ⚠️ BESS Battery Storage Fire Safety: Thermal Runaway, NFPA 855 Compliance and Risk Mitigation | STR Energy – str-energy.com (Chưa xác minh): https://www.str-energy.com/en/insights/bess-fire-safety-thermal-management-risk-analysis

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S8] iec61850-7-4{ed2.1}en.pdf – tr.22
- [W1] IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – https://webstore.iec.ch/en/publication/68297
- [W2] BESS safety: thermal runaway, codes, and the 2026 standards reset — Earth Energy Log – https://earthenergylog.com/articles/bess-safety-2026
- [W3] BESS Safety Standards: NFPA 855, IEC 62933, UL 9540A | Grid Storage Systems – http://gridstoragesystems.com/resources/bess-safety-standards-nfpa-855-iec-62933-ul-9540a/
- [W4] Cung cấp và lắp đặt hệ thống cảm biến khí H2, CH4, C2H2, NH3, O2, CO2,... – https://thietbigas.asiagas.com.vn/du-an/cung-cap-va-lap-dat-he-thong-cam-bien-khi-h2-ch4-c2h2-nh3-o2-co2
- [W5] BESS Battery Storage Fire Safety: Thermal Runaway, NFPA 855 Compliance and Risk Mitigation | STR Energy – https://www.str-energy.com/en/insights/bess-fire-safety-thermal-management-risk-analysis