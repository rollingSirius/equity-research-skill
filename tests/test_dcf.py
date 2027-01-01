import contextlib
import importlib.util
import io
import os
import re
import sys
import unittest


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
SPEC = importlib.util.spec_from_file_location("dcf", os.path.join(ROOT, "scripts", "dcf.py"))
DCF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DCF)


def output_of(func, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        func(*args)
    return buf.getvalue()


def moat_figures(text):
    """Return (single-period ratio, [trend ratios]) as printed."""
    single = re.search(r"EPV/净资产 = (-?[\d.]+)x", text).group(1)
    trend = re.findall(r"^    \S+: (-?[\d.]+)x", text, re.M)
    return single, trend


class MoatRatioTests(unittest.TestCase):
    # NOPAT 10 / 10% = EV 100
    def config(self, **overrides):
        cfg = {"normalized_earnings": 10.0, "coc": 0.10, "shares": 1.0, "asset_value": 40.0,
               "asset_series": [["now", 10.0, 40.0]]}
        cfg.update(overrides)
        return cfg

    def test_net_debt_is_subtracted_in_both_figures(self):
        text = output_of(DCF.run_epv, self.config(net_debt=20.0))
        self.assertEqual(("2.00", ["2.00"]), moat_figures(text))

    def test_net_cash_and_excess_cash_are_added_in_both_figures(self):
        text = output_of(DCF.run_epv, self.config(net_debt=-20.0, excess_cash=8.0))
        self.assertEqual(("3.20", ["3.20"]), moat_figures(text))

    def test_net_income_basis_ignores_net_debt_in_both_figures(self):
        text = output_of(DCF.run_epv, self.config(earnings_basis="NI", net_debt=20.0))
        self.assertEqual(("2.50", ["2.50"]), moat_figures(text))
        self.assertNotIn("*", text)

    def test_each_year_uses_its_own_net_debt_and_excess_cash(self):
        series = [["FY-1", 10.0, 40.0, 60.0, 4.0], ["now", 10.0, 40.0, 20.0, 0.0]]
        rows = DCF.asset_series_ratios(series, 0.10, net_debt=20.0)
        self.assertEqual(["FY-1", "now"], [r[0] for r in rows])
        self.assertAlmostEqual(1.1, rows[0][1])
        self.assertAlmostEqual(2.0, rows[1][1])
        self.assertEqual([False, False], [r[2] for r in rows])

    def test_explicit_zero_net_debt_is_not_treated_as_missing(self):
        _, ratio, assumed = DCF.asset_series_ratios([["FY-1", 10.0, 40.0, 0]], 0.10, net_debt=20.0)[0]
        self.assertAlmostEqual(2.5, ratio)
        self.assertFalse(assumed)

    def test_missing_net_debt_falls_back_to_current_value_and_is_flagged(self):
        for row in (["FY-1", 10.0, 40.0], ["FY-1", 10.0, 40.0, None]):
            _, ratio, assumed = DCF.asset_series_ratios([row], 0.10, net_debt=20.0)[0]
            self.assertAlmostEqual(2.0, ratio)
            self.assertTrue(assumed)
        self.assertIn("沿用当期值", output_of(DCF.run_epv, self.config(net_debt=20.0)))

    def test_debt_free_company_is_unchanged_and_not_flagged(self):
        text = output_of(DCF.run_epv, self.config())
        self.assertEqual(("2.50", ["2.50"]), moat_figures(text))
        self.assertNotIn("沿用当期值", text)

    def test_malformed_row_is_a_config_error(self):
        for row in (["now", 10.0], ["now", 10.0, 40.0, 0, 0, 0]):
            with self.assertRaises(ValueError):
                DCF.asset_series_ratios([row], 0.10)

    def test_demo_shows_one_figure_for_the_latest_period(self):
        single, trend = moat_figures(output_of(DCF.run, DCF.DEMO))
        self.assertEqual("2.06", single)
        self.assertEqual(3, len(trend))
        self.assertEqual(single, trend[-1])


class CoreValuationTests(unittest.TestCase):
    def test_dcf_value_matches_growing_perpetuity(self):
        # FCF 10 then 2% growth at 12% => EV = 10 / (12% - 2%) = 100
        r = DCF.dcf_value({"fcf": [10.0]}, 0.12, 0.02, 2.0, 20.0)
        self.assertAlmostEqual(100.0, r["ev"])
        self.assertAlmostEqual(40.0, r["per_share"])

    def test_reverse_dcf_inverts_the_perpetuity(self):
        # EV 100 = 80 market cap + 20 net debt; interim 10 is worth 10/1.12
        r = DCF.reverse_dcf(40.0, 2.0, 20.0, 0.12, 0.02, [10.0], [0.5], 10.0)
        self.assertAlmostEqual(10.2, r["fcf_required"])
        self.assertAlmostEqual(20.4, r["rows"][0]["revenue_required"])

    def test_wacc_must_exceed_growth(self):
        with self.assertRaises(ValueError):
            DCF.dcf_value({"fcf": [10.0]}, 0.03, 0.03, 1.0, 0.0)

    def test_franchise_value_subtracts_net_debt(self):
        # 10 * (1 - 5%/20%) / (10% - 5%) = 150
        r = DCF.franchise_growth_value(10.0, 0.10, 0.05, 0.20, net_debt=20.0)
        self.assertAlmostEqual(130.0, r["equity"])

    def test_calibration_boundaries(self):
        cases = {49: "显著低估", 50: "低估", 84: "低估", 85: "合理",
                 229: "合理", 231: "高估", 300: "高估", 301: "显著高估"}
        for price, label in cases.items():
            self.assertEqual(label, DCF.calibrate(price, 100, 200), price)


if __name__ == "__main__":
    unittest.main()
