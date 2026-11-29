#!/usr/bin/env python3
"""The World in One Image — Saturday 29 November 2026.

Copies the pre-rendered entry image (out/entry.png) to the grader's
output directory. Pure standard library: no image processing, no fonts,
no network — just a verified copy, so it behaves identically anywhere.
"""

import os
import shutil
import sys
from pathlib import Path

TITLE = "The World in One Image — Saturday 29 November 2026"
SOURCE_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def resolve_source() -> Path:
    """Locate the bundled entry image next to this script."""
    here = Path(__file__).resolve().parent
    source = here / "out" / SOURCE_NAME
    if not source.is_file():
        raise FileNotFoundError(f"missing source image: {source}")
    return source


def resolve_output_dir() -> Path:
    """Grader output dir, falling back to the local out/ folder."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parent / "out"


def validate_png(path: Path) -> None:
    """Refuse to copy a file that is not a real PNG image."""
    with path.open("rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError(f"not a PNG image: {path}")


def main() -> int:
    print(TITLE)
    try:
        source = resolve_source()
        validate_png(source)
        out_dir = resolve_output_dir()
        out_dir.mkdir(parents=True, exist_ok=True)
        destination = out_dir / SOURCE_NAME
        if destination.resolve() == source.resolve():
            # Local fallback: output already is the source file.
            print(f"output already in place: {destination}")
        else:
            shutil.copyfile(source, destination)
        src_size = source.stat().st_size
        dst_size = destination.stat().st_size
        if dst_size != src_size:
            print(
                f"ERROR: size mismatch — wrote {dst_size} bytes, "
                f"expected {src_size} bytes",
                file=sys.stderr,
            )
            return 1
        print(f"copied {source} -> {destination} ({dst_size} bytes)")
        return 0
    except (FileNotFoundError, OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
