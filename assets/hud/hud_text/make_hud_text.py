"""HUD text images in the game's 5x7 pixel font (same font as the menu buttons).

Output (transparent PNGs, crisp pixels, no anti-aliasing):
    hud_text/labels/score.png level.png time.png lives.png power.png   label colour, 2x
    hud_text/big/0.png .. 9.png colon.png dot.png s.png                value colour, 4x
    hud_text/small/0.png .. 9.png colon.png dot.png s.png              value colour, 2x

Every glyph in a size has the same height (7 font pixels), so glyphs line up
on the same y. Digits are all the same width (monospaced) so numbers don't
jiggle when they change.
"""
import os
import sys

from PIL import Image

LABEL = (150, 112, 160)     # SCORE / LEVEL / TIME / LIVES / POWER
VALUE = (206, 176, 244)     # numbers (Pac-Man lavender)
PANEL = (31, 18, 35)        # panel background (preview only)

FONT = {
    # letters - same shapes as the menu buttons
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    # digits (dotted zero, like the example)
    "0": [".###.", "#...#", "#...#", "#.#.#", "#...#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": ["..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    # symbols
    ":": [".", "#", ".", ".", ".", "#", "."],
    ".": [".", ".", ".", ".", ".", ".", "#"],
    "s": [".....", ".....", ".####", "#....", ".###.", "....#", "####."],
}
FILE_NAME = {":": "colon", ".": "dot", "s": "s"}


def glyph_image(ch, color, scale):
    rows = FONT[ch]
    w, h = len(rows[0]), len(rows)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, v in enumerate(row):
            if v == "#":
                im.putpixel((x, y), (*color, 255))
    return im.resize((w * scale, h * scale), Image.NEAREST)


def word_image(word, color, scale, gap=2):
    glyphs = [FONT[c] for c in word]
    w = sum(len(g[0]) for g in glyphs) + gap * (len(glyphs) - 1)
    im = Image.new("RGBA", (w, 7), (0, 0, 0, 0))
    x = 0
    for g in glyphs:
        for y, row in enumerate(g):
            for k, v in enumerate(row):
                if v == "#":
                    im.putpixel((x + k, y), (*color, 255))
        x += len(g[0]) + gap
    return im.resize((w * scale, 7 * scale), Image.NEAREST)


def compose(text, folder_imgs, gap):
    """Same logic you'd use in pygame: glyphs side by side with a fixed gap."""
    imgs = [folder_imgs[c] for c in text]
    w = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new("RGBA", (w, imgs[0].height), (0, 0, 0, 0))
    x = 0
    for i in imgs:
        out.alpha_composite(i, (x, 0))
        x += i.width + gap
    return out


if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "hud_text"
    for sub in ("labels", "big", "small"):
        os.makedirs(os.path.join(root, sub), exist_ok=True)
    labels = {}
    for word in ("SCORE", "LEVEL", "TIME", "LIVES", "POWER"):
        im = word_image(word, LABEL, 2)
        im.save(os.path.join(root, "labels", word.lower() + ".png"))
        labels[word] = im
    sets = {}
    for sub, scale in (("big", 4), ("small", 2)):
        sets[sub] = {}
        for ch in "0123456789:.s":
            im = glyph_image(ch, VALUE, scale)
            im.save(os.path.join(root, sub, FILE_NAME.get(ch, ch) + ".png"))
            sets[sub][ch] = im
    print("labels:", {k: v.size for k, v in labels.items()})
    print("big digit", sets["big"]["0"].size, "big colon", sets["big"][":"].size,
          "| small digit", sets["small"]["0"].size)
