import os

LINE = "Tidak — hujan dan tetesan AC sama-sama gratis: hujan ditampung ember, AC ditagih PLN."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
