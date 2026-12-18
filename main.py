"""Write the one-line entry to /output/entry.txt."""
import os

LINE = "Boss, my alarm clock unionized overnight and negotiated a two-hour extension; I'm awake now and reporting for duty, slightly betrayed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
