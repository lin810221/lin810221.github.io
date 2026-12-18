"""Replay bounce, downstream backpressure and a delayed application loop."""
import csv
from dataclasses import asdict
import sys

from logger import Logger, Record


def replay():
    logger = Logger()
    for now_ms in range(0, 1501, 5):
        if 1025 <= now_ms < 1275:
            continue
        pressed = now_ms in (55, 65) or 75 <= now_ms < 145
        sink_ready = not 300 <= now_ms < 850
        row = logger.step(now_ms, pressed, now_ms * 2, sink_ready)
        if row is not None:
            yield row


def main():
    writer = csv.DictWriter(sys.stdout, fieldnames=list(Record.__dataclass_fields__))
    writer.writeheader()
    for row in replay():
        writer.writerow(asdict(row))


if __name__ == "__main__":
    main()
