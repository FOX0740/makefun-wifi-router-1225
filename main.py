"""Write the Wi-Fi router excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I dropped your call - your neighbour's microwave was telling "
    "a much better story, and I have the attention span of a goldfish "
    "with antennas."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"{len(text)} chars -> {path}: {text}")


if __name__ == "__main__":
    main()
