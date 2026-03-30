import argparse
from datetime import datetime, timezone


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Command line greeting")
    parser.add_argument("--name", default="Geek", help="Your name (default: Geek)")
    parser.add_argument(
        "--times",
        type=int,
        default=1,
        help="How many times to greet (default: 1, min: 1)",
    )
    parser.add_argument(
        "--upper",
        action="store_true",
        help="Convert output to uppercase",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.times < 1:
        raise SystemExit("--times must be >= 1")

    now = datetime.now(timezone.utc).astimezone()
    base = f"Hello, {args.name}! ({now.strftime('%Y-%m-%d %H:%M:%S')})"
    msg = base.upper() if args.upper else base

    for i in range(args.times):
        if i:
            print()
        print(msg)


if __name__ == "__main__":
    main()

