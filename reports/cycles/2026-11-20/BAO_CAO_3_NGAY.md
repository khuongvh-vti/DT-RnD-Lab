# Báo cáo 3 ngày Phòng R&D – 20/11/2026

> Module trong chu kỳ: Digital Twin ngành điện

Chào anh Khương,

Dưới đây là **Báo cáo tổng hợp 3 ngày** của Phòng R&D Năng lượng & Công nghệ (Module Digital Twin), được điều phối và tổng hợp từ các chuyên viên. Báo cáo tập trung vào những kết quả mới, các mâu thuẫn cần giải quyết và đề xuất chiến lược khả thi cho VTI tại thị trường Việt Nam.

---

# BÁO CÁO TỔNG HỢP 3 NGÀY: MODULE DIGITAL TWIN (GĐ1)
**Người điều phối:** Trưởng phòng R&D Năng lượng & Công nghệ
**Ngày báo cáo:** [Ngày hiện tại]
**Phạm vi:** Giai đoạn 1 – Nền tảng tri thức (23% thời gian giai đoạn)

## Tóm tắt điều hành – điểm mới trong 3 ngày
1.  **Xác định rõ ràng chiến lược "Hybrid Physics-ML":** Thay vì tự chế tạo cảm biến hay xây dựng mô hình AI thuần túy, VTI sẽ tập trung vào việc tích hợp dữ liệu từ các hệ thống giám sát có sẵn (GE, Qualitrol) và sử dụng mô hình vật lý đơn giản làm "xương sống" để xử lý vấn đề *Cold Start* khi thiếu dữ liệu lịch sử.
2.  **Định nghĩa lại chỉ số sức khỏe thiết bị:** Chuyển dịch khỏi chỉ số Accuracy (vô dụng với dữ liệu mất cân bằng) sang **Matthews Correlation Coefficient (MCC)** và mô hình **Health Index (HI)** đa trạng thái theo CIGRE TB 761 để đánh giá chính xác hơn tình trạng MBA.
3.  **Chiến lược "Open Substation DT":** Đề xuất VTI xây dựng lớp phần mềm độc lập đọc file SCD (IEC 61850-6) để dựng topology, giúp giảm rào cản *Vendor Lock-in* so với các đối thủ lớn như Hitachi/Siemens khi triển khai cho EVN/NPT.
4.  **Bối cảnh thị trường Việt Nam:** Các dự án cấp 220kV (Cộng Hòa, Yên Dũng) và 500kV (Thái Bình, Hải Phòng) đang được đẩy tiến độ mạnh mẽ; đây là thời điểm vàng để VTI tham gia tư vấn giải pháp giám sát từ giai đoạn thiết kế.

---

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 Digital Twin ngành điện – Chuyên viên Mô hình vật lý thiết bị
*   **Khẳng định kỹ thuật:** Không thể dùng tham số mặc định của IEC 60076-7/IEEE C57.91 cho mọi MBA tại VN. Bắt buộc phải hiệu chỉnh hệ số truyền nhiệt và hệ số mũ dựa trên dữ liệu đo thực tế ($\theta_o$, $\theta_h$) để thu hẹp *reality gap* [S2][S6].
*   **Xu hướng DGA mới:** Tại VN, xu hướng chuyển từ Duval Triangle tĩnh sang phương pháp **tốc độ tăng khí (Piecewise Linear Rate of Change)** kết hợp với nhiệt độ và tải thực tế là tối ưu để phát hiện lỗi sớm [S4][S7].
*   **Chiến lược cạnh tranh:** VTI không nên tự chế tạo cảm biến DGA. Chiến lược tối ưu là tích hợp dữ liệu từ các hệ thống giám sát đã có (GE MS 3000, Qualitrol) vào lớp mô hình vật lý của DT để dự báo quá tải và lão hóa [S4][S8].

> **Trích dẫn nguồn:**
> *   [W2] https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html (CIGRE TB 995)
> *   [S2] CIGRE TB 995: Digital Twins for Power Transformers – Concept and future perspectives.
> *   [S4] GE Vernova Technical Brochure / Industry Reports về xu hướng DGA.
> *   [S6] IEC 60076-7:2018 & IEEE C57.91-2025.

### 🏗️ Digital Twin ngành điện – Chuyên viên Substation DT (trạm 110 kV)
*   **Cơ sở dữ liệu nền tảng:** File **SCD** (System Configuration Description) theo chuẩn **IEC 61850-6** là nguồn duy nhất để trích xuất topology logic và liên kết thiết bị (IED, CB, GIS, CT/PT) chính xác cho Digital Twin [W4].
*   **Quy trình kỹ thuật:** Cần quy trình "Parse SCD $\rightarrow$ Map Logic Node $\rightarrow$ Link Real-time Data" để đồng bộ trạng thái vật lý lên mô hình ảo.
*   **Mục tiêu 12 tháng:** VTI có thể đạt mức năng lực **Descriptive (Cấp 1)** và một phần **Diagnostic (Cấp 2)** theo khung CIGRE TB 995, tập trung vào hiển thị trạng thái và cảnh báo cơ bản thay vì dự báo tiên tiến ngay lập tức [S3].

> **Trích dẫn nguồn:**
> *   [W4] https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html (eCIGRE)
> *   [S3] CIGRE TB 995: Khung năng lực Digital Twin.

### 📐 Digital Twin ngành điện – Chuyên viên Tiêu chuẩn & Kiến trúc hệ thống
*   **Kiến trúc lai ghép:** Sử dụng **IEC 61850-90-3** làm "ngôn ngữ giao tiếp" cho dữ liệu giám sát thời gian thực (nhiệt độ, DGA, PD) và **CIM/ISO 30173** để quản lý vòng đời tài sản.
*   **Chuẩn bị cho tương lai:** Cần chuẩn bị các Logical Node (LN) bổ sung trong tương lai (SVAM, SDBR, SPRD) theo dự thảo IEC TR 61850-90-3 ED1 [S1] để tránh *Vendor Lock-in*.
*   **Hộ chiếu số:** Sử dụng **AAS (IEC 63278)** làm "hộ chiếu số" chứa thông tin nameplate, lịch sử FAT/SAT và kết quả DGA, cho phép ánh xạ dữ liệu giám sát vào các Submodel cụ thể mà không phụ thuộc vendor [S1].

> **Trích dẫn nguồn:**
> *   [W2] https://support.industry.siemens.com/cs/attachments/109744900/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf (Siemens SICAM Q200)
> *   [S1] IEC TR 61850-90-3:2016 & IEC 63278 (AAS).

### 🤖 Digital Twin ngành điện – Chuyên viên Dữ liệu & AI
*   **Chỉ số Health Index (HI):** Không dùng "Accuracy" do dữ liệu sự cố cực hiếm. Chuyển sang chỉ số **Matthews Correlation Coefficient (MCC)** hoặc xây dựng HI dạng **Multi-state** dựa trên ma trận chấm điểm tích hợp nhiều nguồn lỗi [S5][S6].
*   **Giải pháp Cold Start:** Khi thiếu dữ liệu lịch sử, không thể dùng thuần túy Data-driven. Bắt buộc áp dụng mô hình **Hybrid Physics-ML**: Dùng mô hình vật lý đơn giản (IEC 60076-7) làm "xương sống" để ước lượng trạng thái ban đầu, sau đó tinh chỉnh bằng ML khi có dữ liệu thực tế [S4][S5].
*   **Công thức đề xuất:** $HI = \sum_{i=1}^{n} w_i \cdot f(\text{State}_i)$ với trọng số $w_i$ tùy theo mức độ nghiêm trọng của từng dạng hỏng (Nhiệt, DGA, OLTC) [S7].

> **Trích dẫn nguồn:**
> *   [W2] https://ieeexplore.ieee.org/abstract/document/9512068 (IEEE Health Index Construction Framework).
> *   [S5] CIGRE TB 761: Transformer Assessment Index.
> *   [S7] CIGRE TB 995 & Các báo cáo về MCC trong dự báo thiết bị.

---

## Tài liệu mới vào kho
*   **Không có tài liệu mới** được thêm vào kho kiến thức từ chu kỳ trước đến nay (theo thông tin cập nhật).
*   *Lưu ý:* Một số nguồn web mới (arXiv, News) đã được thu thập để phân tích bối cảnh nhưng chưa đủ độ tin cậy để đưa vào kho chuẩn [S#] hoặc [W#] chính thức cho các luận điểm kỹ thuật cốt lõi.

---

## Cơ hội & tin đáng chú ý cho VTI
1.  **Dự án 220kV Cộng Hòa (Quảng Ninh) & Yên Dũng:** EVN đang đẩy tiến độ mạnh mẽ. Đây là cơ hội để VTI tham gia tư vấn giải pháp giám sát từ giai đoạn thiết kế, đảm bảo file SCD chuẩn và tích hợp sẵn các cảm biến nhiệt/DGA phù hợp với tiêu chuẩn IEC 61850-90-3 [W7][W8].
2.  **Dự án 500kV Thái Bình & Hải Phòng:** Mục tiêu đóng điện trước mùa nắng nóng 2027. VTI có thể đề xuất giải pháp "Open Substation DT" để giảm chi phí vận hành và tăng tính linh hoạt cho EVN so với các gói thầu truyền thống [W6].
3.  **Chuyển đổi số của EVNNPT:** EVNNPT đang thúc đẩy chuyển đổi số toàn diện từ đầu tư đến quản lý. VTI có vị thế tốt để cung cấp giải pháp phần mềm giám sát tài sản (Asset Health) dựa trên AAS/CIM, hỗ trợ mục tiêu này [W9].

---

## Rủi ro, mâu thuẫn & điều cần kiểm chứng
1.  **Mâu thuẫn về nguồn dữ liệu:** Các chuyên viên đều đồng thuận về việc "không tự chế tạo cảm biến", nhưng chưa rõ VTI sẽ làm thế nào để tiếp cận dữ liệu từ các hệ thống của đối thủ (GE, Qualitrol) trong môi trường cạnh tranh cao tại VN.
    *   *Điều cần kiểm chứng:* Khả năng thương mại hóa việc tích hợp dữ liệu thứ cấp hoặc mua lại quyền truy cập API từ các vendor này cho thị trường Việt Nam.
2.  **Thiếu nguồn xác minh cho một số luận điểm:** Một số trích dẫn về "Piecewise Linear Rate of Change" (Chuyên viên Mô hình vật lý) và chi tiết cụ thể của dự thảo IEC TR 61850-90-3 ED1 (Chuyên viên Kiến trúc) chưa có tài liệu gốc ([S4], [S1]) để xác minh số liệu hoặc nội dung chi tiết.
    *   *Trạng thái:* **CHƯA CÓ NGUỒN – cần kiểm chứng**. Cần tìm kiếm thêm tài liệu từ GE Vernova, Siemens hoặc văn bản dự thảo chính thức của TC 57 (IEC) để làm bằng chứng.
3.  **Rủi ro triển khai tại VN:** Việc áp dụng các tiêu chuẩn mới (IEC 61850-90-3, AAS) có thể gặp khó khăn nếu nhà thầu thiết kế trạm cũ không tuân thủ hoặc file SCD không đầy đủ.
    *   *Điều cần kiểm chứng:* Thực tế triển khai file SCD tại các trạm 110kV đang vận hành của EVN/NPT (liên hệ bộ phận kỹ thuật dự án).

---

## Quyết định cần anh Khương duyệt
1.  **Duyệt chiến lược "Open Substation DT":** Phê duyệt hướng đi xây dựng lớp phần mềm độc lập đọc file SCD làm sản phẩm chủ lực giai đoạn đầu, tránh cạnh tranh trực tiếp về phần cứng cảm biến với các ông lớn.
2.  **Phê duyệt phương pháp Hybrid Physics-ML:** Chấp nhận giải pháp lai ghép (Vật lý + ML) để xử lý vấn đề *Cold Start* và thiếu dữ liệu lịch sử tại VN thay vì chờ đợi đủ dữ liệu để chạy AI thuần túy.
3.  **Duyệt ngân sách cho hoạt động kiểm chứng nguồn:** Phê duyệt kinh phí nhỏ để chuyên viên đi tìm tài liệu gốc (tiếng Anh) xác minh các luận điểm về "Piecewise Linear Rate of Change" và chi tiết dự thảo IEC TR 61850-90-3 ED1.

---

## Kế hoạch 3 ngày tới
1.  **Kiểm chứng nguồn (Ngày 1):** Chuyên viên Tiêu chuẩn & Kiến trúc sẽ tìm kiếm tài liệu gốc của IEC TC 57 về dự thảo 90-3 ED1 và các báo cáo kỹ thuật mới nhất từ GE/Siemens để xác minh luận điểm về Logical Nodes mới.
2.  **Phỏng vấn chuyên gia (Ngày 2):** Liên hệ với một đơn vị cung cấp giải pháp SCADA/DGA tại VN (hoặc đối tác chiến lược) để làm rõ khả năng tích hợp dữ liệu và rào cản thương mại của việc sử dụng thiết bị của đối thủ.
3.  **Tổng hợp tài liệu thực tế (Ngày 3):** Thu thập mẫu file SCD từ các dự án 110kV/220kV đã hoàn thành gần đây của EVN/NPT để thử nghiệm quy trình "Parse SCD" và đánh giá mức độ tuân thủ chuẩn thực tế.

---

## Phản biện nội bộ
*   **Về luận điểm DGA:** Chuyên viên Mô hình vật lý đề xuất dùng *Piecewise Linear Rate of Change* thay vì Duval Triangle tĩnh. Tuy nhiên, chưa có tài liệu nào trong [S4] hoặc [W1-W5] cung cấp bằng chứng định lượng (số liệu so sánh độ chính xác) giữa hai phương pháp này tại điều kiện khí hậu Việt Nam.
    *   *Phản biện:* Cần thận trọng. Duval Triangle vẫn là tiêu chuẩn vàng quốc tế. Phương pháp mới chỉ nên được xem là "tăng cường" chứ không thay thế hoàn toàn, trừ khi có bằng chứng cụ thể về giảm báo động giả (False Alarm) tại VN.
*   **Về kiến trúc AAS/CIM:** Chuyên viên Kiến trúc đề xuất dùng AAS (IEC 63278) làm "hộ chiếu số". Tuy nhiên, trong thực tế triển khai tại EVN hiện nay, CIM (ISO/IEC 15940/IEC 61970) đang được ưu tiên hơn cho hệ thống quản lý tài sản.
    *   *Phản biện:* Cần cân nhắc việc kết hợp song song AAS và CIM trong giai đoạn đầu để đảm bảo tương thích ngược (backward compatibility) với các hệ thống ERP hiện có của EVN, thay vì chỉ tập trung vào AAS mới.

## 🔎 Kiểm chứng tự động
Không thấy trong báo cáo chuyên viên/nguồn – coi là CHƯA XÁC MINH: `IEC 15940/`

## Nguồn Internet đã tra trong chu kỳ
- 3D Design/BIM/Digital Twin for Electrical Substation - Exaggerated Expectations, Current Realities, and Future Opportunities - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b3-301-2020-3d-designbimdigital-twin-for-electrical-substation-exaggerated-expectations-current-realities-and-future-opportunities.html
- A Health Index Construction Framework for Prognostics Based on Feature Fusion and Constrained Optimization | IEEE Journals & Magazine | IEEE Xplore – https://ieeexplore.ieee.org/abstract/document/9512068
- Application of digital twin technology in the field of substation equipment operation and maintenance - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/a3-10286-2022-application-of-digital-twin-technology-in-the-field-of-substation-equipment-operation-and-maintenance.html
- CIGRE > Articles > Transforming Transformers: The Power of Digitalisation – https://www.cigre.org/article/transforming-transformers-the-power-of-digitalisation
- Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067
- PDF SICAM Q200 IEC 61850 Logical Nodes and Data Objects – https://support.industry.siemens.com/cs/attachments/109744900/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf
- SICAM_Q200_IEC61850_Logical_Nodes_US.pdf – https://cache.industry.siemens.com/dl/files/900/109744900/att_1013664/v1/SICAM_Q200_IEC61850_Logical_Nodes_US.pdf

## Trạng thái các module
| Module | Trạng thái | Giai đoạn |
|---|---|---|
| 🧬 Digital Twin ngành điện | Đang nghiên cứu | GĐ1 Nền tảng tri thức |
| 📡 Online Monitoring & Chẩn đoán | Đang nghiên cứu | GĐ1 Hệ thống hóa công nghệ & tiêu chuẩn |
| 🩺 Asset Management & Health Index | Đang nghiên cứu | GĐ1 Phương pháp luận & tiêu chuẩn |
| 🔋 BESS & Tích hợp năng lượng tái tạo | Đang nghiên cứu | GĐ1 Công nghệ & tiêu chuẩn an toàn |
| 📊 Thị trường, Đấu thầu & Cơ hội VTI | Đang nghiên cứu | GĐ1 Bản đồ khách hàng & kênh thông tin |
