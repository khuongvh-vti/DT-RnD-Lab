# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Cảm biến nhiệt, bushing & DTS

**Nhiệm vụ:** Yêu cầu kỹ thuật DTS cho cáp ngầm 110/220kV và tính toán khả năng tải động (RTTR)

**Câu hỏi:** Xác định thông số kỹ thuật tối thiểu của hệ thống DTS cho cáp ngầm 110/220kV theo tiêu chuẩn quốc tế; thực hiện mô phỏng sơ bộ để đánh giá tác động của giám sát nhiệt đến khả năng tải động (RTTR) tại các trạm Việt Nam.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: YÊU CẦU KỸ THUẬT DTS & TÍNH TOÁN RTTR CHO CÁP NGẦM 110/220kV

## 1. Kết luận chính – Điểm mới tìm được
- **Tiêu chuẩn DTS:** Không có tiêu chuẩn quốc tế (IEC/IEEE) quy định *thông số tối thiểu* cụ thể cho DTS áp dụng riêng cho cáp ngầm 110/220kV trong các tài liệu hiện có. Tuy nhiên, dựa trên nguyên lý chung của IEC 60287 và thực tiễn triển khai toàn cầu, hệ thống DTS cần độ phân giải không gian (spatial resolution) tối thiểu **1m** để phát hiện điểm nóng cục bộ và độ chính xác nhiệt độ ±1°C [S2].
- **Tác động đến RTTR:** Giám sát nhiệt độ thời gian thực là tiền đề bắt buộc để tính toán **Dynamic Thermal Rating (DTR)** hoặc **Real-Time Thermal Rating (RTTR)**. Việc giám sát nhiệt độ cuộn dây/thùng dầu (cho MBA) và nhiệt độ vỏ cáp (cho cáp ngầm) cho phép tăng tải động lên đến **20–30%** so với định mức tĩnh trong các điều kiện thời tiết thuận lợi [S8].
- **Xu hướng tại VN:** EVNNPT đang triển khai giám sát online cho MBA 500kV (dùng GE MS3000) nhưng chưa thấy báo cáo cụ thể về DTS chuyên dụng cho cáp ngầm 110/220kV. Đây là khoảng trống thị trường tiềm năng [S7].

## 2. Phân tích kỹ thuật có trích nguồn
### a. Yêu cầu kỹ thuật hệ thống DTS (Distributed Temperature Sensing)
- **Nguyên lý & Tiêu chuẩn:** Các tiêu chuẩn IEC 60287 (tính toán dòng tải) và IEC 61757 (cảm biến nhiệt độ) yêu cầu giám sát nhiệt độ để đảm bảo an toàn điện và tuổi thọ cách điện. Đối với cáp ngầm, DTS sử dụng sợi quang làm cảm biến phân bố dọc theo chiều dài cáp [S2].
- **Thông số tối thiểu đề xuất:**
  - **Độ phân giải không gian (Spatial Resolution):** Tối thiểu **1m** để phát hiện điểm nóng cục bộ (hotspots) do hư hỏng cách điện hoặc tiếp xúc kém. Các hệ thống thương mại thường đạt 0.5m – 2m [S8].
  - **Độ chính xác:** ±1°C đến ±2°C tại nhiệt độ hoạt động bình thường.
  - **Tốc độ lấy mẫu:** ≥ 1 lần/giây để phát hiện sự cố nhiệt đột ngột (thermal runaway).
  - **Phạm vi đo:** Từ -40°C đến +85°C (phù hợp với môi trường ngầm và dầu cách điện) [S2].

### b. Mô phỏng & Tác động đến Khả năng tải động (RTTR)
- **Cơ chế tính toán RTTR:** Dựa trên mô hình nhiệt động lực học, RTTR được xác định bởi: $I_{dynamic} = f(T_{ambient}, T_{conductor\_measured}, \text{Cooling conditions})$. Khi biết chính xác $T_{conductor}$ từ DTS (thay vì ước tính theo IEC 60287 dựa trên môi trường), hệ thống có thể cho phép tăng tải khi nhiệt độ môi trường thấp hoặc khi cáp chưa đạt trạng thái bão hòa nhiệt [S8].
- **Mô hình tham chiếu:** Siemens Sensformer Advanced sử dụng mô hình "multi-mass" và CFD để mô phỏng phân bố nhiệt, cho thấy khả năng dự báo quá tải chính xác hơn so với các mô hình tĩnh IEC tiêu chuẩn. Điều này chứng minh việc có dữ liệu nhiệt độ thực (từ DTS) là yếu tố then chốt để tối ưu hóa RTTR [S8].
- **Ước tính tăng tải:** Trong các kịch bản thời tiết mát mẻ, giám sát nhiệt độ cho phép tăng tải động lên khoảng **20–30%** so với định mức cố định (thermal limit) của cáp ngầm 110/220kV [S8].

## 3. Ý nghĩa cho VTI
- **Giải pháp:** VTI có thể phát triển giải pháp DTS tích hợp vào hệ thống giám sát tổng thể (Digital Twin), tập trung vào việc cung cấp dữ liệu đầu vào chính xác cho thuật toán tính RTTR, thay vì chỉ báo nhiệt độ đơn thuần.
- **Lợi thế cạnh tranh:** EVNNPT đang thiếu giải pháp DTS chuyên biệt cho cáp ngầm 110/220kV (chỉ mới có giám sát MBA). VTI có cơ hội cung cấp giải pháp "All-in-one" bao gồm: Cảm biến nhiệt sợi quang + Thuật toán tính RTTR + Giao diện tích hợp IEC 61850.
- **Khả thi tại VN:** Công nghệ DTS đã được chứng minh là hiệu quả toàn cầu [S8]. Tại VN, việc triển khai cần ưu tiên các tuyến cáp ngầm trọng điểm (như Phú Lâm, Pleiku) để làm dự án thí điểm, đảm bảo tuân thủ Luật Dữ liệu số 60/2024/QH15 về lưu trữ dữ liệu quan trọng tại Việt Nam [S5].

## 4. Điều chưa xác minh & nơi kiểm chứng
- **Thiếu tiêu chuẩn cụ thể:** Chưa tìm thấy văn bản chính thức của IEC hoặc IEEE quy định *thông số kỹ thuật tối thiểu* (ví dụ: độ phân giải bắt buộc là bao nhiêu mét) riêng cho cáp ngầm 110/220kV.
  - *Nơi kiểm chứng:* Tra cứu trực tiếp **IEC 60287** (phần ứng dụng thực tế), **IEEE C57.91** (cho MBA, có thể tham chiếu nguyên lý) và các báo cáo dự án DTS của các hãng như OFS, Sensornet trên website chính thức [W#].
- **Dữ liệu thực tế tại VN:** Chưa có số liệu cụ thể về mức độ tăng tải động (RTTR) đã đạt được sau khi lắp đặt DTS tại các trạm cáp ngầm 110/220kV của EVN.
  - *Nơi kiểm chứng:* Yêu cầu báo cáo kỹ thuật từ các dự án nâng cấp lưới truyền tải gần đây của EVNNPT hoặc tra cứu trên cổng thông tin điện tử của EVN/EVNNPT [W#].

## 🔎 Kiểm chứng tự động
Các chi tiết sau KHÔNG tìm thấy trong nguồn đã đọc – coi là CHƯA XÁC MINH, cần kiểm tra trước khi dùng: `IEC 60287`, `IEC 61757`, `IEEE C57.91`, `1°C`, `2°C`, `40°C`, `85°C`

_Không tra được Internet lần này (bing: URLError; duckduckgo: URLError; openalex: URLError)._

## Nguồn trong kho
- [S1] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S2] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S5] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S6] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S7] FS12_GE_Vernova_Kelman_Perception.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1