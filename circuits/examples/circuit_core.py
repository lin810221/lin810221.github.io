"""Small linear DC/AC teaching solver, not a replacement for SPICE.

All values are SI. Current arrows go from p to n. Voltage is V(p)-V(n).
AC sources and answers use RMS phasors and exp(j*omega*t).
"""
from dataclasses import dataclass
import cmath
import math
import re


def real(value, *, positive=False, nonnegative=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError('finite real number required')
    if positive and value <= 0 or nonnegative and value < 0:
        raise ValueError('value outside physical teaching domain')
    return float(value)


def finite_complex(value):
    if isinstance(value, bool) or not isinstance(value, (int, float, complex)):
        raise ValueError('finite scalar required')
    value = complex(value)
    if not math.isfinite(value.real) or not math.isfinite(value.imag):
        raise ValueError('finite scalar required')
    return value


class CircuitError(ValueError):
    pass


def solve_linear(matrix, vector):
    """Scaled partial pivoting for deliberately small, well-conditioned examples."""
    size = len(vector)
    if size == 0 or len(matrix) != size or any(len(row) != size for row in matrix):
        raise CircuitError('nonempty square system required')
    a = [[finite_complex(value) for value in row] for row in matrix]
    b = [finite_complex(value) for value in vector]
    scales = [max(map(abs, row)) for row in a]
    if any(value == 0 for value in scales):
        raise CircuitError('singular circuit: floating node or inconsistent constraint')
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(a[row][column]) / scales[row])
        if abs(a[pivot][column]) <= 1e-12 * scales[pivot]:
            raise CircuitError('singular or ill-conditioned circuit; inspect topology and source constraints')
        for values in (a, b, scales):
            values[column], values[pivot] = values[pivot], values[column]
        for row in range(column + 1, size):
            multiplier = a[row][column] / a[column][column]
            a[row][column] = 0j
            for j in range(column + 1, size):
                a[row][j] -= multiplier * a[column][j]
            b[row] -= multiplier * b[column]
    x = [0j] * size
    for row in range(size - 1, -1, -1):
        x[row] = (b[row] - sum(a[row][j] * x[j] for j in range(row + 1, size))) / a[row][row]
        finite_complex(x[row])
    return x


@dataclass(frozen=True)
class Part:
    name: str
    p: str
    n: str
    value: float | complex
    cp: str | None = None
    cn: str | None = None
    control: str | None = None

    @property
    def kind(self):
        return self.name[0]


class Circuit:
    def __init__(self, parts):
        self.parts = tuple(parts)
        if not self.parts or len(self.parts) > 80:
            raise CircuitError('1..80 elements required')
        names = set()
        for part in self.parts:
            if not isinstance(part, Part) or not re.fullmatch(r'[RCLVIEGFH][A-Za-z0-9_]{0,30}', part.name):
                raise CircuitError('supported named linear element required')
            if part.name in names:
                raise CircuitError('duplicate element name')
            names.add(part.name)
            for node in (part.p, part.n):
                self._node(node)
            if part.p == part.n:
                raise CircuitError('distinct branch terminals required')
            if part.kind in 'RCL':
                real(part.value, positive=True)
            elif part.kind in 'VI':
                finite_complex(part.value)
            else:
                real(part.value)
            if part.kind in 'EG':
                self._node(part.cp); self._node(part.cn)
            elif part.cp is not None or part.cn is not None:
                raise CircuitError('unexpected voltage-control terminals')
            if part.kind not in 'FH' and part.control is not None:
                raise CircuitError('unexpected current-control reference')
        for part in self.parts:
            if part.kind in 'FH' and (not isinstance(part.control, str) or part.control not in names or part.control[0] not in 'VEH'):
                raise CircuitError('current control must reference a voltage-defined branch; insert a zero-volt sensor')

    @staticmethod
    def _node(node):
        if not isinstance(node, str) or not re.fullmatch(r'[A-Za-z0-9_]{1,24}', node):
            raise CircuitError('simple node identifier required; reference is 0')

    def solve(self, frequency=None):
        if frequency is not None:
            frequency = real(frequency, positive=True)
        else:
            for part in self.parts:
                if part.kind in 'VI' and complex(part.value).imag != 0:
                    raise CircuitError('DC sources must be real')
        omega = 2 * math.pi * frequency if frequency is not None else None
        nodes = sorted({node for p in self.parts for node in (p.p, p.n, p.cp, p.cn) if node is not None and node != '0'})
        if not any(p.p == '0' or p.n == '0' for p in self.parts):
            raise CircuitError('a reference connection is required')
        index = {node: i for i, node in enumerate(nodes)}
        extra = [p for p in self.parts if p.kind in 'VEH' or (p.kind == 'L' and frequency is None)]
        branch = {p.name: len(nodes) + i for i, p in enumerate(extra)}
        size = len(nodes) + len(extra)
        a = [[0j] * size for _ in range(size)]
        b = [0j] * size

        def stamp(row, col, value):
            if row is not None and col is not None:
                a[row][col] += value

        def admittance(p, value):
            i, j = index.get(p.p), index.get(p.n)
            stamp(i, i, value); stamp(j, j, value)
            stamp(i, j, -value); stamp(j, i, -value)

        for part in self.parts:
            i, j, kind = index.get(part.p), index.get(part.n), part.kind
            if kind == 'R':
                admittance(part, 1 / part.value)
            elif kind == 'C':
                if omega is not None:
                    admittance(part, 1j * omega * part.value)
            elif kind == 'L' and omega is not None:
                admittance(part, 1 / (1j * omega * part.value))
            elif kind == 'I':
                if i is not None: b[i] -= part.value
                if j is not None: b[j] += part.value
            elif kind == 'G':
                c, d = index.get(part.cp), index.get(part.cn)
                stamp(i, c, part.value); stamp(i, d, -part.value)
                stamp(j, c, -part.value); stamp(j, d, part.value)
            elif kind == 'F':
                k = branch[part.control]
                stamp(i, k, part.value); stamp(j, k, -part.value)
            else:
                k = branch[part.name]
                stamp(i, k, 1); stamp(j, k, -1)
                stamp(k, i, 1); stamp(k, j, -1)
                if kind == 'V':
                    b[k] = part.value
                elif kind == 'E':
                    stamp(k, index.get(part.cp), -part.value)
                    stamp(k, index.get(part.cn), part.value)
                elif kind == 'H':
                    stamp(k, branch[part.control], -part.value)
                # A DC inductor is a zero-voltage branch, with solved current.
        x = solve_linear(a, b)
        voltages = {'0': 0j} | {node: x[i] for node, i in index.items()}
        currents, powers = {}, {}
        for part in self.parts:
            voltage = voltages[part.p] - voltages[part.n]
            if part.kind == 'R': current = voltage / part.value
            elif part.kind == 'C': current = 1j * omega * part.value * voltage if omega is not None else 0j
            elif part.kind == 'L': current = voltage / (1j * omega * part.value) if omega is not None else x[branch[part.name]]
            elif part.kind == 'I': current = complex(part.value)
            elif part.kind == 'G': current = part.value * (voltages[part.cp] - voltages[part.cn])
            elif part.kind == 'F': current = part.value * x[branch[part.control]]
            else: current = x[branch[part.name]]
            currents[part.name] = current
            powers[part.name] = voltage * current.conjugate()
        residual = max(abs(sum(a[i][j] * x[j] for j in range(size)) - b[i]) / max(sum(abs(a[i][j] * x[j]) for j in range(size)) + abs(b[i]), 1e-30) for i in range(size))
        return {'voltages': voltages, 'currents': currents, 'powers': powers, 'power_sum': sum(powers.values()), 'relative_residual': residual, 'matrix': a, 'rhs': b, 'nodes': nodes, 'branch_unknowns': list(branch)}


def divider(source, upper, lower, load=None):
    real(source); real(upper, positive=True); real(lower, positive=True)
    effective = lower
    if load is not None:
        real(load, positive=True)
        effective = 1 / (1 / lower + 1 / load)
    return source * effective / (upper + effective)


def first_order(time, initial, final, tau):
    real(time, nonnegative=True); real(initial); real(final); real(tau, positive=True)
    return final + (initial - final) * math.exp(-time / tau)


def second_order(time, initial, derivative, final, alpha, omega0):
    """Return x, dx/dt for x'' + 2 alpha x' + omega0²(x-final)=0."""
    real(time, nonnegative=True); real(initial); real(derivative); real(final)
    real(alpha, nonnegative=True); real(omega0, positive=True)
    y0 = initial - final
    if abs(alpha - omega0) <= 1e-10 * max(alpha, omega0):
        decay = math.exp(-alpha * time)
        k = derivative + alpha * y0
        y = decay * (y0 + k * time)
        velocity = decay * (k - alpha * (y0 + k * time))
        regime = 'critical'
    elif alpha < omega0:
        beta = math.sqrt((omega0 - alpha) * (omega0 + alpha))
        c, s, decay = math.cos(beta * time), math.sin(beta * time), math.exp(-alpha * time)
        k = (derivative + alpha * y0) / beta
        y = decay * (y0 * c + k * s)
        velocity = decay * (-alpha * (y0 * c + k * s) + beta * (-y0 * s + k * c))
        regime = 'underdamped'
    else:
        root = math.sqrt((alpha - omega0) * (alpha + omega0))
        fast, slow = -(alpha + root), -omega0 * (omega0 / (alpha + root))
        cslow = (derivative - fast * y0) / (slow - fast)
        cfast = y0 - cslow
        y = cslow * math.exp(slow * time) + cfast * math.exp(fast * time)
        velocity = slow * cslow * math.exp(slow * time) + fast * cfast * math.exp(fast * time)
        regime = 'overdamped'
    real(final + y); real(velocity)
    return {'value': final + y, 'derivative': velocity, 'regime': regime}


def rc_transfer(frequency, resistance, capacitance, *, highpass=False):
    real(frequency, nonnegative=True); real(resistance, positive=True); real(capacitance, positive=True)
    s = 2j * math.pi * frequency * resistance * capacitance
    return s / (1 + s) if highpass else 1 / (1 + s)


def rms(samples):
    values = [real(value) for value in samples]
    if not values:
        raise ValueError('nonempty sample set required')
    return math.sqrt(math.fsum(v * v for v in values) / len(values))


def complex_power(voltage_rms, current_rms):
    voltage, current = finite_complex(voltage_rms), finite_complex(current_rms)
    value = voltage * current.conjugate()
    return {'S': value, 'P': value.real, 'Q': value.imag, 'apparent': abs(value), 'power_factor': value.real / abs(value) if abs(value) else None}


def delta_to_star(ab, bc, ca):
    for value in (ab, bc, ca): real(value, positive=True)
    total = ab + bc + ca
    return {'a': ab * ca / total, 'b': ab * bc / total, 'c': bc * ca / total}


def two_port_abcd(series_impedance, shunt_admittance):
    z, y = finite_complex(series_impedance), finite_complex(shunt_admittance)
    return [[1 + z * y, z], [y, 1 + 0j]]


def loaded_two_port(abcd, load):
    load = finite_complex(load)
    if abs(load) == 0:
        raise ValueError('nonzero finite load required')
    a, b = abcd[0]; c, d = abcd[1]
    denominator = a + b / load
    if abs(denominator) == 0:
        raise CircuitError('singular loaded transfer')
    return {'voltage_gain': 1 / denominator, 'input_impedance': (a * load + b) / (c * load + d) if abs(c * load + d) else None}


def ideal_transformer(voltage1, turns2_over_1, load):
    voltage1 = finite_complex(voltage1); real(turns2_over_1, positive=True)
    load = finite_complex(load)
    if abs(load) == 0:
        raise ValueError('nonzero load required')
    voltage2 = voltage1 * turns2_over_1
    current_load = voltage2 / load
    return {'V2': voltage2, 'I1_into_dot': turns2_over_1 * current_load, 'I2_into_dot': -current_load, 'reflected_impedance': load / turns2_over_1 ** 2}


def coupled_inductors(frequency, l1, l2, mutual, i1, i2):
    real(frequency, positive=True); real(l1, positive=True); real(l2, positive=True); real(mutual)
    if abs(mutual) > math.sqrt(l1 * l2) * (1 + 1e-12):
        raise ValueError('passive coupling requires |M| <= sqrt(L1 L2)')
    i1, i2 = finite_complex(i1), finite_complex(i2)
    omega = 2 * math.pi * frequency
    return {'v1': 1j * omega * (l1 * i1 + mutual * i2), 'v2': 1j * omega * (mutual * i1 + l2 * i2)}
