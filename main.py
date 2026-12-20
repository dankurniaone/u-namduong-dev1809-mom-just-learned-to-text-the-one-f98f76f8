import os
from pathlib import Path

ENTRY = "Sunday is 5 now, I edited it by accident. If you find the old 6 under this message, do NOT obey the old 6. -Mom"


def output_dirs():
    """Collect candidate output directories, env override first."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.extend([Path("/output"), Path("./output")])
    return targets


def main():
    # Gate is 120 chars; this line is deliberately under it.
    assert len(ENTRY) <= 120, f"entry too long: {len(ENTRY)}"
    targets = output_dirs()

    seen = set()
    for directory in targets:
        key = str(directory)
        if key in seen:
            continue
        seen.add(key)
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")
        except Exception:
            pass


if __name__ == "__main__":
    main()
