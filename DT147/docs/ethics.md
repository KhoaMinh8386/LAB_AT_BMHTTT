# Chính Sách Đạo Đức Nghiên Cứu và Bảo Vệ Quyền Riêng Tư (Research Ethics Policy)

Tài liệu này xác lập khuôn khổ đạo đức nghiên cứu, tuân thủ nguyên tắc bảo vệ quyền riêng tư và an toàn kỹ thuật cho toàn bộ dự án **DT147: Đánh giá hỗ trợ an ninh không chính thức cho người dùng gia đình**.

---

## 1. Nguyên Tắc Cốt Lõi: Synthetic & Public Data Only
1. **Chế độ mặc định của dự án:** Lõi nghiên cứu, thực nghiệm mô phỏng Usability và phân tích định tính sử dụng **100% dữ liệu synthetic (giả lập có hiệu chỉnh)** và dữ liệu công bố công khai (CC BY 4.0 từ bài báo *Sein et al., 2026*).
2. **Không quét mạng thật:** Dự án kích hoạt cơ chế `assert_local_only()` chặn toàn bộ các cuộc gọi ra mạng Internet công cộng hoặc địa chỉ IP bên ngoài. Mọi kịch bản an ninh mạng (phishing, ransomware, kiểm tra router) chỉ được diễn giải và mô phỏng trên các mô hình rule-based / offline.
3. **Không thu thập dữ liệu cá nhân (PII):** Tuyệt đối không lưu trữ, commit hoặc xử lý tên thật, địa chỉ email cá nhân, số điện thoại, mật khẩu, mã PIN, hoặc địa chỉ MAC/IP thực tế của người dùng.

---

## 2. Đối Chiếu Khung Đạo Đức với Bài Báo Gốc (*Sein et al., 2026*)
- Bài báo gốc tuân thủ Quy định chung về Bảo vệ Dữ liệu của Liên minh Châu Âu (**GDPR**) và Đạo luật Bảo vệ Dữ liệu Cá nhân của Estonia [p.4].
- Khảo sát trực tuyến qua EUSurvey được thực hiện ẩn danh, không thu thập địa chỉ IP của người trả lời.
- Giai đoạn phỏng vấn định tính với 7 caregivers yêu cầu văn bản đồng thuận tham gia có chữ ký (*signed informed consent form*), dữ liệu âm thanh được phiên âm cục bộ bằng mô hình Kaldi Offline Transcriber, và bản ghi âm bị xóa sau khi phiên âm được kiểm chứng [p.4].

---

## 3. Quy Trình và Điều Kiện Cho Pilot Nghiên Cứu Với Người Thật (Exploratory Pilot)
Nếu nhóm nghiên cứu tiến hành pilot thử nghiệm người dùng nhỏ (5–8 người) với nguyên mẫu *Prototype Support Guide* (Phase 8), **bắt buộc tuân thủ nghiêm ngặt các quy định sau**:

1. **Phê duyệt của Giảng viên hướng dẫn:** Phải nhận được sự đồng ý của Giảng viên phụ trách đề tài trước khi tuyển bất kỳ người tham gia nào.
2. **Nguyên tắc tự nguyện & Quyền rút lui (Informed Consent & Voluntary Withdrawal):**
   - Người tham gia phải đọc và ký [docs/protocols/consent_form.md](file:///c:/DT147/docs/protocols/consent_form.md).
   - Người tham gia có quyền từ chối trả lời bất kỳ câu hỏi nào hoặc rút lui khỏi thử nghiệm bất kỳ lúc nào mà không phải chịu bất kỳ thiệt thòi nào.
3. **Ẩn danh hóa và Mã hóa định danh (Pseudonymization):**
   - Mọi người tham gia được gán mã định danh ngẫu nhiên (ví dụ `USR-01`, `USR-02`).
   - Bảng ánh xạ giữa danh tính thật và mã định danh được lưu trữ ngoại tuyến có mã hóa, tách rời hoàn toàn khỏi thư mục mã nguồn git.
4. **Tối thiểu hóa dữ liệu (Data Minimization):**
   - Chỉ thu thập các chỉ số trải nghiệm hệ thống: thời gian hoàn thành tác vụ mô phỏng, số bước bấm nút trên prototype, và phiếu đánh giá SUS 10 câu.
   - Không ghi âm lén, không yêu cầu người tham gia chia sẻ thiết bị cá nhân hoặc mật khẩu thật.
5. **Kế hoạch lưu trữ và Tiêu hủy dữ liệu (Data Retention & Deletion):**
   - Dữ liệu thô từ form SUS ẩn danh sẽ được tiêu hủy hoàn toàn sau khi báo cáo tốt nghiệp kết thúc.
   - Cung cấp văn bản giải thích mục đích nghiên cứu sau khảo sát ([docs/protocols/debrief.md](file:///c:/DT147/docs/protocols/debrief.md)).

## Quy tắc Đạo đức Dữ liệu Ngoại tại (WP0 / WP1)
- **Loại bỏ người dưới 18 tuổi:** Trong bộ dữ liệu CyberSafe (382 người), có 51 người thuộc nhóm `Below 18` (13.35%). Vì nghiên cứu gốc của Sein et al. (2026) chỉ khảo sát người trưởng thành ($\ge 18$ tuổi), toàn bộ 51 bản ghi `Below 18` đã được lọc bỏ tự động trong `load_cybersafe(exclude_minors=True)` và ghi nhận minh bạch trong log đạo đức.
