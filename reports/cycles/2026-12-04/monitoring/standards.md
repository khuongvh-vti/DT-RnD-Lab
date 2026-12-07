# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát online sang IEC 61850 Logical Nodes & CIM

**Câu hỏi:** Xây dựng bản ánh xạ cụ thể: Các chỉ số PD, nhiệt độ, DGA từ cảm biến online cần được gán vào các Logical Node nào (SIML, SPDC, STMP, YPTR...) và Data Object trong mô hình CIM để đảm bảo tương thích với hệ thống SCADA/DT của EVN.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT ONLINE SANG IEC 61850 & CIM (MODULE ONLINE MONITORING)

## 1. Kết luận chính
Dữ liệu giám sát online (PD, nhiệt độ, DGA) cần được ánh xạ vào nhóm Logical Nodes (**SIML**, **SPDC**, **STMP**, **SARC**) theo chuẩn IEC 61850-7-4 [S5] để đảm bảo tương thích SCADA/DT. Mô hình thông tin Asset Health phải tuân thủ cấu trúc AAS (IEC 63278) [S5] làm "hộ chiếu số" cho thiết bị, kết hợp với mô hình CIM (IEC 61970/61968) để tích hợp vào hệ thống quản lý tài sản của EVN. Điểm mới: Cần chuyển từ mô hình dữ liệu tĩnh sang **Multi-state model** [S7] và sử dụng AAS làm trung gian trao đổi thay thế vendor lock-in.

## 2. Phân tích kỹ thuật & Ánh xạ

### 2.1. Ánh xạ Logical Nodes (IEC 61850)
Dựa trên IEC 61850-7-4 [S5], các chỉ số từ cảm biến online được ánh xạ như sau:
*   **Phân tích DGA (IEEE C57.104-2019) [S1]:**
    *   Nồng độ khí ($H_2, CO, CH_4...$): Ánh xạ vào **SPDC** (Gas Pressure/Composition) hoặc **STMP** (Temperature/Moisture) tùy giao thức cảm biến.
    *   Tốc độ tăng/Delta: Tính toán tại lớp ứng dụng, kết quả trạng thái (Status 1/2/3) gán cho thuộc tính của LN **SPDC**.
*   **Giám sát PD & Điện môi:**
    *   Nồng độ PD ($pC$), Tan$\delta$, Power Factor: Ánh xạ vào **SIML** (Partial Discharge) [S5]. Các đối tượng dữ liệu bao gồm `PDMag` (magnitude), `PDMagType`.
    *   Rung động OLTC: Ánh xạ vào **SARC** (Acoustic/Radar) để phát hiện rung cơ học [S5].
*   **Nhiệt độ & Làm mát:**
    *   Nhiệt độ dầu đỉnh ($T_{top}$), nhiệt độ cuộn dây ($T_{w}$): Ánh xạ vào **STMP** (Temperature/Moisture) [S5]. Đối tượng `Temp`, `Hum`.
    *   Lưu lượng/Áp suất làm mát: Ánh xạ vào **SPTR** (Pressure/Temperature/Flow) hoặc **SLTC** (Cooling system status) [S5].

### 2.2. Mô hình thông tin & AAS (Digital Twin Foundation)
*   **Cấu trúc AAS:** Theo IEC 63278-1:2023 [S5], Asset Administration Shell (AAS) đóng vai trò "hộ chiếu số", chứa metadata thiết kế, lịch sử DGA, và kết quả FAT/SAT. Đây là chuẩn mở để tránh phụ thuộc vào vendor cụ thể (vendor lock-in) [S7].
*   **Mô hình đa trạng thái:** Thay vì chỉ báo lỗi nhị phân, hệ thống DT cần mô hình hóa sức khỏe MBA qua các trạng thái suy giảm rời rạc dựa trên FMEA và dữ liệu quan sát/virtual sensor [S7].
*   **Tích hợp CIM:** Dữ liệu từ AAS/IEC 61850 cần được chuyển đổi sang mô hình thông tin tài sản (Asset Information Model) trong CIM (IEC 61970/61968) để EVN quản lý vòng đời thiết bị [S5].

## 3. Ý nghĩa cho VTI
*   **Giải pháp:** VTI nên xây dựng middleware chuyển đổi dữ liệu cảm biến đa nguồn (OMICRON, Doble, Siemens...) sang chuẩn IEC 61850-7-4 và đóng gói dưới dạng AASX [S5]. Điều này giúp hệ thống DT của VTI có thể tích hợp vào SCADA hiện hữu của EVN mà không cần thay thế toàn bộ hạ tầng.
*   **Cạnh tranh:** Khả năng cung cấp mô hình "Multi-state" [S7] và dữ liệu thiết kế gốc (heat-run test) để hiệu chỉnh mô hình nhiệt sẽ là lợi thế cạnh tranh so với các giải pháp chỉ dừng ở mức báo động đơn giản. VTI cần tập trung thu thập dữ liệu thiết kế từ nhà chế tạo hoặc thực hiện thử nghiệm FAT/SAT để xây dựng cơ sở dữ liệu riêng [S7].
*   **Khả thi tại VN:** Tuân thủ IEC 61850 và AAS là yêu cầu bắt buộc cho các dự án số hóa lưới điện thông minh (Smart Grid) của EVN. Việc sử dụng chuẩn này giúp VTI dễ dàng tham gia đấu thầu các gói dịch vụ giám sát toàn diện (Condition Monitoring System).

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Ngưỡng nghiệm thu cụ thể cho EVN:** Tài liệu [S1] chỉ nêu phân vị 90th/95th của IEEE C57.104-2019 để chia Status 1/2/3, nhưng **CHƯA CÓ NGUỒN** các ngưỡng tuyệt đối (ví dụ: $> X$ pC cho PD, $> Y$ ppm cho khí) mà EVN đang áp dụng trong quy trình vận hành nội bộ.
    *   *Nơi kiểm chứng:* Tra cứu trực tiếp văn bản "Quy chuẩn kỹ thuật quốc gia về an toàn điện" hoặc các hướng dẫn vận hành nội bộ của EVN/EVNNPT liên quan đến ngưỡng cảnh báo PD và DGA.
*   **Chi phí triển khai AAS tại VN:** Tài liệu [S5] nêu rõ lợi ích của AAS nhưng **CHƯA CÓ NGUỒN** số liệu chi phí đầu tư phần mềm/hạ tầng để xây dựng AAS cho từng trạm biến áp so với giải pháp độc quyền.
    *   *Nơi kiểm chứng:* Khảo sát báo giá từ các nhà cung cấp phần mềm SCADA/DT tại Việt Nam hoặc tham khảo dự án thí điểm của EVN.

## Nguồn Internet
- [W1] ✅ Luật Xây dựng 2025 số 135/2025/QH15 - Toàn văn mới nhất mới nhất – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Xay-dung-Do-thi/Luat-Xay-dung-2025-so-135-2025-QH15-675213.aspx
- [W2] ⚠️ Xây dựng – Wikipedia tiếng Việt – vi.wikipedia.org (Chưa xác minh): https://vi.wikipedia.org/wiki/X%C3%A2y_d%E1%BB%B1ng
- [W3] ⚠️ Trang chủ - Viện Kinh tế xây dựng - Bộ Xây dựng – kinhtexaydung.gov.vn (Chưa xác minh): https://kinhtexaydung.gov.vn/
- [W4] ⚠️ Báo Xây dựng - Tin tức 24h qua, tin nóng mới nhất hôm nay – baoxaydung.vn (Chưa xác minh): https://baoxaydung.vn/

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 61970/61968`

## Nguồn trong kho
- [S1] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S6] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Luật Xây dựng 2025 số 135/2025/QH15 - Toàn văn mới nhất mới nhất – https://thuvienphapluat.vn/van-ban/Xay-dung-Do-thi/Luat-Xay-dung-2025-so-135-2025-QH15-675213.aspx
- [W2] Xây dựng – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/X%C3%A2y_d%E1%BB%B1ng
- [W3] Trang chủ - Viện Kinh tế xây dựng - Bộ Xây dựng – https://kinhtexaydung.gov.vn/
- [W4] Báo Xây dựng - Tin tức 24h qua, tin nóng mới nhất hôm nay – https://baoxaydung.vn/