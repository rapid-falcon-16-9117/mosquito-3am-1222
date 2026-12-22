"""Write the mosquito's 3 a.m. one-liner to entry.txt."""

import os

LINE = (
    "3:13am dave: headboard corner, bit your neck twice. "
    "you slapped yourself both times. see you 3:14."
)


def main() -> None:
    # Gate self-check: entry.txt must be 1-100 characters, not only whitespace.
    if not 1 <= len(LINE) <= 100 or not LINE.strip():
        raise ValueError(f"line length {len(LINE)} outside 1-100 characters")
    os.umask(0o022)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
