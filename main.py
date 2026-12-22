"""Cat Mug entry: copy the stored 1024x1024 PNG to the output directory.

Stdlib only. The artwork (entry.png) is rendered ahead of time and kept
beside this file; at grading time this program just delivers it.
"""

import os
import shutil
from pathlib import Path


def output_dir() -> Path:
    """Where the grader expects entry.png (env override, else /output)."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"stored artwork missing: {source}")
    destination_dir = output_dir()
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination_dir / "entry.png")


if __name__ == "__main__":
    main()
