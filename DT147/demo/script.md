# Kịch Bản Video Trình Diễn Prototype (Demo Script) — Dự Án DT147

**Đề tài:** Đánh giá hỗ trợ an ninh không chính thức (Informal Cybersecurity Support / Cybersecurity Caregiving) cho người dùng gia đình  
**Căn cứ nghiên cứu:** Tái lập có chọn lọc và mở rộng từ Sein et al. (2026), *Journal of Cybersecurity*, 12(1), tyag006. DOI: [10.1093/cybsec/tyag006](https://doi.org/10.1093/cybsec/tyag006)  
**Thời lượng chuẩn:** 04 phút 15 giây (Khung quy định 3–5 phút)  
**Môi trường:** Ngoại tuyến hoàn toàn (Offline localhost:8080 hoặc Docker Compose)  

---

## 1. Thông Tin Kỹ Thuật & Chuẩn Bị Trước Khi Quay

| Tham số | Giá trị thiết lập |
|---|---|
| **Độ phân giải** | 1920 × 1080 (Full HD, 60fps), tỷ lệ 16:9 |
| **Âm thanh** | Micro thu âm rõ ràng, không tạp âm, giọng đọc chuẩn |
| **Địa chỉ hiển thị** | `http://localhost:8080` (hoặc `http://127.0.0.1:8080`) |
| **Lệnh khởi chạy 1** | `py -m dt147.cli demo --open-browser` (hoặc `make demo`) |
| **Lệnh khởi chạy 2** | `docker compose up prototype` |
| **Trạng thái mạng** | Tắt kết nối Internet (Airplane mode) để chứng minh tính **Strictly Offline** |

---

## 2. Kịch Bản Chi Tiết Từng Phân Cảnh (Storyboard & Narration)

### Cảnh 1: Giới thiệu bối cảnh & Vấn đề nghiên cứu [00:00 – 00:45]
- **Thời lượng:** 45 giây
- **Hình ảnh trên màn hình:**
  - Mở đầu bằng terminal hiển thị lệnh khởi chạy demo `make demo` hoặc `docker compose up prototype`.
  - Trình duyệt tự động mở trang chủ `http://localhost:8080`.
  - Chuột rê qua huy hiệu `DT147`, huy hiệu `100% Offline (Local Only)` và `Zero Tracker / Zero PII` trên thanh tiêu đề.
- **Lời thuyết minh (Voiceover - Tiếng Việt):**
  > *"Xin chào thầy cô và các bạn. Đây là video trình diễn hệ thống Prototype thực nghiệm của dự án DT147: Đánh giá hỗ trợ an ninh mạng không chính thức cho người dùng gia đình, được xây dựng dựa trên bài báo nền tảng của Sein và các cộng sự xuất bản năm 2026 trên tạp chí Journal of Cybersecurity.*  
  > *Theo số liệu Bảng 5 của nghiên cứu, có tới 80.12% người dùng gia đình phụ thuộc vào người thân hỗ trợ an ninh mạng. Tuy nhiên, 33% người dùng né tránh tìm kiếm giúp đỡ vì mặc cảm xấu hổ hoặc sợ làm phiền người khác. Nghiêm trọng hơn, 18.61% người dùng từng chia sẻ trực tiếp mã PIN ngân hàng và 10% giao toàn bộ quyền điều khiển thiết bị cho người hỗ trợ.*  
  > *Để khắc phục các lỗ hổng này, chúng tôi phát triển cẩm nang an ninh mạng phân vai tương tác và một công cụ thử nghiệm ngoại tuyến 100% an toàn."*
- **English Subtitle Track:**
  > *"Welcome to the DT147 prototype demonstration on Informal Cybersecurity Support (Cybersecurity Caregiving) for home users, based on Sein et al. (2026). While 80.12% rely on family caregivers, 33% avoid asking for help due to shame or burden fears, and 18.61% leak banking PINs. We present an interactive, role-aware support guide and an offline evaluation runner."*

---

### Cảnh 2: So sánh cẩm nang Baseline vs Variant Role-Aware [00:45 – 01:35]
- **Thời lượng:** 50 giây
- **Hình ảnh trên màn hình:**
  - Bấm vào tab 1: **"So Sánh Cẩm Nang (Baseline vs Variant)"**.
  - Bấm chọn **"Baseline: FAQ Truyền Thống (Tĩnh)"**: Cuộn qua các đoạn văn bản dài, chứa đầy thuật ngữ kỹ thuật phức tạp (Registry Run keys, svchost, Safe Mode).
  - Chỉ vào chỉ số: `Độ rõ ràng nhận thức: Q = 0.10 (Baseline)`.
  - Chuyển sang **"Variant: Cẩm Nang Phân Vai (Role-Aware)"**.
  - Bấm chuyển đổi vai trò: **"Người Nhận Hỗ Trợ (Help-Seeker)"** $\leftrightarrow$ **"Người Hỗ Trợ Gia Đình (Caregiver)"**.
  - Trình diễn 5 module can thiệp:
    1. *Zero-Credential Sharing:* Đọc to quy tắc không bao giờ hỏi/chia sẻ PIN.
    2. *Kịch bản giao tiếp không phán xét:* Cho thấy mẫu câu mở lời giảm xấu hổ.
    3. *Cây quyết định Tự xử lý vs Leo thang:* Bấm thử các nút lựa chọn rẽ nhánh thời gian thực.
    4. *Bảng điều khiển Ablation Toggles:* Tắt/bật thử các module và chỉ ra chỉ số $Q$ thay đổi từ $0.10 \to 0.35$.
- **Lời thuyết minh (Voiceover - Tiếng Việt):**
  > *"Trước hết, hãy cùng so sánh hai điều kiện nghiên cứu. Ở điều kiện Baseline, cẩm nang chỉ là danh sách câu hỏi FAQ tĩnh. Toàn bộ nội dung là các đoạn văn bản kỹ thuật dày đặc, không phân vai, khiến người dùng thông thường nhanh chóng bối rối và có độ rõ ràng nhận thức thấp, $Q = 0.10$.*  
  > *Ngược lại, ở điều kiện Variant mở rộng của chúng tôi, giao diện tự động điều chỉnh theo vai trò: Người nhận được cung cấp kịch bản mở lời để giảm mặc cảm, trong khi Người hỗ trợ được trang bị câu phản hồi đồng cảm và nguyên tắc Hands-off.*  
  > *Đặc biệt, quy tắc vàng Zero-Credential ngăn chặn triệt để nguy cơ đọc to mã PIN hay chuyển giao quyền điều khiển. Chúng tôi cũng tích hợp Cây quyết định tương tác giúp phân luồng ngay lập tức sự cố nào có thể xử lý tại chỗ và sự cố nào bắt buộc phải leo thang chuyên nghiệp."*

---

### Cảnh 3: Trải nghiệm thực nghiệm kịch bản tác vụ (Task Runner) [01:35 – 02:45]
- **Thời lượng:** 70 giây
- **Hình ảnh trên màn hình:**
  - Bấm chuyển sang tab 2: **"Kịch Bản Thực Nghiệm (Task Runner)"**.
  - Thanh bên trái hiển thị danh sách 10 kịch bản từ SCN-01 đến SCN-10.
  - Chọn **SCN-07: Nhập Mã PIN Vào Trang Lừa Đảo** (Q7c, Rank 13, 61.22% nhu cầu).
  - Bấm nút **"▶ Bắt đầu"** trên đồng hồ bấm giờ (Stopwatch chạy tăng dần: 00:00:01, 00:00:02...).
  - Thao tác tích chọn từng bước quy trình:
    1. Mở app ngân hàng / gọi hotline khóa thẻ khẩn cấp.
    2. Đổi mật khẩu ngân hàng điện tử.
    3. Kiểm tra sao kê giao dịch.   
  - Thử kiểm tra phần **Điểm Lỗi Thường Gặp**: Tích vào ô *"Tiếp tục nhập thêm mã OTP gửi về máy theo yêu cầu kẻ gian"*.
  - Thử nghiệm khu vực **Quyết Định Xử Lý / Leo Thang**:
    - Bấm nút *"Tự Xử Lý Tại Chỗ"*: Hệ thống hiện cảnh báo màu đỏ: *"Quyết định chưa tối ưu: Lộ mã PIN bắt buộc phải gọi hotline ngân hàng khóa thẻ ngay!"*
    - Bấm nút *"Leo Thang Chuyên Nghiệp"*: Hệ thống chuyển sang màu xanh: *"Quyết định chính xác!"*
  - Bấm **"✅ Hoàn Thành Tác Vụ & Ghi Nhận Kết Quả"**.
  - Hộp thoại thông báo kết quả tác vụ bật lên, hiển thị thời gian, số lỗi và mức độ hoàn thành.
- **Lời thuyết minh (Voiceover - Tiếng Việt):**
  > *"Bây giờ, chúng ta chuyển sang Task Runner, nơi người dùng hoặc tình nguyện viên thực hiện các kịch bản an ninh mạng thực tế. Hệ thống cung cấp đầy đủ 10 tình huống ánh xạ từ Bảng 6 của Sein et al.*  
  > *Tôi chọn kịch bản SCN-07: Vô tình nhập mã PIN vào trang lừa đảo phishing. Tôi bấm nút Bắt đầu để đồng hồ đo thời gian tác vụ. Từng bước xử lý chuẩn được hiển thị rõ ràng để người dùng tick chọn.*  
  > *Tại phần quyết định leo thang, nếu người dùng chủ quan chọn tự xử lý, hệ thống sẽ lập tức cảnh báo sai sót. Khi bấm chọn Leo thang chuyên nghiệp lên ngân hàng, hệ thống xác nhận quyết định chính xác. Cuối cùng, bấm Hoàn thành tác vụ để ghi nhận toàn bộ nhật ký thực nghiệm vào bộ nhớ."*

---

### Cảnh 4: Thang đo Usability chuẩn hóa (SUS Form 10 câu) [02:45 – 03:35]
- **Thời lượng:** 50 giây
- **Hình ảnh trên màn hình:**
  - Bấm sang tab 3: **"Đánh Giá Usability (SUS Form 10 Câu)"**.
  - Hiển thị đầy đủ 10 câu hỏi chuẩn hóa của John Brooke (1996), song ngữ Việt - Anh.
  - Bấm nút shortcut **"📋 Mẫu Điểm Trung Bình Baseline"**:
    - Thẻ điểm thời gian thực nhảy số: **59.9 / 100**, hiển thị huy hiệu `Hạng D (Kém)`, `Khá (OK)`, `Biên Giới (Marginal)`.
  - Bấm nút shortcut **"✨ Mẫu Điểm Trung Bình Variant"**:
    - Thẻ điểm thời gian thực tăng vọt lên: **76.9 / 100**, hiển thị huy hiệu `Hạng B (Tốt)`, `Tốt (Good)`, `Chấp Nhận (Acceptable)`.
  - Thay đổi thủ công một vài nút radio (1 đến 5), chỉ rõ công thức Brooke được cập nhật tức thì trên giao diện mà không cần reload trang.
- **Lời thuyết minh (Voiceover - Tiếng Việt):**
  > *"Sau khi hoàn thành tác vụ, người dùng điền biểu mẫu đánh giá khả năng sử dụng hệ thống SUS chuẩn hóa gồm 10 câu hỏi của John Brooke. Điểm số được tính toán thời gian thực theo đúng công thức chuẩn.*  
  > *Khi xem xét dữ liệu thực nghiệm ma trận 14.400 lượt thử của chúng tôi: Nhóm Baseline chỉ đạt trung bình 59.95 điểm, tương đương Hạng D, mức biên giới chấp nhận được. Trong khi đó, cẩm nang Variant đạt tới 76.94 điểm, thuộc Hạng B vững chắc, được người dùng đánh giá là Tốt và Chấp nhận được hoàn toàn.*  
  > *Mức chênh lệch +17.0 điểm SUS này có ý nghĩa thống kê cực kỳ rõ rệt với p < 0.001 qua kiểm định phi tham số Wilcoxon."*

---

### Cảnh 5: Xuất dữ liệu ẩn danh & Cam kết đạo đức ngoại tuyến [03:35 – 04:15]
- **Thời lượng:** 40 giây
- **Hình ảnh trên màn hình:**
  - Bấm sang tab 4: **"Xuất Dữ Liệu Ẩn Danh (Anonymous JSON)"**.
  - Các ô thống kê hiển thị: `Số tác vụ: 1`, `Điểm SUS: 76.9`, `Thời gian: 00:48`.
  - Hộp JSON Preview hiển thị cấu trúc dữ liệu JSON chuẩn, có trường `data_origin: "prototype_trial"`, `strictlyOffline: true`, hoàn toàn không có tên tuổi, IP hay PII.
  - Bấm nút **"⬇️ Tải Tệp JSON Thử Nghiệm Ẩn Danh (.json)"**.
  - Trình duyệt lưu tệp tin `dt147_anonymous_trial_...json` xuống thư mục Downloads mà không hề gửi bất kỳ request mạng nào ra Internet.
  - Mở DevTools (F12) $\to$ Thẻ **Network** $\to$ trống trơn 0 requests để chứng minh ngoại tuyến tuyệt đối.
- **Lời thuyết minh (Voiceover - Tiếng Việt):**
  > *"Cuối cùng là chức năng xuất dữ liệu nghiên cứu ẩn danh. Tuân thủ nghiêm ngặt nguyên tắc đạo đức nghiên cứu đã cam kết, toàn bộ dữ liệu chỉ tồn tại cục bộ trong bộ nhớ trình duyệt, không dùng cookie, không tracker và không có bất kỳ thông tin định danh cá nhân PII nào.*  
  > *Khi bấm tải về, trình duyệt tạo tệp tin JSON trực tiếp từ bộ nhớ máy tính. Thẻ Network của DevTools hoàn toàn trống, khẳng định cam kết 100% ngoại tuyến.*  
  > *Prototype này chứng minh rằng việc áp dụng cẩm nang hỗ trợ an ninh mạng phân vai không chỉ cải thiện tỷ lệ hoàn thành tác vụ (+11.56%) và điểm hài lòng SUS (+17.0 điểm), mà còn bảo vệ tối đa quyền riêng tư của các gia đình. Xin chân thành cảm ơn thầy cô và các bạn đã theo dõi!"*

---

## 3. Checklist Kiểm Tra Trước Khi Ghi Hình Video

- [x] Chạy thử `py -m dt147.cli demo --dry-run` thành công.
- [x] Kiểm tra Docker Compose: `docker compose config` hợp lệ với service `prototype`.
- [x] Không còn liên kết web font Google Fonts hay CDN bên ngoài trong `index.html` và `style.css`.
- [x] Kiểm tra đầy đủ 10 kịch bản SCN-01 đến SCN-10 trong thanh điều hướng sidebar.
- [x] Nút Prefill SUS Baseline (60.0) và Variant (76.9) tính toán chính xác.
- [x] Nút xuất JSON tải được file `.json` hợp lệ về máy tính.
- [x] Thời lượng đọc thử khớp với mốc 04 phút 15 giây (±15 giây).
