import os
from pathlib import Path

LINE = "Fifth snooze, noted. I told your 9 AM you died peacefully in your sleep; the blanket sends its condolences."

def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
