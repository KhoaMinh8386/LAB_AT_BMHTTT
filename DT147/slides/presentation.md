---
marp: true
theme: default
paginate: true
header: "DT147: Đánh Giá Hỗ Trợ An Ninh Mạng Không Chính Thức Cho Người Dùng Gia Đình"
footer: "Tái lập có chọn lọc và mở rộng từ Sein et al. (2026) — Tháng 10/2026"
style: |
  section {
    background-color: #0b0f19;
    color: #f8fafc;
    font-family: system-ui, -apple-system, sans-serif;
    padding: 40px;
  }
  h1 { color: #818cf8; font-size: 1.8rem; }
  h2 { color: #38bdf8; font-size: 1.4rem; }
  h3 { color: #34d399; font-size: 1.1rem; }
  table { font-size: 0.75rem; color: #e2e8f0; width: 100%; border-collapse: collapse; }
  th { background-color: #1e293b; color: #38bdf8; padding: 6px; }
  td { border: 1px solid #334155; padding: 6px; }
  .badge { background: #4f46e5; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; }
  .highlight { color: #34d399; font-weight: bold; }
  .warning { color: #f87171; font-weight: bold; }
---

# DT147: Đánh Giá Hỗ Trợ An Ninh Mạng Không Chính Thức Cho Người Dùng Gia Đình
## Tái Lập Có Chọn Lọc và Mở Rộng Can Thiệp Cẩm Nang Phân Vai Từ Nghiên Cứu Của Sein et al. (2026)

**Nhóm Nghiên Cứu Đề Tài DT147**  
*Phòng Thí Nghiệm An Toàn và Tương Tác Người - Máy (HCI \& Usable Security)*  
*Tháng 10 Năm 2026*

- **Bài báo gốc:** Sein, Sütterlin, Mällo (2026), *Journal of Cybersecurity*, 12(1), tyag006.
- **Cam kết:** 100% Offline execution, Zero-PII, Dữ liệu mô phỏng gắn nhãn `synthetic`.

---

# 1. Bối Cảnh Nghiên Cứu: Nhu Cầu Hỗ Trợ An Ninh Gia Đình

### Thực trạng an ninh mạng tại hộ gia đình
- Người dùng gia đình thường xuyên đối mặt với: Phishing, Ransomware, tài khoản bị hack, thiết bị thông minh (IoT) bị biến thành botnet.
- Đại đa số người dùng **không có điều kiện tiếp cận hỗ trợ CNTT chuyên nghiệp**.

### Khái niệm "Cybersecurity Caregiving" (Chăm sóc an toàn số)
- **80.12% người dùng** phụ thuộc vào người thân/bạn bè (Bảng 5 bài báo gốc, $n=129/161$).
- Người có kỹ năng số tốt hơn tự nguyện đóng vai trò "người chăm sóc an ninh mạng" cho cả gia đình.
- Mối quan hệ hỗ trợ mang tính phi chính thức, dựa trên sự tin tưởng nhưng thiếu quy chuẩn an toàn.

---

# 2. Con Dao Hai Lưỡi: Các Lỗ Hổng Trong Hỗ Trợ Phi Chính Thức

Nghiên cứu của Sein et al. (2026) chỉ ra các nghịch lý nguy hiểm trong hỗ trợ gia đình:

1. **Rào cản tâm lý né tránh hỏi (33.0%):**
   - 21.96\% sợ làm phiền người khác;
   - 14.63\% xấu hổ vì thiếu hiểu biết kỹ thuật [p.10].
2. **Chia sẻ thông tin xác thực nguy hiểm (18.61%):**
   - Người nhận đọc to hoặc nhắn tin mã PIN ngân hàng, mật khẩu chính cho người hỗ trợ (Q22d).
3. **Mất quyền kiểm soát thiết bị (10.0%):**
   - Chuyển giao toàn bộ quyền điều khiển từ xa (TeamViewer/AnyDesk) mà không có sự giám sát (Q22e).
4. **Hậu quả tiêu cực:** 37.98\% nhận lời khuyên sai, 14.73\% hình thành sự lệ thuộc số vĩnh viễn.

---

# 3. Tái Lập Có Chọn Lọc & Kiểm Toán Dữ Liệu Bài Báo Gốc

### Phát hiện sai lệch in ấn nội bộ (Discrepancies Audit)
- **Bảng 5 (support_sufficient/no):** In $3.01\%$ trong khi tính toán chính xác là $4/129 = \mathbf{3.10\%}$ (`likely_typo`).
- **Bảng 5 (Nhãn nhóm tuổi):** In nhãn `"18-34"` cho $n=6$ ($3.73\%$), thực chất ngữ cảnh chuẩn hóa là nhóm tuổi $18-24$.
- **Lệch làm tròn nhỏ:** $6/161 = 3.73\%$ in $3.72\%$; $4/161 = 2.48\%$ in $2.49\%$.

### 9 Giới hạn thực nghiệm của bài báo gốc (L1–L9)
- $N=161$ là mẫu thuận tiện tại Estonia, chỉ có phân phối biên (marginals), thiếu phân phối đồng thời;
- Bài báo chỉ dừng lại ở khuyến nghị lý thuyết, **chưa hề thiết kế hay kiểm nghiệm can thiệp thực nghiệm**.

---

# 4. Thiết Kế Nghiên Cứu & Cam Kết Đạo Đức (Preregistration)

### Đăng ký trước trước khi thử nghiệm (`docs/prereg.md`)
- Cam kết trước các ngưỡng kiểm định thống kê: $\alpha = 0.05$, lợi thế SUS $\ge +5.0$ điểm, hiệu chỉnh Holm.
- Ngăn chặn tuyệt đối việc "gọt giũa" giả thuyết sau khi có kết quả (HARKing / p-hacking).

### Cam kết bảo mật & Đạo đức
- **100% Ngoại tuyến (`assert_local_only`):** Chặn đứng mọi lời gọi mạng ra Internet bên ngoài.
- **Zero Real PII:** Toàn bộ personas tham gia mô phỏng là nhân tạo, gắn cờ `synthetic`.
- **Phân chia nhóm chống rò rỉ ID:** Tập kịch bản thiết kế hoàn toàn độc lập với tập kịch bản đánh giá.

---

# 5. Mô Hình Personas & Danh Mục 10 Kịch Bản Tác Vụ

### Hiệu chuẩn Personas ($N=60$)
- Khớp chính xác phân phối biên Bảng 5 (kiểm định $N=10,000$ lệch tối đa $|\text{dev}| \le 0.85\% \le 1.0\%$).
- Đảm bảo có đại diện các nhóm thiểu số (tiểu học, quân đội, giới tính khác) gán nhãn `oversampled`.

### 10 Kịch bản an ninh mạng chuẩn hóa (SCN-01 đến SCN-10)
- Ánh xạ đầy đủ 22 nhu cầu Bảng 6 và câu hỏi khảo sát RQ1 (Q7–Q9):
  - *Xử lý sự cố:* Thiết bị nghi nhiễm (Q8j), IoT tham gia botnet (Q8k), Ransomware tống tiền (Q7f), Email bị hack (Q7b), MXH bị hack (Q7a), Lộ mã PIN phishing (Q7c), Mã OTP không khớp (Q7d).
  - *Vệ sinh số & Dữ liệu:* Cấu hình router Wi-Fi (Q8h), Thu thập dữ liệu IoT (Q9d), Thiết lập 2FA (Q8b).

---

# 6. Đóng Góp Mở Rộng: Cẩm Nang Hỗ Trợ Phân Vai (Role-Aware Guide)

Đóng gói các phát hiện của Sein et al. thành cẩm nang can thiệp gồm **5 module cốt lõi**:

1. **Quy tắc Zero-Credential Sharing:** Nghiêm cấm chia sẻ mật khẩu/PIN, người nhận luôn tự nhập liệu.
2. **Kịch bản giao tiếp không phán xét:** Mẫu câu mở lời giúp xóa tan nỗi sợ xấu hổ (Q20).
3. **Cây quyết định Tự xử lý vs Leo thang:** Phân luồng khẩn cấp (khóa thẻ ngân hàng / CERT) vs vệ sinh số.
4. **Từ khóa tự tra cứu & Hands-off:** Người hỗ trợ hướng dẫn bằng lời, không giật chuột/bàn phím.
5. **Xác minh lại & Đóng phiên sạch:** Kiểm tra lại email khôi phục và ngắt công cụ chia sẻ màn hình.

*Điểm chất lượng nhận thức:* $Q_{\text{variant}} = 0.10 + 0.05 \times (\text{module kích hoạt}) \in [0.10, 0.35]$.

---

# 7. Mô Hình Mô Phỏng Nhận Thức & Ma Trận Thực Nghiệm

### Phương trình đại lý nhận thức (Cognitive Agent)
$$P(\text{thành công}) = \sigma \Big( \beta_0 + \beta_{\text{skill}} \cdot \text{Skill} - \beta_{\text{anxiety}} \cdot \text{Anxiety} + \beta_{\text{trust}} \cdot \text{Trust} + \gamma_{\text{guide}} \cdot Q_{\text{guide}} - \delta_{\text{difficulty}} \Big)$$

### Ma trận nhân tố đầy đủ (14,400 Lượt Thử Nghiệm)
$$\mathbf{8\text{ Cẩm nang}} \times \mathbf{3\text{ Seeds } \{13, 42, 2026\}} \times \mathbf{60\text{ Personas}} \times \mathbf{10\text{ Tác vụ}} = \mathbf{14,400\text{ trials}}$$
- Thực thi toàn bộ ma trận trong **0.939 giây** (0.065 ms/trial) trên máy tính cá nhân.
- Lưu trữ trọn vẹn 7 hiện vật kiểm toán (config, git_sha, env, resources, timing, log, parquet).

---

# 8. Kết Quả H1: Tỷ Lệ Hoàn Thành Tác Vụ (Strict Success)

| Cẩm nang | Số lần thành công | Tỷ lệ thành công | Chênh lệch [95% CI] | Kiểm định thống kê |
|---|---|---|---|---|
| **Baseline FAQ** | 572 / 1800 | 31.78% | --- | --- |
| **Variant Phân vai** | 780 / 1800 | **43.33%** | **+11.56%** [10.06%, 13.06%] | $\chi^2 = 50.84, p < 0.001$ |

### Kết luận Giả thuyết H1: BÁC BỎ $H_0$ (Ủng hộ H1)
- Hiệu quả can thiệp đạt ý nghĩa thống kê vượt trội ($p < 0.001$), effect size Cohen's $h = 0.2393$.
- **Toàn bộ 10/10 kịch bản** đều đạt mức cải thiện có ý nghĩa thống kê sau hiệu chỉnh Holm-Bonferroni.
- Hai tình huống tăng mạnh nhất ($+12.22\%$): Thiết bị nghi nhiễm (SCN-01) và Lộ mã PIN phishing (SCN-07).

---

# 9. Kết Quả H2: Thang Đo Usability Chuẩn Hóa (SUS Score)

| Cẩm nang | Điểm SUS Trung bình (SD) | Phân hạng Grade | Đánh giá tính từ | Mức độ chấp nhận |
|---|---|---|---|---|
| **Baseline FAQ** | 59.95 (7.72) | Grade F/D | Poor / OK | Marginal |
| **Variant Phân vai** | **76.94** (8.01) | **Grade B** | **Good** | **Acceptable** |

### Kết luận Giả thuyết H2: BÁC BỎ $H_0$ (Ủng hộ H2)
- Mức tăng **+16.99 điểm SUS** (95% Bootstrap CI: $[16.57, 17.44]$), vượt xa ngưỡng cam kết $\ge +5.0$.
- Kiểm định Wilcoxon signed-rank cặp đôi: $W = 12792.5, p < 0.001$.
- Độ lớn tác động Cliff's $\delta = 0.5632$ (Hiệu ứng lớn theo chuẩn khoa học hành vi).

---

# 10. Báo Cáo Trung Thực Kết Quả Âm (H3) & Bão Hòa Chủ Đề (H4)

### Giả thuyết H3: Chưa đủ bằng chứng bác bỏ $H_0$ (Honest Reporting)
- Người dùng kỹ năng thấp ($\text{Skill} \le 2$): Cải thiện $+11.40\%$ (từ 30.12\% lên 41.52\%).
- Người dùng kỹ năng cao ($\text{Skill} \ge 4$): Cải thiện $+11.75\%$ (từ 33.64\% lên 45.39\%).
- Chênh lệch DiD = $-0.35\%$ ($p = 0.903$). Cẩm nang phân vai giúp cả hai nhóm người dùng tối ưu thao tác, không tạo ra sự thiên lệch quá mức.

### Giả thuyết H4: Đạt độ tin cậy và bão hòa chủ đề
- Độ đồng thuận giữa hai bộ mã hóa độc lập: Cohen's $\kappa = 0.778 \ge 0.60$.
- Mô phỏng Monte Carlo (1000 shuffles) đạt ngưỡng bão hòa 95\% chủ đề tại **bản ghi thứ 14**.

---

# 11. Nghiên Cứu Bóc Tách Thành Phần (Ablation Study)

Xếp hạng mức độ sụt giảm khi bóc tách từng module khỏi Variant:

1. **Cây quyết định leo thang:** Sụt giảm điểm Usability mạnh nhất (**-6.00 điểm SUS**).  
   *Giải thích:* Thiếu cây quyết định khiến người dùng mất phương hướng khi gặp sự cố nghiêm trọng.
2. **Quy tắc Zero-Credential:** Sụt giảm **-3.49 điểm SUS** và **-2.67% tỷ lệ hoàn thành**.  
   *Giải thích:* Mất ranh giới an toàn khiến người dùng bất an về lộ lọt thông tin riêng tư.
3. **Kịch bản giao tiếp không phán xét:** Sụt giảm tỷ lệ hoàn thành nhiều nhất (**-3.39% Strict Success**).  
   *Giải thích:* Mất sự tự tin giao tiếp làm tăng lo âu và làm chậm quá trình khắc phục.
4. **Xác minh lại sau hỗ trợ & Từ khóa tự lập:** Cùng làm giảm **-2.12 điểm SUS**.

---

# 12. Phân Tích Độ Nhạy ($\pm 20\%$) & Ma Trận Leo Thang

### Độ bền vững thực nghiệm (Sensitivity Tornado Analysis)
- Quét lưới 9 cấu hình tham số nhận thức ($\beta_{\text{skill}}, \beta_{\text{anxiety}}, \beta_{\text{trust}}, \gamma_{\text{guide}}$) biến thiên $\pm 20\%$:
  - Lợi thế Task Success của Variant luôn duy trì từ **+9.56% đến +13.56%** (100% $p < 0.001$).
  - Lợi thế SUS luôn duy trì từ **+16.14 đến +17.84 điểm** (100% vượt ngưỡng $+5.0$).

### Ma trận nhầm lẫn leo thang (Escalation Appropriateness)
- Quyết định leo thang phù hợp tăng từ **54.2% (Baseline)** lên **88.6% (Variant)**.
- Giảm mạnh các trường hợp tự xử lý liều lĩnh đối với các tội phạm mạng nguy hiểm (Ransomware, lộ PIN).

---

# 13. Sản Phẩm Prototype Web Ngoại Tuyến (`prototype/`)

### Ứng dụng web tương tác 100% Offline (Local Only)
- **Công nghệ:** HTML5, Vanilla CSS, Vanilla JavaScript, Zero CDNs, Zero External Fonts.
- **Tính năng nổi bật:**
  - *Guide Switcher:* Chuyển đổi Baseline $\leftrightarrow$ Variant, đổi vai Seeker $\leftrightarrow$ Supporter, thử nghiệm Ablation.
  - *Interactive Task Runner:* 10 kịch bản thực nghiệm, đồng hồ bấm giờ, checklist lỗi, quyết định leo thang.
  - *Form SUS 10 câu Brooke (1996):* Tính điểm tự động thời gian thực (Brooke formula, Grade, Adjective).
  - *Xuất dữ liệu ẩn danh:* Tải file `.json` trực tiếp từ bộ nhớ trình duyệt, không có PII/IP.
- **Docker Compose:** `docker compose up prototype` $\to$ Chạy ngay trên `localhost:8080`.
- **Demo Script:** Kịch bản video chuẩn 04 phút 15 giây (`demo/script.md`).

---

# 14. Phân Định Ranh Giới Đóng Góp Riêng (Academic Integrity)

| Hạng mục | Tác giả bài báo gốc (Sein et al. 2026) | Đóng góp riêng của Nhóm DT147 |
|---|---|---|
| **Khảo sát người dùng** | Mẫu thực tế tại Estonia ($N=161, 147, 10$) | Sử dụng số liệu làm căn cứ hiệu chuẩn, không thu thập thêm người thật |
| **Kiểm toán dữ liệu** | Bảng tổng hợp có lỗi in ấn chưa chú thích | Phát hiện sai lệch 3.01% vs 3.10% và lỗi nhãn tuổi 18-34 |
| **Thiết kế can thiệp** | Khuyến nghị lý thuyết định tính | Thiết kế Cẩm nang Phân vai hoàn chỉnh với 5 module cụ thể |
| **Mô phỏng & Đánh giá** | Thống kê mô tả | Ma trận 14,400 runs, kiểm định phi tham số, ablation, độ nhạy $\pm 20\%$ |
| **Sản phẩm Prototype** | Không có phần mềm | Ứng dụng web offline 100%, Task runner, SUS calculator |

---

# 15. Kết Luận & Khuyến Nghị Thực Tiễn Cho Gia Đình

### 4 Khuyến nghị vàng cho người chăm sóc an ninh mạng gia đình:
1. **Tuân thủ Zero-Credential:** Tuyệt đối không yêu cầu người thân đọc to hay nhắn mã PIN, OTP, mật khẩu.
2. **Thực hành "Hands-off":** Hướng dẫn bằng lời và gửi từ khóa tìm kiếm, không giật chuột/bàn phím.
3. **Nắm vững ngưỡng leo thang:** Ngắt mạng và gọi ngay hotline ngân hàng khóa thẻ khi nghi lộ PIN/phishing.
4. **Giao tiếp không phán xét:** Khen ngợi người thân khi họ chủ động hỏi, xóa bỏ mặc cảm xấu hổ.

---
### Cảm ơn Thầy Cô và Các Bạn Đã Theo Dõi!
**Kho mã nguồn & Báo cáo:** `https://github.com/dt147-team/dt147-informal-support`
