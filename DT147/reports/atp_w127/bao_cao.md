# Báo cáo Phân tích Pew ATP Wave 127 & Đối chiếu Sein và cộng sự (2026)

## 1. Dữ liệu & Kiểm tra Bước 0–1
- **Notebook gốc (`00_replicate_survey_tables_complete.ipynb`):** 12/12 ô mã chạy được không lỗi; tất cả tệp tham chiếu tồn tại. Bảng chéo (mục 4) và nhóm ANOVA (mục 5) là dữ liệu dựng để khớp số đã công bố — **không phải dữ liệu thật**, không dùng để huấn luyện hay kiểm định. Mục 11 ghi nhận **`posterior_predictive_pass = False` (`spearman_rho = -0.195`, `mae_pp = 8.5`)** — giữ nguyên.
- **Tệp dữ liệu thật:** `W127_May23/W127_May23/ATP W127.sav` (`5.101` dòng × `147` biến, đọc bằng `pyreadstat`, không lọc quốc gia).
- **Biến mục tiêu (khớp 100% dự kiến):**
  - `y1` (`PWMAN_W127`): `1=1645`, `0=3297`, thiếu `159` (`54` mã 99 + `105` NaN).
  - `y2` (`PWPREF_W127`): `1=2653`, `0=2304`, thiếu `144` (`39` mã 99 + `105` NaN).
  - `y3` (`UPDATEPREF_a_W127`): `1=3852`, `0=918`, thiếu `331` (`31` mã 99 + `300` NaN).
- **Không có biến hành vi bật 2FA** (`DKQ8_W127` chỉ đo kiến thức).

## 2. Kết quả So sánh 4 Thuật toán + Dummy (TB ± ĐLC qua 3 seed: 42, 123, 2026)
- **y1_PWMAN | Bộ A:** cao nhất là `LogisticRegression` (Balanced Acc = 0.5981 ± 0.0149, AUC = 0.6371 ± 0.0206); đứng thứ hai là `XGBoost` (0.5974 ± 0.0137) → chênh lệch 0.0007 (chưa thấy khác biệt rõ ràng). Dummy: BAcc = 0.4991 ± 0.0035.
- **y1_PWMAN | Bộ B:** cao nhất là `LogisticRegression` (Balanced Acc = 0.6209 ± 0.0086, AUC = 0.6613 ± 0.0069); đứng thứ hai là `RandomForest` (0.6148 ± 0.0077) → chênh lệch 0.0061 (chưa thấy khác biệt rõ ràng). Dummy: BAcc = 0.4991 ± 0.0035.
- **y2_PWPREF | Bộ A:** cao nhất là `CHAID` (Balanced Acc = 0.5216 ± 0.0069, AUC = 0.5308 ± 0.0081); đứng thứ hai là `LogisticRegression` (0.5214 ± 0.0088) → chênh lệch 0.0002 (chưa thấy khác biệt rõ ràng). Dummy: BAcc = 0.4996 ± 0.0035.
- **y2_PWPREF | Bộ B:** cao nhất là `RandomForest` (Balanced Acc = 0.5753 ± 0.0055, AUC = 0.6017 ± 0.0091); đứng thứ hai là `LogisticRegression` (0.5732 ± 0.0099) → chênh lệch 0.0021 (chưa thấy khác biệt rõ ràng). Dummy: BAcc = 0.4996 ± 0.0035.
- **y3_UPDATEPREF | Bộ A:** cao nhất là `LogisticRegression` (Balanced Acc = 0.5634 ± 0.0422, AUC = 0.5850 ± 0.0440); đứng thứ hai là `RandomForest` (0.5493 ± 0.0153) → chênh lệch 0.0141 (chưa thấy khác biệt rõ ràng). Dummy: BAcc = 0.5053 ± 0.0092.
- **y3_UPDATEPREF | Bộ B:** cao nhất là `LogisticRegression` (Balanced Acc = 0.6021 ± 0.0271, AUC = 0.6372 ± 0.0303); đứng thứ hai là `XGBoost` (0.5990 ± 0.0287) → chênh lệch 0.0031 (chưa thấy khác biệt rõ ràng). Dummy: BAcc = 0.5053 ± 0.0092.

> **Lưu ý phương pháp:** Tiền xử lý nằm hoàn toàn trong `Pipeline`. Mất cân bằng lớp xử lý bằng `class_weight='balanced'` (LogReg, RandomForest), `scale_pos_weight` (XGBoost); **CHAID không hỗ trợ `class_weight`**. Không dùng trọng số khảo sát `WEIGHT_W127` khi huấn luyện và chạy Chi-square.

## 3. Đối chiếu với Sein và cộng sự (2026)
- **Trình quản lý mật khẩu:** Sein Q8a đo *nhu cầu được trợ giúp* (`53,06%`, n=147); ATP `PWMAN_W127` đo *việc đang sử dụng*. Đặt cạnh nhau, không tính chênh lệch.
- **Cập nhật hệ điều hành & Ưu tiên mật khẩu:** Không có mục tương ứng trong `tyag006.pdf`.
- **Liên hệ nhân khẩu học (Q8a):** Ước tính Cramér's V từ $\chi^2$ Bảng 7 với `N=147` giả định và bảng 3 nhóm trả lời (chi tiết tại `sein_q8a_cramers_v.csv`). Chỉ so xu hướng, không kiểm định khác biệt giữa hai nghiên cứu.
- **Học máy:** Bài báo không huấn luyện mô hình ML nên không so Accuracy/AUC với bài báo.

## 4. Hạn chế
- Khác quốc gia (Mỹ vs Estonia), năm khảo sát (2023 vs 2024), bảng hỏi và cấu niệm biến đo.
- Dữ liệu tự báo cáo (có thể sai lệch nhớ lại và mong muốn xã hội).
- Chi-square và huấn luyện mô hình ML không dùng trọng số khảo sát `WEIGHT_W127`.
- Đây **không phải** là tái lập nghiên cứu gốc và **không** cho phép kết luận nhân quả.
