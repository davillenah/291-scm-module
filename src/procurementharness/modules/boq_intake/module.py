"""Plugin facade of the draft bill of quantities."""
from pathlib import Path

from procurementharness.contracts.envelope import Output
from procurementharness.core import language
from procurementharness.core.formatting import compact
from procurementharness.core.module import Module
from procurementharness.core.storage import read_json
from procurementharness.modules.boq_intake import domain, parameters

HERE = Path(__file__).parent
PREFIX = {"cable": "CAB", "protective_device": "DEV", "equipment": "EQP"}


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=2):
    return compact(round(value, digits))


class BoqIntakeModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        cables, orphan = domain.cables(p.circuits, p.allowance_pct, p.round_up_m)
        devices, lost = domain.devices(p.circuits)
        equipment = [domain.Line("equipment", (e.description, e.discipline), e.unit, e.quantity, e.quantity, (e.discipline,), ()) for e in p.equipment]
        lines, counters = [], {}
        for line in cables + devices + equipment:
            counters[line.category] = counters.get(line.category, 0) + 1
            lines.append((f"{PREFIX[line.category]}-{counters[line.category]:03d}", line))
        return tuple(lines), lost, orphan

    @staticmethod
    def describe(line, w):
        if line.category == "cable":
            material, insulation, conductors, s, neutral, pe = line.spec
            text = w["cable"].format(material=w["materials"].get(material, material) if material else w["unspecified"],
                                     insulation=insulation.upper() if insulation else w["unspecified"], n=conductors, s=_n(s))
            return text + (f" + N {_n(neutral)} mm²" if neutral is not None else "") + (f" + PE {_n(pe)} mm²" if pe is not None else "")
        if line.category == "protective_device":
            kind, current, poles, ka = line.spec
            parts = [w["device"].format(kind=kind.upper() if kind else w["unspecified"]),
                     f"{_n(current)} A" if current is not None else w["missing"]["in_a"],
                     w["poles"].format(n=poles) if poles is not None else w["missing"]["poles"],
                     f"{_n(ka)} kA" if ka is not None else w["missing"]["breaking_capacity_ka"]]
            return ", ".join(parts)
        return line.spec[0]

    def outputs(self, p, r):
        lines = r[0]
        rows = [dict(item=i, category=l.category, unit=l.unit, quantity=round(l.quantity, 3), sources=list(l.sources), issues=list(l.issues),
                     spec=[x for x in l.spec]) for i, l in lines]
        return [Output("procurement.bill_of_quantities", rows, "-")]

    def markers(self, p, r):
        w, (lines, lost, orphan) = words(), r
        table = [w["header"], "|---|---|---|---|---|"]
        table += [f"| {i} | {self.describe(l, w)} | {l.unit} | {_n(l.quantity)} | {self._basis(l, p, w)} |" for i, l in lines]
        issues = [self._issue(x, w) for x in [x for _, l in lines for x in l.issues] + list(orphan)]
        matters = [w["matters"]["issues"].format(items="; ".join(issues))] if issues else []
        matters += [w["matters"]["lost"].format(tags=", ".join(lost))] if lost else []
        cable_m = sum(l.quantity for _, l in lines if l.category == "cable")
        return {"BOARD": p.board, "ALLOWANCE": _n(p.allowance_pct), "ROUND_UP": w["round_up"][str(p.round_up_m).lower()],
                "CIRCUITS": str(len(p.circuits)), "EQUIPMENT": str(len(p.equipment)), "TABLE": "\n".join(table), "LINES": str(len(lines)),
                "CABLE_M": _n(cable_m), "DEVICES": str(sum(int(l.quantity) for _, l in lines if l.category == "protective_device")),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in matters + [w["matters"]["prices"]])}

    @staticmethod
    def _basis(line, p, w):
        if line.category == "cable":
            return w["basis_cable"].format(net=_n(line.net), pct=_n(p.allowance_pct), tags=", ".join(line.sources))
        if line.category == "protective_device":
            return w["basis_device"].format(tags=", ".join(line.sources))
        return w["basis_equipment"].format(discipline=line.spec[1])

    def serialize(self, p, r):
        lines, lost, orphan = r
        return dict(lines=[dict(item=i, quantity=l.quantity, issues=list(l.issues)) for i, l in lines], lost=list(lost), uncounted=list(orphan))

    @staticmethod
    def _issue(issue, w):
        tag, field = issue.split(": ", 1)
        return f"{tag}: {w['fields'][field]}"
