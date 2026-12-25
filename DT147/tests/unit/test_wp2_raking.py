"""Unit and property-based tests for WP2: IPF raking calibration."""

import numpy as np
import pandas as pd
from hypothesis import given, settings
from hypothesis import strategies as st

from dt147.calibration import calibrate_cybersafe, calibrate_southampton, compute_kish_ess, ipf_rake
from dt147.external import load_cybersafe, load_southampton


class TestWP2Raking:
    """Verify IPF raking golden values and mathematical properties."""

    def test_southampton_raking_golden_values(self):
        df_s = load_southampton()
        # Nominal variant: cap=5.0
        df_cap5, diag_cap5 = calibrate_southampton(df_s, weight_cap=5.0)
        w5 = df_cap5["rake_weight"].values
        assert np.all(w5 > 0)
        assert abs(np.average(df_cap5["SE"], weights=w5) - 4.01) <= 0.02
        assert abs(np.average(df_cap5["INT"], weights=w5) - 5.32) <= 0.02
        is_exp = df_cap5["Q14"].astype(str).str.contains("expert", case=False).astype(float)
        assert 36.1 <= np.average(is_exp, weights=w5) * 100.0 <= 42.2

        # Sensitivity variant: cap=None (uncapped)
        df_uncap, diag_uncap = calibrate_southampton(df_s, weight_cap=None)
        wu = df_uncap["rake_weight"].values
        assert diag_uncap["max_marginal_error"] < 0.005
        assert abs(np.average(df_uncap["SE"], weights=wu) - 4.01) <= 0.02
        assert abs(np.average(df_uncap["INT"], weights=wu) - 5.32) <= 0.02

    def test_cybersafe_raking_runs_and_positive_weights(self):
        df_c, _ = load_cybersafe()
        df_cal, diag = calibrate_cybersafe(df_c, weight_cap=5.0)
        w = df_cal["rake_weight"].values
        assert np.all(w > 0)
        assert diag["ess"] <= len(df_c)
        assert diag["ess"] > 0

    @settings(max_examples=20)
    @given(
        n=st.integers(min_value=30, max_value=100),
        p_a=st.floats(min_value=0.2, max_value=0.8),
    )
    def test_ipf_property_marginals_and_ess(self, n, p_a):
        rng = np.random.default_rng(42)
        df = pd.DataFrame({
            "g": rng.choice(["A", "B"], size=n, p=[0.5, 0.5]),
            "age": rng.choice(["Y", "O"], size=n, p=[0.5, 0.5]),
        })
        # Ensure both categories exist in both columns
        df.loc[0, "g"], df.loc[1, "g"] = "A", "B"
        df.loc[0, "age"], df.loc[1, "age"] = "Y", "O"
        targets = {
            "g": {"A": p_a, "B": 1.0 - p_a},
            "age": {"Y": 0.4, "O": 0.6},
        }
        w, diag = ipf_rake(df, targets, weight_cap=None, max_iter=300, tol=1e-9)
        assert np.all(w > 0)
        assert diag["max_marginal_error"] < 0.005
        assert compute_kish_ess(w) <= n + 1e-9
