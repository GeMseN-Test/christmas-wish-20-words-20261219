import os
import re

WISH = (
    "May your husband ask you to dance this Christmas and leave his cane "
    "against the piano for a second song."
)


def main():
    wish = " ".join(WISH.split())
    words = re.findall(r"[A-Za-z']+", wish)
    assert len(words) == 20, (len(words), words)
    assert "Christmas" in words
    assert len({w.lower() for w in words}) == 20, words
    assert 1 <= len(wish) <= 500, len(wish)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(wish)


if __name__ == "__main__":
    main()
