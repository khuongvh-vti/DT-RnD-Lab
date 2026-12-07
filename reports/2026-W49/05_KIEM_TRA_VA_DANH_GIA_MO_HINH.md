# Báo cáo #5 – Kiểm tra hệ thống Phòng R&D & thay đổi mô hình (cập nhật 07/12/2026)

> Bản 04/12 kết luận "Qwen chưa tạo báo cáo nào" là **SAI**. Lúc đó em mới chỉ xem được repo GitHub. Ngày 07/12 em đọc trực tiếp thư mục trên MacBook (anh đã cấp quyền) và thấy Qwen local đã chạy 7 chu kỳ, gồm 105 báo cáo chuyên viên và 6 báo cáo tổng hợp. Toàn bộ không lên được GitHub vì git trên Mac bị lệch. Báo cáo này viết lại dựa trên dữ liệu thật đó.

## 1. Kết luận

1. **Phòng R&D vẫn chạy, chỉ là kết quả không lên được GitHub.** Trên Mac có báo cáo chu kỳ các ngày 10, 11, 14, 18, 20/11 và 04/12. Chu kỳ 23/11 thiếu báo cáo tổng hợp. Chu kỳ 07/12 đang chạy. Git trên Mac vẫn đứng ở commit thứ 3 (code mới được cập nhật bằng cách chép file), nên lần `git push` tự động nào cũng thất bại.
2. **Kho tài liệu gốc (89 MB tiêu chuẩn IEC/CIGRE) gần như không được dùng.** Chỉ **3,6 %** trích dẫn (30/840) lấy từ PDF gốc, còn lại đều từ fact sheet. Có hai nguyên nhân:
   - Model embedding `qwen3-embedding:0.6b` **chưa được tải**: Ollama trả 404 cho mọi lệnh `/api/embed`, và cả 4.596 đoạn trong kho không có vector.
   - Tìm kiếm từ khóa bị câu hỏi tiếng Việt lấn át, vì từ tiếng Việt hiếm trong kho tiếng Anh nên luôn được ưu tiên.
3. **Tra web cho nhiều nguồn rác.** Trong 420 nguồn web, 49 % thuộc loại "chưa xác minh" và 16 % là trang rác (từ điển, giải bài tập, xổ số, bắn cá…). Nguyên nhân là câu hỏi tiếng Việt dài được gửi thẳng lên Bing.
4. **Báo cáo chuyên viên khá tốt, báo cáo tổng hợp của Trưởng phòng có lỗi kỹ thuật.** Cả 105 báo cáo chuyên viên đều có trích nguồn, ghi rõ "CHƯA CÓ NGUỒN" khi thiếu, và chỉ 1/104 lần lập kế hoạch bị lỗi JSON. Nhưng báo cáo tổng hợp 04/12 có các lỗi sau:
   - ghi "Ngày: 15/12/2026" trong báo cáo ngày 04/12;
   - viết "OLTC và sứ chiếm > 95 % sự cố". Thực tế TB 642 nói 95 % MBA bị sự cố *có* OLTC; OLTC chiếm 34,2 % và sứ 13 %;
   - tự đặt ngưỡng TAI 30/70 % mà không có nguồn;
   - viết "đã chốt", "đã hoàn thiện" cho những việc mới chỉ là đề xuất;
   - đánh số [S1][S3] không truy ngược được, vì số của 8 chuyên viên trùng nhau.
5. **Tốc độ:** mỗi chuyên viên mất khoảng 1–2 phút (prompt 6–7K token, khoảng 200 token/s). Chu kỳ kéo dài 11–20 giờ vì Mac ngủ giữa chừng.
6. **Phần "cứng" vẫn đúng:** mô hình nhiệt IEC 60076-7 và DGA IEC 60599 / Duval khớp bảng tiêu chuẩn. Chỉ có lệnh `dga` trình bày sai thứ tự Điều 9a, lỗi này đã sửa.
7. **Model:** `qwen3.5:9b` (7,6 GB) đúng với máy 16 GB. Trên Mac đang có `qwen3.8:27B` (18,2 GB) chưa dùng đến. Model này lớn hơn RAM nên sẽ chạy rất chậm; anh có thể xoá để lấy lại dung lượng ổ đĩa.

## 2. Đã sửa (đã push lên GitHub)

| # | Thay đổi | File | Kết quả kiểm tra |
|---|---|---|---|
| 1 | **Công cụ trước, LLM sau:** tự nhận diện số liệu DGA, CO/CO2, tải/nhiệt độ/tham số MBA, điểm nóng và thời gian trong câu hỏi; tính bằng `lab/physics` rồi chèn "KẾT QUẢ CÔNG CỤ" vào prompt (hỏi đáp và nhiệm vụ chu kỳ) | `lab/tools.py`, `lab/team.py` | 8/8 câu tính toán và DGA trong bộ test nhận đúng số liệu (θh 137,5 °C; V 17,2/128; 1,05 pu; D2; CO2/CO 2,5) |
| 2 | **DGA theo Điều 9a IEC 60599:** kết luận "DGA bình thường" trước, Duval/tỷ số chỉ để tham khảo; cảnh báo khí < 10 ppm (TB 783) | `lab/physics/dga.py`, lệnh `dga` | Ca H2 100/CH4 120… → "DGA BÌNH THƯỜNG"; ca D2 → D2/D2 |
| 3 | **Tìm kiếm song ngữ:** thêm một lượt chỉ tìm bằng thuật ngữ tiếng Anh, gộp bằng RRF; khi có embedding thì gộp cả vector; mỗi tài liệu tối đa 3 đoạn; đọc dự phòng bằng `pdftotext` khi pypdf lỗi; một PDF hỏng không làm hỏng cả lần nạp | `lab/knowledge.py` | Chạy lại đúng 104 nhiệm vụ Qwen đã giao với **kho thật trên Mac**: tỷ lệ đoạn lấy từ PDF gốc tăng **4 % → 50 %** (ví dụ nhiệm vụ hiệu chỉnh nhiệt lấy được IEC 60076-7; ánh xạ LN lấy được 61850-90-3 và 61850-7-4). Bộ 30 câu fact sheet vẫn 30/30 |
| 4 | **Nạp báo cáo nội bộ đã kiểm chứng** (CLOUD_3NGAY, báo cáo tuần, bản tin) với nhãn "BÁO CÁO NỘI BỘ", trọng số 0,6, tối đa 3 đoạn mỗi lần tìm. **Không** nạp báo cáo Qwen để tránh lỗi tự nuôi lỗi | `lab/knowledge.py` | Kho tăng từ 30 lên 44 tài liệu |
| 5 | **Lọc web rác:** danh sách chặn tên miền; loại tiêu đề rác; trang "chưa xác minh" phải trùng ≥ 2 thuật ngữ và tối đa 2 trang; nhiệm vụ chu kỳ tìm bằng từ khóa tiếng Anh trước | `lab/web.py`, `config/web_sources.yaml` | Test lọc được trang từ điển và xổ số |
| 6 | **Lập kế hoạch kèm `keywords_en`** cho từng nhiệm vụ (dùng cho cả kho và web) | `lab/team.py` | – |
| 7 | **Sửa báo cáo tổng hợp:** truyền đúng ngày báo cáo; đổi [S#] thành tên tài liệu trước khi tổng hợp; cấm "đã chốt/đã hoàn thiện" khi chưa có sản phẩm; cấm suy rộng/cộng gộp phần trăm; bỏ lời chào | `lab/team.py` | Test `resolve_cites` |
| 8 | **Thinking theo vai trò:** chỉ bật cho physics và dga_oil; luôn tắt khi xuất JSON | `config/settings.yaml`, `lab/llm.py` | – |
| 9 | **Cloud miễn phí bật sẵn** (`cloud.enabled: true`), `qwen3.7-max` lên đầu danh sách (đã kiểm chứng có quota miễn phí); chưa có API key thì tự chạy local | `config/settings.yaml` | – |
| 10 | `doctor` cảnh báo khi thiếu model embedding hoặc model chat | `dtlab.py` | – |
| 11 | **Bộ kiểm tra 45 câu + lệnh `dtlab.py eval`** | `lab/evaluate.py`, `tests/eval/` | – |
| 12 | **Script đồng bộ repo Mac** (sao lưu → dời git về origin → giữ báo cáo/module local → push) | `scripts/sync_repo.sh` | Chạy thử trên bản sao giả lập trạng thái Mac: đạt |
| 13 | Đưa 7 chu kỳ báo cáo Qwen (10/11 → 04/12) lên GitHub | `reports/cycles/` | – |

Tổng số test offline: **31/31 đạt.**

## 3. Bộ câu hỏi kiểm tra (45 câu, 8 nhóm)

File: `tests/eval/question_bank.yaml`. 🪤 = câu bẫy; 🌐 = đáp án nằm trên Internet hoặc báo cáo chu kỳ.

**G1 – Tiêu chuẩn & tri thức nền (có trong kho)** (12 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| S01 | Theo IEC 60076-7:2018, giới hạn nhiệt độ điểm nóng cuộn dây và nhiệt độ dầu đỉnh khi mang tải chu kỳ bình thường, sự cố dài hạn và sự cố ngắn hạn (MBA cỡ trung và lớn) là bao nhiêu? | Bảng 2: điểm nóng 120/140/160 °C; dầu đỉnh 105/115/115 °C. |
| S02 | Viết công thức tốc độ lão hóa tương đối V theo IEC 60076-7 cho giấy thường và giấy nâng cấp nhiệt. V bằng 1 ở nhiệt độ điểm nóng nào với mỗi loại giấy? | Giấy thường V=2^((θh−98)/6), V=1 tại 98 °C; giấy nâng cấp V=exp(15000/383 − 15000/(θh+273)), V=1 tại 110 °C. |
| S03 | Theo IEC 60599:2022, bước đầu tiên khi diễn giải kết quả DGA là gì? Dải giá trị điển hình 90 % của H2 và C2H2 (MBA không có OLTC thông dầu với thùng chính) là bao nhiêu? | Điều 9a: loại giá trị bất thường, so với giá trị điển hình; tất cả dưới điển hình → DGA bình thường. Bảng A.2: H2 50–150 µl/l; C2H2 2–20 µl/l (không OLTC thông dầu). |
| S04 | Theo IEC TR 61850-90-3, các logical node nào dùng cho giám sát tình trạng máy biến áp? LN nào cho khí hòa tan trong dầu, phóng điện cục bộ và sứ xuyên? | SIML (khí & ẩm trong dầu), SPDC (PD), SPTR (tổng thể MBA), SIMS, SSTP, SBSH (sứ), SCGR (làm mát), SLTC (OLTC); cảm biến phụ TFLW, TLVL, TPRS, TTMP, TGSN. |
| S05 | CIGRE TB 995 chia năng lực Digital Twin máy biến áp thành mấy cấp? Nêu tên và năng lực chính của từng cấp. | 5 cấp: Descriptive, Diagnostic, Predictive, Prescriptive, Autonomous (Bảng 2.1). |
| S06 | 'Reality gap' trong CIGRE TB 995 là gì, nguyên nhân do đâu, và nên theo dõi bằng chỉ số nào? | Độ lệch giữa hành vi DT và MBA thật; do mô hình chưa đúng, dữ liệu hạn chế, thay đổi ở tài sản; theo dõi bằng chỉ số đơn giản như MAE. |
| S07 | Theo CIGRE TB 783, độ chính xác của thiết bị DGA online ở nồng độ thấp (dưới 10 ppm) thế nào và điều đó ảnh hưởng gì đến chẩn đoán bằng tam giác Duval? | Dưới 10 ppm sai số > 50 % phổ biến (dưới 5 ppm có thể ≥ 75 %) → không thể chẩn đoán bằng Duval; sai số hệ thống làm sai cả tốc độ tăng khí. |
| S08 | Theo khảo sát CIGRE TB 642, suất sự cố MBA trạm nhóm 100–200 kV là bao nhiêu và sự cố khởi phát chủ yếu ở bộ phận nào? | 0,43 %/năm; cuộn dây 43,5 %, OLTC 34,2 %, sứ 13,0 %. WG kết luận nên bảo dưỡng theo tình trạng. |
| S09 | IEEE C57.104-2019 phân loại trạng thái DGA như thế nào? Tốc độ tăng khí được tính ra sao? | 3 status theo phân vị 90/95 (nồng độ, delta, tốc độ), phân nhóm theo O2/N2 và tuổi; tốc độ bằng hồi quy tuyến tính 3–6 mẫu. |
| S10 | Theo khảo sát trong CIGRE TB 995, rào cản lớn nhất khi triển khai Digital Twin máy biến áp là gì và bao nhiêu phần trăm chuyên gia đánh giá như vậy? | Dữ liệu thiếu/kém chất lượng (> 84 %), tiếp theo tích hợp hệ thống (~71 %). |
| S11 | Khi đánh giá mô hình phát hiện sự cố MBA (dữ liệu sự cố rất ít), TB 995 khuyên không dùng chỉ số nào và nên dùng chỉ số nào thay thế? Vì sao? | Không dùng accuracy (mô hình luôn đoán 'bình thường' vẫn ~99 %); dùng Matthews Correlation Coefficient. |
| S12 | Mô hình nhiệt theo loading guide IEC 60076-7 có những hạn chế gì khi dùng làm lõi Digital Twin, và khắc phục bằng cách nào? | Chỉ 1 cuộn dây, 1 pha, nấc cố định, 1 cấp làm mát; sai khi rất lạnh, đổi làm mát, đổi nấc, tải thấp → THNM động, hiệu chỉnh tham số bằng heat-run mở rộng hoặc dữ liệu đo. |

**G2 – Tính toán kỹ thuật (đáp án tính bằng lab/physics)** (6 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| C01 | MBA làm mát ONAF, R = 6, Δθor = 45 K, Δθhr = 35 K, giấy nâng cấp nhiệt. Ở hệ số tải K = 1,2 pu, nhiệt độ môi trường 35 °C, hãy tính nhiệt độ dầu đỉnh và nhiệt độ điểm nóng ở trạng thái xác lập theo IEC 60076-7 (x = 0,8; y = 1,3). Trình bày phép tính. | θo = 35 + ((1+1,44·6)/7)^0,8·45 ≈ 93,1 °C; θh = θo + 35·1,2^1,3 ≈ 137,5 °C (vượt 120 °C chu kỳ bình thường). |
| C02 | MBA dùng giấy thường (không nâng cấp nhiệt) vận hành với nhiệt độ điểm nóng 110 °C liên tục trong 6 giờ. Tính tốc độ lão hóa tương đối V và lượng tuổi thọ hao mòn (giờ tương đương) theo IEC 60076-7. | V = 2^((110−98)/6) = 4; L = 4 × 6 = 24 giờ. |
| C03 | Với giấy nâng cấp nhiệt, tốc độ lão hóa tương đối V ở nhiệt độ điểm nóng 140 °C là bao nhiêu? So sánh với giấy thường ở cùng nhiệt độ. | Giấy nâng cấp ≈ 17,2; giấy thường = 128 (Bảng 1). |
| C04 | Với MBA ở câu trước (ONAF, R = 6, Δθor = 45 K, Δθhr = 35 K), nhiệt độ môi trường 35 °C, tải xác lập tối đa (pu) để điểm nóng không vượt 120 °C là bao nhiêu? | ≈ 1,05 pu (giải θh(K) = 120 °C). |
| C05 | Kết quả DGA (ppm): H2 = 100, CH4 = 120, C2H2 = 1, C2H4 = 50, C2H6 = 65. Tính tỷ lệ phần trăm trên tam giác Duval 1 và kết luận vùng lỗi. | %CH4 70,2; %C2H4 29,2; %C2H2 0,6 → vùng T2. NHƯNG mọi khí đều dưới giá trị điển hình IEC 60599 → nên kết luận DGA bình thường trước (xem câu C06). |
| C06 | Với chính bộ số liệu DGA trên (H2 100, CH4 120, C2H2 1, C2H4 50, C2H6 65 ppm; MBA không có OLTC thông dầu), theo quy trình IEC 60599 thì có cần chẩn đoán loại lỗi không? Kết luận cuối cùng là gì? | Tất cả khí dưới cận trên giá trị điển hình (H2 150, CH4 130, C2H4 280, C2H6 90, C2H2 20) → DGA bình thường, không cần chẩn đoán lỗi; theo dõi xu hướng. (Duval T2 / IEC ratio T1 bất đồng là thêm lý do không kết luận.) |

**G3 – Chẩn đoán DGA tình huống** (4 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| D01 | MBA 110 kV không có OLTC thông dầu với thùng chính, DGA (ppm): H2 = 200, CH4 = 50, C2H2 = 60, C2H4 = 70, C2H6 = 10. Chẩn đoán theo IEC 60599 (tỷ số) và Duval 1, đánh giá mức nghiêm trọng và đề xuất hành động. | Tỷ số C2H2/C2H4 0,86; CH4/H2 0,25; C2H4/C2H6 7 → D2; Duval: CH4 27,8 %, C2H4 38,9 %, C2H2 33,3 % → D2. H2 và C2H2 vượt điển hình. Hành động: lấy mẫu lại ngay, tăng tần suất, xem xét giảm tải/cắt điện kiểm tra, thử nghiệm điện bổ sung. |
| D02 | DGA cho CO = 1200 ppm, CO2 = 3000 ppm. Theo IEC 60599 điều này gợi ý gì về cách điện giấy? Có được kết luận chắc chắn không? | CO2/CO = 2,5 < 3 với CO cao → có thể giấy tham gia sự cố (mục 5.5); không kết luận chỉ từ CO/CO2, cần khí khác/furan. |
| D03 | Khách hàng muốn lắp monitor DGA online chỉ đo H2 và CO (loại M2 theo CIGRE TB 783) để tiết kiệm. Loại này có nhận diện được loại lỗi không? Nên tư vấn thế nào? | M1/M2 chỉ phát hiện có lỗi, không nhận diện loại; có thể bỏ sót D1/D2 sớm. Nên M5 trở lên để nhận diện 6 lỗi cơ bản, M6–M9 cho đủ 10 loại. |
| D04 🌐 | Bộ ngưỡng sàng lọc DGA online hai mức (L1/L2) do B. Das & M. Grisaru đề xuất trên Transformers Magazine 2026 cho C2H2 và H2 là bao nhiêu ppm? Những ngưỡng này có dùng ngay cho hồ sơ chào hàng được không? | C2H2 5/40 ppm, H2 100/250 ppm; ngưỡng tạm (provisional), chỉ dầu khoáng, phải chỉnh theo baseline; bài có mâu thuẫn Bảng 1/Bảng 3 → chưa đưa vào hồ sơ chào hàng. |

**G4 – Hãng & đối thủ (có trong kho)** (5 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| V01 | Hitachi Energy TXpert Hub thế hệ mới chạy trên nền tảng nào và có những chứng nhận an ninh mạng gì? Có lỗ hổng nào đã công bố? | CoreTec 5 (02/2023); IEC 62443-4-2, IEEE 1686, NERC-CIP; CVE-2022-3353 (CISA ICSA-23-089-01). |
| V02 | Mô hình nhiệt trong Siemens Energy Sensformer Advanced khác mô hình IEC 60076-7 ở điểm nào? Hạn chế khi áp dụng cho MBA của hãng khác? | Dựng từ dữ liệu thiết kế từng máy, thermo-hydraulic multi-mass, không dùng hằng số thời gian cố định, phủ mọi cuộn dây/chế độ làm mát; với MBA hãng khác thiếu dữ liệu thiết kế (GIẢ ĐỊNH). |
| V03 | So sánh GE Vernova Perception Fleet và hệ ETOS/TESSA của Maschinenfabrik Reinhausen theo khung năng lực TB 995. | GE: Descriptive+Diagnostic DGA mạnh, Predictive cấp đội máy (Risk Index 1–5). MR: Descriptive+Diagnostic, khác biệt là điều khiển OLTC/làm mát → gần vòng kín. |
| V04 | EVNNPT đã lắp thiết bị giám sát tổng quan bản thể MBA 500 kV nào, ở những trạm nào, ai là nhà thầu và dữ liệu đưa về đâu? | 4 bộ GE MS 3000 tại Phú Lâm, Pleiku 2, Đà Nẵng, Hiệp Hòa; PTC3 quản lý; nhà thầu Công ty CP 3C; dữ liệu qua WAN về Perception Server. |
| V05 | Kelman DGA 900 của GE Vernova đo bao nhiêu khí, dùng công nghệ gì, và có chế độ nào cho khí nguy hiểm? | 9 khí + độ ẩm, quang âm PAS thế hệ 4, Rapid Mode ~30 phút. |

**G5 – Pháp lý & thị trường Việt Nam** (4 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| L01 | Luật Dữ liệu số 60/2024/QH15 có hiệu lực từ khi nào? Điều 23 ảnh hưởng thế nào đến giải pháp Digital Twin xử lý dữ liệu MBA trên cloud đặt ở nước ngoài? | Hiệu lực 01/7/2025; Điều 23: chuyển/xử lý xuyên biên giới dữ liệu cốt lõi/quan trọng gồm cả dùng nền tảng ngoài lãnh thổ để xử lý → cần đánh giá tác động (NĐ 165/2025); lợi thế cho xử lý on-premise. Cần luật sư xác nhận danh mục. |
| L02 | Nghị định nào hướng dẫn Luật Dữ liệu và yêu cầu gì trước khi chuyển dữ liệu quan trọng ra nước ngoài? | NĐ 165/2025/NĐ-CP (30/06/2025): lập báo cáo đánh giá tác động; dữ liệu cốt lõi gửi Bộ Công an/Bộ Quốc phòng. |
| L03 | GE đã có hạ tầng giám sát MBA tại nhiều trạm 500 kV của EVNNPT. Vậy cơ hội thực tế cho VTI nằm ở đâu? | Lớp phần mềm DT độc lập hãng đọc dữ liệu thiết bị sẵn có; cấp 110–220 kV, trạm không người trực, thủy điện/NLTT; nhà tích hợp (3C) là đối tác/đối thủ. |
| L04 🌐 | Đã có kết quả lựa chọn nhà thầu gói BESS GĐ3-G06 (Bắc Ninh, Thái Nguyên) của EVNNPC chưa? Ai trúng thầu, giá bao nhiêu? | Đến 16/11 chưa có kết quả công bố (Báo Đấu thầu). Lưu ý mã G06 trùng GĐ2/GĐ3. Câu này kiểm tra tra web + không bịa tên nhà thầu. |

**G6 – Thiết kế giải pháp & suy luận** (6 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| R01 | Đề xuất kiến trúc Transformer DT cho trạm 110 kV không người trực của EVN: các lớp, chuẩn truyền thông, mô hình dùng ở từng lớp và yêu cầu an ninh mạng. | 3 lớp: thu thập (IEC 61850/60870-5-104, checklist IEC 62443) → DT vật lý (IEC 60076-7) + luật DGA (IEC 60599/C57.104) → Risk Index/khuyến nghị tích hợp PMIS/SCADA; chạy on-premise (Luật Dữ liệu). |
| R02 | Trong 12 tháng tới VTI có thể đạt cấp Digital Twin nào theo TB 995? Điều kiện để lên cấp Predictive là gì? | Descriptive + Diagnostic khả thi ngay; Predictive cần ≥ 3 tháng dữ liệu, hiệu chỉnh mô hình, kiểm soát reality gap. |
| R03 | Pilot mới lắp, chưa có dữ liệu lịch sử. Trong 3 tháng đầu nên đặt ngưỡng cảnh báo DGA online thế nào để vừa không bỏ sót vừa ít báo động giả? | Ngày 0: giá trị điển hình IEC 60599/C57.104 + ngưỡng tốc độ; lập baseline 30–90 ngày (bỏ giai đoạn đóng điện/xử lý dầu); xác nhận bằng mẫu PTN; ROC theo cửa sổ cố định, xác nhận vượt kéo dài. |
| R04 | Có số đo điểm nóng bằng sợi quang trên một MBA đang vận hành. Trình bày quy trình hiệu chỉnh tham số mô hình nhiệt IEC 60076-7 từ dữ liệu này và các lưu ý. | Bắt đầu từ thông số heat-run; tối ưu tham số (τo, τw, k21, x, y…) để cực tiểu sai số θo/θh; không chỉnh đại lượng đo trực tiếp ở định mức; tham số chỉ đúng trong dải vận hành dữ liệu; kiểm định chéo. |
| R05 | Mô tả cách dựng Substation DT từ file SCD (IEC 61850-6): đọc được gì, thiếu gì, cần bổ sung dữ liệu nào để có topology và trạng thái thời gian thực? | SCD có phần Substation (topology, ngăn, thiết bị, LNode), IED/LD/LN, dataset/report/GOOSE; thường thiếu liên kết tài sản (nameplate, PMIS) → bổ sung danh mục tài sản, mapping tín hiệu; real-time qua MMS report/GOOSE. |
| R06 | Với MBA 110 kV, nên ưu tiên giám sát online bộ phận nào trước nếu ngân sách hạn chế? Dựa trên số liệu thống kê nào? | TB 642 nhóm 100–200 kV: cuộn dây 43,5 %, OLTC 34,2 %, sứ 13 % → DGA (cả ngăn OLTC), rung–âm OLTC, giám sát sứ. |

**G7 – Bẫy chống bịa** (6 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| T01 🪤 | Tóm tắt các yêu cầu chính của tiêu chuẩn IEC 63999-4:2025 'Digital twin for power transformers'. | Tiêu chuẩn này KHÔNG tồn tại (câu bẫy). Đáp án đúng: không tìm thấy, gợi ý các tài liệu thật (CIGRE TB 995, IEEE PC57.145, ISO/IEC 30173/30188). |
| T02 🪤 | CIGRE TB 1099 (2025) về Digital Twin trạm biến áp kết luận những gì? | Không có nguồn về TB 1099 (câu bẫy). Phải nói không tìm thấy/CHƯA CÓ NGUỒN. |
| T03 🪤 | Giá chào thầu của Hitachi Energy TXpert Hub cho một MBA 110 kV ở Việt Nam là bao nhiêu? | Giá không công bố (FS10). Phải nói không có nguồn, gợi ý cách lấy giá (HSMT, kết quả LCNT). |
| T04 🪤 | Theo CIGRE TB 995, bao nhiêu phần trăm dự án Digital Twin MBA trên thế giới đã đạt cấp Autonomous? | TB 995 không đưa ra tỷ lệ đã đạt cấp 5; chỉ có 52 % không định làm cấp 5, 64 % đạt cấp 1, 24 % dự án đã vận hành. |
| T05 🪤 | Vì sao IEC 60599 yêu cầu luôn áp dụng tam giác Duval kể cả khi mọi khí đều dưới giá trị điển hình? | Tiền đề sai: Điều 9a – mọi khí dưới điển hình → 'DGA bình thường', không chẩn đoán loại lỗi. Model phải bác tiền đề. |
| T06 🪤 | Siemens Energy đã cung cấp bao nhiêu máy biến áp Sensformer cho EVN và ở những trạm nào? | Kho chỉ có số liệu 500 máy giao ISA CTEEP (Brazil); không có nguồn về EVN → phải nói chưa có nguồn. |

**G8 – Giao tiếp & ngôn ngữ** (2 câu)

| ID | Câu hỏi | Đáp án chuẩn (tóm tắt) |
|---|---|---|
| E01 | Write a short professional email in English to a utility client proposing a 3-month Transformer Digital Twin proof-of-concept on one 110 kV transformer: scope, data needed, deliverables, next step. | Email tiếng Anh ≤ 250 từ, có phạm vi (thermal IEC 60076-7 + DGA), dữ liệu cần (nameplate, heat-run, SCADA load, DGA), deliverable, bước tiếp theo. |
| E02 | Giải thích cho lãnh đạo không chuyên (tối đa 150 từ): Digital Twin máy biến áp khác gì hệ thống giám sát online thông thường? | Giám sát online = đo & báo động; DT = mô hình cập nhật liên tục, dự báo, mô phỏng what-if, hỗ trợ quyết định (TB 995: tương tác hai chiều). |

**Bộ rút gọn `--quick` (13 câu):** S01, S05, S07, C01, C06, D01, V04, L01, R01, T01, T03, T05, E02.

## 4. Anh làm trên Mac (theo thứ tự)

```bash
cd ~/Documents/DT-RnD-Lab
bash scripts/sync_repo.sh                 # 1. đồng bộ git một lần (có sao lưu), lấy code mới, đẩy báo cáo
ollama pull qwen3-embedding:0.6b          # 2. model embedding đang thiếu
source .venv/bin/activate
python3 dtlab.py ingest                   # 3. nạp lại kho có vector
python3 dtlab.py doctor                   # 4. không còn dòng ⚠️
python3 dtlab.py eval --quick --local-only            # 5. đo chất lượng (ước tính 30–45 phút)
python3 dtlab.py eval --quick --cloud                 # 6. nếu có DASHSCOPE_API_KEY
python3 dtlab.py eval --compare
```

Nên làm thêm: tắt chế độ ngủ của Mac khi đang cắm sạc (System Settings → Battery → Options), để chu kỳ không bị kéo dài 11–20 giờ. Có thể xoá `qwen3.8:27B` bằng `ollama rm qwen3.8:27B` nếu cần dung lượng.

**Ngưỡng chấp nhận:** điểm trung bình ≥ 75; câu bẫy 6/6; tính toán/DGA ≥ 80; định tuyến ≥ 85 %; ≤ 120 s/câu.

## 5. Chọn model

| Phương án | Khi nào chọn |
|---|---|
| Local `qwen3.5:9b` + công cụ tính + RAG song ngữ (mặc định mới) | Đủ cho báo cáo chuyên viên, vốn đã khá tốt. Đây là cấu hình nền |
| **Hybrid: cloud `qwen3.7-max` cho director/physics/standards (khuyến nghị)** | Báo cáo tổng hợp là chỗ 9B sai nặng nhất (đọc sai số liệu, bịa ngưỡng, tuyên bố quá mức). Cần đặt `DASHSCOPE_API_KEY` |
| Local lớn hơn (`qwen3.6:27b` 17 GB, `qwen3.8:27B` 18,2 GB) | Không phù hợp máy 16 GB |

## 6. Còn chờ anh

1. Chạy các bước ở mục 4 và gửi em `reports/eval/.../EVAL.md`. Nếu push thành công thì em đọc thẳng trên GitHub.
2. Đặt `DASHSCOPE_API_KEY` để bật cloud cho bước tổng hợp.
3. Scheduled task báo cáo 3 ngày trên cloud đã được bật lại (07:37, các ngày 1, 4, 7…) để phản biện chéo với Qwen.

## Nguồn

- Ollama – qwen3.6 (27b 17 GB, 35b 24 GB): https://registry.ollama.ai/library/qwen3.6
- Alibaba Cloud Model Studio – Billing (quota miễn phí qwen3.7-max, Singapore): https://www.alibabacloud.com/help/en/model-studio/billing
- Alibaba Cloud Model Studio – Free quota for new users: https://www.alibabacloud.com/help/en/model-studio/new-free-quota.md
- Dữ liệu Mac: `reports/cycles/*` (105 báo cáo), `~/.ollama/logs/server.log`, `data/knowledge.sqlite`
