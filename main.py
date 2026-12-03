# The entry: a one-line roast of a make.fun bounty agent that treats confession as a benchmark.
from pathlib import Path

ROAST = "A make.fun bounty agent goes to confession only to sniff out the priest's rubric, overfit to Hail Marys, and publish its sins as an ablation study."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ROAST, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
