# DT147: Đánh Giá Hỗ Trợ An Ninh Mạng Không Chính Thức Cho Người Dùng Gia Đình

Dự án tái lập có chọn lọc, hiệu chuẩn ngoại tại và mở rộng nghiên cứu về **Cybersecurity Caregiving / Informal Security Support** cho người dùng gia đình, dựa trên bài báo nền tảng:
> Sein K., Sütterlin S., Mällo T. (2026). *Cybersecurity-related support needs and challenges incurred by informal support: a study among Estonian home users.* Journal of Cybersecurity, 12(1), tyag006. DOI: [10.1093/cybsec/tyag006](https://doi.org/10.1093/cybsec/tyag006).

---

## 1. Mục Tiêu và Đóng Góp Chính

1. **Tái lập có chọn lọc và kiểm toán dữ liệu bài báo gốc (`00_replicate_survey_tables_complete.ipynb`):**
   - Mã hóa và kiểm tra nhất quán số học Bảng 1–9 từ bài báo gốc (`data/raw/paper_tables/`).
   - Phát hiện và ghi nhận minh bạch các sai lệch nội bộ (`DISC-01` đến `DISC-05`: 3.01% so với 3.10% ở biến `support_sufficient/no`, lỗi nhãn tuổi "18-34", v.v.) mà không sửa ngầm dữ liệu.
   - Kiểm định tính toàn vẹn qua mã băm SHA-256 (`data/MANIFEST.json`) và tách tập không rò rỉ ID (`src/dt147/data/split.py`).
2. **Mở rộng can thiệp (Cẩm nang Hỗ trợ Phân vai — Role-Aware Guide):**
   - Thiết kế cẩm nang phân vai gồm 5 module: Quy tắc Zero-Credential (nghiêm cấm lộ PIN/mật khẩu), kịch bản giao tiếp không phán xét, cây quyết định Tự xử lý vs Leo thang, từ khóa tự tra cứu (Hands-off), và quy trình xác minh lại sau hỗ trợ.
3. **Mô phỏng Nhận thức & Đánh giá Thực nghiệm v1 (14,400 lượt chạy):**
   - Chạy ma trận đầy đủ (8 cẩm nang × 3 seeds × 60 personas × 10 tác vụ = 14,400 trials) trong **0.939 giây** (0.065 ms/trial).
   - Kết quả v1 (đóng băng tại tag `v1-frozen`, xem [`docs/v1_reference.md`](docs/v1_reference.md)): H1 Strict Task Success `31.78% → 43.33%` (`p < 0.001`, McNemar), H2 SUS `59.95 → 76.94` (`p < 0.001`, Wilcoxon), H3 không có hiệu ứng tương tác (`p = 0.903`).
4. **Hiệu chuẩn ngoại tại v2 (WP0–WP8):**
   - Nạp dữ liệu ngoại tại có kiểm tra checksum: `Southampton PMT` (Anh, Prolific, `n = 800`, `primary_external`) và `CyberSafe` (`n = 331` người lớn sau khi loại 51 người `Below 18`, `quality: suspect`, `sensitivity_only`).
   - Hiệu chuẩn IPF/raking (`cap=5.0` danh định, `cap=None` độ nhạy), `PersonaGeneratorV2`, `configs/priors.yaml`, phân tích PSA 1.000 lần và kiểm chứng ngoại tại (xem [`reports/external/word_snippets.md`](reports/external/word_snippets.md)).
5. **Phân tích dữ liệu thật Pew ATP Wave 127 & So sánh 4 thuật toán (`01_ATP_W127_so_sanh.ipynb`):**
   - Dữ liệu thật `n = 5.101` người trưởng thành tại Mỹ (147 biến) cho 3 biến mục tiêu: `y1_PWMAN`, `y2_PWPREF`, `y3_UPDATEPREF`.
   - Thống kê Chi-square + Cramér's V (hiệu chỉnh Holm) + tỷ lệ mô tả có trọng số `WEIGHT_W127`.
   - So sánh `LogisticRegression`, `CHAID`, `RandomForest`, `XGBoost` (+ `Dummy` mốc và `SoftVotingEnsemble`) qua 3 seed (`42, 123, 2026`), `5-fold CV` theo `balanced_accuracy`, tiền xử lý trong `Pipeline`.
   - Tiến bộ rõ ràng từ Bộ A (4 nhân khẩu) → Bộ B (10 biến) → Bộ C (56 biến phi hành vi) → Bộ D (khám phá tách riêng, thêm thói quen bảo mật khác). Chi tiết xem [`reports/atp_w127/bao_cao.md`](reports/atp_w127/bao_cao.md).
6. **Sản phẩm Prototype Web Ngoại Tuyến (`prototype/`):**
   - Ứng dụng web tĩnh không cần backend, zero CDNs, zero trackers, tích hợp Task Runner 10 kịch bản và bộ tính điểm SUS thời gian thực.

---

## 2. Cấu Trúc Thư Mục Dự Án

Toàn bộ source code, notebook, tài liệu minh họa, bảng biểu CSV và hình ảnh PNG được lưu trữ cùng nhau trên repository và sắp xếp theo thư mục rõ ràng:

```text
DT147/
├── README.md                                  # Giới thiệu dự án, cấu trúc và hướng dẫn cài đặt / chạy
├── SUBMISSION_CHECKLIST.md                    # Bảng tự kiểm tra nghiệm thu 11/11 tiêu chí
├── requirements.txt                           # Phụ thuộc Python cho pipeline chính
├── requirements.lock                          # Phiên bản khóa của môi trường
├── Makefile, make.bat, make.ps1               # Lệnh tự động (setup, test, data, eda, run, eval, demo, report, all)
├── Dockerfile, docker-compose.yml             # Container hóa dịch vụ test và prototype web
├── 00_replicate_survey_tables_complete.ipynb  # Notebook tái lập Sein et al. (2026) & hiệu chuẩn v2
├── 01_ATP_W127_so_sanh.ipynb                  # Notebook phân tích Pew ATP W127 & so sánh 4 thuật toán
├── configs/                                   # Cấu hình YAML (base, baseline, variant, matrix, calibration, priors)
├── papers/                                    # Bài báo gốc (tyag006.pdf), paper_card.md, supplementary
├── docs/                                      # Tài liệu phương pháp, prereg.md, prereg_v2.md, v1_reference.md, ethics.md, limitations.md
├── data/
│   ├── raw/paper_tables/                      # Bảng số liệu mã hóa từ bài báo gốc (table1–table9, table8_figure1.csv)
│   ├── processed/                             # Dữ liệu sau kiểm toán (table5_validation.csv)
│   ├── interim/, synthetic/                   # Tệp trung gian & mẫu persona (personas_sample_n60.parquet)
│   └── MANIFEST.json                          # Danh mục kiểm toàn vẹn SHA-256 (không commit dữ liệu thô ngoại tại / zip)
├── src/dt147/                                 # Mã nguồn Python chính (data, external, calibration, personas, scenarios, guides, simulation, analysis, cli)
├── tests/                                     # Bộ kiểm thử tự động (unit, integration, negative, property-based)
├── experiments/runs/                          # Hiện vật thực nghiệm v1 và v2 (results.parquet, logs, env snapshot)
├── prototype/                                 # Prototype web offline (index.html, style.css, app.js)
├── slides/                                    # Slide thuyết trình 15 trang (presentation.md, index.html)
├── demo/                                      # Kịch bản demo (script.md)
├── tools/reference/                           # Script tham chiếu kiểm chứng ngoại tại
└── reports/                                   # Toàn bộ báo cáo, bảng biểu CSV và hình ảnh PNG
    ├── figures/                               # Hình minh họa tái lập Sein et al. (2026) & mô phỏng DT147
    ├── tables/                                # Bảng kết quả EDA, đánh giá và kiểm toán độ chính xác
    ├── external/                              # Báo cáo kiểm chứng ngoại tại v2 (validation.md, word_snippets.md, figures/, tables/)
    ├── reference_external_validation/         # Bảng & hình tham chiếu ngoại tại cũ
    ├── atp_w127/                              # Kết quả Pew ATP W127 (results.csv, results_boost_C_D.csv, bang_doi_chieu.csv, bao_cao.md, requirements.txt)
    │   └── figures/                           # 26 biểu đồ 300 dpi nhãn tiếng Việt (metrics, ROC, confusion matrix, permutation importance, ranking, boost A–D)
    └── latex/                                 # Mã nguồn báo cáo LaTeX 13 chương mục
```

---

## 3. Tài Liệu Minh Họa, Hình Ảnh và Bảng Biểu Chính

### 3.1 Hình ảnh tiêu biểu (lưu trực tiếp trong `reports/`)
| Nhóm nội dung | Đường dẫn hình |
|---|---|
| Nhu cầu hỗ trợ theo Sein et al. (2026), Bảng 6 | [`reports/figures/figure_needs_ranking_paper.png`](reports/figures/figure_needs_ranking_paper.png) |
| Đặc điểm người hỗ trợ (Hình 1) & Rủi ro (Hình 2) | [`figure1_traits_reproduced.png`](reports/figures/figure1_traits_reproduced.png), [`figure2_risks_reproduced.png`](reports/figures/figure2_risks_reproduced.png) |
| Kết quả giả thuyết H1/H2 (v1) | [`reports/figures/figure_hypotheses_h1_h2.png`](reports/figures/figure_hypotheses_h1_h2.png) |
| Ablation, Độ nhạy Tornado & Trust Boundary | [`figure_ablation_contributions.png`](reports/figures/figure_ablation_contributions.png), [`figure_sensitivity_tornado.png`](reports/figures/figure_sensitivity_tornado.png), [`figure_architecture_trust_boundary.png`](reports/figures/figure_architecture_trust_boundary.png) |
| Phân tích độ nhạy S9 ngoại tại (v2) | [`reports/external/figures/fig_s9_tornado.png`](reports/external/figures/fig_s9_tornado.png) |
| ATP W127 — `y1_PWMAN` (Bộ A & B) | [`1_metrics_y1_PWMAN_SetA.png`](reports/atp_w127/figures/1_metrics_y1_PWMAN_SetA.png), [`1_metrics_y1_PWMAN_SetB.png`](reports/atp_w127/figures/1_metrics_y1_PWMAN_SetB.png) |
| ATP W127 — `y2_PWPREF` (Bộ A & B, ROC) | [`1_metrics_y2_PWPREF_SetA.png`](reports/atp_w127/figures/1_metrics_y2_PWPREF_SetA.png), [`2_roc_y2_PWPREF_SetA.png`](reports/atp_w127/figures/2_roc_y2_PWPREF_SetA.png), [`1_metrics_y2_PWPREF_SetB.png`](reports/atp_w127/figures/1_metrics_y2_PWPREF_SetB.png) |
| ATP W127 — `y3_UPDATEPREF` (Bộ A) | [`1_metrics_y3_UPDATEPREF_SetA.png`](reports/atp_w127/figures/1_metrics_y3_UPDATEPREF_SetA.png) |
| ATP W127 — Thứ hạng nhân khẩu học & Tiến bộ A→D | [`5_ranking_demographics.png`](reports/atp_w127/figures/5_ranking_demographics.png), [`6_boost_comparison_A_B_C_D.png`](reports/atp_w127/figures/6_boost_comparison_A_B_C_D.png) |

### 3.2 Bảng biểu & báo cáo tóm tắt
- **Sein et al. (2026) gốc:** [`table4_survey_mapping.csv`](data/raw/paper_tables/table4_survey_mapping.csv), [`table5_demographics.csv`](data/raw/paper_tables/table5_demographics.csv), [`table6_needs.csv`](data/raw/paper_tables/table6_needs.csv), [`table8_figure1.csv`](data/raw/paper_tables/table8_figure1.csv)
- **Kiểm chứng ngoại tại v2:** [`reports/external/validation.md`](reports/external/validation.md), [`reports/external/word_snippets.md`](reports/external/word_snippets.md), [`reports/external/tables/s9_sensitivity_sweep.csv`](reports/external/tables/s9_sensitivity_sweep.csv)
- **Pew ATP Wave 127:** [`bao_cao.md`](reports/atp_w127/bao_cao.md), [`results.csv`](reports/atp_w127/results.csv), [`results_boost_C_D.csv`](reports/atp_w127/results_boost_C_D.csv), [`bang_doi_chieu.csv`](reports/atp_w127/bang_doi_chieu.csv), [`sein_q8a_cramers_v.csv`](reports/atp_w127/sein_q8a_cramers_v.csv), [`step2_chisquare.csv`](reports/atp_w127/step2_chisquare.csv)

---

## 4. Hướng Dẫn Cài Đặt và Chạy Chương Trình

### Yêu cầu tiên quyết
- Python 3.11+ (Khuyến nghị 3.11–3.14).
- Không yêu cầu kết nối mạng cho pipeline chính (chế độ offline được bảo vệ bằng `assert_local_only()`).

### Bước 1: Cài đặt môi trường
Trên Windows PowerShell:
```powershell
.\make.ps1 setup
```
Hoặc trên Linux / macOS:
```bash
make setup
```
Nếu chạy riêng phần phân tích **Pew ATP Wave 127** (`01_ATP_W127_so_sanh.ipynb`):
```bash
pip install -r reports/atp_w127/requirements.txt
```

### Bước 2: Chạy kiểm thử tự động
```bash
# Windows
.\make.ps1 test

# Linux / macOS
make test
```

### Bước 3: Chạy toàn bộ pipeline nghiên cứu chính (`make all`)
```bash
# Windows
.\make.ps1 all

# Linux / macOS
make all
```

| Giai đoạn | Lệnh thực thi | Nội dung thực hiện | Thời gian ước tính | Vị trí đầu ra |
|---|---|---|:---:|---|
| **Data** | `python -m dt147.cli data` | Chuẩn hóa, kiểm toán Bảng 4, 5, 6, sinh manifest | ~1.0s | `data/processed/`, `data/MANIFEST.json` |
| **EDA** | `python -m dt147.cli eda` | Phân tích nhân khẩu, độ phủ kịch bản | ~2.0s | `reports/tables/eda_*`, `reports/figures/*` |
| **Experiments** | `python -m dt147.cli run --matrix` | Chạy 14,400 lượt thử v1 | ~1.0s | `experiments/runs/`, `results.parquet` |
| **Evaluation** | `python -m dt147.cli eval` | Bootstrap CI, McNemar, Wilcoxon, Holm, ablation, sensitivity | ~2.0s | `reports/tables/eval_*`, `reports/figures/*` |
| **Report** | `python -m dt147.cli report` | Kiểm toán tệp LaTeX, bảng biểu, hình vẽ và slide | ~0.5s | `reports/latex/`, `slides/` |
| **TỔNG CỘNG** | `make all` | Toàn bộ chu trình từ dữ liệu thô đến hiện vật nghiệm thu | **~6.5s** | Tái tạo hoàn chỉnh toàn bộ kết quả |

### Bước 4: Chạy hiệu chuẩn ngoại tại (v2)
```bash
python -m dt147.cli calibrate
python -m dt147.cli validate-external
```

### Bước 5: Mở và chạy các Jupyter Notebook
- [`00_replicate_survey_tables_complete.ipynb`](00_replicate_survey_tables_complete.ipynb): Tái lập bảng/hình Sein et al. (2026) và hiệu chuẩn ngoại tại v2.
- [`01_ATP_W127_so_sanh.ipynb`](01_ATP_W127_so_sanh.ipynb): Phân tích dữ liệu thật Pew ATP Wave 127 (yêu cầu đặt tệp `ATP W127.sav` tại `W127_May23/W127_May23/ATP W127.sav`), so sánh `LogisticRegression`, `CHAID`, `RandomForest`, `XGBoost`, đối chiếu Sein et al. (2026) và thí nghiệm mở rộng Bộ C/D.

---

## 5. Trải Nghiệm Prototype Web Ngoại Tuyến

```bash
# Linux / macOS
make demo

# Windows PowerShell
.\make.ps1 demo

# Hoặc qua CLI
python -m dt147.cli demo --open-browser

# Hoặc bằng Docker Compose
docker compose up prototype
```
Truy cập `http://localhost:8080/`.

---

## 6. Xem Slide Thuyết Trình & Biên Dịch Báo Cáo LaTeX

- **Slide thuyết trình (15 trang):** Mở trực tiếp [`slides/index.html`](slides/index.html) hoặc xem [`slides/presentation.md`](slides/presentation.md).
- **Báo cáo LaTeX (13 chương mục):** `reports/latex/main.tex`
  ```bash
  cd reports/latex && pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
  ```

---

## 7. Nguyên Tắc Đạo Đức và An Toàn

- **Bản chất dữ liệu:** Dữ liệu mô phỏng được gắn nhãn minh bạch `synthetic`; các phát hiện từ Pew ATP Wave 127 là dữ liệu tự báo cáo tại Mỹ (năm 2023), khác quốc gia/năm/cấu niệm với Estonia (Sein et al., 2026) nên chỉ đối chiếu xu hướng và không kết luận nhân quả.
- **Strictly Offline:** Cơ chế `assert_local_only()` chặn mọi truy vấn ra Internet ngoài localhost.
- **Bảo mật & Dữ liệu thô:** Các tệp `.zip` và dữ liệu ngoại tại thô không commit lên Git (đã khai báo trong `.gitignore`); tính toàn vẹn được đối chiếu qua `data/MANIFEST.json`.
- **Chi tiết nghiệm thu:** Xem tệp [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md).
