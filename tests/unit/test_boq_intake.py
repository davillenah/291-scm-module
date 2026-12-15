"""SCM-CP-01: draft bill of quantities."""
import copy
import json
import unittest

from procurementharness.core import language
from procurementharness.core.errors import ParameterError
from procurementharness.modules.boq_intake.module import BoqIntakeModule
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "lv-board" / "inputs" / "boq-intake.json").read_text(encoding="utf-8"))


def changed(change):
    raw = copy.deepcopy(RAW)
    change(raw)
    return raw


class BoqTest(unittest.TestCase):
    def setUp(self):
        self.module = BoqIntakeModule()

    def lines(self, raw=RAW):
        p = self.module.parse(raw)
        return p, self.module.compute(p, {})

    def test_cables_of_one_specification_are_summed_with_the_allowance(self):
        _, (lines, _, _) = self.lines()
        cable = {l.sources: l for _, l in lines if l.category == "cable"}[("C1", "C2")]
        self.assertAlmostEqual(cable.net, 50.5)
        self.assertEqual(cable.quantity, 54)
        _, (exact, _, _) = self.lines(changed(lambda r: r.update(round_up_m=False)))
        self.assertAlmostEqual({l.sources: l for _, l in exact if l.category == "cable"}[("C1", "C2")].quantity, 50.5 * 1.05)

    def test_one_device_per_circuit_grouped_by_its_data(self):
        _, (lines, _, _) = self.lines()
        devices = [l for _, l in lines if l.category == "protective_device"]
        self.assertEqual(sum(l.quantity for l in devices), 4)
        self.assertEqual(len(devices), 3)

    def test_missing_data_is_never_guessed_and_is_said_in_both_languages(self):
        p, r = self.lines()
        self.assertIn("C4: length_m", r[2])
        for code in ("es", "en"):
            with self.subTest(language=code), language.use(code):
                text = self.module.markers(p, r)["OPEN_MATTERS"]
                self.assertEqual(text.count("C4"), 2)

    def test_a_circuit_without_any_device_data_is_not_counted(self):
        raw = changed(lambda r: [r["circuits"][0].pop(k) for k in ("device_kind", "in_a", "poles", "breaking_capacity_ka")])
        _, (lines, lost, _) = self.lines(raw)
        self.assertEqual(lost, ("C1",))

    def test_bad_inputs_are_refused(self):
        for raw in (changed(lambda r: r["circuits"][1].update(tag="C1")), changed(lambda r: r["circuits"][0].update(phases=2)),
                    changed(lambda r: r.update(circuits=[], equipment=[]))):
            with self.subTest(), self.assertRaises(ParameterError):
                self.module.parse(raw)


if __name__ == "__main__":
    unittest.main()
