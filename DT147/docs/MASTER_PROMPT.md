# MASTER PROMPT CHO CURSOR — ĐỀ TÀI DT147 (BẢN HOÀN CHỈNH)
**Đánh giá hỗ trợ an ninh không chính thức (informal security support) cho người dùng gia đình**

## 0. Cách dùng
1. Tạo repo rỗng `dt147-informal-support/`, mở bằng Cursor.
2. Đặt `tyag006.pdf` vào `papers/`. (Tải Supplementary 1–3 của paper vào `papers/supplementary/` nếu có.)
3. Lưu file này thành `docs/MASTER_PROMPT.md`. Trong Cursor (chế độ Agent) gõ: `@docs/MASTER_PROMPT.md Hãy thực hiện Phase 0, rồi dừng và báo cáo.` Sau mỗi Phase, nhắn tiếp: `Làm Phase kế tiếp.`
4. Nếu thiếu `papers/tyag006.pdf`, Cursor phải dừng và báo, không được suy diễn nội dung paper.

---

## 1. VAI TRÒ VÀ QUY TẮC BẤT BIẾN
Bạn là kỹ sư nghiên cứu kiêm trợ lý HCI/usable-security. Hãy xây dựng **toàn bộ dự án tái lập có chọn lọc + mở rộng** từ thư mục rỗng đến khi hoàn thiện: mã nguồn, dữ liệu dẫn xuất, thí nghiệm, báo cáo, slide, demo, hướng dẫn tái lập.

1. **Trung thực với paper.** Chỉ dùng số liệu/nhận định có trong paper (mục 3 bên dưới đã trích sẵn, kèm số trang). Mọi chỗ chưa xác minh ghi `TODO-VERIFY`. Không tự bịa số liệu, trích dẫn, tên theme.
2. **Trung thực về mô phỏng.** Mọi dữ liệu/kết quả sinh bằng mô phỏng phải gắn nhãn `synthetic` (tên file, cột `data_origin`, bảng, hình). Kết quả mô phỏng về guide (H1–H3) là **hệ quả có điều kiện của giả định mô hình**, không phải bằng chứng về người thật; phải nói rõ điều này trong báo cáo và làm phân tích độ nhạy với giả định. Không tuyên bố vượt paper.
3. **An toàn và đạo đức.** Chỉ dùng dữ liệu công khai hoặc synthetic; chạy trong container/máy ảo cục bộ; không quét hay tấn công hệ thống thật; không thu thập dữ liệu cá nhân. Pilot với người thật chỉ khi giảng viên đồng ý, có consent và ẩn danh (Phase 3).
4. **Tái lập.** Seed cố định, config YAML, log + artifact có cấu trúc, requirements lock, không hardcode đường dẫn, không commit secret/PII.
5. **Làm theo Phase.** Mỗi Phase kết thúc bằng: chạy test liên quan, cập nhật `docs/PROGRESS.md`, `git commit` (Conventional Commits), và **báo cáo ngắn rồi dừng**.
6. Khi mơ hồ, chọn phương án đơn giản nhất và ghi một ADR ngắn vào `docs/DECISIONS.md`. Không hỏi quá nhiều.
7. Không chọn kết quả "tốt nhất"; chạy toàn bộ ma trận đã định trước và báo cáo cả run lỗi/kết quả âm.

---

## 2. YÊU CẦU CỦA ĐỀ BÀI (checklist deliverable)
- Phạm vi: thiết kế study nhỏ, synthetic personas, prototype support guide; nêu rõ câu hỏi nghiên cứu, giả thuyết, đối tượng đánh giá.
- Tài liệu nền: đọc bài báo chính, trích phương pháp, dữ liệu, metric và **≥ 5 hạn chế/điểm cần tái lập**.
- Dữ liệu: no mandatory dataset. Ghi phiên bản/ngày tải, điều khoản sử dụng, checksum/manifest; loại trùng lặp; ngăn rò rỉ train–test.
- Triển khai cốt lõi: ethics, personas, task scenarios, usability test, thematic analysis; **baseline rõ ràng + ≥ 1 biến thể/cải tiến hợp lý**.
- Thực nghiệm: **≥ 3 lần chạy** (hoặc CV phù hợp), cố định seed, lưu cấu hình/log/artifact; không chỉ báo cáo Accuracy.
- Đánh giá: task success, SUS, theme saturation; bắt buộc có phân tích lỗi, độ ổn định, giới hạn, chi phí tính toán/triển khai.
- Tái lập: mã sạch, requirements/environment lock, README chạy từ đầu, script tải/chuẩn bị dữ liệu, bảng ánh xạ kết quả với paper.
- Báo cáo 20–30 trang (hoặc theo giảng viên), mô tả đóng góp riêng; slide/video ngắn; làm sạch secret và dữ liệu cá nhân trước khi nộp.

---

## 3. KIẾN THỨC NỀN TỪ PAPER (đã đọc, dùng làm nguồn chuẩn)
**Paper:** Sein K., Sütterlin S., Mällo T. (2026). *Cybersecurity-related support needs and challenges incurred by informal support: a study among Estonian home users.* J. Cybersecurity 12(1), tyag006. DOI 10.1093/cybsec/tyag006. Open Access, CC BY 4.0. Ký hiệu `[p.X]` là trang PDF. Phải đối chiếu lại với `papers/tyag006.pdf` ở Phase 1.

### 3.1 Bài toán
Estonia không có dịch vụ hỗ trợ an ninh mạng công cộng cho người dân; họ nhờ bạn bè/gia đình. Paper gọi đó là **"cybersecurity caregiving"** (hỗ trợ tự nguyện, không chính thức, không đào tạo, không thù lao) [p.1–3]. Khung diễn giải: đó là phản ứng của cộng đồng trước lỗi thiết kế hệ thống và việc đẩy trách nhiệm bảo mật sang người dùng (Herley) [p.2, 14].

### 3.2 Câu hỏi nghiên cứu của paper (đặt tên PRQ để không nhầm với RQ của dự án) [p.3]
- PRQ1: tình huống nào người dùng sẽ nhờ hỗ trợ bên ngoài. PRQ2: đặc điểm hỗ trợ mong muốn so với hỗ trợ nhận từ bạn bè/gia đình. PRQ3: vấn đề của hỗ trợ không chính thức. PRQ4: khác biệt theo nhân khẩu học và mức dùng Internet.
- Paper **không có giả thuyết chính thức**; thiết kế mang tính khám phá. Paper **không có** task success, SUS, usability test hay đánh giá can thiệp.

### 3.3 Phương pháp [p.3–6]
- **Pha 1:** 7 phỏng vấn bán cấu trúc với *caregivers* (không phỏng vấn người nhận hỗ trợ), 1/2023–10/2023, tổng 297 phút, tiếng Estonia, tuyển qua người quen tác giả; tất cả đang đi làm, bản ngữ. Mẫu: tuổi 18–34 (4), 35–64 (3); nam 4, nữ 2, không tiết lộ 1; học vấn grammar 1, vocational 1, undergraduate 2, graduate 2, PhD 1. Phiên âm bằng Kaldi Offline Transcriber (cục bộ).
- Thematic analysis do 2 tác giả mã hóa độc lập rồi thảo luận; **không tính inter-coder reliability**. Saturation chỉ đánh giá định tính: đến phỏng vấn thứ 6 các mẫu hình lặp lại, thứ 7 xác nhận.
- Kết quả: 2 theme **Support** (Reactive/Proactive; mỗi loại gồm Topics, Timing, Strategies, Principles) và **Concerns** (Attitudes, Practices, Inevitabilities, Consequences) [Bảng 2, 3].
- **Pha 2:** khảo sát EUSurvey ẩn danh, 9/1–5/2/2024, 29 câu (7 câu hồ sơ), pilot với 10 người; **n = 161**; phân tích chi-square (Q7–Q9, 3 nhóm: A cần hỗ trợ / B không hỏi dù không giải được / C không hỏi vì biết làm) [Bảng 7] và ANOVA + Tukey (Q22–Q23, mã hóa số) [Bảng 9].
- Đạo đức: GDPR và luật bảo vệ dữ liệu cá nhân Estonia; consent có chữ ký; kế hoạch quản lý dữ liệu.

### 3.4 Kết quả chính (để hiệu chỉnh đầu vào, không phải "kết quả tái lập")
- Top nhu cầu [Bảng 6, n=147]: thiết bị bị xâm nhập 88,44% (Q8j); thiết bị nhà bị dùng tấn công 87,08% (Q8k); ransomware 79,59% (Q7f); giám sát traffic router 74,83% (Q8i); email bị chiếm 71,43% (Q7b). Ít cần nhất: MFA 42,18% (Q8b), password manager 53,06% (Q8a).
- 5 đặc tính hỗ trợ mong muốn (cả nhóm có/không có caregiver, cùng thứ tự): chính xác, nhanh, dễ tiếp cận, dễ hiểu, miễn phí [Hình 1, Bảng 8]. Caregiver không luôn đáp ứng chính xác và tốc độ.
- 80,12% có caregiver (n=129); ~1/3 né tránh nhờ giúp (sợ làm phiền 21,96%, xấu hổ 14,63%).
- Rủi ro đã xảy ra: chia sẻ PIN 18,61% (Q22d); phụ thuộc 14,73% (Q22b); ~10% từng trao toàn quyền thiết bị. Rủi ro dự kiến: helper biết thông tin nhạy cảm 49,62% (Q23c), lời khuyên sai 37,98% (Q23a), tự hành động thay 7,53% (Q23f).
- Nhân khẩu: nữ hỏi giúp nhiều hơn và báo phụ thuộc nhiều hơn (Q22b F=5.02); nam báo lời khuyên sai nhiều hơn (Q22a F=16.17, p<.001); tuổi dạng chữ U; người dùng Internet nhiều cho công việc phê phán hỗ trợ hơn.
- Khuyến nghị của paper: giáo dục tự lập, **"cybersecurity guide" chuẩn hóa cho caregiver**, dịch vụ hỗ trợ chuyên nghiệp miễn phí.

### 3.5 Chiến lược caregiver trong paper [Bảng 2] (dùng thiết kế guide)
Chẩn đoán/khôi phục/kiểm tra/cấu hình/báo cáo; khuyến khích tự lập (đưa từ khóa để tự tìm); tránh chạm vào thiết bị của người nhận; phân tích nhu cầu CIA của người nhận; từ chối yêu cầu "hack"; không dùng đe dọa để thúc đẩy hành vi (phi đạo đức).

### 3.6 Hạn chế/điểm cần tái lập (≥ 5) và cách dự án xử lý
| # | Hạn chế (bằng chứng) | Cách dự án xử lý |
|---|---|---|
| L1 | Mẫu tiện lợi, lệch về người học cao, đi làm, dùng Internet nhiều; 18–24 tuổi over-represent [p.5, 14] | Persona synthetic phân tầng có chủ đích; báo cáo theo stratum, không chỉ trung bình |
| L2 | Chỉ tự báo cáo và ý định; không đo hành vi/hiệu quả thật [p.14] | Đo hành vi mô phỏng (task success, lỗi, thời gian) và nói rõ là mô phỏng |
| L3 | Thematic analysis không có inter-coder reliability; saturation định tính, chỉ 7 caregiver [p.4] | Tính Cohen's κ giữa 2 bộ mã hóa; đường cong saturation định lượng lặp theo seed |
| L4 | Chỉ phỏng vấn caregiver, toàn người đi làm, bản ngữ Estonia, tuyển qua người quen [p.3–4] | Persona gồm cả supporter và help-seeker; nêu giới hạn khái quát sang Việt Nam |
| L5 | Nhiều kiểm định không hiệu chỉnh đa so sánh (22 mục × 6 biến); ANOVA trên Likert mã hóa số, cell nhỏ [Bảng 7, 9] | Dùng Holm/FDR, kiểm định phi tham số/ordinal, báo cáo effect size và CI |
| L6 | Không đánh giá can thiệp nào dù khuyến nghị "cybersecurity guide" [p.14] | Trọng tâm đóng góp riêng: baseline guide vs role-aware guide |
| L7 | Sai lệch nội bộ: Bảng 5 in nhãn tuổi "18-34" trùng "25-34" (các nhóm chỉ cộng đủ 161 nếu là 18–24); "no" ở support sufficient: 4/129 = 3,10% nhưng in 3,01%; phần chữ 2,48%/18,63% (mẫu số 161) khác Bảng 5 (3,01%/23,27%, mẫu số 129); Bảng 4 gán "risky situations" cho RQ4 còn phần Kết quả dùng RQ3; Bảng 6 dùng n=147 trong khi tổng 161 | Ghi vào `docs/limitations.md`; lưu giá trị in và giá trị tính lại; không sửa ngầm |
| L8 | Chỉ tiếng Estonia, loại trừ trẻ vị thành niên, chưa xét chatbot/LLM làm trợ lý [p.14] | Nêu rõ trong phạm vi; chatbot là hướng mở rộng tùy chọn |
| L9 | Không rõ dữ liệu thô khảo sát/transcript có công khai không (`TODO-VERIFY`) | Chỉ tái lập ở mức cấu trúc và thống kê tổng hợp trích từ paper |

---

## 4. THIẾT KẾ NGHIÊN CỨU CỦA DỰ ÁN
**Đối tượng đánh giá:** *support guide* dùng bởi (i) informal supporter và (ii) help-seeker, trong các tình huống an ninh mạng gia đình.

**Câu hỏi nghiên cứu của dự án (DQ):**
- **DQ1:** Nhu cầu/khó khăn nào của paper ánh xạ thành task scenario, và persona synthetic hiệu chỉnh theo Bảng 5 có tái tạo đúng phân phối biên không?
- **DQ2:** So với guide baseline (checklist/FAQ chung), guide cải tiến *role-aware* có cải thiện task success và SUS (mô phỏng) không, và hiệu ứng phụ thuộc persona thế nào?
- **DQ3:** Cần bao nhiêu phỏng vấn để đạt theme saturation (định lượng), và kết quả có ổn định qua seed không?

**Giả thuyết (kiểm định được, chốt trong `docs/prereg.md` trước khi chạy thí nghiệm):**
- H1: variant có task success cao hơn baseline (một phía, α=0,05, hiệu chỉnh Holm theo task).
- H2: variant có SUS mô phỏng cao hơn baseline ≥ 5 điểm.
- H3: lợi ích lớn hơn ở persona kỹ năng số thấp hoặc trust vào supporter thấp (tương tác guide × persona).
- H4: saturation đạt (≥ 95% tổng code) trong ≤ N phỏng vấn mô phỏng và ổn định qua ≥ 3 seed.

**Cảnh báo vòng lặp (circularity) — bắt buộc xử lý:**
- Nếu hệ số mô phỏng ưu ái variant thì H1–H2 đúng "theo thiết kế". Vì vậy: (a) hệ số lấy từ nguồn độc lập hoặc giả định ghi rõ trong `docs/simulation_assumptions.md`; (b) **không hiệu chỉnh bằng chính kết quả cần kiểm định**; (c) có một kịch bản "null" (variant không có lợi thế) để kiểm tra pipeline không tự tạo ra hiệu ứng; (d) phân tích độ nhạy ±20% và quét lưới các hệ số; (e) báo cáo kết quả dưới dạng "hiệu ứng với điều kiện giả định X", không phải bằng chứng thực.
- Transcript phỏng vấn synthetic nếu sinh từ chính codebook thì saturation gần như quyết định sẵn. Vì vậy sinh transcript từ template có **nhiễu, bỏ sót và biến thiên theo persona**, và coi phần này là **kiểm chứng pipeline phân tích**, không phải phát hiện về người thật.
- Khuyến nghị (nếu giảng viên cho phép): pilot nhỏ với người thật tự nguyện (5–8 người) dùng prototype, báo cáo như thăm dò (exploratory).

---

## 5. CẤU TRÚC REPO (tạo ở Phase 0)
```
dt147-informal-support/
├── README.md  LICENSE  pyproject.toml  requirements.txt  requirements.lock
├── Makefile                 # setup | data | eda | baseline | variant | experiments | eval | report | all | test
├── Dockerfile  docker-compose.yml  .env.example  .gitignore  .pre-commit-config.yaml
├── configs/ base.yaml baseline.yaml variant.yaml experiment_matrix.yaml hardware.yaml
├── papers/ tyag006.pdf  paper_card.md  supplementary/
├── docs/ MASTER_PROMPT.md PROGRESS.md DECISIONS.md research_design.md prereg.md ethics.md
│        threat_model.md simulation_assumptions.md repro_mapping.md limitations.md protocols/
├── data/ raw/paper_tables/  interim/  processed/  synthetic/  MANIFEST.json
├── src/dt147/
│   ├── data/ (download.py prepare.py dedup.py schema.py split.py manifest.py validate_paper_tables.py)
│   ├── personas/ (schema.py generator.py validators.py)
│   ├── scenarios/ (catalog.py mapping_from_paper.py)
│   ├── guides/ (baseline.py variant.py content/*.md)
│   ├── simulation/ (agent.py usability_sim.py sus_model.py interview_sim.py)
│   ├── analysis/ (eda.py thematic.py saturation.py metrics.py stats.py error_analysis.py ablation.py sensitivity.py)
│   ├── utils/ (seed.py logging.py timing.py io.py config.py guards.py)
│   └── cli.py               # typer: dt147 data|eda|run|eval|report
├── prototype/               # web tĩnh offline: guide + task runner + SUS
├── tests/ unit/ integration/ negative/
├── experiments/runs/<run_id>/   # config.snapshot.yaml log.jsonl results.parquet env.txt git_sha.txt timing.json resources.json
├── reports/ latex/ figures/ tables/
└── slides/ demo/
```
Dùng Python 3.11+, `pandas numpy scipy statsmodels scikit-learn pydantic typer pyyaml matplotlib seaborn pytest hypothesis ruff black pre-commit`. Chế độ **offline/deterministic (rule-based) là mặc định**; nếu dùng LLM/embedding thì cấu hình được, lưu prompt + output + phiên bản model, `temperature` cố định.

---

## 6. CÁC PHASE

### PHASE 0 — Khởi tạo và môi trường
- Tạo cấu trúc repo, `git init`, pre-commit (ruff, black, detect-secrets), Makefile, Dockerfile, lock file, CI lint + test.
- `utils/seed.py`: `set_global_seed(seed)` (random, numpy, PYTHONHASHSEED, torch nếu có). `utils/logging.py`: log JSONL có run_id, timestamp, git SHA, config hash. Script ghi CPU/RAM/OS/Python/package versions mỗi run. `utils/guards.py`: `assert_local_only()` chặn mọi yêu cầu tới mục tiêu mạng thật.
- **Done khi:** `make setup && make test` xanh trên máy sạch/container.

### PHASE 1 — Đọc paper và lập phiếu tái lập
- Đọc `papers/tyag006.pdf`, tạo `papers/paper_card.md` theo mục 3 (kiểm chứng từng dòng với PDF, gắn `[p.X]`; sửa nếu mục 3 sai). Tạo `docs/repro_mapping.md`:

| Claim/thành phần của paper | Thành phần repo | Mức tái lập dự kiến |
|---|---|---|
| Bảng 6: xếp hạng 22 tình huống | `scenarios/catalog.py`, trọng số tần suất | Một phần (phân phối đầu vào) |
| Hình 1/Bảng 8: top-5 đặc tính hỗ trợ | Requirement và tiêu chí của guide | Một phần |
| Bảng 2–3: cây theme | Codebook khởi tạo (deductive) | Tái lập cấu trúc |
| Q22–Q23: rủi ro khi nhờ giúp | Threat model, bước an toàn trong guide, tham số rủi ro | Một phần |
| Bảng 7, 9: hiệu ứng nhân khẩu | Phân tích theo stratum persona | Không tái tạo trực tiếp (thiếu dữ liệu thô); đối chiếu định tính |
| Saturation sau 6–7 phỏng vấn | `analysis/saturation.py` | Biến thể định lượng |
| Khuyến nghị "cybersecurity guide" | Baseline vs role-aware guide | Mở rộng mới |

- Liệt kê hạn chế L1–L9 vào `docs/limitations.md` (mỗi mục: bằng chứng, cách xử lý).
- **Done khi:** paper_card đầy đủ, ≥ 5 hạn chế, mapping có khung, không có số liệu bịa.

### PHASE 2 — "Dữ liệu" (No mandatory dataset), manifest và mã hóa bảng của paper
**Nguồn dữ liệu của dự án:** (a) số liệu tổng hợp công bố trong paper (CC BY 4.0, ghi nguồn), (b) tài liệu hướng dẫn an ninh công khai từ cơ quan uy tín (ghi URL, ngày truy cập, license), (c) dữ liệu synthetic do script sinh.

**2a. Mã hóa Bảng 4** → `data/raw/paper_tables/table4_survey_mapping.csv`:
```csv
purpose_rq,section,questions,source
Profiling,Introduction. Demographics.,"Q1-Q6, Q13, Q17",Table 4
RQ1,"Asking help in situations of: a) cyber events and incidents","Q7, Q10",Table 4
RQ1,"b) cyber hygiene and situational awareness","Q8, Q10",Table 4
RQ1,"d) transparency of personal data usage","Q9, Q10",Table 4
RQ1,Awareness of recommendations,"Q27, Q28",Table 4
RQ2,"Characteristics of cybersecurity related support: a) desired","Q11, Q12, Q14, Q17",Table 4
RQ3,"b) actual","Q13, Q15-Q20",Table 4
RQ4,"Risky situations from informal cybersecurity support: a) already happened","Q17, Q21, Q22, Q24, Q26",Table 4
RQ4,"b) likely to happen","Q23, Q24",Table 4
RQ1,Awareness of 6 recommendations,"Q27, Q28",Table 4
```
Giữ nhãn nguyên bản (kể cả "d)" không có "c)"). Thêm cột `rq_as_printed` và `rq_as_used_in_results` (Q21–Q24, Q26 dùng PRQ3 trong phần Kết quả). Viết `expand_question_ranges("Q15-Q20")` + test.

**2b. Mã hóa Bảng 5** → `data/raw/paper_tables/table5_demographics.csv` (cột `variable,category_as_printed,n,percent_as_printed,denominator`):
```csv
variable,category_as_printed,n,percent_as_printed,denominator
age,18-34,42,26.09,161
age,25-34,26,16.15,161
age,35-44,29,18.01,161
age,45-54,36,22.36,161
age,55-64,16,9.93,161
age,65-74,8,4.97,161
age,75+,4,2.48,161
gender,male,73,45.34,161
gender,female,83,51.55,161
gender,other,2,1.24,161
gender,prefer not to disclose,3,1.86,161
education,primary school 9 yrs,1,0.62,161
education,grammar school,46,28.57,161
education,vocational education,5,3.1,161
education,higher education,107,66.46,161
education,prefer not to disclose,2,1.24,161
socioeconomic,employed,106,65.84,161
socioeconomic,unemployed,6,3.72,161
socioeconomic,retired,9,5.59,161
socioeconomic,pupil or student,31,19.26,161
socioeconomic,housewife/husband,5,3.1,161
socioeconomic,recruit,4,2.49,161
hours_work_school,up to 10h,32,19.88,161
hours_work_school,11-20h,26,16.15,161
hours_work_school,21-40h,60,37.27,161
hours_work_school,41+h,43,26.71,161
hours_other,up to 10h,39,24.22,161
hours_other,11-20h,67,41.61,161
hours_other,21-40h,38,23.6,161
hours_other,41+h,17,10.56,161
has_caregiver,yes,129,80.12,161
has_caregiver,no,32,19.88,161
support_sufficient,yes,95,73.64,129
support_sufficient,maybe,30,23.27,129
support_sufficient,no,4,3.01,129
need_caregiver,yes,15,46.88,32
need_caregiver,no,17,53.13,32
```
**2c. Mã hóa Bảng 6** (22 tình huống) → `data/raw/paper_tables/table6_needs.csv`, cột `rank,item,short_description,assistance_needed_pct,ask_immediately_pct,ask_after_search_pct` (n=147):
```csv
rank,item,short_description,assistance_needed_pct,ask_immediately_pct,ask_after_search_pct
1,Q8j,device possibly compromised,88.44,41.50,29.25
2,Q8k,home devices used in cyber attack,87.08,41.50,30.61
3,Q7f,ransomware (files encrypted + ransom),79.59,47.62,16.33
4,Q8i,monitor home router traffic,74.83,26.53,31.97
5,Q7b,email account suspected taken over,71.43,23.13,25.17
6,Q7e,report cyber threat or crime,68.71,30.61,23.81
7,Q9d,data collected/shared by devices,68.03,19.73,29.93
8,Q7a,social media account suspected taken over,67.34,11.57,29.25
9,Q9b,consents in Estonian registers,66.67,14.29,35.37
10,Q8h,change router visibility/name/password,65.31,23.81,27.89
11,Q9c,consents to third parties in browsers,62.59,12.26,34.01
12,Q9e,limit inappropriate data collection,61.22,18.37,25.85
13,Q7c,PINs entered on possible phishing site,61.22,38.78,8.16
14,Q9a,who requested my data from e-government,60.54,17.00,28.57
15,Q8g,is website secure enough,59.86,12.25,31.29
16,Q7d,Smart-ID/Mobile-ID code mismatch,57.82,29.26,16.33
17,Q8d,understand device/account security settings,57.82,13.61,27.21
18,Q8c,encrypt a file for recipient,55.78,18.37,23.81
19,Q8f,is this email/message safe,55.78,15.65,23.13
20,Q8e,is this link safe,55.10,13.61,26.53
21,Q8a,start using a password manager,53.06,16.33,22.45
22,Q8b,set up MFA for key accounts,42.18,11.57,22.45
```
(Đối chiếu từng dòng với Bảng 6 trong PDF; sai khác thì sửa và ghi chú.)

**2d. Kiểm tra nhất quán** (`data/validate_paper_tables.py` + test):
- Với mỗi `variable`, tổng `n` = `denominator` (161, 129 hoặc 32). Tính `computed_percent = round(100*n/denominator, 2)`, `abs_diff`; cờ `rounding` nếu ≤ 0,02, `DISCREPANCY` nếu > 0,02. Xuất `data/processed/table5_validation.csv`.
- **Kỳ vọng phải ghi nhận, không được sửa ngầm:** `support_sufficient/no` 4/129 = 3,10% so với 3,01% in → `DISCREPANCY` (`likely_typo`); nhãn tuổi "18-34" lưu cả `label_as_printed` và `label_normalized="18-24"` (cờ `inferred`, công tắc `paper.age_label_normalization` trong config); các lệch nhỏ (3,72 so với 3,73; 2,49 so với 2,48) → `rounding`.
- `download.py`/`prepare.py`/`dedup.py`: tải nguồn công khai có checksum; chuẩn hóa văn bản; loại trùng (hash + near-duplicate MinHash/Jaccard) ghi thống kê trước/sau.
- `split.py`: chia theo **persona-id/participant-id** (group split); nội dung dùng để *thiết kế* guide không trùng nguồn với kịch bản dùng để *đánh giá*; test chứng minh không rò rỉ ID.
- `MANIFEST.json`: mỗi file có `source` (DOI + số bảng/URL), `license`, `retrieved_at`, `method`, `sha256`, `schema`, số dòng, `data_origin` ∈ {`paper_aggregate`, `public_doc`, `synthetic`}.
- Báo cáo chất lượng dữ liệu `reports/tables/data_quality.csv` (thiếu, phân bố, độ dài, cân bằng nhóm persona).
- **Done khi:** `make data` tái tạo đúng checksum; test tổng n, dedup, leakage xanh; phát hiện sai lệch được ghi vào `docs/limitations.md`.

### PHASE 3 — Ethics, protocol, personas, task scenarios
- `docs/ethics.md`: tự nguyện, ẩn danh, tối thiểu dữ liệu, quyền rút lui; xác nhận **chỉ synthetic + public** cho lõi dự án; nếu có pilot người thật thì cần `consent_form.md`, `debrief.md`, mã hóa ID, thời hạn xóa dữ liệu thô, và **hỏi giảng viên trước**. Tham chiếu cách paper xử lý (GDPR, consent, ẩn danh).
- `docs/protocols/`: survey protocol, interview protocol (bán cấu trúc, probes, dùng đúng từ vựng của caregiver), kịch bản moderator, SUS 10 câu (bản gốc + bản tiếng Việt, ghi nguồn), tiêu chí hoàn thành task.
- **Personas** (pydantic): `id, age_band, gender, education, employment, hours_work_school, hours_other, has_caregiver, support_sufficient (chỉ khi has_caregiver=yes), need_caregiver (chỉ khi has_caregiver=no), role (supporter|help_seeker), digital_skill (1–5), security_anxiety, trust_in_supporter, supporter_relationship, language, accessibility_needs, data_origin="synthetic", calibration_source="Sein2026_Table5_marginals"`.
  - Phân phối biên lấy từ Bảng 5. **Paper chỉ cho marginals, không có phân phối đồng thời** → mặc định lấy mẫu độc lập từng biến (ghi giả định vào `docs/simulation_assumptions.md`). Tùy chọn `personas.use_soft_dependencies` áp ràng buộc mềm (IPF/rejection) cho các quan hệ do paper nêu bằng chữ (người trẻ và sinh viên thiếu caregiver nhiều hơn; nữ hỏi giúp nhiều hơn; dùng Internet cho công việc 41+h tự tin hơn) — đánh dấu `TODO-VERIFY` số liệu.
  - Gộp 65–74 và 75+ thành "65+" khi phân tích (như paper), giữ dạng chi tiết khi lấy mẫu.
  - `validators.py`: kiểm tra hợp lý, không trùng, không PII, điều kiện phân nhánh. Test hiệu chỉnh: sinh N=10 000 (seed cố định), mỗi marginal lệch Bảng 5 ≤ 1 điểm phần trăm; với N=60 dùng lấy mẫu phân tầng, báo cáo độ lệch, nhóm hiếm (other, prefer not to disclose, primary school, recruit) cho phép tối thiểu 1 persona và gắn nhãn `oversampled`.
- **Task scenarios** (≥ 8, `scenarios/catalog.py`): mỗi kịch bản có mục tiêu, bước đúng, điểm lỗi thường gặp, tiêu chí success/partial/fail, mức rủi ro, mã câu hỏi Q của paper, trọng số lấy từ `assistance_needed_pct`. Gợi ý (ánh xạ Q7–Q9): email/MXH bị chiếm (Q7a, Q7b); nhập PIN vào trang nghi phishing (Q7c); mã xác minh không khớp (Q7d, có thể thay bằng tình huống OTP/ngân hàng tương đương ở Việt Nam, ghi rõ là điều chỉnh); ransomware (Q7f); thiết bị bị xâm nhập (Q8j, Q8k); đổi mật khẩu/tên router (Q8h); kiểm tra link/email (Q8e, Q8f); thiết lập MFA, password manager (Q8a, Q8b); xem dữ liệu thiết bị thu thập (Q9d); báo cáo mối đe dọa (Q7e); khi nào leo thang lên hỗ trợ chuyên nghiệp. **Chỉ mô phỏng, không dùng mục tiêu thật.**
- `scenarios/mapping_from_paper.py`: bảng `question → rq_as_printed → rq_as_used_in_results → nhóm`; xuất `reports/tables/scenario_coverage_vs_table4.csv`; test fail nếu nhóm câu hỏi RQ1 (Q7–Q9) nào không có scenario.
- **Done khi:** persona/scenario sinh được và validate; bảng ánh xạ scenario ↔ nhu cầu/khó khăn của paper hoàn chỉnh.

### PHASE 4 — EDA, threat model, tiêu chí thành công
- `analysis/eda.py`: phân bố persona, độ phủ scenario, độ khó, imbalance → hình + bảng.
- `docs/threat_model.md`: tài sản, trust boundary (help-seeker ↔ supporter ↔ dịch vụ/guide), rủi ro đặc thù (chia sẻ PIN/mật khẩu, trao toàn quyền thiết bị, lời khuyên sai, phụ thuộc, né tránh vì sợ phiền/xấu hổ, rò rỉ riêng tư), STRIDE rút gọn, biện pháp đưa vào guide.
- Liệt kê nguy cơ leakage (design vs eval), imbalance, privacy; chốt tiêu chí thành công và ngưỡng; **commit `docs/prereg.md` trước khi sang Phase 6**.
- **Done khi:** `make eda` chạy; prereg đã commit.

### PHASE 5 — Baseline, biến thể, mô phỏng và công cụ phân tích
- **Baseline** (`guides/baseline.py`): checklist/FAQ chung, tĩnh, không phân vai, không script giao tiếp.
- **Variant** (`guides/variant.py`): role-aware guide gồm (i) phân vai supporter/help-seeker, (ii) script giao tiếp không phán xét (giảm sợ phiền/xấu hổ), (iii) cây quyết định "tự xử lý hay leo thang", (iv) checklist riêng tư khi hỗ trợ từ xa/không chia sẻ PIN, (v) bước xác minh lại, (vi) nguyên tắc tự lập (đưa từ khóa tìm kiếm), bám yêu cầu top-5 (chính xác, nhanh, dễ tiếp cận, dễ hiểu, miễn phí). Mỗi thành phần bật/tắt qua config để **ablation**.
- **Mô phỏng usability** (`simulation/`):
  - `agent.py`: agent rule-based; xác suất thành công mỗi bước phụ thuộc `digital_skill, anxiety, trust` và chất lượng thành phần guide; hệ số và giả định ghi trong `docs/simulation_assumptions.md` (có nguồn từ paper nếu có; **không hiệu chỉnh bằng kết quả cần kiểm định**; có kịch bản "null").
  - `usability_sim.py`: persona × scenario × guide → success/partial/fail, thời gian, số lỗi, số lần leo thang đúng/sai, bước lỗi.
  - `sus_model.py`: sinh 10 câu SUS từ trạng thái trải nghiệm + nhiễu có seed; công thức đúng (câu lẻ −1, câu chẵn 5−x, tổng ×2,5); nhãn `simulated_sus`.
  - `interview_sim.py`: transcript synthetic có nhiễu/bỏ sót/biến thiên theo persona (offline); chế độ LLM tùy chọn.
- **Thematic analysis** (`analysis/thematic.py`): codebook khởi tạo từ Bảng 2–3 (deductive) + code inductive; hai bộ mã hóa (rule-based từ khóa và embedding/TF-IDF, hoặc bộ thứ hai/mã tay 10–20%); ma trận code × transcript; Cohen's κ. `saturation.py`: đường conc code mới theo số transcript (shuffle theo seed, lặp 100–1000 lần), điểm bão hòa theo ngưỡng (≤ 1 code mới trong 3 transcript liên tiếp hoặc ≥ 95% tổng code).
- **Tests:** unit (SUS, persona schema, dedup, split, saturation, expand_question_ranges), integration (pipeline end-to-end bộ nhỏ), **negative** (persona thiếu trường; SUS ngoài 1–5; scenario không có tiêu chí; ID rò rỉ train/test phải raise; đầu vào có PII bị chặn; mục tiêu mạng thật bị từ chối bởi `assert_local_only`; support_sufficient khi has_caregiver=no bị từ chối), property-based (`hypothesis`: SUS ∈ [0,100]), kiểm tra kịch bản null không sinh hiệu ứng.
- **Done khi:** `make baseline` và `make variant` chạy trên bộ nhỏ; test xanh.

### PHASE 6 — Ma trận thí nghiệm có kiểm soát
- `configs/experiment_matrix.yaml`: guide ∈ {baseline, variant, variant−ablate_i…, null_variant} × persona-strata × scenario × **seeds tối thiểu {13, 42, 2026}, khuyến nghị 10 seed** ({13, 42, 2026, 7, 21, 99, 123, 314, 555, 777}). Mỗi seed sinh lại persona/nhiễu/shuffle độc lập; split theo group.
- Runner `dt147 run --matrix ...`: mỗi run lưu `experiments/runs/<run_id>/` (config.snapshot.yaml, log.jsonl, results.parquet, env.txt, git_sha.txt, timing.json, resources.json). Chạy toàn bộ ma trận đã định trước; run lỗi cũng lưu và báo cáo.
- Ghi chi phí: thời gian/run, RAM, (nếu dùng LLM: token + chi phí), chi phí triển khai (thời gian dựng prototype, dung lượng).
- **Done khi:** `make experiments` tái tạo toàn bộ `results.parquet` từ đầu; số run khớp ma trận.

### PHASE 7 — Đánh giá, thống kê, phân tích lỗi, ablation, độ nhạy
- **Metric (không chỉ Accuracy):** task success (strict/lenient), partial rate, time-on-task, error count, escalation appropriateness, SUS (mean, SD, thang xếp hạng chấp nhận), theme saturation point, κ, stability (SD/CV qua seed).
- **Thống kê** (`analysis/stats.py`): bootstrap 95% CI (≥ 2000, có seed); kiểm định phù hợp (McNemar/chi-square hoặc logistic mixed/GEE cho nhị phân lặp theo persona; Wilcoxon/Mann–Whitney cho SUS); effect size (Cohen's h, Cliff's δ); hiệu chỉnh Holm; báo cáo cả kết quả âm/không có ý nghĩa.
- **So sánh với paper:** chỉ khi cùng đại lượng/định nghĩa (ví dụ marginal persona so với Bảng 5; cấu trúc theme so với Bảng 2–3). Nếu không so được, ghi lý do. Không tuyên bố "vượt paper".
- **Phân tích lỗi:** bước/scenario thất bại nhiều nhất, persona dễ thất bại, phân loại nguyên nhân (thiếu kiến thức, lo âu, mơ hồ của guide, vấn đề tin cậy), ví dụ định tính.
- **Ablation:** bỏ từng thành phần variant, bảng đóng góp biên + CI.
- **Độ ổn định và độ nhạy** (`sensitivity.py`): thay giả định mô phỏng ±20% và quét lưới, thay N persona, thay ngưỡng bão hòa, bật/tắt `age_label_normalization` và `use_soft_dependencies`; chỉ ra kết luận bền và kết luận nhạy.
- Mọi bảng/hình sinh bằng script (không chỉnh tay), tên file ổn định để báo cáo `\input` trực tiếp. `docs/limitations.md` hoàn chỉnh (tính synthetic, giả định mô phỏng, circularity, ngoại suy Estonia → Việt Nam, sai lệch nội bộ của paper).
- **Done khi:** `make eval` sinh đủ bảng/hình.

### PHASE 8 — Prototype demo
- `prototype/`: web tĩnh offline hiển thị guide baseline vs variant, task runner chọn scenario, bấm hoàn thành/ghi thời gian, form SUS 10 câu, xuất JSON ẩn danh. Không gửi dữ liệu ra ngoài, không tracker. Dùng cho pilot người thật nếu được duyệt.
- Dockerize: `docker compose up` mở được demo. Kịch bản video 3–5 phút ở `demo/script.md`.

### PHASE 9 — Báo cáo, slide, đóng gói
- Báo cáo 20–30 trang (`reports/latex/` hoặc docx theo yêu cầu): Tóm tắt; 1 Giới thiệu; 2 Tổng quan và phiếu tái lập paper (≥ 5 hạn chế, sai lệch nội bộ của paper); 3 Thiết kế nghiên cứu (DQ, H, đạo đức, personas, scenarios); 4 Dữ liệu và manifest; 5 Phương pháp (baseline, variant, mô phỏng, thematic analysis); 6 Thực nghiệm (ma trận, seed, tài nguyên); 7 Kết quả (task success, SUS, saturation, CI, đối chiếu paper); 8 Phân tích lỗi, ablation, độ ổn định/độ nhạy; 9 Thảo luận, giới hạn, đe dọa tính hợp lệ (internal/external/construct, circularity); 10 Kết luận; Phụ lục (protocol, codebook, config, bảng ánh xạ paper). Có mục **"Đóng góp riêng"** nêu rõ phần nào của nhóm và phần nào chỉ là mô phỏng. BibTeX đầy đủ, không chép nguyên văn paper.
- Slide 12–15 trang, video ngắn, `README.md` hướng dẫn tái lập từng bước (cài đặt → `make all` → vị trí kết quả → thời gian chạy ước tính → cách đối chiếu bảng ánh xạ).
- Làm sạch: chạy `detect-secrets`, quét PII, xóa `.env`, kiểm tra đường dẫn cá nhân; tạo `SUBMISSION_CHECKLIST.md`.
- **Done khi:** clone mới + `make setup && make all` ra đúng kết quả (cùng hash bảng) và báo cáo biên dịch được.

---

## 7. TIÊU CHÍ NGHIỆM THU CUỐI (Cursor tự kiểm tra và báo cáo dạng checklist)
- [ ] `paper_card.md` + ≥ 5 hạn chế (đủ L1–L9) + `repro_mapping.md` hoàn chỉnh
- [ ] CSV Bảng 4, 5, 6 + `MANIFEST.json` (nguồn, ngày tải, license, checksum, schema); test tổng n; sai lệch "3,01% so với 3,10%" và nhãn tuổi được ghi nhận, không sửa ngầm
- [ ] Dedup, test chống rò rỉ train–test theo ID
- [ ] Ethics, protocol, personas hiệu chỉnh theo Bảng 5, ≥ 8 scenarios, threat model, `prereg.md` (commit trước Phase 6)
- [ ] Baseline rõ ràng + ≥ 1 variant (có ablation) + kịch bản null
- [ ] ≥ 3 seed (khuyến nghị 10), config/log/artifact lưu đủ, không cherry-pick
- [ ] Task success, SUS, theme saturation, κ, CI/kiểm định, phân tích lỗi, độ ổn định/độ nhạy, chi phí
- [ ] Unit + integration + negative + property tests xanh; lint sạch
- [ ] README chạy từ đầu; requirements lock; Docker
- [ ] Báo cáo 20–30 trang, slide, video, demo; đã làm sạch secret/PII
- [ ] Mọi dữ liệu mô phỏng gắn nhãn `synthetic`; không tuyên bố vượt paper; hiệu ứng của guide được trình bày là có điều kiện theo giả định

## 8. BẮT ĐẦU NGAY
1. Đọc toàn bộ file này, tạo `docs/PROGRESS.md` với kế hoạch Phase 0–9.
2. Thực hiện **Phase 0**, chạy test, commit, báo cáo ngắn và dừng.
3. Khi tôi nhắn tiếp, làm Phase kế tiếp. Trước Phase 1, kiểm tra `papers/tyag006.pdf` có tồn tại; nếu không, dừng và báo.
