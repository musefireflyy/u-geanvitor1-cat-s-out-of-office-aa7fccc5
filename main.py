import os

# The cat has claimed the keyboard; the auto-reply below is final.
LINE = (
    "Out of office: my human is on vacation, so I am sleeping on the "
    "keyboard until the snacks return — urgent matters may be meowed "
    "at the closed door."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
