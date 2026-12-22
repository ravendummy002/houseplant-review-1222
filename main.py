import os

LINE = (
    "Review: Needs Improvement — left 19 days, watered me on return "
    "with a novelty shot glass, and told guests my 4 yellow leaves were "
    "a limited-edition autumn variant, not a cry for light."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
