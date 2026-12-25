# Bản Cam Kết Tiền Đăng Ký Nghiên Cứu (Preregistration Document)

**Tài liệu:** `docs/prereg.md`  
**Dự án:** DT147 — Đánh giá hỗ trợ an ninh không chính thức cho người dùng gia đình  
**Chuẩn đăng ký:** Khung AsPredicted / Open Science Framework (OSF) cho Usable Security  
**Trạng thái:** COMMITTED (Cam kết cố định trước khi thực hiện Phase 6)  
**Thời gian lập:** 2026-10-26  
**Cơ sở lý thuyết:** Sein et al. (2026), *Journal of Cybersecurity*, 12(1), tyag006 [p.1–14]

---

## 1. Thông tin chung (Metadata)

- **Tên nghiên cứu:** *Đánh giá thực nghiệm có kiểm soát bộ hướng dẫn hỗ trợ an ninh mạng gia đình phân vai (Role-Aware Guide) trong bối cảnh hỗ trợ không chính thức*.
- **Người thực hiện:** Nhóm nghiên cứu kỹ thuật DT147.
- **Mục tiêu cam kết:** Khóa toàn bộ câu hỏi nghiên cứu, giả thuyết định lượng, kế hoạch lấy mẫu, phương pháp thống kê và tiêu chí nghiệm thu **trước khi tiến hành chạy ma trận thực nghiệm ở Phase 6**, nhằm ngăn chặn triệt để hành vi thiên vị chọn lọc (*cherry-picking*) hoặc khai thác dữ liệu sau khi thấy kết quả (*p-hacking*).
- **Phạm vi dữ liệu:** 100% dữ liệu thực nghiệm mô phỏng được gắn nhãn `data_origin="synthetic"` và hiệu chỉnh theo phân phối biên Bảng 5 của paper Sein et al. (2026).

---

## 2. Câu hỏi nghiên cứu (Research Questions)

- **DQ1 (Hiệu chuẩn Persona và Độ phủ Scenario):** Phân phối nhân khẩu học của các persona synthetic được sinh ra có tái tạo trung thực các phân phối biên trong Bảng 5 của paper (độ lệch $\le 1.0$ điểm phần trăm với $N=10\,000$) hay không, và danh mục 10 kịch bản có bao phủ đầy đủ các nhóm câu hỏi trọng yếu RQ1 (Q7, Q8, Q9) không?
- **DQ2 (Hiệu quả của Role-Aware Guide Variant so với Baseline Guide):** So với bộ hướng dẫn baseline (checklist/FAQ chung, không phân vai), bộ hướng dẫn biến thể cải tiến *role-aware* có giúp tăng tỷ lệ hoàn thành tác vụ (Strict Task Success) và điểm số khả dụng mô phỏng (Simulated SUS) không, và mức độ cải thiện phụ thuộc vào đặc tính persona (kỹ năng số, mức lo âu) như thế nào?
- **DQ3 (Độ bão hòa Theme định lượng và Tính ổn định qua Seed):** Cần tối thiểu bao nhiêu cuộc phỏng vấn mô phỏng để đạt điểm bão hòa theme ($\ge 95\%$ tổng số code trong codebook), và điểm bão hòa này có tái lập nhận định định tính của paper (bão hòa sau 6–7 phỏng vấn [p.4]) và ổn định qua các random seed khác nhau không?

---

## 3. Các Giả thuyết Kiểm định (Confirmatory Hypotheses)

### Giả thuyết H1: Tỷ lệ Hoàn thành Tác vụ Nghiêm ngặt (Strict Task Success)
- **H1_0 (Giả thuyết không):** Tỷ lệ thành công nghiêm ngặt của Variant không vượt trội so với Baseline:
  $$P(\text{StrictSuccess}_{\text{variant}}) \le P(\text{StrictSuccess}_{\text{baseline}})$$
- **H1_a (Giả thuyết đối):** Variant đạt tỷ lệ thành công nghiêm ngặt cao hơn có ý nghĩa thống kê so với Baseline trên các kịch bản đánh giá:
  $$P(\text{StrictSuccess}_{\text{variant}}) > P(\text{StrictSuccess}_{\text{baseline}})$$
- **Quy tắc kiểm định:** Kiểm định McNemar (cho dữ liệu nhị phân bắt cặp trên cùng persona) hoặc GEE logistic lặp lại, mức ý nghĩa $\alpha = 0.05$ (kiểm định 1 phía). Hiệu chỉnh kiểm định đa biến trên 10 kịch bản bằng thủ tục **Holm-Bonferroni step-down**.

### Giả thuyết H2: Thang đo Khả dụng Hệ thống Mô phỏng (Simulated SUS)
- **H2_0 (Giả thuyết không):** Chênh lệch điểm SUS mô phỏng trung bình giữa Variant và Baseline nhỏ hơn 5.0 điểm (ngưỡng tối thiểu có ý nghĩa thực tiễn theo Bangor et al. 2008):
  $$\mu_{\text{SUS, variant}} - \mu_{\text{SUS, baseline}} < 5.0$$
- **H2_a (Giả thuyết đối):** Variant mang lại điểm SUS mô phỏng cao hơn Baseline ít nhất 5.0 điểm:
  $$\mu_{\text{SUS, variant}} - \mu_{\text{SUS, baseline}} \ge 5.0$$
- **Quy tắc kiểm định:** Kiểm định Wilcoxon signed-rank cho dữ liệu bắt cặp, mức ý nghĩa $\alpha = 0.05$ (1 phía), kèm khoảng tin cậy Bootstrap 95% ($B=2000$ lần lấy mẫu lại có seed).

### Giả thuyết H3: Hiệu ứng Tương tác Hướng dẫn × Phân tầng Persona (Interaction Effect)
- **H3_0 (Giả thuyết không):** Mức độ gia tăng tỷ lệ thành công của Variant không phụ thuộc vào kỹ năng số hoặc mức độ lo âu của persona ($\beta_{\text{guide} \times \text{stratum}} \le 0$).
- **H3_a (Giả thuyết đối):** Mức độ hưởng lợi từ Variant lớn hơn đáng kể ở nhóm persona có kỹ năng số thấp ($\text{digital\_skill} \le 2$) hoặc mức lo âu cao ($\text{security\_anxiety} \ge 0.60$) so với nhóm kỹ năng cao:
  $$\Delta_{\text{Success}}(\text{LowSkill}) > \Delta_{\text{Success}}(\text{HighSkill})$$
- **Quy tắc kiểm định:** Hồi quy logistic hỗn hợp (Mixed-effects Logistic Regression) với biến tương tác $\text{Guide} \times \text{SkillStratum}$, kiểm định hệ số tương tác với $\alpha = 0.05$.

### Giả thuyết H4: Điểm Bão hòa Theme (Thematic Saturation)
- **H4_0 (Giả thuyết không):** Số lượng phỏng vấn cần thiết để phát hiện $\ge 95\%$ tổng số code deductive/inductive vượt quá 7 phỏng vấn, hoặc hệ số biến thiên qua các seed $CV \ge 0.20$.
- **H4_a (Giả thuyết đối):** Điểm bão hòa theme ($\ge 95\%$ code universe) đạt được trong vòng $\le 7$ cuộc phỏng vấn mô phỏng và ổn định qua $\ge 3$ random seed với $CV < 0.20$.
- **Quy tắc kiểm định:** Mô phỏng hoán vị Monte Carlo ($R=500$ lần shuffle thứ tự transcript trên mỗi seed), ghi nhận số transcript trung vị để chạm ngưỡng bão hòa.

---

## 4. Thiết kế Thí nghiệm và Ma trận Biến số

```mermaid
graph TD
    subgraph Factors["Ma trận Yếu tố Độc lập"]
        G["Guide Variants (4 mức):<br/>- Baseline Guide<br/>- Role-Aware Variant<br/>- Null Variant<br/>- Ablated Variants"]
        P["Persona Strata (N=60):<br/>- Stratified Table 5 Marginals<br/>- Role (Supporter vs Seeker)<br/>- Skill (1 to 5) & Anxiety"]
        S["Task Scenarios (10 mức):<br/>- SCN-01 to SCN-10<br/>- Mapped to Table 6 Needs"]
        SD["Random Seeds (>= 3):<br/>- Core: {13, 42, 2026}<br/>- Extended: 10 seeds"]
    end

    Factors --> ENGINE["Simulation Engine<br/>(Deterministic Rule-Based)"]
    ENGINE --> OUT["Kết quả Đầu ra:<br/>- Strict / Lenient Success<br/>- Time-on-task (s)<br/>- Error count<br/>- Simulated SUS (0-100)<br/>- Escalation appropriateness"]
```

### 4.1 Các Biến Độc lập (Independent Variables)
1. **Guide Type (Yếu tố nội đối tượng / Within-subject):**
   - `baseline`: FAQ/checklist kỹ thuật chung, không phân vai, không kịch bản giao tiếp.
   - `variant`: Role-aware guide đầy đủ (phân vai, kịch bản không phán xét, cây leo thang, checklist riêng tư, xác minh sau hỗ trợ).
   - `null_variant`: Guide đối chứng đặc biệt (cùng định dạng nhưng không có ưu thế nhận thức; dùng để kiểm tra chống kết quả dương tính giả).
   - `variant_no_scripts`, `variant_no_escalation`, `variant_no_privacy`: Các biến thể bóc tách (*ablation study*).
2. **Persona Sample (Yếu tố liên đối tượng / Between-subject):**
   - $N=60$ persona lấy mẫu phân tầng theo Bảng 5, chia đều 30 Supporter và 30 Help-Seeker.
3. **Scenarios:**
   - 10 kịch bản chuẩn tắc (SCN-01 đến SCN-10) phản ánh 10 vấn đề hàng đầu trong Bảng 6 paper.
4. **Random Seeds:**
   - Tập seed tối thiểu bắt buộc: `{13, 42, 2026}`.
   - Tập seed khuyến nghị mở rộng (10 seeds): `{13, 42, 2026, 7, 21, 99, 123, 314, 555, 777}`.

### 4.2 Các Biến Phụ thuộc (Dependent Variables)
1. **Strict Task Success (Nhị phân: 0/1):** Hoàn thành đúng 100% các bước kỹ thuật cốt lõi, không vi phạm an toàn (không lộ PIN, không trao quyền điều khiển vô điều kiện).
2. **Lenient Task Success (Nhị phân: 0/1):** Đạt được mục tiêu an toàn cơ bản hoặc leo thang kịp thời tới chuyên gia, dù có thể bỏ sót bước tối ưu hóa phụ.
3. **Simulated SUS Score (Liên tục: 0–100):** Điểm khả dụng chuẩn tắc tính theo công thức của John Brooke (1996) từ 10 câu hỏi Likert 1–5 mô phỏng.
4. **Time-on-Task (Liên tục: giây):** Tổng thời gian hoàn thành tác vụ ước tính.
5. **Procedural Error Count (Rời rạc: $\ge 0$):** Số lần gặp điểm lỗi (*failure points*) trong quá trình thực hiện.
6. **Escalation Appropriateness (Phân loại):** Leo thang đúng lúc (True Positive), Tự xử lý đúng (True Negative), Leo thang nhầm/hoảng loạn (False Positive), Không chịu leo thang khi nguy cấp (False Negative / Dangerous Delay).

---

## 5. Kế hoạch Phân tích Thống kê (Statistical Analysis Plan)

1. **Hiệu chỉnh Đa kiểm định (Multiplicity Correction):**
   - Đối với H1 trên 10 kịch bản: Áp dụng thủ tục hiệu chỉnh từng bước **Holm-Bonferroni** để kiểm soát tỷ lệ lỗi loại I trên toàn họ giả thuyết (Family-Wise Error Rate - FWER) ở mức $\alpha = 0.05$.
2. **Đo lường Kích thước Hiệu ứng (Effect Sizes):**
   - Tỷ lệ nhị phân: Tính chỉ số $h$ của Cohen ($h = 2 \arcsin \sqrt{p_1} - 2 \arcsin \sqrt{p_2}$).
   - Điểm số liên tục/thứ bậc: Tính Cliff's $\delta$ (phi tham số) và Cohen's $d$.
3. **Ước lượng Khoảng Tin cậy (Bootstrap CI):**
   - Tính khoảng tin cậy 95% bằng phương pháp Bootstrap Percentile với $B = 2000$ lần lấy mẫu lại độc lập, cố định seed cho từng phép tính.
4. **Quy tắc Xử lý Dữ liệu:**
   - Không loại bỏ bất kỳ run mô phỏng nào. Tất cả các lần chạy trong ma trận đều được ghi nhận vào `results.parquet`.
   - Nếu có run gặp lỗi kỹ thuật, ghi rõ lý do vào `log.jsonl` và báo cáo tỷ lệ thất bại kỹ thuật minh bạch.

---

## 6. Biện pháp Phòng chống Vòng lặp và Dương tính giả (Anti-Circularity Safeguards)

Để tuân thủ tuyệt đối quy tắc trung thực khoa học trong nghiên cứu mô phỏng:

1. **Chuẩn đối chứng Null Variant (Negative Control):**
   - Bắt buộc kiểm tra biến thể `null_variant`. Nếu pipeline mô phỏng cho thấy `null_variant` vượt trội có ý nghĩa so với `baseline` ($p < 0.05$), toàn bộ thí nghiệm bị hủy và phải hiệu chỉnh lại engine vì lỗi dương tính giả theo thiết kế.
2. **Phân tích Độ nhạy $\pm 20\%$ (Sensitivity Sweep):**
   - Quét lưới các tham số hành vi ($\text{base\_success}, \text{skill\_weight}, \text{anxiety\_penalty}, \text{clarity\_gain}$) trong khoảng biến thiên $\pm 20\%$. Báo cáo rõ ràng những kết luận nào bền vững (*robust*) và những kết luận nào nhạy cảm (*sensitive*) với tham số.
3. **Minh bạch về Giới hạn Mô phỏng:**
   - Báo cáo phải ghi rõ: *Các kết quả định lượng là hệ quả suy diễn logic có điều kiện từ các giả định mô hình, không phải bằng chứng thực nghiệm trên con người thật.*

---

## 7. Tiêu chí Nghiệm thu và Cổng Quyết định (Decision Gates)

| Cổng kiểm tra | Nội dung tiêu chí | Ngưỡng bắt buộc | Hành động khi không đạt |
|---|---|---|---|
| **Gate 1: Tái lập** | Chạy `make test` | 100% test xanh (51/51+ tests pass) | Dừng pipeline, sửa lỗi |
| **Gate 2: Hiệu chuẩn** | Độ lệch phân phối biên Persona $N=10\,000$ so với Table 5 | $\max |\text{diff}| \le 1.0\%$ | Hiệu chỉnh lại bảng xác suất |
| **Gate 3: Rò rỉ ID** | Kiểm tra rò rỉ ID persona giữa train/split | `verify_no_leakage()` trả về True | Ném `DataLeakageError` |
| **Gate 4: Null Control** | Kiểm định `null_variant` vs `baseline` | $p > 0.05$ (không có ý nghĩa) | Sửa logic nhận thức của engine |
| **Gate 5: Tính ổn định** | Hệ số biến thiên saturation qua $\ge 3$ seed | $CV < 0.20$ | Mở rộng số lần lặp Monte Carlo |
