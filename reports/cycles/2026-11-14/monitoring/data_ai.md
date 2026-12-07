# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Dữ liệu & AI

**Nhiệm vụ:** Thiết kế Health Index giải thích được cho MBA dựa trên dữ liệu online + lịch sử thí nghiệm

**Câu hỏi:** Đề xuất mô hình Hybrid Physics-ML để xây dựng Health Index cho MBA, đảm bảo tính minh bạch (explainable AI) khi kết hợp dữ liệu cảm biến online và dữ liệu lịch sử từ thí nghiệm.

_Engine: local/qwen3.5:9b_

### Báo cáo Nghiên cứu: Thiết kế Health Index MBA bằng mô hình Hybrid Physics-ML

#### 1. Kết luận chính – Điểm mới tìm được
Mô hình **Hybrid Physics-ML** là giải pháp tối ưu để xây dựng **Health Index (HI)** cho MBA, khắc phục nhược điểm của các mô hình thuần túy dựa trên dữ liệu (thiếu dữ liệu sự cố) hoặc thuần vật lý (khó hiệu chỉnh với thiết bị cũ). Điểm đột phá nằm ở việc sử dụng mô hình nhiệt thủy lực (**Physics-based**) làm "xương sống" để tính toán trạng thái cơ bản, sau đó dùng **Machine Learning (ML)** để hiệu chỉnh tham số và phát hiện bất thường dựa trên dữ liệu cảm biến online (nhiệt độ, rung, PD) [S1][W4]. Cách tiếp cận này đảm bảo tính minh bạch (**Explainable AI**) cần thiết cho các nhà quản lý cấp cao (MBA), thay vì chỉ đưa ra kết quả "đen hộp".

#### 2. Phân tích kỹ thuật & Trích dẫn nguồn
*   **Kiến trúc Hybrid:** Theo CIGRE TB 995, mô hình hybrid được khuyến nghị khi thiếu dữ liệu thiết kế độc quyền hoặc cần kết hợp nhiều loại cảm biến [S1]. Cấu trúc bao gồm:
    *   *Physics Core:* Sử dụng các phương trình nhiệt thủy lực (thay thế mô hình IEC đơn giản) để mô phỏng phân bố nhiệt độ cuộn dây và tổn hao, dựa trên dữ liệu thiết kế và điều kiện tải [S5][W4].
    *   *ML Layer:* Dùng thuật toán học máy (như Random Forest hoặc Neural Networks) để xử lý dữ liệu đa chiều từ cảm biến online (PD, DGA, rung) và hiệu chỉnh sai số giữa mô hình vật lý và thực tế (**Reality Gap**) [S1][W4].
*   **Dữ liệu đầu vào:** Hệ thống cần tích hợp dữ liệu lịch sử thí nghiệm (FAT/SAT), đặc biệt là kết quả thử nghiệm phát nóng (**Heat-run test**) để hiệu chuẩn tham số nhiệt, cùng với dữ liệu cảm biến online: nhiệt độ dầu, dòng/áp, rung động, và tín hiệu PD [S1][W3].
*   **Xử lý dữ liệu & Giải thích:**
    *   Sử dụng kỹ thuật sinh dữ liệu (**SMOTE**) để cân bằng tập dữ liệu khi sự cố hiếm gặp [S1].
    *   Áp dụng các công cụ diễn giải như **SHAP** hoặc **LIME** để giải thích nguyên nhân gây ra chỉ số HI giảm, giúp người dùng hiểu rõ "tại sao" thay vì chỉ biết "khi nào" [S1][W5].
*   **Phát hiện bất thường:** Kết hợp giữa phát hiện lỗi (Diagnostic) và tiên lượng (Prognosis/RUL). Các ngưỡng cảnh báo không nên là con số cố định mà là khoảng giá trị (**bounded ranges**) để giảm báo động giả, phù hợp với thực tế vận hành [S1].

#### 3. Ý nghĩa cho VTI (Giải pháp & Khả thi tại VN)
*   **Lợi thế cạnh tranh:** VTI có thể phát triển giải pháp "Digital Twin" không bị phụ thuộc vào dữ liệu thiết kế độc quyền của hãng sản xuất MBA (khác với Siemens Sensformer), bằng cách xây dựng mô hình vật lý linh hoạt và hiệu chỉnh qua dữ liệu đo đạc thực tế tại các trạm điện VN [S5].
*   **Giải pháp cụ thể:** Xây dựng module **Health Index** kết hợp:
    *   Mô hình nhiệt thủy lực (dựa trên tiêu chuẩn IEC/CIGRE) để tính toán tải tối đa an toàn.
    *   Bộ lọc AI xử lý tín hiệu PD online (UHF/AE) và DGA để phát hiện sớm hư hỏng cách điện [W1][W2].
    *   Giao diện Dashboard hiển thị HI kèm giải thích nguyên nhân (Explainable AI) cho Ban lãnh đạo EVN/NPT.
*   **Khả thi tại VN:** Phù hợp với xu hướng chuyển đổi số của EVN và NPT; có thể triển khai theo giai đoạn (Pilot -> Scale-up) để kiểm soát rủi ro về dữ liệu và bảo mật [S1].

#### 4. Điều chưa xác minh & Nơi kiểm chứng
*   **Hiệu quả cụ thể của Hybrid so với Pure ML:** Tài liệu hiện tại chỉ nêu khuyến nghị sử dụng hybrid khi thiếu dữ liệu, nhưng chưa có số liệu định lượng (ví dụ: giảm sai số bao nhiêu % so với mô hình thuần) trong bối cảnh MBA Việt Nam.
    *   *Nơi kiểm chứng:* Tra cứu báo cáo thử nghiệm thực địa của CIGRE hoặc các bài báo khoa học cụ thể về ứng dụng Hybrid AI trên MBA tại Đông Nam Á.
*   **Tiêu chuẩn nghiệm thu (SAT) chi tiết:** Tài liệu [S7] đề cập đến IEEE C57.104-2019 và C57.91-2025 nhưng chưa nêu rõ các ngưỡng số học cụ thể (ví dụ: ngưỡng delta khí cụ thể là bao nhiêu ppm cho từng loại MBA tại VN) để làm cơ sở nghiệm thu hệ thống giám sát online.
    *   *Nơi kiểm chứng:* Lấy bản gốc **IEEE C57.104-2019** và **IEEE C57.91-2025** từ IEEE Xplore hoặc website của EVN/NPT để trích xuất bảng ngưỡng chính xác.
*   **Chi phí triển khai:** Chưa có số liệu về chi phí đầu tư (CAPEX/OPEX) cho giải pháp Hybrid so với các giải pháp thương mại hiện có (như Siemens, Hitachi).
    *   *Nơi kiểm chứng:* Tra cứu báo cáo thị trường từ IDC hoặc các hợp đồng đấu thầu gần đây của EVN/NPT.

## Nguồn Internet
- [W1] 🏛 Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- [W2] 🏛 Requirements and application of UHF PD monitoring systems for gas insulated systems - Technical Brochures | eCIGRE – e-cigre.org (Chính thức): https://www.e-cigre.org/publications/detail/933-requirements-and-application-of-uhf-pd-monitoring-systems-for-gas-insulated-systems.html
- [W3] ✅ Online Partial Discharge Monitoring in HV Bushings – transformer-technology.com (Uy tín): https://transformer-technology.com/article-hub/the-importance-of-continuously-monitoring-partial-discharges-online-in-hv-bushings/
- [W4] ✅ Physics-Inspired hybrid AI framework for mechanistic process model ... – sciencedirect.com (Uy tín): https://www.sciencedirect.com/science/article/pii/S0009250926013953
- [W5] ⚠️ Facebook – facebook.com (Chưa xác minh): https://www.facebook.com/moxastorevietnam/photos/-ng%C3%A0y-21-hybrid-digital-twin-k%E1%BA%BFt-h%E1%BB%A3p-m%C3%B4-h%C3%ACnh-v%E1%BA%ADt-l%C3%BD-v%C3%A0-ai-%C4%91%E1%BB%83-t%E1%BA%A1o-n%C3%AAn-tr%C3%AD-tu%E1%BB%87-th%E1%BB%B1/1537240438099704/

## Nguồn trong kho
- [S1] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S2] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S3] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S4] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S5] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S6] FS10_Hitachi_Energy_TXpert_APM.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] FS11_Siemens_Energy_Sensformer.md – tr.1
- [W1] Partial Discharge Monitoring and Localization in HV Bushings Using Fiber Optic-based Acoustic Emission Sensing Technology - Session Materials | eCIGRE – https://www.e-cigre.org/publications/detail/d1-10308-2026-partial-discharge-monitoring-and-localization-in-hv-bushings-using-fiber-optic-based-acoustic-emission-sensing-technology.html
- [W2] Requirements and application of UHF PD monitoring systems for gas insulated systems - Technical Brochures | eCIGRE – https://www.e-cigre.org/publications/detail/933-requirements-and-application-of-uhf-pd-monitoring-systems-for-gas-insulated-systems.html
- [W3] Online Partial Discharge Monitoring in HV Bushings – https://transformer-technology.com/article-hub/the-importance-of-continuously-monitoring-partial-discharges-online-in-hv-bushings/
- [W4] Physics-Inspired hybrid AI framework for mechanistic process model ... – https://www.sciencedirect.com/science/article/pii/S0009250926013953
- [W5] Facebook – https://www.facebook.com/moxastorevietnam/photos/-ng%C3%A0y-21-hybrid-digital-twin-k%E1%BA%BFt-h%E1%BB%A3p-m%C3%B4-h%C3%ACnh-v%E1%BA%ADt-l%C3%BD-v%C3%A0-ai-%C4%91%E1%BB%83-t%E1%BA%A1o-n%C3%AAn-tr%C3%AD-tu%E1%BB%87-th%E1%BB%B1/1537240438099704/