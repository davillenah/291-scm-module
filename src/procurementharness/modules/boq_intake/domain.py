"""Draft bill of quantities: pure grouping and counting, no prices. Ported from EPC-291 (`procurement/boq`, ADR 0006).

Cables are grouped by specification (material, insulation, phase conductors, phase, neutral and PE sections) and their
lengths summed and increased by the allowance; one protective device is counted per circuit, grouped by kind, rated
current, poles and breaking capacity. A missing field is never guessed: it becomes an issue of the circuit.
"""
import math
from dataclasses import dataclass

DEVICE_FIELDS = ("device_kind", "in_a", "poles", "breaking_capacity_ka")


@dataclass(frozen=True)
class Line:
    category: str  # cable, protective_device or equipment
    spec: tuple
    unit: str
    quantity: float
    net: float  # summed length before the allowance; the quantity for other lines
    sources: tuple
    issues: tuple


def cable_spec(c):
    conductors = 1 if c.phases == 1 else 3
    return (c.material, c.insulation, conductors, c.s_mm2, c.neutral_mm2, c.pe_mm2)


def _key(spec):
    return tuple((x is None, "" if x is None else x) for x in spec)


def cables(circuits, allowance_pct, round_up):
    groups = {}
    for c in circuits:
        groups.setdefault(cable_spec(c), []).append(c)
    lines, orphan = [], []
    for spec in sorted(groups, key=_key):
        members = groups[spec]
        issues = tuple(f"{c.tag}: {f}" for c in members for f in ("material", "insulation") if getattr(c, f) is None)
        issues += tuple(f"{c.tag}: length_m" for c in members if c.length_m is None)
        counted = [c for c in members if c.length_m is not None]
        if counted:
            net = sum(c.length_m for c in counted)
            gross = net * (1 + allowance_pct / 100)
            lines.append(Line("cable", spec, "m", math.ceil(round(gross, 6)) if round_up else gross, net, tuple(c.tag for c in counted), issues))
        else:
            orphan += issues
    return lines, tuple(orphan)


def devices(circuits):
    groups, lost = {}, []
    for c in circuits:
        spec = tuple(getattr(c, f) for f in DEVICE_FIELDS)
        if all(x is None for x in spec):
            lost.append(c.tag)
            continue
        groups.setdefault(spec, []).append(c)
    lines = [Line("protective_device", spec, "un", len(groups[spec]), len(groups[spec]), tuple(c.tag for c in groups[spec]),
                  tuple(f"{c.tag}: {f}" for c in groups[spec] for f, x in zip(DEVICE_FIELDS, spec) if x is None))
             for spec in sorted(groups, key=_key)]
    return lines, tuple(lost)
