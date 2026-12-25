# Mô Hình Đe Dọa (Threat Model): Hỗ Trợ An Ninh Không Chính Thức Cho Người Dùng Gia Đình

**Tài liệu:** `docs/threat_model.md`  
**Dự án:** DT147 — Selective Replication and Extension of Sein et al. (2026)  
**Tác giả:** Kỹ sư nghiên cứu DT147  
**Cơ sở lý thuyết và thực nghiệm:** Sein et al. (2026), *Journal of Cybersecurity*, 12(1), tyag006 [p.1–14], Bảng 2–3, Bảng 4 (Q17, Q21–Q26), Bảng 9.

---

## 1. Tổng quan và Mục tiêu

Trong bối cảnh người dùng gia đình không được tiếp cận các dịch vụ hỗ trợ an ninh mạng công cộng chuyên nghiệp và miễn phí, họ phụ thuộc vào **"cybersecurity caregiving"** — sự hỗ trợ tự nguyện, không chính thức, không qua đào tạo và không thù lao từ bạn bè hoặc người thân trong gia đình [p.1–3]. 

Mô hình đe dọa này phân tích toàn diện các rủi ro kỹ thuật, quyền riêng tư và tương tác xã hội - tâm lý phát sinh khi người dùng gia đình (*help-seeker*) tìm kiếm và nhận hỗ trợ từ người thân (*informal supporter / caregiver*). Mục tiêu là thiết lập cơ sở lý thuyết cho việc thiết kế **Support Guide** (cả bản Baseline và bản Role-aware Variant) nhằm triệt tiêu hoặc giảm thiểu các rủi ro này.

---

## 2. Tài sản cần bảo vệ (Assets at Risk)

| Mã | Tài sản | Mô tả | Mức độ nhạy cảm |
|---|---|---|---|
| **AST-01** | **Thông tin xác thực & PIN** | Mật khẩu tài khoản chính, mã PIN ngân hàng, mã Mobile-ID / Smart-ID / OTP xác thực 2 bước. | **Critical** |
| **AST-02** | **Thiết bị đầu cuối** | Điện thoại thông minh, máy tính xách tay cá nhân, máy tính bảng của người dùng gia đình. | **High** |
| **AST-03** | **Hạ tầng mạng gia đình** | Router Wi-Fi gia đình, thiết bị IoT (camera, TV thông minh, thiết bị lưu trữ NAS). | **High** |
| **AST-04** | **Dữ liệu cá nhân & Quyền riêng tư** | Lịch sử duyệt web, ảnh cá nhân, tin nhắn, dữ liệu khai thác từ cơ quan chính phủ điện tử. | **Critical** |
| **AST-05** | **Tính tự chủ & Năng lực số** | Sự tự tin, hiểu biết an ninh mạng và khả năng tự xử lý tình huống mà không bị lệ thuộc. | **Medium** |
| **AST-06** | **An toàn tâm lý** | Cảm giác thoải mái, không xấu hổ hay sợ làm phiền khi gặp sự cố an ninh mạng. | **High** |

---

## 3. Các tác nhân và Ranh giới tin cậy (Trust Boundaries)

### 3.1 Các tác nhân (Actors)
1. **Help-Seeker (Người nhận hỗ trợ):** Người dùng gia đình gặp sự cố hoặc cần thiết lập an ninh; thường có kỹ năng số từ thấp đến trung bình, có thể mang tâm lý lo âu hoặc sợ hãi.
2. **Informal Supporter / Caregiver (Người hỗ trợ không chính thức):** Bạn bè, con cái, vợ/chồng hoặc đồng nghiệp; có kỹ năng kỹ thuật tương đối nhưng không được đào tạo bài bản về sư phạm, bảo mật chuẩn mực hoặc quyền riêng tư.
3. **Adversary (Kẻ tấn công bên ngoài):** Tội phạm mạng (phishing, ransomware, kẻ chiếm đoạt tài khoản, lừa đảo mạo danh hỗ trợ kỹ thuật).
4. **Formal Authorities (Cơ quan chuyên môn):** Đội ứng cứu sự cố quốc gia (CERT-EE / VNCERT), ngân hàng, cơ quan công an, nhà cung cấp dịch vụ mạng (ISP).

### 3.2 Sơ đồ ranh giới tin cậy (Mermaid Diagram)

```mermaid
flowchart TD
    subgraph InformalDomain["Miền Hỗ Trợ Không Chính Thức (Home & Personal)"]
        HS["Help-Seeker (Lay User)"]
        DEV["User Device & Operating System"]
        ROUTER["Home Wi-Fi Router & IoT"]
        CRG["Informal Supporter (Caregiver)"]
    end

    subgraph RemoteTools["Công Cụ Trung Gian"]
        RAT["Remote Desktop (AnyDesk / TeamViewer)"]
        MSG["Kênh Chat / Thoại (Zalo, Messenger, Call)"]
    end

    subgraph AdversaryDomain["Miền Kẻ Tấn Công"]
        ADV["Cyber Adversary (Phishing / Ransomware)"]
    end

    subgraph FormalDomain["Miền Chuyên Nghiệp / Chính Thống"]
        CERT["CERT / Police / Banks / ISP"]
    end

    HS <-->|"TB-1: Quan hệ cá nhân vs Ranh giới bảo mật"| CRG
    CRG <-->|"TB-2: Thao tác trực tiếp / Cấu hình"| DEV
    CRG <-->|"TB-2: Cấu hình quản trị"| ROUTER
    HS <-->|"TB-3: Chia sẻ màn hình / Điều khiển từ xa"| RAT
    RAT <--> CRG
    HS <--> MSG <--> CRG

    ADV -.->|"Tấn công / Lừa đảo"| HS
    ADV -.->|"Mạo danh hỗ trợ / Mã độc"| DEV

    CRG -.->|"TB-4: Leo thang khi vượt quá năng lực"| CERT
    HS -.->|"TB-4: Báo cáo tội phạm / Khóa thẻ"| CERT
```

### 3.3 Chi tiết các Ranh giới tin cậy
- **TB-1 (Help-Seeker ↔ Supporter):** Ranh giới nhạy cảm nhất. Lòng tin cá nhân (quan hệ gia đình, bạn bè) thường dẫn đến việc làm lu mờ ranh giới kỹ thuật (chia sẻ PIN, mật khẩu).
- **TB-2 (Supporter ↔ Thiết bị & Router):** Quyền truy cập vào phần cứng và hệ điều hành. Nguy cơ người hỗ trợ tự ý thao tác hoặc cài đặt phần mềm không được kiểm soát.
- **TB-3 (Người dùng / Supporter ↔ Công cụ từ xa):** Nguy cơ rò rỉ dữ liệu hoặc quên ngắt kết nối sau phiên hỗ trợ từ xa.
- **TB-4 (Miền Không chính thức ↔ Miền Chuyên nghiệp):** Nguy cơ người hỗ trợ cố tình giải quyết những sự cố nghiêm trọng (mã hóa tống tiền, lừa đảo tài chính) thay vì chuyển giao kịp thời cho cơ quan chức năng.

---

## 4. Bằng chứng thực nghiệm từ Paper về Rủi ro Hỗ trợ Không chính thức

Nghiên cứu của Sein et al. (2026) định lượng rõ các rủi ro mà người dùng gia đình đã gặp hoặc lo ngại khi nhờ người thân hỗ trợ [p.10–13, Bảng 4, 9]:

| Rủi ro được đo lường | Mã câu hỏi | Tỷ lệ trong paper | Bằng chứng thực nghiệm và tác động [p.X] |
|---|---|---|---|
| **Chia sẻ mã PIN / Mật khẩu** | Q22d | **18.61%** đã xảy ra | 18.61% người dùng từng tiết lộ mã PIN nhạy cảm cho người hỗ trợ [p.11, Bảng 9]. |
| **Trao toàn quyền điều khiển thiết bị** | Q22e / chữ | **~10.0%** đã xảy ra | Người dùng giao toàn bộ máy tính/điện thoại cho người hỗ trợ mà không giám sát [p.11]. |
| **Phụ thuộc quá mức vào người hỗ trợ** | Q22b | **14.73%** đã xảy ra | Phụ thuộc khiến người dùng mất tính tự lập; nữ báo cáo phụ thuộc cao hơn nam ($F=5.02$) [p.11, 13]. |
| **Lộ dữ liệu nhạy cảm / riêng tư** | Q23c | **49.62%** lo ngại | Gần 50% người dùng e ngại người hỗ trợ nhìn thấy ảnh, tin nhắn, dữ liệu tài chính riêng tư [p.11]. |
| **Lời khuyên an ninh sai lầm / gây hại** | Q23a | **37.98%** lo ngại | Người hỗ trợ thiếu chuyên môn đưa giải pháp sai; nam giới báo gặp nhiều hơn ($F=16.17, p<.001$) [p.11, 13]. |
| **Người hỗ trợ tự ý hành động** | Q23f | **7.53%** lo ngại | Người hỗ trợ tự ý xóa file, thay đổi mật khẩu hoặc gửi tin nhắn mà người dùng không biết [p.11]. |
| **Né tránh tìm kiếm hỗ trợ (Rào cản tâm lý)** | Q20 | **~33.0%** né tránh | 21.96% sợ làm phiền người khác; 14.63% cảm thấy xấu hổ vì thiếu hiểu biết [p.10]. |

---

## 5. Phân tích STRIDE Rút gọn cho Hỗ Trợ An Ninh Không Chính Thức

| Phân loại STRIDE | Mối đe dọa cụ thể trong Cybersecurity Caregiving | Tác nhân gây ra | Hậu quả |
|---|---|---|---|
| **S — Spoofing (Mạo danh)** | Kẻ tấn công mạo danh người thân hoặc nhân viên hỗ trợ IT để yêu cầu cấp mã OTP/TeamViewer. | Kẻ tấn công bên ngoài | Chiếm đoạt tài khoản ngân hàng hoặc cài mã độc tống tiền. |
| **T — Tampering (Can thiệp trái phép)** | Người hỗ trợ tự ý cấu hình sai tường lửa router, cài tiện ích mở rộng không an toàn, hoặc tắt cảnh báo bảo mật. | Informal Supporter (vô tình) | Giảm sút độ an toàn tổng thể của hệ thống gia đình. |
| **R — Repudiation (Chối bỏ trách nhiệm)** | Các thay đổi trên thiết bị không có nhật ký ghi lại; khi xảy ra mất dữ liệu, không rõ do lỗi của ai. | Cả hai phía | Gây rạn nứt quan hệ gia đình, đổ lỗi lẫn nhau. |
| **I — Information Disclosure (Rò rỉ thông tin)** | Người hỗ trợ nhìn thấy ảnh riêng tư, tài liệu mật, lịch sử duyệt web hoặc mật khẩu khi điều khiển từ xa. | Informal Supporter (vô tình/tò mò) | Xâm phạm nghiêm trọng quyền riêng tư của Help-Seeker. |
| **D — Denial of Service (Từ chối dịch vụ)** | Cấu hình sai tài khoản, quên ghi lại mật khẩu mới, hoặc kích hoạt 2FA vào số điện thoại của người hỗ trợ khiến người dùng bị khóa máy. | Informal Supporter (bất cẩn) | Người dùng mất quyền truy cập thiết bị hoặc tài khoản quan trọng. |
| **E — Elevation of Privilege (Nâng đặc quyền)** | Người hỗ trợ giữ lại tài khoản quản trị (admin/root) hoặc duy trì phần mềm điều khiển từ xa chạy ngầm vĩnh viễn. | Informal Supporter | Mất kiểm soát kiểm toán và an toàn lâu dài của thiết bị. |

---

## 6. Nguy cơ Phương pháp luận trong Thực nghiệm (Methodological Threats)

Trong phạm vi đề tài nghiên cứu mô phỏng và đánh giá usable security, ba nguy cơ phương pháp luận chính được nhận diện và kiểm soát:

1. **Nguy cơ Rò rỉ Thông tin giữa Thiết kế và Đánh giá (Leakage Risk):**
   - *Nguy cơ:* Nếu kịch bản dùng để sinh guide trùng lặp hoàn toàn với kịch bản dùng để đánh giá, kết quả task success sẽ bị thổi phồng nhân tạo.
   - *Biện pháp kiểm soát:* Tách biệt rạch ròi bằng `src/dt147/data/split.py` (phân nhóm theo persona-id/participant-id); unit test `test_leakage_detector_raises_error` bảo đảm không có sự rò rỉ ID giữa các tập dữ liệu.
2. **Nguy cơ Lệch mẫu Nhân khẩu học (Demographic Imbalance):**
   - *Nguy cơ:* Các nhóm thiểu số trong Bảng 5 (giới tính khác: 1.24%, trình độ tiểu học: 0.62%, tân binh: 2.49%) bị bỏ sót trong mẫu nhỏ N=60.
   - *Biện pháp kiểm soát:* Áp dụng lấy mẫu phân tầng (*stratified oversampling*) trong `PersonaGenerator`, bảo đảm mỗi nhóm hiếm có ít nhất 1 đại diện và được gắn nhãn `is_oversampled=True`.
3. **Nguy cơ Luẩn quẩn trong Mô phỏng (Circularity Risk):**
   - *Nguy cơ:* Nếu mô hình mô phỏng được lập trình để variant luôn luôn thắng baseline theo định nghĩa tham số, các giả thuyết H1–H3 sẽ trở thành "đúng theo thiết kế".
   - *Biện pháp kiểm soát:* Triển khai bắt buộc một **Null Variant** (variant không có ưu thế nhận thức); thực hiện quét phân tích độ nhạy $\pm 20\%$ trên toàn bộ tham số mô phỏng (`sensitivity.py`); tuyên bố rõ ràng trong báo cáo rằng kết quả là hệ quả có điều kiện của mô hình.

---

## 7. Biện pháp Giảm thiểu Tích hợp vào Guide Variant (Role-Aware Guide)

Dựa trên phân tích STRIDE và các con số thực nghiệm của paper, Guide biến thể (Role-Aware Variant) được thiết kế với 5 nguyên tắc an toàn cốt lõi:

```mermaid
graph LR
    R1["1. Zero-Credential Sharing<br/>(Cấm tuyệt đối chia sẻ PIN/mật khẩu)"] --> GV["Role-Aware Guide Variant"]
    R2["2. Hands-Off Guidance<br/>(Chỉ dẫn khẩu lệnh, không chạm máy)"] --> GV
    R3["3. Non-Judgmental Script<br/>(Xóa bỏ đổ lỗi, giảm xấu hổ & sợ phiền)"] --> GV
    R4["4. Clear Escalation Tree<br/>(Cây quyết định tự xử lý vs leo thang)"] --> GV
    R5["5. Clean Remote Exit<br/>(Kiểm tra ngắt kết nối AnyDesk/TeamViewer)"] --> GV
```

1. **Quy tắc Zero-Credential Sharing (Khắc phục Q22d - 18.61% chia sẻ PIN):**
   - Guide quy định rõ: *Không bao giờ yêu cầu người nhận đọc to hoặc gửi mật khẩu/mã PIN*. Khi đến bước đăng nhập, supporter phải yêu cầu người nhận tự gõ trên bàn phím của họ và che màn hình nếu cần.
2. **Nguyên tắc "Hands-Off Guidance" (Khắc phục Q22e & Bảng 2 của paper):**
   - Supporter không giật lấy chuột/bàn phím. Supporter đóng vai trò người chỉ dẫn (hướng dẫn bằng lời nói hoặc gửi từ khóa), khuyến khích người nhận tự thao tác để xây dựng năng lực số và tránh xâm phạm dữ liệu riêng tư.
3. **Kịch bản Giao tiếp Không phán xét (Khắc phục Q20 - ~33% né tránh vì sợ phiền/xấu hổ):**
   - Tích hợp sẵn mẫu câu mở đầu trấn an: *"Sự cố an ninh xảy ra với bất kỳ ai, ngay cả chuyên gia. Việc bạn liên hệ là hoàn toàn đúng đắn, chúng ta sẽ cùng giải quyết từng bước."*
4. **Cây Leo Thang Sự Cố (Escalation Tree):**
   - Phân định rõ giới hạn hỗ trợ: Khi phát hiện ransomware tống tiền (SCN-03), tiền trong tài khoản bị rút bất thường (SCN-07), hoặc thiết bị mạng bị tấn công có tổ chức, guide lập tức hướng dẫn ngừng can thiệp nghiệp dư và liên hệ ngay ngân hàng / cơ quan chức năng (CERT / công an).
5. **Quy trình Kết thúc Hỗ trợ Từ xa An toàn (Clean Remote Exit):**
   - Hướng dẫn các bước xác minh cuối phiên: Đóng phần mềm điều khiển từ xa, kiểm tra hủy bỏ phiên kết nối đang mở, và đổi mật khẩu tạm thời nếu có phát sinh.
