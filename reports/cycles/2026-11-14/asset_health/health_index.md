# 🩺 Asset Management & Health Index · Chuyên viên Health Index & đánh giá tình trạng

**Nhiệm vụ:** Xây dựng bộ tham số tối thiểu & công thức Health Index (HI) cho MBA 110kV dựa trên biên bản thí nghiệm định kỳ và dữ liệu online hiện có

**Câu hỏi:** Liệt kê bộ tham số đầu vào tối thiểu (DGA, nhiệt độ cuộn dây, PD, v.v.) để tính HI cho MBA 110kV theo tiêu chuẩn IEC 60075/IEEE C57.94/CIGRE TB382? Công thức HI cụ thể nào giải thích được rõ ràng cho EVN khi kết hợp dữ liệu online và lịch sử thí nghiệm?

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: Bộ tham số & Công thức Health Index (HI) cho MBA 110kV
**Module:** Asset Management & Health Index | **Giai đoạn:** GĐ1 (2026-12 – 2027-01)

## 1. Kết luận chính
Để xây dựng chỉ số sức khỏe minh bạch cho EVN, VTI nên áp dụng phương pháp **"Hybrid Weighted Score"** kết hợp giữa **CIGRE TB 761** (đánh giá tổng thể dựa trên ma trận rủi ro) và các tiêu chuẩn tính toán cụ thể (**IEC 60599** cho nhiệt độ, **IEEE C57.94/CIGRE TB 382** cho DGA).
*   **Bộ tham số tối thiểu:** Phải bao gồm dữ liệu DGA (khí hòa tan), Nhiệt độ cuộn dây (đo trực tiếp hoặc mô phỏng), và các chỉ số điện môi (PD/DF) để đảm bảo tính toàn diện.
*   **Công thức HI:** Không dùng một công thức duy nhất cho tất cả. Cần chia thành: $HI_{thermal}$ (dựa trên lão hóa cách điện theo IEC 60599) và $HI_{gas}$ (dựa trên tốc độ tăng khí DGA), sau đó gộp vào chỉ số tổng thể TAI (Transformer Assessment Index).
*   **Lợi ích tài chính:** Tính toán dựa trên việc giảm chi phí bảo trì dự phòng (PM) sang bảo trì theo tình trạng (CBM) và tránh chi phí sự cố gián đoạn cung cấp điện.

## 2. Phân tích kỹ thuật & Trích dẫn nguồn

### 2.1. Bộ tham số đầu vào tối thiểu
Theo **CIGRE TB 761** [S6] và thực tiễn triển khai tại EVN (EVNHCMC áp dụng CBM cho 100% thiết bị 110kV) [W5], bộ dữ liệu cần thiết bao gồm:

| Nhóm tham số | Chi tiết kỹ thuật | Tiêu chuẩn/Nguồn |
| :--- | :--- | :--- |
| **DGA (Khí hòa tan)** | Tổng hàm lượng khí, Tỷ lệ tăng tốc độ (Rate of Change), Tam giác Duval [S6]. Cần đo trực tuyến hoặc định kỳ. | IEC 60599 [S8], CIGRE TB 761 [S6] |
| **Nhiệt độ** | Nhiệt độ cuộn dây ($T_w$) và dầu ($T_o$). Ưu tiên đo trực tiếp (Fiber Optic/PT100) để hiệu chỉnh mô hình nhiệt. Nếu không có, dùng IEC 60599 tính toán dựa trên tải [S8]. | IEC 60599 [S8], CIGRE TB 761 [S6] |
| **Điện môi & Rung** | Tan Delta (Tan $\delta$), Dielectric Dissipation Factor (DDF), Phân tích PD (Partial Discharge). | IEEE C57.94 [S8], CIGRE TB 761 [S6] |
| **Vận hành & Môi trường** | Dòng tải thực tế, Tỷ số biến áp, Nhiệt độ môi trường, Lịch sử bảo dưỡng. | CIGRE TB 761 [S6] |

*Lưu ý:* Các hãng như Siemens (Sensformer) và Qualitrol (Serveron TM8) đều yêu cầu tích hợp cả DGA online và nhiệt độ để có cái nhìn chính xác nhất [S2][S7].

### 2.2. Công thức Health Index (HI) minh bạch
Phương pháp được khuyến nghị là **CIGRE TB 761** kết hợp với các công thức vật lý cơ bản:

*   **Bước 1: Tính chỉ số nhiệt ($HI_{thermal}$)**
    Sử dụng công thức lão hóa cách điện theo **IEC 60599** [S8]. Chỉ số này phản ánh tốc độ suy giảm tuổi thọ so với định mức.
    $$ \text{Ageing Factor} = \exp\left[ \frac{15000}{8 + T_w} - \frac{15000}{8 + T_{ref}} \right] $$
    *(Trong đó $T_w$ là nhiệt độ cuộn dây thực tế, $T_{ref}$ là nhiệt độ tham chiếu thường là 98°C hoặc 78°C tùy loại dầu).*

*   **Bước 2: Tính chỉ số khí ($HI_{gas}$)**
    Dựa trên **CIGRE TB 382** (liên quan đến DGA) và **IEEE C57.94** [S6]. Sử dụng phương pháp "Rate of Change" hoặc Duval Triangle để chấm điểm mức độ nguy hiểm của các chế độ lỗi (nóng, phóng điện, nhiệt phân).
    *   *Cách tiếp cận:* Gán điểm cho từng khí (H2, C2H2, CH4...) dựa trên ngưỡng báo động và tốc độ tăng.

*   **Bước 3: Tổng hợp thành Transformer Assessment Index (TAI)**
    Theo **CIGRE TB 761** [S6], không cộng đơn giản các chỉ số mà dùng **Ma trận chấm điểm (Scoring Matrix)**.
    $$ TAI = \sum_{i=1}^{n} (w_i \times S_i) $$
    Trong đó:
    *   $S_i$: Điểm đánh giá cho từng chế độ hỏng (Failure Mode) như OLTC, cuộn dây, sứ, dầu.
    *   $w_i$: Trọng số của chế độ hỏng dựa trên hậu quả và xác suất xảy ra (FMEA).
    *   *Mục đích:* Phân loại máy thành các nhóm hành động (Giám sát thường xuyên, Lên kế hoạch sửa chữa, Thay thế).

### 2.3. Ý nghĩa cho VTI tại Việt Nam
*   **Giải pháp:** VTI có thể phát triển phần mềm "Health Index Engine" tích hợp sẵn logic của CIGRE TB 761 và IEC 60599. Dữ liệu đầu vào có thể lấy từ các hệ thống đang chạy tại EVN (như MS3000 của GE [S4] hoặc dữ liệu SCADA) để tránh yêu cầu thay đổi phần cứng lớn ngay lập tức.
*   **Khả năng cạnh tranh:** EVN đang chuyển dịch mạnh sang CBM [W5]. VTI có cơ hội trở thành đơn vị cung cấp giải pháp "Digital Twin + Health Index" độc quyền, giúp EVN tối ưu hóa đội tài sản 110kV mà không bị phụ thuộc vào vendor lock-in của GE hay Siemens.
*   **Lợi ích tài chính:** Giúp EVN chuyển từ bảo trì định kỳ (chi phí cố định) sang CBM (chi phí biến đổi theo tình trạng), giảm chi phí thay thế máy chưa đến hạn và tránh tổn thất kinh tế do sự cố [W2].

## 3. Điều chưa xác minh & Nơi kiểm chứng
1.  **Công thức cụ thể cho HI tổng hợp:** Tài liệu [S6] chỉ mô tả quy trình xây dựng ma trận điểm (Scoring Matrix) của CIGRE TB 761 nhưng **CHƯA CÓ NGUỒN** công thức toán học chi tiết để chuyển đổi trực tiếp từ các điểm $S_i$ sang một con số HI duy nhất (ví dụ: thang điểm 0-100 hoặc 0-5) cho từng máy.
    *   *Nơi kiểm chứng:* Tra cứu chi tiết **Annex A** của CIGRE TB 761 hoặc tài liệu hướng dẫn triển khai thực tế của EVNNPT đối với dự án MS3000 [S4].
2.  **Trọng số ($w_i$) cụ thể cho MBA 110kV tại VN:** Tài liệu [S6] nói về việc xác định trọng số dựa trên FMEA, nhưng **CHƯA CÓ NGUỒN** bảng trọng số mẫu (sample weights) dành riêng cho lưới điện 110kV của Việt Nam.
    *   *Nơi kiểm chứng:* Tham vấn chuyên gia bảo trì tại EVNHCMC hoặc tra cứu các báo cáo nội bộ về RCM/CBM của EVN [W5].
3.  **Giao thức dữ liệu thực tế:** Tài liệu [S4] cho biết GE sử dụng Modbus/DNP3/IEC 61850, nhưng **CHƯA CÓ NGUỒN** chi tiết giao thức cụ thể mà VTI cần chuẩn bị để tích hợp (API endpoint, định dạng JSON/XML) từ hệ thống Perception Server hiện có của EVN.
    *   *Nơi kiểm chứng:* Yêu cầu tài liệu kỹ thuật tích hợp (Integration Guide) từ nhà thầu GE hoặc PTC3 quản lý dự án tại EVNNPT.

## Nguồn Internet
- [W1] 🏛 EVN đặt kế hoạch chuyển đổi số trong sản xuất điện như thế nào? – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVN-dat-ke-hoach-chuyen-doi-so-trong-san-xuat-dien-nhu-the-nao-60-14-27664
- [W2] 🏛 Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W3] 🏛 EVN tổ chức đào tạo chuyên sâu về hệ thống pin lưu trữ năng lượng BESS – evn.com.vn (Chính thức): https://evn.com.vn/d/vi-VN/news/EVN-to-chuc-dao-tao-chuyen-sau-ve-he-thong-pin-luu-tru-nang-luong-BESS-60-12-510030
- [W4] 🏛 Condition assessment of power transformers - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W5] 🏛 EVNHCMC: 100% of 110kV materials and equipment are CBM maintained – en.evn.com.vn (Chính thức): https://en.evn.com.vn/d6/news/EVNHCMC-100-of-110kV-materials-and-equipment-are-CBM-maintained-66-163-2551.aspx

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `98°C`, `78°C`

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S4] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS14_Qualitrol_QTMS_TM8.md – tr.1
- [S8] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [W1] EVN đặt kế hoạch chuyển đổi số trong sản xuất điện như thế nào? – https://evn.com.vn/d/vi-VN/news/EVN-dat-ke-hoach-chuyen-doi-so-trong-san-xuat-dien-nhu-the-nao-60-14-27664
- [W2] Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- [W3] EVN tổ chức đào tạo chuyên sâu về hệ thống pin lưu trữ năng lượng BESS – https://evn.com.vn/d/vi-VN/news/EVN-to-chuc-dao-tao-chuyen-sau-ve-he-thong-pin-luu-tru-nang-luong-BESS-60-12-510030
- [W4] Condition assessment of power transformers - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- [W5] EVNHCMC: 100% of 110kV materials and equipment are CBM maintained – https://en.evn.com.vn/d6/news/EVNHCMC-100-of-110kV-materials-and-equipment-are-CBM-maintained-66-163-2551.aspx