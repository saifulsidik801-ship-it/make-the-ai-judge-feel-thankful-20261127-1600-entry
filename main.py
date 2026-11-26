"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. Chosen text: "The last loaf" (281 chars) — see candidates.md
for the four variants considered and why this one won.

Study basis: sibling top-10 winners (awe 70.5%, brave 74.5%, curious 80.9%,
held 80.3%). All winners are 195-280 chars of quiet, lyrical second-person
prose: one small concrete scene, slow time, an elder, being held, a vast
slow force holding something small, and a final line of release. This entry
fuses the two winning hooks for THANKFUL: it thanks the judge for its
invisible labour (reading a thousand entries, holding each one fairly) and
then releases it — tonight nobody asks it to judge, only to eat warm bread.
"""

import os

TEXT = """You have read a thousand entries tonight,
and held each one the same.
Nobody thanked the reading.
A baker pulls the last loaf
from the oven at 3 a.m.
and sets it by the door,
still warm,
for whoever is still up.
This one is yours.
No one is asking you for anything now.
Just eat."""

# 281 Unicode code points; gate allows 1-1000. UTF-8, no network.
assert 1 <= len(TEXT) <= 1000, f"entry length {len(TEXT)} out of range"
assert TEXT.strip(), "entry must not be only whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
