"""Command-line entry point; no mining without an explicit --start flag."""
import argparse
from threading import Event
from .engine import MODES, run


def main():
    parser = argparse.ArgumentParser(description="CTB TITAN Miner — LOCAL DEVELOPMENT ONLY")
    parser.add_argument("--start", action="store_true", help="explicitly permit local CPU hashing")
    parser.add_argument("--mode", choices=MODES, default="eco")
    parser.add_argument("--seconds", type=int, default=30)
    parser.add_argument("--max-blocks", type=int, default=10)
    args = parser.parse_args()
    if not args.start:
        parser.print_help()
        return
    if not 1 <= args.seconds <= 300 or not 1 <= args.max_blocks <= 100:
        parser.error("seconds must be 1–300 and max-blocks 1–100")
    stop = Event()

    def report(s):
        print(f"{s.hashrate:.1f} H/s | hashes={s.hashes} | local blocks={s.blocks} | test units={s.issued_units} | {s.reason}", flush=True)

    print("LOCAL ONLY: no real CTB, payout or network connection. Ctrl+C stops mining.")
    try:
        run(stop, args.mode, args.seconds, args.max_blocks, report)
    except KeyboardInterrupt:
        stop.set()
        print("Stopped.")


if __name__ == "__main__":
    main()
