"""Lossless, uniform transmission line with purely resistive terminations."""
from dataclasses import dataclass
from math import isfinite

VELOCITY_MM_PER_NS = 165.0


def reflection(termination_ohm: float | None, z0_ohm: float) -> float:
    """Use None for open circuit. A short circuit is zero ohms."""
    if not isfinite(z0_ohm) or z0_ohm <= 0:
        raise ValueError('characteristic impedance must be positive')
    if termination_ohm is None:
        return 1.0
    if not isfinite(termination_ohm) or termination_ohm < 0:
        raise ValueError('termination must be finite and nonnegative, or None')
    return (termination_ohm - z0_ohm) / (termination_ohm + z0_ohm)


@dataclass(frozen=True)
class LineCase:
    length_mm: float
    source_ohm: float
    load_ohm: float | None
    z0_ohm: float = 50.0
    step_v: float = 1.0

    def __post_init__(self):
        if not isfinite(self.length_mm) or self.length_mm <= 0 or not isfinite(self.step_v):
            raise ValueError('invalid line length or source step')
        if self.source_ohm <= 0:
            raise ValueError('a positive real source resistance is required')
        reflection(self.source_ohm, self.z0_ohm)
        reflection(self.load_ohm, self.z0_ohm)

    @property
    def delay_ns(self) -> float:
        return self.length_mm / VELOCITY_MM_PER_NS

    @property
    def dc_load_v(self) -> float:
        if self.load_ohm is None:
            return self.step_v
        return self.step_v * self.load_ohm / (self.source_ohm + self.load_ohm)


def bounce(case: LineCase, steps: int = 6) -> dict:
    """Record the source and load after each event. No settling is appended."""
    if steps < 1:
        raise ValueError('at least one arrival is required')
    src_gamma = reflection(case.source_ohm, case.z0_ohm)
    load_gamma = reflection(case.load_ohm, case.z0_ohm)
    incident = case.step_v * case.z0_ohm / (case.source_ohm + case.z0_ohm)
    source, load = [[0.0, incident]], [[0.0, 0.0]]
    source_v, load_v = incident, 0.0
    for n in range(steps):
        load_v += incident * (1 + load_gamma)
        load.append([(2*n + 1) * case.delay_ns, load_v])
        returned = incident * load_gamma
        source_v += returned * (1 + src_gamma)
        source.append([(2*n + 2) * case.delay_ns, source_v])
        incident = returned * src_gamma
    return {
        'delay_ns': case.delay_ns, 'launch_v': source[0][1], 'load_gamma': load_gamma,
        'source_gamma': src_gamma, 'first_load_v': load[1][1], 'dc_load_v': case.dc_load_v,
        'source': source, 'load': load,
    }


def tdr_inverse(roundtrip_ns: float, rho: float, reference_ohm: float = 50.0) -> tuple[float, float]:
    if not all(isfinite(x) for x in (roundtrip_ns, rho, reference_ohm)):
        raise ValueError('TDR inputs must be finite')
    if roundtrip_ns < 0 or not -1 <= rho < 1 or reference_ohm <= 0:
        raise ValueError('expected nonnegative time and finite nonnegative resistive DUT')
    return roundtrip_ns * VELOCITY_MM_PER_NS / 2, reference_ohm * (1 + rho) / (1 - rho)
