# 📊 Thị trường, Đấu thầu & Cơ hội VTI · Chuyên viên Thị trường, Chính sách & Triển khai VN

**Nhiệm vụ:** Xác định đơn vị khách hàng tiềm năng cho Pilot Transformer DT Q1/2027

**Câu hỏi:** Đề xuất danh sách 3-5 đơn vị (EVN, NPT, TCT ĐL hoặc KCN) có quy hoạch đầu tư trạm biến áp mới/nâng cấp trong Q1/2027 và điều kiện nghiệm thu cụ thể cho giải pháp Transformer Digital Twin.

_Engine: local/qwen3.5:9b_

# BÁO CÁO: XÁC ĐỊNH KHÁCH HÀNG TIỀM NĂNG PILOT TRANSFORMER DT – Q1/2027

## 1. Kết luận chính (New Findings)
*   **Khách hàng mục tiêu ưu tiên:** **EVNNPT** (cấp 500 kV: Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa) và các **TCT Điện lực khu vực có quy hoạch trạm mới/nâng cấp 110–220 kV**.
*   **Cơ hội thị trường:** Không còn là "đầu từ con" (thay thiết bị), mà là **"Lớp tích hợp phần mềm DT độc lập"** trên hạ tầng giám sát đã có sẵn của đối thủ (GE MS3000, Kelman DGA900) hoặc trạm mới chưa có hệ thống SCADA chuyên biệt.
*   **Yếu tố pháp lý then chốt:** Giải pháp xử lý dữ liệu tại Việt Nam (**On-premise/Local Cloud**) là bắt buộc để tuân thủ Luật An ninh dữ liệu (dự kiến 12/2027) và quy định về dữ liệu quan trọng [S1].

## 2. Phân tích kỹ thuật & Cơ sở dữ liệu
*   **Đối thủ hiện hữu:** GE Vernova đã chiếm lĩnh cấp 500 kV với hệ thống **MS3000 + Kelman DGA900** tại 4 trạm (Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa), kết nối về Perception Server qua WAN EVNNPT [S2][S3]. GE cung cấp khả năng Descriptive/Diagnostic mạnh nhưng chưa thấy mô hình DT vật lý chi tiết kiểu Siemens [S3].
*   **Tiêu chuẩn kỹ thuật:** Các dự án mới/nâng cấp cần tuân thủ **IEEE C57.143-2024** (Thiết bị giám sát) và **IEEE C57.91-2025** (Phân tích tải) [S6][S8]. CIGRE TB 995 khuyến nghị bảo dưỡng theo tình trạng thay vì thời gian, ưu tiên giám sát OLTC (34% sự cố) và cuộn dây (44%) [S7].
*   **Nhu cầu thực tế:** EVNNPT đang thí điểm lần đầu loại thiết bị tổng quan này [S2], tạo khoảng trống cho giải pháp DT độc lập có thể tích hợp dữ liệu từ các cảm biến rời rạc hoặc hệ thống cũ để nâng cấp lên Predictive/Prescriptive.

## 3. Ý nghĩa cho VTI (Chiến lược & Khả thi tại VN)
*   **Giải pháp đề xuất:** Phát triển mô-đun **Transformer Digital Twin** độc lập, khả năng đọc giao thức mở (**IEC 61850, Modbus, DNP3**) để tích hợp vào Perception Server hoặc SCADA hiện có của EVNNPT/TCT ĐL [S3].
*   **Lợi thế cạnh tranh:** Tận dụng hạ tầng cảm biến đã đầu tư (GE/Kelman) thay vì yêu cầu thay thế toàn bộ thiết bị đắt tiền. Giải pháp chạy **On-premise** tại Việt Nam để đảm bảo an ninh dữ liệu trước khi Luật An ninh dữ liệu có hiệu lực 12/2027 [S1].
*   **Khả năng triển khai:** Phù hợp với Quy hoạch điện VIII điều chỉnh và Nghị quyết 57-NQ/TW về chuyển đổi số, đặc biệt tại các trạm mới xây dựng hoặc nâng cấp theo QĐ 538/QĐ-TTg.

## 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Hồ sơ mời thầu (HSMT) cụ thể:** Chưa có dữ liệu HSMT gần đây của EVN/EVNNPT có hạng mục "giám sát online MBA" kèm giá trần và tiêu chí kỹ thuật chi tiết [S1].
    *   *Nơi kiểm chứng:* Truy cập trực tiếp **Hệ thống mạng đấu thầu quốc gia (muasamcong.mof.gov.vn)** hoặc cổng thông tin mua bán điện của EVN để tìm các gói thầu phát hành từ 09/09/2026 trở đi [W3].
*   **Giao thức thực tế:** Chưa xác minh chính xác giao thức truyền dữ liệu mà GE MS3000 sử dụng để kết nối về Perception Server (Modbus/DNP3/IEC 61850 hay riêng biệt) [S3].
    *   *Nơi kiểm chứng:* Liên hệ trực tiếp đơn vị triển khai dự án **Công ty CP 3C** hoặc EVNNPT để xin tài liệu kỹ thuật tích hợp.
*   **Danh mục dữ liệu quan trọng:** Chưa xác nhận văn bản gốc của Thủ tướng quy định dữ liệu vận hành hệ thống điện có thuộc danh mục "dữ liệu quan trọng/cốt lõi" hay không [S1].
    *   *Nơi kiểm chứng:* Tra cứu Luật An ninh dữ liệu (dự kiến 01/12/2027) và các văn bản hướng dẫn chi tiết của Chính phủ về quản lý dữ liệu quan trọng.

## Nguồn Internet
- [W1] ⚠️ Công ty Đấu giá Hợp danh Việt Nam – vpa.com.vn (Chưa xác minh): https://vpa.com.vn/
- [W2] ⚠️ Thư viện Đề thi & Kiểm tra – dethi.violet.vn (Chưa xác minh): https://dethi.violet.vn/
- [W3] ⚠️ Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – muasamcong.mof.gov.vn (Chưa xác minh): https://muasamcong.mof.gov.vn/
- [W4] ⚠️ Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – vio.edu.vn (Chưa xác minh): https://vio.edu.vn/arena
- [W5] ⚠️ Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – 24h.com.vn (Chưa xác minh): https://www.24h.com.vn/bong-da-c48.html

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS13_Reinhausen_ETOS_MSENSE.md – tr.1
- [S6] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [W1] Công ty Đấu giá Hợp danh Việt Nam – https://vpa.com.vn/
- [W2] Thư viện Đề thi & Kiểm tra – https://dethi.violet.vn/
- [W3] Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – https://muasamcong.mof.gov.vn/
- [W4] Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – https://vio.edu.vn/arena
- [W5] Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – https://www.24h.com.vn/bong-da-c48.html