"""One-line Yelp review of living with its owner, from the dog's POV.

Craft notes: the rating and the doorbell joke land up front (the dog has
been outsourced the job of announcing visitors), then the review earns its
four stars with household-specific evidence -- the warm laundry reserved
for the dog, Greg the vacuum who gets apologized to, and the Sunday
neck-crying -- before the one-word lease verdict: "Renewing."
"""

import os

ENTRY = '★★★★☆ He flinches at his own doorbell, looks at ME to announce visitors—yet he reserves me the warm laundry, apologizes to Greg the vacuum, and cries into my neck Sundays. Renewing.'


def main() -> None:
    # Gate: UTF-8 text of 1-199 characters, one line, not only whitespace.
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
