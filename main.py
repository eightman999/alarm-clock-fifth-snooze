import os
from pathlib import Path

LINE = "Fifth snooze. Fine. I have told the meeting you are 'on your way' and told your bed the truth: you live here now."

def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
