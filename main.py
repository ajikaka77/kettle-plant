"""Drama Queen Houseplant — make.fun entry.

Writes the plant's single dramatic line about neglect to entry.txt.
"""

import os

LINE = (
    "You boil the kettle for tea six times a day and walk straight past me — "
    "one cup is all I asked, and I'd have kept it green."
)

def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
