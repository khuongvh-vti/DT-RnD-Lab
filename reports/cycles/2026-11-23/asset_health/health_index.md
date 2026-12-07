# 🩺 Asset Management & Health Index · Chuyên viên Health Index & đánh giá tình trạng

**Nhiệm vụ:** Xây dựng bộ tham số tối thiểu và công thức tính Health Index (HI) cho MBA 110 kV dựa trên biên bản thí nghiệm định kỳ (DGA, nhiệt độ, PD)

**Câu hỏi:** Liệt kê các chỉ số đầu vào bắt buộc từ biên bản thí nghiệm (ví dụ: tỷ số DGA Duval Triangle, điện trở cách điện, tan delta) và trọng số tương ứng để tính HI theo chuẩn IEC 60075/IEEE C57.91; xác định ngưỡng cảnh báo (Warning/Critical) cho từng chỉ số.

_Engine: local/qwen3.5:9b_

# Báo cáo Nghiên cứu: Xây dựng Bộ Tham số và Công thức Health Index (HI) cho MBA 110 kV

## 1. Kết luận chính
Không tồn tại một công thức HI "chuẩn chung" duy nhất áp dụng cho tất cả các loại thiết bị; thay vào đó, phương pháp tiếp cận được khuyến nghị là xây dựng **Transformer Assessment Index (TAI)** theo mô hình CIGRE TB 761 [S1][W4], kết hợp với hệ thống chấm điểm dựa trên ma trận rủi ro. Đối với MBA 110 kV, trọng số cao nhất cần tập trung vào **cuộn dây (44%)** và **OLTC (34%)** do đây là nguyên nhân chính gây sự cố dẫn đến loại bỏ thiết bị [S6]. Công thức HI nên được xây dựng dưới dạng tổng hợp có trọng số của các chỉ số chẩn đoán (DGA, nhiệt độ, PD) sau khi đã hiệu chuẩn theo tiêu chuẩn IEC 60599 [S8] và IEEE C57.152/IEEE PC57.170 [W2].

## 2. Phân tích kỹ thuật & Xây dựng công thức

### 2.1. Chỉ số đầu vào bắt buộc (Input Parameters)
Dựa trên phân tích lỗi nguy hiểm nhất, bộ tham số tối thiểu cho MBA 110 kV bao gồm:
*   **DGA (Phân tích khí hòa tan):** Bắt buộc phải có để xác định loại lỗi cơ bản (PD, D1, D2, T1-T3) thông qua tỷ số khí hoặc Tam giác Duval. Các chỉ số cụ thể: $C_2H_2/C_2H_4$, $CH_4/H_2$, $C_2H_4/C__6$ theo IEC 60599 [S8]. Đặc biệt chú ý đến khí CO/CO$_2$ để đánh giá sự tham gia của giấy cách điện [S8].
*   **Nhiệt độ cuộn dây ($\theta_w$):** Cần đo trực tiếp hoặc ước tính chính xác dựa trên mô hình nhiệt (IEC 60076-7) và so sánh với giới hạn lão hóa IEC 60599 để tính toán tuổi thọ còn lại [S2][S4].
*   **Điện trở cách điện ($R_{ins}$) & Tan Delta:** Đánh giá sự suy giảm chất lượng dầu và giấy cách điện tổng thể [W1].
*   **Dữ liệu OLTC:** Rung âm (vibration) và khí DGA riêng biệt cho bộ điều áp thông dầu [S6].

### 2.2. Công thức tính Health Index (TAI)
Theo CIGRE TB 761, HI được xây dựng qua 5 bước: xác định mục đích, liệt kê dạng hỏng, đánh giá từng hạng mục, ma trận chấm điểm và tổng hợp [S1][W4].

Công thức đề xuất cho VTI (dạng TAI):
$$TAI = \sum_{i=1}^{n} (w_i \times S_i)$$

Trong đó:
*   $w_i$: Trọng số của thành phần $i$ (Dựa trên [S6]: Cuộn dây $w_{coil}=0.44$, OLTC $w_{OLTC}=0.34$, Sứ/Làm mát/Các bộ phận khác chia sẻ phần còn lại).
*   $S_i$: Điểm đánh giá của thành phần $i$ (Thang điểm 1–5 hoặc 1–10 tùy chuẩn hóa, dựa trên ma trận rủi ro và kết quả chẩn đoán).

**Quy trình xác định điểm $S_i$ cho từng chỉ số:**
1.  **DGA:** Sử dụng Tam giác Duval 2 hoặc 4/5 [S3][S8].
    *   Nếu rơi vào vùng **C (Carbonization)** hoặc **D1/D2**: Gán điểm thấp nhất (Rủi ro cao).
    *   Nếu là **T1/T2** hoặc khí ở mức bình thường: Gán điểm trung bình.
    *   Ngưỡng cảnh báo (Warning): Khi tỷ số khí vượt ngưỡng IEEE C57.104 hoặc khi tốc độ tăng khí ($\Delta$) vượt giới hạn IEC 60599 [S8].
2.  **Nhiệt độ:** So sánh $\theta_w$ đo được với giá trị thiết kế và tính toán hệ số lão hóa (AF). Nếu AF > 1 trong thời gian dài, giảm điểm HI [S2][S4].
3.  **PD & Rung:** Sử dụng ngưỡng IEEE C57.010 hoặc IEC 60270 để chấm điểm [W1].

### 2.3. Ngưỡng cảnh báo (Thresholds)
*   **Warning:** Khi chỉ số HI giảm xuống dưới mức "Satisfactory" (thường là >70% so với trạng thái mới) hoặc khi phát hiện các khí đặc trưng của lỗi nguy hiểm (như $C_2H_2$ cao theo IEC 60599 [S8]).
*   **Critical:** Khi xác định rõ lỗi D1/D2/C hoặc nhiệt độ vượt quá giới hạn an toàn, yêu cầu kiểm tra ngay lập tức hoặc giảm tải [S1][S8].

## 3. Ý nghĩa cho VTI (Giải pháp & Cạnh tranh tại Việt Nam)
*   **Khả năng cạnh tranh:** VTI có thể phát triển giải pháp "Health Index Engine" minh bạch dựa trên tiêu chuẩn quốc tế (CIGRE/IEEE), khác biệt với các nhà cung cấp chỉ bán phần cứng giám sát. Giải pháp này giúp EVN/NPT ra quyết định thay thế hay sửa chữa dựa trên dữ liệu thực tế thay vì lịch bảo dưỡng cố định [S1][W4].
*   **Tính khả thi tại VN:** Áp dụng ngay cho đội MBA 110 kV đang vận hành. Ưu tiên giám sát OLTC và cuộn dây (chiếm 78% rủi ro) giúp tối ưu ngân sách bảo trì [S6]. Cần tích hợp dữ liệu từ các phòng thí nghiệm đã được công nhận ISO 17025 để đảm bảo độ tin cậy của DGA [S3].
*   **Lợi ích tài chính:** Giúp kéo dài tuổi thọ MBA bằng cách tránh quá tải không cần thiết (dựa trên mô hình nhiệt) và ngăn chặn sự cố lớn tốn kém (thay thế toàn bộ MBA) thông qua phát hiện sớm lỗi cuộn dây/OLTC [S2][W1].

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Trọng số cụ thể cho từng chỉ số:** Tài liệu [S6] đưa ra trọng số cho các *thành phần thiết bị* (Cuộn, OLTC, Sứ) nhưng **CHƯA CÓ NGUỒN** chi tiết về trọng số cụ thể của từng *chỉ số đo lường* (ví dụ: DGA chiếm bao nhiêu % trong tổng HI so với nhiệt độ?).
    *   *Nơi kiểm chứng:* Tra cứu sâu hơn vào **IEEE C57.152-2023** (Guide for Condition Assessment) hoặc **CIGRE TB 761 Annex A** để lấy ma trận chấm điểm chi tiết cho từng chỉ số đầu vào.
*   **Công thức tổng hợp HI:** Không có một công thức toán học cố định duy nhất được quy định trong các tiêu chuẩn trên; mỗi tổ chức phải xây dựng ma trận riêng. Do đó, cần xác nhận lại với EVN/NPT về thang điểm và ngưỡng chấp nhận cụ thể phù hợp với văn hóa quản lý rủi ro nội bộ.
*   **Độ chính xác của cảm biến tích hợp:** Tài liệu [S3] chỉ ra sai số lớn (>50%) ở nồng độ khí thấp (<10 ppm) của các monitor hiện có. Cần kiểm chứng khả năng áp dụng tại các trạm 110 kV của VN (thường có nồng độ khí thấp hơn so với các hệ thống lớn) và yêu cầu nhà cung cấp cam kết độ chính xác theo ISO 17025 [S3].

## Nguồn Internet
- [W1] 🏛 Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W2] 🏛 F24-Tutorial-ConditionAssessment-Abstract.pdf – grouper.ieee.org (Chính thức): https://grouper.ieee.org/groups/transformers/meetings/F2024-StLouis/Documents/F24-Tutorial-ConditionAssessment-Abstract.pdf
- [W3] 🏛 ISO 55000 – committee.iso.org (Chính thức): https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W4] 🏛 Condition assessment of power transformers - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W5] ✅ Review of Transformer Health Index from the Perspective of ... – researchgate.net (Uy tín): https://www.researchgate.net/publication/371043943_Review_of_Transformer_Health_Index_from_the_Perspective_of_Survivability_and_Condition_Assessment

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEEE C57.152/`, `IEEE C57.104`, `IEEE C57.010`, `IEC 60270`, `IEEE C57.152-2023`

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S8] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [W1] Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W2] F24-Tutorial-ConditionAssessment-Abstract.pdf – https://grouper.ieee.org/groups/transformers/meetings/F2024-StLouis/Documents/F24-Tutorial-ConditionAssessment-Abstract.pdf
- [W3] ISO 55000 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- [W4] Condition assessment of power transformers - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W5] Review of Transformer Health Index from the Perspective of ... – https://www.researchgate.net/publication/371043943_Review_of_Transformer_Health_Index_from_the_Perspective_of_Survivability_and_Condition_Assessment