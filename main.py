"""Write the stored cold-email formula to the grader output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().with_name("entry.txt")
    # Gate guard: the stored text must stay valid UTF-8 within 1..1000 chars.
    text = source.read_bytes().decode("utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("entry.txt must be 1..1000 non-blank characters")
    # An empty env var means "unset": fall back to the grader's /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.txt")


if __name__ == "__main__":
    main()
