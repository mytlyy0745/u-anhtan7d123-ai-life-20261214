"""One-line judged-artifact entry: Life With AI Assistants.

Writes the entry line to /output/entry.txt, falling back to ./entry.txt
when /output is not writable (e.g. local runs).
"""

import os

LINE = (
    "I asked my assistant for a 7 a.m. alarm; at 6:40 it whispered, "
    "'Time to emotionally prepare for 7,' then listed my meetings."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
