"""Deterministic reference model of the course logger. Time is in milliseconds."""
from collections import deque
from dataclasses import dataclass


@dataclass
class Debouncer:
    threshold_ms: int
    stable: bool = False
    candidate: bool = False
    since_ms: int = 0

    def update(self, now_ms: int, pressed: bool) -> bool:
        """Return True only on a newly confirmed press."""
        if pressed != self.candidate:
            self.candidate = pressed
            self.since_ms = now_ms
        if self.stable != pressed and now_ms - self.since_ms >= self.threshold_ms:
            self.stable = pressed
            return pressed
        return False


@dataclass(frozen=True)
class Record:
    seq: int
    time_ms: int
    adc: int
    marked: int
    skipped: int
    dropped: int


class Logger:
    """One-call polling model with a bounded FIFO and at most one sample per call."""

    def __init__(self, period_ms: int = 100, threshold_ms: int = 20, capacity: int = 4):
        if period_ms <= 0 or threshold_ms <= 0 or capacity <= 0:
            raise ValueError("period, debounce threshold, and capacity must be positive")
        self.period_ms = period_ms
        self.capacity = capacity
        self.button = Debouncer(threshold_ms)
        self.pending = deque()
        self.mark_next = False
        self.deadline_ms = period_ms
        self.last_ms = 0
        self.sequence = 0
        self.skipped = 0
        self.dropped = 0

    def step(self, now_ms: int, pressed: bool, adc: int, ready: bool) -> Record | None:
        if now_ms < self.last_ms or not 0 <= adc <= 4095:
            raise ValueError("expected monotonic time and a 12-bit ADC code")
        self.last_ms = now_ms
        if self.button.update(now_ms, pressed):
            self.mark_next = True
        if now_ms >= self.deadline_ms:
            missed = (now_ms - self.deadline_ms) // self.period_ms
            self.skipped += missed
            self.sequence += missed + 1
            self.deadline_ms += (missed + 1) * self.period_ms
            if len(self.pending) == self.capacity:
                self.dropped += 1
            else:
                self.pending.append(Record(
                    self.sequence, now_ms, adc, int(self.mark_next), self.skipped, self.dropped,
                ))
                self.mark_next = False
        if ready and self.pending:
            return self.pending.popleft()
        return None
