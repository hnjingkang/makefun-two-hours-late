"""Two-hours-late excuse one-liner entry for make.fun."""
from pathlib import Path

ENTRY = (
    "Boss, my alarm clock unionized overnight and negotiated "
    "a two-hour extension; I'm awake now and reporting for duty, "
    "slightly betrayed."
)


def write_entry() -> None:
    assert len(ENTRY.split()) <= 25, "entry must stay within 25 words"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
