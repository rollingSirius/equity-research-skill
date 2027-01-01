import contextlib
import copy
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'evals')]
import check_research_output as checker
import dcf
from industry_valuation import calculate
from report_contract import validate_packet
from run_golden import packet, write_case

BRIDGE = {'net_debt': 50, 'minority_interest': 30, 'stakes': [
    {'id': 'listed', 'value': 200, 'haircut': .3, 'haircut_reason': 'tax and liquidity', 'income_excluded': True},
    {'id': 'private', 'value': 100, 'haircut': .5, 'haircut_reason': 'stale marks', 'income_excluded': True}]}  # deduction -110


def dcf_config(**extra):
    return dict({'cash_flow_type': 'FCFF', 'wacc': .1, 'terminal_g': 0, 'shares': 10, 'equity_bridge': BRIDGE,
                 'scenarios': [{'name': 'base', 'prob': 1, 'fcf': [100] * 5}]}, **extra)


def sotp(**extra):
    return dict({'method': 'sotp', 'shares': 10, 'equity_bridge': BRIDGE, 'group_metric': 100, 'components': [
        {'id': 'games', 'basis': 'enterprise', 'metric_name': 'NOPAT', 'metric': 60, 'multiple': [8, 12]},
        {'id': 'ads', 'basis': 'enterprise', 'metric_name': 'NOPAT', 'metric': 40, 'multiple': 10}]}, **extra)


class BridgeTests(unittest.TestCase):
    def test_dcf_and_parts_apply_the_same_bridge_once(self):
        resolved = dcf.validate_config(dcf_config())
        self.assertEqual(-110, resolved['net_debt'])
        result = dcf.dcf_value(resolved['scenarios'][0], .1, 0, 10, resolved['net_debt'])
        parts = calculate(sotp())
        self.assertAlmostEqual(111, result['per_share'])
        self.assertAlmostEqual(111, parts['per_share'])
        self.assertAlmostEqual(99, parts['per_share_low'])
        self.assertAlmostEqual(123, parts['per_share_high'])

    def test_epv_and_eva_inherit_the_bridge(self):
        cfg = dcf_config(epv={'normalized_earnings': 100, 'coc': .1, 'shares': 10},
                         eva={'invested_capital': 1000, 'nopat': 100})
        log = io.StringIO()
        with contextlib.redirect_stdout(log): dcf.run(cfg)
        self.assertIn('EPV 权益价值 1,110.0', log.getvalue())
        self.assertIn('权益 1,110.0', log.getvalue())
        self.assertIn('持股每股贡献 19.00；不打折 +11.00，完全不计 -19.00', log.getvalue())

    def test_dcf_rejects_second_entry_of_debt_or_stakes(self):
        for extra in ({'net_debt': -110}, {'net_debt': 0}, {'epv': {'normalized_earnings': 1, 'coc': .1, 'shares': 10, 'excess_cash': 5}},
                      {'epv': {'normalized_earnings': 1, 'coc': .1, 'shares': 10, 'earnings_basis': 'NET_INCOME'}},
                      {'eva': {'invested_capital': 1, 'nopat': 1, 'net_debt': 5}},
                      {'cash_flow_type': 'FCFE', 'cost_of_equity': .1}):
            with self.subTest(extra=extra), self.assertRaises(ValueError): dcf.validate_config(dcf_config(**extra))

    def test_parts_reject_second_entry_of_debt_or_stakes(self):
        seg = {'id': 'x', 'basis': 'enterprise', 'value': 1}
        for extra in ({'unallocated_debt': 50}, {'unallocated_cash': 5},
                      *({'group_metric': 0, 'components': [dict(seg, **e)]} for e in
                        ({'id': 'listed'}, {'basis': 'equity'}, {'net_debt': 5}, {'ownership': .5}))):
            with self.subTest(extra=extra), self.assertRaises(ValueError): calculate(sotp(**extra))

    def test_segments_must_sum_to_the_group(self):
        with self.assertRaisesRegex(ValueError, 'segment metrics sum'): calculate(sotp(group_metric=120))
        mixed = sotp(); mixed['components'][1]['metric_name'] = 'revenue'
        with self.assertRaisesRegex(ValueError, 'one metric_name'): calculate(mixed)

    def test_invalid_bridges_are_rejected(self):
        def edited(**kw):
            b = copy.deepcopy(BRIDGE); b['stakes'][0].update(kw); return b
        for bridge in (edited(haircut=1.2), edited(haircut_reason=''), edited(income_excluded=False), edited(id='private'),
                       dict(BRIDGE, excess_cash=5), {'net_debt': 1, 'stakes': []}, {'net_debt': 1, 'minority_interest': 0}):
            with self.subTest(bridge=bridge), self.assertRaises(ValueError): dcf.validate_config(dcf_config(equity_bridge=bridge))

    def bridged_packet(self):
        p = packet()
        bridge = {'net_debt': 20, 'minority_interest': 0, 'stakes': [
            {'id': 'listed', 'value': 40, 'haircut': .5, 'haircut_reason': 'synthetic', 'income_excluded': True}]}
        inputs = p['valuations'][0]['inputs']; inputs.pop('net_debt'); inputs['equity_bridge'] = bridge
        p['valuations'][1].update(method='sotp', inputs={
            'shares': 10, 'currency': 'USD', 'unit': 'million', 'equity_bridge': copy.deepcopy(bridge),
            'components': [{'id': 'core', 'basis': 'enterprise', 'value': 100}]})
        return p

    def test_packet_requires_identical_bridges(self):
        validate_packet(self.bridged_packet(), '.')
        for i, edit in enumerate((lambda a, b: b['equity_bridge']['stakes'][0].update(haircut=.4),
                                  lambda a, b: b.pop('equity_bridge'),
                                  lambda a, b: (a.pop('equity_bridge'), a.update(net_debt=0)))):
            p = self.bridged_packet(); edit(p['valuations'][0]['inputs'], p['valuations'][1]['inputs'])
            if i == 1: p['valuations'][1]['inputs']['components'][0]['net_debt'] = 0
            with self.subTest(edit=i), self.assertRaisesRegex(ValueError, 'same equity_bridge|does not recompute'): validate_packet(p, '.')

    def test_enterprise_multiple_shares_the_bridge(self):
        config = {'method': 'multiple', 'basis': 'enterprise', 'shares': 10, 'metric_name': 'EBITDA', 'metric': 100, 'multiple': 10}
        self.assertAlmostEqual(111, calculate(dict(config, equity_bridge=BRIDGE))['per_share'])
        for extra in ({'net_debt': 50}, {'basis': 'equity'}, {'method': 'ddm', 'dividends': [1], 'cost_of_equity': .1, 'terminal_g': 0}):
            with self.subTest(extra=extra), self.assertRaises(ValueError): calculate({**config, 'equity_bridge': BRIDGE, **extra})
        p = self.bridged_packet()
        p['valuations'][1] = dict(p['valuations'][1], method='multiple', inputs=dict(
            config, currency='USD', unit='million', metric=10, net_debt=0))
        with self.assertRaisesRegex(ValueError, 'same equity_bridge'): validate_packet(p, '.')
        inputs = p['valuations'][1]['inputs']; inputs.pop('net_debt')
        inputs['equity_bridge'] = copy.deepcopy(p['valuations'][0]['inputs']['equity_bridge'])
        validate_packet(p, '.')

    def test_fcfe_dcf_can_pair_with_parts(self):
        for bridged in (True, False):
            p = self.bridged_packet(); inputs = p['valuations'][0]['inputs']
            inputs.pop('equity_bridge'); inputs.update(cash_flow_type='FCFE', cost_of_equity=.1)
            if not bridged:
                parts = p['valuations'][1]['inputs']; parts.pop('equity_bridge'); parts['components'][0]['net_debt'] = 0
            with self.subTest(bridged=bridged): validate_packet(p, '.')


class SecondaryIndustryTests(unittest.TestCase):
    def test_secondary_industries_are_validated_and_checked(self):
        import tempfile
        for bad in (['saas'], ['nope'], ['banks', 'banks'], ['banks', 'reits', 'pharma', 'energy'], 'banks'):
            p = packet(); p['manifest']['secondary_industries'] = bad
            with self.subTest(bad=bad), self.assertRaises(ValueError): validate_packet(p, '.')
        with tempfile.TemporaryDirectory() as td:
            p = packet(); p['manifest']['secondary_industries'] = ['media-gaming']
            args = write_case(td, p); log = io.StringIO()
            with contextlib.redirect_stdout(log): self.assertEqual(1, checker.run(args))
            self.assertIn('游戏/媒体', log.getvalue())


if __name__ == '__main__':
    unittest.main()
