"""Load-point impedance of parallel series-RLC branches and a series-RL source."""
from dataclasses import dataclass
from math import isfinite, tau

SOURCE_R_OHM, SOURCE_L_H = 0.025, 30e-9
TARGET_OHM = 0.050 / 0.5
BAND_HZ = (100_000.0, 20_000_000.0)


@dataclass(frozen=True)
class Branch:
    c_f: float
    esr_ohm: float
    esl_h: float

    def __post_init__(self):
        if not all(isfinite(value) and value > 0 for value in (self.c_f, self.esr_ohm, self.esl_h)):
            raise ValueError('C, ESR and ESL must be finite and positive')

    def impedance(self, omega: float) -> complex:
        return complex(self.esr_ohm, omega * self.esl_h - 1 / (omega * self.c_f))


BULK = Branch(22e-6, 0.025, 3e-9)
LOCAL = Branch(100e-9, 0.012, 0.6e-9)
DAMPING = Branch(1e-6, 0.1, 0.8e-9)
CONFIGS = {
    'bulk': (BULK,),
    'local': (BULK, LOCAL),
    'damped': (BULK, LOCAL, DAMPING),
}


def impedance(frequency_hz: float, branches: tuple[Branch, ...]) -> complex:
    if not isfinite(frequency_hz) or frequency_hz <= 0:
        raise ValueError('use a positive finite frequency')
    omega = tau * frequency_hz
    source = complex(SOURCE_R_OHM, omega * SOURCE_L_H)
    return 1 / (1 / source + sum(1 / part.impedance(omega) for part in branches))


def sweep(name: str) -> dict:
    branches = CONFIGS[name]
    # One hundred points per decade, plus both specification band edges.
    grid = sorted({10 ** (4 + i / 100) for i in range(401)} | set(BAND_HZ))
    points = [(frequency, abs(impedance(frequency, branches))) for frequency in grid]
    peak_frequency, peak = max((point for point in points if BAND_HZ[0] <= point[0] <= BAND_HZ[1]),
                               key=lambda point: point[1])
    return {
        'points': points, 'peak_hz': peak_frequency, 'peak_ohm': peak, 'target_ohm': TARGET_OHM,
        'band_hz': BAND_HZ, 'meets_sampled_target': peak <= TARGET_OHM,
    }
