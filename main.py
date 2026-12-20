#!/usr/bin/env python3
"""One Packet, One Genius Upgrade entry: writes the champion sentence."""
import os

CHAMPION = (
    "Crisp 40g of diced pancetta for 4 minutes and toss the noodles through "
    "its fat, now glossy, salty and edged with caramelised pork crunch."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "output.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(CHAMPION + "\n")
    # Read-back guard: written text must equal the champion, one sentence, <=180 chars.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read().strip()
    assert written == CHAMPION, "entry.txt does not match champion sentence"
    assert len(written) <= 180, "entry exceeds 180 characters"
    assert written.count(".") == 1 and written.endswith("."), "entry is not one sentence"
    print(CHAMPION)


if __name__ == "__main__":
    main()
