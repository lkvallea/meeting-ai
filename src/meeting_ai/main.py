from __future__ import annotations

from dotenv import load_dotenv
load_dotenv()
import sys
from pathlib import Path

from meeting_ai.runners.run_any import run_any
from meeting_ai.runners.media import print_result  


def main() -> None:
    if len(sys.argv) < 2:
        print("❌ Missing input file.")
        print("Usage: python -m meeting_ai.main <input_path> <output_dir>")
        return
    input_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) >= 3 else "out"
    if not Path(input_path).exists():
        print(f"❌ Input file not found: {input_path}")
        return
    result = run_any(input_path, out_dir=output_dir)
    print_result(result)


if __name__ == "__main__":
    main()
