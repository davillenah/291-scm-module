"""The circuits and the counted equipment that enter the bill, and how cable lengths are increased."""
from dataclasses import dataclass

from procurementharness.core.errors import ParameterError
from procurementharness.core.parameters import ParameterReader


@dataclass(frozen=True)
class Circuit:
    tag: str
    phases: int
    s_mm2: float
    neutral_mm2: float
    pe_mm2: float
    length_m: float
    material: str
    insulation: str
    device_kind: str
    in_a: float
    poles: int
    breaking_capacity_ka: float


@dataclass(frozen=True)
class Equipment:
    description: str
    unit: str
    quantity: float
    discipline: str


@dataclass(frozen=True)
class Parameters:
    board: str
    allowance_pct: float
    round_up_m: bool
    circuits: tuple
    equipment: tuple


def _optional(r, key, kind="number"):
    if r.raw(key, None) is None:
        return None
    return {"number": lambda: r.number(key, minimum=0), "integer": lambda: r.integer(key, minimum=1), "text": lambda: r.text(key)}[kind]()


def _circuit(r):
    phases = r.integer("phases")
    if phases not in (1, 3):
        raise ParameterError(f"{r._where('phases')}: expected 1 or 3, got {phases}")
    return Circuit(r.text("tag"), phases, r.number("s_mm2", minimum=0.5), _optional(r, "neutral_mm2"), _optional(r, "pe_mm2"),
                   _optional(r, "length_m"), _optional(r, "material", "text"), _optional(r, "insulation", "text"),
                   _optional(r, "device_kind", "text"), _optional(r, "in_a"), _optional(r, "poles", "integer"), _optional(r, "breaking_capacity_ka"))


def parse(raw):
    reader = ParameterReader(raw, "boq-intake")
    round_up = reader.raw("round_up_m")
    if not isinstance(round_up, bool):
        raise ParameterError("boq-intake.round_up_m: expected true or false")
    circuits = tuple(_circuit(ParameterReader(c, f"boq-intake.circuits[{i}]")) for i, c in enumerate(reader.raw("circuits", [])))
    tags = [c.tag for c in circuits]
    if len(set(tags)) != len(tags):
        raise ParameterError("boq-intake.circuits: a circuit tag is repeated")
    equipment = tuple(Equipment(r.text("description"), r.text("unit"), r.number("quantity", minimum=0), r.text("discipline"))
                      for r in (ParameterReader(e, f"boq-intake.equipment[{i}]") for i, e in enumerate(reader.raw("equipment", []))))
    if not circuits and not equipment:
        raise ParameterError("boq-intake: declare circuits, equipment or both")
    return Parameters(reader.text("board"), reader.number("allowance_pct", minimum=0, maximum=100), round_up, circuits, equipment)
