# Tiền đăng ký Phiên bản 2 (Preregistration v2 — Exploratory / Post-hoc Calibration)

> **Lưu ý:** Tài liệu này là phần mở rộng **khám phá / hậu nghiệm (exploratory)** cho v2. `docs/prereg.md` (đóng băng tại commit `a06218a`) và kết quả v1 (`docs/v1_reference.md`) được giữ nguyên hoàn toàn.

## 1. Giả thuyết Khám phá (v2)
- **H1_v2 (Strict Task Success):** Với quần thể persona hiệu chuẩn từ dữ liệu ngoại tại Southampton (`cap=5.0`), Variant Guide cải thiện Strict Task Success so với Baseline, với độ bất định hiệu ứng mô-đun $\delta \sim \text{Beta}(\alpha, \beta)$.
- **H2_v2 (Simulated SUS Score):** Variant Guide cải thiện điểm SUS mô phỏng so với Baseline.
- **H3_v2 (Skill Interaction):** Kiểm tra lại hiệu ứng tương tác giữa kỹ năng số và loại cẩm nang trên phân bố kỹ năng mới; nếu vẫn âm ($p \ge 0.05$), giữ nguyên kết luận âm.
- **H4_v2 (Absolute Risk Reduction):** Variant Guide làm giảm tuyệt đối (điểm %) các hành vi rủi ro: lộ PIN, nhường điều khiển thiết bị, né tránh nhờ giúp, và lỗi leo thang.

## 2. Ngưỡng Chấp nhận Kiểm chứng Ngoại tại (Validation Thresholds)
- **Posterior-predictive (Bảng 6):** Tương quan Spearman $\rho \ge 0.50$ và $\text{MAE} \le 15.0$ điểm % giữa tỷ lệ "sẽ nhờ giúp" mô phỏng (Baseline) và cột `assistance_needed_pct` trong Bảng 6. Nếu không đạt, báo cáo trung thực là **không đạt**.
- **Chênh lệch giới tính trong kỹ năng:** Khoảng cách giới tính mô phỏng nằm trong khoảng tin cậy 95% của Southampton ($4.199 - 3.849 = 0.350 \pm 0.15$).
- **Đối chứng âm (Falsification):** Khi toàn bộ $\delta = 1.0$, hiệu ứng Variant so với Baseline phải xấp xỉ $0$ (nằm trong CI bootstrap quanh 0).

## 3. Danh sách Giả định (`assumed`)
1. Nội suy đều trong từng khoảng tuổi khi ánh xạ Bảng 5 sang nhãn tuổi Southampton và CyberSafe (`configs/calibration.yaml`, giới hạn L4).
2. Độc lập có điều kiện theo nhân khẩu học khi ghép biến rủi ro Sein với kỹ năng Southampton, kèm phân tích độ nhạy Gaussian copula $\rho \in \{-0.4, -0.2, 0, 0.2, 0.4\}$.
3. Các hệ số điều chỉnh mô-đun cẩm nang $\delta_1, \delta_2, \delta_3, \delta_4$ lấy từ phân bố Beta trong `configs/priors.yaml` (giả định thiết kế, không có dataset kiểm chứng).
4. Các logit offset theo giới/học vấn cho Q22a/Q22d (`male_bad_advice_logit_offset`, `low_edu_pin_logit_offset`).
