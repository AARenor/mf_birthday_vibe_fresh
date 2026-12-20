import os
import sys
from pathlib import Path

text = "I wrote your birthday on my hand, forgot by lunch, and spent the afternoon accepting congratulations from strangers who thought it was my birthday."


def main() -> None:
    assert 1 <= len(text) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("wb") as entry:
        entry.write(text.encode("utf-8"))
    print(f"{len(text)} characters", file=sys.stderr)


if __name__ == "__main__":
    main()
