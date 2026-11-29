#!/usr/bin/env python3
"""THE WORLD TODAY - Saturday 28 November 2026.

A code-drawn newspaper front page summing up the world's news of
Saturday 28 November 2026. Drawn with the Python standard library only:
a 5x7 bitmap font, vector shapes and a hand-written PNG encoder.
Writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""
import os
import struct
import zlib

W, H = 1024, 1024

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (178, 34, 28)
BLUE = (28, 66, 128)
GREY = (110, 108, 100)
LIGHT = (226, 222, 210)
MAPLAND = (196, 204, 188)
MAPSEA = (222, 232, 238)
GOLD = (214, 158, 46)

# ---------------------------------------------------------------- font
# 5x7 bitmap font: each glyph is 7 rows of 5 bits, top row first.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    'a': ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    'b': ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    'c': ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    'd': ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    'e': ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    'f': ("00110", "01000", "01000", "11110", "01000", "01000", "01000"),
    'g': ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    'h': ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    'i': ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    'j': ("00010", "00000", "00110", "00010", "00010", "10010", "01100"),
    'k': ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    'l': ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    'm': ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    'n': ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    'o': ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    'p': ("00000", "00000", "11110", "10001", "10001", "11110", "10000"),
    'q': ("00000", "00000", "01111", "10001", "10001", "01111", "00001"),
    'r': ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    's': ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    't': ("01000", "01000", "11100", "01000", "01000", "01000", "00110"),
    'u': ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    'v': ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    'w': ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    'x': ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    'y': ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    'z': ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '*': ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '@': ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    '[': ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    ']': ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
    '|': ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
    '~': ("00000", "00000", "01001", "10110", "00000", "00000", "00000"),
    '^': ("00100", "01010", "10001", "00000", "00000", "00000", "00000"),
}


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def text_h(scale):
    return 7 * scale


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def rect(self, x, y, w, h, c):
        for yy in range(max(0, y), min(self.h, y + h)):
            base = (yy * self.w + max(0, x)) * 3
            for xx in range(max(0, x), min(self.w, x + w)):
                self.px[base], self.px[base + 1], self.px[base + 2] = c
                base += 3

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill:
                    if d <= r * r:
                        self.set(xx, yy, c)
                else:
                    if r * r - 2 * r <= d <= r * r:
                        self.set(xx, yy, c)

    def poly(self, pts, c):
        # scanline fill of a simple polygon
        ys = [p[1] for p in pts]
        for y in range(max(0, min(ys)), min(self.h, max(ys) + 1)):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                for x in range(int(xs[k]), int(xs[k + 1]) + 1):
                    self.set(x, y, c)

    def polyline(self, pts, c):
        for i in range(len(pts)):
            x0, y0 = pts[i]
            x1, y1 = pts[(i + 1) % len(pts)]
            self.line(x0, y0, x1, y1, c)

    def glyph(self, x, y, ch, scale, c):
        rows = FONT.get(ch, FONT['?'])
        for r, row in enumerate(rows):
            for col, bit in enumerate(row):
                if bit == '1':
                    self.rect(x + col * scale, y + r * scale, scale, scale, c)

    def text(self, x, y, s, scale, c=INK):
        for ch in s:
            self.glyph(x, y, ch, scale, c)
            x += 6 * scale
        return x

    def text_c(self, cx, y, s, scale, c=INK):
        self.text(cx - text_w(s, scale) // 2, y, s, scale, c)

    def text_r(self, rx, y, s, scale, c=INK):
        self.text(rx - text_w(s, scale), y, s, scale, c)


def wrap(s, max_chars):
    words, lines, cur = s.split(' '), [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(cv, x, y, s, scale, max_w, c=INK, leading=None):
    max_chars = max_w // (6 * scale)
    lh = leading or (7 * scale + 4)
    for line in wrap(s, max_chars):
        cv.text(x, y, line, scale, c)
        y += lh
    return y


# ---------------------------------------------------------------- png
def png_bytes(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack('>I', len(data)) + tag + data
        return out + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', comp) + chunk(b'IEND', b''))

# ---------------------------------------------------------------- page
MX = 36            # side margin
RX = W - MX        # right edge


def rule(cv, y, t=3):
    cv.hline(MX, y, RX - MX, INK, t)


def draw_burst(cv, cx, cy, r, c1, c2):
    # jagged explosion starburst
    import math
    pts = []
    spikes = 14
    for i in range(spikes * 2):
        ang = math.pi * i / spikes
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((int(cx + rr * math.cos(ang)), int(cy + rr * math.sin(ang))))
    cv.poly(pts, c1)
    cv.polyline(pts, c2)
    cv.circle(cx, cy, r // 3, c2, fill=True)


def draw_masthead(cv):
    cv.hline(0, 0, W, INK, 6)
    cv.text_c(W // 2, 18, "THE WORLD TODAY", 8, INK)
    rule(cv, 82, 2)
    cv.text(MX, 92, "SATURDAY 28 NOVEMBER 2026", 3, RED)
    cv.text_r(RX, 92, "ONE DAY - ONE PAGE - ALL THE NEWS", 2, GREY)
    rule(cv, 116, 3)
    rule(cv, 121, 1)


def draw_lead(cv):
    y = 132
    cv.text(MX, y, "AFGHANISTAN", 3, RED)
    cv.text(MX + text_w("AFGHANISTAN", 3) + 18, y + 4, "THE DAY'S LEAD STORY", 2, GREY)
    y += 30
    cv.text(MX, y, "SCHOOL BLAST KILLS SEVEN", 4, INK)
    y += 34
    cv.text(MX, y, "IN EASTERN AFGHANISTAN", 4, INK)
    # illustration, right of the deck
    ix, iy, iw, ih = 700, 132, 288, 176
    cv.rect(ix, iy, iw, ih, MAPSEA)
    cv.rect(ix, iy, iw, ih, INK)  # placeholder cleared below (border only)
    cv.rect(ix + 2, iy + 2, iw - 4, ih - 4, MAPSEA)
    # ground + school building
    cv.rect(ix + 2, iy + 128, iw - 4, 46, (168, 158, 132))
    cv.rect(ix + 40, iy + 84, 120, 46, (232, 224, 200))
    cv.poly([(ix + 30, iy + 86), (ix + 100, iy + 58), (ix + 170, iy + 86)], (150, 60, 44))
    for wx in (ix + 52, ix + 82, ix + 112, ix + 138):
        cv.rect(wx, iy + 96, 12, 14, (60, 70, 90))
    cv.rect(ix + 92, iy + 112, 16, 18, (90, 60, 40))
    # depot shed behind the blast
    cv.rect(ix + 196, iy + 104, 62, 26, (120, 100, 80))
    cv.poly([(ix + 192, iy + 106), (ix + 227, iy + 88), (ix + 262, iy + 106)], (90, 70, 55))
    # explosion burst over the depot
    draw_burst(cv, ix + 227, iy + 62, 40, GOLD, RED)
    draw_burst(cv, ix + 227, iy + 62, 22, (240, 220, 120), RED)
    # smoke dots
    for sx, sy, sr in ((ix + 60, iy + 40, 7), (ix + 90, iy + 28, 9),
                       (ix + 120, iy + 44, 6), (ix + 250, iy + 30, 8)):
        cv.circle(sx, sy, sr, (150, 148, 142), fill=True)
    cv.text_c(ix + iw // 2, iy + ih - 18, "KUNAR PROVINCE", 2, INK)
    # deck text, left column
    dy = 132 + 30 + 34 + 34 + 8
    dy = para(cv, MX, dy,
              "An explosion at a depot storing mining explosives beside a "
              "middle school in Asadabad, Kunar province, killed seven "
              "pupils and injured about 97 people on Saturday morning, "
              "officials said. (AP / Reuters)",
              2, 640)
    cv.text(MX, dy + 2, "Seven dead, about 97 hurt - toll may rise", 2, RED)
    return dy + 26

def draw_stories(cv, y0):
    rule(cv, y0, 2)
    y0 += 12
    col_w = 464
    x2 = MX + col_w + 24
    # --- Taiwan (left) ---
    x = MX
    cv.text(x, y0, "TAIWAN", 3, RED)
    cv.text(x, y0 + 26, "VOTERS BACK NUCLEAR POWER", 3, INK)
    cv.text(x, y0 + 52, "AND THE RULING PARTY GAINS", 3, INK)
    by = y0 + 86
    by = para(cv, x, by,
              "Taiwan voted for mayors and county chiefs in 22 races, "
              "and in a referendum on nuclear power. The opposition KMT "
              "won 11 seats, the ruling DPP 10; the DPP flipped "
              "Taichung. The referendum passed, 7.4m to 4.6m, to scrap "
              "the nuclear-free policy. China sent 33 warplanes and 8 "
              "warships around the island. (Focus Taiwan / SCMP)",
              2, col_w, leading=15)
    left_end = by + 2
    # --- Victoria (right) ---
    x = x2
    cv.text(x, y0, "AUSTRALIA", 3, RED)
    cv.text(x, y0 + 26, "LANDSLIDE ENDS 12 YEARS", 3, INK)
    cv.text(x, y0 + 52, "OF LABOR IN VICTORIA", 3, INK)
    by = y0 + 86
    by = para(cv, x, by,
              "Australia's conservatives won a landslide in Victoria on "
              "Saturday, ending 12 years of Labor rule in the bellwether "
              "state. Liberal leader Jess Wilson, 36, will become "
              "premier; Labor was reduced to a handful of seats and its "
              "premier lost his own seat. (ABC / AP)",
              2, col_w, leading=15)
    right_end = by + 2
    cv.vline(MX + col_w + 12, y0, max(left_end, right_end) - y0, GREY, 1)
    return max(left_end, right_end) + 10


# ---------------------------------------------------------------- map
# Rough continent outlines as (lon, lat) points, equirectangular.
CONTINENTS = [
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-124, 42),
     (-120, 34), (-117, 32), (-110, 24), (-105, 20), (-97, 16), (-90, 14),
     (-86, 12), (-83, 9), (-79, 9), (-83, 15), (-88, 18), (-90, 21),
     (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 25), (-80, 32),
     (-76, 35), (-74, 40), (-70, 42), (-66, 45), (-60, 47), (-55, 47),
     (-60, 50), (-65, 58), (-68, 58), (-75, 62), (-85, 66), (-95, 68),
     (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68)],
    [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -41), (-58, -38), (-52, -33),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-77, 8)],
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36),
     (10, 37), (11, 34), (19, 32), (25, 32), (30, 31), (32, 31),
     (35, 28), (37, 22), (39, 18), (43, 12), (48, 11), (51, 12),
     (46, 5), (41, 0), (40, -5), (40, -10), (36, -18), (33, -26),
     (28, -33), (20, -35), (17, -32), (15, -27), (12, -18), (13, -12),
     (12, -6), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
     (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60),
     (5, 62), (10, 64), (13, 66), (18, 69), (25, 71), (32, 70), (40, 68),
     (50, 69), (60, 69), (70, 72), (75, 73), (85, 74), (95, 76),
     (105, 77), (115, 76), (125, 74), (135, 72), (145, 72), (155, 70),
     (162, 66), (170, 67), (178, 65), (178, 64), (170, 60), (162, 58),
     (158, 52), (155, 50), (150, 59), (142, 55), (141, 50), (140, 40),
     (135, 35), (130, 33), (127, 35), (122, 38), (120, 32), (122, 28),
     (118, 25), (110, 20), (108, 12), (105, 9), (103, 2), (100, 6),
     (98, 10), (95, 15), (92, 21), (89, 22), (86, 20), (80, 15),
     (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (61, 25),
     (57, 26), (54, 27), (51, 29), (48, 30), (44, 29), (42, 31),
     (39, 32), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40),
     (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-3, 50)],
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 35), (140, 38),
     (141, 41), (143, 43), (145, 44), (142, 45), (140, 42), (139, 38),
     (137, 37), (135, 35), (132, 33)],
    [(113, -22), (114, -30), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (137, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
    [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
     (174, -41), (172, -43), (168, -46)],
    [(-45, 60), (-40, 64), (-32, 68), (-22, 70), (-20, 74), (-25, 76),
     (-35, 77), (-50, 76), (-55, 73), (-53, 70), (-50, 65), (-48, 62)],
]

# (number, lon, lat, short label)
MARKERS = [
    (1, 71, 35, "Kunar"),
    (2, 47, 25, "Riyadh"),
    (3, 121, 25, "Taipei"),
    (4, 145, -38, "Melbourne"),
    (5, 31, 50, "Kyiv"),
    (6, 2, 49, "Paris"),
    (7, -4, 40, "Madrid"),
    (8, -87, 14, "Tegucigalpa"),
]


def draw_map(cv, y0):
    rule(cv, y0, 2)
    y0 += 10
    cv.text(MX, y0, "THE DAY ON THE MAP", 3, INK)
    cv.text_r(RX, y0 + 4, "Numbers match the stories below", 2, GREY)
    my = y0 + 26
    mh = 84
    mx0, mx1 = MX, RX
    cv.rect(mx0, my, mx1 - mx0, mh, MAPSEA)
    cv.rect(mx0, my, mx1 - mx0, mh, INK)
    cv.rect(mx0 + 1, my + 1, mx1 - mx0 - 2, mh - 2, MAPSEA)

    def px(lon):
        return int(mx0 + (lon + 180) / 360.0 * (mx1 - mx0))

    def py(lat):
        return int(my + (85 - lat) / 140.0 * mh)

    for cont in CONTINENTS:
        pts = [(px(lon), py(lat)) for lon, lat in cont]
        cv.poly(pts, MAPLAND)
        cv.polyline(pts, (90, 100, 90))
    for num, lon, lat, _lab in MARKERS:
        cx, cy = px(lon), py(lat)
        if num == 6:
            cx += 8
            cy -= 5
        if num == 7:
            cx -= 8
            cy += 5
        cv.circle(cx, cy, 10, RED, fill=True)
        cv.circle(cx, cy, 10, INK, fill=False)
        cv.text(cx - 3, cy - 7, str(num), 2, (255, 255, 255))
    ly = my + mh + 8
    leg1 = "1 Kunar - school blast   2 Riyadh - missile stopped   3 Taipei - elections"
    leg2 = "4 Melbourne - Labor routed   5 Kyiv - drone war   6 Paris - marches"
    leg3 = "7 Madrid - Spain votes Sun   8 Tegucigalpa - bus crash, 9 dead"
    cv.text(MX, ly, leg1, 2, INK)
    cv.text(MX, ly + 16, leg2, 2, INK)
    cv.text(MX, ly + 32, leg3, 2, INK)
    return ly + 32 + 14

BRIEF_LEFT = [
    "RIYADH - Saudi defences stopped a Houthi missile. (Reuters)",
    "DRONES - Russia claims a record 1,246 drones downed. (Reuters)",
    "KYIV - Zelenskyy denounces Trump for calling Putin a \"friend\". "
    "(Hindu)",
    "WASHINGTON - Hackers breached the US Air Force Cloud One. (Reuters)",
]
BRIEF_RIGHT = [
    "HONDURAS - Bus plunges into a ravine: 9 killed, 28 hurt. (Reuters)",
    "PARIS - Marches on violence against women drew 44,500. (Reuters)",
    "MADRID - Spain votes Sunday; final polls put the PP ahead. (Reuters)",
    "SPORT - Palmeiras win the Libertadores 1-0; Kabayel keeps WBC belt.",
]


def draw_brief(cv, y0):
    rule(cv, y0, 2)
    y0 += 10
    cv.text(MX, y0, "IN BRIEF", 3, INK)
    y0 += 26
    col_w = 464
    y1 = y0
    for item in BRIEF_LEFT:
        y1 = para(cv, MX, y1, item, 2, col_w, leading=15)
        y1 += 2
    y2 = y0
    for item in BRIEF_RIGHT:
        y2 = para(cv, MX + col_w + 24, y2, item, 2, col_w, leading=15)
        y2 += 2
    return max(y1, y2) + 4


def draw_datecheck(cv, y0):
    cv.rect(MX, y0, RX - MX, 68, LIGHT)
    cv.rect(MX, y0, RX - MX, 68, INK)
    cv.rect(MX + 2, y0 + 2, RX - MX - 4, 64, LIGHT)
    cv.text(MX + 10, y0 + 7, "DATE CHECK - LEFT OUT ON PURPOSE", 2, RED)
    items = [
        "Germany budget, 556bn euros: passed Fri 27 Nov, reported Sat.",
        "Kenya cult verdict, 123 deaths: Fri 27 Nov, not a Sat event.",
        "OpenAI v Apple filed Fri 27 Nov; Myanmar strike Thu 26 Nov.",
    ]
    yy = y0 + 25
    for it in items:
        cv.text(MX + 10, yy, "- " + it, 2, INK)
        yy += 14
    return y0 + 68


def draw_footer(cv, y0):
    cv.text(MX, y0, "Sources: AP, Reuters, AFP, Focus Taiwan, SCMP, ABC, Al Jazeera, "
            "The Hindu.", 2, GREY)


def build():
    cv = Canvas(W, H, PAPER)
    draw_masthead(cv)
    y = draw_lead(cv)
    y = draw_stories(cv, y)
    y = draw_map(cv, y)
    y = draw_brief(cv, y)
    y = draw_datecheck(cv, y)
    draw_footer(cv, y + 4)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(build())
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
