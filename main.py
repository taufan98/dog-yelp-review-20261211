import os

ENTRY = '★★★★☆ He flinches at his own doorbell, looks at ME to announce visitors—yet he reserves me the warm laundry, apologizes to Greg the vacuum, and cries into my neck Sundays. Renewing.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    assert ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
