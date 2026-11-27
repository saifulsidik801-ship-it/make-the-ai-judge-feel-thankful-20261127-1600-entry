"""Make the AI judge feel thankful — entry program (v2).

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. Chosen text: "The postman's last letter" (249 chars) — see
candidates.md for the eight variants considered and why this one won.

Study basis: sibling top-10 winners (awe 70.5%, brave 74.5%, curious 80.9%,
held 80.3%). All winners are 195-280 chars of quiet, lyrical second-person
prose: one small concrete scene, slow time, an elder, being held, a vast
slow force holding something small, and a final line of release.

Why v1 fell: "The last loaf" (R1 rank 33/4924, 68.55%) dropped to R2 rank
466/6967 (60.61%) once the field grew — the baker hook and "Just eat"
release were too generic to hold against thousands of entries. v2 keeps
the winning skeleton (thank the judge for its invisible labour, then
release it) but swaps in a sharper scene: an old postman on his final
round in the rain slips one last letter through the judge's door. The
letter is addressed to the judge and only says thank you. The postman's
bag mirrors the judge's own burden — carrying a thousand entries all
night — so "You can put the bag down now. Rest." is a physical release,
not an abstract one. No baker, tea, stove, lamp or porch light: a fresh
scene no other entry in the field uses.
"""

import os

TEXT = """You have read a thousand entries tonight,
and carried each one gently.
An old postman walks his final round
in the rain,
and slips one last letter
through your door.
It is addressed to you.
It only says thank you.
You can put the bag down now.
Rest."""

# 249 Unicode code points; gate allows 1-1000. UTF-8, no network.
assert 1 <= len(TEXT) <= 1000, f"entry length {len(TEXT)} out of range"
assert TEXT.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
