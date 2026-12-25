# Sổ Ghi Nhận Quyết Định Kiến Trúc (Architecture Decision Records - ADR)

Tài liệu này lưu trữ các quyết định kỹ thuật và thiết kế trong dự án DT147.

---

## ADR-0001: Khởi tạo môi trường, tương thích đa nền tảng và chế độ Offline Mặc định

- **Ngày quyết định:** 2026-10-25
- **Trạng thái:** Accepted
- **Bối cảnh:**
  - Dự án yêu cầu chạy tái lập độc lập, hỗ trợ cả Linux/Docker và môi trường Windows của nhà nghiên cứu.
  - Hệ thống hiện tại sử dụng Windows với PowerShell và Python 3.14. Dự án yêu cầu Python 3.11+.
  - Nguyên tắc bất biến 3 yêu cầu an toàn, chạy hoàn toàn cục bộ, không quét hay gửi request ra mạng thật.
- **Quyết định:**
  1. Hỗ trợ cả `Makefile` (tiêu chuẩn POSIX cho Docker/Linux) và `make.bat`/`make.ps1` (tiêu chuẩn Windows PowerShell) với cùng giao diện lệnh: `make setup`, `make test`, `make data`, `make run`, `make eval`, `make all`.
  2. Mặc định toàn bộ engine mô phỏng và phân tích chạy ở chế độ **Offline & Deterministic (Rule-based)** với seed cố định.
  3. Cài đặt guard module `src/dt147/utils/guards.py` với hàm `assert_local_only()` kiểm tra và chặn mọi thao tác mạng hướng ra ngoài domain hoặc IP ngoài máy chủ cục bộ.
- **Hệ quả:**
  - Đảm bảo tính tái lập 100% không phụ thuộc API bên ngoài hoặc thay đổi mạng.
  - Người dùng có thể chạy `make test` hoặc `make setup` trực tiếp trên cả Linux và Windows.
