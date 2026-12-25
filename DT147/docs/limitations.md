# Báo Cáo Chi Tiết Hạn Chế Của Bài Báo Gốc và Chiến Lược Xử Lý (Limitations L1–L9)

Tài liệu này ghi nhận toàn diện 9 hạn chế phương pháp luận, sai lệch nội bộ và khoảng trống nghiên cứu của bài báo nền tảng (*Sein et al., 2026, Journal of Cybersecurity*), cùng giải pháp kỹ thuật tương ứng được triển khai trong dự án **DT147**.

---

## Bảng Tổng Hợp Hạn Chế L1–L9

| Mã | Tên Hạn Chế | Phân Loại | Vị Trí Bằng Chứng | Cách Dự Án DT147 Xử Lý |
|---|---|---|---|---|
| **L1** | Mẫu thuận tiện, thiên lệch học vấn cao & người trẻ | Lấy mẫu & Nhân khẩu học | Trang 5, 14 [p.5, 14] | Persona synthetic phân tầng (stratified sampling); báo cáo theo từng stratum. |
| **L2** | Chỉ đo lường nhận thức tự báo cáo, thiếu hành vi thực tế | Đo lường & Tính hợp lệ | Trang 14 [p.14] | Xây dựng mô phỏng tương tác hành vi (task success, số lỗi, thời gian), gắn nhãn `synthetic`. |
| **L3** | Thematic analysis thiếu inter-coder reliability, bão hòa định tính | Phân tích định tính | Trang 4 [p.4] | Tính toán chỉ số Cohen's $\kappa$ giữa 2 bộ mã hóa; mô phỏng đường cong saturation định lượng. |
| **L4** | Chỉ phỏng vấn caregivers, bỏ qua góc nhìn help-seekers | Phạm vi đối tượng | Trang 3–4 [p.3–4] | Xây dựng persona và kịch bản cho cả Supporter và Help-seeker; nêu giới hạn ngoại suy sang Việt Nam. |
| **L5** | Không hiệu chỉnh đa so sánh; ANOVA trên Likert mã hóa số | Thống kê | Bảng 7, Bảng 9 [p.6, 9, 11] | Bổ sung hiệu chỉnh Holm/FDR; dùng kiểm định phi tham số/ordinal và Bootstrap 95% CI. |
| **L6** | Không đánh giá can thiệp dù khuyến nghị cẩm nang an ninh | Khoảng trống can thiệp | Trang 14 [p.14] | Đóng góp riêng cốt lõi: Thiết kế Baseline Guide vs. Role-aware Guide và đánh giá thực nghiệm. |
| **L7** | Sai lệch nội bộ và lỗi in ấn số liệu trong bài báo | Toàn vẹn dữ liệu | Bảng 4, 5, 6, Trang 6, 7, 8 | Lưu vết minh bạch giá trị in và giá trị chuẩn hóa; không sửa ngầm; cung cấp cờ cấu hình. |
| **L8** | Chỉ ngôn ngữ Estonia, loại trừ trẻ em, chưa xét AI/LLM | Giới hạn ngoại cảnh | Trang 14 [p.14] | Nêu rõ giới hạn bối cảnh; đưa trợ lý LLM/AI vào phần thảo luận mở rộng. |
| **L9** | Dữ liệu khảo sát thô và transcript không công khai | Tính minh bạch dữ liệu | Toàn bộ paper & supplementary | Tái lập dựa trên phân phối biên tổng hợp công bố; tạo synthetic microdata có kiểm chứng. |

---

## Phân Tích Chi Tiết Từng Hạn Chế

### L1: Mẫu tiện lợi, thiên lệch học vấn cao và người trẻ tuổi
- **Bằng chứng từ Paper:** 
  - Tác giả tự thừa nhận tại trang 14: *"This study’s quantitative approach and self-reported data from a convenience sample present inherent limitations. As noted in our results, the sample showed a skew toward higher-educated, employed individuals, with approximately two-thirds holding higher education degrees and 65% being employed."* [p.14].
  - Bảng 5 [p.7] cho thấy $66.46\%$ có trình độ đại học trở lên (Higher education), $65.84\%$ đang đi làm, và nhóm 18–24 tuổi chiếm đến $26.09\%$ tổng số mẫu.
- **Rủi ro phương pháp luận:** Kết quả khảo sát có thể phóng đại mức độ am hiểu về an ninh mạng so với toàn thể dân số phổ thông và người cao tuổi.
- **Cách dự án DT147 xử lý:**
  - Bộ sinh persona (`src/dt147/personas/generator.py`) thực hiện lấy mẫu phân tầng có chủ đích (stratified sampling).
  - Kết quả đánh giá mô phỏng được báo cáo chi tiết theo từng phân tầng (*stratum*): theo kỹ năng số (Digital Skill 1–5), nhóm tuổi, và mức độ tin cậy, thay vì chỉ báo cáo giá trị trung bình gộp.

---

### L2: Chỉ tự báo cáo nhận thức và ý định, thiếu đo lường hành vi thật
- **Bằng chứng từ Paper:**
  - Bài báo sử dụng câu hỏi khảo sát dạng *"Tôi sẽ hỏi ngay"* hoặc *"Tôi sẽ tự tìm kiếm"* (Q7–Q9) và câu hỏi hồi tưởng (Q22). Bài báo không tổ chức usability testing, không có kịch bản thao tác kỹ thuật, không ghi nhận thời gian thực hiện, và không có chỉ số đo lường hiệu quả hành vi thật (*behavioral efficacy*) [p.6, 14].
- **Rủi ro phương pháp luận:** Hiện tượng thiên lệch tự báo cáo (*self-report bias*) và khoảng cách giữa nhận thức với hành động thực tế (*cybersecurity paradox*: nhận thức an ninh không đồng nghĩa với hành vi an toàn) [p.14].
- **Cách dự án DT147 xử lý:**
  - Thiết kế môi trường mô phỏng Usability (`src/dt147/simulation/`): đo lường trực tiếp tỷ lệ hoàn thành tác vụ (Task Success Strict/Lenient), số bước sai sót (Error Count), thời gian hoàn thành (Time-on-task), và điểm số SUS mô phỏng (Simulated SUS).
  - Toàn bộ dữ liệu này được gắn nhãn minh bạch là `synthetic` và được kiểm định độ nhạy với các giả định tâm lý học nhận thức.

---

### L3: Thematic Analysis thiếu Inter-coder Reliability và Bão hòa định tính
- **Bằng chứng từ Paper:**
  - Trang 4 [p.4] ghi rõ: 2 tác giả (K.S. và T.M.) tự mã hóa độc lập rồi họp thảo luận để thống nhất; **hoàn toàn không tính toán chỉ số thỏa thuận liên người đánh giá** (như Cohen's $\kappa$ hay Krippendorff's $\alpha$).
  - Điểm bão hòa chủ đề (*saturation*) chỉ được tuyên bố định tính: nhận thấy các mẫu hình lặp lại ở người thứ 6 và người thứ 7 xác nhận, mà không có bất kỳ đường cong định lượng nào [p.4].
- **Rủi ro phương pháp luận:** Nguy cơ thiên lệch chủ quan của người mã hóa (*confirmation bias*) và bão hòa giả do số lượng mẫu phỏng vấn quá nhỏ ($n=7$).
- **Cách dự án DT147 xử lý:**
  - Xây dựng module `src/dt147/analysis/thematic.py` triển khai 2 bộ mã hóa độc lập (Coder 1: Rule-based keyword matching; Coder 2: Semantic embedding / TF-IDF) và tính toán chỉ số **Cohen's $\kappa$**.
  - Xây dựng module `src/dt147/analysis/saturation.py` mô phỏng đường cong tích lũy mã mới theo số lượng transcript (Monte Carlo permutation $\ge 100$ lần qua nhiều seeds), xác định ngưỡng bão hòa với khoảng tin cậy thống kê.

---

### L4: Chỉ phỏng vấn người hỗ trợ (Caregivers), bỏ qua Help-Seekers
- **Bằng chứng từ Paper:**
  - Mẫu phỏng vấn bán cấu trúc giai đoạn 1 chỉ gồm 7 caregivers đang đi làm, tuyển chọn qua mối quan hệ cá nhân của tác giả; hoàn toàn không có cuộc phỏng vấn chuyên sâu nào với người nhận hỗ trợ (*caregivees*) [p.3–4].
- **Rủi ro phương pháp luận:** Bức tranh về rào cản tâm lý (sợ làm phiền, xấu hổ, cảm giác bị kiểm soát) bị nhìn nhận phiến diện qua lăng kính của người giúp đỡ, thay vì trải nghiệm thực tế của người đi xin giúp.
- **Cách dự án DT147 xử lý:**
  - Mô hình hóa đối xứng cả 2 vai trò: Persona `supporter` và Persona `help_seeker`.
  - Thiết kế kịch bản giao tiếp tương hỗ, đồng thời nêu rõ giới hạn khi ngoại suy văn hóa từ Estonia (xã hội số hóa cao, văn hóa Bắc Âu độc lập) sang bối cảnh gia đình truyền thống tại Việt Nam.

---

### L5: Không hiệu chỉnh đa so sánh và vi phạm giả định ANOVA
- **Bằng chứng từ Paper:**
  - Bảng 7 [p.9]: Thực hiện 132 phép kiểm định Chi-square ($22 \text{ mục câu hỏi} \times 6 \text{ biến độc lập}$) nhưng không sử dụng hiệu chỉnh sai số gia đình loại I (*family-wise error rate*) hay FDR.
  - Bảng 9 [p.11]: Chạy kiểm định tham số ANOVA một nhân tố trên biến phụ thuộc là thang Likert mã hóa số (Q22: 1–3, Q23: 1–5). Dữ liệu thứ bậc dạng này có phân phối lệch và các ô mẫu nhỏ (ví dụ nhóm khác giới tính $n=2$, nhóm học vấn tiểu học $n=1$), vi phạm giả định phân phối chuẩn và phương sai đồng nhất.
- **Rủi ro phương pháp luận:** Tỷ lệ dương tính giả (*false discovery rate*) rất cao trong các phát hiện thống kê có ý nghĩa.
- **Cách dự án DT147 xử lý:**
  - Áp dụng phương pháp hiệu chỉnh **Holm-Bonferroni** và **FDR (Benjamini-Hochberg)** cho các phép so sánh lặp trong `src/dt147/analysis/stats.py`.
  - Thay thế hoặc bổ sung các kiểm định phi tham số phù hợp (Wilcoxon, Mann-Whitney U, Ordinal Logistic Regression) cùng Bootstrap 95% CI ($\ge 2000$ resamples) và báo cáo Effect Sizes (Cliff's $\delta$, Cohen's $h$).

---

### L6: Không đánh giá can thiệp nào dù khuyến nghị cẩm nang an ninh mạng
- **Bằng chứng từ Paper:**
  - Tại trang 14, bài báo khuyến nghị thiết thực: *"Training caregivers to initiate discussions on cybersecurity and privacy is crucial, as they often lack the skills for effective guidance... standardized cybersecurity guide for caregivers"* [p.14]. Tuy nhiên, nghiên cứu dừng lại ở đây mà không xây dựng nguyên mẫu guide hay đo lường tính khả thi.
- **Cách dự án DT147 xử lý:**
  - Đây là **đóng góp khoa học cốt lõi** của DT147: Hiện thực hóa 2 phiên bản cẩm nang:
    1. *Baseline Guide:* Cẩm nang checklist tĩnh truyền thống.
    2. *Role-aware Support Guide (Biến thể đề xuất):* Tích hợp kịch bản giao tiếp đồng cảm, phân vai trò, cây quyết định leo thang khẩn cấp, giao thức bảo mật từ xa không chia sẻ PIN.
  - Thực hiện kiểm định đối chứng ngẫu nhiên mô phỏng và nghiên cứu bóc tách (*ablation study*) từng thành phần.

---

### L7: Các sai lệch nội bộ và lỗi in ấn số liệu trong bài báo gốc

Bài báo có 5 điểm mâu thuẫn số liệu nội bộ cần ghi nhận minh bạch và không được sửa ngầm:

1. **Lỗi nhãn nhóm tuổi tại Bảng 5 [p.7]:**
   - *In ấn trong Paper:* In nhãn `18-34` ($n=42$, $26.09\%$) ngay phía trên nhãn `25-34` ($n=26$, $16.15\%$).
   - *Thực tế tính toán:* Tổng số người tham gia chỉ đạt đúng $161$ khi cộng $42 + 26 + 29 + 36 + 16 + 8 + 4 = 161$. Do đó, nhãn `18-34` chắc chắn là lỗi in ấn (typo) của nhóm tuổi `18–24` ($42/161 = 26.0869\% \approx 26.09\%$).
   - *Xử lý:* Lưu trữ cả `category_as_printed="18-34"` và `category_normalized="18-24"` kèm cờ `inferred`. Cung cấp tùy chọn cấu hình `paper.age_label_normalization` trong `configs/base.yaml`.
2. **Sai lệch tỷ lệ phần trăm hỗ trợ không đủ tại Bảng 5 [p.7]:**
   - *In ấn trong Paper:* Dòng `no` của biến `Current informal support sufficient` ($n=129$) in $n=4$, phần trăm in `3.01%`.
   - *Thực tế tính toán:* $4 / 129 = 3.1007\% \approx 3.10\%$. Độ chênh lệch $|3.01\% - 3.10\%| = 0.09\% > 0.02\%$ (lỗi gõ nhầm chữ số 0 và 1).
   - *Xử lý:* Ghi nhận cờ `DISCREPANCY` (`likely_typo`), không sửa đè dữ liệu gốc của paper.
3. **Mâu thuẫn mẫu số giữa Bảng 5 và đoạn văn tại trang 7 [p.7]:**
   - *In ấn trong Paper:* Đoạn văn p.7 ghi: *"Among respondents with a cybersecurity caregiver, 2.48% found current support insufficient, and 18.63% were unsure."*
   - *Thực tế tính toán:* Các tác giả đã lấy mẫu số là toàn bộ khảo sát ($161$ người) để tính cho nhóm có caregiver: $4/161 = 2.484\% \approx 2.48\%$ và $30/161 = 18.633\% \approx 18.63\%$, trong khi Bảng 5 lại tính trên mẫu số $n=129$ ($3.01\%$ và $23.27\%$).
   - *Xử lý:* Ghi nhận cả hai cách tính vào tài liệu và bảng kiểm định.
4. **Mâu thuẫn gán nhãn câu hỏi nghiên cứu giữa Bảng 4 và Kết quả [p.6, 10–11]:**
   - *Bảng 4:* Gán các câu hỏi về rủi ro (Q17, Q21–Q24, Q26) cho mục tiêu trả lời **RQ4**.
   - *Phần Kết quả (Results, p.10–11):* Sử dụng các câu hỏi này để trả lời **RQ3** (*What problems characterise informal cybersecurity support?*), còn RQ4 được dùng chung cho các phân tích nhân khẩu học.
   - *Xử lý:* Trong mapping CSV lưu cả 2 trường: `rq_as_printed` và `rq_as_used_in_results`.
5. **Mẫu số thu hẹp tại Bảng 6 [p.8]:**
   - Bảng 6 chỉ tính trên $n=147$ thay vì $161$ người mà không giải thích tiêu chí loại trừ trong ghi chú bảng.
   - *Xử lý:* Đánh dấu `TODO-VERIFY` nguồn gốc loại trừ 14 mẫu này khi phân tích.

---

### L8: Giới hạn ngôn ngữ Estonia, loại trừ trẻ em và thiếu trợ lý AI/LLM
- **Bằng chứng từ Paper:**
  - Khảo sát và phỏng vấn chỉ thực hiện hoàn toàn bằng tiếng Estonia [p.4, 14]. Nhóm cư dân không nói tiếng Estonia (chiếm tỷ lệ đáng kể tại Estonia) và trẻ vị thành niên bị loại trừ [p.14]. Nghiên cứu tiến hành trước làn sóng trợ lý bảo mật AI/LLM phổ cập [p.14].
- **Cách dự án DT147 xử lý:**
  - Xác định rõ phạm vi giá trị ngoài (*external validity*). Đưa kịch bản mở rộng với trợ lý an ninh AI vào phần định hướng phát triển tương lai.

---

### L9: Dữ liệu thô khảo sát và bản ghi phỏng vấn không công khai
- **Bằng chứng:**
  - Cả bài báo chính và các tài liệu bổ sung (`papers/supplementary/`) không đính kèm file CSV dữ liệu thô từng bản ghi khảo sát (microdata) hay toàn văn 7 bản ghi phỏng vấn tiếng Estonia, nhằm tuân thủ quy định bảo mật danh tính GDPR [p.4, 15].
- **Cách dự án DT147 xử lý:**
  - Tái lập minh bạch ở cấp độ phân phối tổng hợp (aggregate distributions) và cấu trúc chủ đề.
  - Sử dụng generator có seed cố định để sinh dữ liệu synthetic phục vụ toàn bộ pipeline kiểm thử.

## Giới hạn Bổ sung từ Hiệu chuẩn Ngoại tại v2 (L10–L12)
- **L10 (Ngoại suy đa quốc gia Anh → Estonia → Việt Nam):** Dữ liệu ngoại tại chính (`Southampton PMT`) được thu thập tại Vương quốc Anh trên nền tảng Prolific trong bối cảnh dữ liệu y tế; việc ánh xạ sang người dùng gia đình Estonia (Sein et al., 2026) và bối cảnh Việt Nam mang tính gần đúng cấu trúc.
- **L11 (Chất lượng dữ liệu CyberSafe):** Bộ dữ liệu CyberSafe (`Mendeley bgj9s92x9f`) có dấu hiệu bất thường về phân bố giới tính (60.21% Other/Prefer not to say) và tương quan nghịch giữa tự đánh giá nhận thức với dùng 2FA; do đó được gắn nhãn `suspect` và chỉ dùng cho phân tích độ nhạy.
- **L12 (Giả định độc lập có điều kiện / Copula & Raking L4):** Raking chỉ khớp phân bố biên 1 chiều, không khôi phục phân phối đồng thời. Việc ghép biến rủi ro Sein với kỹ năng Southampton dựa trên giả định độc lập có điều kiện theo nhân khẩu học (đã kiểm tra độ nhạy bằng Gaussian copula $\rho \in [-0.4, 0.4]$).
