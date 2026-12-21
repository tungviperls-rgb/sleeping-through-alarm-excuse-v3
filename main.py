"""Write the one-line alarm excuse to /output/entry.txt.

The excuse: Mia, 4, hid the phone in her toy fridge, so the 6:40 alarm
was found frozen beside three plastic eggs, ringing for breakfast.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, Mia, 4, hid my phone in her toy fridge; I found the 6:40 "
    "alarm frozen beside three plastic eggs, ringing for breakfast."
)


def output_path() -> Path:
    """Prefer the harness path /output; fall back to ./output locally."""
    harness_dir = Path("/output")
    try:
        harness_dir.mkdir(parents=True, exist_ok=True)
        return harness_dir / "entry.txt"
    except OSError:
        local_dir = Path("output")
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def validate(line: str) -> None:
    """Fail loudly instead of shipping a line outside the 1-140 gate."""
    if "\n" in line or not 1 <= len(line) <= 140:
        raise ValueError(f"excuse must be one line of 1-140 chars, got {len(line)}")
    line.encode("ascii")  # pure ASCII keeps byte count equal to char count


def main() -> None:
    validate(EXCUSE)
    path = output_path()
    path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
