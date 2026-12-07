# 📡 Online Monitoring & Chẩn đoán · Chuyên viên DGA & dầu cách điện

**Nhiệm vụ:** Đánh giá độ chính xác DGA online theo CIGRE TB 783 và quy trình kiểm chứng tại hiện trường

**Câu hỏi:** Nghiên cứu chi tiết yêu cầu của CIGRE TB 783 về độ chính xác đa khí (H2, CH4, C2H2...); tìm quy trình kiểm chứng chéo giữa DGA online và phòng thí nghiệm cầm tay tại các trạm mẫu.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: ĐỘ CHÍNH XÁC DGA ONLINE THEO CIGRE TB 783 & QUY TRÌNH KIỂM CHỨNG

## 1. Kết luận chính (Key Findings)
*   **Yêu cầu độ chính xác:** Theo CIGRE TB 783, hệ thống DGA online cần đạt sai số tối đa **±15%** so với kết quả phòng thí nghiệm để đảm bảo tính tin cậy trong chẩn đoán [S2]. Các cảm biến chất rắn (H2/CO) thường có sai số lớn hơn ở nồng độ thấp (<10 ppm), có thể lên đến >50%, làm vô hiệu hóa các phương pháp chẩn đoán như Duval Triangles.
*   **Phân loại Monitor:** TB 783 phân loại monitor theo khả năng nhận diện lỗi: M1/M1* (chỉ H2) → M2 (H2, CO) → M3/M5 (đa khí cơ bản) → M6/M7/M8/M9 (đầy đủ khí + O2/N2/CO2 để phân biệt 10 loại ứng suất). Chỉ các hệ thống cấp cao (M6+) mới đủ khả năng chẩn đoán chi tiết các lỗi nhỏ như giấy cacbon hóa (C) hoặc quá nhiệt nhẹ (O) [S2].
*   **Quy trình kiểm chứng:** Bắt buộc phải thực hiện kiểm chứng chéo (Cross-check) giữa DGA online và phòng thí nghiệm cầm tay (handheld GC) tại hiện trường bằng mẫu chuẩn khí hòa tan trong dầu (Gas-in-oil standard samples) theo Phụ lục F của TB 783 [S2].

## 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Độ chính xác và Giới hạn:** CIGRE TB 783 chỉ ra rằng khoảng 20 monitor được thử nghiệm từ năm 2003, đa số đạt ±15% của IEC [S2]. Tuy nhiên, ở nồng độ khí thấp (<10 ppm), sai số có thể vượt quá 50% (dưới 5 ppm có thể ≥75%), khiến việc sử dụng Tam giác Duval trở nên không khả thi do tín hiệu nhiễu [S2]. Sai số hệ thống còn gây lệch tốc độ tăng khí (Rate of Change) theo tỷ lệ tương ứng, dẫn đến báo động giả hoặc bỏ sót sự cố [S2].
*   **Công nghệ cảm biến:** TB 783 so sánh các công nghệ: Sắc ký khí (GC - giống phòng thí nghiệm), Quang âm/Hồng ngoại (không tiêu hao khí nhưng dễ bị nhiễu hơi dầu), và Cảm biến chất rắn (H2/CO) [S2]. Các monitor GC thường chính xác hơn nhưng cần bảo trì phức tạp; cảm biến chất rắn phù hợp cho nồng độ cao nhưng kém tin cậy ở ngưỡng cảnh báo sớm [S2].
*   **Phân loại lỗi:** TB 771 bổ sung các tiểu loại lỗi (S, O, C, T3-H) và khuyến nghị sử dụng Duval Triangles 4, 5 và Pentagon 2 để phân biệt chúng. Các monitor chỉ đo H2/CO (M2) không thể nhận diện được các lỗi này [S1].
*   **Thực tế triển khai:** GE Vernova đang triển khai hệ thống MS 3000 tại EVNNPT (trạm Phú Lâm, Pleiku 2...) với khả năng tích hợp DGA900 và các cảm biến khác [S6]. Qualitrol cung cấp giải pháp QTMS sử dụng GC Serveron TM8 đạt chứng nhận IEC 61850 [S3].

## 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh)
*   **Tiêu chuẩn nghiệm thu (SAT):** VTI cần đưa yêu cầu **"Độ chính xác ±15% so với GC cầm tay tại hiện trường"** và **"Khả năng đo đa khí tối thiểu M5/M6"** vào hợp đồng thầu DGA online. Không chấp nhận chỉ số sai lệch lớn hơn 30% ở nồng độ thường gặp (>10 ppm) [S2].
*   **Chiến lược cạnh tranh:** Thay vì tự chế tạo cảm biến (rủi ro về độ chính xác và hiệu chuẩn), VTI nên tập trung vào tích hợp hệ thống (System Integrator). Sử dụng các module DGA online có sẵn từ đối tác uy tín (như Qualitrol, GE hoặc OEM khác) nhưng phải yêu cầu chứng nhận kiểm chứng chéo theo Phụ lục F của TB 783.
*   **Khả thi tại Việt Nam:** Áp dụng quy trình kiểm chứng bắt buộc sẽ giúp EVN/NPT loại bỏ các thiết bị "xịn vỏ" có sai số lớn, đảm bảo an toàn lưới điện trước khi đưa vào vận hành thương mại. VTI có thể cung cấp giải pháp "DGA Online + DT" dựa trên dữ liệu chuẩn xác này làm lớp phân tích nâng cao (Predictive) thay vì chỉ báo động đơn thuần.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Chi tiết quy trình thử nghiệm:** Tài liệu [S2] và [W1] đề cập đến "Phụ lục F" và "Bảng 6.2" về phương pháp thử nghiệm và kết quả của 20 monitor, nhưng nội dung chi tiết các bước thực hiện (chuẩn bị mẫu, số lần lặp, tiêu chí chấp nhận cụ thể cho từng loại khí) **CHƯA CÓ NGUỒN** trong văn bản tóm tắt hiện có.
    *   *Nơi kiểm chứng:* Truy cập trực tiếp tài liệu gốc **CIGRE TB 783 (DGA monitoring systems)** tại [W1] hoặc thư viện CIGRE e-Cigre để đọc toàn văn Phụ lục F và Bảng 6.2.
*   **Số liệu thực tế tại Việt Nam:** Mặc dù có thông tin về việc GE lắp đặt MS 3000 tại EVNNPT ([S6]), nhưng số liệu cụ thể về độ chính xác của các monitor đang chạy tại các trạm Phú Lâm, Pleiku 2 so với kết quả GC cầm tay **CHƯA CÓ NGUỒN**.
    *   *Nơi kiểm chứng:* Yêu cầu báo cáo nghiệm thu (SAT) hoặc dữ liệu vận hành thực tế từ đơn vị quản lý dự án (PTC3/Công ty CP 3C) tại EVNNPT để đối chiếu.

## Nguồn Internet
- [W1] 🏛 DGA monitoring systems - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/783-dga-monitoring-systems.html
- [W2] 🏛 CIGRE > Technical brochures – cigre.org (Chính thức): https://www.cigre.org/GB/publications/technical-brochures
- [W3] 🏛 Two new technical brochures from the CIGRE working group on DGA | Vaisala – vaisala.com (Chính thức): https://www.vaisala.com/en/blog/2019-11/two-new-technical-brochures-cigre-working-group-dga
- [W4] 🏛 307 December 2019 | ELECTRA – electra.cigre.org (Chính thức): https://electra.cigre.org/307-december-2019.html
- [W5] 🏛 CIGRE SC D2 > Technical Brochures – d2.cigre.org (Chính thức): https://d2.cigre.org/GB/publications/technical-brochures

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S4] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S5] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S6] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] DGA monitoring systems - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/783-dga-monitoring-systems.html
- [W2] CIGRE > Technical brochures – https://www.cigre.org/GB/publications/technical-brochures
- [W3] Two new technical brochures from the CIGRE working group on DGA | Vaisala – https://www.vaisala.com/en/blog/2019-11/two-new-technical-brochures-cigre-working-group-dga
- [W4] 307 December 2019 | ELECTRA – https://electra.cigre.org/307-december-2019.html
- [W5] CIGRE SC D2 > Technical Brochures – https://d2.cigre.org/GB/publications/technical-brochures