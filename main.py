"""A tiny confession, professionally formatted."""

from pathlib import Path

EXCUSE = "I wrote 400 lines of config to print Hello World; the other 399 are feature flags in case the world says no."
OUTPUT_FILE = Path("/output/entry.txt")


def deliver(line: str) -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    deliver(EXCUSE)
