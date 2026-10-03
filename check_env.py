import argparse
from pathlib import Path
import re


ASSIGNMENT = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=")


def read_keys(path):
    with Path(path).open(encoding="utf-8-sig") as lines:
        keys = set()
        for line in lines:
            match = ASSIGNMENT.match(line)
            if match:
                keys.add(match.group(1))
        return keys


def main():
    parser = argparse.ArgumentParser(description="Compare keys in two dotenv files.")
    parser.add_argument("template", nargs="?", default=".env.example")
    parser.add_argument("environment", nargs="?", default=".env")
    args = parser.parse_args()

    try:
        expected = read_keys(args.template)
        actual = read_keys(args.environment)
    except (OSError, UnicodeError) as error:
        parser.exit(2, f"{error}\n")

    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing:
        print("Missing keys: " + ", ".join(missing))
    else:
        print("All template keys are present.")
    if extra:
        print("Additional keys: " + ", ".join(extra))
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
