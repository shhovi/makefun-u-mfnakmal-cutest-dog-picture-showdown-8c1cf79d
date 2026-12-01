#!/usr/bin/env python3
"""Draw an original cute puppy illustration with PIL and save entry.png.

The picture is drawn from scratch with vector shapes: a fluffy cream
puppy with floppy brown ears sitting on a grassy hill, tongue out,
surrounded by flowers, butterflies and a smiling sun. Rendered at 2x
and downscaled for smooth edges. Output: 1024x1024 PNG.
"""

from PIL import Image, ImageDraw

S = 2  # supersampling factor
W = H = 1024 * S


def ellipse(d, box, fill):
    d.ellipse([c * S for c in box], fill=fill)


def circle(d, cx, cy, r, fill):
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), fill)


def poly(d, pts, fill):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)


def line(d, pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")


def draw_background(d):
    # Sky: vertical gradient bands.
    top = (135, 206, 250)
    bottom = (220, 245, 255)
    for y in range(0, 1024, 4):
        t = y / 1024
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.rectangle([0, y * S, W, (y + 4) * S], fill=c)
    # Sun with rays, top right.
    cx, cy = 860, 140
    for ang in range(0, 360, 30):
        import math
        x1 = cx + 78 * math.cos(math.radians(ang))
        y1 = cy + 78 * math.sin(math.radians(ang))
        x2 = cx + 108 * math.cos(math.radians(ang))
        y2 = cy + 108 * math.sin(math.radians(ang))
        line(d, [(x1, y1), (x2, y2)], (255, 200, 60), 10)
    circle(d, cx, cy, 66, (255, 214, 90))
    circle(d, cx - 20, cy - 8, 7, (120, 80, 20))
    circle(d, cx + 20, cy - 8, 7, (120, 80, 20))
    d.arc([(cx - 26) * S, (cy - 16) * S, (cx + 26) * S, (cy + 26) * S],
          start=15, end=165, fill=(120, 80, 20), width=6 * S)
    # Clouds.
    for (x, y, s) in [(150, 120, 1.0), (430, 80, 0.7), (700, 210, 0.55)]:
        for dx, dy, r in [(0, 0, 46), (44, 8, 36), (-44, 10, 34), (10, -16, 34)]:
            circle(d, x + dx * s, y + dy * s, r * s, (255, 255, 255))
    # Rolling hills.
    ellipse(d, (-300, 720, 620, 1150), (140, 220, 130))
    ellipse(d, (420, 760, 1350, 1180), (110, 200, 105))
    ellipse(d, (-200, 850, 1250, 1250), (95, 185, 90))


def draw_flowers(d):
    spots = [(90, 930, (255, 120, 170)), (170, 975, (255, 200, 80)),
             (880, 950, (190, 140, 255)), (950, 900, (255, 120, 170)),
             (760, 990, (255, 255, 255)), (250, 900, (255, 255, 255)),
             (60, 860, (255, 200, 80)), (980, 975, (255, 200, 80))]
    for x, y, petal in spots:
        line(d, [(x, y + 26), (x, y)], (60, 140, 60), 5)
        for dx, dy in [(0, -12), (11, -4), (7, 9), (-7, 9), (-11, -4)]:
            circle(d, x + dx, y + dy, 9, petal)
        circle(d, x, y, 6, (255, 170, 40))


def draw_butterfly(d, x, y, color):
    ellipse(d, (x - 34, y - 22, x - 2, y + 6), color)
    ellipse(d, (x + 2, y - 22, x + 34, y + 6), color)
    ellipse(d, (x - 26, y + 2, x - 2, y + 24), color)
    ellipse(d, (x + 2, y + 2, x + 26, y + 24), color)
    ellipse(d, (x - 5, y - 16, x + 5, y + 22), (70, 50, 90))
    line(d, [(x - 2, y - 14), (x - 14, y - 30)], (70, 50, 90), 3)
    line(d, [(x + 2, y - 14), (x + 14, y - 30)], (70, 50, 90), 3)


def draw_puppy(d):
    cream = (255, 244, 224)
    cream_shadow = (245, 226, 196)
    brown = (176, 116, 66)
    brown_dark = (146, 92, 48)
    pink = (255, 150, 170)
    dark = (60, 42, 32)

    # Tail wagging up on the right side.
    poly(d, [(700, 800), (800, 690), (850, 700), (790, 840), (710, 860)], cream_shadow)
    circle(d, 825, 695, 26, cream)

    # Body (sitting, pear shaped).
    ellipse(d, (320, 560, 710, 950), cream)
    # Belly patch.
    ellipse(d, (410, 650, 625, 930), (255, 252, 244))
    # Brown spot on the body.
    ellipse(d, (600, 640, 700, 760), brown)

    # Front legs and paws.
    ellipse(d, (395, 760, 485, 950), cream)
    ellipse(d, (545, 760, 635, 950), cream)
    ellipse(d, (375, 905, 500, 965), cream_shadow)
    ellipse(d, (530, 905, 655, 965), cream_shadow)
    for px in (412, 437, 462, 567, 592, 617):
        line(d, [(px, 918), (px, 938)], (210, 180, 150), 4)
    # Side haunches.
    ellipse(d, (300, 800, 430, 960), cream_shadow)
    ellipse(d, (600, 800, 730, 960), cream_shadow)

    # Floppy ears behind the head.
    ellipse(d, (255, 240, 400, 560), brown)
    ellipse(d, (625, 240, 770, 560), brown_dark)
    ellipse(d, (285, 300, 375, 510), (206, 152, 100))
    ellipse(d, (650, 300, 740, 510), (206, 152, 100))

    # Head.
    ellipse(d, (300, 180, 725, 640), cream)
    # Forehead tuft.
    circle(d, 480, 185, 34, cream)
    circle(d, 525, 178, 30, cream)
    circle(d, 555, 195, 26, cream)
    # Brown patch over the left eye.
    ellipse(d, (330, 280, 500, 470), brown)

    # Muzzle.
    ellipse(d, (400, 430, 625, 610), (255, 252, 244))
    # Nose.
    ellipse(d, (465, 455, 560, 520), dark)
    ellipse(d, (482, 464, 520, 486), (255, 255, 255))
    # Mouth: two arcs under the nose.
    d.arc([430 * S, 480 * S, 515 * S, 560 * S], start=10, end=160,
          fill=dark, width=7 * S)
    d.arc([510 * S, 480 * S, 595 * S, 560 * S], start=20, end=170,
          fill=dark, width=7 * S)
    # Tongue sticking out happily.
    ellipse(d, (472, 525, 553, 625), pink)
    line(d, [(512, 545), (512, 600)], (235, 110, 140), 5)

    # Eyes: big, round, with double highlights.
    for ex in (415, 610):
        circle(d, ex, 380, 42, dark)
        circle(d, ex - 13, 364, 14, (255, 255, 255))
        circle(d, ex + 12, 392, 7, (255, 255, 255))
    # Eyebrow dots.
    ellipse(d, (385, 300, 445, 322), cream_shadow)
    ellipse(d, (580, 300, 640, 322), (206, 152, 100))

    # Rosy blush cheeks.
    ellipse(d, (335, 470, 425, 525), (255, 183, 197))
    ellipse(d, (600, 470, 690, 525), (255, 183, 197))

    # Red collar with a golden bone tag.
    d.arc([360 * S, 540 * S, 665 * S, 700 * S], start=15, end=165,
          fill=(230, 70, 80), width=26 * S)
    cx, cy = 512, 655
    for dx, dy in [(-16, -9), (-16, 9), (16, -9), (16, 9)]:
        circle(d, cx + dx, cy + dy, 10, (255, 205, 70))
    d.rectangle([(cx - 16) * S, (cy - 8) * S, (cx + 16) * S, (cy + 8) * S],
                fill=(255, 205, 70))


def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    draw_background(d)
    draw_puppy(d)
    draw_flowers(d)
    draw_butterfly(d, 180, 420, (255, 160, 210))
    draw_butterfly(d, 845, 480, (150, 190, 255))
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png 1024x1024")


if __name__ == "__main__":
    main()
