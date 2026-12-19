import os

LINE = "Family update: fourth 2 AM opening tonight—the leftover noodles you keep staring at in my cold glow have requested a restraining order and witness protection."
MAX_CHARS = 180


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    assert "fourth 2 AM" in LINE and LINE.endswith("."), "line must name the fourth 2 AM opening as one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
