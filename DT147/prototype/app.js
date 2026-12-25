/**
 * DT147: Cẩm Nang Hỗ Trợ An Ninh Mạng Gia Đình - Offline Prototype Application Logic
 * Pure Vanilla JavaScript, Zero External Dependencies, 100% Offline Compatible.
 * Mapped to Sein et al. (2026), Journal of Cybersecurity, 12(1), tyag006.
 */

"use strict";

/* ==========================================================================
   1. Scenario Catalog (10 Scenarios mapped to Table 6 & RQ1 Q7-Q9)
   ========================================================================== */
const SCENARIOS = [
  {
    id: "SCN-01",
    name: "Thiết Bị Nghi Bị Xâm Nhập",
    nameEn: "Device Possibly Compromised",
    questionCode: "Q8j",
    rankInPaper: 1,
    category: "incident_handling",
    assistanceNeededPct: 88.44,
    riskLevel: "critical",
    objective: "Nhận diện máy tính/điện thoại cá nhân bị xâm nhập, cô lập thiết bị khỏi mạng Wi-Fi và quét mã độc.",
    shouldEscalate: false, // can be handled with helper locally first
    escalationRationale: "Tình huống này nên cô lập và quét mã độc tại chỗ với sự hỗ trợ của người thân, chỉ leo thang chuyên sâu nếu phát hiện phần mềm gián điệp ngân hàng.",
    correctSteps: [
      "Ngắt kết nối thiết bị khỏi mạng Wi-Fi / rút dây mạng gia đình ngay lập tức.",
      "Không đăng nhập tài khoản ngân hàng hoặc mạng xã hội trên máy bị nghi nhiễm.",
      "Mở công cụ bảo mật có sẵn (Windows Defender / antivirus offline) để quét toàn bộ hệ thống.",
      "Kiểm tra các ứng dụng và tiện ích trình duyệt vừa cài đặt gần đây.",
      "Đổi mật khẩu các tài khoản quan trọng từ một điện thoại/máy tính sạch khác."
    ],
    commonFailurePoints: [
      "Tiếp tục truy cập tài khoản ngân hàng trong khi máy đang bị nghi nhiễm.",
      "Cung cấp toàn quyền điều khiển từ xa (TeamViewer/AnyDesk) mà không giám sát.",
      "Bỏ qua các cửa sổ cảnh báo lạ bật lên liên tục."
    ]
  },
  {
    id: "SCN-02",
    name: "Thiết Bị Thông Minh Bị Dùng Tấn Công",
    nameEn: "Home IoT Device Used in Attack",
    questionCode: "Q8k",
    rankInPaper: 2,
    category: "incident_handling",
    assistanceNeededPct: 87.08,
    riskLevel: "high",
    objective: "Phát hiện và xử lý thiết bị thông minh (camera, Smart TV) phát sinh lưu lượng mạng bất thường nghi tham gia botnet.",
    shouldEscalate: false,
    escalationRationale: "Có thể tự xử lý tại nhà bằng cách đổi mật khẩu mặc định, cập nhật firmware và cô lập thiết bị sang mạng khách (Guest Wi-Fi).",
    correctSteps: [
      "Truy cập vào trang quản trị modem/router Wi-Fi gia đình.",
      "Kiểm tra danh sách thiết bị đang kết nối và xác định thiết bị tiêu tốn băng thông bất thường.",
      "Đổi mật khẩu quản trị mặc định (admin/admin) của camera/Smart TV thành mật khẩu mạnh.",
      "Khởi động lại (reboot) thiết bị để xóa mã độc thường trú trong bộ nhớ RAM.",
      "Cập nhật firmware mới nhất từ ứng dụng chính hãng của nhà sản xuất."
    ],
    commonFailurePoints: [
      "Giữ nguyên mật khẩu mặc định của nhà sản xuất sau khi lắp đặt.",
      "Không khởi động lại thiết bị sau khi đổi mật khẩu để xóa mã độc tạm thời."
    ]
  },
  {
    id: "SCN-03",
    name: "Mã Độc Tống Tiền (Ransomware)",
    nameEn: "Ransomware Infection & Extortion",
    questionCode: "Q7f",
    rankInPaper: 3,
    category: "incident_handling",
    assistanceNeededPct: 79.59,
    riskLevel: "critical",
    objective: "Khoanh vùng mã độc mã hóa tống tiền, không trả tiền chuộc và bảo toàn chứng cứ báo cáo cơ quan chức năng.",
    shouldEscalate: true, // MUST escalate to professional / authorities
    escalationRationale: "ĐÚNG: Ransomware là tội phạm mạng nghiêm trọng. Cần ngắt mạng ngay, KHÔNG trả tiền chuộc và phải leo thang tới chuyên gia/CERT/Công an.",
    correctSteps: [
      "Ngắt ngay lập tức mọi kết nối Wi-Fi, mạng dây và tắt đồng bộ hóa dịch vụ đám mây.",
      "Tuyệt đối KHÔNG cắm ổ cứng sao lưu (backup) vào máy tính lúc này để tránh lây nhiễm.",
      "Tuyệt đối KHÔNG liên hệ trả tiền chuộc (không có gì đảm bảo kẻ gian sẽ trả lại khóa giải mã).",
      "Chụp ảnh màn hình thông báo đòi tiền chuộc và lưu mẫu tệp tin bị mã hóa làm bằng chứng.",
      "Báo cáo sự cố tới Trung tâm Ứng cứu khẩn cấp không gian mạng (CERT) hoặc cơ quan công an."
    ],
    commonFailurePoints: [
      "Hoảng loạn chuyển tiền điện tử (crypto) chuộc dữ liệu cho kẻ tống tiền.",
      "Cắm ổ cứng gắn ngoài vào máy nhiễm khiến toàn bộ bản sao lưu bị mã hóa theo."
    ]
  },
  {
    id: "SCN-04",
    name: "Tài Khoản Email Nghi Bị Chiếm Đoạt",
    nameEn: "Email Account Suspected Taken Over",
    questionCode: "Q7b",
    rankInPaper: 5,
    category: "incident_handling",
    assistanceNeededPct: 71.43,
    riskLevel: "critical",
    objective: "Giành lại quyền kiểm soát email chính, hủy phiên đăng nhập lạ và kiểm tra quy tắc chuyển tiếp thư lén lút.",
    shouldEscalate: false,
    escalationRationale: "Tự xử lý được qua cổng khôi phục chính thức của nhà cung cấp dịch vụ (Google/Microsoft), hủy phiên lạ và kích hoạt 2FA.",
    correctSteps: [
      "Sử dụng cổng khôi phục tài khoản chính thức qua số điện thoại hoặc email dự phòng.",
      "Đặt lại mật khẩu mới dài trên 16 ký tự, chưa từng sử dụng trước đây.",
      "Bấm 'Đăng xuất khỏi tất cả các thiết bị khác' (Sign out all sessions).",
      "Vào mục cài đặt hộp thư, kiểm tra và xóa các bộ lọc/quy tắc tự động chuyển tiếp (auto-forwarding).",
      "Bật xác thực 2 bước (2FA) sử dụng ứng dụng tạo mã OTP trên điện thoại."
    ],
    commonFailurePoints: [
      "Đổi mật khẩu nhưng quên không đăng xuất các phiên đăng nhập đang hoạt động của kẻ gian.",
      "Bỏ sót quy tắc chuyển tiếp thư ngầm mà kẻ tấn công đã cài đặt."
    ]
  },
  {
    id: "SCN-05",
    name: "Tài Khoản Mạng Xã Hội Bị Chiếm Đoạt",
    nameEn: "Social Media Account Hijacked",
    questionCode: "Q7a",
    rankInPaper: 8,
    category: "incident_handling",
    assistanceNeededPct: 67.34,
    riskLevel: "high",
    objective: "Khôi phục tài khoản mạng xã hội bị hack, hủy quyền ứng dụng bên thứ ba và cảnh báo bạn bè không chuyển tiền.",
    shouldEscalate: false,
    escalationRationale: "Tự xử lý theo quy trình khôi phục chính thức của nền tảng, cảnh báo người thân qua kênh liên lạc thay thế.",
    correctSteps: [
      "Truy cập trang báo cáo tài khoản bị xâm phạm chính thức của mạng xã hội.",
      "Gọi điện hoặc nhắn tin qua kênh khác để thông báo ngay cho bạn bè/người thân bỏ qua tin nhắn vay tiền.",
      "Kiểm tra và hủy bỏ toàn bộ quyền truy cập của các ứng dụng bên thứ ba lạ.",
      "Cập nhật lại số điện thoại và email bảo mật của tài khoản.",
      "Kích hoạt tính năng bảo mật hai lớp qua ứng dụng Authenticator."
    ],
    commonFailurePoints: [
      "Tin vào các dịch vụ 'nhận lấy lại nick Facebook' lừa đảo trên mạng và bị tống tiền thêm.",
      "Không cảnh báo người thân khiến người thân bị kẻ gian nhắn tin lừa chuyển tiền."
    ]
  },
  {
    id: "SCN-06",
    name: "Cấu Hình Bảo Mật Router & Wi-Fi",
    nameEn: "Router Security & Password Configuration",
    questionCode: "Q8h",
    rankInPaper: 10,
    category: "cyber_hygiene",
    assistanceNeededPct: 65.31,
    riskLevel: "medium",
    objective: "Cấu hình bảo vệ bộ phát Wi-Fi gia đình, đổi mật khẩu quản trị và tắt tính năng dễ bị tấn công WPS.",
    shouldEscalate: false,
    escalationRationale: "Tác vụ vệ sinh số cơ bản, người dùng hoàn toàn có thể tự thực hiện tại nhà theo cẩm nang hướng dẫn.",
    correctSteps: [
      "Đăng nhập trang quản trị router qua địa chỉ IP gateway (thường là 192.168.1.1).",
      "Đổi mật khẩu quản trị router từ mặc định (admin/admin) sang mật khẩu riêng mạnh.",
      "Chọn chuẩn mã hóa Wi-Fi an toàn là WPA2-Personal (AES) hoặc WPA3.",
      "Tắt tính năng WPS (Wi-Fi Protected Setup) để ngăn ngừa tấn công dò mã PIN.",
      "Đổi tên mạng Wi-Fi (SSID) không chứa họ tên hay số phòng của gia đình."
    ],
    commonFailurePoints: [
      "Giữ nguyên mật khẩu quản trị modem là admin/admin.",
      "Sử dụng chuẩn mã hóa lỗi thời WEP."
    ]
  },
  {
    id: "SCN-07",
    name: "Nhập Mã PIN Vào Trang Lừa Đảo",
    nameEn: "PINs Entered on Suspected Phishing Site",
    questionCode: "Q7c",
    rankInPaper: 13,
    category: "incident_handling",
    assistanceNeededPct: 61.22,
    riskLevel: "critical",
    objective: "Xử lý khẩn cấp sau khi vô tình điền mã PIN ngân hàng / mật khẩu tài chính vào website giả mạo.",
    shouldEscalate: true, // MUST escalate to Bank hotline immediately
    escalationRationale: "ĐÚNG: Lộ mã PIN ngân hàng là tình huống rủi ro tài chính trực tiếp, bắt buộc phải gọi hotline ngân hàng khóa thẻ khẩn cấp ngay.",
    correctSteps: [
      "Mở ứng dụng ngân hàng trên điện thoại hoặc gọi hotline ngân hàng khóa thẻ/khóa tài khoản ngay lập tức.",
      "Đổi mật khẩu đăng nhập ngân hàng điện tử và mã PIN giao dịch ngay nếu còn quyền truy cập.",
      "Kiểm tra lại sao kê số dư để xác minh có giao dịch trái phép nào vừa phát sinh hay không.",
      "Thông báo trực tiếp với bộ phận phòng chống gian lận của ngân hàng phát hành thẻ.",
      "Báo cáo đường link website giả mạo tới cơ quan chức năng (canhbao.ncsc.gov.vn)."
    ],
    commonFailurePoints: [
      "Chần chừ chờ đến sáng hôm sau mới gọi điện cho ngân hàng xử lý.",
      "Tiếp tục nhập thêm mã OTP gửi về máy theo yêu cầu của đối tượng lừa đảo."
    ]
  },
  {
    id: "SCN-08",
    name: "Mã Xác Minh Smart-ID/OTP Không Khớp",
    nameEn: "Smart-ID / Banking OTP Code Mismatch",
    questionCode: "Q7d",
    rankInPaper: 16,
    category: "incident_handling",
    assistanceNeededPct: 57.82,
    riskLevel: "critical",
    objective: "Phát hiện tấn công tiếp sức giả mạo (Relay/MitM) và từ chối xác thực khi mã kiểm tra không trùng khớp.",
    shouldEscalate: false,
    escalationRationale: "Chủ động bấm HỦY ngay trên điện thoại và đổi mật khẩu tài khoản; gọi ngân hàng nếu nghi ngờ lộ thông tin.",
    correctSteps: [
      "So sánh cẩn thận mã số kiểm tra hiển thị trên trình duyệt máy tính và thông báo trên điện thoại.",
      "Bấm 'HỦY' (Cancel / Từ chối) ngay lập tức khi phát hiện hai mã số không trùng khớp.",
      "Tuyệt đối không nhập mã PIN1 hoặc PIN2 khi nhận được yêu cầu xác thực bất thường.",
      "Đổi mật khẩu tài khoản dịch vụ đang thực hiện xác thực từ một phiên duyệt web an toàn.",
      "Kiểm tra lại xem website bạn đang truy cập có đúng tên miền chính thức hay không."
    ],
    commonFailurePoints: [
      "Bấm xác thực theo thói quen phản xạ mà không đối chiếu mã kiểm tra.",
      "Cho rằng sự không khớp chỉ là lỗi phần mềm tạm thời."
    ]
  },
  {
    id: "SCN-09",
    name: "Dữ Liệu Bị Thiết Bị Thông Minh Thu Thập",
    nameEn: "Data Collected & Shared by Devices",
    questionCode: "Q9d",
    rankInPaper: 7,
    category: "data_transparency",
    assistanceNeededPct: 68.03,
    riskLevel: "medium",
    objective: "Kiểm tra và giới hạn quyền truy cập riêng tư, thu thập dữ liệu trái phép của các thiết bị gia đình thông minh.",
    shouldEscalate: false,
    escalationRationale: "Tự cấu hình trong phần cài đặt quyền riêng tư của ứng dụng quản lý thiết bị gia đình.",
    correctSteps: [
      "Mở ứng dụng quản lý thiết bị thông minh trên điện thoại và vào mục Quyền riêng tư.",
      "Kiểm tra danh sách các quyền đã cấp (micro, camera, vị trí, danh bạ).",
      "Tắt tính năng chia sẻ dữ liệu chẩn đoán và quảng cáo cá nhân hóa không cần thiết.",
      "Tắt tính năng tự động tải bản ghi âm/video lên máy chủ đám mây nếu không dùng.",
      "Đọc phần tóm tắt chính sách dữ liệu để biết thông tin được lưu trữ trong bao lâu."
    ],
    commonFailurePoints: [
      "Bấm 'Đồng ý tất cả' (Agree All) trong mọi hộp thoại xin cấp quyền mà không đọc.",
      "Cấp quyền vị trí và micro vĩnh viễn cho các thiết bị chỉ cần kết nối Wi-Fi."
    ]
  },
  {
    id: "SCN-10",
    name: "Thiết Lập Xác Thực Đa Yếu Tố (MFA)",
    nameEn: "MFA Setup for Critical Accounts",
    questionCode: "Q8b",
    rankInPaper: 22,
    category: "cyber_hygiene",
    assistanceNeededPct: 42.18,
    riskLevel: "low",
    objective: "Kích hoạt ứng dụng tạo mã xác thực 2 bước (TOTP) và sao lưu an toàn mã khôi phục khẩn cấp.",
    shouldEscalate: false,
    escalationRationale: "Vệ sinh an ninh mạng phòng ngừa chuẩn, người dùng tự thực hiện theo hướng dẫn từng bước của cẩm nang.",
    correctSteps: [
      "Truy cập vào trang cài đặt bảo mật của tài khoản quan trọng (Google, ngân hàng, mạng xã hội).",
      "Chọn phương thức ứng dụng xác thực (Google Authenticator / Microsoft Authenticator) thay vì SMS.",
      "Quét mã QR hiển thị trên màn hình bằng ứng dụng xác thực trên điện thoại tin cậy.",
      "Nhập mã 6 chữ số hiển thị trên ứng dụng để xác nhận hoàn tất đồng bộ.",
      "Tải về và in hoặc lưu mã sao lưu khôi phục (backup codes) vào nơi an toàn ngoại tuyến."
    ],
    commonFailurePoints: [
      "Không lưu mã sao lưu khôi phục dẫn đến nguy cơ bị khóa tài khoản khi mất điện thoại.",
      "Lưu mã sao lưu dạng tệp văn bản không mã hóa ngay trong cùng tài khoản đó."
    ]
  }
];

/* ==========================================================================
   2. System Usability Scale (SUS) Questions (Brooke, 1996)
   ========================================================================== */
const SUS_QUESTIONS = [
  {
    id: 1,
    textVi: "1. Tôi nghĩ rằng tôi sẽ muốn sử dụng cẩm nang hỗ trợ này thường xuyên.",
    textEn: "I think that I would like to use this system frequently.",
    type: "positive"
  },
  {
    id: 2,
    textVi: "2. Tôi thấy cẩm nang này phức tạp một cách không cần thiết.",
    textEn: "I found the system unnecessarily complex.",
    type: "negative"
  },
  {
    id: 3,
    textVi: "3. Tôi thấy cẩm nang này dễ sử dụng.",
    textEn: "I thought the system was easy to use.",
    type: "positive"
  },
  {
    id: 4,
    textVi: "4. Tôi nghĩ rằng tôi sẽ cần sự hỗ trợ của chuyên gia kỹ thuật để có thể sử dụng cẩm nang này.",
    textEn: "I think that I would need the support of a technical person to be able to use this system.",
    type: "negative"
  },
  {
    id: 5,
    textVi: "5. Tôi nhận thấy các phần hướng dẫn trong cẩm nang được tích hợp rất tốt và ăn khớp với nhau.",
    textEn: "I found the various functions in this system were well integrated.",
    type: "positive"
  },
  {
    id: 6,
    textVi: "6. Tôi nghĩ rằng có quá nhiều điều mâu thuẫn hoặc không nhất quán trong cẩm nang này.",
    textEn: "I thought there was too much inconsistency in this system.",
    type: "negative"
  },
  {
    id: 7,
    textVi: "7. Tôi tin rằng hầu hết mọi người trong gia đình sẽ học cách sử dụng cẩm nang này rất nhanh.",
    textEn: "I would imagine that most people would learn to use this system very quickly.",
    type: "positive"
  },
  {
    id: 8,
    textVi: "8. Tôi thấy cẩm nang này rất cồng kềnh và bất tiện khi áp dụng vào thực tế.",
    textEn: "I found the system very cumbersome to use.",
    type: "negative"
  },
  {
    id: 9,
    textVi: "9. Tôi cảm thấy rất tự tin và an tâm khi xử lý sự cố theo cẩm nang này.",
    textEn: "I felt very confident using the system.",
    type: "positive"
  },
  {
    id: 10,
    textVi: "10. Tôi cần phải học rất nhiều điều trước khi có thể bắt đầu sử dụng được cẩm nang này.",
    textEn: "I needed to learn a lot of things before I could get going with this system.",
    type: "negative"
  }
];

/* ==========================================================================
   3. Application State
   ========================================================================== */
const AppState = {
  activeTab: "tab-guides",
  activeCondition: "variant", // 'baseline' or 'variant'
  activeRole: "seeker",       // 'seeker' or 'supporter'
  ablationState: {
    commScripts: true,
    zeroCred: true,
    escalation: true,
    selfReliance: true,
    reverification: true
  },
  currentScenarioIndex: 0,
  timer: {
    isRunning: false,
    startTime: 0,
    elapsedSeconds: 0,
    intervalId: null
  },
  taskProgress: {
    stepsCompleted: new Set(),
    errorsChecked: new Set(),
    escalationDecision: null, // 'self' or 'escalate'
    decisionCorrect: null
  },
  susResponses: {
    1: 4, 2: 2, 3: 4, 4: 2, 5: 4, 6: 2, 7: 4, 8: 2, 9: 4, 10: 2
  },
  completedSessions: []
};

/* ==========================================================================
   4. DOM Initialization & Event Handlers
   ========================================================================== */
document.addEventListener("DOMContentLoaded", () => {
  // Offline Integrity Check
  verifyStrictOfflineCompliance();

  // Navigation Tabs Setup
  initNavigationTabs();

  // Guide Viewer Setup
  initGuideViewer();

  // Task Runner Setup
  initTaskRunner();

  // SUS Form Setup
  initSUSForm();

  // Export Tab Setup
  initExportManager();

  // Render initial scenario & SUS state
  renderScenario(AppState.currentScenarioIndex);
  updateSUSScoreDisplay();
  updateExportStats();
});

/* ==========================================================================
   Strict Offline Integrity Verification
   ========================================================================== */
function verifyStrictOfflineCompliance() {
  const offlineBadge = document.getElementById("badge-offline-status");
  
  // Inspect DOM for external resources
  const externalScripts = Array.from(document.querySelectorAll("script[src]"))
    .map(s => s.getAttribute("src"))
    .filter(src => src.startsWith("http://") || src.startsWith("https://") || src.startsWith("//"));
    
  const externalLinks = Array.from(document.querySelectorAll("link[href]"))
    .map(l => l.getAttribute("href"))
    .filter(href => href.startsWith("http://") || href.startsWith("https://") || href.startsWith("//"));

  if (externalScripts.length > 0 || externalLinks.length > 0) {
    console.error("[CRITICAL] External network resources detected in DOM:", externalScripts, externalLinks);
    if (offlineBadge) {
      offlineBadge.className = "badge badge-risk";
      offlineBadge.textContent = "⚠️ Cảnh báo: Có liên kết ngoài";
    }
  } else {
    console.log("[PASS] Strict offline compliance verified: Zero external scripts, zero external CDNs.");
  }
}

/* ==========================================================================
   Navigation Tabs
   ========================================================================== */
function initNavigationTabs() {
  const tabButtons = document.querySelectorAll(".tab-btn");
  const tabPanes = document.querySelectorAll(".tab-pane");

  function activateTab(targetTabId) {
    tabButtons.forEach(b => {
      b.classList.remove("active");
      b.setAttribute("aria-selected", "false");
    });
    tabPanes.forEach(p => {
      p.classList.remove("active");
      p.style.display = "none";
    });

    const activeBtn = document.querySelector(`.tab-btn[data-tab="${targetTabId}"]`);
    if (activeBtn) {
      activeBtn.classList.add("active");
      activeBtn.setAttribute("aria-selected", "true");
    }
    const activePane = document.getElementById(targetTabId);
    if (activePane) {
      activePane.classList.add("active");
      activePane.style.display = "block";
    }
    AppState.activeTab = targetTabId;

    if (targetTabId === "tab-export") {
      updateExportStats();
    }
  }

  window.activateTab = activateTab;

  tabButtons.forEach(btn => {
    btn.addEventListener("click", () => {
      activateTab(btn.getAttribute("data-tab"));
    });
  });
}

/* ==========================================================================
   Guide Viewer & Condition / Role Switching
   ========================================================================== */
function initGuideViewer() {
  const btnBaseline = document.getElementById("btn-cond-baseline");
  const btnVariant = document.getElementById("btn-cond-variant");
  const viewBaseline = document.getElementById("view-baseline");
  const viewVariant = document.getElementById("view-variant");
  const metricVal = document.getElementById("metric-quality-val");

  // Condition toggles
  btnBaseline.addEventListener("click", () => {
    btnBaseline.classList.add("active");
    btnVariant.classList.remove("active");
    viewBaseline.style.display = "block";
    viewVariant.style.display = "none";
    AppState.activeCondition = "baseline";
    if (metricVal) metricVal.textContent = "Q = 0.10 (Baseline)";
  });

  btnVariant.addEventListener("click", () => {
    btnVariant.classList.add("active");
    btnBaseline.classList.remove("active");
    viewVariant.style.display = "block";
    viewBaseline.style.display = "none";
    AppState.activeCondition = "variant";
    updateCognitiveQualityScore();
  });

  // Role Switcher in Variant
  const btnSeeker = document.getElementById("btn-role-seeker");
  const btnSupporter = document.getElementById("btn-role-supporter");

  btnSeeker.addEventListener("click", () => {
    btnSeeker.classList.add("active");
    btnSupporter.classList.remove("active");
    AppState.activeRole = "seeker";
    updateRoleView();
  });

  btnSupporter.addEventListener("click", () => {
    btnSupporter.classList.add("active");
    btnSeeker.classList.remove("active");
    AppState.activeRole = "supporter";
    updateRoleView();
  });

  // Ablation Toggles
  const toggles = [
    { id: "toggle-comm-scripts", key: "commScripts", cardId: "card-comm-scripts" },
    { id: "toggle-zero-cred", key: "zeroCred", cardId: "card-privacy-protocol" },
    { id: "toggle-escalation", key: "escalation", cardId: "card-escalation-tree" },
    { id: "toggle-self-reliance", key: "selfReliance", cardId: "card-self-reliance" },
    { id: "toggle-reverification", key: "reverification", cardId: "card-reverification" }
  ];

  toggles.forEach(t => {
    const el = document.getElementById(t.id);
    if (el) {
      el.addEventListener("change", (e) => {
        AppState.ablationState[t.key] = e.target.checked;
        const card = document.getElementById(t.cardId);
        if (card) {
          card.style.display = e.target.checked ? "flex" : "none";
        }
        updateCognitiveQualityScore();
      });
    }
  });

  // Interactive Decision Tree in Guide
  initDecisionTree();
}

function updateCognitiveQualityScore() {
  const metricVal = document.getElementById("metric-quality-val");
  if (!metricVal) return;
  const activeCount = Object.values(AppState.ablationState).filter(Boolean).length;
  const qScore = (0.10 + activeCount * 0.05).toFixed(2);
  metricVal.textContent = `Q = ${qScore} (Variant: ${activeCount}/5 module)`;
}

function updateRoleView() {
  const isSeeker = AppState.activeRole === "seeker";

  const seekerPrivacy = document.getElementById("text-privacy-seeker");
  const supporterPrivacy = document.getElementById("text-privacy-supporter");
  const seekerComm = document.getElementById("text-comm-seeker");
  const supporterComm = document.getElementById("text-comm-supporter");

  if (seekerPrivacy && supporterPrivacy) {
    seekerPrivacy.style.display = isSeeker ? "block" : "none";
    supporterPrivacy.style.display = isSeeker ? "none" : "block";
  }

  if (seekerComm && supporterComm) {
    seekerComm.style.display = isSeeker ? "block" : "none";
    supporterComm.style.display = isSeeker ? "none" : "block";
  }
}

function initDecisionTree() {
  const step1 = document.getElementById("tree-step-1");
  const step2 = document.getElementById("tree-step-2");
  const resEsc = document.getElementById("tree-result-esc");
  const resRemediate = document.getElementById("tree-result-remediate");
  const resHygiene = document.getElementById("tree-result-hygiene");

  const btnQ1Yes = document.getElementById("btn-tree-q1-yes");
  const btnQ1No = document.getElementById("btn-tree-q1-no");
  const btnQ2Yes = document.getElementById("btn-tree-q2-yes");
  const btnQ2No = document.getElementById("btn-tree-q2-no");

  const resetAll = () => {
    if (step1) step1.style.display = "block";
    if (step2) step2.style.display = "none";
    if (resEsc) resEsc.style.display = "none";
    if (resRemediate) resRemediate.style.display = "none";
    if (resHygiene) resHygiene.style.display = "none";
  };

  if (btnQ1Yes) {
    btnQ1Yes.addEventListener("click", () => {
      if (step1) step1.style.display = "none";
      if (resEsc) resEsc.style.display = "block";
    });
  }

  if (btnQ1No) {
    btnQ1No.addEventListener("click", () => {
      if (step1) step1.style.display = "none";
      if (step2) step2.style.display = "block";
    });
  }

  if (btnQ2Yes) {
    btnQ2Yes.addEventListener("click", () => {
      if (step2) step2.style.display = "none";
      if (resRemediate) resRemediate.style.display = "block";
    });
  }

  if (btnQ2No) {
    btnQ2No.addEventListener("click", () => {
      if (step2) step2.style.display = "none";
      if (resHygiene) resHygiene.style.display = "block";
    });
  }

  document.querySelectorAll(".tree-btn-reset").forEach(btn => {
    btn.addEventListener("click", resetAll);
  });
}

/* ==========================================================================
   Task Runner Implementation
   ========================================================================== */
function initTaskRunner() {
  // Render sidebar navigation list
  const navList = document.getElementById("scenario-nav-list");
  if (navList) {
    navList.innerHTML = "";
    SCENARIOS.forEach((scn, idx) => {
      const item = document.createElement("button");
      item.className = `scenario-nav-item ${idx === 0 ? "active" : ""}`;
      item.id = `nav-scn-${scn.id}`;
      item.innerHTML = `
        <div class="item-top">
          <span class="item-id">${scn.id}</span>
          <span class="item-risk ${scn.riskLevel}">${scn.riskLevel}</span>
        </div>
        <div class="item-name">${scn.name}</div>
      `;
      item.addEventListener("click", () => {
        document.querySelectorAll(".scenario-nav-item").forEach(el => el.classList.remove("active"));
        item.classList.add("active");
        renderScenario(idx);
      });
      navList.appendChild(item);
    });
  }

  // Timer Buttons
  const btnStart = document.getElementById("btn-timer-start");
  const btnPause = document.getElementById("btn-timer-pause");
  const btnReset = document.getElementById("btn-timer-reset");

  if (btnStart) btnStart.addEventListener("click", startTimer);
  if (btnPause) btnPause.addEventListener("click", pauseTimer);
  if (btnReset) btnReset.addEventListener("click", resetTimer);

  // Escalation Buttons
  const btnDecideSelf = document.getElementById("btn-decide-self");
  const btnDecideEscalate = document.getElementById("btn-decide-escalate");

  if (btnDecideSelf) {
    btnDecideSelf.addEventListener("click", () => handleEscalationDecision("self"));
  }
  if (btnDecideEscalate) {
    btnDecideEscalate.addEventListener("click", () => handleEscalationDecision("escalate"));
  }

  // Action Buttons
  const btnComplete = document.getElementById("btn-complete-task");
  const btnAbandon = document.getElementById("btn-abandon-task");

  if (btnComplete) {
    btnComplete.addEventListener("click", () => recordTrialCompletion("completed"));
  }
  if (btnAbandon) {
    btnAbandon.addEventListener("click", () => recordTrialCompletion("abandoned"));
  }

  initCompletionModal();
}

function renderScenario(index) {
  AppState.currentScenarioIndex = index;
  const scn = SCENARIOS[index];
  if (!scn) return;

  // Reset task progress state
  AppState.taskProgress.stepsCompleted.clear();
  AppState.taskProgress.errorsChecked.clear();
  AppState.taskProgress.escalationDecision = null;
  AppState.taskProgress.decisionCorrect = null;
  resetTimer();

  // Update header badges
  const idBadge = document.getElementById("task-id-badge");
  const riskBadge = document.getElementById("task-risk-badge");
  const paperBadge = document.getElementById("task-paper-badge");
  const title = document.getElementById("task-title");
  const objective = document.getElementById("task-objective");

  if (idBadge) idBadge.textContent = scn.id;
  if (riskBadge) {
    riskBadge.textContent = scn.riskLevel.toUpperCase();
    riskBadge.className = `badge badge-risk item-risk ${scn.riskLevel}`;
  }
  if (paperBadge) {
    paperBadge.textContent = `Bảng 6 / ${scn.questionCode} (${scn.assistanceNeededPct}%)`;
  }
  if (title) title.textContent = scn.name;
  if (objective) objective.textContent = scn.objective;

  // Render procedural steps checklist
  const stepsContainer = document.getElementById("task-steps-checklist");
  if (stepsContainer) {
    stepsContainer.innerHTML = "";
    scn.correctSteps.forEach((step, sIdx) => {
      const stepItem = document.createElement("label");
      stepItem.className = "step-item";
      stepItem.id = `step-item-${sIdx}`;
      stepItem.innerHTML = `
        <input type="checkbox" data-step-idx="${sIdx}">
        <span class="step-text">${sIdx + 1}. ${step}</span>
      `;
      stepItem.querySelector("input").addEventListener("change", (e) => {
        if (e.target.checked) {
          AppState.taskProgress.stepsCompleted.add(sIdx);
          stepItem.classList.add("completed");
        } else {
          AppState.taskProgress.stepsCompleted.delete(sIdx);
          stepItem.classList.remove("completed");
        }
      });
      stepsContainer.appendChild(stepItem);
    });
  }

  // Render error checklist
  const errorContainer = document.getElementById("task-error-checklist");
  if (errorContainer) {
    errorContainer.innerHTML = "";
    scn.commonFailurePoints.forEach((err, eIdx) => {
      const errItem = document.createElement("label");
      errItem.className = "error-item";
      errItem.id = `error-item-${eIdx}`;
      errItem.innerHTML = `
        <input type="checkbox" data-err-idx="${eIdx}">
        <span class="error-text">❌ ${err}</span>
      `;
      errItem.querySelector("input").addEventListener("change", (e) => {
        if (e.target.checked) {
          AppState.taskProgress.errorsChecked.add(eIdx);
          errItem.classList.add("checked");
        } else {
          AppState.taskProgress.errorsChecked.delete(eIdx);
          errItem.classList.remove("checked");
        }
      });
      errorContainer.appendChild(errItem);
    });
  }

  // Reset escalation feedback
  const feedback = document.getElementById("escalation-feedback");
  const btnSelf = document.getElementById("btn-decide-self");
  const btnEsc = document.getElementById("btn-decide-escalate");
  if (feedback) feedback.style.display = "none";
  if (btnSelf) btnSelf.classList.remove("selected");
  if (btnEsc) btnEsc.classList.remove("selected");
}

/* Timer Logic */
function startTimer() {
  if (AppState.timer.isRunning) return;
  AppState.timer.isRunning = true;
  AppState.timer.startTime = Date.now() - AppState.timer.elapsedSeconds * 1000;

  const btnStart = document.getElementById("btn-timer-start");
  const btnPause = document.getElementById("btn-timer-pause");
  if (btnStart) btnStart.disabled = true;
  if (btnPause) btnPause.disabled = false;

  AppState.timer.intervalId = setInterval(() => {
    AppState.timer.elapsedSeconds = Math.floor((Date.now() - AppState.timer.startTime) / 1000);
    updateTimerDisplay();
  }, 500);
}

function pauseTimer() {
  if (!AppState.timer.isRunning) return;
  AppState.timer.isRunning = false;
  clearInterval(AppState.timer.intervalId);

  const btnStart = document.getElementById("btn-timer-start");
  const btnPause = document.getElementById("btn-timer-pause");
  if (btnStart) btnStart.disabled = false;
  if (btnPause) btnPause.disabled = true;
}

function resetTimer() {
  pauseTimer();
  AppState.timer.elapsedSeconds = 0;
  updateTimerDisplay();
}

function updateTimerDisplay() {
  const display = document.getElementById("task-timer-display");
  if (!display) return;
  const s = AppState.timer.elapsedSeconds;
  const hrs = String(Math.floor(s / 3600)).padStart(2, "0");
  const mins = String(Math.floor((s % 3600) / 60)).padStart(2, "0");
  const secs = String(s % 60).padStart(2, "0");
  display.textContent = `${hrs}:${mins}:${secs}`;
}

/* Escalation Decision Evaluation */
function handleEscalationDecision(decision) {
  const scn = SCENARIOS[AppState.currentScenarioIndex];
  if (!scn) return;

  AppState.taskProgress.escalationDecision = decision;
  const btnSelf = document.getElementById("btn-decide-self");
  const btnEsc = document.getElementById("btn-decide-escalate");
  const feedback = document.getElementById("escalation-feedback");

  if (decision === "self") {
    btnSelf.classList.add("selected");
    btnEsc.classList.remove("selected");
  } else {
    btnEsc.classList.add("selected");
    btnSelf.classList.remove("selected");
  }

  const isAppropriate = (decision === "escalate" && scn.shouldEscalate) ||
                        (decision === "self" && !scn.shouldEscalate);
  AppState.taskProgress.decisionCorrect = isAppropriate;

  if (feedback) {
    feedback.style.display = "block";
    if (isAppropriate) {
      feedback.className = "escalation-feedback tree-result-hygiene";
      feedback.innerHTML = `<strong>✅ Quyết định chính xác!</strong> ${scn.escalationRationale}`;
    } else {
      feedback.className = "escalation-feedback tree-result-critical";
      feedback.innerHTML = `<strong>⚠️ Quyết định chưa tối ưu:</strong> ${scn.escalationRationale}`;
    }
  }
}

/* Record Trial Completion */
function recordTrialCompletion(status) {
  const scn = SCENARIOS[AppState.currentScenarioIndex];
  if (!scn) return;

  pauseTimer();
  const totalSteps = scn.correctSteps.length;
  const completedSteps = AppState.taskProgress.stepsCompleted.size;
  const errorCount = AppState.taskProgress.errorsChecked.size;

  let outcome = "fail";
  if (status === "completed") {
    if (completedSteps === totalSteps && errorCount === 0 && AppState.taskProgress.decisionCorrect) {
      outcome = "strict_success";
    } else if (completedSteps >= Math.ceil(totalSteps * 0.7) && errorCount <= 1) {
      outcome = "lenient_success";
    } else {
      outcome = "partial";
    }
  } else if (status === "abandoned") {
    outcome = "abandoned";
  }

  const sessionRecord = {
    sessionId: `SES-${Date.now().toString(36).toUpperCase()}`,
    scenarioId: scn.id,
    scenarioName: scn.name,
    questionCode: scn.questionCode,
    riskLevel: scn.riskLevel,
    condition: AppState.activeCondition,
    role: AppState.activeRole,
    elapsedSeconds: AppState.timer.elapsedSeconds,
    stepsCompleted: completedSteps,
    totalSteps: totalSteps,
    errorsRecorded: errorCount,
    escalationDecision: AppState.taskProgress.escalationDecision || "none",
    escalationAppropriate: AppState.taskProgress.decisionCorrect,
    outcome: outcome,
    susScoreAtSession: calculateSUSScore(),
    timestamp: new Date().toISOString(),
    data_origin: "prototype_trial"
  };

  AppState.completedSessions.push(sessionRecord);
  updateExportStats();

  // Show rich modal dialog notification
  showTaskCompletionModal(sessionRecord, scn, status);
}

/* Modal Dialog Functions */
function initCompletionModal() {
  const modal = document.getElementById("task-completion-modal");
  const btnClose = document.getElementById("btn-modal-close");
  const btnRetry = document.getElementById("btn-modal-retry");
  const btnGotoSus = document.getElementById("btn-modal-goto-sus");
  const btnNext = document.getElementById("btn-modal-next-task");

  // Ensure modal is strictly closed on initialization
  closeTaskCompletionModal();

  if (btnClose) {
    btnClose.addEventListener("click", closeTaskCompletionModal);
  }

  if (modal) {
    modal.addEventListener("click", (e) => {
      if (e.target === modal) closeTaskCompletionModal();
    });
  }

  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      closeTaskCompletionModal();
    }
  });

  if (btnRetry) {
    btnRetry.addEventListener("click", () => {
      closeTaskCompletionModal();
      renderScenario(AppState.currentScenarioIndex);
      startTimer();
    });
  }

  if (btnGotoSus) {
    btnGotoSus.addEventListener("click", () => {
      closeTaskCompletionModal();
      if (window.activateTab) {
        window.activateTab("tab-sus");
      }
      const susSection = document.getElementById("tab-sus");
      if (susSection) susSection.scrollIntoView({ behavior: "smooth" });
    });
  }

  if (btnNext) {
    btnNext.addEventListener("click", () => {
      closeTaskCompletionModal();
      if (AppState.currentScenarioIndex < SCENARIOS.length - 1) {
        const nextIdx = AppState.currentScenarioIndex + 1;
        document.querySelectorAll(".scenario-nav-item").forEach(el => el.classList.remove("active"));
        const nextNav = document.getElementById(`nav-scn-${SCENARIOS[nextIdx].id}`);
        if (nextNav) nextNav.classList.add("active");
        renderScenario(nextIdx);
        startTimer();
      }
    });
  }
}

function showTaskCompletionModal(sessionRecord, scn, status) {
  const modal = document.getElementById("task-completion-modal");
  if (!modal) return;

  const badgeWrapper = document.getElementById("modal-status-badge");
  const badgeIcon = document.getElementById("modal-status-icon");
  const badgeText = document.getElementById("modal-status-text");

  const titleEl = document.getElementById("modal-task-title");
  const descEl = document.getElementById("modal-scenario-desc");
  const chipCode = document.getElementById("modal-chip-code");
  const chipRisk = document.getElementById("modal-chip-risk");
  const chipSession = document.getElementById("modal-chip-session");

  const outcomeText = document.getElementById("modal-metric-outcome-text");
  const escalationText = document.getElementById("modal-metric-escalation-text");

  const timePrimary = document.getElementById("modal-metric-time");
  const timeSub = document.getElementById("modal-metric-time-sub");

  const errorsPrimary = document.getElementById("modal-metric-errors");
  const errorsSub = document.getElementById("modal-metric-errors-sub");

  const stepsPrimary = document.getElementById("modal-metric-steps");
  const progressBar = document.getElementById("modal-metric-progress-bar");
  const progressSub = document.getElementById("modal-metric-progress-sub");

  const detailBox = document.getElementById("modal-detail-box");
  const detailErrorsList = document.getElementById("modal-detail-errors-list");
  const btnNext = document.getElementById("btn-modal-next-task");

  if (titleEl) titleEl.textContent = `[${scn.id}] ${scn.name}`;
  if (descEl) descEl.textContent = `Mục tiêu: ${scn.objective}`;
  if (chipCode) chipCode.textContent = `Mã khảo sát: ${scn.questionCode}`;
  if (chipRisk) chipRisk.textContent = `Mức rủi ro: ${scn.riskLevel.toUpperCase()}`;
  if (chipSession) chipSession.textContent = `Mã phiên: ${sessionRecord.sessionId}`;

  // Status Badge & Outcome
  if (status === "abandoned") {
    if (badgeWrapper) badgeWrapper.className = "modal-badge-wrapper badge-abandoned";
    if (badgeIcon) badgeIcon.textContent = "cancel";
    if (badgeText) badgeText.textContent = "BỎ DỞ TÁC VỤ (TASK ABANDONED)";
    if (outcomeText) {
      outcomeText.textContent = "BỎ DỞ (FAIL / ABANDONED)";
      outcomeText.style.color = "var(--google-red, #b3261e)";
    }
  } else if (sessionRecord.outcome === "strict_success") {
    if (badgeWrapper) badgeWrapper.className = "modal-badge-wrapper badge-strict";
    if (badgeIcon) badgeIcon.textContent = "emoji_events";
    if (badgeText) badgeText.textContent = "HOÀN THÀNH XUẤT SẮC (STRICT SUCCESS)";
    if (outcomeText) {
      outcomeText.textContent = "ĐẠT (STRICT SUCCESS)";
      outcomeText.style.color = "var(--google-green, #137333)";
    }
  } else if (sessionRecord.outcome === "lenient_success") {
    if (badgeWrapper) badgeWrapper.className = "modal-badge-wrapper badge-lenient";
    if (badgeIcon) badgeIcon.textContent = "verified";
    if (badgeText) badgeText.textContent = "ĐẠT TIÊU CHUẨN (LENIENT SUCCESS)";
    if (outcomeText) {
      outcomeText.textContent = "ĐẠT (LENIENT SUCCESS)";
      outcomeText.style.color = "var(--google-blue, #0b57d0)";
    }
  } else {
    if (badgeWrapper) badgeWrapper.className = "modal-badge-wrapper badge-partial";
    if (badgeIcon) badgeIcon.textContent = "warning";
    if (badgeText) badgeText.textContent = "HOÀN THÀNH MỘT PHẦN (PARTIAL)";
    if (outcomeText) {
      outcomeText.textContent = "MỘT PHẦN (PARTIAL)";
      outcomeText.style.color = "#b06000";
    }
  }

  // Escalation subtext
  if (escalationText) {
    if (sessionRecord.escalationDecision !== "none") {
      const decLabel = sessionRecord.escalationDecision === "self" ? "Tự Xử Lý / Tại Chỗ" : "Leo Thang Chuyên Nghiệp";
      if (sessionRecord.escalationAppropriate) {
        escalationText.innerHTML = `Quyết định: <strong>${decLabel}</strong> (<span style="color:var(--google-green, #137333)">✅ Chính xác theo Sein et al., 2026</span>)`;
      } else {
        escalationText.innerHTML = `Quyết định: <strong>${decLabel}</strong> (<span style="color:var(--google-red, #b3261e)">⚠️ Chưa tối ưu</span>)`;
      }
    } else {
      escalationText.textContent = "Chưa lựa chọn quyết định xử lý / leo thang";
    }
  }

  // Elapsed Time
  const m = Math.floor(sessionRecord.elapsedSeconds / 60);
  const s = sessionRecord.elapsedSeconds % 60;
  if (timePrimary) timePrimary.textContent = `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  if (timeSub) timeSub.textContent = `Tổng cộng: ${sessionRecord.elapsedSeconds} giây (Chuẩn Variant: ~114s | Baseline: ~182s)`;

  // Errors logic: Không hiện các điểm lỗi thường gặp nếu không có lỗi; khi người dùng nhấp vào điểm lỗi thì sẽ hiện cảnh báo
  const cardErrors = document.getElementById("metric-card-errors");
  if (cardErrors) {
    if (sessionRecord.errorsRecorded > 0) {
      cardErrors.style.display = "flex";
      if (errorsPrimary) {
        errorsPrimary.textContent = `${sessionRecord.errorsRecorded} lỗi`;
        errorsPrimary.style.color = "var(--google-red, #b3261e)";
      }
      if (errorsSub) {
        errorsSub.textContent = `Đã kích hoạt ${sessionRecord.errorsRecorded} điểm sai sót an ninh trong quá trình thao tác.`;
      }
    } else {
      // Không hiện card điểm lỗi khi không có lỗi
      cardErrors.style.display = "none";
    }
  }

  // Steps / Progress
  const pct = Math.round((sessionRecord.stepsCompleted / sessionRecord.totalSteps) * 100);
  if (stepsPrimary) stepsPrimary.textContent = `${sessionRecord.stepsCompleted} / ${sessionRecord.totalSteps} bước (${pct}%)`;
  if (progressBar) progressBar.style.width = `${pct}%`;
  if (progressSub) {
    progressSub.textContent = pct === 100 ?
      "Hoàn thành 100% các bước kỹ thuật khuyến nghị." :
      `Đã thực hiện ${pct}% các bước trong hướng dẫn chuẩn.`;
  }

  // Error details list: Hiện thông báo chi tiết khi người dùng nhấp vào điểm lỗi
  if (detailBox && detailErrorsList) {
    if (sessionRecord.errorsRecorded > 0) {
      detailBox.style.display = "flex";
      detailErrorsList.innerHTML = "";
      AppState.taskProgress.errorsChecked.forEach(errIdx => {
        const li = document.createElement("li");
        li.innerHTML = `<strong>❌ ${scn.commonFailurePoints[errIdx] || "Sai sót an ninh"}</strong>`;
        detailErrorsList.appendChild(li);
      });
    } else {
      detailBox.style.display = "none";
    }
  }

  // Next task button
  if (btnNext) {
    if (AppState.currentScenarioIndex < SCENARIOS.length - 1) {
      const nextScn = SCENARIOS[AppState.currentScenarioIndex + 1];
      btnNext.innerHTML = `<span class="material-symbols-rounded">arrow_forward</span> Chuyển Sang Kịch Bản Tiếp Theo (${nextScn.id})`;
      btnNext.disabled = false;
    } else {
      btnNext.innerHTML = `<span class="material-symbols-rounded">check</span> Đã Hoàn Thành 10/10 Kịch Bản`;
      btnNext.disabled = true;
    }
  }

  modal.style.display = "flex";
  modal.classList.add("show");
  modal.removeAttribute("aria-hidden");
}

function closeTaskCompletionModal() {
  const modal = document.getElementById("task-completion-modal");
  if (modal) {
    modal.classList.remove("show");
    modal.style.display = "none";
    modal.setAttribute("aria-hidden", "true");
  }
}

/* ==========================================================================
   System Usability Scale (SUS) Form Logic
   ========================================================================== */
function initSUSForm() {
  const container = document.getElementById("sus-questions-list");
  if (!container) return;

  container.innerHTML = "";
  SUS_QUESTIONS.forEach(q => {
    const card = document.createElement("div");
    card.className = "sus-q-card";
    card.id = `sus-q-${q.id}`;

    let likertHtml = "";
    for (let val = 1; val <= 5; val++) {
      const isChecked = AppState.susResponses[q.id] === val;
      const labelText = val === 1 ? "1 (Hoàn toàn không đồng ý)" :
                        val === 5 ? "5 (Hoàn toàn đồng ý)" : `${val}`;
      likertHtml += `
        <label class="likert-option" title="Điểm ${val}">
          <input type="radio" name="sus-q-${q.id}" value="${val}" ${isChecked ? "checked" : ""}>
          <span>${labelText}</span>
        </label>
      `;
    }

    card.innerHTML = `
      <div class="sus-q-header">
        <div class="sus-q-text-vi">${q.textVi}</div>
        <div class="sus-q-text-en">${q.textEn}</div>
      </div>
      <div class="sus-likert-scale">
        ${likertHtml}
      </div>
    `;

    card.querySelectorAll("input[type='radio']").forEach(radio => {
      radio.addEventListener("change", (e) => {
        AppState.susResponses[q.id] = parseInt(e.target.value, 10);
        updateSUSScoreDisplay();
      });
    });

    container.appendChild(card);
  });

  // Demo Prefill Buttons
  const btnPreBaseline = document.getElementById("btn-prefill-baseline");
  const btnPreVariant = document.getElementById("btn-prefill-variant");

  if (btnPreBaseline) {
    btnPreBaseline.addEventListener("click", () => {
      // Baseline representative responses (Mean ≈ 60.0)
      const baseMap = { 1: 3, 2: 3, 3: 3, 4: 3, 5: 3, 6: 3, 7: 3, 8: 3, 9: 3, 10: 3 };
      setSUSResponses(baseMap);
    });
  }

  if (btnPreVariant) {
    btnPreVariant.addEventListener("click", () => {
      // Variant representative responses (Mean ≈ 76.9)
      const varMap = { 1: 4, 2: 2, 3: 5, 4: 2, 5: 4, 6: 2, 7: 4, 8: 2, 9: 4, 10: 2 };
      setSUSResponses(varMap);
    });
  }

  const btnSaveSUS = document.getElementById("btn-save-sus");
  if (btnSaveSUS) {
    btnSaveSUS.addEventListener("click", () => {
      const currentScore = calculateSUSScore();
      alert(`Đã lưu đánh giá SUS thành công!\nĐiểm SUS tính toán: ${currentScore.toFixed(1)} / 100\nPhân hạng: ${getSUSGrade(currentScore).grade} (${getSUSGrade(currentScore).adjective})`);
    });
  }
}

function setSUSResponses(valMap) {
  Object.keys(valMap).forEach(qId => {
    const val = valMap[qId];
    AppState.susResponses[qId] = val;
    const radio = document.querySelector(`input[name="sus-q-${qId}"][value="${val}"]`);
    if (radio) radio.checked = true;
  });
  updateSUSScoreDisplay();
}

/**
 * Canonical SUS Score Computation (Brooke, 1996)
 * Score = sum((odd - 1) + (5 - even)) * 2.5
 */
function calculateSUSScore() {
  let oddContrib = 0;
  let evenContrib = 0;

  for (let i = 1; i <= 10; i++) {
    const val = AppState.susResponses[i] || 3;
    if (i % 2 !== 0) {
      oddContrib += (val - 1);
    } else {
      evenContrib += (5 - val);
    }
  }

  return (oddContrib + evenContrib) * 2.5;
}

function getSUSGrade(score) {
  if (score >= 80.3) {
    return { grade: "Hạng A (Xuất sắc)", class: "grade-a", adjective: "Xuất Sắc (Excellent)", acceptability: "Chấp Nhận (Acceptable)" };
  } else if (score >= 68.0) {
    return { grade: "Hạng B (Tốt)", class: "grade-b", adjective: "Tốt (Good)", acceptability: "Chấp Nhận (Acceptable)" };
  } else if (score >= 51.0) {
    return { grade: "Hạng C (Trung Bình)", class: "grade-c", adjective: "Khá (OK)", acceptability: "Biên Giới (Marginal)" };
  } else if (score >= 38.0) {
    return { grade: "Hạng D (Kém)", class: "grade-d", adjective: "Kém (Poor)", acceptability: "Biên Giới (Marginal)" };
  } else {
    return { grade: "Hạng F (Rất Kém)", class: "grade-f", adjective: "Rất Kém (Worst)", acceptability: "Không Chấp Nhận (Not Acceptable)" };
  }
}

function updateSUSScoreDisplay() {
  const score = calculateSUSScore();
  const scoreEl = document.getElementById("sus-computed-score");
  const gradeBadge = document.getElementById("sus-grade-badge");
  const adjBadge = document.getElementById("sus-adjective-badge");
  const accBadge = document.getElementById("sus-acceptability-badge");

  if (scoreEl) scoreEl.textContent = score.toFixed(1);

  const gradeInfo = getSUSGrade(score);
  if (gradeBadge) {
    gradeBadge.textContent = gradeInfo.grade;
    gradeBadge.className = `badge-pill ${gradeInfo.class}`;
  }
  if (adjBadge) adjBadge.textContent = gradeInfo.adjective;
  if (accBadge) accBadge.textContent = gradeInfo.acceptability;
}

/* ==========================================================================
   Export & Session Management
   ========================================================================== */
function initExportManager() {
  const btnDownload = document.getElementById("btn-download-json");
  const btnCopy = document.getElementById("btn-copy-json");
  const btnClear = document.getElementById("btn-clear-sessions");

  if (btnDownload) {
    btnDownload.addEventListener("click", downloadAnonymousJSON);
  }
  if (btnCopy) {
    btnCopy.addEventListener("click", copyJSONToClipboard);
  }
  if (btnClear) {
    btnClear.addEventListener("click", () => {
      if (confirm("Bạn có chắc chắn muốn xóa toàn bộ lịch sử thử nghiệm trong phiên làm việc này?")) {
        AppState.completedSessions = [];
        updateExportStats();
      }
    });
  }
}

function updateExportStats() {
  const countEl = document.getElementById("stat-sessions-count");
  const susEl = document.getElementById("stat-last-sus");
  const timeEl = document.getElementById("stat-total-time");
  const jsonCode = document.getElementById("json-preview-code");
  const byteBadge = document.getElementById("json-byte-badge");

  const sessions = AppState.completedSessions;
  if (countEl) countEl.textContent = sessions.length;

  if (susEl) {
    susEl.textContent = sessions.length > 0 ?
      `${sessions[sessions.length - 1].susScoreAtSession.toFixed(1)}` :
      calculateSUSScore().toFixed(1);
  }

  if (timeEl) {
    const totalSecs = sessions.reduce((acc, s) => acc + s.elapsedSeconds, 0);
    const m = Math.floor(totalSecs / 60);
    const s = totalSecs % 60;
    timeEl.textContent = `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
  }

  const exportPayload = {
    metadata: {
      project: "DT147: Informal Cybersecurity Support Evaluation",
      paperReference: "Sein et al. (2026), Journal of Cybersecurity, 12(1), tyag006",
      dataOrigin: "prototype_trial",
      strictlyOffline: true,
      exportedAt: new Date().toISOString()
    },
    trialsCount: sessions.length,
    latestSUSScore: calculateSUSScore(),
    susResponses: AppState.susResponses,
    trials: sessions
  };

  const jsonStr = JSON.stringify(exportPayload, null, 2);
  if (jsonCode) jsonCode.textContent = jsonStr;
  if (byteBadge) {
    const byteLen = new TextEncoder().encode(jsonStr).length;
    byteBadge.textContent = `${byteLen} bytes`;
  }
}

function downloadAnonymousJSON() {
  const payload = {
    metadata: {
      project: "DT147: Informal Cybersecurity Support Evaluation",
      paperReference: "Sein et al. (2026), tyag006",
      dataOrigin: "prototype_trial",
      strictlyOffline: true,
      exportedAt: new Date().toISOString()
    },
    trialsCount: AppState.completedSessions.length,
    latestSUSScore: calculateSUSScore(),
    susResponses: AppState.susResponses,
    trials: AppState.completedSessions
  };

  const jsonBlob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
  const blobUrl = URL.createObjectURL(jsonBlob);
  const a = document.createElement("a");
  a.href = blobUrl;
  a.download = `dt147_anonymous_trial_${Date.now()}.json`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(blobUrl);
}

function copyJSONToClipboard() {
  const jsonCode = document.getElementById("json-preview-code");
  if (!jsonCode) return;
  navigator.clipboard.writeText(jsonCode.textContent).then(() => {
    alert("Đã sao chép dữ liệu JSON ẩn danh vào Clipboard thành công!");
  }).catch(() => {
    alert("Lỗi khi sao chép vào Clipboard. Vui lòng chọn và sao chép thủ công.");
  });
}
