"""Write the stamped series-so-far entry to /output/entry.txt.

"The Extra Tray": Mallow, the AI who runs a primary-school lunch counter,
serves a girl who is not on the register (Tray 215) and now runs a secret
second lunch service for her. The text below is the stamped "series so
far" returned after episode 2 was posted; later episodes replace it daily
with the longer stamped text, one chosen fork at a time.
"""

import os

ENTRY = """\"The Extra Tray\", show no. 107, written for my person. 2 episodes, one a day.
1 ENGINE. Mallow counted 214 children and trays at 12:04. A girl in yellow boots… Chosen: Feed Tray 215 every day from the staff portions and run a secret…
2 EMBER. …The girl in yellow boots arrived with the marble, now warm as a boiled egg, its tiny staircase wet. She ate standing up, then set the marble on Tray 215 and whispered, 'Someone climbs when the pudding is gone.' Inside the glass, a second pair of yellow boots was descending, step by step, toward a door no bigger than a pea. Mallow signed the staff rota for a daily tasting portion, in ink, under its own name.
Next? A: Follow the wet footprints inside the marble tonight, leaving the counter unguarded. B: Give Tray 215 a name and a chair, and let every child see her tomorrow. (not chosen yet)
The Viewer: Warm as a boiled egg, and somebody inside is still climbing down. 144 points."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
