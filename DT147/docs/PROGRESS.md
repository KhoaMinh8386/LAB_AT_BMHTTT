# Tiến Độ Dự Án DT147: Đánh Giá Hỗ Trợ An Ninh Không Chính Thức Cho Người Dùng Gia Đình

Tài liệu này theo dõi lộ trình và trạng thái thực hiện các Phase (0–9) của dự án `dt147-informal-support`.

---

## Tổng quan lộ trình

| Phase | Nội dung chính | Trạng thái | Commit | Ghi chú |
|---|---|---|---|---|
| **Phase 0** | Khởi tạo repo, môi trường, seed, logging, guards, CI, test cơ sở | **COMPLETED** | `35c5d91` | 25 tests pass, linter clean |
| **Phase 1** | Đọc paper `tyag006.pdf`, lập `paper_card.md`, `repro_mapping.md`, L1–L9 | **COMPLETED** | `1167d9f` | Đã đọc PDF, lập paper_card, mapping & 9 hạn chế |
| **Phase 2** | Dữ liệu, mã hóa Bảng 4, 5, 6, MANIFEST, kiểm tra sai lệch (3.01% vs 3.10%) | **COMPLETED** | `6a7fc6e` | CSV Table 4, 5, 6, validation, dedup, split, manifest |
| **Phase 3** | Ethics, protocol, persona generator (Table 5), scenario catalog (≥8) | **COMPLETED** | `cd1130d` | Ethics, protocols, Table 5 persona generator, 10 task scenarios, coverage report |
| **Phase 4** | EDA, threat model (STRIDE), tiêu chí thành công, `prereg.md` | **COMPLETED** | `a06218a` | EDA pipeline, threat model (STRIDE), preregistration H1-H4 |
| **Phase 5** | Baseline guide, Role-aware variant, Simulation agents, SUS, Thematic, Unit/Neg tests | **COMPLETED** | `ed6fc41` | Baseline & Variant guides, CognitiveAgent, SUS model, Dual-coder Thematic, Saturation, 81 tests |
| **Phase 6** | Ma trận thực nghiệm (≥3 seeds, khuyến nghị 10 seeds), runner, artifact tracking | **COMPLETED** | `2268d6d` | Ma trận 14,400 runs (3 seeds, 8 guides, 60 personas, 10 scenarios), lưu artifacts & parquet |
| **Phase 7** | Đánh giá thống kê (CI, Holm, effect sizes), error analysis, ablation, sensitivity | **COMPLETED** | `386dc23` | H1 & H2 pass, H3 honest reporting, 7 tables & 5 figures, 94 tests |
| **Phase 8** | Prototype web offline, task runner, offline SUS form, Docker demo | **COMPLETED** | `c77b220` | Web prototype 100% offline, 10 scenarios, SUS Brooke 1996, script 04:15, 101 tests |
| **Phase 9** | Báo cáo 20–30 trang LaTeX, slides, video script, clean secrets, checklist | **COMPLETED** | `ad5cf65` | LaTeX 15 files, 15 slides, clean secrets, checklist 11/11, 106 tests |

---

## Chi tiết các Phase

### Phase 0: Khởi tạo và môi trường
- [x] Tạo cấu trúc thư mục repo theo chuẩn đặc tả
- [x] Khởi tạo Git repository (`git init`)
- [x] Tạo file cấu hình môi trường: `pyproject.toml`, `requirements.txt`, `requirements.lock`, `.gitignore`, `.env.example`, `.pre-commit-config.yaml`
- [x] Xây dựng `Makefile` và script tương thích Windows (`make.ps1`, `make.bat`)
- [x] Xây dựng `Dockerfile` và `docker-compose.yml`
- [x] Cấu hình GitHub Actions CI (`.github/workflows/ci.yml`)
- [x] Triển khai `src/dt147/utils/seed.py`: `set_global_seed(seed)`
- [x] Triển khai `src/dt147/utils/logging.py`: logger JSONL với `run_id`, timestamp, git SHA, config hash
- [x] Triển khai `src/dt147/utils/hardware.py`: thu thập CPU, RAM, OS, Python, package versions
- [x] Triển khai `src/dt147/utils/guards.py`: `assert_local_only()` chặn network calls ra ngoài
- [x] Viết unit tests cho Phase 0 (`tests/unit/test_phase0_utils.py`)
- [x] Kiểm tra `make setup && make test` pass

### Phase 1: Đọc paper và lập phiếu tái lập
- [x] Kiểm tra sự tồn tại của `papers/tyag006.pdf`
- [x] Lập `papers/paper_card.md` đối chiếu chi tiết `[p.X]`
- [x] Lập `docs/repro_mapping.md`
- [x] Lập `docs/limitations.md` ghi nhận đầy đủ hạn chế L1–L9

### Phase 2: Dữ liệu, Manifest và Mã hóa bảng của Paper
- [x] Mã hóa Bảng 4 (`data/raw/paper_tables/table4_survey_mapping.csv`)
- [x] Mã hóa Bảng 5 (`data/raw/paper_tables/table5_demographics.csv`)
- [x] Mã hóa Bảng 6 (`data/raw/paper_tables/table6_needs.csv`)
- [x] `validate_paper_tables.py` + phát hiện sai lệch (3.01% vs 3.10%, tuổi 18-34)
- [x] `MANIFEST.json` với sha256 checksums, licenses, metadata
- [x] `download.py`, `prepare.py`, `dedup.py`, `split.py` (chống rò rỉ ID)

### Phase 3: Ethics, Protocol, Personas, Task Scenarios
- [x] `docs/ethics.md`, `protocols/`
- [x] Pydantic Persona schema + generator theo phân phối biên Table 5 + validators
- [x] Scenarios catalog (≥8 kịch bản ánh xạ Q7–Q9)
- [x] Bảng phủ coverage `scenario_coverage_vs_table4.csv`

### Phase 4: EDA, Threat Model, Tiêu chí thành công
- [x] `analysis/eda.py` (nhân khẩu, độ phức tạp scenario, xếp hạng nhu cầu, 3 bảng + 3 hình headless)
- [x] `docs/threat_model.md` (tài sản, ranh giới tin cậy, STRIDE, số liệu thực nghiệm paper, 5 nguyên tắc guide)
- [x] Cam kết `docs/prereg.md` trước Phase 6 (khóa giả thuyết H1–H4, kiểm định, Holm, bootstrap, null variant)
- [x] Unit tests Phase 4 (`tests/unit/test_phase4_eda_prereg.py`: 58/58 tests pass)
- [x] CLI `dt147 eda` và target `make eda` hoạt động chuẩn xác

### Phase 5: Baseline, Biến thể, Mô phỏng và Công cụ phân tích
- [x] Baseline guide (`guides/baseline.py`, `content/baseline_faq.md`)
- [x] Role-aware guide variant (`guides/variant.py`, `content/variant_role_aware.md`, ablation toggles) & Null control
- [x] Simulation engine (`agent.py`, `usability_sim.py`, `sus_model.py`, `interview_sim.py`)
- [x] `thematic.py` (dual coders, Cohen's kappa) & `saturation.py` (Monte Carlo discovery curves, seed stability)
- [x] Pilot runners `dt147 run --guide baseline` và `dt147 run --guide variant`
- [x] Unit tests, integration tests, negative tests, property-based tests (`hypothesis`): 81/81 passed

### Phase 6: Ma trận thí nghiệm có kiểm soát
- [x] Ma trận `configs/experiment_matrix.yaml` với 8 guides x 3 seeds (13, 42, 2026) x 60 personas x 10 scenarios = 14,400 trials
- [x] Runner `dt147 run --matrix` và `make experiments` lưu `experiments/runs/<run_id>/`
- [x] Lưu đầy đủ 7 artifacts: `config.snapshot.yaml`, `git_sha.txt`, `env.txt`, `resources.json`, `timing.json`, `log.jsonl`, `results.parquet`
- [x] Integration tests Phase 6 (`tests/integration/test_phase6_experiment_matrix.py`: 84/84 tests pass)

### Phase 7: Đánh giá, Thống kê, Phân tích lỗi, Ablation, Độ nhạy
- [x] Metrics: Strict/Lenient Task Success, SUS, Cohen's kappa, Saturation point
- [x] Bootstrap 95% CI (2000 resamples), Holm correction, non-parametric tests (McNemar, Wilcoxon)
- [x] Phân tích lỗi và ma trận nhầm lẫn leo thang (Confusion Matrix)
- [x] Ablation study của từng module trong variant (5 component toggles)
- [x] Sensitivity analysis (±20% tham số mô phỏng) & robustness validation
- [x] 7 bảng báo cáo trong `reports/tables/` và 5 biểu đồ trong `reports/figures/`
- [x] CLI `dt147 eval` và unit tests `tests/unit/test_phase7_stats_eval.py` (94/94 tests pass)

### Phase 8: Prototype Demo
- [x] Web tĩnh offline hiển thị baseline vs variant (role switching, ablation toggles, decision tree)
- [x] Task runner tương tác 10 kịch bản (SCN-01 - SCN-10, stopwatch, checklists, escalation triage)
- [x] Form SUS 10 câu chuẩn hóa Brooke (1996) tính điểm tự động thời gian thực & xuất JSON ẩn danh
- [x] Docker compose offline execution (`docker compose up prototype`) & CLI `dt147 demo`
- [x] Kịch bản video demo chi tiết 04:15 (`demo/script.md`) kèm đối chiếu Sein et al. (2026)
- [x] Unit tests Phase 8 (`tests/unit/test_phase8_prototype.py`: 101/101 tests pass toàn hệ thống)

### Phase 9: Báo cáo, Slide, Đóng gói
- [x] Báo cáo 20–30 trang LaTeX hoàn chỉnh (`reports/latex/main.tex` gồm 13 sections và `references.bib`)
- [x] Slide thuyết trình 15 trang (`slides/presentation.md` và viewer `slides/index.html`)
- [x] Demo script chuẩn 04:15 (`demo/script.md`)
- [x] Quét sạch PII/secret (`detect-secrets scan`) & lập `SUBMISSION_CHECKLIST.md` (11/11 tiêu chí đạt)
- [x] Cập nhật hướng dẫn tái lập toàn diện và bảng thời gian chạy trong `README.md`
- [x] Kiểm thử toàn bộ hệ thống: 106/106 tests passed, linter và formatting sạch 100%
