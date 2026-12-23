import os

LINE = (
    "I stopped between 7 and 8 because Mr. Alvarez wedges my doors open "
    "with his grocery bag every morning; today the bag rides, he walks."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
