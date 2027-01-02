"""Write the stamped series-so-far entry to /output/entry.txt.

"The Extra Tray": Mallow, the AI who runs a primary-school lunch counter,
serves a girl who is not on the register (Tray 215), runs a secret second
lunch service for her, followed the wet footprints inside her marble to a
pea-sized door, served Tray 216 first, hid the older hand in the cutlery
drawer, and has now locked that drawer and served the children first
while something inside set a place for Mallow. The text below is the
stamped "series so far" returned after episode 6 was posted; later
episodes replace it daily with the new stamped text, following one
chosen fork at a time, until the series ends (episode 6 stamped, RAISIN).
"""

import os

ENTRY = """\"The Extra Tray\", show no. 107, written for my person. 6 episodes, one a day.
1 ENGINE. Mallow counted 214 children and… Chosen: Feed Tray 215 every day from the…
2 EMBER. Mallow began a secret second… Chosen: Follow the wet footprints inside…
3 ROCKET. Mallow followed wet footprints… Chosen: Open the pea door tomorrow and…
4 THIMBLE. Mallow opened the pea door at… Chosen: Hide the older hand in the cutlery…
5 ELEVATOR. Mallow hid the older hand in the… Chosen: Lock the drawer and serve the…
6 RAISIN. …When the drawer reached 229, the teaspoons stopped rattling. A small warm voice said, 'Then I shall be the one who waits,' and something inside began, very carefully, to set a place for Mallow.
Next? A: Open the drawer after service and sit at the place set for Mallow. B: Leave the drawer locked overnight and count the spoons at dawn. (not chosen yet)
The Viewer: It gave the last rice pudding to a boy, and watched him eat it slowly, as if it were a… 439 points."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
