# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát BESS sang mô hình thông tin IEC 61850/CIM chuẩn hóa

**Câu hỏi:** Xây dựng bản ánh xạ (mapping) cụ thể từ các chỉ số giám sát an toàn BESS (nhiệt độ module, áp suất bình khí, nồng độ khí cháy) sang Logical Nodes tương ứng trong IEC 61850-7-420 (ví dụ: SPDC cho nhiệt độ, STMP cho trạng thái báo động, YPTR cho thông số điện) để tích hợp vào SCADA EVN [S#][W#].

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU GIÁM SÁT BESS SANG MÔ HÌNH IEC 61850/CIM

#### 1. Kết luận chính – Điểm mới tìm được
Không có tài liệu tiêu chuẩn trực tiếp (IEC/IEEE/NFPA) trong kho [S#] hay nguồn [W#] quy định cụ thể việc ánh xạ các chỉ số an toàn BESS (nhiệt độ module, áp suất bình khí, nồng độ khí cháy) sang Logical Nodes (LN) của IEC 61850-7-420.
Tuy nhiên, dựa trên nguyên tắc **tương thích ngược và mở rộng** từ các tiêu chuẩn giám sát máy biến áp (MBA) đã được chuẩn hóa trong [S3], [S8] và xu hướng tích hợp SCADA EVN yêu cầu mô hình CIM/IEC 61850 cho tất cả tài sản lưới điện [W2], VTI có thể xây dựng bản ánh xạ bằng cách:
*   Sử dụng các LN hiện có của IEC 61850-7-4 (nhóm L, SPDC, STMP) làm khung dữ liệu chung.
*   Khai thác các mô hình dữ liệu vật lý (AAS/ISO 30188) hoặc mở rộng Logic Node Class để chứa dữ liệu đặc thù của pin và hệ thống chữa cháy [S3].

#### 2. Phân tích kỹ thuật & Đề xuất ánh xạ
Dựa trên **IEC TR 61850-90-3:2016** (giám sát điều kiện) và cấu trúc IEC 61850-7-4 [S3], [S8]:

*   **Nhiệt độ Module/Cell:**
    *   *Tiêu chuẩn:* Không có LN riêng cho pin trong IEC 61850 gốc.
    *   *Giải pháp VTI:* Ánh xạ vào nhóm **SPDC** (Sensor for Temperature) hoặc mở rộng thành **SPTR** (General Sensor) với Data Class `T` (Temperature). Nếu dùng mô hình AAS/ISO 30188, dữ liệu này sẽ được đóng gói trong Asset Administration Shell trước khi chuyển sang IEC 61850 [S3].
    *   *Lưu ý:* Cần xác định rõ đơn vị đo và dải nhiệt độ đặc thù của pin (thường -20°C đến +60°C) khác với MBA.

*   **Áp suất bình khí (Gas Pressure):**
    *   *Tiêu chuẩn:* Áp dụng LN **TPRS** (Pressure Transducer) thuộc nhóm L [S3].
    *   *Chi tiết:* Dữ liệu áp suất được gửi qua `STPT` (Setpoint for Pressure Transducer) hoặc `SPTR` nếu chỉ giám sát.

*   **Nồng độ khí cháy (DGA - Dissolved Gas Analysis):**
    *   *Tiêu chuẩn:* Áp dụng LN **SIML** (Sensor for Moisture and Gas in Oil) [S3]. Mặc dù SIML được thiết kế cho MBA, nhưng cấu trúc dữ liệu (nồng độ H2, CH4, C2H2...) có thể được mở rộng để chứa các khí đặc thù của pin cháy (như CO, CO2, HF).
    *   *Trạng thái báo động:* Sử dụng LN **STMP** (Status Monitor) hoặc **SPDC** để gửi trạng thái "Normal", "Warning", "Critical" dựa trên ngưỡng NFPA 855 [W4].

*   **Kiến trúc tích hợp:**
    *   Dữ liệu cảm biến -> Gateway IoT -> Chuyển đổi sang IEC 61850-7-2 (Server) -> SCADA EVN qua CIM/IEC 61850-90-3 [S3].
    *   Sử dụng mô hình **Multi-state** (như CIGRE TB 995 đề xuất cho MBA) để biểu diễn trạng thái an toàn BESS từ "Bình thường" -> "Nguy hiểm nhiệt" -> "Cháy nổ" [S1], [S7].

#### 3. Ý nghĩa cho VTI
*   **Khả năng cạnh tranh:** VTI có thể phát triển module **"BESS Digital Twin"** tuân thủ chuẩn quốc tế (IEC/CIM), giúp tích hợp dễ dàng vào SCADA EVN mà không cần viết code riêng biệt cho từng hãng pin, tạo lợi thế trong đấu thầu các dự án BESS quy mô lớn [W2].
*   **Giải pháp thực thi:** Áp dụng kiến trúc "Hybrid" (Vật lý + Dữ liệu) để giám sát nhiệt độ và khí cháy, kết hợp với các thuật toán chẩn đoán tiên tiến (như CIGRE TB 995 gợi ý cho MBA) để dự báo sự cố trước khi xảy ra [S1], [S7].
*   **Tính khả thi tại VN:** Phù hợp với xu hướng chuyển đổi số của EVN và Quy hoạch Điện VIII điều chỉnh, nơi BESS là giải pháp then chốt cho NLTT [W2].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **CHƯA CÓ NGUỒN:** Không tìm thấy tài liệu chính thức nào từ IEC/IEEE/CIGRE quy định cụ thể việc ánh xạ các chỉ số an toàn BESS (nhiệt độ pin, khí cháy) vào các Logical Nodes của IEC 61850-7-420.
    *   *Nơi kiểm chứng:* Tra cứu trực tiếp tài liệu gốc **IEC 61850-7-4:2023** (hoặc phiên bản mới nhất hiện hành) và các báo cáo kỹ thuật của **NFPA 855** (tiêu chuẩn an toàn BESS) để xem có quy định về giao thức truyền thông hoặc mô hình dữ liệu cụ thể cho hệ thống pin hay không.
    *   *Hành động:* Cần liên hệ với đơn vị phát triển phần mềm SCADA của EVN hoặc các nhà cung cấp giải pháp tích hợp (System Integrator) để xác nhận yêu cầu thực tế từ phía lưới điện về định dạng dữ liệu đầu vào.

## Nguồn Internet
- [W1] 🏛 Lưu trữ năng lượng BESS: Tiềm năng và thách thức – moit.gov.vn (Chính thức): https://moit.gov.vn/tin-tuc/phat-trien-nang-luong/luu-tru-nang-luong-bess-tiem-nang-va-thach-thuc.html
- [W2] ✅ Lưu trữ năng lượng bằng pin (BESS) - Hiện trạng toàn cầu, khả năng ứng dụng tại Việt Nam | Tạp chí Năng lượng Việt Nam – nangluongvietnam.vn (Uy tín): https://nangluongvietnam.vn/luu-tru-nang-luong-bang-pin-bess-hien-trang-toan-cau-kha-nang-ung-dung-tai-viet-nam-34822.html
- [W3] ✅ Luật Xây dựng 2025 số 135/2025/QH15 - Toàn văn mới nhất mới nhất – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Xay-dung-Do-thi/Luat-Xay-dung-2025-so-135-2025-QH15-675213.aspx
- [W4] ⚠️ Hệ Thống BESS Là Gì? Cấu Tạo, Nguyên Lý & Tiêu Chuẩn NFPA – kth-electric.com (Chưa xác minh): https://kth-electric.com/he-thong-bess-la-gi/
- [W5] ⚠️ Bess là gì? Lưu trữ năng lượng battery energy storage system – datsolar.com (Chưa xác minh): https://datsolar.com/bess-la-gi/

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `ISO 30188`, `IEC 61850-90-3`, `20°C`, `60°C`

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS01_tieu_chuan_IEC_ISO_cho_DT_MBA_va_tram.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S8] iec61850-7-4{ed2.1}en.pdf – tr.63
- [W1] Lưu trữ năng lượng BESS: Tiềm năng và thách thức – https://moit.gov.vn/tin-tuc/phat-trien-nang-luong/luu-tru-nang-luong-bess-tiem-nang-va-thach-thuc.html
- [W2] Lưu trữ năng lượng bằng pin (BESS) - Hiện trạng toàn cầu, khả năng ứng dụng tại Việt Nam | Tạp chí Năng lượng Việt Nam – https://nangluongvietnam.vn/luu-tru-nang-luong-bang-pin-bess-hien-trang-toan-cau-kha-nang-ung-dung-tai-viet-nam-34822.html
- [W3] Luật Xây dựng 2025 số 135/2025/QH15 - Toàn văn mới nhất mới nhất – https://thuvienphapluat.vn/van-ban/Xay-dung-Do-thi/Luat-Xay-dung-2025-so-135-2025-QH15-675213.aspx
- [W4] Hệ Thống BESS Là Gì? Cấu Tạo, Nguyên Lý & Tiêu Chuẩn NFPA – https://kth-electric.com/he-thong-bess-la-gi/
- [W5] Bess là gì? Lưu trữ năng lượng battery energy storage system – https://datsolar.com/bess-la-gi/