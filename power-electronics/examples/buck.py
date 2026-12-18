"""First-pass CCM buck calculations with explicit limits. All inputs use SI units."""
from dataclasses import dataclass
from math import isfinite, sqrt


@dataclass(frozen=True)
class Case:
    vin: float
    current: float
    inductance: float
    capacitance: float
    vout: float = 5.0
    frequency: float = 500_000.0
    esr: float = 0.008

    def __post_init__(self):
        values = (self.vin, self.vout, self.current, self.inductance, self.capacitance, self.frequency)
        if not all(isfinite(x) and x > 0 for x in values):
            raise ValueError("voltages, current, inductance, capacitance and frequency must be positive")
        if self.vin <= self.vout or not isfinite(self.esr) or self.esr < 0:
            raise ValueError("buck input must exceed output and ESR must be nonnegative")


@dataclass(frozen=True)
class Estimate:
    duty: float
    ripple_a: float
    valley_a: float
    peak_a: float
    ripple_bound_v: float | None
    hold_up_drop_v: float
    input_cap_rms_a: float | None
    losses_w: dict[str, float] | None
    efficiency: float | None
    passes: bool


def estimate(case: Case) -> Estimate:
    duty = case.vout / case.vin
    ripple = (case.vin - case.vout) * duty / (case.inductance * case.frequency)
    valley, peak = case.current - ripple / 2, case.current + ripple / 2
    # Constant current deficit for the specified 0.3 A -> 1 A load step.
    hold_up = 0.7 * (case.esr + 8e-6 / case.capacitance)
    if valley <= 0:
        return Estimate(duty, ripple, valley, peak, None, hold_up, None, None, None, False)
    ripple_bound = ripple * (1 / (8 * case.frequency * case.capacitance) + case.esr)
    rms2 = case.current**2 + ripple**2 / 12
    losses = {
        "fet_conduction": rms2 * (duty * 0.075 + (1 - duty) * 0.045),
        "inductor_dcr": rms2 * 0.060,
        "overlap": 0.5 * case.vin * case.current * 30e-9 * case.frequency,
        "gate_drive": 2 * 15e-9 * 5 * case.frequency,
        "control": case.vin * 0.002,
    }
    output = case.vout * case.current
    return Estimate(
        duty, ripple, valley, peak, ripple_bound, hold_up,
        case.current * sqrt(duty * (1 - duty)), losses, output / (output + sum(losses.values())),
        peak <= 1.3 and ripple_bound <= 0.020 and hold_up <= 0.160,
    )


def switching_waveform(case: Case, points_per_state: int = 32) -> list[tuple[float, float, float]]:
    """Return time, inductor current and capacitor-plus-ESR voltage deviation.

    Reconstruct slopes at fixed output voltage, then integrate capacitor charge.
    No control-loop, device switching or load-step dynamics are represented.
    """
    if points_per_state < 4:
        raise ValueError("at least four points per state are required")
    period = 1 / case.frequency
    on_time = period * case.vout / case.vin
    upward = (case.vin - case.vout) / case.inductance
    downward = -case.vout / case.inductance
    current = case.current - upward * on_time / 2
    if current <= 0:
        raise ValueError("waveform requires continuous positive current")
    initial = current
    elapsed = capacitor_v = 0.0
    result = [(0.0, initial, (initial - case.current) * case.esr)]
    for duration, slope in ((on_time, upward), (period - on_time, downward)):
        dt = duration / points_per_state
        for _ in range(points_per_state):
            new_current = current + slope * dt
            capacitor_v += ((current + new_current) / 2 - case.current) * dt / case.capacitance
            elapsed += dt
            current = new_current
            result.append((elapsed, current, capacitor_v + (current - case.current) * case.esr))
    return result
