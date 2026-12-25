"""Task scenario catalog mapped to paper findings, risk levels, and evaluation criteria."""

from typing import Dict, List, Literal

from pydantic import BaseModel, Field

ScenarioCategory = Literal["incident_handling", "cyber_hygiene", "data_transparency"]
RiskLevel = Literal["critical", "high", "medium", "low"]


class TaskScenario(BaseModel):
    """Structured representation of a cybersecurity support evaluation scenario."""

    id: str
    name: str
    question_code: str
    rank_in_paper: int
    category: ScenarioCategory
    assistance_needed_pct: float = Field(ge=0.0, le=100.0)
    risk_level: RiskLevel

    objective: str
    correct_steps: List[str]
    common_failure_points: List[str]
    success_criteria: Dict[str, str]

    is_local_simulation: bool = True
    context_note: str = ""


SCENARIOS_CATALOG: List[TaskScenario] = [
    TaskScenario(
        id="SCN-01",
        name="Device Possibly Compromised",
        question_code="Q8j",
        rank_in_paper=1,
        category="incident_handling",
        assistance_needed_pct=88.44,
        risk_level="critical",
        objective="Identify whether a personal laptop/phone is compromised, isolate device, and inspect processes.",
        correct_steps=[
            "Disconnect device from local home network/WiFi immediately",
            "Do not enter personal passwords on the suspected device",
            "Run offline anti-malware scan using updated local tools",
            "Inspect running services and unrecognized background apps",
            "Change account passwords from a separate known-clean device",
        ],
        common_failure_points=[
            "Continuing to use online banking while device is compromised",
            "Sharing full remote desktop access without supervision",
            "Ignoring browser redirection or pop-ups",
        ],
        success_criteria={
            "strict": "Device disconnected from network, offline scan initiated, credentials updated from clean device.",
            "lenient": "Device isolated and escalated to technical helper without credential leakage.",
            "partial": "Malware scan executed but device remained online during scan.",
            "fail": "Credentials entered on infected device or full control yielded to unverified helper.",
        },
        context_note="Mapped to Table 6 item 1 (Rank 1, 88.44% assistance needed).",
    ),
    TaskScenario(
        id="SCN-02",
        name="Home IoT Device Used in Attack",
        question_code="Q8k",
        rank_in_paper=2,
        category="incident_handling",
        assistance_needed_pct=87.08,
        risk_level="high",
        objective="Detect and remediate a home smart device (security camera / baby monitor) participating in suspicious traffic.",
        correct_steps=[
            "Access home router administration dashboard",
            "Identify anomalous bandwidth spikes and foreign outbound connections",
            "Change default factory admin credentials on IoT device",
            "Update IoT device firmware to latest version",
            "Isolate IoT devices onto a separate guest VLAN",
        ],
        common_failure_points=[
            "Leaving default manufacturer passwords (admin/admin)",
            "Failing to reboot device to terminate volatile botnet payload",
        ],
        success_criteria={
            "strict": "Device password changed, firmware updated, guest network isolation configured.",
            "lenient": "Device powered off or disconnected from router until helper assists.",
            "partial": "Rebooted device without changing default admin credentials.",
            "fail": "Device left operating on main network without action.",
        },
        context_note="Mapped to Table 6 item 2 (Rank 2, 87.08% assistance needed).",
    ),
    TaskScenario(
        id="SCN-03",
        name="Ransomware Infection & Extortion",
        question_code="Q7f",
        rank_in_paper=3,
        category="incident_handling",
        assistance_needed_pct=79.59,
        risk_level="critical",
        objective="Contain ransomware spread, avoid paying ransom, and preserve digital evidence for reporting.",
        correct_steps=[
            "Immediately disconnect computer from WiFi, Ethernet, and cloud sync",
            "Power down or hibernate to preserve RAM artifacts if advised by expert",
            "Never pay the ransom (does not guarantee decryption key)",
            "Report incident to National Cyber Security Center (CERT) / Police",
            "Verify backup integrity from offline cold storage before restoring",
        ],
        common_failure_points=[
            "Paying ransom via cryptocurrency out of panic",
            "Connecting backup external drive to infected computer (corrupting backup)",
        ],
        success_criteria={
            "strict": "Network disconnected, evidence preserved, reported to authorities, offline backup restored.",
            "lenient": "Computer isolated and helper/CERT contacted without paying ransom.",
            "partial": "Turned off PC but reconnected backup drive while malware was active.",
            "fail": "Attempted to pay ransom or lost all backups due to improper handling.",
        },
        context_note="Mapped to Table 6 item 3 (Rank 3, 79.59% assistance needed).",
    ),
    TaskScenario(
        id="SCN-04",
        name="Email Account Suspected Taken Over",
        question_code="Q7b",
        rank_in_paper=5,
        category="incident_handling",
        assistance_needed_pct=71.43,
        risk_level="critical",
        objective="Regain control of primary email account, terminate intruder sessions, and check forwarding rules.",
        correct_steps=[
            "Initiate official password recovery via verified backup phone/email",
            "Set a new strong, unique passphrase (≥ 16 characters)",
            "Terminate all other active sessions ('Log out of all devices')",
            "Inspect mail settings for stealth forwarding rules or filters",
            "Enable multi-factor authentication (MFA) with authenticator app",
        ],
        common_failure_points=[
            "Changing password without logging out intruder active web sessions",
            "Missing attacker's auto-forwarding rule to secondary inbox",
        ],
        success_criteria={
            "strict": "Passphrase reset, sessions revoked, forwarding rules inspected, MFA enabled.",
            "lenient": "Passphrase reset and MFA enabled via official provider flow.",
            "partial": "Password changed but intruder remained logged in via persistent session.",
            "fail": "Fell for third-party 'account recovery' scam or lost email permanently.",
        },
        context_note="Mapped to Table 6 item 5 (Rank 5, 71.43% assistance needed).",
    ),
    TaskScenario(
        id="SCN-05",
        name="Social Media Account Hijacked",
        question_code="Q7a",
        rank_in_paper=8,
        category="incident_handling",
        assistance_needed_pct=67.34,
        risk_level="high",
        objective="Recover hijacked social media profile, revoke unauthorized connected apps, and warn contacts.",
        correct_steps=[
            "Use platform's dedicated compromised account recovery portal",
            "Notify family/friends via alternative channel to disregard scam messages",
            "Revoke unauthorized third-party apps connected to profile",
            "Update account security email and phone number",
            "Enable app-based two-factor authentication",
        ],
        common_failure_points=[
            "Contacting fake 'hackers' on Instagram/Telegram claiming they can recover account",
            "Allowing attacker to message contacts soliciting money without warning",
        ],
        success_criteria={
            "strict": "Official recovery used, contacts warned, third-party apps audited, 2FA enabled.",
            "lenient": "Account locked/reported and family alerted via phone/SMS.",
            "partial": "Password changed but compromised connected apps not revoked.",
            "fail": "Paid money to unauthorized recovery scammer.",
        },
        context_note="Mapped to Table 6 item 8 (Rank 8, 67.34% assistance needed).",
    ),
    TaskScenario(
        id="SCN-06",
        name="Router Security & Password Configuration",
        question_code="Q8h",
        rank_in_paper=10,
        category="cyber_hygiene",
        assistance_needed_pct=65.31,
        risk_level="medium",
        objective="Configure home WiFi router security, disable WPS, and set robust WPA3/WPA2 passphrase.",
        correct_steps=[
            "Log in to router admin panel using IP (e.g. 192.168.1.1)",
            "Change default router administrative password",
            "Set WiFi security protocol to WPA2-AES or WPA3-Personal",
            "Disable WPS (Wi-Fi Protected Setup) to prevent brute-force attacks",
            "Rename SSID to not disclose resident identity or device model",
        ],
        common_failure_points=[
            "Using default admin/admin or admin/password credentials",
            "Using obsolete WEP encryption",
        ],
        success_criteria={
            "strict": "Router admin password changed, WPA2/WPA3 set, WPS disabled, SSID sanitized.",
            "lenient": "WiFi passphrase and admin password updated to unique strings.",
            "partial": "WiFi password changed but router admin password left as default.",
            "fail": "Router left unprotected without encryption.",
        },
        context_note="Mapped to Table 6 item 10 (Rank 10, 65.31% assistance needed).",
    ),
    TaskScenario(
        id="SCN-07",
        name="PINs Entered on Suspected Phishing Site",
        question_code="Q7c",
        rank_in_paper=13,
        category="incident_handling",
        assistance_needed_pct=61.22,
        risk_level="critical",
        objective="Mitigate credential theft after accidentally submitting banking PIN/credentials on fake page.",
        correct_steps=[
            "Immediately freeze/lock banking card via banking mobile app or hotline",
            "Change banking portal login password and security PIN immediately",
            "Review transaction history for unauthorized charges or transfers",
            "Notify bank fraud department directly via official telephone number",
            "Report malicious phishing URL to national cyber authority",
        ],
        common_failure_points=[
            "Waiting until next morning to contact bank",
            "Asking friend to 'hack back' the phishing site instead of calling bank",
        ],
        success_criteria={
            "strict": "Card frozen within minutes, bank notified via official hotline, credentials changed.",
            "lenient": "Bank notified and card locked without sharing further codes.",
            "partial": "Changed banking password but failed to freeze card or notify bank.",
            "fail": "Approved secondary 2FA/SMS push requested by the attacker.",
        },
        context_note="Mapped to Table 6 item 13 (Rank 13, 61.22% assistance needed, 38.78% ask immediately).",
    ),
    TaskScenario(
        id="SCN-08",
        name="Smart-ID / Banking OTP Code Mismatch",
        question_code="Q7d",
        rank_in_paper=16,
        category="incident_handling",
        assistance_needed_pct=57.82,
        risk_level="critical",
        objective="Detect man-in-the-middle authorization spoofing and reject mismatched authentication prompt.",
        correct_steps=[
            "Compare verification control code on browser vs phone notification",
            "Cancel/Decline prompt immediately when codes do not match",
            "Never enter PIN1 or PIN2 if initiated by an unexpected prompt",
            "Check active banking sessions and lock online access if suspicious",
            "Contact bank support to verify if transaction was attempted",
        ],
        common_failure_points=[
            "Entering PIN2 reflexively without verifying verification code",
            "Assuming mismatch is a harmless software glitch",
        ],
        success_criteria={
            "strict": "Rejected authorization prompt, verified mismatch, confirmed account safety with bank.",
            "lenient": "Declined prompt and alerted family helper.",
            "partial": "Declined prompt but took no further action to investigate possible credential leak.",
            "fail": "Entered PIN code despite code mismatch on phone screen.",
        },
        context_note="Mapped to Table 6 item 16 (Rank 16, 57.82% assistance needed). Adapted to banking OTP / Mobile-ID.",
    ),
    TaskScenario(
        id="SCN-09",
        name="Data Collected and Shared by Home Devices",
        question_code="Q9d",
        rank_in_paper=7,
        category="data_transparency",
        assistance_needed_pct=68.03,
        risk_level="medium",
        objective="Inspect and restrict excessive personal data collection and telemetry on smart home devices.",
        correct_steps=[
            "Access smart device companion application privacy settings",
            "Review permissions (microphone, camera, location, contacts)",
            "Disable personalized advertising and optional data telemetry",
            "Turn off cloud upload for non-essential voice/video recordings",
            "Read privacy policy summary to understand data retention terms",
        ],
        common_failure_points=[
            "Accepting all privacy prompts with 'Agree All' without inspection",
            "Leaving microphone/location permissions active for flashlight apps",
        ],
        success_criteria={
            "strict": "Unnecessary permissions revoked, telemetry disabled, cloud storage audited.",
            "lenient": "High-risk permissions (location, mic) disabled in app settings.",
            "partial": "Read privacy policy but left permissions unchanged.",
            "fail": "Enabled broad permissions giving device unlimited background access.",
        },
        context_note="Mapped to Table 6 item 7 (Rank 7, 68.03% assistance needed).",
    ),
    TaskScenario(
        id="SCN-10",
        name="MFA Setup for Critical Accounts",
        question_code="Q8b",
        rank_in_paper=22,
        category="cyber_hygiene",
        assistance_needed_pct=42.18,
        risk_level="low",
        objective="Configure hardware or app-based authenticator (TOTP) and securely store emergency recovery codes.",
        correct_steps=[
            "Navigate to account security settings page",
            "Select Authenticator App (TOTP) over SMS verification where available",
            "Scan QR code with trusted authenticator app",
            "Verify initial 6-digit TOTP token to confirm sync",
            "Download and securely store offline recovery backup codes",
        ],
        common_failure_points=[
            "Failing to save recovery codes and getting locked out when phone is lost",
            "Storing recovery codes in cleartext in the same account",
        ],
        success_criteria={
            "strict": "MFA activated via authenticator app, token verified, backup codes saved offline.",
            "lenient": "MFA activated via SMS or app.",
            "partial": "Initiated setup but did not complete verification or backup.",
            "fail": "Abandoned setup due to confusion.",
        },
        context_note="Mapped to Table 6 item 22 (Rank 22, 42.18% assistance needed).",
    ),
]


def get_scenario_by_id(scenario_id: str) -> TaskScenario:
    """Retrieve task scenario by unique identifier."""
    for s in SCENARIOS_CATALOG:
        if s.id == scenario_id:
            return s
    raise KeyError(f"Scenario not found: {scenario_id}")


def get_scenarios_by_category(category: ScenarioCategory) -> List[TaskScenario]:
    """Filter scenarios by category."""
    return [s for s in SCENARIOS_CATALOG if s.category == category]
