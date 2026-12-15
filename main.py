#!/usr/bin/env python3
"""Writes the reusable Elias image formula to /output/entry.txt."""
import os

ENTRY = """ELIAS LOCK:paste verbatim;[slots] only.
FACE:Elias,68,keeper;long oval L:W1.35,square jaw;deep grey-green eyes,spacing=1eye-W,white brows,left nick;long nose bent right8°,bulbous tip;thin lips=.45face-W,left corner down;tan skin,crow's-feet,deep folds,left-cheek spots;M-hairline salt-pepper,forked beard-sternum,moustache>lip.
STYLE/LIGHT:matte gouache storybook,dry-brush grain,no photo/gloss;slate#3A4A5A ochre#C98A2E bone crimson≤5%;dawn key right 4500K soft,sea rim left,60:40 warm:cool,slate shadows.
TEMPLATE:[FACE]+[STYLE/LIGHT]+[POSE=3/4 stand,gaze camera]+[WARDROBE=ochre oilskin,crimson scarf]+[CAMERA=50mm eye-level waist-up]+[SCENE];new cast=swap FACE only,slots keep ratios/light.
SCENES:1)lighthouse stairs,lantern up 2)storm pier,waves,scarf whipping 3)kitchen,kettle steam—same nose/beard/eyes/coat.
CHECK pass/fail:eye spacing?brow nick+beard fork?nose bend?5-finger hands?key right/rim left?no purple/teal creep?matte grain,no noise?FAIL→regen,boost lock,cut variation."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
