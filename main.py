#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. -- make.fun bounty entry (v3).

The program draws the scene itself, with Pillow only, and writes one
image, entry.png, into the output directory.

The scene, in words: it is 3 a.m. and the whole house is dark and asleep
except the fridge, which is wide awake -- humming, glowing, judging.
A person in striped pajamas stands barefoot in front of it, one hand on
the open door, squinting into the light, caught in the midnight-snack
standoff: go back to bed, or just one bite. The fridge light is the only
warm light in the cold blue kitchen, so it spills out in a bright pool
across the floor tiles. Inside, the leftovers tell the story: a takeout
box marked "?", a tub glowing faintly green, milk of uncertain age, a
single sad carrot, a pickle jar, a pizza box, eggs. The cat is up too,
of course -- it sits on top of the fridge, wide awake, watching.
A wall clock reads 3:00, the moon hangs in the window, and a thought
bubble above the pajama person says "just one bite..." -- the lie every
midnight snacker tells themselves.

Style: pixel art. The scene is drawn small (320x240) and upscaled 3x
with NEAREST, and all text uses Pillow's built-in default font, so the
program needs no system fonts, no network, no wall clock and no
randomness. Running it twice produces byte-identical output.
"""

import io
import os

from PIL import Image, ImageDraw, ImageFont

# Small canvas, upscaled for a chunky pixel-art look.
W, H = 320, 240
SCALE = 3
OUT_W, OUT_H = W * SCALE, H * SCALE
OUT_NAME = "entry.png"

# Palette.
WALL = (26, 35, 64)          # cold dark-blue kitchen wall
WALL_DARK = (20, 27, 50)
FLOOR = (18, 22, 42)
FLOOR_LINE = (38, 48, 80)
NIGHT_SKY = (10, 14, 34)
MOON = (240, 236, 200)
STAR = (220, 225, 255)
FRIDGE_BODY = (207, 214, 221)  # pale fridge steel
FRIDGE_EDGE = (160, 168, 178)
FRIDGE_INSIDE = (255, 246, 216)  # warm fridge light
FRIDGE_INSIDE_DEEP = (255, 232, 170)
SHELF = (150, 158, 168)
LIGHT_POOL = (232, 214, 138)   # light spilled on the floor
LIGHT_POOL_SOFT = (190, 172, 100)
PAJAMA = (127, 168, 217)
PAJAMA_STRIPE = (91, 132, 184)
SKIN = (232, 185, 138)
HAIR = (74, 50, 38)
CAT = (58, 63, 74)
CAT_EYE = (255, 210, 62)
CAPTION_BG = (8, 10, 22)
CAPTION_FG = (240, 238, 220)
GREEN_GLOW = (140, 220, 120)
GREEN_DARK = (60, 140, 70)
RED = (200, 70, 60)
ORANGE = (230, 140, 50)


def _font():
    return ImageFont.load_default()


def text(d, cx, y, s, fill, anchor="ma"):
    """Draw text centred on x=cx at height y."""
    d.text((cx, y), s, font=_font(), fill=fill, anchor=anchor)


def draw_scene():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    # --- wall and floor -------------------------------------------------
    d.rectangle([0, 0, W, 208], fill=WALL)
    d.rectangle([0, 208, W, H], fill=FLOOR)
    for x in range(0, W, 32):
        d.line([(x, 208), (x - 8, H)], fill=FLOOR_LINE, width=1)
    d.line([(0, 208), (W, 208)], fill=FLOOR_LINE, width=1)
    d.line([(0, 224), (W, 224)], fill=FLOOR_LINE, width=1)

    # --- window, top left: night sky, moon, stars -----------------------
    d.rectangle([6, 8, 64, 64], fill=NIGHT_SKY)
    d.rectangle([6, 8, 64, 64], outline=(90, 100, 140), width=2)
    d.line([(35, 8), (35, 64)], fill=(90, 100, 140), width=2)
    d.line([(6, 36), (64, 36)], fill=(90, 100, 140), width=2)
    d.ellipse([44, 14, 58, 28], fill=MOON)
    d.ellipse([48, 12, 60, 26], fill=NIGHT_SKY)  # crescent bite
    for sx, sy in [(14, 16), (24, 46), (52, 48), (18, 56), (58, 34)]:
        d.point((sx, sy), fill=STAR)
        d.point((sx + 1, sy), fill=STAR)

    # --- wall clock: 3:00 ------------------------------------------------
    d.ellipse([78, 8, 106, 34], fill=(240, 240, 235), outline=(40, 40, 50))
    d.ellipse([91, 20, 93, 22], fill=(40, 40, 50))
    d.line([(92, 21), (92, 12)], fill=(40, 40, 50), width=1)   # to 12
    d.line([(92, 21), (100, 21)], fill=(40, 40, 50), width=1)  # to 3
    text(d, 92, 36, "3:00", fill=(200, 205, 225))

    # --- thought bubble: "just one bite..." ------------------------------
    d.ellipse([58, 52, 152, 74], fill=(245, 245, 240), outline=(30, 30, 40))
    d.ellipse([118, 74, 126, 80], fill=(245, 245, 240))
    d.ellipse([124, 82, 129, 87], fill=(245, 245, 240))
    text(d, 105, 58, "just one bite...", fill=(30, 30, 40))

    # --- fridge body ------------------------------------------------------
    # Body: x 168..262, y 26..208. Freezer on top, fridge below.
    d.rectangle([168, 26, 262, 208], fill=FRIDGE_BODY, outline=FRIDGE_EDGE)
    d.line([(168, 78), (262, 78)], fill=FRIDGE_EDGE, width=2)
    # Interior glow (the door is open, so we see inside).
    d.rectangle([172, 30, 258, 204], fill=FRIDGE_INSIDE)
    d.rectangle([172, 30, 258, 76], fill=FRIDGE_INSIDE_DEEP)
    # Shelves.
    for y in (76, 112, 148, 180):
        d.rectangle([172, y, 258, y + 3], fill=SHELF)

    # --- freezer shelf: frozen pizza box + ice-cream tub ------------------
    d.rectangle([178, 58, 214, 74], fill=(200, 220, 235), outline=(120, 140, 170))
    text(d, 196, 62, "PIZZA", fill=(60, 80, 110))
    d.rectangle([222, 56, 248, 74], fill=(230, 240, 250), outline=(120, 140, 170))
    text(d, 235, 60, "ICE", fill=(60, 80, 110))
    d.rectangle([222, 56, 248, 60], fill=(180, 210, 235))

    # --- top shelf: milk carton, egg box, pickle jar ----------------------
    # Milk carton.
    d.polygon([(180, 82), (192, 82), (192, 108), (180, 108)], fill=(250, 250, 245))
    d.polygon([(180, 82), (183, 76), (189, 76), (192, 82)], fill=(220, 220, 210))
    d.rectangle([180, 92, 192, 100], fill=(90, 140, 200))
    text(d, 186, 101, "MILK", fill=(40, 40, 50))
    # Egg box.
    d.rectangle([198, 96, 224, 108], fill=(235, 220, 180), outline=(180, 160, 120))
    for ex in (203, 210, 217):
        d.ellipse([ex, 90, ex + 5, 96], fill=(250, 245, 225))
    # Pickle jar, faintly green.
    d.rectangle([232, 86, 250, 108], fill=(170, 220, 140), outline=(80, 140, 80))
    d.rectangle([232, 86, 250, 92], fill=(120, 180, 100))
    d.ellipse([238, 96, 244, 104], fill=GREEN_DARK)

    # --- middle shelf: takeout box "?", glowing tub, hot sauce ------------
    # Takeout box with a question mark.
    d.rectangle([178, 122, 206, 144], fill=(245, 240, 225), outline=(150, 140, 120))
    d.rectangle([178, 122, 206, 128], fill=(200, 190, 160))
    text(d, 192, 130, "?", fill=(150, 40, 40))
    # The tub: contents unknown, glowing faintly green.
    d.ellipse([212, 118, 240, 128], fill=GREEN_GLOW)
    d.rectangle([212, 124, 240, 144], fill=(200, 230, 190), outline=(100, 150, 100))
    text(d, 226, 130, "???", fill=(40, 90, 40))
    # Hot sauce bottle.
    d.rectangle([246, 124, 254, 144], fill=RED)
    d.rectangle([248, 118, 252, 124], fill=(60, 40, 40))
    d.rectangle([246, 132, 254, 136], fill=(250, 230, 150))

    # --- bottom shelf: sad carrot, jar, bottle ----------------------------
    # One sad, drooping carrot.
    d.polygon([(182, 158), (192, 158), (187, 176)], fill=ORANGE)
    d.line([(187, 158), (184, 150)], fill=GREEN_DARK, width=2)
    d.line([(187, 158), (190, 151)], fill=GREEN_DARK, width=2)
    # Mystery jar.
    d.rectangle([200, 158, 218, 176], fill=(190, 170, 220), outline=(120, 100, 150))
    d.rectangle([200, 158, 218, 163], fill=(140, 120, 170))
    # Tall bottle.
    d.rectangle([230, 154, 242, 176], fill=(120, 160, 200))
    d.rectangle([233, 148, 239, 154], fill=(80, 110, 150))

    # --- open door, swung out to the left ---------------------------------
    # Hinge at x=168; the panel leans out toward the viewer on the left.
    d.polygon([(168, 28), (142, 38), (142, 198), (168, 206)], fill=(190, 197, 205))
    d.polygon([(168, 28), (142, 38), (142, 198), (168, 206)], outline=FRIDGE_EDGE)
    d.line([(168, 78), (142, 86)], fill=FRIDGE_EDGE, width=1)
    # Handle on the door panel.
    d.line([(148, 96), (148, 130)], fill=(90, 96, 106), width=3)

    # --- sticky note on the wall, from Dave --------------------------------
    # (The open door panel is too narrow for text, so the note lives on
    # the wall beside the fridge instead.)
    d.rectangle([266, 40, 316, 72], fill=(255, 250, 190), outline=(180, 160, 90))
    text(d, 291, 42, "DO NOT", fill=(120, 30, 30))
    text(d, 291, 52, "EAT!", fill=(120, 30, 30))
    text(d, 291, 62, "- DAVE", fill=(120, 30, 30))

    # --- the hum: wavy lines + "hmm..." ------------------------------------
    # Top right, above the note, where nothing else sits.
    for i, yy in enumerate((12, 18, 24)):
        d.line([(274, yy), (278, yy - 2), (282, yy), (286, yy + 2), (290, yy)],
               fill=(180, 190, 220), width=1)
    text(d, 296, 28, "hmm...", fill=(180, 190, 220))

    # --- the cat, on top of the fridge, wide awake -------------------------
    d.rectangle([196, 12, 232, 26], fill=CAT)
    d.ellipse([196, 8, 214, 26], fill=CAT)          # head
    d.polygon([(198, 10), (201, 2), (204, 10)], fill=CAT)   # ears
    d.polygon([(209, 10), (212, 2), (215, 10)], fill=CAT)
    d.ellipse([201, 15, 204, 18], fill=CAT_EYE)     # glowing eyes
    d.ellipse([208, 15, 211, 18], fill=CAT_EYE)
    # Tail curled up behind it.
    d.line([(230, 24), (240, 22), (246, 14), (244, 8)], fill=CAT, width=3)

    # --- the midnight snacker, back view, striped pajamas ------------------
    # Head, messy hair, squinting into the light.
    d.ellipse([112, 92, 130, 110], fill=SKIN)
    d.ellipse([110, 90, 132, 100], fill=HAIR)
    d.rectangle([110, 96, 114, 104], fill=HAIR)
    d.rectangle([128, 96, 132, 104], fill=HAIR)
    # Pajama top with stripes.
    d.polygon([(104, 112), (138, 112), (142, 160), (100, 160)], fill=PAJAMA)
    for yy in (122, 134, 146):
        d.line([(102, yy), (140, yy)], fill=PAJAMA_STRIPE, width=3)
    # Reaching arm toward the fridge, hand on the door edge.
    d.line([(138, 120), (160, 132)], fill=PAJAMA, width=7)
    d.ellipse([158, 128, 166, 136], fill=SKIN)
    # Other arm hanging.
    d.line([(104, 118), (100, 148)], fill=PAJAMA, width=6)
    d.ellipse([98, 146, 104, 152], fill=SKIN)
    # Pajama pants and bare feet.
    d.polygon([(102, 160), (140, 160), (138, 200), (126, 200), (124, 168),
               (118, 168), (116, 200), (104, 200)], fill=(90, 110, 160))
    d.ellipse([102, 200, 114, 206], fill=SKIN)
    d.ellipse([126, 200, 138, 206], fill=SKIN)

    # --- light spilled across the floor --------------------------------------
    d.polygon([(168, 208), (262, 208), (300, 232), (140, 232)], fill=LIGHT_POOL)
    d.polygon([(168, 208), (262, 208), (282, 224), (158, 224)], fill=(245, 232, 170))
    # The person's feet stand in the light.
    d.ellipse([102, 200, 114, 206], fill=SKIN)
    d.ellipse([126, 200, 138, 206], fill=SKIN)

    # --- caption bar ---------------------------------------------------------
    d.rectangle([0, 224, W, H], fill=CAPTION_BG)
    text(d, W // 2, 228,
         "3:00 AM - the fridge hums, the leftovers judge",
         fill=CAPTION_FG)

    return img.resize((OUT_W, OUT_H), Image.NEAREST)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    image = draw_scene()

    # Encode to PNG in memory, then write it DIRECTLY to the output dir
    # with open() -- never via a tempfile + rename.
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    png_bytes = buf.getvalue()

    out_path = os.path.join(out_dir, OUT_NAME)
    with open(out_path, "wb") as f:
        f.write(png_bytes)
    os.chmod(out_path, 0o644)
    # The output directory itself must be world-readable/enterable. In the
    # grader it is a root-owned mount point, where chmod raises EPERM, so a
    # failure there must not fail the run; locally it succeeds.
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
