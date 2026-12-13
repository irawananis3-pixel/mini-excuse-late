import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my alarm, my bus, and my dignity all pressed snooze, "
    "then the only shirt that fits needed a button sewn by a man who "
    "cannot sew. That man is me. I am the delay."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
