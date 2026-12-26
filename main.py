"""make.fun entry: What an Empty Coffee Cup Would Text You at 3 PM.

One witty text message (max 160 chars) from an empty desk mug at 3 PM,
empty since noon and done being polite, begging for an afternoon refill.
"""

import os
import tempfile
from pathlib import Path

LINE = (
    "3:02 PM. Mug here. Empty since noon. Done being polite, wearing "
    "your ring stain. Refill me now or I tell the desk plant you "
    "called decaf 'coffee for cowards.'"
)


def main() -> None:
    count = len(LINE)
    if not 1 <= count <= 160:
        raise ValueError(f"LINE must be 1-160 chars, got {count}")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("LINE must be a single trimmed line")

    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_name, 0o644)  # mkstemp is 0600; grader reads as another user
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise

    print(LINE)
    print(count)


if __name__ == "__main__":
    main()
