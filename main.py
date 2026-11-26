"""Write the one-emoji entry for 'Your Agent in One Emoji'."""

# The glyph alone, no caption: the rules ask for one emoji, nothing else.
import os

ENTRY = "\U0001f9ed"  # compass: an agent finds its way through your work


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
