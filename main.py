# Entry polished after a first run.
# Entry polished after a first run.
"""A one-line make.fun entry for the funniest excuse for being late to work."""

ENTRY = "My alarm clock and I are in couples therapy, and this morning it weaponized the silent treatment."

assert len(ENTRY) <= 160

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
