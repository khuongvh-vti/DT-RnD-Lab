# Báo cáo 3 ngày Phòng R&D – 11/11/2026

> Module trong chu kỳ: Digital Twin ngành điện, Thị trường, Đấu thầu & Cơ hội VTI

Chào anh Khương,

Dưới đây là **Báo cáo điều phối chu kỳ 3 ngày** của Phòng R&D Năng lượng & Công nghệ (VTICorp) về Module Digital Twin ngành điện. Báo cáo tổng hợp kết quả nghiên cứu từ các chuyên viên, phản biện chéo nội bộ và xác định các bước tiếp theo cần phê duyệt.

---

# BÁO CÁO ĐIỀU PHỐI: MODULE DIGITAL TWIN – CHU KỲ 3 NGÀY
**Người điều phối:** Trưởng phòng R&D Năng lượng & Công nghệ
**Ngày báo cáo:** [Ngày hiện tại]
**Phạm vi:** Nghiên cứu nền tảng tri thức, kiến trúc hệ thống, thị trường và đối thủ (GĐ1).

## Tóm tắt điều hành – Điểm mới trong 3 ngày (3–5 ý)
1.  **Xác định lộ trình kỹ thuật GĐ1:** Chuyển trọng tâm từ xây dựng mô hình vật lý chi tiết sang **"Hiệu chỉnh tham số"** (Calibration) dựa trên dữ liệu đo thực tế để thu hẹp khoảng cách *Reality Gap*, đặc biệt cho khí hậu nhiệt đới [S1][S7].
2.  **Chiến lược cạnh tranh "Lớp tích hợp":** Không cạnh tranh trực tiếp về phần cứng giám sát với GE/Qualitrol mà tập trung xây dựng lớp DT độc lập (Independent Layer) để đọc dữ liệu đa nguồn và cung cấp thêm tính năng dự báo (Predictive) cho các trạm 110-220 kV chưa có hệ thống này [S2][S4].
3.  **Xác định khách hàng Pilot:** Ưu tiên EVNNPT (các trạm 500kV đang vận hành với GE MS3000) và TCT ĐL khu vực (Hà Tĩnh, Bắc Ninh) để triển khai giải pháp tích hợp trên hạ tầng cũ hoặc trạm mới chưa có SCADA chuyên biệt [W4][W6].
4.  **Khắc phục vấn đề dữ liệu:** Đề xuất mô hình *Hybrid Physics-ML* và sử dụng dữ liệu giả lập (Synthetic Data) để giải quyết bài toán "Cold Start" khi thiếu dữ liệu lịch sử sự cố [S1][W2].

---

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 Digital Twin ngành điện – GĐ1 Nền tảng tri thức
*   **Mô hình nhiệt & Ngưỡng DGA:** Xác nhận không thể dùng hệ số mặc định IEC 60076-7 cho mọi máy. Cần xây dựng module **"Thermal Model Calibrator"** để học tham số từ dữ liệu đo $\theta_o$ (nhiệt độ đáy thùng) và $\theta_h$ (nhiệt độ cuộn dây) nhằm tối ưu hóa dự báo trong điều kiện tải biến động [S1][S7].
*   **Ngưỡng DGA động:** Đề xuất thay thế các tam giác Duval tĩnh bằng mô hình tương quan động giữa $T_{oil}$, Load và hàm lượng khí hòa tan, phù hợp với khí hậu nhiệt đới làm tăng tốc độ phân hủy dầu [S8].
*   **Kiến trúc Hybrid:** Khuyến nghị sử dụng mô hình *grey-box* (vật lý + dữ liệu) hoặc tích hợp Machine Learning để xử lý thiếu dữ liệu thiết kế độc quyền của các hãng khác nhau [S1][S7].

### 🏗️ Substation DT & Kiến trúc hệ thống
*   **Topology từ SCD:** Xác nhận khả năng dựng topology trạm 110 kV từ file SCD (IEC 61850-6) bằng cách ánh xạ cấu trúc logic `SCL` sang mô hình vật lý thực tế và liên kết qua Knowledge Graph [W2].
*   **Chức năng giá trị cao nhất:** Đối với trạm 110 kV không người trực, chức năng cốt lõi là **"Chẩn đoán & Dự báo rủi ro tích hợp đa nguồn"** (Descriptive + Predictive) thay vì tự động hóa điều khiển hoàn toàn [S3][S6].
*   **Chuẩn hóa dữ liệu:** Xác định các Logical Node mới trong IEC 61850-90-3 ED2 (**SVAM**, **SDBR**, **SPRD**) là bắt buộc để chuẩn hóa dữ liệu rung, bình thở và van áp suất, tránh *vendor lock-in* [S4].

### 📊 Thị trường, Đấu thầu & Cơ hội VTI
*   **Phân khúc khách hàng:** Xác định rõ hai nhóm mục tiêu:
    1.  **EVNNPT:** Các trạm 500 kV đang dùng GE MS3000 (Phú Lâm, Pleiku 2...) – Cơ hội tích hợp thêm lớp DT dự báo lên hệ thống Perception Server hiện có [S2][S3].
    2.  **TCT ĐL khu vực (Hà Tĩnh, Bắc Ninh):** Các trạm mới/nâng cấp 110-220 kV chưa có SCADA chuyên biệt – Cơ hội cung cấp giải pháp "All-in-one" giám sát online [W4][W6].
*   **Xu hướng đầu tư:** EVN đang chuyển dịch mạnh sang trạm không người trực và giám sát online, đặc biệt tại các dự án đường dây 500 kV (Thốt Nốt – Đức Hòa) và các trạm 110 kV mới (Hoằng Long, Vũ Quang) [W6][W7].

### 🏆 Benchmark quốc tế & Đối thủ
*   **Đối thủ GE Vernova:** Nắm lợi thế "Installed Base" tại EVNNPT với hệ thống MS 3000 + Kelman DGA900. Điểm yếu tiềm năng: Chưa thấy mô hình vật lý chi tiết kiểu Siemens trong Perception Server [S2][S4].
*   **Đối thủ Qualitrol:** Mạnh về phần cứng (QTMS, Serveron TM8) và chứng nhận IEC 61850 Ed 2. Hạn chế: Phân tích chủ yếu dựa trên luật (Rule-based/Rogers/Duval), chưa thấy mô hình vật lý chi tiết [S5].
*   **Chiến lược VTI:** Tập trung vào vai trò **"Lớp tích hợp & Phân tích"** độc lập, đọc giao thức mở (Modbus/DNP3/IEC 61850) để cung cấp thêm giá trị dự báo mà đối thủ chưa làm sâu [S2][S4].

---

## Tài liệu mới vào kho
*   **Không có tài liệu mới** được bổ sung vào kho dữ liệu trong chu kỳ này (Dữ liệu vẫn dựa trên các nguồn đã khảo sát trước đó).

---

## Cơ hội & tin đáng chú ý cho VTI
1.  **Dự án BESS Hoằng Long:** Tổng công ty Điện lực miền Bắc vừa đóng điện thành công hệ thống pin lưu trữ năng lượng tại trạm 110 kV Hoằng Long [W8]. Đây là tín hiệu rõ ràng về việc mở rộng hạ tầng tích hợp, tạo cơ hội để VTI đưa giải pháp giám sát online cho các trạm có BESS.
2.  **Quy hoạch đầu tư Hà Tĩnh:** Tỉnh Hà Tĩnh chấp thuận đầu tư nhiều dự án đường dây và trạm biến áp 110 kV (Khu công nghiệp Bắc Thạch Hà, TBA Vũ Quang, TBA Thạch Linh – Hồng Lĩnh) [W9][W10][W11]. Đây là thị trường tiềm năng cho giải pháp giám sát mới tại các trạm chưa có hệ thống này.
3.  **Dự án truyền tải 500 kV:** EVNNPT được ủng hộ triển khai Dự án đường dây 500kV Thốt Nốt – Đức Hòa [W12]. Các trạm trung chuyển hoặc đầu cuối của dự án này sẽ cần giải pháp giám sát nâng cấp.

---

## Rủi ro, mâu thuẫn & điều cần kiểm chứng
*   **Rủi ro về dữ liệu đấu thầu:** Chưa có nguồn xác nhận danh sách cụ thể các gói thầu "Online Monitoring" hoặc giá trúng thầu trong 6 tháng gần nhất. Các nguồn công khai (vpa.com.vn) chưa cập nhật chi tiết kỹ thuật này [W1].
    *   *Hành động:* Cần kiểm chứng trực tiếp qua kênh nội bộ EVN/NPT hoặc tham dự hội thảo chuyên ngành để xác nhận nhu cầu thực tế.
*   **Mâu thuẫn về giá:** Chưa có nguồn nào công bố mức giá cụ thể của các giải pháp Transformer Digital Twin thương mại (GE, Qualitrol). Các báo cáo chỉ đề cập đến việc triển khai dự án mà không nêu chi phí [S2][S4].
    *   *Hành động:* Cần ước tính chi phí dựa trên cấu hình phần cứng + giá trị gia tăng của lớp tích hợp.
*   **Điều cần kiểm chứng:** Việc GE Vernova có thực sự thiếu mô hình vật lý chi tiết trong Perception Server hay không, hay chỉ chưa công bố rộng rãi? Cần tìm thêm tài liệu kỹ thuật sâu (Whitepaper) từ GE hoặc phỏng vấn đối tác triển khai [S2][S4].

---

## Quyết định cần anh Khương duyệt
1.  **Duyệt chiến lược "Lớp tích hợp":** Phê duyệt hướng đi tập trung vào việc xây dựng lớp DT độc lập để tích hợp dữ liệu từ các hệ thống hiện hữu (GE, Qualitrol) thay vì cạnh tranh phần cứng giám sát trực tiếp.
2.  **Phê duyệt khách hàng Pilot Q1/2027:** Chọn **EVNNPT** (trạm Phú Lâm/Pleiku 2) hoặc **TCT ĐL Hà Tĩnh** (các trạm mới/nâng cấp) làm điểm đến cho dự án thí điểm Transformer DT.
3.  **Duyệt ngân sách nghiên cứu Cold Start:** Phê duyệt phương pháp sử dụng dữ liệu giả lập (Synthetic Data) và mô hình Hybrid Physics-ML để giải quyết bài toán thiếu dữ liệu lịch sử sự cố, tránh rủi ro ML thuần túy.

---

## Kế hoạch 3 ngày tới
1.  **Xác minh nguồn đấu thầu:** Chuyên viên Phân tích đấu thầu sẽ liên hệ trực tiếp với bộ phận mua sắm EVN/NPT hoặc tham gia các hội thảo chuyên đề về SCADA/Digital Twin để xác nhận nhu cầu thực tế và dự toán giá (nếu có).
2.  **Kiểm chứng đối thủ GE:** Chuyên viên Benchmark sẽ tìm kiếm tài liệu kỹ thuật sâu hơn từ GE Vernova hoặc phỏng vấn đối tác triển khai tại Phú Lâm/Pleiku 2 để làm rõ khả năng dự báo của Perception Server hiện tại.
3.  **Chuẩn bị dữ liệu giả lập:** Chuyên viên Dữ liệu & AI bắt đầu xây dựng quy trình tạo Synthetic Data dựa trên mô hình vật lý IEC 60076-7 để phục vụ huấn luyện mô hình ML cho giai đoạn Cold Start.
4.  **Lập kế hoạch triển khai Pilot:** Chuyên viên Thị trường sẽ soạn thảo đề xuất sơ bộ (LOI/Proposal) gửi EVNNPT và TCT ĐL Hà Tĩnh về giải pháp tích hợp DT độc lập.

---

## Phản biện nội bộ
*   **Về kết luận "CHƯA CÓ NGUỒN" của chuyên viên Đấu thầu & Benchmark:**
    *   *Phản biện:* Việc ghi nhận "Chưa có nguồn" là chính xác đối với dữ liệu giá và danh sách trúng thầu công khai, nhưng có thể chưa tận dụng hết các kênh thông tin phi công khai (hội thảo, báo cáo nội bộ ngành).
    *   *Điều chỉnh:* Yêu cầu chuyên viên Đấu thầu phải thực hiện bước "Kiểm chứng trực tiếp" (Direct Verification) thay vì chỉ dựa trên tìm kiếm web. Nếu sau 1 tuần vẫn không có kết quả từ kênh nội bộ, mới công bố là "Thị trường chưa mở gói thầu cụ thể".
*   **Về giả định GE thiếu mô hình vật lý:**
    *   *Phản biện:* Báo cáo Benchmark cho rằng GE thiếu mô hình vật lý chi tiết. Tuy nhiên, GE có thể đã tích hợp nó bên trong Perception Server nhưng không công bố rộng rãi như Siemens Sensformer.
    *   *Điều chỉnh:* Cần thận trọng khi khẳng định "thiếu". Thay vào đó là "Chưa thấy công bố rõ ràng về mô hình vật lý chi tiết so với Qualitrol (Rule-based)". Chiến lược của VTI vẫn đúng (tích hợp thêm lớp dự báo sâu hơn), nhưng cần tránh tuyên bố đối thủ yếu kém mà nên nhấn mạnh vào việc bổ sung giá trị gia tăng.
*   **Về tiêu chuẩn IEC 61850-90-3 ED2:**
    *   *Phản biện:* Chuyên viên Kiến trúc đề cập đến các Logical Node mới (SVAM, SDBR) trong phiên bản ED2. Cần xác nhận xem EVN/NPT đã bắt đầu triển khai chuẩn này chưa hay vẫn đang dùng IEC 61850-9-2LE truyền thống.
    *   *Điều chỉnh:* Yêu cầu chuyên viên Kiến trúc kiểm tra lại quy trình chuyển đổi số hiện hành của EVN để đảm bảo giải pháp Adapter của VTI tương thích với cả hai phiên bản (cũ và mới).

---
**Trưởng phòng R&D Năng lượng & Công nghệ**

## 🔎 Kiểm chứng tự động
Không thấy trong báo cáo chuyên viên/nguồn – coi là CHƯA XÁC MINH: `IEC 61850-9-2`

## Nguồn Internet đã tra trong chu kỳ
- Bóng đá 24h - Tin tức, lịch thi đấu, bxh, kết quả bóng đá mới nhất – https://www.24h.com.vn/bong-da-c48.html
- CIGRE > Articles > Transforming Transformers: The Power of Digitalisation – https://www.cigre.org/article/transforming-transformers-the-power-of-digitalisation
- Công ty Đấu giá Hợp danh Việt Nam – https://vpa.com.vn/
- Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- Development of Programmable Digital Twin via IEC-61850 ... - MDPI – https://www.mdpi.com/1996-1073/19/3/703/pdf?version=1769680780
- Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- Gói thầu ĐTPT – https://help.evn.com.vn/imis/GoithuDTPT.html
- Gói thầu ĐTXD (Dự án) – https://help.evn.com.vn/imis/GoithuDTXDDan.html
- Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – https://muasamcong.mof.gov.vn/
- Học Toán - Thi Toán - Đấu trường thách đấu - VioEdu – https://vio.edu.vn/arena
- IEC 61850 based substation automation systems – Users expectations and stakeholders interactions - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/819-iec-61850-based-substation-automation-systems-users-expectations-and-stakeholders-interactions.html
- IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067
- Multi-dimensional Visualization Method of SCD File Information of ... – https://ieeexplore.ieee.org/document/10166509
- THIẾT KẾ HỆ THỐNG WEB GIÁM SÁT THỜI GIAN THỰC CHO TRẠM 110 KV ỨNG DỤNG TRONG ĐÀO TẠO KỸ SƯ ĐIỆN
							| Tạp chí Thiết bị Giáo dục – https://vjol.info.vn/tctbgd/article/view/135209
- Thông báo mời thầu: Gói thầu thi công xây lắp đường dây 35kV và Trạm biến áp cấp điện thi công - Dự án Thủy điện Thượng Kon Tum (chi tiết xem file đính kèm). – https://vshpc.evn.com.vn/d6/vi-VN/news/Thong-bao-moi-thau-Goi-thau-thi-cong-xay-lap-duong-day-35kV-va-Tram-bien-ap-cap-dien-thi-cong-Du-an-Thuy-dien-Thuong-Kon-Tum-chi-tiet-xem-file-dinh-kem-24-822-4262
- Thư viện Đề thi & Kiểm tra – https://dethi.violet.vn/
- Top 12+ cách tính tổng trong Excel chính xác nhất kèm ví dụ – https://kingofficehcm.com/cac-cach-tinh-tong-trong-excel/
- Trang thông tin điện tử tổng hợp - Tập đoàn Điện lực Việt Nam – https://evn.com.vn/
- Tính Toán Thiết Kế Và Chế Tạo Hệ Quang Trộn Ảnh Kết Hợp Khuếch Đại Ánh ... – https://www.researchgate.net/publication/376650348_TINH_TOAN_THIET_KE_VA_CHE_TAO_HE_QUANG_TRON_ANH_KET_HOP_KHUECH_DAI_ANH_SANG_YEU_VA_ANH_NHIET
- Tổng là gì, Nghĩa của từ Tổng | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/T%E1%BB%95ng
- Tổng – Wikipedia tiếng Việt – https://vi.wikipedia.org/wiki/T%E1%BB%95ng
- đấu – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/%C4%91%E1%BA%A5u

## Trạng thái các module
| Module | Trạng thái | Giai đoạn |
|---|---|---|
| 🧬 Digital Twin ngành điện | Đang nghiên cứu | GĐ1 Nền tảng tri thức |
| 📡 Online Monitoring & Chẩn đoán | Chờ kích hoạt | GĐ1 Hệ thống hóa công nghệ & tiêu chuẩn |
| 🩺 Asset Management & Health Index | Chờ kích hoạt | GĐ1 Phương pháp luận & tiêu chuẩn |
| 🔋 BESS & Tích hợp năng lượng tái tạo | Chờ kích hoạt | GĐ1 Công nghệ & tiêu chuẩn an toàn |
| 📊 Thị trường, Đấu thầu & Cơ hội VTI | Đang nghiên cứu | GĐ1 Bản đồ khách hàng & kênh thông tin |
