# Mục 4.11: Kiểm chứng Ngoại tại và Hiệu chuẩn Mô hình (v2)

Đoạn văn dưới đây được tổng hợp tự động từ kết quả thực nghiệm v2 (`experiments/runs/v2_run/results_v2.parquet`, `reports/external/validation.md`, `reports/external/tables/s9_sensitivity_sweep.csv`). Lưu ý: dữ liệu ngoại tại chính (`Southampton PMT`, $n=800$) được thu thập tại Vương quốc Anh (bối cảnh dữ liệu y tế, nền tảng Prolific), và bộ dữ liệu phụ `CyberSafe` ($n=331$ người lớn sau khi loại 51 người dưới 18 tuổi) có chất lượng `suspect` nên chỉ dùng cho phân tích độ nhạy. Mô hình đại lý không được chạy trên người thật.

| Chỉ số / Thành phần | Kết quả v1 (Baseline → Variant) | Kết quả v2 (Hiệu chuẩn ngoại tại) | Ghi chú |
| :--- | :---: | :---: | :--- |
| **H1 (Strict Task Success)** | 31.78% → 43.33% (+11.55 điểm %) | 11.44% → 23.56% (+12.12 điểm %) | Đánh giá trên 5.400 lượt (3 seed × 60 persona × 10 kịch bản) |
| **H2 (Simulated SUS Score)** | 59.95 → 76.94 (+16.99 điểm) | 62.24 → 78.29 (+16.05 điểm) | Cải thiện ổn định trên phân bố kỹ năng mới |
| **H4 (Giảm lộ PIN & nhường thiết bị)** | — | PIN: 18.00% → 4.22%; Thiết bị: 10.44% → 3.06% | Giả định thiết kế $\delta \sim \text{Beta}(\alpha, \beta)$ |
| **Đối chứng âm (`null_variant`, $\delta=1$)** | — | Strict = 10.11%, SUS = 62.25 | Hiệu ứng $\approx 0$ so với Baseline |
| **Posterior-predictive (vs Bảng 6)** | — | Spearman $\rho = -0.195$, MAE = 8.50 điểm % | **KHÔNG ĐẠT** ngưỡng $\rho \ge 0.50$ trong `prereg_v2.md` |

Hình minh họa độ nhạy S9: `reports/external/figures/fig_s9_tornado.png`.
Bảng độ nhạy S9: `reports/external/tables/s9_sensitivity_sweep.csv`.
