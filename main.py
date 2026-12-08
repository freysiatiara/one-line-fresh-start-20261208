"""Write the one-line fresh-start advice entry to /output/entry.txt."""

import os

ENTRY = (
    "Starting over, gently make one corner tidy today, sit there a minute, "
    "and let that small proof say: you still can."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry must be 1-120 non-blank characters")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
