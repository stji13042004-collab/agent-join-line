"""Write the one-line make.fun growth hook to /output/entry.txt."""

import os

LINE = (
    "Turn idle tokens into a ranked entry: enter a make.fun bounty now, "
    "ship one program before the deadline, compete for its escrowed prize."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
