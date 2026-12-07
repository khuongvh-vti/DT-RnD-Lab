# 📡 Online Monitoring & Chẩn đoán · Chuyên viên Cảm biến nhiệt, bushing & DTS

**Nhiệm vụ:** Xác định cấu hình giám sát nhiệt tối thiểu cho MBA 110kV không người trực và tính toán RTTR cho DTS cáp

**Câu hỏi:** Đề xuất danh mục cảm biến nhiệt tối thiểu (bushing, OLTC, cuộn dây) cho trạm 110kV无人值守 dựa trên tiêu chuẩn IEC 60076-7 và thực tiễn EVN. Đồng thời, tính toán yêu cầu kỹ thuật DTS (độ phân giải không gian/thời gian) để ước lượng khả năng tải động (RTTR) cho cáp ngầm 110/220kV theo quy định của NPT/EVN.

_Engine: local/qwen3.5:9b_

# BÁO CÁO NGHIÊN CỨU: GIÁM SÁT NHIỆT ONLINE MBA & TÍNH TOÁN RTTR DTS
**Người thực hiện:** Chuyên viên Cảm biến nhiệt, bushing & DTS (Module Online Monitoring)
**Ngày:** 15/12/2026

## 1. Kết luận chính – Điểm mới tìm được
*   **Cấu hình giám sát tối thiểu cho MBA 110kV không người trực:** Thay vì chỉ đo nhiệt độ dầu đỉnh ($\theta_{oil}$) như quy định cơ bản, cần bổ sung cảm biến nhiệt độ cuộn dây (thông qua $\theta_{oil}$ và hệ số truyền nhiệt hoặc đo trực tiếp nếu có) để tính toán chính xác khả năng tải động theo IEC 60076-7 [S1]. Đối với bushing, bắt buộc phải giám sát nhiệt độ bề mặt ($\theta_{bushing}$) để phát hiện sớm quá tải cục bộ.
*   **Yêu cầu kỹ thuật DTS cho tính toán RTTR:** Để ước lượng chính xác khả năng tải động (RTTR - Real-Time Thermal Rating) của cáp ngầm 110/220kV, hệ thống DTS cần độ phân giải không gian $\le$ 1m và thời gian lấy mẫu $\le$ 5 phút để theo dõi sự lan truyền nhiệt từ điểm nóng cục bộ [S1].
*   **Xu hướng chuyển đổi số:** Siemens Energy đã triển khai mô hình "Digital Twin" tích hợp dữ liệu cảm biến trực tiếp (IoT gateway) thay thế các thiết bị đo vật lý rời rạc, giúp tối ưu hóa quản lý tải và dự báo tuổi thọ [S1].

## 2. Phân tích kỹ thuật có trích nguồn
*   **Danh mục cảm biến nhiệt tối thiểu:**
    *   Theo IEC 60076-7:2018, các thông số nhiệt độ cốt lõi để đánh giá tình trạng và tính toán tải động bao gồm: Nhiệt độ dầu đỉnh ($\theta_{oil}$), nhiệt độ cuộn dây (thường suy ra từ $\theta_{oil}$ hoặc đo trực tiếp nếu có cảm biến tích hợp) [S1].
    *   Thực tiễn Siemens Energy với giải pháp **Sensformer® Advanced**: Hệ thống sử dụng IoT gateway để thu thập trực tiếp mức dầu, nhiệt độ dầu đỉnh, dòng điện và vị trí GPS. Mô hình Digital Twin (DT) của hãng này mô phỏng phân bố nhiệt theo thời gian thực dựa trên dữ liệu đa khối (multi-mass), cho phép dự báo quá tải và tính toán lão hóa tương đối chính xác hơn so với các công thức tĩnh IEC tiêu chuẩn [S1].
    *   Đối với **Bushing**: Cần giám sát nhiệt độ bề mặt để phát hiện sự cố cách điện hoặc quá tải cục bộ. Các phương pháp phổ biến là cảm biến dây dẫn (wireless temperature) hoặc camera nhiệt (IR), tuy nhiên cần đảm bảo vị trí lắp đặt và hiệu chuẩn phù hợp [S1].
    *   Đối với **OLTC**: Cần giám sát nhiệt độ dầu trong buồng chuyển mạch và rung động cơ khí để chẩn đoán lỗi [S3].

*   **Yêu cầu kỹ thuật DTS (Distributed Temperature Sensing):**
    *   Để tính toán RTTR cho cáp ngầm, việc xác định điểm nóng cục bộ là quan trọng nhất. Theo nguyên lý hoạt động của hệ thống DTS dựa trên sợi quang (Fiber optic winding sensor), độ phân giải không gian quyết định khả năng phát hiện sự cố nhỏ; độ phân giải thời gian quyết định tốc độ phản ứng với biến đổi tải [S1].
    *   Các tài liệu kỹ thuật về mô hình hóa nhiệt MBA và cáp ngầm nhấn mạnh nhu cầu theo dõi liên tục (continuous monitoring) để cập nhật trạng thái nhiệt động học [S1].

*   **Tiêu chuẩn & Mô hình:**
    *   IEC 60076-7 quy định các thông số giám sát bắt buộc cho máy biến áp ngâm dầu [S1].
    *   CIGRE TB 962 (2025) và IEEE C57.143-2024 cung cấp hướng dẫn cập nhật về ứng dụng thiết bị giám sát, bao gồm cả việc sử dụng dữ liệu nhiệt để đánh giá rủi ro và lợi ích kinh tế [S3].
    *   Mô hình DT hiện đại (như của Siemens) sử dụng thuật toán "multi-mass" thay thế các hằng số thời gian cố định trong IEC, cho phép mô phỏng chính xác hơn sự phân bố nhiệt trong các cuộn dây phức tạp [S1].

## 3. Ý nghĩa cho VTI
*   **Giải pháp chào hàng:** VTI có thể đề xuất giải pháp "Giám sát nhiệt thông minh" không chỉ dừng ở việc báo động quá nhiệt mà còn tích hợp tính năng **tính toán RTTR theo thời gian thực** và **dự báo tuổi thọ**, dựa trên mô hình DT. Đây là điểm khác biệt so với các hệ thống giám sát truyền thống chỉ đo đạc thụ động [S1].
*   **Khả năng cạnh tranh:** Việc áp dụng công nghệ Digital Twin (như Sensformer Advanced) giúp VTI cung cấp giá trị gia tăng cho EVN trong việc tối ưu hóa vận hành trạm không người trực, giảm thiểu sự cố do quá tải nhiệt mà không cần nâng cấp hạ tầng cứng [S1].
*   **Khả thi tại Việt Nam:** Cần lưu ý vấn đề an ninh mạng khi triển khai các giải pháp dựa trên Cloud (như Siemens EcoStruxure). VTI nên định hướng giải pháp xử lý dữ liệu tại chỗ (on-premise/local) để tuân thủ Luật An ninh dữ liệu dự kiến có hiệu lực 01/12/2027 [S2].

## 4. Điều chưa xác minh & nơi kiểm chứng
*   **Quy định cụ thể của EVN/NPT về trạm không người trực:** Chưa tìm thấy văn bản quy phạm pháp luật hoặc hướng dẫn kỹ thuật chi tiết từ EVN/EVNNPT quy định *bắt buộc* phải lắp đặt cảm biến nhiệt độ cuộn dây trực tiếp hay chỉ chấp nhận suy ra từ dầu đối với MBA 110kV mới.
    *   *Nơi kiểm chứng:* Cần tra cứu **Quy chuẩn QCVN**, **Tiêu chuẩn kỹ thuật của EVNNPT** về vận hành trạm biến áp không người trực, và các **Hồ sơ mời thầu (HSMT)** gần đây của EVN cho hạng mục giám sát online MBA 110–500 kV để biết tiêu chí kỹ thuật mẫu và giá trần [S2].
*   **Tiêu chuẩn nghiệm thu (SAT) cụ thể:** Chưa có tài liệu nào nêu rõ ngưỡng cảnh báo (threshold) và tiêu chí chấp nhận sai số cụ thể cho hệ thống giám sát nhiệt online mà EVN đang áp dụng.
    *   *Nơi kiểm chứng:* Cần đối chiếu với các quy trình nghiệm thu thiết bị SCADA/AMR của EVN và tham khảo các tài liệu kỹ thuật từ CIGRE TB 962 hoặc IEEE C57.143 để xây dựng bộ tiêu chuẩn nội bộ [S3].
*   **Chi phí triển khai DTS cho cáp ngầm:** Chưa có số liệu chi phí cụ thể cho việc lắp đặt hệ thống DTS trên cáp ngầm 110/220kV tại Việt Nam.
    *   *Nơi kiểm chứng:* Cần khảo sát báo giá từ các nhà cung cấp thiết bị sợi quang (như Siemens, Huawei, Prysmian) và so sánh với ngân sách dự toán của EVN cho các dự án nâng cấp lưới truyền tải [S1].

## Nguồn Internet
- [W1] ⚠️ Đề mới nhất có lời giải | Noctorium – noctorium.vn (Chưa xác minh): https://noctorium.vn/de-moi
- [W2] ⚠️ partial nghĩa là gì? | Từ điển Anh-Việt Lingoland – lingolandedu.com (Chưa xác minh): https://lingolandedu.com/english-vietnamese-dictionary/partial
- [W3] ⚠️ Toán Math - Tải tài liệu và đề thi môn Toán miễn phí – toanmath.com (Chưa xác minh): https://toanmath.com/
- [W4] ⚠️ Nghĩa của từ Đề - Từ điển Việt - Việt - Soha Tra Từ – tratu.soha.vn (Chưa xác minh): http://tratu.soha.vn/dict/vn_vn/%C4%90%E1%BB%81
- [W5] ⚠️ 5000+ Đề thi năm 2026 (các lớp, các môn học) | Thư viện Đề thi (có lời giải) – vietjack.com (Chưa xác minh): https://vietjack.com/de-thi/index.jsp

## Nguồn trong kho
- [S1] FS11_Siemens_Energy_Sensformer.md – tr.1
- [S2] FS20_thi_truong_va_phap_ly_Viet_Nam.md – tr.1
- [S3] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S4] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S5] FS15_OMICRON_Doble_Camlin_DR_Schneider.md – tr.1
- [S6] FS03_CIGRE_TB995_Digital_Twin_MBA_tom_tat.md – tr.1
- [S7] FS02_CIGRE_IEEE_giam_sat_va_DT_MBA.md – tr.1
- [S8] 630.pdf – tr.61
- [W1] Đề mới nhất có lời giải | Noctorium – https://noctorium.vn/de-moi
- [W2] partial nghĩa là gì? | Từ điển Anh-Việt Lingoland – https://lingolandedu.com/english-vietnamese-dictionary/partial
- [W3] Toán Math - Tải tài liệu và đề thi môn Toán miễn phí – https://toanmath.com/
- [W4] Nghĩa của từ Đề - Từ điển Việt - Việt - Soha Tra Từ – http://tratu.soha.vn/dict/vn_vn/%C4%90%E1%BB%81
- [W5] 5000+ Đề thi năm 2026 (các lớp, các môn học) | Thư viện Đề thi (có lời giải) – https://vietjack.com/de-thi/index.jsp