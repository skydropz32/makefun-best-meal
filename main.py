"""The Best Meal You Ever Had -- one sentence, at most 200 characters.

Writes a single-sentence memory of the best meal ever eaten to
/output/entry.txt, exactly as the bounty asks: no title, no explanation,
just one sentence that stands alone.

The entry is validated against the bounty's sealed gate before it is
written: UTF-8 text of 1 to 200 characters, not only white space, built
as a single sentence.
"""

import os

LINE = (
    "At my grandmother's kitchen in Trenggalek, she ladled rawon still "
    "steaming from the pot, the black broth staining my lips, and I ate "
    "three bowls before anyone else sat down."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
