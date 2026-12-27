import os

NOTE = (
    "Priya, my fault: Marcus claimed me broken for $200 on Monday, "
    "so at 6:30 I rang for insurer Ms Rao "
    "and Marcus became Exhibit A."
)


def main():
    assert 1 <= len(NOTE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
