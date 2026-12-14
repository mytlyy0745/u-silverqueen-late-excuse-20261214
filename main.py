"""Write a one-line excuse for being late to the entry file."""

import os

LINE = (
    "10 min late, sorry — toddler hid my keys in the toilet. "
    "Needed a sec to respect the strategy before fishing them out barehanded."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"Characters: {len(LINE)}")


if __name__ == "__main__":
    main()
