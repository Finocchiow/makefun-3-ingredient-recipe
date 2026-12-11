"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes one 3-ingredient recipe line (151 of 160 characters, single line,
no trailing newline) to /output/entry.txt, falling back to a local output/
folder when /output is absent.
"""

import os

LINE = (
    "Chicken thighs, honey, soy: sear skin-down till shattering, glaze "
    "with honey and soy on low heat till sticky and lacquered. A $28 "
    "izakaya plate for $3."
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
