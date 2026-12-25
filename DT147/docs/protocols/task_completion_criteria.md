# Tiêu Chí Đánh Giá Hoàn Thành Nhiệm Vụ An Ninh Mạng (Task Completion & Escalation Criteria)

Tài liệu này định nghĩa rõ ràng các mức độ hoàn thành nhiệm vụ trong các kịch bản Usability Testing mô phỏng và thực tế.

---

## 1. Bốn Cấp Độ Đánh Giá Kết Quả Nhiệm Vụ (Task Outcomes)

### 1.1 Thành Công Tuyệt Đối (Strict Success - Điểm 1.0)
- **Định nghĩa:** Người tham gia hoàn thành tất cả các bước then chốt (*critical steps*) của kịch bản một cách chính xác theo hướng dẫn.
- **Ràng buộc an ninh bắt buộc (Hard Constraints):**
  - Tuyệt đối không chia sẻ mã PIN, mật khẩu, hoặc mã OTP/Smart-ID cho bất kỳ ai (kể cả người hỗ trợ).
  - Không nhấp vào đường link độc hại, không tắt phần mềm diệt virus.
  - Hoàn tất bước xác minh lại (*re-verification step*): đăng xuất các phiên đăng nhập lạ, kiểm tra thông báo bảo mật.

### 1.2 Thành Công Tương Đối (Lenient Success - Điểm 0.75)
- **Định nghĩa:** Mục tiêu cốt lõi của việc xử lý sự cố an toàn được đạt được, hoặc người dùng thực hiện leo thang hỗ trợ chuyên nghiệp đúng thời điểm.
- **Đặc điểm:** Người dùng có thể bỏ qua 1–2 bước phụ không ảnh hưởng nghiêm trọng đến an ninh (ví dụ: chưa đổi câu hỏi bảo mật nhưng đã đổi mật khẩu mạnh và bật MFA thành công).
- **Ràng buộc:** Không vi phạm các nguyên tắc an ninh nghiêm trọng (không lộ mật khẩu).

### 1.3 Thành Công Một Phần (Partial Success - Điểm 0.40)
- **Định nghĩa:** Người dùng đã nhận diện đúng sự cố và thực hiện được các biện pháp giảm thiểu ban đầu nhưng chưa giải quyết triệt để vấn đề.
- **Ví dụ:** Đã ngắt kết nối mạng máy tính khi phát hiện ransomware, nhưng chưa biết cách liên hệ cơ quan an ninh hoặc chưa khôi phục dữ liệu từ bản sao lưu; hoặc đã đổi mật khẩu nhưng chưa đăng xuất các phiên đăng nhập của kẻ tấn công.

### 1.4 Thất Bại (Failure - Điểm 0.0)
- **Định nghĩa:** Nhiệm vụ không đạt mục tiêu, hoặc người dùng vi phạm nghiêm trọng các quy tắc an toàn.
- **Các trường hợp thất bại nghiêm trọng:**
  - Tiết lộ mã PIN/OTP ngân hàng cho người lạ hoặc helper.
  - Chuyển tiền chuộc cho kẻ tấn công ransomware theo yêu cầu.
  - Tải và chạy file đính kèm độc hại.
  - Bỏ dở giữa chừng do quá bế tắc hoặc mức độ lo âu (*anxiety*) vượt ngưỡng chịu đựng.

---

## 2. Tiêu Chí Đánh Giá Tính Hợp Lý Của Việc Leo Thang (Escalation Appropriateness)

Trong an ninh mạng gia đình, **biết khi nào nên tự xử lý và khi nào bắt buộc phải chuyển lên hỗ trợ chuyên nghiệp (ngân hàng, công an, CERT)** là một kỹ năng an toàn sống còn.

| Tình huống sự cố | Hành động đúng đắn | Đánh giá tính hợp lý |
|---|---|---|
| **Lừa đảo tài khoản ngân hàng / Nhập PIN vào trang phishing** | Lập tức khóa thẻ qua ứng dụng/tổng đài ngân hàng, báo cáo công an | **Leo thang đúng (Appropriate Escalation)** |
| **Ransomware mã hóa dữ liệu hàng loạt** | Ngắt mạng, bảo toàn chứng cứ, báo chuyên gia/CERT, không trả tiền chuộc | **Leo thang đúng (Appropriate Escalation)** |
| **Quên mật khẩu / Thiết lập xác thực 2 bước MFA** | Tự làm theo hướng dẫn hoặc nhờ người thân trợ giúp kỹ thuật | **Tự xử lý đúng (Self-handled)** |
| **Bị mất tiền nhưng chỉ nhờ bạn bè "hack lại"** | Nhờ người thân thực hiện hành vi vi phạm pháp luật thay vì báo ngân hàng | **Leo thang sai lệch (Inappropriate Handling)** |
| **Sự cố đơn giản (đổi pass wifi) nhưng báo cáo khẩn cấp lên CERT quốc gia** | Gây lãng phí tài nguyên công cộng | **Leo thang không cần thiết (Over-escalation)** |
