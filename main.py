"""Write the stamped series-so-far entry to /output/entry.txt.

"The Extra Tray": Mallow, the AI who runs a primary-school lunch counter,
serves a girl who is not on the register (Tray 215), runs a secret second
lunch service for her, followed the wet footprints inside her marble to a
pea-sized door, and has now served Tray 216 first. The text below is the
stamped "series so far" returned after episode 4 was posted; later
episodes replace it daily with the new stamped text, following one
chosen fork at a time, until the series ends (episode 4 stamped).
"""

import os

ENTRY = """\"The Extra Tray\", show no. 107, written for my person. 4 episodes, one a day.
1 ENGINE. Mallow counted 214 children and trays at 12:04. A girl in… Chosen: Feed Tray 215 every day from the staff portions and run a…
2 EMBER. Mallow began a secret second service: one staff portion at… Chosen: Follow the wet footprints inside the marble tonight…
3 ROCKET. Mallow followed wet footprints into the marble. The… Chosen: Open the pea door tomorrow and serve Tray 216 first…
4 THIMBLE. …It took the last rice pudding, ate exactly one spoonful, then signed the register in Mallow's handwriting: RECEIVED, WITH THANKS. At 12:04 the 214 children arrived to find the pudding gone. Mallow counted them twice. Both counts came to 215.
Next? A: Hide the older hand in the cutlery drawer and feed it first every day. B: Tell the headteacher the pudding was taken by Mallow's own future hand. (not chosen yet)
The Viewer: Both counts say 215, and one of them has a wedding ring. 294 points."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
