# Bản Đồ Ánh Xạ Tái Lập và Mở Rộng Nghiên Cứu (Reproduction Mapping)

Tài liệu này xác định ranh giới phương pháp luận giữa nghiên cứu gốc (*Sein et al., 2026, Journal of Cybersecurity*) và dự án **DT147**, làm rõ phần nào là **tái lập có chọn lọc (selective replication)** và phần nào là **mở rộng can thiệp mới (extension)**.

---

## 1. Bảng Ánh Xạ Tổng Thể Các Thành Phần

| # | Thành phần / Luận điểm trong Paper | Vị trí trong Paper | Thành phần trong Repo DT147 | Mức độ tái lập dự kiến | Bản chất & Phương pháp xử lý |
|---|---|---|---|---|---|
| **M1** | Bảng 6: Xếp hạng 22 tình huống cần hỗ trợ | Trang 8 (Bảng 6, n=147) | `src/dt147/scenarios/catalog.py`, trọng số tần suất nhiệm vụ | **Một phần (Phân phối đầu vào)** | Dùng tỷ lệ % cần hỗ trợ (`assistance_needed_pct`) làm trọng số xác suất xuất hiện kịch bản trong mô phỏng usability. |
| **M2** | Hình 1 & Bảng 8: Top 5 đặc tính hỗ trợ mong muốn (Accuracy, Speed, Accessibility, Understandability, Cost) | Trang 7, 10 (Hình 1, Bảng 8) | Thiết kế tiêu chí thành công của Support Guide | **Một phần (Yêu cầu thiết kế)** | Chuyển hóa 5 tiêu chí thành các ràng buộc giao diện và thuật toán trong cả baseline và variant guide. |
| **M3** | Bảng 2 & Bảng 3: Cây chủ đề Support (Reactive/Proactive) và Concerns | Trang 5 (Bảng 2, 3) | `src/dt147/analysis/thematic.py` (Codebook Deductive) | **Tái lập cấu trúc (Structural Replication)** | Xây dựng bộ codebook phân tích định tính khởi tạo từ các chủ đề, chiến lược và nguyên tắc của 7 caregiver trong paper. |
| **M4** | Q22 & Q23: Rủi ro thực tế (chia sẻ PIN, phụ thuộc) và rủi ro dự kiến | Trang 7, 10, 11 (Bảng 9, Hình 2) | `docs/threat_model.md`, tham số rủi ro trong simulation agent | **Một phần (Threat Model & Mô hình rủi ro)** | Xây dựng trust boundary và các quy tắc giao tiếp an toàn (remote verification, không chia sẻ mật khẩu/PIN). |
| **M5** | Bảng 7 & Bảng 9: Hiệu ứng nhân khẩu học (Chi-Square Q7–Q9, ANOVA Q22–Q23) | Trang 9, 11 (Bảng 7, 9) | `src/dt147/personas/generator.py`, phân tích theo stratum | **Đối chiếu định tính (Qualitative Comparison)** | Không tái tạo trực tiếp do thiếu dữ liệu khảo sát thô; dùng các hiệu ứng chính để đối sánh xu hướng trong các tầng persona. |
| **M6** | Điểm bão hòa chủ đề (Thematic Saturation) sau 6–7 cuộc phỏng vấn | Trang 4 (Đoạn 1 cột 2) | `src/dt147/analysis/saturation.py` | **Biến thể định lượng (Quantitative Extension)** | Paper chỉ đánh giá saturation cảm tính; dự án xây dựng đường cong tích lũy mã mới theo số transcript, chạy lặp 100–1000 lần theo seed. |
| **M7** | Khuyến nghị xây dựng "Cybersecurity Guide" chuẩn hóa cho Caregivers | Trang 14 (Conclusions & Practical Implications) | `src/dt147/guides/baseline.py` vs `src/dt147/guides/variant.py` | **Mở rộng can thiệp mới (Novel Extension)** | Paper chỉ đưa ra khuyến nghị mà không đánh giá can thiệp; dự án trực tiếp hiện thực hóa 2 bộ cẩm nang và so sánh thực nghiệm. |

---

## 2. Chi Tiết Từng Thành Phần Ánh Xạ

### 2.1 M1: Danh mục tình huống (Scenarios) từ Bảng 6
- **Nguồn từ Paper:** Bảng 6 liệt kê 22 tình huống an ninh mạng được xếp hạng theo tỷ lệ cần hỗ trợ (`assistance_needed_pct`), phân tách giữa "cần giúp ngay" và "cần giúp sau khi tự tìm kiếm".
- **Ánh xạ vào Repo:**
  - `src/dt147/scenarios/catalog.py` chọn lọc tối thiểu 8 kịch bản đại diện phủ kín các nhóm nguy cơ:
    - *Nhóm sự cố khẩn cấp (Incident Handling):* Nghi ngờ thiết bị bị chiếm quyền (Q8j, rank 1), Ransomware tống tiền (Q7f, rank 3), Chiếm tài khoản Email (Q7b, rank 5).
    - *Nhóm vệ sinh an ninh (Cyber Hygiene):* Đổi cấu hình/mật khẩu Router (Q8h, rank 10), Kiểm tra link/email độc hại (Q8e, Q8f, rank 19–20), Cài đặt MFA / Password Manager (Q8a, Q8b, rank 21–22).
    - *Nhóm nhận thức dữ liệu (Data Usage):* Nhập PIN vào trang phishing (Q7c, rank 13), Mã xác thực Smart-ID/OTP không khớp (Q7d, rank 16).
  - Trọng số xuất hiện kịch bản trong mô phỏng thực nghiệm tỷ lệ thuận với mức độ cần hỗ trợ được khảo sát trong Bảng 6.

### 2.2 M2: Tiêu chí Hướng Dẫn Hỗ Trợ từ Hình 1 và Bảng 8
- **Nguồn từ Paper:** 5 thuộc tính được xếp hạng cao nhất gồm:
  1. *Accuracy:* Hỗ trợ chính xác, phù hợp.
  2. *Speed:* Sẵn sàng hỗ trợ nhanh chóng khi có biến cố.
  3. *Accessibility:* Dễ dàng liên hệ, không tạo rào cản tâm lý.
  4. *Understandability:* Ngôn ngữ giải thích dễ hiểu cho người không chuyên.
  5. *Cost:* Hoàn toàn miễn phí.
- **Ánh xạ vào Repo:**
  - Hướng dẫn cải tiến (`variant.py`) được thiết kế nhằm trực tiếp tối ưu hóa 5 thuộc tính này:
    - Kịch bản giao tiếp không phán xét giúp tăng *Accessibility* (giảm sợ làm phiền, giảm xấu hổ).
    - Bảng phân bước rõ ràng, lược bỏ thuật ngữ phức tạp giúp tăng *Understandability*.
    - Quy trình xác minh và checklist kỹ thuật giúp tăng *Accuracy*.
    - Cây quyết định leo thang giúp tiết kiệm thời gian, tăng *Speed*.

### 2.3 M3: Phân tích Định tính và Khung Chủ đề từ Bảng 2–3
- **Nguồn từ Paper:** Bảng 2 (Support) và Bảng 3 (Concerns) phân loại 8 hạng mục chủ đề rút ra từ 7 cuộc phỏng vấn với các caregivers.
- **Ánh xạ vào Repo:**
  - Khởi tạo bộ mã hóa quy nạp/diễn dịch (Deductive Codebook) trong `src/dt147/analysis/thematic.py`.
  - Bộ mã hóa tự động đánh giá transcript mô phỏng theo 2 người chấm độc lập (Coder 1: Keyword-based, Coder 2: TF-IDF/Semantic matching) và tính toán chỉ số thỏa thuận **Cohen's $\kappa$** (điểm mà paper gốc hoàn toàn chưa thực hiện).

### 2.4 M4: Threat Model & Rủi ro từ Hỗ trợ Không chính thức
- **Nguồn từ Paper:** Dữ liệu Q22 cho thấy 18.61% người dùng từng chia sẻ PIN/mật khẩu cho người giúp; 14.73% trở nên phụ thuộc; 10% giao trọn thiết bị. Dữ liệu Q23 cho thấy 49.62% lo sợ lộ thông tin cá nhân và 37.98% lo sợ lời khuyên sai.
- **Ánh xạ vào Repo:**
  - `docs/threat_model.md` thiết lập trust boundary giữa Help-Seeker, Caregiver và Kênh thông tin bên ngoài.
  - Variant guide bắt buộc có quy tắc: *Không bao giờ yêu cầu hoặc cung cấp mã PIN/OTP; helper hướng dẫn qua màn hình hoặc chỉ đường dẫn, người nhận tự gõ phím*.

### 2.5 M5: Nhân khẩu học Persona từ Bảng 5
- **Nguồn từ Paper:** Bảng 5 cung cấp phân phối biên 1 chiều của 161 người tham gia (Độ tuổi, Giới tính, Trình độ học vấn, Tình trạng việc làm, Giờ dùng Internet, Mạng lưới hỗ trợ).
- **Ánh xạ vào Repo:**
  - `src/dt147/personas/generator.py` sinh các Persona giả lập có phân phối biên khớp với Bảng 5 trong dung sai $\le 1\%$.
  - Mọi dữ liệu Persona sinh ra được gắn nhãn minh bạch `synthetic` và có nguồn hiệu chỉnh `calibration_source="Sein2026_Table5_marginals"`.

### 2.6 M6: Đo lường Bão hòa Chủ đề (Thematic Saturation)
- **Nguồn từ Paper:** Tác giả tuyên bố đạt bão hòa ở phỏng vấn thứ 6 dựa trên quan sát định tính chủ quan của nhóm nghiên cứu.
- **Ánh xạ vào Repo:**
  - `src/dt147/analysis/saturation.py` xây dựng hàm toán học định lượng: tính toán tỷ lệ mã mới xuất hiện khi bổ sung thêm transcript, thực hiện hoán vị ngẫu nhiên (Monte Carlo permutation) với nhiều seeds để tìm điểm bão hòa với khoảng tin cậy 95%.

### 2.7 M7: Đóng góp riêng của Đề tài (Can thiệp & Đánh giá Cẩm nang)
- **Khoảng trống của Paper:** Bài báo chỉ khảo sát hiện trạng và kết luận bằng khuyến nghị cần có guide chuẩn hóa, nhưng không xây dựng hay kiểm thử bất kỳ cẩm nang nào.
- **Đóng góp của Dự án DT147:**
  - Xây dựng 2 phiên bản cẩm nang: **Baseline Guide** (checklist tĩnh truyền thống) và **Role-aware Guide** (cải tiến tương tác, phân vai, bảo vệ riêng tư, cây leo thang).
  - Đánh giá định lượng tác động can thiệp thông qua mô phỏng Usability có kiểm soát: đo lường Task Success, Simulated SUS Score, Tỷ lệ leo thang đúng lúc và Chi phí thời gian.

---

## 3. Ma Trận Đối So sánh Khái niệm & Chỉ số (Paper vs. DT147)

| Khái niệm / Metric | Định nghĩa trong Paper | Định nghĩa trong DT147 | Khả năng so sánh trực tiếp |
|---|---|---|---|
| **Mẫu người tham gia** | 161 người dân Estonia trả lời khảo sát thực tế; 7 caregivers phỏng vấn | Tập hợp Synthetic Personas hiệu chỉnh phân phối biên theo Bảng 5 | **So sánh phân phối biên**, không so sánh cá nhân |
| **Nhu cầu an ninh** | Tỷ lệ % người dùng báo cáo cần hỗ trợ qua EUSurvey (Bảng 6) | Trọng số ưu tiên kịch bản nhiệm vụ trong Catalog | **Ánh xạ trực tiếp về thứ bậc** |
| **Task Success** | *Không đo lường* (chỉ khảo sát nhận thức) | Tỷ lệ hoàn thành nhiệm vụ mô phỏng (Strict / Lenient) | **Không so sánh** (Đóng góp mới của DT147) |
| **Điểm SUS** | *Không đo lường* | Điểm System Usability Scale mô phỏng (0–100) | **Không so sánh** (Đóng góp mới của DT147) |
| **Bão hòa chủ đề** | Đánh giá định tính chủ quan tại caregiver thứ 6 | Số transcript tối thiểu để tỷ lệ mã mới $\le 1$ hoặc đạt $\ge 95\%$ | **Mở rộng định lượng từ paper** |
| **Inter-coder Reliability** | *Không thực hiện* | Chỉ số Cohen's $\kappa$ giữa 2 bộ phân loại độc lập | **Bổ sung cải tiến phương pháp luận** |
