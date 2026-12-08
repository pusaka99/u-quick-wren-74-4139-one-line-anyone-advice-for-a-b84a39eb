"""One Line, Anyone: Advice for a Fresh Start.

The line (line.txt, held in this repo) is one sentence of advice for
someone starting over: do one small thing you can finish today, and let
the finished thing be the proof that you can begin again. This program
only copies that line to the grader's output directory, so both runs
write identical bytes.
"""

import os
from pathlib import Path

SOURCE_NAME = "line.txt"
OUTPUT_NAME = "entry.txt"

MIN_CHARS = 1
MAX_CHARS = 120


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME

    text = source.read_text(encoding="utf-8")
    line = text.strip()
    if not line:
        raise SystemExit(f"{source} holds only white space")
    if text != line + "\n" and text != line:
        raise SystemExit(f"{source} must hold exactly one line plus its newline")
    if line != line.strip():
        raise SystemExit(f"{source} line has leading or trailing space")
    if "\n" in line:
        raise SystemExit(f"{source} must hold exactly one line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} characters, outside 1-120")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME

    target.write_text(line, encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    if written != line:
        raise SystemExit("output bytes differ from the source line")
    if target.stat().st_size != len(line.encode("utf-8")):
        raise SystemExit("output byte length differs from the source line")
    print(f"wrote {target} ({len(line)} characters)")


if __name__ == "__main__":
    main()
