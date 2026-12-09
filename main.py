"""Your Cat's One-Line Review of Your Life Choices — make.fun bounty entry."""

import os

ENTRY = """You traded sleep for a glowing rectangle, call instant noodles dinner, and still expect respect — I knock things off tables with more planning than your life has."""


def main():
    if not ENTRY.strip():
        raise SystemExit("empty entry")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print(ENTRY)
    print("done:", target, f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
