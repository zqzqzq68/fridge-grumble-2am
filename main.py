"""One-line fridge complaint for the make.fun 2 AM bounty.

Writes the single entry line (123 characters, under the 139 limit)
to /output/entry.txt, creating the output directory if needed.
"""

import os

LINE = (
    "2 AM inventory: three pickles, a lime fossil, soup from March, "
    "and you—barefoot, lit like a raccoon, hoping cheese appears."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
