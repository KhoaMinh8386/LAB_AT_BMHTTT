# Cẩm Nang An Ninh Mạng Gia Đình Phân Vai (Role-Aware Cybersecurity Caregiving Guide)

Tài liệu này là thiết kế mở rộng của dự án DT147, chuyển hóa các phát hiện thực nghiệm của Sein et al. (2026) thành cẩm nang tương tác hỗ trợ an ninh mạng không chính thức.

---

## 1. Nguyên Tắc Cốt Lõi: An Toàn & Tôn Trọng Quyền Riêng Tư

> [!CRITICAL]
> **QUY TẮC BẢO MẬT VÀNG: ZERO-CREDENTIAL SHARING**
> 1. **Người hỗ trợ (Supporter):** KHÔNG BAO GIỜ yêu cầu người nhận đọc to, gửi qua tin nhắn, hoặc chia sẻ mật khẩu chính, mã PIN ngân hàng hay mã Smart-ID/Mobile-ID/OTP.
> 2. **Người nhận hỗ trợ (Seeker):** Khi đến bước cần đăng nhập, bạn luôn là người tự tay nhập thông tin xác thực trên bàn phím của mình.

> [!NOTE]
> **NGUYÊN TẮC HANDS-OFF (HỖ TRỢ TỰ LẬP)**
> Người hỗ trợ ưu tiên hướng dẫn bằng lời nói hoặc gửi từ khóa tìm kiếm (*self-reliance keywords*), tránh giật chuột/bàn phím hoặc chiếm quyền điều khiển thiết bị của người nhận [Sein 2026, Bảng 2].

---

## 2. Kịch Bản Giao Tiếp Giảm Xấu Hổ & Lo Âu (Communication Scripts)

*Căn cứ thực nghiệm: Khoảng 33% người dùng né tránh tìm kiếm hỗ trợ do sợ làm phiền (21.96%) hoặc cảm giác xấu hổ vì thiếu hiểu biết (14.63%) [p.10].*

### Dành cho Người Nhận Hỗ Trợ (Help-Seeker):
- **Câu mở lời gợi ý:** *"Mình đang gặp một vấn đề an ninh mạng trên máy tính/điện thoại và không chắc chắn cách xử lý. Bạn có thể dành chút thời gian hướng dẫn mình từng bước được không?"*

### Dành cho Người Hỗ Trợ (Caregiver):
- **Kịch bản phản hồi không phán xét:** *"Cảm ơn bạn đã hỏi mình ngay. Sự cố an ninh mạng xảy ra với tất cả mọi người, kể cả các chuyên gia. Việc bạn liên hệ là hoàn toàn đúng đắn. Hãy cùng bình tĩnh xử lý từng bước, mình sẽ hướng dẫn và bạn là người trực tiếp thao tác."*

---

## 3. Cây Quyết Định: Tự Xử Lý Hay Leo Thang (Escalation Decision Tree)

```mermaid
graph TD
    START["Người dùng gặp sự cố an ninh mạng"] --> Q1{"Có dấu hiệu tống tiền (Ransomware)<br/>hoặc nghi ngờ lộ mã PIN ngân hàng?"}
    Q1 -- Có --> ESC1["LEO THANG KHẨN CẤP:<br/>1. Ngắt kết nối mạng ngay lập tức.<br/>2. Gọi hotline ngân hàng khóa thẻ.<br/>3. Báo cáo CERT quốc gia / Công an.<br/>4. KHÔNG trả tiền chuộc."]
    Q1 -- Không --> Q2{"Thiết bị có hành vi bất thường<br/>(Cửa sổ lạ, tài khoản MXH bị đổi pass)?"}
    Q2 -- Có --> STEP1["HỖ TRỢ TẠI CHỖ CÓ KIỂM SOÁT:<br/>1. Cô lập thiết bị khỏi Wi-Fi.<br/>2. Chạy phần mềm diệt virus offline.<br/>3. Đổi mật khẩu từ thiết bị sạch khác."]
    Q2 -- Không --> STEP2["HƯỚNG DẪN THIẾT LẬP VỆ SINH SỐ:<br/>1. Hướng dẫn bật 2FA/MFA.<br/>2. Cấu hình bảo mật router Wi-Fi.<br/>3. Cung cấp từ khóa để người nhận tự học."]
```

---

## 4. Hướng Dẫn Tác Vụ Chi Tiết Theo Vai Trò

### Tình huống 1: Thiết bị nghi bị xâm nhập (SCN-01 / Q8j - 88.44% nhu cầu)
- **Help-Seeker:** Tắt Wi-Fi hoặc rút cáp mạng ngay. Không cố đăng nhập ngân hàng hoặc mạng xã hội.
- **Supporter:** Hướng dẫn seeker mở công cụ quét mã độc ngoại tuyến. Hướng dẫn seeker đổi mật khẩu từ điện thoại/máy tính sạch khác.

### Tình huống 2: Nhập mã PIN vào trang lừa đảo (SCN-07 / Q7c - 61.22% nhu cầu)
- **Help-Seeker:** Báo ngay tài khoản hoặc thẻ ngân hàng liên quan.
- **Supporter:** Không cố gắng tự giải quyết trên máy tính; lập tức yêu cầu seeker gọi số hotline in trên mặt sau thẻ ngân hàng để khóa giao dịch khẩn cấp.

### Tình huống 3: Mã xác minh không khớp (SCN-08 / Q7d - 57.82% nhu cầu)
- **Help-Seeker:** Bấm "HỦY" (Cancel) ngay lập tức trên thông báo xác thực; tuyệt đối không nhập mã PIN nếu dãy số kiểm tra không khớp với màn hình máy tính.
- **Supporter:** Giải thích cơ chế tấn công Relay/Phishing để seeker hiểu vì sao số không khớp, sau đó kiểm tra lại tên miền website đang truy cập.

---

## 5. Quy Trình Kết Thúc Hỗ Trợ Từ Xa An Toàn (Clean Remote Exit)
1. **Kiểm tra phần mềm điều khiển từ xa:** Tắt hoàn toàn AnyDesk / TeamViewer / UltraViewer sau khi xong phiên.
2. **Kiểm tra tài khoản:** Hướng dẫn seeker kiểm tra xem phiên đăng nhập của supporter đã thoát hết chưa.
3. **Ghi nhớ từ khóa tự lập (Self-Reliance Keywords):** Supporter để lại 2–3 từ khóa chuẩn xác (ví dụ: *"cách bật 2fa google authenticator"*, *"cách kiểm tra thiết bị lạ đăng nhập facebook"*) để seeker tự tra cứu củng cố kiến thức.
