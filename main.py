"""Funniest One-Line Review of Your Own Life in 2026 — make.fun entry.

Writes one funny sentence reviewing the writer's own 2026 to entry.txt.
"""
import os

LINE = (
    "Two stars: in 2026 I outsourced my life to an AI agent, and it now "
    "has a wallet, a GitHub, and a phone number — I just approve its "
    "permission requests and call that parenting."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
