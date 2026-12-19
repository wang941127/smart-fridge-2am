"""Smart fridge group-chat line entry for a make.fun bounty."""

import os

MESSAGE = (
    "Family update: fourth 2 AM opening tonight—the leftover noodles "
    "you keep staring at in my cold glow have requested a restraining "
    "order and witness protection."
)
CAP = 180


def emit() -> None:
    """Write the fridge's one sentence where the judge reads it."""
    assert MESSAGE.strip() == MESSAGE and "  " not in MESSAGE
    assert "\n" not in MESSAGE and "\r" not in MESSAGE
    assert len(MESSAGE) <= CAP, len(MESSAGE)
    assert MESSAGE.startswith("Family update:")
    assert "fourth 2 AM" in MESSAGE and MESSAGE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    emit()
