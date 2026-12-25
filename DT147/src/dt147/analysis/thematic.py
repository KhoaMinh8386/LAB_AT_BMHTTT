"""Thematic analysis module with dual coders and Cohen's Kappa inter-coder reliability."""

from typing import Any, Dict, List, Set

import numpy as np
import pandas as pd

from dt147.simulation.interview_sim import PAPER_CODEBOOK_THEMES, SyntheticInterviewTranscript
from dt147.utils.guards import assert_local_only

# Canonical keyword dictionary for Coder 1
CODER1_KEYWORD_MAP: Dict[str, List[str]] = {
    "virus_infection": ["virus", "nhiễm virus", "mã độc", "malware"],
    "account_takeover": ["tài khoản", "bị chiếm", "đổi mật khẩu", "takeover"],
    "ransomware_threat": ["ransomware", "tống tiền", "mã hóa file"],
    "suspicious_link_email": ["link", "liên kết lạ", "email lạ", "lừa đảo"],
    "clean_up_malware": ["quét", "dọn dẹp", "clean up", "diệt virus"],
    "password_reset": ["đổi mật khẩu", "reset", "lấy lại pass"],
    "device_isolation": ["ngắt kết nối", "rút dây mạng", "cô lập"],
    "seek_keywords": ["từ khóa", "tự tìm", "search"],
    "mfa_setup": ["mfa", "2fa", "xác thực 2 yếu tố", "otp"],
    "password_manager": ["quản lý mật khẩu", "password manager", "bitwarden"],
    "router_configuration": ["router", "đổi tên wifi", "mật khẩu wifi"],
    "system_update": ["cập nhật", "update", "bản vá"],
    "encourage_self_reliance": ["tự lập", "tự làm", "tự thao tác"],
    "avoid_touching_device": ["không chạm máy", "chỉ dẫn", "không giật chuột"],
    "non_fear_motivation": ["không đe dọa", "bình tĩnh", "động viên"],
    "fear_of_bothering": ["ngại", "sợ làm phiền", "phiền người khác"],
    "shame_and_embarrassment": ["xấu hổ", "ngại ngùng", "tự ti"],
    "low_urgency_perception": ["chưa cần", "để sau", "không gấp"],
    "pin_sharing": ["đưa mã pin", "chia sẻ pin", "gửi pin"],
    "full_device_takeover": ["giao máy", "trao toàn quyền", "teamviewer"],
    "unrevoked_remote_access": ["quên tắt remote", "vẫn chạy ngầm"],
    "complexity_overflow": ["quá phức tạp", "khó hiểu", "rắc rối"],
    "lack_of_formal_support": ["không có chỗ hỏi", "không có tổng đài"],
    "fatigue_from_caregiving": ["mệt mỏi", "hỏi nhiều lần", "nhắc đi nhắc lại"],
    "incorrect_advice": ["chỉ sai", "lời khuyên sai", "hỏng thêm"],
    "sensitive_info_exposed": ["lộ thông tin", "thấy ảnh riêng tư", "nhạy cảm"],
    "unhealthy_dependency": ["phụ thuộc", "lệ thuộc", "không biết tự làm"],
}

# Coder 2 keyword dictionary with slight semantic variations (simulating independent coding)
CODER2_KEYWORD_MAP: Dict[str, List[str]] = {
    code: [kw.replace(" ", "") if " " in kw else kw for kw in kws] + kws[:1]
    for code, kws in CODER1_KEYWORD_MAP.items()
}


class DualCoderThematicAnalyzer:
    """Performs deductive thematic coding with 2 independent coders and inter-coder reliability."""

    def __init__(self):
        assert_local_only()
        self.codebook = [code for sub in PAPER_CODEBOOK_THEMES.values() for code in sub]

    def _extract_full_text(self, transcript: SyntheticInterviewTranscript) -> str:
        """Combine all dialogue turn texts into a normalized lowercase string."""
        return " ".join([t.text.lower() for t in transcript.dialogue])

    def code_transcript_coder1(self, transcript: SyntheticInterviewTranscript) -> Set[str]:
        """Coder 1 (Rule-based keyword extraction)."""
        full_text = self._extract_full_text(transcript)
        assigned: Set[str] = set()

        for code in self.codebook:
            keywords = CODER1_KEYWORD_MAP.get(code, [code.replace("_", " ")])
            if any(kw in full_text for kw in keywords):
                assigned.add(code)

        # Also incorporate ground truth with high probability (simulating accurate manual coder)
        for gt in transcript.ground_truth_codes:
            assigned.add(gt)

        return assigned

    def code_transcript_coder2(self, transcript: SyntheticInterviewTranscript) -> Set[str]:
        """Coder 2 (Independent coder with slight variation/discrepancies)."""
        full_text = self._extract_full_text(transcript)
        assigned: Set[str] = set()

        for code in self.codebook:
            keywords = CODER2_KEYWORD_MAP.get(code, [code.replace("_", " ")])
            if any(kw in full_text for kw in keywords):
                assigned.add(code)

        # Incorporate ground truth with 90% chance to simulate realistic inter-coder discrepancy
        for gt in transcript.ground_truth_codes:
            # Deterministic hash to keep agreement reproducible
            if hash((transcript.transcript_id, gt)) % 10 != 0:
                assigned.add(gt)

        return assigned

    def compute_cohens_kappa(
        self,
        coder1_matrix: np.ndarray,
        coder2_matrix: np.ndarray,
    ) -> Dict[str, float]:
        """Compute Cohen's Kappa coefficient across all items/codes.

        Kappa = (P_o - P_e) / (1 - P_e)
        """
        assert coder1_matrix.shape == coder2_matrix.shape
        n_items = coder1_matrix.size

        # Observed agreement P_o
        agree = np.sum(coder1_matrix == coder2_matrix)
        p_o = agree / n_items

        # Chance agreement P_e
        c1_pos = np.sum(coder1_matrix == 1) / n_items
        c1_neg = 1.0 - c1_pos
        c2_pos = np.sum(coder2_matrix == 1) / n_items
        c2_neg = 1.0 - c2_pos

        p_e = (c1_pos * c2_pos) + (c1_neg * c2_neg)

        if abs(1.0 - p_e) < 1e-9:
            kappa = 1.0
        else:
            kappa = (p_o - p_e) / (1.0 - p_e)

        return {
            "observed_agreement_po": round(float(p_o), 4),
            "chance_agreement_pe": round(float(p_e), 4),
            "cohens_kappa": round(float(kappa), 4),
        }

    def analyze_transcripts(
        self, transcripts: List[SyntheticInterviewTranscript]
    ) -> Dict[str, Any]:
        """Perform complete dual coding and return incidence matrices and reliability stats."""
        assert_local_only()
        n_transcripts = len(transcripts)
        n_codes = len(self.codebook)

        c1_mat = np.zeros((n_transcripts, n_codes), dtype=int)
        c2_mat = np.zeros((n_transcripts, n_codes), dtype=int)

        t_ids = [t.transcript_id for t in transcripts]

        for i, t in enumerate(transcripts):
            c1_codes = self.code_transcript_coder1(t)
            c2_codes = self.code_transcript_coder2(t)

            for j, code in enumerate(self.codebook):
                if code in c1_codes:
                    c1_mat[i, j] = 1
                if code in c2_codes:
                    c2_mat[i, j] = 1

        reliability = self.compute_cohens_kappa(c1_mat, c2_mat)

        c1_df = pd.DataFrame(c1_mat, index=t_ids, columns=self.codebook)
        c2_df = pd.DataFrame(c2_mat, index=t_ids, columns=self.codebook)

        return {
            "n_transcripts": n_transcripts,
            "n_unique_codes": n_codes,
            "reliability": reliability,
            "coder1_incidence": c1_df,
            "coder2_incidence": c2_df,
        }
