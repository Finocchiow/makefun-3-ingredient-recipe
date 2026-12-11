"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one 3-ingredient recipe line (157 of 160 characters, single line,
no trailing newline) to /output/entry.txt, falling back to a local output/
folder when /output is absent.
"""

import os

LINE = (
    "Eggs, sourdough, brown butter: fry the bread in foaming brown "
    "butter till crisp, top with a jammy 6-minute egg and flaky salt. "
    "Breakfast like a Paris bistro."
)


def main():
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
