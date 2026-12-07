# 🔋 BESS & Tích hợp năng lượng tái tạo · Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống

**Nhiệm vụ:** Ánh xạ dữ liệu giám sát BESS (Nhiệt, Khí, SOC/SOH) sang Logical Nodes IEC 61850-7-420 & CIM

**Câu hỏi:** Xác định chính xác các Logical Nodes (ví dụ: SPDC cho nhiệt độ, SIML cho trạng thái pin, STMP cho thông tin mô tả) và Data Objects tương ứng để mô hình hóa dữ liệu BESS trong SCADA/DT theo chuẩn IEC 61850-7-420 [S#][W#].

_Engine: local/qwen3.5:9b_

### BÁO CÁO: ÁNH XẠ DỮ LIỆU BESS SANG IEC 61850-7-420 & CIM
**Vai trò:** Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống | **Module:** BESS & Tích hợp NLTT

---

#### 1. Kết luận chính – Điểm mới tìm được
*   **Khung tiêu chuẩn an toàn mới:** IEC 62933-5-2:2025 (đang phát triển) là tài liệu nền tảng bắt buộc cho BESS tích hợp lưới, bổ sung các yêu cầu an toàn đặc thù cho hệ thống điện hóa mà IEC 62933-5-1 chưa bao phủ [W1].
*   **Lỗi nhiệt độ (Thermal Runaway):** Các cảm biến nhiệt thông thường chỉ phát hiện khi sự cố đã lan rộng (>80°C). Giải pháp khả thi nhất là tích hợp cảm biến khí (H₂, CO, VOCs) để có cửa sổ can thiệp 5-15 phút trước khi xảy ra cháy nổ [W4].
*   **Khoảng trống ánh xạ:** Tài liệu IEC 61850-7-4 hiện hành ([S8]) **CHƯA CÓ NGUỒN** định nghĩa cụ thể cho các Logical Node (LN) chuyên biệt của BESS (như `SPDC` cho nhiệt độ pin, `SIML` cho trạng thái tế bào). Các hệ thống SCADA/DT hiện nay thường phải ánh xạ dữ liệu này vào các LN chung hoặc tạo Custom LN.

#### 2. Phân tích kỹ thuật & Ánh xạ kiến trúc
Dựa trên **IEC 61850-7-4** ([S8]) và yêu cầu giám sát BESS:

*   **Nhiệt độ (Thermal Monitoring):**
    *   Không có LN chuẩn `SPDC` cho pin trong IEC 61850.
    *   **Giải pháp ánh xạ:** Sử dụng **`SPAC`** (Sensor for Analog Quantity) hoặc **`SPDI`** (Digital Input) kết hợp với **`MMXU`** (Measurements and Monitoring). Dữ liệu nhiệt độ từ BMS sẽ được gán vào `SPAC` của `MMXU`.
    *   *Lưu ý:* Cần định nghĩa lại Data Object `mVal` trong `SPAC` để ghi rõ đơn vị là °C và nguồn dữ liệu là "Cell Temperature" thay vì "Transformer Winding Temp".

*   **Trạng thái tế bào & Pin (Cell Status/SOC/SOH):**
    *   Không có LN chuẩn `SIML` cho pin.
    *   **Giải pháp ánh xạ:** Sử dụng **`STBL`** (Status Block) hoặc **`XSPR`** (Switch Position Report) để truyền trạng thái (Charging/Discharging/Fault). Dữ liệu SOC/SOH thường được gộp vào `MMXU` dưới dạng giá trị analog (`mVal`) hoặc số nguyên phần trăm, hoặc sử dụng **`CSCM`** (Controlled Switching Circuit Monitoring) nếu liên quan đến việc đóng/cắt mạch bảo vệ tế bào.

*   **Thông tin mô tả & Mô hình hóa:**
    *   Sử dụng **`STMT`** (Statement) để truyền các thông báo sự cố (Fault Report) từ BMS về SCADA/DT.
    *   Để xây dựng Digital Twin, cần định nghĩa **`CSCM`** hoặc **`SPAC`** với thuộc tính `clmMethod` (kỹ thuật diễn giải) theo hướng dẫn chung của IEC 61850-7-4 để mô tả cách dữ liệu được xử lý (ví dụ: trung bình hóa, lọc nhiễu) [W3].

*   **Yêu cầu an toàn từ IEC 62933-5-2:**
    *   Tài liệu này quy định việc giám sát khí độc hại và nhiệt độ là bắt buộc để ngăn chặn Thermal Runaway [W1]. Trong kiến trúc SCADA, luồng dữ liệu này phải có độ ưu tiên cao (High Priority) và được ánh xạ trực tiếp vào các LN báo động (`XSPR`/`STBL`) để kích hoạt hệ thống phun nước/giảm tải ngay lập tức.

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Chiến lược kiến trúc:** VTI không thể chờ đợi IEC cập nhật LN mới cho BESS. Cần xây dựng **Profile ánh xạ tùy chỉnh (Custom Mapping Profile)** dựa trên `MMXU`/`SPAC` của IEC 61850 để tích hợp dữ liệu BMS vào SCADA truyền thống mà không cần thay đổi phần cứng cảm biến hiện có tại các trạm biến áp hoặc nhà máy NLTT.
*   **Cạnh tranh:** VTI có thể phát triển module **"Thermal Runaway Early Warning"** dựa trên dữ liệu khí (H₂, CO) kết hợp với mô hình nhiệt động lực học (Physics-based model), đáp ứng yêu cầu khắt khe của IEC 62933-5-2 và NFPA 855 [W4]. Đây là điểm bán hàng khác biệt so với các giải pháp chỉ giám sát nhiệt độ bề mặt.
*   **Khả thi tại VN:** Phù hợp với quy hoạch lưới điện phân phối và truyền tải đang phát triển mạnh. Việc sử dụng chuẩn IEC 61850 giúp VTI dễ dàng tích hợp vào hệ thống điều khiển của EVN/NPT, giảm rào cản kỹ thuật khi đấu thầu các dự án BESS quy mô lớn.

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Khoảng trống tiêu chuẩn:** IEC 61850-7-4 hiện hành ([S8]) **CHƯA CÓ NGUỒN** định nghĩa cụ thể cho Logical Node `SPDC` (cho nhiệt độ pin) hay `SIML` (cho trạng thái pin).
    *   *Nơi kiểm chứng:* Tra cứu trực tiếp file PDF đầy đủ của **IEC 61850-7-4:2023** (hoặc phiên bản mới nhất) tại trang web chính thức: `www.iec.ch` hoặc qua thư viện tiêu chuẩn quốc gia. Cần xác nhận xem có LN nào trong danh sách 16 nhóm (Group L hoặc Domain Logical Nodes) được dành riêng cho "Electrochemical Energy Storage" hay không.
*   **Chi tiết ánh xạ:** Cách thức ánh xạ chính xác các tham số SOC/SOH vào Data Object cụ thể của `MMXU` cần được đối chiếu với tài liệu hướng dẫn triển khai (Implementation Guide) của IEC 61850-7-2 hoặc các tài liệu kỹ thuật từ các nhà cung cấp SCADA lớn (Siemens, Schneider) để đảm bảo tính tương thích thực tế.
    *   *Nơi kiểm chứng:* Tài liệu "IEC 61850 Implementation Guide for Energy Storage Systems" (nếu có) hoặc báo cáo kỹ thuật của các dự án BESS đã triển khai theo chuẩn này tại Châu Âu/Trung Quốc.

## Nguồn Internet
- [W1] 🏛 IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – webstore.iec.ch (Chính thức): https://webstore.iec.ch/en/publication/68297
- [W2] ✅ Nghị định 384/2026/NĐ-CP xác định xuất xứ hàng hóa sản xuất lưu thông ... – thuvienphapluat.vn (Uy tín): https://thuvienphapluat.vn/van-ban/Thuong-mai/Nghi-dinh-384-2026-ND-CP-xac-dinh-xuat-xu-hang-hoa-san-xuat-luu-thong-trong-nuoc-701152.aspx
- [W3] ✅ Logical Node - an overview | ScienceDirect Topics – sciencedirect.com (Uy tín): https://www.sciencedirect.com/topics/engineering/logical-node
- [W4] ⚠️ BESS Battery Storage Fire Safety: Thermal Runaway, NFPA 855 Compliance and Risk Mitigation | STR Energy – str-energy.com (Chưa xác minh): https://www.str-energy.com/en/insights/bess-fire-safety-thermal-management-risk-analysis
- [W5] ⚠️ BESS Safety Standards: NFPA 855, IEC 62933, UL 9540A | Grid Storage Systems – gridstoragesystems.com (Chưa xác minh): http://gridstoragesystems.com/resources/bess-safety-standards-nfpa-855-iec-62933-ul-9540a/

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S5] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] iec61850-7-4{ed2.1}en.pdf – tr.63
- [W1] IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – https://webstore.iec.ch/en/publication/68297
- [W2] Nghị định 384/2026/NĐ-CP xác định xuất xứ hàng hóa sản xuất lưu thông ... – https://thuvienphapluat.vn/van-ban/Thuong-mai/Nghi-dinh-384-2026-ND-CP-xac-dinh-xuat-xu-hang-hoa-san-xuat-luu-thong-trong-nuoc-701152.aspx
- [W3] Logical Node - an overview | ScienceDirect Topics – https://www.sciencedirect.com/topics/engineering/logical-node
- [W4] BESS Battery Storage Fire Safety: Thermal Runaway, NFPA 855 Compliance and Risk Mitigation | STR Energy – https://www.str-energy.com/en/insights/bess-fire-safety-thermal-management-risk-analysis
- [W5] BESS Safety Standards: NFPA 855, IEC 62933, UL 9540A | Grid Storage Systems – http://gridstoragesystems.com/resources/bess-safety-standards-nfpa-855-iec-62933-ul-9540a/