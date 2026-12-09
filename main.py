from pathlib import Path

LAZY = "I was going to write a funnier line, but that sounded like a whole thing."


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LAZY, encoding="utf-8")


if __name__ == "__main__":
    emit()
