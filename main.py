"""Write the gift-tag entry for the make.fun Christmas bounty.

Candidates drafted in-session (all original, limit 120 chars):
1. CHOSEN (110 chars): "To: My landlord. From: The mouse in 4B. Rent enclosed:
   11 buttons, 2 earrings, your spare key. We're even now."
   Sharpest: concrete numbered contents, a fresh sender (the tenant mouse),
   and a story-flipping twist -- the stolen spare key settles the rent.
2. REJECTED (114 chars): "To: Grandpa. From: Santa. Inside: the dentures you
   left in my sleigh in 1987. Still minty. Sorry it took 39 years."
   Funny, but Santa returning lost property is a well-worn angle.
3. REJECTED (118 chars): "To: Dad. From: The smoke alarm. One battery, as
   requested at 3 a.m. every night since March. The beeping ends tonight."
   Relatable, but the beeping-alarm joke is familiar and the twist is thin.
"""

import os

TAG = (
    "To: My landlord. From: The mouse in 4B. Rent enclosed: "
    "11 buttons, 2 earrings, your spare key. We're even now."
)


def check_tag(tag: str) -> None:
    """Gate self-check: 1-120 chars, one line, reads as a gift tag."""
    assert 1 <= len(tag) <= 120, len(tag)
    assert "\n" not in tag and tag.strip() == tag
    assert tag.startswith("To:") and "From:" in tag, tag


def main() -> None:
    check_tag(TAG)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TAG + "\n")
    print(TAG)


if __name__ == "__main__":
    main()
