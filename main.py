import os
from pathlib import Path

ENTRY = "I read terms and conditions - every word, every time, and I agree clause 14.2."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
