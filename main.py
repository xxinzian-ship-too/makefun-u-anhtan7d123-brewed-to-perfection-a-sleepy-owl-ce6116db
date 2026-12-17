"""Brewed to Perfection: a sleepy owl barista's first latte art. handwritten dec17

1024x1024 PNG of a tiny sleepy owl in a cafe apron, one eye half-shut
and feathers ruffled, pouring steamed milk into a ceramic mug to
reveal a hilariously crooked latte heart. Drawn with a small
standard-library rasteriser (2x supersampled) and written as
entry.png into $MAKEFUN_OUTPUT_DIR.
"""

import os
import struct
import zlib

S = 2
W = H = 1024
buf = bytearray(W * S * H * S * 3)


def put(x, y, color):
    if 0 <= x < W * S and 0 <= y < H * S:
        i = (y * W * S + x) * 3
        buf[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(int(y0 * S), int(y1 * S)):
        row = bytes(color) * (int(x1 * S) - int(x0 * S))
        start = y * W * S * 3 + int(x0 * S) * 3
        buf[start:start + len(row)] = row


def ellipse(cx, cy, rx, ry, color):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        for x in range(int((cx - rx) * S), int((cx + rx) * S) + 1):
            dx = (x / S - cx) / rx
            dy = (y / S - cy) / ry
            if dx * dx + dy * dy <= 1.0:
                put(x, y, color)


def circle(cx, cy, r, color):
    ellipse(cx, cy, r, r, color)


def ring(cx, cy, rx, ry, thick, color):
    for y in range(int((cy - ry) * S), int((cy + ry) * S) + 1):
        for x in range(int((cx - rx) * S), int((cx + rx) * S) + 1):
            dx = (x / S - cx) / rx
            dy = (y / S - cy) / ry
            d = dx * dx + dy * dy
            inner = 1.0 - thick / min(rx, ry)
            if inner * inner <= d <= 1.0:
                put(x, y, color)


def line(x0, y0, x1, y1, thick, color):
    steps = max(int(abs(x1 - x0)), int(abs(y1 - y0)), 1) * 2
    for i in range(steps + 1):
        t = i / steps
        circle(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, thick / 2, color)


def polygon(points, color):
    ys = [p[1] for p in points]
    for y in range(int(min(ys) * S), int(max(ys) * S) + 1):
        yy = y / S
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= yy < y1) or (y1 <= yy < y0):
                nodes.append(x0 + (yy - y0) / (y1 - y0) * (x1 - x0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], yy, nodes[i + 1], yy + 1 / S, color)


def rrect(x0, y0, x1, y1, r, color):
    rect(x0 + r, y0, x1 - r, y1, color)
    rect(x0, y0 + r, x1, y1 - r, color)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        circle(cx, cy, r, color)


def heart(cx, cy, size, tilt, color):
    # two lobes plus a skewed triangle: deliberately crooked
    circle(cx - size * 0.42, cy - size * 0.28, size * 0.46, color)
    circle(cx + size * 0.50, cy - size * 0.16, size * 0.40, color)
    polygon([(cx - size * 0.82, cy - size * 0.05), (cx + size * 0.86, cy + size * 0.02),
             (cx + tilt, cy + size * 0.95)], color)


def draw():
    rect(0, 0, W, H, (250, 232, 204))
    rect(0, 0, W, 700, (244, 216, 182))
    # cafe wall panels + bunting
    for x in range(0, W, 256):
        rect(x, 0, x + 8, 700, (232, 198, 158))
    for i in range(9):
        x = 40 + i * 112
        y = 66 + (28 if i % 2 else 0)
        polygon([(x, y), (x + 84, y), (x + 42, y + 74)],
                ((214, 106, 84), (96, 164, 150), (238, 188, 92))[i % 3])
    line(0, 60, W, 60, 6, (150, 104, 66))
    # window, morning
    rrect(66, 190, 300, 470, 24, (150, 104, 66))
    rrect(86, 210, 280, 450, 16, (255, 242, 200))
    circle(222, 276, 38, (255, 206, 88))
    rect(176, 210, 190, 450, (150, 104, 66))
    # menu board
    rrect(742, 186, 962, 430, 18, (74, 84, 78))
    rrect(758, 202, 946, 414, 12, (56, 66, 62))
    for i in range(4):
        rect(786, 240 + i * 44, 918 - (i % 2) * 52, 254 + i * 44, (238, 232, 210))
    circle(852, 384, 22, (238, 188, 92))
    # counter
    rect(0, 742, W, H, (168, 112, 70))
    rect(0, 742, W, 776, (196, 140, 90))
    for x in range(0, W, 190):
        line(x, 776, x - 50, H, 5, (148, 96, 58))

    # ---- owl ----
    brown = (146, 102, 70)
    dark = (104, 70, 46)
    belly = (250, 234, 204)
    # feet on the counter
    for fx in (408, 486):
        for toe in (-26, 0, 26):
            line(fx, 742, fx + toe, 768, 13, (238, 168, 72))
    # body, slightly leaning with sleepiness
    ellipse(452, 540, 196, 228, brown)
    ellipse(452, 590, 138, 168, belly)
    # belly feather scallops
    for row in range(4):
        for col in range(3):
            ring(392 + col * 62 + (row % 2) * 28, 540 + row * 52, 30, 22, 6,
                 (226, 200, 160))
    # apron
    polygon([(368, 520), (536, 520), (566, 742), (338, 742)], (96, 150, 140))
    polygon([(368, 520), (536, 520), (544, 584), (360, 584)], (84, 134, 126))
    rect(352, 640, 552, 658, (238, 188, 92))
    rrect(414, 672, 492, 730, 12, (84, 134, 126))
    line(414, 690, 492, 690, 5, (66, 110, 104))
    # apron neck strap + bow
    line(404, 520, 428, 452, 14, (84, 134, 126))
    line(500, 520, 476, 452, 14, (84, 134, 126))
    # ear tufts, one flopped
    polygon([(330, 356), (306, 244), (396, 316)], dark)
    polygon([(574, 356), (640, 286), (520, 312)], dark)
    polygon([(344, 340), (330, 282), (382, 318)], brown)
    # face disc
    ellipse(452, 420, 156, 138, belly)
    ellipse(396, 420, 76, 84, (255, 246, 226))
    ellipse(508, 420, 76, 84, (255, 246, 226))
    # wide eye (left), half-shut sleepy eye (right)
    circle(396, 424, 46, (255, 255, 255))
    circle(396, 430, 26, (52, 40, 34))
    circle(406, 418, 9, (255, 255, 255))
    circle(508, 424, 46, (255, 255, 255))
    circle(508, 438, 24, (52, 40, 34))
    ellipse(508, 404, 48, 30, brown)          # drooping lid
    line(464, 424, 552, 416, 10, dark)        # lid line, slanted
    line(344, 366, 438, 352, 12, dark)        # raised brow
    line(472, 352, 548, 372, 12, dark)        # sleepy brow
    # beak, tiny yawn
    polygon([(428, 478), (478, 478), (453, 514)], (238, 168, 72))
    ellipse(453, 492, 15, 10, (176, 92, 72))
    circle(348, 492, 20, (244, 170, 150))
    circle(560, 492, 20, (244, 170, 150))
    # ruffled head feathers
    for x, y, dx, dy in ((420, 292, -18, -44), (462, 284, 6, -50), (500, 292, 30, -40)):
        line(x, y, x + dx, y + dy, 13, dark)
    # Zzz drifting up
    for cx, cy, s in ((640, 300, 16), (692, 238, 22), (756, 162, 30)):
        line(cx - s, cy - s, cx + s, cy - s, 9, (120, 140, 170))
        line(cx + s, cy - s, cx - s, cy + s, 9, (120, 140, 170))
        line(cx - s, cy + s, cx + s, cy + s, 9, (120, 140, 170))

    # ---- wings: one holding the milk pitcher, pouring ----
    ellipse(300, 580, 58, 128, dark)          # resting wing
    line(560, 540, 688, 470, 62, brown)       # pouring wing
    ellipse(596, 522, 66, 96, dark)
    # steel pitcher, tipped
    polygon([(664, 392), (792, 430), (756, 566), (648, 528)], (176, 190, 200))
    polygon([(664, 392), (792, 430), (782, 462), (660, 426)], (206, 218, 226))
    polygon([(788, 428), (848, 462), (786, 478)], (176, 190, 200))  # spout
    ring(656, 462, 34, 52, 13, (140, 156, 168))                      # handle
    ellipse(724, 416, 58, 20, (255, 252, 244))                       # milk surface
    # milk stream into the mug
    line(842, 466, 806, 646, 13, (255, 252, 244))
    line(842, 466, 812, 646, 6, (255, 255, 255))
    circle(806, 652, 14, (255, 252, 244))

    # ---- mug with crooked heart ----
    ellipse(792, 880, 168, 30, (226, 200, 168))       # saucer
    ellipse(792, 872, 150, 26, (250, 244, 230))
    rrect(664, 646, 920, 872, 34, (214, 106, 84))
    rect(664, 646, 920, 700, (226, 124, 100))
    ring(946, 758, 52, 74, 26, (214, 106, 84))        # handle
    ellipse(792, 660, 122, 34, (146, 94, 58))         # coffee
    ellipse(792, 656, 106, 28, (172, 116, 72))
    heart(786, 650, 40, 20, (255, 246, 226))          # crooked latte heart
    # steam
    for x in (726, 856):
        for i in range(24):
            t = i / 23
            circle(x + 16 * ((t * 6.28) % 1.0 - 0.5), 612 - t * 78, 5 - t * 2,
                   (252, 244, 230))
    # coffee beans scattered
    for x, y in ((150, 830), (216, 880), (120, 920), (610, 900), (950, 940)):
        ellipse(x, y, 26, 18, (110, 72, 46))
        line(x - 18, y + 8, x + 18, y - 8, 5, (76, 48, 30))
    # croissant on a plate, left
    ellipse(190, 716, 118, 24, (250, 244, 230))
    ellipse(190, 692, 92, 40, (226, 164, 90))
    ellipse(140, 700, 40, 30, (214, 146, 76))
    ellipse(240, 700, 40, 30, (214, 146, 76))
    line(168, 664, 176, 716, 7, (186, 120, 60))
    line(208, 664, 200, 716, 7, (186, 120, 60))


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        for x in range(W):
            acc = [0, 0, 0]
            for dy in range(S):
                base = ((y * S + dy) * W * S + x * S) * 3
                for dx in range(S):
                    i = base + dx * 3
                    acc[0] += buf[i]
                    acc[1] += buf[i + 1]
                    acc[2] += buf[i + 2]
            raw += bytes((acc[0] // 4, acc[1] // 4, acc[2] // 4))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    draw()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    size = write_png(os.path.join(out_dir, "entry.png"))
    print("entry.png %dx%d %d bytes" % (W, H, size))


if __name__ == "__main__":
    main()
