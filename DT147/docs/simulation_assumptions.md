# Giả Định Mô Hình Hóa Mô Phỏng và Phòng Chống Vòng Lặp Luận Điểm (Simulation Assumptions & Anti-Circularity Framework)

Tài liệu này xác định các giả định tiên nghiệm của mô hình mô phỏng hành vi người dùng (Cognitive Agent Simulation) trong dự án **DT147**, đồng thời thiết lập cơ chế kiểm định nhằm ngăn ngừa vòng lặp suy diễn (*circular reasoning*).

---

## 1. Giả Định Về Phân Phối Nhân Khẩu Học Của Persona
1. **Lấy mẫu độc lập từng biến theo phân phối biên (Marginal Independence Assumption):**
   - Bài báo gốc (*Sein et al., 2026, Table 5*) chỉ cung cấp phân phối biên 1 chiều của 9 biến nhân khẩu học, **không cung cấp bảng phân phối đồng thời (joint distribution)**.
   - Do đó, mô hình mặc định sinh thuộc tính của từng persona bằng cách lấy mẫu độc lập từ phân phối biên xác suất tương ứng của Bảng 5.
2. **Ràng buộc phụ thuộc mềm (`use_soft_dependencies = false` mặc định):**
   - Bài báo có đề cập một số quan sát tương quan định tính bằng lời: người trẻ/sinh viên ít có caregiver hơn; phụ nữ có xu hướng hỏi giúp đỡ nhiều hơn nam giới; người dùng Internet cho công việc 41+h có độ am hiểu kỹ thuật cao hơn [p.7, 11, 13].
   - Khi bật `paper.use_soft_dependencies = true`, thuật toán áp dụng cơ chế lọc mềm (Rejection Sampling / Iterative Proportional Fitting) để phản ánh các xu hướng này. Toàn bộ các hệ số này được đánh dấu `TODO-VERIFY` vì bài báo không công bố ma trận tương quan số học chính xác.
3. **Quy tắc gộp nhóm tuổi khi phân tích:**
   - Khi lấy mẫu chi tiết, giữ nguyên 7 nhóm tuổi của Bảng 5 (gồm `65-74` và `75+`).
   - Khi phân tích so sánh đối chiếu, hai nhóm này được gộp thành `65+` tương tự cách bài báo xử lý [p.6, 7].

---

## 2. Giả Định Về Xác Suất Thành Công và Mô Hình Nhận Thức (Cognitive Agent Model)
Xác suất hoàn thành đúng một bước nhiệm vụ ($P_{\text{step}}$) của Persona tương tác với Support Guide được mô hình hóa theo hàm sigmoid kết hợp:

$$P_{\text{step}} = \sigma \left( \beta_0 + \beta_{\text{skill}} \cdot \text{Skill} - \beta_{\text{anxiety}} \cdot \text{Anxiety} + \beta_{\text{trust}} \cdot \text{Trust} + \gamma_{\text{guide}} \cdot Q_{\text{guide}} - \delta_{\text{task}} \right)$$

Trong đó:
- $\text{Skill} \in [1, 5]$: Trình độ kỹ năng số của Persona.
- $\text{Anxiety} \in [0, 1]$: Mức độ lo âu an ninh mạng (security anxiety) của người dùng.
- $\text{Trust} \in [0, 1]$: Mức độ tin tưởng vào người hỗ trợ hoặc cẩm nang.
- $Q_{\text{guide}}$: Điểm chất lượng thiết kế của cẩm nang (rõ ràng, phân vai, script giảm sợ phiền).
- $\delta_{\text{task}}$: Độ khó nội tại của kịch bản nhiệm vụ.

### Bảng Hệ Số Tiên Nghiệm (A Priori Parameters)
Các hệ số không được tối ưu hóa để "chứng minh" giả thuyết H1–H3 mà được cố định dựa trên các nghiên cứu tâm lý học nhận thức về usable security (Furnell et al., Herley):
- $\beta_{\text{skill}} = 0.45$: Kỹ năng số tác động dương đến khả năng tự thao tác.
- $\beta_{\text{anxiety}} = 0.40$: Sự lo âu dẫn đến phán đoán vội vàng hoặc né tránh thực hiện.
- $\beta_{\text{trust}} = 0.30$: Sự tin tưởng giúp người dùng tuân thủ các chỉ dẫn bảo mật.
- $\gamma_{\text{variant}} = 0.35$: Lợi thế thiết kế của cẩm nang phân vai (hướng dẫn giao tiếp, bước xác minh).
- $\gamma_{\text{baseline}} = 0.10$: Cẩm nang checklist thông thường.

---

## 3. Biện Pháp Chống Vòng Lặp Luận Điểm (Anti-Circularity Safeguards)

> [!WARNING]
> **Cảnh Báo Vòng Lặp:** Nếu chúng ta gán $\gamma_{\text{variant}} > \gamma_{\text{baseline}}$ trong mô hình mô phỏng, việc kết quả chạy ra $H1$ (Task Success variant > baseline) và $H2$ (SUS variant > baseline) là **hệ quả tất yếu theo thiết kế (tautology)**, KHÔNG PHẢI là bằng chứng thực nghiệm về con người!

Để đảm bảo tính trung thực khoa học tuyệt đối, dự án thiết lập 5 chốt chặn:

1. **Kịch bản Đối chứng Rỗng (Null Variant Scenario):**
   - Đưa vào ma trận thực nghiệm một biến thể `null_variant` có cấu hình và chất lượng tương đương hoàn toàn với `baseline` ($\gamma_{\text{null}} = \gamma_{\text{baseline}}$).
   - Nếu pipeline phân tích tự động tìm thấy hiệu ứng có ý nghĩa thống kê giữa `null_variant` và `baseline`, pipeline sẽ bị coi là sai hỏng (artifact) và bị loại bỏ.
2. **Phân tích Độ Nhạy Đa Chiều (Sensitivity Analysis ±20% & Grid Sweep):**
   - Quét lưới các hệ số $\beta_{\text{skill}}, \beta_{\text{anxiety}}, \beta_{\text{trust}}, \gamma_{\text{guide}}$ trong khoảng biến thiên $\pm 20\%$.
   - Báo cáo rõ ràng: Kết luận nào bền vững (robust across parameter space) và kết luận nào nhạy cảm (sensitive to cognitive assumptions).
3. **Mô phỏng Phỏng vấn có Nhiễu (Noisy Transcript Generation):**
   - Transcript phỏng vấn mô phỏng **không được sinh trực tiếp bằng cách sao chép codebook**.
   - Transcript được sinh từ các kịch bản hội thoại có nhiễu ngẫu nhiên, câu hỏi lạc đề, từ ngữ thông tục, bỏ sót thông tin, và biến thiên theo từng persona. Quá trình bão hòa chủ đề được diễn giải là **kiểm chứng pipeline phân tích định lượng**, không phải phát hiện mới về tâm lý con người.
4. **Không hiệu chỉnh ngược (No Retrofitting):**
   - Toàn bộ giả thuyết và ngưỡng kiểm định được cam kết đóng băng trong `docs/prereg.md` trước khi chạy ma trận Phase 6.
5. **Công bố Minh bạch trong Báo cáo:**
   - Mọi kết quả từ H1–H3 phải được diễn đạt theo văn phong khoa học: *"Dưới các giả định mô hình hóa X và Y, cẩm nang role-aware mang lại mức cải thiện mô phỏng Z... Kết quả này phản ánh đặc tính của mô hình, không thay thế cho nghiên cứu lâm sàng với người thật."*
