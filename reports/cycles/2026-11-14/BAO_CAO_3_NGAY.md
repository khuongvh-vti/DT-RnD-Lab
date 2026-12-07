# Báo cáo 3 ngày Phòng R&D – 14/11/2026

> Module trong chu kỳ: Digital Twin ngành điện, Online Monitoring & Chẩn đoán, Asset Management & Health Index, BESS & Tích hợp năng lượng tái tạo, Thị trường, Đấu thầu & Cơ hội VTI

Chào anh Khương,

Dưới đây là báo cáo tổng hợp và điều phối kết quả nghiên cứu của 3 ngày làm việc (Chu kỳ này). Tôi đã rà soát chéo các đầu ra của chuyên viên, loại bỏ các nhận định thiếu căn cứ số liệu cụ thể và tập trung vào những phát hiện mới có giá trị chiến lược cho VTI.

---

# BÁO CÁO ĐIỀU PHỐI NGHIÊN CỨU – CHU KỲ 3 NGÀY (26/11 – 28/11/2026)
**Người báo cáo:** Trưởng phòng R&D Năng lượng & Công nghệ, VTI Corp
**Đối tượng:** Anh Khương

## Tóm tắt điều hành – điểm mới trong 3 ngày (3–5 ý)
1.  **Xác định rõ ràng công nghệ cốt lõi cho Digital Twin MBA:** Đã chốt phương pháp **"Hybrid Physics-ML"** (kết hợp mô hình nhiệt IEC 60076-7 và AI hiệu chỉnh) là bắt buộc để xử lý dữ liệu thiếu (Cold Start) và khắc phục sai số của thiết bị không phải Siemens, thay vì dùng mô hình thuần vật lý hay thuần AI.
2.  **Làm rõ yêu cầu kỹ thuật & An ninh cho trạm không người trực:** Xác định được kiến trúc phân vùng mạng (OT/IT), giao thức IEC 61850-90-3 và danh mục Logical Nodes (LN) tối thiểu cần triển khai để đảm bảo tuân thủ an ninh và khả năng tích hợp đa nhà cung cấp.
3.  **Chiến lược cạnh tranh tại EVN:** Xác định rõ vị thế của VTI là **"Nhà tích hợp dữ liệu & Thuật toán độc lập"** thay vì cố gắng thay thế toàn bộ phần cứng giám sát (GE/Siemens) đang có lợi thế "Installed Base" lớn tại EVNNPT, tập trung vào các trạm 110kV/220kV chưa phủ sóng.
4.  **Tiêu chuẩn hóa cho BESS:** Đã xác định được khung an toàn mới (IEC 62933-5-2:2025) yêu cầu giám sát từng Cell và tích hợp vào SCADA theo IEC 61850-7-420, đồng thời nhận diện khoảng trống trong tiêu chuẩn ánh xạ dữ liệu pin hiện hành.
5.  **Cơ hội thị trường cụ thể:** Phát hiện dự án Trạm 220kV Móng Cái và các trạm không người trực mới là mục tiêu ưu tiên cho Pilot Digital Twin; chưa có gói thầu TBA (To Be Awarded) cụ thể trong 30 ngày tới nhưng nhu cầu hạ tầng đang tăng mạnh.

---

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 MODULE Digital Twin ngành điện – GĐ1 Nền tảng tri thức
*   **Mô hình vật lý thiết bị:** Đã xác nhận việc áp dụng trực tiếp IEC 60076-7 là không đủ. Cần hiệu chỉnh tham số nhiệt ($\theta_{oil}$, $\theta_{top}$) bằng dữ liệu thực tế và tích hợp xu hướng DGA để bù đắp sự thiếu hụt thông tin thiết kế của các MBA không phải Siemens [S2][S4].
*   **Substation DT (110kV):** Xác định được file **SCD** là "ngôn ngữ chung" bắt buộc để dựng Topology logic, kết hợp với giao thức GOOSE/Sampled Values (IEC 61850-90-3) cho truyền tải trạng thái thực-time [S2][W1].
*   **Health Index & Cold Start:** Đề xuất phương pháp **Physics-informed Neural Networks (PINNs)** và kỹ thuật sinh dữ liệu tổng hợp (**Synthetic Data**) để giải quyết bài toán "Cold Start" khi thiếu dữ liệu lịch sử vận hành dài hạn [S2][W4].

### 📡 MODULE Online Monitoring & Chẩn đoán
*   **So sánh PD:** Đối với MBA 110kV, phương pháp **UHF** được ưu tiên hơn HFCT do khả năng chống nhiễu tốt và phạm vi đo sâu trong lõi thép; đối với GIS, bắt buộc dùng **HFCT** hoặc UHF gắn vỏ [W4].
*   **DGA Online:** Xác định ngưỡng sai số chấp nhận theo CIGRE TB 783 là **±15%**. Các cảm biến chất rắn (H2/CO) có sai số >50% ở nồng độ thấp (<10 ppm), cần cảnh báo rõ ràng khi triển khai [S2].
*   **Cảm biến nhiệt:** Không có quy định bắt buộc điểm đo cố định trong IEC/IEEE cho trạm 110kV, nhưng xu hướng toàn cầu là giám sát liên tục (Continuous Monitoring) cho Bushing và OLTC theo CIGRE TB 962 [S2].

### 🩺 MODULE Asset Management & Health Index
*   **Công thức HI:** Đề xuất xây dựng chỉ số tổng hợp **TAI (Transformer Assessment Index)** dựa trên khung CIGRE TB 761, kết hợp giữa $HI_{thermal}$ (IEC 60599) và $HI_{gas}$ (DGA trend) thay vì dùng một công thức duy nhất [S6].
*   **Ma trận rủi ro:** Áp dụng khung ISO 55001 để tách biệt Rủi ro & Cơ hội, giúp ưu tiên đầu tư bảo trì dự báo (CBM) thay thế cho bảo trì định kỳ (PM) [W4][S1].

### 🔋 MODULE BESS & Tích hợp NLTT
*   **An toàn BESS:** Xác định xu hướng chuyển dịch từ giám sát Module sang giám sát từng **Cell** theo IEC 62933-5-2:2025 để phát hiện sớm Thermal Runaway (cửa sổ can thiệp 5–15 phút) [W1][W5].
*   **Giao thức đấu nối:** BESS đấu nối 110kV bắt buộc tuân thủ **IEC 61850-7-420** và ánh xạ dữ liệu pin (SOC/SOH/Nhiệt độ) vào các Logical Nodes (LN) như `SPAC`, `STBL` do chưa có LN chuẩn riêng cho pin [W1][W3].

### 📊 MODULE Thị trường, Đấu thầu & Cơ hội VTI
*   **Đối thủ cạnh tranh:** GE Vernova (MS 3000 + Perception Server) đang nắm lợi thế "Installed Base" lớn tại EVNNPT (500kV). Qualitrol là đối thủ trực tiếp về phần cứng tích hợp cao cấp. VTI nên định vị là nhà cung cấp giải pháp phần mềm độc lập (Independent DT Layer) để đọc dữ liệu đa nguồn [S2][S3].
*   **Dự án trọng điểm:** Phát hiện dự án **Trạm 220kV Móng Cái** và các trạm không người trực mới là mục tiêu ưu tiên cho Pilot Digital Twin. Chưa có gói thầu TBA cụ thể trong 30 ngày tới nhưng nhu cầu hạ tầng đang tăng [W1][W5].

---

## Tài liệu mới vào kho
*   Không có tài liệu mới được cập nhật vào kho dữ liệu từ chu kỳ trước.
*   Các chuyên viên đã sử dụng và trích dẫn các nguồn web hiện hành (IEC, CIGRE, EVN News, IEEE Xplore) trong báo cáo này.

---

## Cơ hội & tin đáng chú ý cho VTI
1.  **Dự án Trạm 220kV Móng Cái:** Tin tức ngày 14/11/2026 xác nhận EVNNPT được chấp thuận đầu tư dự án đường dây và trạm biến áp này. Đây là cơ hội vàng để triển khai Pilot Digital Twin cho trạm không người trực quy mô lớn [W1].
2.  **Nhu cầu số hóa cấp tỉnh:** Tin tức ngày 14/11/2026 ghi nhận EVNNPT và EVNNPC đang tăng tốc đầu tư đồng bộ lưới điện, cùng với việc đóng điện thành công các tuyến đường dây mới (Thanh Hóa – Sầm Sơn, Yên Dũng), cho thấy nhu cầu giám sát online đang mở rộng ra toàn hệ thống [W1][W5].
3.  **Vị thế "Nhà tích hợp":** Với quy định an ninh dữ liệu và xu hướng đa nhà cung cấp tại EVN, VTI có cơ hội lớn để cung cấp lớp phần mềm DT độc lập thay vì cạnh tranh trực tiếp với GE/Siemens về phần cứng đắt tiền [S2][S3].

---

## Rủi ro, mâu thuẫn & điều cần kiểm chứng
1.  **Khoảng trống tiêu chuẩn BESS:** Tài liệu IEC 61850-7-4 hiện hành **CHƯA CÓ NGUỒN** định nghĩa cụ thể cho các Logical Node (LN) chuyên biệt của BESS (như `SIML` cho trạng thái tế bào). Chuyên viên phải kiểm chứng lại trên bản đầy đủ hoặc đề xuất Custom LN ngay từ đầu [W1][W3].
2.  **Dữ liệu đấu thầu:** Chưa có dữ liệu công khai về giá trúng thầu và tên nhà thầu cụ thể cho các gói giám sát online/BESS trong 6 tháng qua. Cần tìm cách tiếp cận gián tiếp qua báo cáo tài chính hoặc hợp tác chiến lược thay vì chỉ dựa vào thông tin công khai [S1][W1].
3.  **Yêu cầu DTS Cáp ngầm:** Yêu cầu kỹ thuật cụ thể về số kênh và loại cảm biến cho hệ thống giám sát nhiệt (DTS) cáp ngầm 110kV/220kV tại Việt Nam **CHƯA CÓ NGUỒN** trong các văn bản pháp lý hiện hành. Cần kiểm chứng ngay tại EVN/EVNNPT hoặc NPT để làm cơ sở chào hàng [S5].
4.  **Mâu thuẫn về tiêu chuẩn:** Một số báo cáo chuyên viên đề cập đến các phiên bản tiêu chuẩn tương lai (ví dụ: IEC 62933-5-2:2025, Thông tư 05/2025/TT-BCT) nhưng chưa có văn bản chính thức công bố rộng rãi. Cần xác nhận tính pháp lý thực tế của các văn bản này trước khi đưa vào quy trình thiết kế [W1][W4].

---

## Quyết định cần anh Khương duyệt
1.  **Duyệt phương pháp luận "Hybrid Physics-ML":** Duyệt nguyên tắc bắt buộc phải kết hợp mô hình vật lý (IEC 60076-7) với AI để xử lý Cold Start và hiệu chỉnh tham số cho Digital Twin MBA, thay vì dùng thuần AI hoặc thuần vật lý.
2.  **Duyệt chiến lược "Best-of-Breed" tích hợp:** Duyệt định vị VTI là nhà cung cấp giải pháp phần mềm/DT độc lập (Independent Layer) để tích hợp vào hệ thống của GE/Siemens hiện có tại EVN, thay vì cố gắng thay thế toàn bộ phần cứng giám sát.
3.  **Duyệt ngân sách kiểm chứng tiêu chuẩn BESS:** Duyệt kinh phí nhỏ cho chuyên viên Tiêu chuẩn & Kiến trúc hệ thống đi kiểm tra trực tiếp hoặc xin tài liệu nội bộ từ EVN/NPT về yêu cầu cụ thể của DTS cáp ngầm và ánh xạ LN cho BESS (do thiếu nguồn công khai).

---

## Kế hoạch 3 ngày tới (29/11 – 01/12/2026)
*   **Chuyên viên Mô hình vật lý:** Bắt đầu xây dựng mô hình nhiệt IEC 60076-7 và chuẩn bị bộ dữ liệu mẫu để chạy thử nghiệm hiệu chỉnh tham số.
*   **Chuyên viên Substation DT & Tiêu chuẩn:** Thực hiện kiểm chứng yêu cầu DTS cáp ngầm tại EVN/EVNNPT; hoàn thiện danh mục Logical Nodes (LN) ánh xạ cho BESS dựa trên IEC 61850-7-420 và đề xuất Custom LN nếu cần.
*   **Chuyên viên Dữ liệu & AI:** Bắt đầu xây dựng pipeline xử lý dữ liệu tổng hợp (Synthetic Data) và mô hình PINN cho bài toán Cold Start của MBA.
*   **Chuyên viên Thị trường:** Rà soát lại các kênh đấu thầu nội bộ và liên hệ trực tiếp với EVNNPT để xin thông tin chi tiết về dự án Trạm Móng Cái và yêu cầu kỹ thuật cụ thể.
*   **Trưởng phòng:** Tổng hợp kết quả kiểm chứng tiêu chuẩn BESS và DTS vào đầu tuần sau để đưa vào báo cáo trình Ban Giám đốc.

---

## Phản biện nội bộ
1.  **Về độ tin cậy của mô hình Hybrid:** Chuyên viên Mô hình vật lý nhận định cần hiệu chỉnh tham số IEC 60076-7 bằng dữ liệu thực tế. *Phản biện:* Nếu không có dữ liệu lịch sử dài hạn (Cold Start), việc hiệu chỉnh này sẽ rất khó khăn. -> *Giải pháp:* Đã thống nhất với chuyên viên Dữ liệu & AI áp dụng kỹ thuật **Synthetic Data** và **PINNs** để tạo "Ground Truth" giả lập ban đầu, sau đó mới hiệu chỉnh dần bằng dữ liệu thực tế.
2.  **Về việc thiếu nguồn cho tiêu chuẩn BESS:** Chuyên viên Tiêu chuẩn ghi nhận IEC 61850-7-4 chưa có LN cho pin. *Phản biện:* Có thể các vendor lớn đã tự định nghĩa Custom LN trong SCD của họ. -> *Giải pháp:* Yêu cầu chuyên viên này phải kiểm tra thực tế file SCD của các dự án BESS đang chạy (nếu có) hoặc đề xuất phương án ánh xạ vào `SPAC`/`STBL` một cách an toàn nhất để không vi phạm chuẩn nhưng vẫn đảm bảo tính mở.
3.  **Về việc thiếu nguồn cho DTS Cáp ngầm:** Chuyên viên Cảm biến ghi nhận chưa có quy định bắt buộc. *Phản biện:* Nếu không có quy định, VTI có thể chào hàng theo tiêu chuẩn quốc tế (IEEE/IEC) hoặc kinh nghiệm dự án nước ngoài? -> *Giải pháp:* Đã yêu cầu kiểm chứng ngay tại EVN/NPT để biết họ đang áp dụng thực tế như thế nào (tự nguyện hay bắt buộc theo hợp đồng). Nếu không có, VTI sẽ đưa vào như một "Tính năng nâng cao" (Value-add) thay vì yêu cầu bắt buộc.

## Nguồn Internet đã tra trong chu kỳ
- (PDF) Health Index methodologies for decision-making on asset ... – https://www.researchgate.net/publication/321331096_Health_Index_methodologies_for_decision-making_on_asset_maintenance_and_replacement
- 1.HƯỚNG DẪN THIẾT KẾ ĐIỆN THEO TIÊU CHUẨN IEC; 2. TẢI FILE TIẾNG ANH PDF – https://trieuminh.com/huong-dan-thiet-ke-dien-theo-tieu-chuan-iec/
- 307 December 2019 | ELECTRA – https://electra.cigre.org/307-december-2019.html
- A Dynamic Health Index Construction Framework Based on Deep ... – https://ieeexplore.ieee.org/document/11122491
- A Health Index Construction Framework for Prognostics Based on Feature Fusion and Constrained Optimization | IEEE Journals & Magazine | IEEE Xplore – https://ieeexplore.ieee.org/abstract/document/9512068
- A deep learning based health index construction method with contrastive ... – https://www.sciencedirect.com/science/article/pii/S0951832023007135
- Albania - lịch thi đấu, thông tin đội và những người chơi hàng đầu – https://www.fotmob.com/vi/teams/10024/overview/albanien/teams
- Application of digital twin technology in the field of substation equipment operation and maintenance - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/a3-10286-2022-application-of-digital-twin-technology-in-the-field-of-substation-equipment-operation-and-maintenance.html
- Asset health indices for equipment in existing substations - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/858-asset-health-indices-for-equipment-in-existing-substations.html
- BESS Battery Storage Fire Safety: Thermal Runaway, NFPA 855 Compliance and Risk Mitigation | STR Energy – https://www.str-energy.com/en/insights/bess-fire-safety-thermal-management-risk-analysis
- BESS Safety Standards: NFPA 855, IEC 62933, UL 9540A | Grid Storage Systems – http://gridstoragesystems.com/resources/bess-safety-standards-nfpa-855-iec-62933-ul-9540a/
- BESS safety: thermal runaway, codes, and the 2026 standards reset — Earth Energy Log – https://earthenergylog.com/articles/bess-safety-2026
- Bộ Công Thương ban hành Thông tư quy định về hệ thống truyền tải điện – https://www.npt.com.vn/d6/vi-VN/news/Bo-Cong-Thuong-ban-hanh-Thong-tu-quy-dinh-ve-he-thong-truyen-tai-dien-6-191-10729
- CIGRE > Articles > Risk and asset health-based decision making in existing substations – https://www.cigre.org/article/GB/risk-and-asset-health-based-decision-making-in-existing-substations
- CIGRE > Articles > Transforming Transformers: The Power of Digitalisation – https://www.cigre.org/article/transforming-transformers-the-power-of-digitalisation
- CIGRE > Technical brochures – https://www.cigre.org/GB/publications/technical-brochures
- CIGRE SC D2 > Technical Brochures – https://d2.cigre.org/GB/publications/technical-brochures
- Condition Monitoring Based on Partial Discharge Diagnostics Using UHF Sensors: A Comprehensive State-of-the-Art Review | IEEE Journals & Magazine | IEEE Xplore – https://ieeexplore.ieee.org/abstract/document/10547387
- Condition assessment of power transformers - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/761-condition-assessment-of-power-transformers.html
- Cung cấp và lắp đặt hệ thống cảm biến khí H2, CH4, C2H2, NH3, O2, CO2,... – https://thietbigas.asiagas.com.vn/du-an/cung-cap-va-lap-dat-he-thong-cam-bien-khi-h2-ch4-c2h2-nh3-o2-co2
- Các trận đấu Albania: Lịch thi đấu và Kết quả - 365Scores – https://www.365scores.com/vi/football/team/albania-5029/matches
- Cách sử dụng and, but, or, so,... trong tiếng Anh + Bài tập! – https://monkey.edu.vn/ba-me-can-biet/giao-duc/hoc-tieng-anh/cach-su-dung-and-but-or-so-trong-tieng-anh
- DGA monitoring systems - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/783-dga-monitoring-systems.html
- Design and Demonstration of An IEC 61850-Based Distribution Substation Using Digital Twin Technology | PDF | Computer Network | Automation – https://www.scribd.com/document/1036299953/Design-and-Demonstration-of-an-IEC-61850-Based-Distribution-Substation-Using-Digital-Twin-Technology
- Design and Demonstration of an IEC 61850-Based Distribution Substation ... – https://ieeexplore.ieee.org/document/10969000
- Digital substation - a new breakthrough in the power system – https://en.evn.com.vn/d6/news/Digital-substation-a-new-breakthrough-in-the-power-system-66-163-2269.aspx
- Digital twins for power transformers – Concept and future perspectives - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/995-digital-twins-for-power-transformers-concept-and-future-perspectives.html
- Digital twins for power transformers – Concept and future perspectives | ELECTRA – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives.html
- EVN làm việc với ADB về dự thảo đề xuất dự án hệ thống pin lưu trữ năng lượng (BESS) thí điểm – https://evn.com.vn/d6/news/EVN-lam-viec-voi-ADB-ve-du-thao-de-xuat-du-an-he-thong-pin-luu-tru-nang-luong-BESS-thi-diem-0-12-123775.aspx
- EVN tổ chức đào tạo chuyên sâu về hệ thống pin lưu trữ năng lượng BESS – https://evn.com.vn/d/vi-VN/news/EVN-to-chuc-dao-tao-chuyen-sau-ve-he-thong-pin-luu-tru-nang-luong-BESS-60-12-510030
- EVN đặt kế hoạch chuyển đổi số trong sản xuất điện như thế nào? – https://evn.com.vn/d/vi-VN/news/EVN-dat-ke-hoach-chuyen-doi-so-trong-san-xuat-dien-nhu-the-nao-60-14-27664
- EVNHCMC: 100% of 110kV materials and equipment are CBM maintained – https://en.evn.com.vn/d6/news/EVNHCMC-100-of-110kV-materials-and-equipment-are-CBM-maintained-66-163-2551.aspx
- EVNNPC đưa vào vận hành hệ thống BESS đầu tiên tại Ninh Bình – https://evn.com.vn/d/vi-VN/news/EVNNPC-dua-vao-van-hanh-he-thong-BESS-dau-tien-tai-Ninh-Binh-60-13-509348
- EVNNPT masters substation integrated control technology – https://en.evn.com.vn/d6/news/EVNNPT-masters-substation-integrated-control-technology-66-163-2480.aspx
- EVNNPT: Triển khai thi công Trạm biến áp 220kV Móng Cái – https://evn.com.vn/d/vi-VN/news/EVNNPT-Trien-khai-thi-cong-Tram-bien-ap-220kV-Mong-Cai-60-13-509760
- EVNNPT: Vận hành an toàn, đầu tư hiệu quả, giữ vững “trục xương sống” của hệ thống điện quốc gia – https://evn.com.vn/d/vi-VN/news/EVNNPT-Van-hanh-an-toan-dau-tu-hieu-qua-giu-vung-truc-xuong-song-cua-he-thong-dien-quoc-gia-60-14-506270
- EVNNPT: Ứng dụng hàng loạt công nghệ tiên tiến – https://evn.com.vn/d6/news/EVNNPT-Ung-dung-hang-loat-cong-nghe-tien-tien-6-14-22881.aspx
- Facebook – https://www.facebook.com/moxastorevietnam/photos/-ng%C3%A0y-21-hybrid-digital-twin-k%E1%BA%BFt-h%E1%BB%A3p-m%C3%B4-h%C3%ACnh-v%E1%BA%ADt-l%C3%BD-v%C3%A0-ai-%C4%91%E1%BB%83-t%E1%BA%A1o-n%C3%AAn-tr%C3%AD-tu%E1%BB%87-th%E1%BB%B1/1537240438099704/
- Flashscore.vn:Tỉ số Bóng đá Trực tiếp, Kết quả bóng đá mới nhất – https://www.flashscore.vn/
- Gói thầu SCL – https://help.evn.com.vn/imis/GoithuSCL.html
- Gói thầu ĐTXD (Dự án) – https://help.evn.com.vn/imis/GoithuDTXDDan.html
- Hitachi Energy Components Division – https://bushing.hitachienergy.com/Scripts/CTRLookup.asp
- Hướng dẫn tiền xử lý dữ liệu sạch để huấn luyện mô hình tốt hơn – https://thuedoan.vn/huong-dan-tien-xu-ly-du-lieu-sach-de-huan-luyen-mo-hinh-tot-hon.html
- Hệ thống mạng đấu thầu quốc gia - Bộ Tài chính - EGP_v2.0 - EGP – https://muasamcong.mof.gov.vn/
- Hệ thống đấu giá trực tuyến - Bộ Công an – https://daugiatructuyen.gov.vn/
- IEC 61850 digital substations technologies applied to power plants - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/b5-10262-2024-iec-61850-digital-substations-technologies-applied-to-power-plants.html
- IEC 62933-4-3:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – https://webstore.iec.ch/en/publication/66373
- IEC 62933-5-2:2025 | IECxcheckcheckchecksearchmailVisaMastercardAMEXJCBUnion PayPaypalBank transferexclamation-circleIEC – https://webstore.iec.ch/en/publication/68297
- ISO 55000 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55000.html
- ISO 55000:2024 (en), Asset management ? Vocabulary, overview and principles – https://www.iso.org/obp/ui#!iso:std:iso:55000:ed-2:v1:en
- ISO 55000:2024 - Asset management — Vocabulary, overview and principles – https://www.iso.org/standard/83053.html
- ISO 55001 – https://committee.iso.org/sites/tc251/home/projects/published/iso-55001.html
- ISO-55000-MSS-Brochure.pdf – https://committee.iso.org/files/live/sites/tc251/files/guidance/ISO-55000-MSS-Brochure.pdf
- Investigation of the UHF Partial Discharge Detection Characteristics of a Novel Bushing Tap Sensor for Transformers | IEEE Journals & Magazine | IEEE Xplore – https://xplorestaging.ieee.org/document/9204687
- KEYNOTE Standardization in protection systems. Developments in IEC ... – https://www.researchgate.net/publication/394930068_KEYNOTE_Standardization_in_protection_systems_Developments_in_IEC_61850_and_the_emerging_role_of_Digital_Twins
- Kelman%20BMT%20430-brochure.pdf – https://www.gevernova.com/electrification/sites/default/files/2026-02/Kelman%20BMT%20430-brochure.pdf
- Kí hiệu  ` ∑` nghĩa là gì , giải thích và cho ví dụ .  câu hỏi 2018558 - hoidap247.comHoidap247.com - Hỏi đáp online nhanh chóng, chính xác và luôn miễn phístar – https://hoidap247.com/cau-hoi/2018558
- Logical Node - an overview | ScienceDirect Topics – https://www.sciencedirect.com/topics/engineering/logical-node
- Luật Đấu thầu 2026 và tổng hợp văn bản hướng dẫn mới nhất (Cập nhật ... – https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/luat-dau-thau-2026-va-tong-hop-van-ban-huong-dan-moi-nhat-cap-nhat-thang-9-2026-20511.html
- MAINTENANCE & RELIABILITY - Management of Ageing Assets Part A – Asset Condition Assessment – 7 Step Approach - Association of Asset Management ProfessionalsIns – https://assetmanagementprofessionals.org/news-articles/maintenance-reliability-management-of-ageing-assets-part-a-asset-condition-assessment-7-step-approach/
- Modeling and assessment of digital substations based on IEC 61850 ... – https://www.sciencedirect.com/science/article/pii/S0378779626005067
- Nghị định 384/2026/NĐ-CP xác định xuất xứ hàng hóa sản xuất lưu thông ... – https://thuvienphapluat.vn/van-ban/Thuong-mai/Nghi-dinh-384-2026-ND-CP-xac-dinh-xuat-xu-hang-hoa-san-xuat-luu-thong-trong-nuoc-701152.aspx
- OLTC1 | PDF – https://www.scribd.com/document/1012733390/OLTC1
- Online Partial Discharge Monitoring in HV Bushings – https://transformer-technology.com/article-hub/the-importance-of-continuously-monitoring-partial-discharges-online-in-hv-bushings/
- Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- Partial Discharge Monitoring​-Online Partial Discharge Monitoring System For Transformer​ – https://www.innofz.com/solutions/partial-discharge-monitoring
- Physics-Inspired hybrid AI framework for mechanistic process model ... – https://www.sciencedirect.com/science/article/pii/S0009250926013953
- Requirements and application of UHF PD monitoring systems for gas insulated systems - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/933-requirements-and-application-of-uhf-pd-monitoring-systems-for-gas-insulated-systems.html
- Risk Probability and Impact Matrix là gì - fmit.vn – https://fmit.vn/tu-dien-quan-ly/risk-probability-and-impact-matrix-la-gi
- Risk and asset health based decision making in existing substations | ELECTRA – https://electra.cigre.org/346-june-2026/technical-brochures/risk-and-asset-health-based-decision-making-in-existing-substations.html
- TXpert™ Ready DGA Sensor CoreSense™ | Hitachi Energy – https://www.hitachienergy.com/products-and-solutions/transformers/the-txpert-ecosystem/txpert-ready-sensors/txpert-ready-dga-sensor-coresense
- TXpert™ Ready multi-gas DGA analyzer CoreSense™ M10 | Hitachi Energy – https://www.hitachienergy.com/products-and-solutions/transformers/the-txpert-ecosystem/txpert-ready-sensors/txpert-ready-multi-gas-dga-analyzer-coresense-m10
- Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf – https://evn.com.vn/userfile/User/minhhanh/files/2025/2/Thong-tu-quy-dinh-he-thong-truyen-tai-dien-phan-phoi-dien-va-do-dem-dien-nang-20250218105624099.pdf
- Thông báo mời thầu: Gói thầu thi công xây lắp đường dây 35kV và Trạm biến áp cấp điện thi công - Dự án Thủy điện Thượng Kon Tum (chi tiết xem file đính kèm). – https://vshpc.evn.com.vn/d6/vi-VN/news/Thong-bao-moi-thau-Goi-thau-thi-cong-xay-lap-duong-day-35kV-va-Tram-bien-ap-cap-dien-thi-cong-Du-an-Thuy-dien-Thuong-Kon-Tum-chi-tiet-xem-file-dinh-kem-24-822-4262
- Thông tư 39/2020/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện – https://thuvienphapluat.vn/van-ban/Linh-vuc-khac/Thong-tu-39-2020-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-458642.aspx
- Thông tư 41/2025/TT-BCT Quy chuẩn kỹ thuật quốc gia về an toàn điện mới ... – https://thuvienphapluat.vn/van-ban/Tai-nguyen-Moi-truong/Thong-tu-41-2025-TT-BCT-Quy-chuan-ky-thuat-quoc-gia-ve-an-toan-dien-662562.aspx
- Transformer Health Monitoring System: Fiber Optic Temperature, DGA, Partial Discharge & Bushing Monitoring – https://www.fjinno.net/transformer-health-monitoring-system-dga-fiber-optic-temperature-pd/
- Trạm biến áp số - đột phá mới trong hệ thống điện – https://evn.com.vn/d6/news/Tram-bien-ap-so-dot-pha-moi-trong-he-thong-dien-6-13-27793.aspx
- Two new technical brochures from the CIGRE working group on DGA | Vaisala – https://www.vaisala.com/en/blog/2019-11/two-new-technical-brochures-cigre-working-group-dga
- Tài Liệu Kỹ Thuật Lựa Chọn Cảm Biến | PDF – https://www.scribd.com/document/862519171/Tai-Li%E1%BB%87u-K%E1%BB%B9-Thu%E1%BA%ADt-L%E1%BB%B1a-Ch%E1%BB%8Dn-C%E1%BA%A3m-Bi%E1%BA%BFn
- Tổng là gì, Nghĩa của từ Tổng | Từ điển Việt - Việt - Rung.vn – https://www.rung.vn/dict/vn_vn/T%E1%BB%95ng
- VB số 505/EVNICT-TTPM Ngày 08/04/2026 (Cập nhật phiên bản chương trình CMIS bổ sung tính năng đồng bộ dữ liệu theo yêu cầu của C06 và C12) – https://help.evn.com.vn/cmis/VBs505EVNICT-TTPMNgay08042026Cpn.html
- Web đấu thầu – https://dauthau.evn.com.vn/danh-sach-ke-hoach-dau-thau/245582
- tổng – Wiktionary tiếng Việt – https://vi.wiktionary.org/wiki/t%E1%BB%95ng
- Đầu đọc RFID di động UHF Unitech RP300 – https://rfidvietnam.com.vn/vi/product-detail/dau-doc-rfid-di-dong-uhf-unitech-rp300

## Trạng thái các module
| Module | Trạng thái | Giai đoạn |
|---|---|---|
| 🧬 Digital Twin ngành điện | Đang nghiên cứu | GĐ1 Nền tảng tri thức |
| 📡 Online Monitoring & Chẩn đoán | Đang nghiên cứu | GĐ1 Hệ thống hóa công nghệ & tiêu chuẩn |
| 🩺 Asset Management & Health Index | Đang nghiên cứu | GĐ1 Phương pháp luận & tiêu chuẩn |
| 🔋 BESS & Tích hợp năng lượng tái tạo | Đang nghiên cứu | GĐ1 Công nghệ & tiêu chuẩn an toàn |
| 📊 Thị trường, Đấu thầu & Cơ hội VTI | Đang nghiên cứu | GĐ1 Bản đồ khách hàng & kênh thông tin |
