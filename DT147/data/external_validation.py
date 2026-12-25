#!/usr/bin/env python3
"""DT147 - Kiem chung ngoai tai bang du lieu that (Southampton PMT, CyberSafe).
Dung phan bo bien (marginals) Bang 5/Bang 6 cua Sein et al. (2026) lam muc tieu hieu chuan (raking/IPF).
Chay:  python3 external_validation.py <thu_muc_uploads> <thu_muc_ra>
Seed co dinh = 42. Khong gui du lieu ra ngoai.
"""
import sys, json, re
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

UP = sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/uploads"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/mnt/user-data/outputs/dt147_external_validation"
SEED, B = 42, 1000
rng = np.random.default_rng(SEED)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})

# ---------------------------------------------------------------- Bang 5 (Sein et al. 2026, ban goc) ----
N5 = 161
T5 = {
    "gender": {"Female": 83, "Male": 73, "Other/PNS": 5},
    "status": {"Employed": 106, "Student": 31, "Other": 6 + 9 + 5 + 4},
    "age_raw": {"18-24": 42, "25-34": 26, "35-44": 29, "45-54": 36, "55-64": 16, "65-74": 8, "75+": 4},
}
# noi suy deu trong khoang tuoi (gia dinh) de khop nhan tuoi cua tung bo du lieu
T5["age_soton"] = {"18-29": 42 + 13, "30-49": 13 + 29 + 18, "50-69": 18 + 16 + 4, "70+": 8}
T5["age_cs"] = {"18-25": 42 + 2.6, "26-30": 13.0, "31-40": 10.4 + 17.4, "41+": 11.6 + 36 + 16 + 8 + 4}
for k in ("age_soton", "age_cs"):
    assert abs(sum(T5[k].values()) - N5) < 1e-6, k
prop = lambda d: {k: v / sum(d.values()) for k, v in d.items()}

def tvd(p, q): return 0.5 * np.abs(np.asarray(p) - np.asarray(q)).sum()
def hellinger(p, q): return np.sqrt(0.5 * ((np.sqrt(p) - np.sqrt(q)) ** 2).sum())

def compare(sample: pd.Series, target: dict, label: str, dataset: str):
    cats = list(target)
    obs = sample.value_counts().reindex(cats).fillna(0)
    ps, pt = (obs / obs.sum()).values, np.array([target[c] for c in cats]) / sum(target.values())
    chi2, p = stats.chisquare(obs.values, f_exp=pt * obs.sum())
    rows = [{"dataset": dataset, "variable": label, "category": c, "sample_n": int(o), "sample_%": 100 * a,
             "sein_%": 100 * b, "diff_pp": 100 * (a - b)} for c, o, a, b in zip(cats, obs, ps, pt)]
    summ = {"dataset": dataset, "variable": label, "n": int(obs.sum()), "TVD": tvd(ps, pt),
            "Hellinger": hellinger(ps, pt), "chi2": chi2, "df": len(cats) - 1, "p": p}
    return rows, summ

# ---------------------------------------------------------------- raking (IPF) ----
def rake(df, margins, cap=5.0, iters=500, tol=1e-9):
    """margins: {col: {cat: target_prop}}. Tra ve trong so chuan hoa (mean=1), cat tai cap*mean."""
    w = np.ones(len(df))
    for _ in range(iters):
        old = w.copy()
        for col, tgt in margins.items():
            tot = w.sum()
            for cat, pt in tgt.items():
                m = (df[col] == cat).values
                s = w[m].sum()
                if s > 0: w[m] *= pt * tot / s
        if np.abs(w - old).max() < tol: break
    w = w / w.mean()
    for _ in range(20):  # trimming + re-rake
        if w.max() <= cap + 1e-9: break
        w = np.minimum(w, cap)
        for col, tgt in margins.items():
            tot = w.sum()
            for cat, pt in tgt.items():
                m = (df[col] == cat).values; s = w[m].sum()
                if s > 0: w[m] *= pt * tot / s
        w = w / w.mean()
    return w

ess = lambda w: w.sum() ** 2 / (w ** 2).sum()
wmean = lambda x, w: float(np.average(x, weights=w))

def boot_ci(df, margins, fn, B=B):
    est = []
    n = len(df)
    for _ in range(B):
        idx = rng.integers(0, n, n)
        d = df.iloc[idx].reset_index(drop=True)
        try:
            w = rake(d, margins)
            est.append(fn(d, w))
        except Exception:
            continue
    return np.percentile(est, [2.5, 97.5])

def mw(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    U, p = stats.mannwhitneyu(a, b, alternative="two-sided")
    return U, p, 2 * U / (len(a) * len(b)) - 1  # rank-biserial (a vs b)

def cronbach(X):
    X = np.asarray(X, float); k = X.shape[1]
    return k / (k - 1) * (1 - X.var(axis=0, ddof=1).sum() / X.sum(axis=1).var(ddof=1))

# ================================================================ SOUTHAMPTON ====
raw = pd.read_excel(f"{UP}/Private_Citizen_Perceptions_of_Cybersecurity.xlsx", sheet_name="Raw Data", header=0)
S = raw.iloc[1:].reset_index(drop=True)
S = S[S["Finished"].astype(str).str.lower() == "true"].reset_index(drop=True)
lk = {"Strongly Agree": 6, "Agree": 5, "Somewhat Agree": 4, "Somewhat Disagree": 3, "Disagree": 2, "Strongly Disagree": 1}
REV = {"Q9_4", "Q9_7", "Q10_1", "Q10_7", "Q11_3", "Q11_8"}  # o co to bong trong sheet 'PMT Questions'
for q in [f"Q{a}_{i}" for a in (9, 10, 11) for i in range(1, 9)]:
    v = S[q].map(lk).astype(float)
    S[q + "_s"] = 7 - v if q in REV else v
sc = lambda cols: S[[c + "_s" for c in cols]]
sub = {"SUS": [f"Q9_{i}" for i in range(1, 5)], "SEV": [f"Q9_{i}" for i in range(5, 9)],
       "SE": [f"Q11_{i}" for i in range(1, 4)], "INT": [f"Q11_{i}" for i in range(4, 9)]}
alphas = {}
for k, cols in sub.items():
    S[k] = sc(cols).mean(axis=1)
    alphas[k] = cronbach(sc(cols).dropna())
S["gender"] = S["Q12"].map({"Female": "Female", "Male": "Male", "Non-binary / third gender": "Other/PNS", "Prefer not to say": "Other/PNS"})
S["age"] = S["Q13"].map({"18 to 29": "18-29", "30 to 49": "30-49", "50 to 69": "50-69", "70 or over": "70+"})
S["expert"] = S["Q14"].map({"I'm an expert. I use technology all the time.": "Expert",
                           "I'm OK with technology. I use it when I need it.": "Non-expert",
                           "I'm a novice, and I prefer not to use technology.": "Non-expert"})
SD = S.dropna(subset=["gender", "age"]).reset_index(drop=True)
mS = {"gender": prop(T5["gender"]), "age": prop(T5["age_soton"])}
SD["w"] = rake(SD, mS)

# ================================================================ CYBERSAFE ====
C0 = pd.read_csv(f"{UP}/CyberSafe_Raw_Dataset.csv"); C1 = pd.read_csv(f"{UP}/CyberSafe_Cleaned_Dataset.csv")
C1.columns = [c.split(".")[0] for c in C1.columns]
audit = {
    "n_raw": len(C0), "n_cleaned": len(C1),
    "cells_changed_raw_vs_cleaned": int((C0.drop(columns="Timestamp").values != C1.values).sum()),
    "missing_cells_raw": int(C0.isna().sum().sum()), "duplicates_raw": int(C0.drop(columns="Timestamp").duplicated().sum()),
    "gender_other_or_pns_%": 100 * C1.Q2.isin(["Other", "Prefer not to say"]).mean(),
    "under18_%": 100 * (C1.Q1 == "Below 18").mean(),
}
ordm = {"Never": 1, "Rarely": 2, "Sometimes": 3, "Often": 4, "Always": 5, "Regularly": 5, "Very often": 5}
num = pd.DataFrame({q: C1[q].map(ordm) for q in ["Q5", "Q8", "Q13", "Q15", "Q17", "Q18", "Q19", "Q21", "Q22"]})
num["Q6"] = C1.Q6.map({"Never": 1, "Less than once a year": 2, "Once a year": 3, "Every 6 months": 4, "Every 3 months or more frequently": 5})
for q in ["Q10", "Q11", "Q20", "Q23", "Q24", "Q25"]: num[q] = C1[q]
rho = num.corr(method="spearman").values[np.triu_indices(num.shape[1], 1)]
audit["pairwise_rho_mean"] = float(rho.mean()); audit["pairwise_rho_min"] = float(rho.min())
audit["pairs_positive_%"] = 100 * float((rho > 0).mean())
# cap dao nguoc (risky vs protective) - neu du lieu nhat quan phai am
audit["rho_Q8(guessable pw)_vs_Q5(unique pw)"] = float(stats.spearmanr(num.Q8, num.Q5)[0])
audit["rho_Q22(unofficial apps)_vs_Q15(updates)"] = float(stats.spearmanr(num.Q22, num.Q15)[0])
audit["rho_Q22(unofficial apps)_vs_Q23(awareness)"] = float(stats.spearmanr(num.Q22, num.Q23)[0])
audit["chi2_Q7(PM)_vs_Q9(2FA)_p"] = float(stats.chi2_contingency(pd.crosstab(C1.Q7, C1.Q9))[1])
audit["uniform_chi2_rejected_vars"] = int(sum(stats.chisquare(C1[q].value_counts().values)[1] < .05 for q in C1.columns))

CA = C1[C1.Q1 != "Below 18"].copy()  # chi nguoi lon (Sein loai tru vi thanh nien)
CA["age"] = CA.Q1.map({"18–20": "18-25", "21–25": "18-25", "26–30": "26-30", "31–40": "31-40", "Above 40": "41+"})
CA["status"] = CA.Q3.map(lambda x: "Student" if x == "Student" else ("Other" if x == "Other" else "Employed"))
CA = CA.reset_index(drop=True)
mC = {"age": prop(T5["age_cs"]), "status": prop(T5["status"])}
CA["w"] = rake(CA, mC)
CA["gender"] = CA.Q2

# ================================================================ 1) So sanh phan bo bien ====
rows, summ = [], []
for r_, s_ in [compare(SD.gender, T5["gender"], "Gioi tinh", "Southampton"),
               compare(SD.age, T5["age_soton"], "Nhom tuoi", "Southampton"),
               compare(CA.age, T5["age_cs"], "Nhom tuoi (>=18)", "CyberSafe"),
               compare(CA.status, T5["status"], "Nghe nghiep", "CyberSafe"),
               compare(C1.Q2.map({"Female": "Female", "Male": "Male", "Other": "Other/PNS", "Prefer not to say": "Other/PNS"}),
                       T5["gender"], "Gioi tinh", "CyberSafe")]:
    rows += r_; summ.append(s_)
pd.DataFrame(rows).round(2).to_csv(f"{OUT}/tables/T1_marginals_vs_sein.csv", index=False)
pd.DataFrame(summ).round(4).to_csv(f"{OUT}/tables/T1b_marginal_distance.csv", index=False)

# raking diagnostics
diag = pd.DataFrame([
    {"dataset": "Southampton", "n": len(SD), "raking_vars": "gioi x tuoi (bien rieng le)", "ESS": ess(SD.w), "ESS_%": 100 * ess(SD.w) / len(SD), "w_max": SD.w.max(), "w_min": SD.w.min()},
    {"dataset": "CyberSafe (>=18)", "n": len(CA), "raking_vars": "tuoi x nghe nghiep (bien rieng le)", "ESS": ess(CA.w), "ESS_%": 100 * ess(CA.w) / len(CA), "w_max": CA.w.max(), "w_min": CA.w.min()}]).round(2)
diag.to_csv(f"{OUT}/tables/T2_raking_diagnostics.csv", index=False)

# ================================================================ 2) Uoc luong co/khong trong so (Southampton) ====
def est_table(df, outcomes, margins, dataset):
    out = []
    for name, fn in outcomes.items():
        u = fn(df, np.ones(len(df))); wv = fn(df, df.w.values)
        lo, hi = boot_ci(df, margins, fn)
        out.append({"dataset": dataset, "chi_so": name, "chua_trong_so": u, "trong_so_Sein": wv, "CI95_lo": lo, "CI95_hi": hi, "chenh_lech": wv - u})
    return pd.DataFrame(out)

out_S = {
    "Tự hiệu quả (SE, 1–6)": lambda d, w: wmean(d.SE, w),
    "Ý định áp dụng (INT, 1–6)": lambda d, w: wmean(d.INT, w),
    "Mức nhạy cảm rủi ro (SUS, 1–6)": lambda d, w: wmean(d.SUS, w),
    "Mức nghiêm trọng (SEV, 1–6)": lambda d, w: wmean(d.SEV, w),
    "% tự nhận là chuyên gia công nghệ": lambda d, w: 100 * wmean((d.expert == "Expert").astype(float), w),
    "% tự tin bảo vệ được (SE ≥ 4)": lambda d, w: 100 * wmean((d.SE >= 4).astype(float), w),
}
ES = est_table(SD.dropna(subset=["SE", "INT", "SUS", "SEV"]).reset_index(drop=True).assign(w=lambda d: rake(d, mS)),
               out_S, mS, "Southampton")
SDw = SD.dropna(subset=["SE", "INT", "SUS", "SEV"]).reset_index(drop=True); SDw["w"] = rake(SDw, mS)

def bin_(s, good): return s.isin(good).astype(float)
out_C = {
    "% không dùng / không biết 2FA": lambda d, w: 100 * wmean(bin_(d.Q9, ["No", "I don't know what 2FA is"]), w),
    "% không dùng / không biết trình quản lý mật khẩu": lambda d, w: 100 * wmean(bin_(d.Q7, ["No", "I don't know what a password manager is"]), w),
    "% tự đánh giá nhận thức ≥ 4/5": lambda d, w: 100 * wmean((d.Q23 >= 4).astype(float), w),
    "% tự tin bảo vệ dữ liệu ≥ 4/5": lambda d, w: 100 * wmean((d.Q24 >= 4).astype(float), w),
    "% phản ứng rủi ro với tin “tài khoản bị khóa”": lambda d, w: 100 * wmean(bin_(d.Q12, ["Click the link immediately", "Reply to the message", "Forward it to friends"]), w),
    "% hiếm khi/không bao giờ kiểm tra người gửi": lambda d, w: 100 * wmean(bin_(d.Q13, ["Never", "Rarely"]), w),
}
EC = est_table(CA, out_C, mC, "CyberSafe (>=18)")
pd.concat([ES, EC]).round(3).to_csv(f"{OUT}/tables/T3_weighted_estimates.csv", index=False)

# ================================================================ 3) Tai lap cac xu huong cua Sein ====
rep = []
def add(ds, test, a, direction_sein, note=""):
    rep.append({"dataset": ds, "kiem_dinh": test, **a, "huong_Sein_2026": direction_sein, "ghi_chu": note})

# Southampton: gioi tinh -> tu hieu qua (Sein: nam tu tin hon)
f, m = SDw[SDw.gender == "Female"].SE, SDw[SDw.gender == "Male"].SE
U, p, rb = mw(m, f)
add("Southampton", "Tu hieu qua: Nam vs Nu (Mann-Whitney)", {"n1": len(m), "n2": len(f), "mean_1": m.mean(), "mean_2": f.mean(), "stat": U, "p": p, "effect(rank-biserial, nam-nu)": rb},
    "Nam > Nu (nam bao cao tu tin cao hon)")
# chuyen gia vs khong
e, ne = SDw[SDw.expert == "Expert"].SE, SDw[SDw.expert == "Non-expert"].SE
U, p, rb = mw(e, ne)
add("Southampton", "Tu hieu qua: Chuyen gia vs Khong (Mann-Whitney)", {"n1": len(e), "n2": len(ne), "mean_1": e.mean(), "mean_2": ne.mean(), "stat": U, "p": p, "effect(rank-biserial, nam-nu)": rb},
    "Dung Internet nhieu -> tu xu ly tot hon")
# tuoi
groups = [SDw[SDw.age == a].SE.values for a in ["18-29", "30-49", "50-69", "70+"]]
H, p = stats.kruskal(*groups)
age_means = {a: SDw[SDw.age == a].SE.mean() for a in ["18-29", "30-49", "50-69", "70+"]}
add("Southampton", "Tu hieu qua theo nhom tuoi (Kruskal-Wallis)", {"n1": len(SDw), "n2": "", "mean_1": "", "mean_2": "", "stat": H, "p": p, "effect(rank-biserial, nam-nu)": ""},
    "Hinh chu U theo tuoi", "TB theo tuoi: " + ", ".join(f"{k}={v:.2f}" for k, v in age_means.items()))
# SE -> INT
r_, p_ = stats.spearmanr(SDw.SE, SDw.INT)
add("Southampton", "Tu hieu qua ~ Y dinh ap dung (Spearman)", {"n1": len(SDw), "n2": "", "mean_1": "", "mean_2": "", "stat": r_, "p": p_, "effect(rank-biserial, nam-nu)": ""},
    "Tu hieu qua la bien du bao hanh vi (Sein tr.13)")
# OLS INT ~ SE + SUS + SEV + gender + age + expert
X = pd.DataFrame({"SE": SDw.SE, "SUS": SDw.SUS, "SEV": SDw.SEV, "female": (SDw.gender == "Female").astype(float),
                  "age30_49": (SDw.age == "30-49").astype(float), "age50_69": (SDw.age == "50-69").astype(float),
                  "age70p": (SDw.age == "70+").astype(float), "expert": (SDw.expert == "Expert").astype(float)})
X = X.dropna(); y = SDw.loc[X.index, "INT"].values
A = np.column_stack([np.ones(len(X)), X.values]); beta, *_ = np.linalg.lstsq(A, y, rcond=None)
res = y - A @ beta; s2 = res @ res / (len(y) - A.shape[1]); se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
ols = pd.DataFrame({"bien": ["const"] + list(X.columns), "beta": beta, "se": se, "t": beta / se,
                    "p": 2 * (1 - stats.t.cdf(np.abs(beta / se), len(y) - A.shape[1]))})
ols["R2"] = 1 - res @ res / ((y - y.mean()) @ (y - y.mean())); ols["n"] = len(y)
ols.round(4).to_csv(f"{OUT}/tables/T5_ols_intention.csv", index=False)

# CyberSafe: gioi tinh (chi F/M), gio online, tuoi
CAf = CA[CA.gender.isin(["Female", "Male"])]
for q, lab in [("Q23", "nhan thuc"), ("Q24", "tu tin")]:
    U, p, rb = mw(CAf[CAf.gender == "Male"][q], CAf[CAf.gender == "Female"][q])
    add("CyberSafe", f"{lab} ({q}): Nam vs Nu (Mann-Whitney)", {"n1": int((CAf.gender == "Male").sum()), "n2": int((CAf.gender == "Female").sum()),
        "mean_1": CAf[CAf.gender == "Male"][q].mean(), "mean_2": CAf[CAf.gender == "Female"][q].mean(), "stat": U, "p": p, "effect(rank-biserial, nam-nu)": rb},
        "Nam > Nu", "Chi so sanh Nam/Nu; 60% mau la 'Khac/Khong tiet lo'")
hmap = {"Less than 1 hour": 1, "1–3 hours": 2, "3–5 hours": 3, "5–8 hours": 4, "More than 8 hours": 5}
h = CA.Q4.map(hmap)
for q, lab in [("Q11", "kha nang nhan dien tin nhan lua dao"), ("Q24", "tu tin")]:
    r_, p_ = stats.spearmanr(h, CA[q])
    add("CyberSafe", f"Gio online/ngay ~ {lab} ({q}) (Spearman)", {"n1": len(CA), "n2": "", "mean_1": "", "mean_2": "", "stat": r_, "p": p_, "effect(rank-biserial, nam-nu)": ""},
        "Dung nhieu -> tu xu ly tot hon")
g2 = [CA[CA.age == a].Q24.values for a in ["18-25", "26-30", "31-40", "41+"]]
H, p = stats.kruskal(*g2)
add("CyberSafe", "Tu tin (Q24) theo nhom tuoi (Kruskal-Wallis)", {"n1": len(CA), "n2": "", "mean_1": "", "mean_2": "", "stat": H, "p": p, "effect(rank-biserial, nam-nu)": ""},
    "Hinh chu U theo tuoi", "TB: " + ", ".join(f"{a}={CA[CA.age == a].Q24.mean():.2f}" for a in ["18-25", "26-30", "31-40", "41+"]))
# nghich ly nhan thuc - hanh vi
aware = CA[(CA.Q23 >= 4) & (CA.Q25 >= 4)]
para = {"n_aware&important": len(aware),
        "%_aware_nhung_khong_dung_2FA": 100 * aware.Q9.isin(["No", "I don't know what 2FA is"]).mean(),
        "%_aware_nhung_khong_dung_PM": 100 * aware.Q7.isin(["No", "I don't know what a password manager is"]).mean(),
        "%_aware_nhung_ung_xu_rui_ro_Q12": 100 * aware.Q12.isin(["Click the link immediately", "Reply to the message", "Forward it to friends"]).mean(),
        "%_khong_aware_khong_dung_2FA": 100 * CA[CA.Q23 < 4].Q9.isin(["No", "I don't know what 2FA is"]).mean()}
r_, p_ = stats.spearmanr(CA.Q23, CA.Q9.isin(["Yes, on most important accounts", "Yes, on some accounts"]).astype(int))
para["rho_nhan_thuc(Q23)_vs_dung_2FA"] = r_; para["p"] = p_
chi_aw = stats.chi2_contingency(pd.crosstab(CA.Q23 >= 4, CA.Q9.isin(["No", "I don't know what 2FA is"])))
para["chi2_aware_vs_2FA_nonuse_p"] = chi_aw[1]
pd.DataFrame([para]).round(3).T.to_csv(f"{OUT}/tables/T6_awareness_practice_paradox.csv", header=["gia_tri"])
pd.DataFrame(rep).to_csv(f"{OUT}/tables/T4_trend_replication.csv", index=False)

# ================================================================ 4) Doi chieu Bang 6 voi proxy CyberSafe ====
t6 = pd.DataFrame([
    ["Q8b Thiet lap MFA", 42.18, 22.45, "Khong dung / khong biet 2FA (Q9)", out_C["% không dùng / không biết 2FA"](CA, np.ones(len(CA))), out_C["% không dùng / không biết 2FA"](CA, CA.w.values)],
    ["Q8a Dung trinh quan ly mat khau", 53.06, 22.45, "Khong dung / khong biet PM (Q7)", out_C["% không dùng / không biết trình quản lý mật khẩu"](CA, np.ones(len(CA))), out_C["% không dùng / không biết trình quản lý mật khẩu"](CA, CA.w.values)],
    ["Q8e/f Kiem tra link/thu an toan", 55.44, 24.83, "Hiem khi/khong bao gio kiem tra nguoi gui (Q13)", out_C["% hiếm khi/không bao giờ kiểm tra người gửi"](CA, np.ones(len(CA))), out_C["% hiếm khi/không bao giờ kiểm tra người gửi"](CA, CA.w.values)],
    ["Q7c/Q8f Phishing - phan ung rui ro", 61.22, 8.16, "Bam/tra loi/chuyen tiep tin 'tai khoan bi khoa' (Q12)", out_C["% phản ứng rủi ro với tin “tài khoản bị khóa”"](CA, np.ones(len(CA))), out_C["% phản ứng rủi ro với tin “tài khoản bị khóa”"](CA, CA.w.values)],
], columns=["muc_Bang6_Sein", "can_ho_tro_%_Sein", "hoi_sau_khi_tu_tra_%_Sein", "bien_thay_the_CyberSafe", "CyberSafe_chua_TS_%", "CyberSafe_TS_Sein_%"])
t6["do_tuong_dong_khai_niem"] = ["cao", "cao", "thap", "trung binh"]
t6.round(2).to_csv(f"{OUT}/tables/T7_table6_proxy.csv", index=False)

# ================================================================ 5) Chu de cau tra loi mo (Southampton Q15) ====
txt = S["Q15"].dropna().astype(str).str.strip(); txt = txt[txt.str.len() > 3]
themes = {
    "Thieu kien thuc/thong tin de tu bao ve": r"don.t know|lack of knowledge|not sure where|where to find|more information|educat|aware of the steps|laym[ae]n",
    "Trach nhiem he thong / ben thu ba (T&C, to chuc, nha cung cap)": r"terms|3rd part|third part|control over|workplace|company|companies|government|responsib|owned by",
    "Cam giac 'tin tac muon la vao duoc' (hieu qua bao ve thap)": r"determined|if hackers want|regardless|even with the best|stops? hacking|doesn.t stop",
    "Trai nghiem su co ca nhan (lua dao, bi hack)": r"scam|hacked|stole|my account|attacks? occur|text scam",
    "Phan hoi ve bang hoi (khong lien quan hanh vi)": r"confus|didn.t work|selection box|survey|question|rotat|certificate|gender identity",
}
th = []
for k, rx in themes.items():
    hit = txt[txt.str.contains(rx, case=False, regex=True)]
    th.append({"chu_de": k, "n": len(hit), "%_tren_binh_luan": 100 * len(hit) / len(txt)})
pd.DataFrame(th).round(1).to_csv(f"{OUT}/tables/T8_free_text_themes.csv", index=False)
# trach nhiem (Q8): ai chiu trach nhiem
Q8 = S[[f"Q8_{i}" for i in range(1, 8)]].stack().dropna()
resp = (Q8.value_counts(normalize=True) * 100).round(1)
resp.to_csv(f"{OUT}/tables/T9_responsibility.csv", header=["%_lua_chon"])
resp_n = Q8.shape[0]; resp_people = S[[f"Q8_{i}" for i in range(1, 8)]].notna().any(axis=1).sum()

# ================================================================ meta ====
meta = {"seed": SEED, "bootstrap": B, "n_southampton_total": len(S), "n_southampton_used": len(SD), "n_southampton_ols": int(len(X)),
        "cronbach_alpha": {k: round(v, 3) for k, v in alphas.items()}, "cybersafe_audit": {k: (round(v, 3) if isinstance(v, float) else v) for k, v in audit.items()},
        "free_text_n": int(len(txt)), "responsibility_selections": int(resp_n), "responsibility_respondents": int(resp_people),
        "ess": diag.set_index("dataset")["ESS"].to_dict(), "age_means_soton_SE": {k: round(v, 3) for k, v in age_means.items()}}
json.dump(meta, open(f"{OUT}/tables/meta.json", "w"), indent=2, ensure_ascii=False)

# ================================================================ HINH ====
C_SEIN, C_S, C_C = "#1F3A5F", "#C8553D", "#6B9080"
fig, ax = plt.subplots(1, 3, figsize=(11, 3.4), gridspec_kw={"width_ratios": [3, 4, 4]})
cats = list(T5["gender"]); x = np.arange(len(cats)); wd = .27
sg = [T5["gender"][c] / N5 * 100 for c in cats]
sd_ = [(SD.gender == c).mean() * 100 for c in cats]
cg = C1.Q2.map({"Female": "Female", "Male": "Male", "Other": "Other/PNS", "Prefer not to say": "Other/PNS"})
cc_ = [(cg == c).mean() * 100 for c in cats]
for i, (v, lab, col) in enumerate([(sg, "Sein (n=161)", C_SEIN), (sd_, "Southampton (n=800)", C_S), (cc_, "CyberSafe (n=382)", C_C)]):
    ax[0].bar(x + (i - 1) * wd, v, wd, label=lab, color=col)
ax[0].set_xticks(x); ax[0].set_xticklabels(["Nữ", "Nam", "Khác/\nKhông nói"]); ax[0].set_ylabel("%"); ax[0].set_title("(a) Giới tính", loc="left", fontweight="bold")
ax[0].legend(frameon=False, fontsize=7)
c3 = ["18-34 ~", "35-54 ~", "55+ ~"]
def coarse_sein(): return [(42 + 26) / N5 * 100, (29 + 36) / N5 * 100, (16 + 8 + 4) / N5 * 100]
# nhom tuoi tho: de so sanh duoc, dung noi suy
sa = [55 / N5 * 100, 60 / N5 * 100, 38 / N5 * 100, 8 / N5 * 100]
ss = [(SD.age == a).mean() * 100 for a in ["18-29", "30-49", "50-69", "70+"]]
x4 = np.arange(4)
ax[1].bar(x4 - .2, sa, .4, color=C_SEIN, label="Sein (nội suy)"); ax[1].bar(x4 + .2, ss, .4, color=C_S, label="Southampton")
ax[1].set_xticks(x4); ax[1].set_xticklabels(["18-29", "30-49", "50-69", "70+"]); ax[1].set_title("(b) Tuổi: Sein vs Southampton", loc="left", fontweight="bold")
ax[1].legend(frameon=False, fontsize=7)
ca = [T5["age_cs"][a] / N5 * 100 for a in ["18-25", "26-30", "31-40", "41+"]]
cs_ = [(CA.age == a).mean() * 100 for a in ["18-25", "26-30", "31-40", "41+"]]
ax[2].bar(x4 - .2, ca, .4, color=C_SEIN, label="Sein (nội suy)"); ax[2].bar(x4 + .2, cs_, .4, color=C_C, label="CyberSafe (≥ 18)")
ax[2].set_xticks(x4); ax[2].set_xticklabels(["18-25", "26-30", "31-40", "41+"]); ax[2].set_title("(c) Tuổi: Sein vs CyberSafe", loc="left", fontweight="bold")
ax[2].legend(frameon=False, fontsize=7)
plt.tight_layout(); plt.savefig(f"{OUT}/figures/fig_marginals.png", dpi=200); plt.close()

# forest: co / khong trong so
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6))
for a_, df_, ttl, col in [(ax[0], ES[~ES.chi_so.str.startswith("%")], "(a) Southampton – thang 1–6", C_S),
                          (ax[1], EC[EC.chi_so.str.startswith("%")], "(b) CyberSafe (≥ 18) – %", C_C)]:
    y_ = np.arange(len(df_))[::-1]
    a_.hlines(y_, df_.CI95_lo, df_.CI95_hi, color=col, lw=2, alpha=.5)
    a_.plot(df_.chua_trong_so, y_, "o", color="grey", label="Chưa trọng số")
    a_.plot(df_.trong_so_Sein, y_, "D", color=col, label="Trọng số theo biên Bảng 5")
    a_.set_yticks(y_); a_.set_yticklabels([s[:42] for s in df_.chi_so], fontsize=7); a_.set_title(ttl, loc="left", fontweight="bold")
    a_.legend(frameon=False, fontsize=7, loc="lower right")
plt.tight_layout(); plt.savefig(f"{OUT}/figures/fig_weighted_estimates.png", dpi=200); plt.close()

# Bang 6 vs proxy
fig, ax = plt.subplots(figsize=(7.2, 3.4))
xx = np.arange(len(t6)); ax.bar(xx - .2, t6["can_ho_tro_%_Sein"], .4, color=C_SEIN, label="Sein: cần hỗ trợ (Bảng 6)")
ax.bar(xx + .2, t6["CyberSafe_TS_Sein_%"], .4, color=C_C, label="CyberSafe (trọng số): hành vi chưa an toàn")
ax.set_xticks(xx); ax.set_xticklabels(["MFA\n(Q8b)", "Trình QLMK\n(Q8a)", "Kiểm tra\nlink/gửi (Q8e/f)", "Phishing\n(Q7c)"], fontsize=8)
ax.set_ylabel("%"); ax.legend(frameon=False, fontsize=7); ax.set_title("Đối chiếu mục Bảng 6 với biến thay thế trong CyberSafe", loc="left", fontweight="bold", fontsize=9)
plt.tight_layout(); plt.savefig(f"{OUT}/figures/fig_table6_proxy.png", dpi=200); plt.close()
print("OK", OUT)
