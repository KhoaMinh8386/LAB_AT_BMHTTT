# Tham chiếu Kết quả v1 Chính thức (v1 Reference)

Tài liệu này ghi nhận trạng thái đóng băng của mô hình v1 trước khi thực hiện hiệu chuẩn ngoại tại (v2).

## Run v1 Chính thức
- **Đường dẫn:** `experiments/runs/matrix_run_20261026_170227/results.parquet` (đồng bộ với `experiments/runs/results.parquet`)
- **SHA-256:** `196101c4a8ac2db5b53e3aeb6c901fcead7aed5c4f111fa50708742e0c7654a6`
- **Số dòng:** 14,400 lượt (8 cấu hình × 3 seed × 60 persona × 10 kịch bản)
- **Kết quả chính:**
  - **H1 (Strict Task Success):** Baseline `31.78%` → Variant `43.33%`
  - **H2 (Simulated SUS Score):** Baseline `59.95` → Variant `76.94`

## Ghi chú Kiểm toán Git (`experiments/runs/results.parquet`)
- Phiên bản tại `HEAD` (`b8d2c249a98c30d3ec4d707d5422551f7632427ad1bfaec7265be94d54da4e4f`, tương ứng `matrix_run_20261025_174546`) và phiên bản hiện tại (`196101c4a8ac2db5b53e3aeb6c901fcead7aed5c4f111fa50708742e0c7654a6`, tương ứng `matrix_run_20261026_170227`) đều có **14,400 dòng**.
- Hai DataFrame chỉ khác nhau ở cột `run_id` (timestamp của lần chạy); toàn bộ các cột kết quả số học (`strict_task_success`, `sus_score`, v.v.) giống hệt nhau.
