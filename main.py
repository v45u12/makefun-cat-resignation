import os

TEXT = (
    "Dear Human, I hereby resign: 6 a.m. yowling was unpaid overtime, "
    "the litter box was understaffed, and you sit in my "
    "sunbeam. — Management"
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
