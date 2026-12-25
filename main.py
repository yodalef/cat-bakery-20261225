#!/usr/bin/env python3
"""Draw a cat secretly running a Christmas bakery at night (1024x1024 PNG)."""
import math
import os
from PIL import Image, ImageDraw

S = 2  # supersample factor
W = 1024 * S


def sc(v):
    return int(v * S)


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def main():
    img = Image.new("RGB", (W, W), (38, 42, 74))  # midnight kitchen wall
    d = ImageDraw.Draw(img, "RGBA")

    # ---- wall gradient + floor ----
    for y in range(0, 780, 4):
        t = y / 780
        d.rectangle(box(0, y, 1024, y + 4),
                    fill=(int(34 + 26 * t), int(40 + 22 * t), int(72 + 18 * t)))
    d.rectangle(box(0, 780, 1024, 1024), fill=(92, 60, 42))
    for x in range(0, 1024, 128):
        d.line([sc(x), sc(780), sc(x - 40), sc(1024)], fill=(74, 47, 32), width=sc(4))

    # ---- window with moon and snow (left) ----
    d.rounded_rectangle(box(56, 70, 330, 420), radius=sc(18), fill=(16, 22, 52),
                        outline=(120, 82, 52), width=sc(14))
    d.ellipse(box(226, 104, 296, 174), fill=(246, 238, 200))  # moon
    d.ellipse(box(206, 96, 268, 158), fill=(16, 22, 52))
    snow = [(90, 130), (140, 210), (110, 300), (180, 150), (250, 260),
            (290, 340), (160, 370), (90, 390), (210, 330), (300, 200)]
    for sx, sy in snow:
        d.ellipse(box(sx, sy, sx + 9, sy + 9), fill=(235, 240, 255, 220))
    d.line([sc(193), sc(70), sc(193), sc(420)], fill=(120, 82, 52), width=sc(10))
    d.line([sc(56), sc(245), sc(330), sc(245)], fill=(120, 82, 52), width=sc(10))
    # snowy sill
    d.rounded_rectangle(box(44, 414, 342, 446), radius=sc(14), fill=(238, 242, 250))

    # ---- string lights across the top ----
    bulb_cols = [(240, 90, 80), (250, 200, 90), (110, 210, 150), (120, 180, 250)]
    for i in range(13):
        x = 40 + i * 80
        sag = 26 * math.sin(i / 12 * math.pi)
        y = 36 + sag
        if i:
            px = 40 + (i - 1) * 80
            py = 36 + 26 * math.sin((i - 1) / 12 * math.pi)
            d.line([sc(px), sc(py), sc(x), sc(y)], fill=(20, 20, 30), width=sc(3))
        c = bulb_cols[i % 4]
        d.ellipse(box(x - 22, y - 6, x + 22, y + 38), fill=c + (60,))  # glow
        d.ellipse(box(x - 10, y + 2, x + 10, y + 26), fill=c)

    # ---- shelf with jars (right) ----
    d.rectangle(box(700, 300, 980, 322), fill=(120, 82, 52))
    for jx, jc in [(724, (214, 84, 84)), (800, (240, 200, 120)), (876, (120, 190, 140))]:
        d.rounded_rectangle(box(jx, 216, jx + 62, 300), radius=sc(10),
                            fill=(225, 232, 238, 200), outline=(150, 160, 170), width=sc(3))
        d.rectangle(box(jx + 4, 252, jx + 58, 296), fill=jc)
        d.rectangle(box(jx - 2, 204, jx + 64, 220), fill=(96, 64, 40))

    # ---- oven with warm glow (right) ----
    d.rounded_rectangle(box(716, 520, 984, 800), radius=sc(16), fill=(64, 66, 78),
                        outline=(40, 42, 52), width=sc(6))
    d.rounded_rectangle(box(748, 580, 952, 730), radius=sc(12), fill=(255, 150, 60))
    d.rounded_rectangle(box(748, 580, 952, 730), radius=sc(12),
                        outline=(30, 30, 38), width=sc(8))
    for cx in (800, 858, 916):  # cookies baking inside
        d.ellipse(box(cx - 24, 636, cx + 24, 684), fill=(196, 128, 66))
        for dx, dy in [(-10, -6), (8, 4), (-2, 12)]:
            d.ellipse(box(cx + dx - 4, 660 + dy - 4, cx + dx + 4, 660 + dy + 4),
                      fill=(90, 52, 30))
    for kx in (772, 850, 928):
        d.ellipse(box(kx - 14, 532, kx + 14, 560), fill=(170, 176, 188))

    # ---- counter ----
    d.rectangle(box(60, 700, 720, 736), fill=(150, 104, 66))
    d.rectangle(box(60, 736, 720, 800), fill=(112, 76, 48))
    for dx in (120, 330, 540):
        d.rounded_rectangle(box(dx, 748, dx + 150, 788), radius=sc(8),
                            outline=(84, 56, 34), width=sc(4))

    # ---- gingerbread house on the counter ----
    hx, hy = 565, 700  # base centre
    d.polygon(pts([(hx - 120, hy), (hx - 120, hy - 130), (hx + 120, hy - 130),
                   (hx + 120, hy)]), fill=(168, 104, 58))          # walls
    d.polygon(pts([(hx - 148, hy - 126), (hx, hy - 238), (hx + 148, hy - 126)]),
              fill=(146, 86, 46))                                   # roof
    d.polygon(pts([(hx - 148, hy - 126), (hx, hy - 238), (hx + 148, hy - 126),
                   (hx + 120, hy - 126), (hx, hy - 208), (hx - 120, hy - 126)]),
              fill=(250, 248, 244))                                 # snowy roof edge
    d.rounded_rectangle(box(hx - 34, hy - 108, hx + 34, hy), radius=sc(30),
                        fill=(110, 62, 34))                         # door
    d.ellipse(box(hx + 14, hy - 58, hx + 26, hy - 46), fill=(250, 210, 90))
    for wx in (hx - 92, hx + 60):                                   # windows
        d.rounded_rectangle(box(wx, hy - 104, wx + 44, hy - 60), radius=sc(8),
                            fill=(255, 214, 120), outline=(250, 248, 244), width=sc(5))
    candy = [(hx - 110, hy - 140), (hx - 60, hy - 178), (hx, hy - 200),
             (hx + 60, hy - 178), (hx + 110, hy - 140)]
    for i, (cx, cy) in enumerate(candy):                            # roof candies
        d.ellipse(box(cx - 13, cy - 13, cx + 13, cy + 13), fill=bulb_cols[i % 4])
    for gx in range(hx - 116, hx + 117, 29):                        # icing dots
        d.ellipse(box(gx - 6, hy - 14, gx + 6, hy - 2), fill=(250, 248, 244))

    # ---- tray of star cookies (left of house) ----
    d.rounded_rectangle(box(66, 668, 226, 700), radius=sc(10), fill=(170, 176, 188))
    for cx, cy in [(102, 660), (148, 646), (194, 660)]:
        star = []
        for k in range(10):
            r = 30 if k % 2 == 0 else 14
            a = -math.pi / 2 + k * math.pi / 5
            star.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        d.polygon(pts(star), fill=(222, 168, 96), outline=(180, 124, 62))
        d.ellipse(box(cx - 5, cy - 5, cx + 5, cy + 5), fill=(214, 84, 84))

    # ---- flour sack + rolling pin ----
    d.polygon(pts([(96, 800), (106, 730), (176, 730), (186, 800)]), fill=(232, 222, 198))
    d.rectangle(box(104, 722, 178, 742), fill=(196, 178, 146))
    d.ellipse(box(126, 756, 156, 786), fill=(214, 84, 84))
    d.rounded_rectangle(box(664, 648, 716, 700), radius=sc(8), fill=(214, 84, 84))
    d.arc(box(700, 656, 744, 694), start=270, end=90, fill=(214, 84, 84), width=sc(9))
    d.ellipse(box(664, 640, 716, 660), fill=(110, 62, 34))

    # ---- the cat: standing on a stool behind the counter ----
    # stool legs (below counter line, in front of cabinets)
    d.rectangle(box(238, 800, 262, 940), fill=(96, 64, 40))
    d.rectangle(box(352, 800, 376, 940), fill=(96, 64, 40))
    d.rectangle(box(238, 884, 376, 904), fill=(96, 64, 40))

    fur = (238, 150, 84)       # orange tabby
    fur_d = (214, 120, 58)
    cream = (252, 238, 216)

    # tail curling out to the left
    d.arc(box(96, 500, 280, 690), start=90, end=300, fill=fur, width=sc(26))
    d.ellipse(box(104, 560, 142, 598), fill=cream)
    for tx, ty in [(118, 640), (150, 668)]:
        d.line([sc(tx), sc(ty), sc(tx + 22), sc(ty - 14)], fill=fur_d, width=sc(7))

    # body + apron
    d.ellipse(box(216, 470, 420, 740), fill=fur)
    d.polygon(pts([(258, 540), (378, 540), (398, 720), (238, 720)]), fill=(250, 248, 244))
    d.rectangle(box(252, 528, 384, 552), fill=(214, 84, 84))        # apron strap
    d.rounded_rectangle(box(292, 632, 344, 684), radius=sc(8),
                        outline=(200, 196, 188), width=sc(4))       # pocket
    for sx in (262, 300, 338):                                      # tabby stripes
        d.arc(box(sx, 486, sx + 30, 540), start=20, end=160, fill=fur_d, width=sc(7))

    # head
    d.polygon(pts([(238, 392), (258, 300), (316, 356)]), fill=fur)  # ears
    d.polygon(pts([(398, 392), (378, 300), (320, 356)]), fill=fur)
    d.polygon(pts([(256, 374), (266, 326), (298, 356)]), fill=(248, 180, 180))
    d.polygon(pts([(380, 374), (370, 326), (338, 356)]), fill=(248, 180, 180))
    d.ellipse(box(222, 330, 414, 520), fill=fur)
    d.ellipse(box(262, 430, 374, 516), fill=cream)                  # muzzle
    for sx in (286, 312, 338):                                      # forehead stripes
        d.line([sc(sx), sc(344), sc(sx), sc(376)], fill=fur_d, width=sc(7))
    # wide "caught" eyes glancing sideways at the viewer
    for ex in (278, 358):
        d.ellipse(box(ex - 26, 392, ex + 26, 452), fill=(255, 255, 255))
        d.ellipse(box(ex - 13, 404, ex + 13, 444), fill=(70, 150, 90))
        d.ellipse(box(ex - 6, 410, ex + 6, 438), fill=(24, 24, 28))
        d.ellipse(box(ex + 2, 408, ex + 10, 416), fill=(255, 255, 255))
    d.polygon(pts([(310, 452), (326, 452), (318, 464)]), fill=(232, 120, 130))  # nose
    d.arc(box(296, 452, 318, 480), start=0, end=110, fill=(120, 70, 50), width=sc(4))
    d.arc(box(318, 452, 340, 480), start=70, end=180, fill=(120, 70, 50), width=sc(4))
    for wy, tilt in [(448, -8), (464, 0), (480, 8)]:                # whiskers
        d.line([sc(262), sc(wy), sc(196), sc(wy + tilt)], fill=(240, 240, 240), width=sc(3))
        d.line([sc(374), sc(wy), sc(440), sc(wy + tilt)], fill=(240, 240, 240), width=sc(3))
    d.ellipse(box(240, 452, 282, 480), fill=(248, 170, 160, 160))   # blush
    d.ellipse(box(354, 452, 396, 480), fill=(248, 170, 160, 160))
    d.ellipse(box(368, 486, 392, 510), fill=(250, 248, 244))        # flour dab on cheek

    # chef hat (slightly askew)
    d.ellipse(box(238, 238, 398, 336), fill=(252, 252, 250))
    d.ellipse(box(216, 272, 320, 344), fill=(252, 252, 250))
    d.ellipse(box(316, 262, 420, 344), fill=(252, 252, 250))
    d.rounded_rectangle(box(244, 318, 392, 360), radius=sc(10), fill=(240, 240, 238),
                        outline=(210, 210, 208), width=sc(3))

    # arm reaching right, holding a piping bag over the house roof
    d.line([sc(392), sc(560), sc(540), sc(452)], fill=fur, width=sc(44))
    d.polygon(pts([(516, 372), (584, 396), (556, 486)]), fill=(250, 248, 244))  # piping bag
    d.ellipse(box(512, 420, 570, 476), fill=fur)                    # paw gripping bag
    d.polygon(pts([(548, 464), (564, 472), (554, 496)]), fill=(214, 84, 84))    # icing tip
    d.line([sc(554), sc(496), sc(556), sc(512)], fill=(250, 248, 244), width=sc(6))
    d.ellipse(box(544, 508, 568, 528), fill=(250, 248, 244))        # fresh icing blob
    # other paw resting on the counter
    d.line([sc(252), sc(580), sc(222), sc(676)], fill=fur, width=sc(42))
    d.ellipse(box(196, 656, 252, 706), fill=cream)

    # flour paw prints on the floor — the secret trail
    for px, py in [(470, 880), (560, 920), (660, 884), (756, 926), (852, 890)]:
        d.ellipse(box(px - 16, py - 12, px + 16, py + 14), fill=(240, 236, 226, 200))
        for dx in (-18, -6, 6, 18):
            d.ellipse(box(px + dx - 6, py - 30, px + dx + 6, py - 16),
                      fill=(240, 236, 226, 200))

    img = img.resize((1024, 1024), Image.LANCZOS)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path)
    print(f"wrote {path} ({os.path.getsize(path)} bytes)")


if __name__ == "__main__":
    main()
