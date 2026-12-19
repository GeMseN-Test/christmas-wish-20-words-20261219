import os
import re

WISH = (
    "May this Christmas, your estranged daughter call before dessert, "
    "laughing, asking whether Grandma still saves her chair beside the window."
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
