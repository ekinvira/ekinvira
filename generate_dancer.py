
from PIL import Image, ImageDraw
import math
from pathlib import Path

SIZE = 96
SCALE = 4
FRAMES = 32

PURPLE = "#A855F7"
SKIN = "#E8B99B"
HAIR = "#15131B"
SHIRT = "#24212C"
PANTS = "#36323F"
SHOES = "#F5F3FF"

frames = []

for i in range(FRAMES):
    t = 2 * math.pi * i / FRAMES

    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    x = 48 + int(6 * math.sin(t))
    y = 39 + int(3 * math.cos(2 * t))

    def rect(x1, y1, x2, y2, color):
        d.rectangle((x1, y1, x2, y2), fill=color)

    def limb(points, color, width):
        d.line(points, fill=color, width=width, joint="curve")

    # Neon dance floor
    d.ellipse((19, 83, 77, 89), fill="#392052")
    d.line((24, 86, 72, 86), fill=PURPLE, width=2)

    # Animated music particles
    for j in range(6):
        a = t + j * math.pi / 3
        px = int(48 + 35 * math.cos(a))
        py = int(44 + 30 * math.sin(a))
        rect(px, py, px + 1, py + 1, PURPLE)

    # Hip-hop footwork
    step = int(10 * math.sin(t))
    lift = int(7 * max(0, math.sin(t)))
    lift2 = int(7 * max(0, -math.sin(t)))

    left_foot = (x - 12 + step, 81 - lift)
    right_foot = (x + 12 + step, 81 - lift2)

    limb(
        [(x - 6, y + 21),
         (x - 13, y + 32),
         left_foot],
        PANTS, 10
    )

    limb(
        [(x + 6, y + 21),
         (x + 13, y + 32),
         right_foot],
        PANTS, 10
    )

    for fx, fy in [left_foot, right_foot]:
        rect(fx - 6, fy - 2, fx + 6, fy + 3, SHOES)
        rect(fx - 6, fy + 3, fx + 6, fy + 4, PURPLE)

    # Alternating arm movements
    swing = int(15 * math.sin(t))
    swing2 = int(8 * math.cos(t))

    left_hand = (x - 27, y + swing)
    right_hand = (x + 27, y - swing)

    limb(
        [(x - 10, y + 3),
         (x - 20, y + 10 + swing2),
         left_hand],
        SHIRT, 9
    )

    limb(
        [(x + 10, y + 3),
         (x + 20, y + 10 - swing2),
         right_hand],
        SHIRT, 9
    )

    for hx, hy in [left_hand, right_hand]:
        rect(hx - 3, hy - 3, hx + 3, hy + 3, SKIN)

    # Oversized black shirt
    rect(x - 13, y, x + 13, y + 23, SHIRT)
    rect(x - 12, y + 21, x + 12, y + 23, HAIR)

    # Purple outfit details
    rect(x - 9, y + 3, x - 7, y + 19, PURPLE)
    d.text((x - 3, y + 7), "E", fill=PURPLE)

    # Neck
    rect(x - 4, y - 5, x + 4, y, SKIN)

    # Head
    rect(x - 10, y - 24, x + 10, y - 5, SKIN)

    # Black mullet hairstyle
    rect(x - 12, y - 28, x + 12, y - 20, HAIR)
    rect(x - 12, y - 23, x - 8, y - 10, HAIR)
    rect(x + 8, y - 24, x + 12, y - 3, HAIR)
    rect(x - 8, y - 23, x + 4, y - 18, HAIR)
    rect(x + 4, y - 23, x + 8, y - 15, HAIR)

    # Hair highlights
    rect(x - 7, y - 26, x + 4, y - 25, "#454050")

    # Eyes and expression
    rect(x - 6, y - 16, x - 2, y - 15, HAIR)
    rect(x + 3, y - 16, x + 7, y - 15, HAIR)
    rect(x - 1, y - 9, x + 3, y - 9, "#8C555A")

    # Earring
    rect(x + 10, y - 10, x + 11, y - 7, PURPLE)

    img = img.resize(
        (SIZE * SCALE, SIZE * SCALE),
        Image.Resampling.NEAREST
    )

    frames.append(img)

Path("assets").mkdir(exist_ok=True)

frames[0].save(
    "assets/dancer.gif",
    save_all=True,
    append_images=frames[1:],
    duration=65,
    loop=0,
    disposal=2,
    optimize=False
)

print("Dancer GIF created: assets/dancer.gif")
