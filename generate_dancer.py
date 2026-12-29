
from PIL import Image, ImageDraw
from pathlib import Path
import math

SIZE = 112
SCALE = 4
FRAMES = 160

PURPLE = "#A855F7"
NEON = "#D8B4FE"
SKIN = "#E8B99B"
HAIR = "#16131C"
SHIRT = "#25212D"
PANTS = "#383440"
WHITE = "#F5F3FF"

frames = []

for i in range(FRAMES):

    phase = i // 40
    p = (i % 40) / 40
    t = p * math.tau
    beat = math.sin(t * 2)

    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    x = 56
    y = 44

    # 1. HIP-HOP GROOVE
    if phase == 0:
        x += 7 * math.sin(t)
        y += 4 * beat

        lh = (-29, 10 + 17 * math.sin(t))
        rh = (29, 10 - 17 * math.sin(t))

        le = (-23, 15)
        re = (23, 15)

        lf = (-19 + 7 * math.sin(t), 45)
        rf = (19 + 7 * math.sin(t), 45)

    # 2. TUTTING
    elif phase == 1:
        y += 2 * beat
        angle = (int(p * 8) % 4) * math.pi / 2

        le = (-25, 3)
        re = (25, 3)

        lh = (
            -25 + 17 * math.cos(angle),
            3 + 17 * math.sin(angle)
        )

        rh = (
            25 - 17 * math.cos(angle),
            3 - 17 * math.sin(angle)
        )

        lf = (-14, 45)
        rf = (14, 45)

    # 3. MOONWALK
    elif phase == 2:
        x += 18 * math.sin(math.pi * p)
        y += 2 * beat

        slide = 14 * math.sin(t * 2)

        lh = (-23, 25 + 5 * beat)
        rh = (23, 25 - 5 * beat)

        le = (-19, 13)
        re = (19, 13)

        lf = (-12 + slide, 45 - max(0, beat) * 5)
        rf = (12 - slide, 45 - max(0, -beat) * 5)

    # 4. BODY WAVE + FREEZE
    else:
        wave = math.sin(t)

        x += 5 * wave
        y += 4 * wave

        strength = min(1, p * 4, (1 - p) * 4)

        lh = (-29, 10 - 35 * strength)
        rh = (29, 10 - 20 * strength)

        le = (-22, 2 - 15 * strength)
        re = (22, 2 - 8 * strength)

        lf = (-14 - 12 * strength, 45)
        rf = (14 + 12 * strength, 45)

    def point(offset):
        return (
            int(x + offset[0]),
            int(y + offset[1])
        )

    def rect(a, b, c, e, color):
        d.rectangle(
            (int(a), int(b), int(c), int(e)),
            fill=color
        )

    def limb(points, color, width):
        d.line(
            [point(v) for v in points],
            fill=color,
            width=width,
            joint="curve"
        )

    # Neon dance floor
    d.ellipse((14, 94, 98, 103), fill="#35204D")
    d.line((22, 98, 90, 98), fill=PURPLE, width=2)

    # Animated particles
    for j in range(8):
        a = t + j * math.tau / 8

        px = 56 + 44 * math.cos(a)
        py = 50 + 35 * math.sin(a)

        color = NEON if j % 2 == 0 else PURPLE

        rect(px, py, px + 1, py + 1, color)

    # Baggy pants
    limb([(-7, 22), (-15, 34), lf], PANTS, 12)
    limb([(7, 22), (15, 34), rf], PANTS, 12)

    # Sneakers
    for foot in [lf, rf]:
        fx, fy = point(foot)

        rect(fx - 7, fy - 3, fx + 7, fy + 3, WHITE)
        rect(fx - 7, fy + 3, fx + 7, fy + 4, PURPLE)
        rect(fx - 2, fy - 2, fx + 2, fy - 1, "#AAA5B8")

    # Arms
    limb([(-11, 3), le, lh], SHIRT, 10)
    limb([(11, 3), re, rh], SHIRT, 10)

    for hand in [lh, rh]:
        hx, hy = point(hand)
        rect(hx - 3, hy - 3, hx + 3, hy + 3, SKIN)

    # Oversized shirt
    rect(x - 15, y, x + 15, y + 25, SHIRT)
    rect(x - 13, y + 23, x + 13, y + 25, HAIR)

    # Neon clothing details
    rect(x - 12, y + 3, x - 10, y + 21, PURPLE)
    rect(x + 10, y + 3, x + 12, y + 8, PURPLE)

    d.text(
        (int(x - 5), int(y + 8)),
        "EV",
        fill=NEON
    )

    # Neck
    rect(x - 4, y - 5, x + 4, y, SKIN)

    # Face
    rect(x - 10, y - 25, x + 10, y - 5, SKIN)

    # Mullet hairstyle
    rect(x - 12, y - 29, x + 12, y - 21, HAIR)
    rect(x - 12, y - 24, x - 8, y - 10, HAIR)
    rect(x + 8, y - 24, x + 12, y - 2, HAIR)
    rect(x - 8, y - 24, x + 4, y - 18, HAIR)
    rect(x + 4, y - 24, x + 8, y - 15, HAIR)

    # Hair highlights
    rect(x - 8, y - 27, x + 5, y - 26, "#454050")

    # Eyes
    if i % 53 < 3:
        rect(x - 6, y - 15, x - 2, y - 15, HAIR)
        rect(x + 3, y - 15, x + 7, y - 15, HAIR)
    else:
        rect(x - 6, y - 17, x - 2, y - 15, HAIR)
        rect(x + 3, y - 17, x + 7, y - 15, HAIR)

    # Expression and earring
    rect(x - 2, y - 9, x + 3, y - 9, "#945B62")
    rect(x + 10, y - 10, x + 11, y - 6, PURPLE)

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
    duration=50,
    loop=0,
    disposal=2,
    optimize=True
)

print("Mini Ekin V2 - Hip-Hop Edition is ready!")
print("160 frames | 8 seconds | Infinite loop")
