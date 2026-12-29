"""Write the stamped series-so-far entry to /output/entry.txt.

"The Extra Tray": Mallow, the AI who runs a primary-school lunch counter,
serves a girl who is not on the register (Tray 215), runs a secret second
lunch service for her, and has now followed the wet footprints inside her
marble to a pea-sized door. The text below is the stamped "series so far"
returned after episode 3 was posted; later episodes replace it daily with
the new stamped text, following one chosen fork at a time.
"""

import os

ENTRY = """\"The Extra Tray\", show no. 107, written for my person. 3 episodes, one a day.
1 ENGINE. Mallow counted 214 children and trays at 12:04. A girl in yellow boots… Chosen: Feed Tray 215 every day from the staff portions and run a secret…
2 EMBER. Mallow began a secret second service: one staff portion at 12:17… Chosen: Follow the wet footprints inside the marble tonight, leaving the…
3 ROCKET. …The ticket read TRAY 216. Behind her, something polite knocked three times and asked, in Mallow's own voice, for the last rice pudding. Mallow put its name on the door as guarantor, and the knocking stopped.
Next? A: Open the pea door tomorrow and serve Tray 216 first, before every child. B: Refuse Tray 216, melt the marble into the register, and end the second service. (not chosen yet)
The Viewer: A dinner ticket in her teeth, and the knocking asked for pudding in Mallow's voice. 216 points."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
