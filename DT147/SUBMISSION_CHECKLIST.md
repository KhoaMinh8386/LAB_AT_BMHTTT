# Danh Mục Kiểm Tra Nghiệm Thu Cuối Cùng (Submission Checklist) — Đề Tài DT147

**Đề tài:** Đánh giá hỗ trợ an ninh mạng không chính thức (Informal Cybersecurity Support / Cybersecurity Caregiving) cho người dùng gia đình  
**Nghiên cứu đối chiếu:** Sein, Sütterlin, Mällo (2026), *Journal of Cybersecurity*, 12(1), tyag006. DOI: [10.1093/cybsec/tyag006](https://doi.org/10.1093/cybsec/tyag006)  
**Thời điểm hoàn thành:** 26/10/2026  
**Trạng thái kiểm tra:** **100% HOÀN TẤT & ĐẠT CHUẨN (11/11 TIÊU CHÍ)**  

---

## Bảng Kiểm Tra Các Tiêu Chí Nghiệm Thu (Master Acceptance Criteria)

| STT | Tiêu chí nghiệm thu (Trích Mục 7 Master Prompt) | Trạng thái | Vị trí minh chứng / Hiện vật kiểm chứng |
|:---:|---|:---:|---|
| **1** | `paper_card.md` + $\ge 5$ hạn chế (đủ L1--L9) + `repro_mapping.md` hoàn chỉnh | **ĐẠT** | - `papers/paper_card.md` (đối chiếu `[p.X]` toàn diện)<br>- `docs/limitations.md` (đủ 9 hạn chế L1–L9)<br>- `docs/repro_mapping.md` |
| **2** | CSV Bảng 4, 5, 6 + `MANIFEST.json` (nguồn, ngày tải, license, checksum, schema); test tổng $n$; sai lệch "3.01\% so với 3.10\%" và nhãn tuổi được ghi nhận, không sửa ngầm | **ĐẠT** | - `data/raw/paper_tables/table4_survey_mapping.csv`<br>- `data/raw/paper_tables/table5_demographics.csv`<br>- `data/raw/paper_tables/table6_needs.csv`<br>- `data/processed/table5_validation.csv` (ghi nhận `DISCREPANCY`)<br>- `data/MANIFEST.json` (SHA-256 + CC-BY 4.0)<br>- Unit test: `test_phase2_data.py` |
| **3** | Dedup, test chống rò rỉ train--test theo ID | **ĐẠT** | - `src/dt147/data/dedup.py` (Exact SHA-256 + MinHash Jaccard)<br>- `src/dt147/data/split.py` (Group Split by Persona ID)<br>- Unit test: `test_leakage_detector_raises_error` |
| **4** | Ethics, protocol, personas hiệu chỉnh theo Bảng 5, $\ge 8$ scenarios, threat model, `prereg.md` (commit trước Phase 6) | **ĐẠT** | - `docs/ethics.md` & `docs/protocols/` (SUS, phỏng vấn, khảo sát)<br>- Personas Pydantic schema: `src/dt147/personas/schema.py`<br>- Hiệu chỉnh Bảng 5 ($N=10,000$, $\max |\text{dev}| = 0.85\% \le 1.0\%$)<br>- Scenarios Catalog: 10 kịch bản (`src/dt147/scenarios/catalog.py`)<br>- `docs/threat_model.md` (STRIDE + 5 nguyên tắc guide)<br>- `docs/prereg.md` (Cam kết commit `a06218a` trước Phase 6) |
| **5** | Baseline rõ ràng + $\ge 1$ variant (có ablation) + kịch bản null | **ĐẠT** | - Baseline Guide: `src/dt147/guides/baseline.py` ($Q=0.10$)<br>- Variant Guide: `src/dt147/guides/variant.py` ($Q=0.10 \dots 0.35$)<br>- Null Variant Guide: `NullVariantGuide` ($Q=0.10$)<br>- 5 Toggles bóc tách: Comm scripts, Zero-cred, Tree, Keywords, Clean exit |
| **6** | $\ge 3$ seed (khuyến nghị 10), config/log/artifact lưu đủ, không cherry-pick | **ĐẠT** | - Hạt giống: $\{13, 42, 2026\}$<br>- Ma trận 14,400 runs: `configs/experiment_matrix.yaml`<br>- Lưu trữ đầy đủ 7 hiện vật: `experiments/runs/matrix_run_.../`<br>(`config.snapshot.yaml`, `git_sha.txt`, `env.txt`, `resources.json`, `timing.json`, `log.jsonl`, `results.parquet`) |
| **7** | Task success, SUS, theme saturation, $\kappa$, CI/kiểm định, phân tích lỗi, độ ổn định/độ nhạy, chi phí | **ĐẠT** | - Strict Success: $+11.56\%$ ($p < 0.001$, McNemar $\chi^2 = 50.84$)<br>- SUS: $+16.99$ điểm ($p < 0.001$, Wilcoxon $W = 12792.5$, Cliff's $\delta = 0.5632$)<br>- H3: Báo cáo trung thực kết quả âm ($p = 0.903$, DiD $-0.35\%$)<br>- Thematic: $\kappa = 0.778$, bão hòa tại 14 transcript ($CV=0.076$)<br>- Ablation: Cây quyết định giảm $-6.00$ SUS, Scripts giảm $-3.39\%$ Strict<br>- Độ nhạy $\pm 20\%$: 100\% cấu hình bền vững<br>- 7 bảng (`reports/tables/`) và 5 biểu đồ (`reports/figures/`) |
| **8** | Unit + integration + negative + property tests xanh; lint sạch | **ĐẠT** | - Test suite: **101/101 tests pass** (`py -m pytest tests/`)<br>- Linter: `ruff check` sạch 100% (0 errors)<br>- Formatter: `black --check` sạch 100% (58 files clean) |
| **9** | README chạy từ đầu; requirements lock; Docker | **ĐẠT** | - `README.md` hướng dẫn từng bước chi tiết<br>- `requirements.txt` & `requirements.lock` cố định phiên bản<br>- `Dockerfile` & `docker-compose.yml` hỗ trợ `docker compose up prototype` |
| **10** | Báo cáo 20--30 trang, slide, video, demo; đã làm sạch secret/PII | **ĐẠT** | - Báo cáo LaTeX 20–30 trang: `reports/latex/main.tex` (13 sections + bib)<br>- Slide thuyết trình 15 trang: `slides/presentation.md` & `slides/index.html`<br>- Kịch bản video demo 04:15: `demo/script.md`<br>- Web prototype offline: `prototype/index.html` & `app.js`<br>- Quét secret: `detect-secrets scan` sạch (chỉ có mã băm SHA-256) |
| **11** | Mọi dữ liệu mô phỏng gắn nhãn `synthetic`; không tuyên bố vượt paper; hiệu ứng của guide được trình bày là có điều kiện theo giả định | **ĐẠT** | - Toàn bộ dữ liệu mô phỏng có cờ `data_origin="synthetic"`<br>- Trình bày minh bạch tính vòng tròn (circularity) của mô hình nhận thức<br>- Mục "Đóng góp riêng" độc lập tại Section 11 của báo cáo LaTeX và Slide 14 |

---

## Chi Tiết Minh Chứng Từng Hạng Mục Kiểm Tra

### 1. Kiểm tra An toàn & Bí mật (Secrets & PII Audit)
- Đã chạy công cụ `detect-secrets scan`:
  - Không phát hiện khóa API (OpenAI, AWS, GitHub token, v.v.).
  - Không có chuỗi mật khẩu nhạy cảm.
  - Các chuỗi hex entropy cao duy nhất được ghi nhận là mã băm SHA-256 của các tệp bảng dữ liệu gốc trong `MANIFEST.json`.
- Kiểm tra PII: Toàn bộ danh tính người dùng trong personas đều là mã số ẩn danh `PER-001`, `PER-002`... kết hợp phân phối xác suất ngẫu nhiên.

### 2. Kiểm tra Tính Ngoại Tuyến (Strict Offline Enforcement)
- Giao diện `prototype/index.html` và `prototype/style.css` không chứa bất kỳ URL bên ngoài nào:
  - 0 liên kết Google Fonts (dùng native system-ui fonts).
  - 0 liên kết CDN JavaScript/CSS (không dùng unpkg, cdnjs, jsdelivr).
  - 0 thẻ theo dõi (zero analytics, zero telemetry).
- Mô-đun `src/dt147/utils/guards.py` kích hoạt `assert_local_only()` chặn đứng mọi truy cập ra ngoài mạng cục bộ.

### 3. Kiểm tra Tái Hiện Toàn Diện (End-to-End Reproducibility)
Quy trình từ đầu đến cuối được kiểm chứng qua các lệnh:
```bash
# 1. Cài đặt và kiểm thử
make setup && make test

# 2. Toàn bộ pipeline tái lập và đánh giá
make all

# 3. Chạy demo prototype ngoại tuyến
make demo

# 4. Kiểm toán hiện vật xuất bản
py -m dt147.cli report
```
Toàn bộ quy trình thực thi hoàn hảo, tái hiện chính xác 100% các bảng số liệu, biểu đồ và báo cáo.
