# Báo cáo 3 ngày Phòng R&D (Claude) – 10/12/2026

> Chu kỳ 08–10/12/2026. Module **active**: 🧬 Digital Twin (GĐ1 – Nền tảng tri thức, ngày 30/40, chồng lấn GĐ2 – Mổ xẻ thị trường từ 07/12, ngày 4/49) và 📊 Thị trường (GĐ1 – Bản đồ khách hàng & kênh thông tin, ngày 30/51). Module **standby**: 📡 Monitoring, 🩺 Asset Health, 🔋 BESS.
> Đã đối chiếu với `CLOUD_3NGAY.md` gần nhất (16/11 – chu kỳ Claude bị gián đoạn từ 17/11 đến nay), `BAO_CAO_3_NGAY.md` của Qwen local ngày 04/12 và bản tin 08–10/12. Các tin đã đưa (Pleiku 2 DT ở mức tiêu đề, CIGRE TB 995 + khảo sát 70 chuyên gia, TB 1000 S‑BIM, EVNSPC 245 TBA 110 kV không người trực, Ô Môn – Thốt Nốt, ADB 816 triệu USD…) chỉ nhắc khi có chi tiết mới.

## Tóm tắt điều hành – điểm mới trong 3 ngày

1. **[🧬 DT / 📊 Thị trường] Làm rõ bối cảnh thí điểm DT MBA 500 kV – 900 MVA Pleiku 2 của EVNNPT:** cùng đợt công bố, EVNNPT đã có 1.110 cảm biến trên MBA/kháng >15 năm tuổi, giám sát online dầu + bản thể, camera AI/nhiệt cho sứ xuyên; kế hoạch từ 2027 gồm **môi trường dữ liệu chung (CDE) và tích hợp BIM‑GIS‑PMIS**, hợp tác USTDA, RTEi, Swedfund, IEC, ISO. **Chưa có nguồn nào nêu đơn vị thực hiện DT** → cửa sổ tiếp cận vẫn mở. [W1][W2]
2. **[🧬 DT – Mô hình vật lý] Có tài liệu "thật" đầu tiên về hiệu chỉnh mô hình nhiệt IEC 60076‑7 từ số đo hiện trường (SP Energy Networks, miễn phí):** tối ưu Δθor và τo bằng bình phương tối thiểu; τo từ 210 lên **388 phút**; sai số hot‑spot vẫn tới **+6,3/−14,8 °C**, khuyến nghị dự phòng **8,5 °C**. Kèm thư viện mã nguồn mở **transformer-thermal-model** (Alliander, MPL‑2.0, v0.6.0 04/2026) – nền tảng có sẵn cho prototype. [W3][W4]
3. **[🧬 DT – Benchmark] Hai mốc tham chiếu châu Á mới:** KEPCO chuyển giao phương pháp đánh giá tài sản từ hệ SEDA (77 lần ngăn sự cố đến 2025) vào nền tảng **TESSA APM 2.0** của Reinhausen; State Grid vận hành hệ **chủ động ngăn sự cố MBA** tại TBA UHV Tianjin South (33 hệ thử 3 năm, 0 lần tác động nhầm qua >1,8 triệu phép thử nhiễu, áp dụng từ 110 kV). → Đối thủ quốc tế đang đóng gói "phương pháp utility đã kiểm chứng" thành sản phẩm. [W13][W14]
4. **[🧬 DT – Tiêu chuẩn/OT] IEC 62351 cập nhật 2026:** IEC 62351‑8 Ed.2 (RBAC, tách khỏi mô hình dữ liệu IEC 61850, thêm LDAP, định nghĩa sự kiện an ninh) và EN IEC 62351‑7:2026 (đối tượng NSM giám sát sức khỏe mạng/IED, có MIB SNMP). Ảnh hưởng trực tiếp tới cách nền tảng DT của VTI truy cập IED trong trạm. [W11][W12]
5. **[🧬 DT – Kiến trúc] Bài học châu Âu:** báo cáo DSO4DT D3.1 kết luận DT lưới điện EU còn "rất sớm", rào cản là dữ liệu phân mảnh, silo IT–vận hành, chưa rõ cơ chế thu hồi chi phí; khuyến nghị **"DT là lớp tích hợp, không phải công cụ"**, đi theo use case. Khớp với định hướng "Integration Layer" đang chờ anh duyệt. [W9][W10]

## Mới nghiên cứu / bổ sung theo từng module

### 🧬 Digital Twin ngành điện

**Giai đoạn:** GĐ1 – Nền tảng tri thức (11/11 → 20/12), ngày 30/40, tiến độ ước ~55% (16/11: ~18%; phần lớn bù bằng bản tin hằng ngày và báo cáo W49). GĐ2 – Mổ xẻ thị trường đã mở 07/12 (ngày 4/49), ~5%. Còn thiếu để đóng GĐ1: bảng ánh xạ tín hiệu → LN IEC 61850‑90‑3, "DGA alarm policy" bản nháp, kiến trúc tham chiếu 1 trang.

**Chuyên viên Mô hình vật lý thiết bị (physics)**
- *Hiệu chỉnh IEC 60076‑7 từ dữ liệu thực – SP Energy Networks, Flexible Networks (TN SP/LCNF‑FN/TR/2015‑004A, 06/2015, tác giả Ian Elders – Strathclyde)* [W3]:
  - Thí nghiệm chuyển tải làm MBA trung gian vượt định mức; ghi tải/nhiệt mỗi 10 phút; nhiệt dầu suy ngược từ nhiệt cuộn dây.
  - Chỉ tối ưu 2 tham số (Δθor, τo) bằng tổng bình phương sai số; Δθhr chỉnh theo hệ số hot‑spot vì không đo trực tiếp được.
  - Kết quả: Δθor 52 → 44,3 ± 2,7 °C; Δθhr 26 → 19,5 °C; **τo 210 → 388 phút**. Mô hình nóng lên đúng tốc độ nhưng **nguội quá nhanh** (không mô tả được nhiệt tích trong lõi).
  - Sai số hot‑spot +6,3/−14,8 °C, dầu +5,8/−6,9 °C → đề xuất **biên an toàn 8,5 °C** cho giới hạn nhiệt.
  - Ý nghĩa cho VTI: (i) với trạm 110 kV chỉ có nhiệt dầu đỉnh + dòng tải, hiệu chỉnh 2 tham số là khả thi; (ii) mục tiêu "±5 °C" trong báo cáo Qwen 04/12 là **chưa có cơ sở** nếu không có cảm biến quang hot‑spot – nên đặt mục tiêu theo dải (dầu ±5 °C, hot‑spot kèm biên an toàn); (iii) cần dữ liệu FAT heat‑run để chốt Δθhr.
- *Thư viện `transformer-thermal-model` (Alliander, MPL‑2.0)* [W4]: mô hình top‑oil/hot‑spot theo IEC 60076‑7 cho MBA lực, phân phối, 3 cuộn dây; có hiệu chỉnh hệ số hot‑spot, tính lão hóa theo mục 6.3, nhận đầu vào là chuỗi nhiệt dầu đỉnh đo được; v0.4.0 (11/2025) → v0.6.0 (21/04/2026). Đề xuất dùng làm "động cơ vật lý" cho prototype thay vì tự viết lại (xem Quyết định #2).
- *Das & Grisaru – "Beyond fixed limits", Part II (Transformers Magazine Vol.13 Iss.4, 28/09/2026)* [W5]: phần tính **ROC chống nhiễu** dựa trên IEC 60599, IEEE C57.104‑2019, CIGRE TB 403/771/783 đã xuất bản; trang tin không nêu chi tiết công thức, bản PDF cần đăng ký tài khoản (có gói miễn phí). Đây là mảnh còn thiếu để soạn "DGA alarm policy" (kế hoạch từ 16/11).

**Chuyên viên Substation DT (trạm 110 kV)**
- *IEEE P3575* (Digital Twin Substation, Part 1, TBA AC/DC >110 kV): vẫn ở trạng thái Active PAR (13/02/2025), WG "DTS", **chưa có bản nháp/ballot công khai** – không thể dùng làm căn cứ HSMT trong 2027. [W7]
- *Mô hình dữ liệu trạm cho DT (Bentley, 26/05/2026)* [W8]: CIM mạnh về ngữ nghĩa/topology nhưng thiếu hình học, P&C, thi công; IFC (ISO 16739) mạnh về hình học nhưng yếu về hệ thống điện cao áp → đề xuất kiến trúc phân lớp CIM + IFC với định danh chung, chuyển từ "theo dự án" sang "theo tài sản". Bài không nhắc IEC 61850 – nghĩa là lớp SCL/SCD vẫn là khoảng trống mà VTI phải tự nối (SCD → topology điện → CIM).
- Liên hệ thực tế: EVNNPT định hướng **BIM‑GIS‑PMIS + CDE** từ 2027 [W1] và CIGRE TB 1000 (S‑BIM, đã đưa bản tin 10/12) → Substation DT của VTI nên có cổng nhập/xuất với PMIS và mô hình BIM, không chỉ SCD.

**Khối dùng chung – Tiêu chuẩn & Kiến trúc**
- Chương sách "Introduction to Digital Twins for the Smart Grid" (McMaster, Elsevier 2026, arXiv 2602.14256): nhận xét ISO 23247 thiên về sản xuất, **thiếu VVUQ** – củng cố lựa chọn bám CIGRE TB 995 + VVUQ thay vì khung sản xuất. Không có nội dung IEC 61850. [W19]

**Khối dùng chung – Dữ liệu & AI**
- Từ [W3]: lỗi "nguội quá nhanh" là sai số có cấu trúc → lớp ML (residual learning) nên học phần dư của mô hình vật lý ở pha giảm tải; bổ sung bước 2 của "cold‑start ladder": tháng 1 = hiệu chỉnh Δθor/τo bằng thư viện Alliander [W4]; ≥ tháng 3 = mô hình lai.
- Bài học châu Âu [W10]: ưu tiên quản trị dữ liệu và tính nhất quán mô hình trước thuật toán; DSO nhỏ nên dùng nền tảng chung → luận điểm bán hàng cho các PC/TCT Điện lực.

**Khối dùng chung – OT/IoT & An ninh mạng**
- **IEC 62351‑8:2026 Ed.2** (hiệu lực 22/07/2026): RBAC cho người dùng, hệ thống tự động, ứng dụng; bỏ ánh xạ quyền gắn riêng IEC 61850; thêm "operationSet", profile LDAP, sự kiện an ninh đẩy sang giám sát theo IEC 62351‑14/‑7. [W11]
- **EN IEC 62351‑7:2026** (dựa trên IEC 62351‑7:2025): đối tượng NSM giám sát sức khỏe mạng/IED/RTU/DER, hỗ trợ IEC 61850, IEC 60870‑5‑104, DNP3; thêm mô hình UML và MIB SNMP. [W12]
- Ý nghĩa: gateway DT của VTI nên (i) truy cập IED bằng vai trò "chỉ đọc" theo RBAC, (ii) xuất sự kiện NSM/SNMP sang SOC của EVN – điểm cộng khi EVN đang lập vị trí kỹ sư SOC trực ca (Thông tư BCT về thời giờ làm việc ngành điện, hiệu lực 18/01/2027, có nêu kỹ sư SCADA/SOC). [W20]

**Khối dùng chung – Benchmark**
- **KEPCO × Reinhausen** (ký 20/05/2026): chuyển giao phương pháp chẩn đoán từ SEDA (Substation Equipment Diagnosis & Analysis, chạy từ 2021; 77 lần ngăn sự cố đến 2025, 16 năm 2024, 17 năm 2025) vào TESSA APM 2.0; hai bên nói rõ "không phải pilot". [W13]
- **State Grid – Tianjin South UHV** (07/2026): hệ phát hiện phóng điện bất thường bên trong MBA và **tự cắt máy** trước khi cháy nổ; 31 đơn vị, 5 năm phát triển; 33 hệ thử 3 năm không tác động nhầm. Đây là cấp "Autonomous" (TB 995) đầu tiên có số liệu vận hành mà phòng ghi nhận – nhưng nguồn là báo chí, chưa có bài kỹ thuật. [W14]

**Trả lời câu hỏi nghiên cứu (cập nhật)**
- *Kiến trúc cho trạm 110 kV không người trực:* bổ sung lớp an ninh (RBAC 62351‑8, NSM 62351‑7) và lớp tích hợp PMIS/BIM vào kiến trúc 3 lớp đã đề xuất.
- *Mức DT trong 12 tháng:* giữ nhận định Descriptive + Diagnostic ngay khi pilot; Predictive về nhiệt dầu khả thi sau hiệu chỉnh (≈1 tháng dữ liệu có tải cao), hot‑spot vẫn phải kèm biên an toàn nếu không có cảm biến quang.

### 📊 Thị trường, Đấu thầu & Cơ hội VTI

**Giai đoạn:** GĐ1 – Bản đồ khách hàng & kênh thông tin (11/11 → 31/12), ngày 30/51, tiến độ ước ~50%. Đã có hồ sơ EVNNPT (Đức Hòa, PTC2, Pleiku 2, trung tâm giám sát B01–B04), EVNSPC, EVNCPC, PV Power; còn thiếu EVNNPC, EVNHANOI, EVNHCMC và danh sách đầu mối.

**Chuyên viên Phân tích đấu thầu**
- Rà Báo Đấu thầu (EVNNPT, 19/11 → 08/12): chỉ có gói xây lắp đường dây/TBA (Gói 15 ĐZ 220 kV Phong Thổ – Than Uyên: liên danh Việt Á – Alphanam E&C bị loại vì thu hẹp bảo lãnh dự thầu; khởi công TBA 500 kV Nam Định). **Không thấy gói giám sát online/DT nào mới** trong 3 ngày. [W16]
- *PV Power – NMĐ Cà Mau 2 (bảng chào phạm vi, 2026)* – lần đầu đọc được yêu cầu kỹ thuật: 2 bộ chẩn đoán dầu đo **H₂ 25–5000 ppm (±25 ppm) + độ ẩm (±2%)**, IP66/67, ăn mòn C5, Modbus RTU/TCP, DNP3, IEC 61850; 2 bộ thở tự sấy theo **IEC 60076‑22‑7**; phần mềm bản quyền trọn đời; thiết bị sản xuất từ 2025, cam kết tuổi thọ 15 năm. Hạn chào giá vẫn không ghi trong file. → Mẫu cấu hình "H₂ + ẩm + breather" cho nhà máy điện, VTI nên có sẵn gói chào tương ứng. [W17]

**Chuyên viên Theo dõi đối thủ & đối tác**
- Reinhausen nay có "phương pháp KEPCO" trong TESSA APM 2.0 → khi chào DT/APM tại EVN, đối thủ có thể dẫn chứng utility châu Á; VTI cần case Việt Nam riêng. [W13]
- Pleiku 2: chưa tìm thấy nguồn nêu hãng cung cấp hệ giám sát MBA hiện hữu hay đơn vị làm DT – CHƯA CÓ NGUỒN, cần hỏi PTC3. [W1][W2]

**Khối dùng chung – Thị trường VN (vn_market)**
- EVNNPT (Tiền Phong): thử nghiệm công cụ AI nội bộ (Clex, Automagi Ins), trợ lý ảo; 179/179 TBA 220 kV thao tác xa, thử thao tác xa 13 TBA 500 kV; B01–B04 kết nối 205/223 TBA. Từ 2027: hoàn thiện trung tâm giám sát, CDE, BIM‑GIS‑PMIS, kết nối CSDL ngành. [W1]
- EVNSPC (Báo Đấu thầu, 23/11): giai đoạn 2027–2030 theo hướng "Một hạ tầng – Một cơ sở dữ liệu"; đã có AI phân tích DGA và nhận dạng PD cho MBA 110 kV triển khai toàn TCT. → Với EVNSPC, VTI không nên chào "AI DGA" đơn lẻ mà chào lớp DT/Risk Index dùng chung CSDL. [W18]

## Tài liệu nên bổ sung vào kho

| # | Tài liệu | Thư mục | Truy cập |
|---|---|---|---|
| 1 | SP Energy Networks – Technical Note on Calibration of IEC 60076‑7 Model (2015) | 05_papers | Miễn phí – [W3] |
| 2 | Alliander `transformer-thermal-model` (mã nguồn + tài liệu) | 05_papers / prototype | Miễn phí, MPL‑2.0 – github.com/alliander-opensource/transformer-thermal-model [W4] |
| 3 | Das & Grisaru – Beyond fixed limits Part II (Transformers Magazine 09/2026) | 02_cigre_ieee | Cần đăng ký tài khoản (có gói miễn phí) – [W5] |
| 4 | DSO4DT D3.1 "State of Digital Twins for the Electricity Grid Across Europe" (v1.1, 05/2026) | 05_papers | Miễn phí – [W10] |
| 5 | DSO Entity/ENTSO‑E – TSO‑DSO Technical Report "Use cases digital twin solutions" (30/01/2026) | 05_papers | Miễn phí – [W9] |
| 6 | IEC 62351‑8:2026 Ed.2 (RBAC) | 01_standards | Trả phí – 573,57 € (gồm VAT, EVS) [W11] |
| 7 | EN IEC 62351‑7:2026 (NSM) | 01_standards | Trả phí – 39,68 € (bản EVS‑EN, gồm VAT) [W12] |
| 8 | Bentley – substation data model (CIM + IFC) | 03_vendor | Miễn phí – [W8] |

## Cơ hội & tin đáng chú ý cho VTI

1. **[🧬 DT / 📊] Pleiku 2 (EVNNPT – PTC3):** chưa có đơn vị thực hiện được công bố; nội dung kế hoạch 2027 (CDE, BIM‑GIS‑PMIS, hợp tác IEC/ISO) cho thấy EVNNPT sẽ ưu tiên giải pháp **mở, theo chuẩn**. VTI nên đến với đề xuất "DT theo 5 cấp TB 995 + VVUQ + IEC 61850/62351", nhấn khả năng tích hợp PMIS. [W1][W2]
2. **[📊 / 📡] PV Power Cà Mau 2:** yêu cầu kỹ thuật đã rõ (H₂ + ẩm + breather IEC 60076‑22‑7) – nếu chưa đóng, đây là gói nhỏ chốt nhanh. [W17]
3. **[🧬] Sản phẩm hóa nhanh lớp nhiệt:** dùng thư viện Alliander + quy trình SPEN để có demo "MBA 110 kV ảo tự hiệu chỉnh" trong GĐ3, rút ngắn 4–6 tuần tự viết mô hình (ước lượng nội bộ, chưa kiểm chứng). [W3][W4]
4. **[🧬 / 🔋 standby] An ninh mạng:** EVN đang lập kỹ sư SOC trực ca → tính năng xuất sự kiện NSM (62351‑7) là điểm khác biệt khi chào cả DT lẫn EMS BESS. [W12][W20]

## Rủi ro, mâu thuẫn & điều cần kiểm chứng

1. **Báo cáo Qwen local 04/12 cần xem là CHƯA KIỂM CHỨNG:** ghi ngày "15/12/2026" (sai), chạy cả 3 module đang standby, danh sách nguồn web phần lớn rác (xổ số, súng, bóng đá…), và có nhận định không nguồn hợp lệ: ngưỡng TAI 30/70%, "OLTC + sứ chiếm >95% sự cố TBA", "TDLAS là giải pháp tối ưu", "DGA online chỉ ±15% ở >10 ppm". Không đưa các nhận định này vào hồ sơ chào hàng cho đến khi có nguồn.
2. **Gián đoạn chu kỳ Claude 17/11 → 09/12:** không có `CLOUD_3NGAY.md` trong 24 ngày; các kế hoạch 17–19/11 (DGA alarm policy, pipeline SCD → topology, checklist IEC 62443) chưa được thực hiện.
3. **Pleiku 2:** mọi nguồn đều là báo chí, không có văn bản EVNNPT; quy mô, mốc thời gian và hình thức lựa chọn đơn vị (nghiên cứu KHCN hay đấu thầu) **chưa có nguồn**.
4. **Tianjin South:** số liệu "0 tác động nhầm / 1,8 triệu phép thử" từ báo chí Trung Quốc, chưa có bài kỹ thuật; không dùng làm cam kết hiệu năng.
5. **MPL‑2.0 (Alliander):** là copyleft mức file – sửa file gốc phải công bố phần sửa; dùng như thư viện thì không ảnh hưởng mã VTI. Cần pháp chế xác nhận trước khi đưa vào sản phẩm thương mại.
6. **Tài liệu SPEN là từ 2015, MBA phân phối 33/11 kV** – phương pháp chuyển được, con số tham số thì không.

## Quyết định cần anh Khương duyệt

1. **Tiếp cận EVNNPT về Pleiku 2 trong tháng 12:** giao em soạn one‑pager 3–4 trang (DT 5 cấp TB 995, VVUQ, IEC 60076‑7/60599, IEC 61850 + 62351, tích hợp PMIS) trước 15/12; anh chọn đầu mối liên hệ (Ban Kỹ thuật/KHCN EVNNPT hoặc PTC3).
2. **Dùng thư viện Alliander (MPL‑2.0) làm lõi mô hình nhiệt cho prototype**, kèm điều kiện pháp chế rà license.
3. **Kích hoạt 📡 Monitoring từ 14/12** (đề xuất lần 3): GĐ1 theo lịch đã chạy từ 15/11; có đầu vào cụ thể (PV Power CM2, EVNSPC AI PD/DGA, State Grid chủ động ngăn sự cố, Das & Grisaru Part II).
4. **Xử lý pipeline Qwen local:** chỉ chạy module có status active, chặn nguồn web ngoài danh sách `web_sources.yaml`, và gắn nhãn "chưa kiểm chứng" cho `BAO_CAO_3_NGAY.md` 04/12.
5. **Mua tài liệu:** IEC 62351‑7 (≈40 €) duyệt ngay; IEC 62351‑8 (≈574 €) để sau khi có dự án cụ thể. Lặp lại đề xuất chu kỳ 16/11 về 8 bài CIGRE + ISO/IEC 30188 (chưa có phản hồi).

## Kế hoạch 3 ngày tới (11–13/12/2026)

**🧬 Digital Twin**
- *physics:* đăng ký Transformers Magazine, đọc Part II, hoàn thành bản nháp "DGA alarm policy" MBA 110 kV (baseline + ROC + 2 mức ngưỡng), đối chiếu IEEE C57.104‑2019; chạy thử thư viện Alliander với một tải giả lập 110 kV, 63 MVA.
- *substation:* phác thảo luồng dữ liệu SCD → topology → CIM ↔ PMIS/BIM; tìm SCD mẫu công khai (OpenSCD).
- *standards:* bảng ánh xạ tín hiệu MBA → LN (SIML, SPDC, STMP, YPTR) bản 0.1; theo dõi IEC 61850‑90‑3, IEEE PC57.145/P3575.
- *data_ai:* viết "cold‑start ladder" 1 trang có bước hiệu chỉnh SPEN.
- *ot_cyber:* checklist kết nối DT theo IEC 62443 + 62351‑8 (vai trò chỉ đọc) + 62351‑7 (NSM).
- *benchmark:* bảng so sánh utility: KEPCO SEDA, State Grid Tianjin South, POWERGRID, PG&E–Camlin, TenneT/Statnett.

**📊 Thị trường**
- *tender_analyst:* rà muasamcong/Báo Đấu thầu các gói giám sát online, SCADA, BESS 10/12 → 31/12; xác nhận tình trạng chào giá Cà Mau 2.
- *competitor_watch:* tìm nhà cung cấp hệ giám sát MBA hiện có tại Pleiku 2; hồ sơ Reinhausen TESSA APM tại Đông Nam Á.
- *vn_market:* lập danh sách đầu mối kỹ thuật EVNNPT/PTC3, EVNSPC; hồ sơ EVNNPC và EVNHANOI để hoàn tất bản đồ khách hàng trước 31/12.

## Nguồn

- [W1] Tiền Phong – EVNNPT tạo đột phá từ khoa học công nghệ và chuyển đổi số – https://tienphong.vn/evnnpt-tao-dot-pha-tu-khoa-hoc-cong-nghe-va-chuyen-doi-so-post1895567.tpo
- [W2] Nhân Dân – EVNNPT đẩy mạnh ứng dụng KHCN, chuyển đổi số (08/12/2026) – https://nhandan.vn/evnnpt-day-manh-ung-dung-khoa-hoc-cong-nghe-chuyen-doi-so-post1008151.html
- [W3] SP Energy Networks – Technical Note on Calibration of IEC 60076‑7 Model – https://www.spenergynetworks.co.uk/userfiles/file/TechnicalNoteOnCalibrationOfIEC60076_7Model30.pdf
- [W4] PyPI – transformer-thermal-model (Alliander) – https://pypi.org/project/transformer-thermal-model/0.4.0/
- [W5] Transformers Magazine – Beyond fixed limits, Part II – https://transformer-magazine.com/news/beyond-fixed-limits-baseline-driven-trend-focused-online-dga-alarm-strategy-part-ii/
- [W7] IEEE SA – P3575 – https://standards.ieee.org/ieee/3575/11942/
- [W8] Bentley – Why your substation data model is holding you back – https://www.bentley.com/en/blog/why-your-substation-data-model-is-holding-you-back-and-what-to-do-about-it/
- [W9] ENTSO‑E – Joint report on TSO‑DSO digital twin use cases – https://www.entsoe.eu/news/2026/01/30/joint-report-on-tso-dso-digital-twin-use-cases/ (PDF: https://eudsoentity.eu/wp-content/uploads/2026/01/260130_JTF_TSO-DSO_Technical_Report_Use_cases_digital_twin_solutions_v3.pdf)
- [W10] DSO Entity – State of Digital Twins for the Electricity Grid Across Europe (D3.1) – https://eudsoentity.eu/wp-content/uploads/2026/07/StateofDigitalTwins_submission.pdf
- [W11] EVS – IEC 62351‑8:2026 – https://www.evs.ee/et/iec-62351-8-2026
- [W12] EVS – EVS‑EN IEC 62351‑7:2026 – https://www.evs.ee/et/evs-en-iec-62351-7-2026
- [W13] Reinhausen – KEPCO and Reinhausen agree on technology transfer in asset evaluation – https://www.reinhausen.com/newsroom/news/kepco-and-reinhausen-agree-on-technology-transfer-in-asset-evaluation
- [W14] ECNS – China deploys transformer fault-prevention technology at UHV substation (08/07/2026) – https://www.ecns.cn/m/news/society/2026-07-08/detail-ihfhemcv3612852.shtml
- [W15] CIGRE ELECTRA 347 – TB 995 Digital twins for power transformers – https://electra.cigre.org/347-august-2026/technical-brochures/digital-twins-for-power-transformers-concept-and-future-perspectives
- [W16] Báo Đấu thầu – chủ đề EVNNPT – https://baodauthau.vn/tu-khoa/evnnpt-tag19414.html ; Gói 15 Phong Thổ – Than Uyên – https://baodauthau.vn/goi-thau-duong-dien-189-ty-dong-tai-evnnpt-lien-danh-viet-a-alphanam-ec-mac-loi-thu-hep-bao-lanh-du-thau-post214293.html
- [W17] PV Power – Bảng chào giá giám sát khí MBA NMĐ Cà Mau 2 – https://pvpower.vn/pow-media/uploads/2026/dinh-kem-moi-chao-gia-giam-sat-khi-mba-cm2.pdf
- [W18] Báo Đấu thầu – EVNSPC hướng tới doanh nghiệp số thông minh (23/11/2026) – https://baodauthau.vn/evnspc-huong-toi-doanh-nghiep-so-thong-minh-post213529.html
- [W19] arXiv 2602.14256 – Introduction to Digital Twins for the Smart Grid – https://arxiv.org/pdf/2602.14256
- [W20] Cổng TTĐT Chính phủ – Thông tư BCT về thời giờ làm việc, nghỉ ngơi ngành điện (11/2026) – https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/11/75-bct.signed.pdf
