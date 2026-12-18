"""Idealized, deterministic Pt100 measurement chain for 0 to 50 °C."""
from dataclasses import dataclass
from math import sqrt
from statistics import fmean, stdev

R_ZERO = 100.0
A = 3.9083e-3
B = -5.775e-7
EXCITATION_A = 0.001
ADC_FSR_V = 0.256
LSB_V = ADC_FSR_V / 32768
SAMPLE_COUNT = 20
PERIOD_NS = 100_000_000
REFERENCE_C = 25.0
CALIBRATION_ID = 'pt100-0-50-v1'
SCENARIOS = ('nominal', 'drift', 'gaps')
NOISE_UV = (-11, -4, 5, 3, 12, -8, 1, -2, 7, -3)


def resistance_at(temperature_c: float) -> float:
    if not 0 <= temperature_c <= 50:
        raise ValueError("the course model covers 0 to 50 °C")
    return R_ZERO * (1 + A * temperature_c + B * temperature_c**2)


def temperature_at(resistance_ohm: float) -> float:
    if not R_ZERO <= resistance_ohm <= resistance_at(50):
        raise ValueError("resistance lies outside the calibrated interval")
    ratio = resistance_ohm / R_ZERO - 1
    return 2 * ratio / (A + sqrt(A**2 + 4 * B * ratio))


def voltage_to_code(voltage: float) -> int:
    return max(-32768, min(32767, round(voltage / LSB_V)))


def encode_word(code: int) -> str:
    return code.to_bytes(2, 'big', signed=True).hex().upper()


def decode_word(raw_hex: str) -> int:
    raw = bytes.fromhex(raw_hex)
    if len(raw) != 2:
        raise ValueError("expected a two-byte ADC word")
    return int.from_bytes(raw, 'big', signed=True)


@dataclass(frozen=True)
class Sample:
    seq: int
    time_ns: int
    raw_hex: str
    flag: str
    calibration_id: str = CALIBRATION_ID


@dataclass(frozen=True)
class Calibration:
    zero_code: float
    span_code: float

    def __post_init__(self):
        if not -32768 <= self.zero_code < self.span_code <= 32767:
            raise ValueError("calibration endpoints must be ordered within ADC codes")

    def temperature(self, code: float) -> float:
        if not self.zero_code <= code <= self.span_code:
            raise ValueError("code lies outside the calibrated interval")
        r_max = resistance_at(50)
        fraction = (code - self.zero_code) / (self.span_code - self.zero_code)
        return temperature_at(R_ZERO + (r_max - R_ZERO) * fraction)


def synthetic_code(temperature_c: float, tick: int, drift_uv: float = 0) -> int:
    ideal_v = EXCITATION_A * resistance_at(temperature_c)
    voltage = 1.0012 * ideal_v + 280e-6 + (NOISE_UV[tick % len(NOISE_UV)] + drift_uv) * 1e-6
    return voltage_to_code(voltage)


def fit_calibration() -> Calibration:
    return Calibration(
        fmean(synthetic_code(0, seq) for seq in range(SAMPLE_COUNT)),
        fmean(synthetic_code(50, seq) for seq in range(SAMPLE_COUNT)),
    )


def verify_calibration(calibration: Calibration) -> list[dict]:
    results = []
    for index, reference in enumerate((10.0, 25.0, 40.0), 1):
        # New reference points, not data used to determine the two anchors.
        code = fmean(synthetic_code(reference, tick + index) for tick in range(9))
        naive = temperature_at(code * LSB_V / EXCITATION_A)
        corrected = calibration.temperature(code)
        results.append({
            'reference_c': reference,
            'nominal_c': naive, 'calibrated_c': corrected,
            'error_before_c': naive - reference, 'error_after_c': corrected - reference,
        })
    return results


def replay(case: str) -> list[Sample]:
    if case not in SCENARIOS:
        raise ValueError(f"unknown replay case: {case}")
    rows = []
    for seq in range(SAMPLE_COUNT):
        if case == 'gaps' and seq == 7:
            continue
        clipped = case == 'gaps' and seq == 13
        code = 32767 if clipped else synthetic_code(REFERENCE_C, seq, 200 if case == 'drift' else 0)
        rows.append(Sample(seq, seq * PERIOD_NS, encode_word(code), 'overrange' if clipped else 'ok'))
    return rows


def report(records: list[Sample], calibration: Calibration) -> dict:
    accepted = []
    present = set()
    prior_seq = -1
    rejected = {'overrange': [], 'outside-calibration': []}
    for sample in records:
        if not prior_seq < sample.seq < SAMPLE_COUNT or sample.time_ns != sample.seq * PERIOD_NS:
            raise ValueError('invalid ordering, sequence or sample time for this fixture')
        if sample.calibration_id != CALIBRATION_ID or sample.flag not in ('ok', 'overrange'):
            raise ValueError('unknown calibration ID or quality flag')
        code = decode_word(sample.raw_hex)
        present.add(sample.seq)
        prior_seq = sample.seq
        if sample.flag == 'overrange':
            rejected['overrange'].append(sample.seq)
        elif not calibration.zero_code <= code <= calibration.span_code:
            rejected['outside-calibration'].append(sample.seq)
        else:
            accepted.append(calibration.temperature(code))

    missing = sorted(set(range(SAMPLE_COUNT)) - present)
    if len(accepted) < 2:
        raise ValueError('at least two independent readings are needed for the exercise summary')
    average = fmean(accepted)
    u_a = stdev(accepted) / sqrt(len(accepted))
    # Illustrative independent contributions. Quantization is not counted a second time.
    expanded = 2 * sqrt(u_a**2 + 0.08**2 + 0.06**2)
    error = average - REFERENCE_C
    return {
        'expected': SAMPLE_COUNT, 'received': len(records), 'valid': len(accepted),
        'missing': missing, 'overrange': rejected['overrange'],
        'outside_calibration': rejected['outside-calibration'],
        'mean_c': average, 'error_c': error, 'u_a_c': u_a,
        'coverage_factor': 2, 'expanded_u_c': expanded,
        'within_demo_interval': abs(error) <= expanded,
        'status': ('quality-check' if missing or any(rejected.values())
                   else 'reference-check' if abs(error) > expanded else 'within-interval'),
    }
