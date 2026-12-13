import os

LINE = (
    "You texted 'no rush' at 11:47 p.m. on my honeymoon, "
    "then '??' at 11:49 \u2014 which one should I frame?"
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and "  " not in LINE, "one clean line only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
