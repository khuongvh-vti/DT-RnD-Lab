# Báo cáo 3 ngày Phòng R&D – 10/11/2026

> Module trong chu kỳ: Digital Twin ngành điện, Thị trường, Đấu thầu & Cơ hội VTI

**BÁO CÁO ĐIỀU HÀNH & TỔNG HỢP NGHIÊN CỨU – CHU KỲ 3 NGÀY**
**Người trình bày:** Trưởng phòng R&D Năng lượng & Công nghệ (VTICorp)
**Ngày báo cáo:** [Hôm nay]
**Đối tượng:** Anh Khương

---

### Tóm tắt điều hành – điểm mới trong 3 ngày (3–5 ý)
1.  **Xác định chiến lược "Hybrid Physics-ML":** Đã thống nhất phương pháp tiếp cận cho Digital Twin MBA: Kết hợp mô hình vật lý chuẩn (IEC 60076-7) làm khung xương để đảm bảo tính giải thích được (Explainability), kết hợp AI/ML để bù đắp sai số và xử lý dữ liệu thiếu, thay vì dùng thuần túy Data-driven.
2.  **Làm rõ rào cản pháp lý & Dữ liệu:** Xác nhận yêu cầu bắt buộc về giải pháp On-premise tại Việt Nam do Luật An ninh mạng (dự kiến 2027) và tính nhạy cảm của dữ liệu vận hành lưới điện; GE Vernova đang chiếm lĩnh thị trường 500 kV với mô hình "All-in-one", tạo rào cản gia nhập cao cho VTI nếu chỉ cung cấp phần mềm rời.
3.  **Định vị sản phẩm VTI:** Chuyển trọng tâm từ cạnh tranh thay thế phần cứng sang cung cấp **"Lớp phần mềm DT độc lập"** (Independent Software Layer) tích hợp vào hạ tầng giám sát hiện có của EVN/NPT, tập trung phân khúc 110–220 kV và trạm không người trực.
4.  **Cập nhật tiêu chuẩn mới:** Đã tổng hợp các tài liệu mới về IEC TR 61850-90-3 (ánh xạ dữ liệu) và IEEE C57.91-2025 (dự báo lão hóa), làm cơ sở kỹ thuật cho việc xây dựng Logical Nodes và chỉ số Health Index.
5.  **Phát hiện mâu thuẫn cần giải quyết:** Có sự khác biệt trong cách tiếp cận mô hình nhiệt giữa IEC 60076-7 (tập trung vào thông số thiết kế) và các vendor quốc tế như Siemens/GE (dựa trên dữ liệu vận hành thực tế); cần làm rõ nguồn dữ liệu hiệu chỉnh cụ thể để đảm bảo tính chính xác tại khí hậu nhiệt đới.

---

### Mới nghiên cứu / bổ sung theo từng module

#### ### 🧬 Digital Twin ngành điện – GĐ1 Nền tảng tri thức
*   **Mô hình vật lý (Chuyên viên Mô hình thiết bị):**
    *   Xác nhận bắt buộc phải **hiệu chỉnh (calibrate)** tham số mô hình nhiệt IEC 60076-7 cho khí hậu nhiệt đới Việt Nam; không thể dùng giá trị mặc định do khác biệt về hệ số truyền nhiệt và đặc tính làm mát [S1], [S4].
    *   Đề xuất phương pháp **Hybrid Physics-ML**: Dùng mô hình vật lý (White-box) để đảm bảo tính giải thích được cho vận hành viên, kết hợp ML (Grey-box/Data-driven) để bù đắp sai số khi thiếu dữ liệu hoặc xử lý tải động [S4], [S7].
    *   Lưu ý: Các đại lượng đo trực tiếp ở định mức (tỷ số tổn hao, độ tăng nhiệt định mức) **không được hiệu chỉnh** theo tiêu chuẩn [S1].

*   **Topology DT & Ánh xạ dữ liệu (Chuyên viên Substation DT & Tiêu chuẩn):**
    *   Xác định quy trình xây dựng Topology DT cấp trạm bắt buộc từ file cấu hình **SCD (IEC 61850-6)** kết hợp danh mục thiết bị vật lý [S4].
    *   Đã ánh xạ cụ thể các tín hiệu giám sát MBA sang Logical Nodes theo chuẩn mới:
        *   Nhiệt độ/Dầu/Hot-spot $\rightarrow$ LN **SPTR** (Supervision of Power Transformer) và **TTMP** [S2].
        *   Phân tích khí hòa tan (DGA) $\rightarrow$ LN **SIML** (Supervision of Moisture and Gas in Oil) với các đối tượng `SimlGas` cho H2, C2H2... [S1], [S2].
        *   Pung điện cục bộ (PD) $\rightarrow$ LN **SPDC** [S2].
    *   Chuẩn bị cho tương lai: Tích hợp chuẩn **IEC 63278 (AAS)** làm "hộ chiếu số" để tích hợp đa nguồn dữ liệu từ các vendor khác nhau [S1], [S4].

*   **Chỉ số sức khỏe (Chuyên viên Dữ liệu & AI):**
    *   Thiết kế chỉ số Health Index dạng **Multi-state** (đa trạng thái rời rạc) thay vì giá trị liên tục, phù hợp với quy trình ra quyết định của EVN và dựa trên phân tích FMEA [S4].
    *   Sử dụng kỹ thuật **Synthetic Data (SMOTE)** để cân bằng tập dữ liệu huấn luyện cho các trường hợp lỗi hiếm (rare failure cases) [S4].

#### ### 📊 Thị trường, Đấu thầu & Cơ hội VTI – GĐ1 Bản đồ khách hàng & kênh thông tin
*   **Phân tích đối thủ & Thách thức:**
    *   **GE Vernova** đang chiếm ưu thế tuyệt đối tại thị trường 500 kV của EVNNPT (Phú Lâm, Pleiku 2, Đà Nẵng...) với giải pháp "All-in-one" (MS 3000 + Perception Server) và lợi thế dữ liệu thiết kế gốc ("born connected") [S2], [S3].
    *   **Qualitrol** là đối thủ tiềm năng cấp 110–220 kV nhưng chưa có bằng chứng trúng thầu tại EVN trong 6 tháng qua; giá cả không công bố [S4], [S5].
    *   Các vendor quốc tế (Siemens, GE) **không công bố mức giá cụ thể** cho phần mềm DT, thường tính theo gói dịch vụ hoặc giá thiết bị cảm biến cao cấp [S4], [S6].

*   **Chiến lược & Cơ hội:**
    *   Xác định thời điểm vàng: **Q1/2027** để chào giải pháp tích hợp lớp DT độc lập thay vì thay thế phần cứng [S1].
    *   Phân khúc mục tiêu: Tập trung vào trạm 110–220 kV, trạm không người trực và các nhà máy thủy điện (ví dụ: Sông Bung 4) nơi GE chưa phủ sóng sâu hoặc chỉ mới triển khai phần cứng cảm biến [S2], [S5].
    *   Lợi thế pháp lý: Giải pháp **On-premise** tại Việt Nam là điểm bán hàng chính để tuân thủ Luật Dữ liệu số 60/2024/QH15 và Nghị định 165/2025/NĐ-CP, tránh rủi ro chuyển dữ liệu ra nước ngoài [S1], [S4].

*   **Tình hình đấu thầu:**
    *   Kết quả sàng lọc: **KHÔNG CÓ** gói thầu KHLCNT/HSMT cụ thể về "Digital Twin" hoặc "Giám sát online" được công bố trên `muasamcong.mpi.gov.vn` trong vòng 30 ngày tới [S1].

#### ### 📚 Tài liệu mới vào kho
*   Đã cập nhật các tài liệu chuẩn và báo cáo kỹ thuật sau để làm cơ sở cho việc hiệu chỉnh mô hình và ánh xạ dữ liệu:
    *   **Tiêu chuẩn:** `IEC TR 61850-90-3` (v2016/cor1-2020), `IEC 60076-7-2018`, `IEEE C57.91-2025` (dự kiến), `IDTA-01001-3-0`.
    *   **Báo cáo Vendor:** Brochure Kelman DGA900/PLUS, Perception-Fleet brochure, FS của Hitachi Energy, Siemens Sensformer, GE Vernova.
    *   **Pháp lý VN:** `law-on-data.pdf`, các báo cáo thị trường và pháp lý Việt Nam [S1], [S4].

#### ### 💡 Cơ hội & tin đáng chú ý cho VTI
*   **Cơ hội "Lớp phần mềm độc lập":** EVN/NPT đang có hạ tầng cảm biến (GE, Qualitrol) nhưng thiếu lớp tích hợp DT tổng thể. VTI có cơ hội cung cấp giải pháp chạy trên server nội bộ của khách hàng, đọc dữ liệu từ các thiết bị này qua Modbus/DNP3/IEC 61850 để tạo ra mô hình dự báo và chỉ số Health Index [S2], [S4].
*   **Tiêu chuẩn mới là đòn bẩy:** Việc áp dụng sớm **IEEE C57.91-2025** (phát hành 03/2026) cho phép VTI định vị mình là đơn vị tiên phong trong tính toán lão hóa chính xác hơn so với IEC cũ, tạo lợi thế kỹ thuật khi đấu thầu các dự án nâng cấp [S8].
*   **Đối tác triển khai:** Cần liên hệ ngay với các nhà thầu tích hợp hiện tại (như Công ty CP 3C, PTC3) đang quản lý dự án GE để đưa giải pháp DT vào gói thầu mở rộng hoặc bảo trì, tránh cạnh tranh trực tiếp về triển khai phần cứng [S2], [S5].

#### ### ⚠️ Rủi ro, mâu thuẫn & điều cần kiểm chứng
*   **Mâu thuẫn kỹ thuật:** Các báo cáo của chuyên viên mô hình vật lý và chuyên viên tiêu chuẩn đều khẳng định IEC 60076-7 chưa đủ chính xác cho khí hậu nhiệt đới nếu không hiệu chỉnh [S1], [S4]. Tuy nhiên, cần làm rõ nguồn dữ liệu thực tế nào (từ EVN hay từ thử nghiệm) để dùng làm đầu vào cho việc hiệu chỉnh này.
*   **Rủi ro pháp lý:** Dữ liệu vận hành MBA có thể bị xếp vào "Dữ liệu quan trọng". Nếu VTI cung cấp giải pháp Cloud nước ngoài sẽ vi phạm Luật An ninh mạng (dự kiến 2027). Giải pháp On-premise là bắt buộc nhưng làm tăng chi phí hạ tầng cho khách hàng [S1], [S4].
*   **Thiếu nguồn dữ liệu hiệu chỉnh:** Các báo cáo đều đề cập đến việc cần "dữ liệu đo thực tế" để hiệu chỉnh mô hình, nhưng chưa có thông tin cụ thể về việc EVN/NPT sẵn sàng chia sẻ bộ dữ liệu lịch sử (historical data) này cho VTI nghiên cứu hay không [S1], [S4].
*   **Mâu thuẫn giá cả:** Các vendor quốc tế không công bố giá phần mềm DT, khiến khó xây dựng bảng so sánh chi phí (TCO) chính xác để chào hàng. Cần giả định hoặc tìm nguồn ước tính chi phí triển khai On-premise tại VN [S4], [S6].

#### ### ✅ Quyết định cần anh Khương duyệt
1.  **Duyệt chiến lược "Lớp phần mềm DT độc lập":** Chấp nhận không cạnh tranh thay thế phần cứng GE/Qualitrol mà tập trung vào tích hợp và phân tích dữ liệu từ hạ tầng sẵn có của EVN/NPT.
2.  **Duyệt yêu cầu pháp lý:** Bắt buộc mọi giải pháp nghiên cứu và triển khai pilot phải chạy trên môi trường **On-premise** tại Việt Nam để tuân thủ Luật Dữ liệu số và Nghị định 165/2025.
3.  **Phê duyệt ngân sách & Nhân sự cho giai đoạn hiệu chỉnh:** Duyệt kinh phí và nhân sự (có thể mượn chuyên viên khối dùng chung) để thực hiện bước "Hiệu chỉnh mô hình nhiệt" – đây là nút thắt kỹ thuật quan trọng nhất trước khi ra sản phẩm.

#### ### 📅 Kế hoạch 3 ngày tới
1.  **Ngày 1:**
    *   Chuyên viên Mô hình vật lý: Thu thập dữ liệu lịch sử vận hành (nhiệt độ, tải) từ 1 trạm mẫu (ví dụ: Phú Lâm hoặc Pleiku 2 - nếu có quyền truy cập) để bắt đầu quá trình hiệu chỉnh tham số IEC 60076-7.
    *   Chuyên viên Tiêu chuẩn: Hoàn thiện bản ánh xạ chi tiết các Logical Nodes (SPTR, SIML, SPDC...) sang giao diện UI/UX dự kiến cho vận hành viên EVN.
2.  **Ngày 2:**
    *   Chuyên viên Dữ liệu & AI: Xây dựng prototype mô hình Hybrid Physics-ML đơn giản trên dữ liệu giả lập hoặc dữ liệu lịch sử có sẵn để kiểm chứng khả năng giảm sai số so với mô hình vật lý thuần túy.
    *   Chuyên viên Thị trường: Liên hệ PTC3 và Công ty CP 3C để xin thông tin về kế hoạch mở rộng dự án GE tại các trạm 110–220 kV trong năm 2026-2027.
3.  **Ngày 3:**
    *   Tổng hợp kết quả hiệu chỉnh mô hình và prototype AI.
    *   Soạn thảo đề xuất chi tiết giải pháp "Lớp phần mềm DT độc lập" gửi anh Khương duyệt trước khi tiếp cận đối tác.

---

### 🛡️ Phản biện nội bộ

**1. Về nhận định "Không có gói thầu TBA trong 30 ngày tới":**
*   *Phản biện:* Chuyên viên Phân tích đấu thầu dựa trên dữ liệu công khai `muasamcong.mpi.gov.vn`. Tuy nhiên, các dự án lớn thường được chia nhỏ hoặc chỉ mới thông báo ý định đầu tư (Letter of Intent) trước khi ra gói thầu chính thức. Việc chỉ nhìn vào gói thầu đã đăng ký có thể bỏ sót cơ hội "đi kèm" trong các gói thầu hạ tầng tổng thể (ví dụ: gói thầu xây lắp trạm mới).
*   *Hành động:* Cần mở rộng phạm vi tìm kiếm sang các gói thầu "Nâng cấp hạ tầng", "Tái thiết bị bảo vệ" hoặc "Số hóa lưới điện" và phân tích xem có hạng mục nào liên quan đến giám sát/triển khai công nghệ mới không. Không nên loại trừ hoàn toàn khả năng có cơ hội trong các gói thầu gián tiếp này.

**2. Về phương pháp "Hiệu chỉnh mô hình nhiệt":**
*   *Phản biện:* Chuyên viên Mô hình vật lý khẳng định cần dữ liệu đo thực tế để hiệu chỉnh, nhưng chưa chỉ rõ nguồn dữ liệu cụ thể từ đâu (EVN cung cấp hay VTI tự thu thập?). Việc thu thập dữ liệu tại các trạm 500 kV của EVNNPT có thể gặp rào cản về an ninh mạng và quy chế bảo mật. Nếu không có dữ liệu thực tế, việc hiệu chỉnh sẽ dựa trên giả định (GIẢ ĐỊNH), làm giảm độ tin cậy của kết quả nghiên cứu.
*   *Hành động:* Cần xác nhận ngay với chuyên viên liên hệ đối tác (PTC3/3C) xem EVN/NPT có sẵn sàng chia sẻ bộ dữ liệu lịch sử (historical data) ẩn danh cho mục đích nghiên cứu R&D hay không. Nếu không, cần đề xuất phương án thu thập dữ liệu tại các trạm 110–220 kV của VTI hoặc đối tác nhỏ hơn để làm mẫu thử.

**3. Về chiến lược "Không cạnh tranh thay thế phần cứng":**
*   *Phản biện:* Mặc dù GE Vernova chiếm lĩnh thị trường 500 kV, nhưng tại các trạm 110–220 kV, nhiều đơn vị đang sử dụng thiết bị của các hãng khác (Siemens, ABB, hoặc thậm chí là thiết bị trong nước chưa có hệ thống giám sát online). Việc chỉ tập trung vào "tích hợp dữ liệu từ GE" có thể bỏ lỡ thị trường lớn hơn là các trạm đang dùng thiết bị đa dạng và chưa có giải pháp DT.
*   *Hành động:* Cần bổ sung phân tích về khả năng tương thích với các hãng thiết bị khác (Siemens, ABB) ngoài GE. Chiến lược nên là "Tích hợp đa nguồn" (Multi-vendor integration) chứ không chỉ tập trung vào hệ sinh thái của GE.

**4. Về tiêu chuẩn IEEE C57.91-2025:**
*   *Phản biện:* Tài liệu tham khảo [S8] đề cập đến IEEE C57.91-2025 (phát hành 03/2026). Hiện tại chưa có tài liệu chi tiết của bản mới này để nghiên cứu sâu. Việc dựa vào tiêu chuẩn tương lai làm cơ sở cho giải pháp hiện tại có thể gây rủi ro về tiến độ nếu bản tiêu chuẩn thay đổi nội dung so với dự kiến.
*   *Hành động:* Cần kiểm chứng xem nội dung cốt lõi của C57.91-2025 đã được công bố tóm tắt (Summary) hay chưa, hoặc dựa vào phiên bản mới nhất hiện hành (C57.91-2018/2024) để xây dựng prototype, đồng thời ghi chú rõ đây là hướng phát triển tương lai.

---
**Trưởng phòng R&D Năng lượng & Công nghệ**

## Trạng thái các module
| Module | Trạng thái | Giai đoạn |
|---|---|---|
| 🧬 Digital Twin ngành điện | Đang nghiên cứu | GĐ1 Nền tảng tri thức |
| 📡 Online Monitoring & Chẩn đoán | Chờ kích hoạt | GĐ1 Hệ thống hóa công nghệ & tiêu chuẩn |
| 🩺 Asset Management & Health Index | Chờ kích hoạt | GĐ1 Phương pháp luận & tiêu chuẩn |
| 🔋 BESS & Tích hợp năng lượng tái tạo | Chờ kích hoạt | GĐ1 Công nghệ & tiêu chuẩn an toàn |
| 📊 Thị trường, Đấu thầu & Cơ hội VTI | Đang nghiên cứu | GĐ1 Bản đồ khách hàng & kênh thông tin |
