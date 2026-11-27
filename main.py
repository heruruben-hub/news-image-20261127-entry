"""News Image 27 November 2026 - a one-page newspaper front page.

Draws, with the Python standard library only, a 1024x1024 front page
for Friday 27 November 2026: masthead, dateline and five stories from
that day (Kuwait drone strike, Thanksgiving storm in the US, tanker
capsized off Ibiza, Gaza, and game 3 of the World Chess Championship),
each with a small drawn illustration, a headline and a short summary.
Writes the result to <MAKEFUN_OUTPUT_DIR>/entry.png (or /output).
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (246, 241, 231)
INK = (18, 18, 18)
NAVY = (31, 51, 80)
RED = (176, 30, 36)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
BORDER = (70, 70, 70)
GREY = (120, 120, 118)

# A small 5x7 bitmap font, one row per string, "1" is a set pixel.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "11110", "10001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01111", "10001", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00000", "00110", "01001", "01000", "11110", "01000", "01000"),
    "g": ("00000", "01110", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "11110", "10001", "10001", "10001", "10001"),
    "i": ("00000", "00100", "00000", "01100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "00010", "01100"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("00000", "01100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "11110", "10001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "11110", "10001", "10001", "11110", "10000", "10000"),
    "q": ("00000", "01111", "10001", "10001", "01111", "00001", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("00000", "01000", "01000", "11100", "01000", "01000", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "10001", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        self.rect(0, 0, w, h, bg)

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        x0 = max(x, 0)
        y0 = max(y, 0)
        x1 = min(x + w, self.w)
        y1 = min(y + h, self.h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = color

    def outline(self, x, y, w, h, color, t=2):
        self.rect(x, y, w, t, color)
        self.rect(x, y + h - t, w, t, color)
        self.rect(x, y, t, h, color)
        self.rect(x + w - t, y, t, h, color)

    def hline(self, x0, x1, y, color):
        if x1 < x0:
            x0, x1 = x1, x0
        self.rect(x0, y, x1 - x0 + 1, 1, color)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = math.isqrt(r * r - dy * dy)
            self.hline(cx - dx, cx + dx, cy + dy, color)

    def ring(self, cx, cy, r, color, t=2):
        for k in range(t):
            rr = r - k
            if rr <= 0:
                break
            for dy in range(-rr, rr + 1):
                dx = math.isqrt(rr * rr - dy * dy)
                self.set(cx - dx, cy + dy, color)
                self.set(cx + dx, cy + dy, color)

    def fill_poly(self, pts, color):
        ys = [p[1] for p in pts]
        n = len(pts)
        for y in range(min(ys), max(ys) + 1):
            xs = []
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= y < y1) or (y1 <= y < y0):
                    xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self.hline(int(xs[k]), int(xs[k + 1]), y, color)

    def text(self, s, x, y, scale, color):
        cx = x
        for ch in s:
            glyph = FONT.get(ch, FONT[" "])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, color)
            cx += 6 * scale
        return cx

    def text_width(self, s, scale):
        return len(s) * 6 * scale - scale if s else 0

    def text_centered(self, s, cx, y, scale, color):
        self.text(s, cx - self.text_width(s, scale) // 2, y, scale, color)

    def wrap(self, s, max_w, scale):
        words = s.split(" ")
        lines = []
        cur = ""
        for word in words:
            trial = word if not cur else cur + " " + word
            if self.text_width(trial, scale) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def paragraph_centered(self, s, cx, y, max_w, scale, color, line_h):
        lines = self.wrap(s, max_w, scale)
        for line in lines:
            self.text_centered(line, cx, y, scale, color)
            y += line_h
        return len(lines)


def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png(path, w, h, px):
    raw = b"".join(b"\x00" + bytes(px[y * w * 3:(y + 1) * w * 3])
                   for y in range(h))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    data = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", zlib.compress(raw, 9)) + _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)


# ---- story illustrations (each draws inside ix, iy, iw, ih) ----

def draw_drone(cv, ix, iy, iw, ih):
    cv.rect(ix, iy, iw, ih, (16, 28, 52))
    for fx, fy in [(0.08, 0.12), (0.20, 0.07), (0.35, 0.18), (0.55, 0.09),
                   (0.72, 0.15), (0.86, 0.07), (0.93, 0.22), (0.45, 0.26)]:
        cv.rect(ix + int(fx * iw), iy + int(fy * ih), 3, 3, WHITE)
    gy = iy + int(ih * 0.76)
    cv.rect(ix, gy, iw, ih - int(ih * 0.76), (52, 46, 40))
    for tx, tw, th in [(0.10, 0.24, 0.20), (0.42, 0.19, 0.16)]:
        bx = ix + int(tx * iw)
        bw = int(tw * iw)
        bh = int(th * ih)
        cv.rect(bx, gy - bh, bw, bh, (198, 198, 192))
        cv.rect(bx, gy - bh, bw, 5, (228, 228, 222))
        cv.rect(bx + 4, gy - bh - 8, bw - 8, 8, (160, 160, 154))
    cv.rect(ix + int(0.34 * iw), gy - 6, int(0.08 * iw), 6, (140, 140, 134))
    dx = ix + int(0.68 * iw)
    dy = iy + int(0.30 * ih)
    cv.line(ix + int(0.30 * iw), gy, dx - 8, dy + 8, (226, 205, 130))
    cv.line(ix + int(0.34 * iw), gy, dx + 6, dy + 8, (226, 205, 130))
    cv.rect(dx - 22, dy - 7, 44, 14, (24, 24, 26))
    cv.rect(dx - 34, dy - 16, 68, 4, (200, 200, 195))
    cv.rect(dx - 34, dy + 14, 68, 4, (200, 200, 195))
    cv.rect(dx - 34, dy - 16, 6, 4, (240, 240, 235))
    cv.rect(dx + 28, dy - 16, 6, 4, (240, 240, 235))
    cv.rect(dx - 3, dy - 10, 6, 6, RED)
    cv.rect(dx + 12, dy - 2, 5, 5, (255, 220, 90))


def draw_storm(cv, ix, iy, iw, ih):
    cv.rect(ix, iy, iw, ih // 3, (96, 104, 116))
    cv.rect(ix, iy + ih // 3, iw, ih // 3, (76, 84, 96))
    cv.rect(ix, iy + 2 * ih // 3, iw, ih - 2 * ih // 3, (58, 66, 78))
    for cx, cy, r in [(0.20, 0.16, 26), (0.34, 0.10, 32), (0.52, 0.16, 28),
                      (0.70, 0.10, 30), (0.86, 0.18, 24)]:
        cv.circle(ix + int(cx * iw), iy + int(cy * ih), r, (44, 50, 62))
    bx = ix + int(0.60 * iw)
    by = iy + int(0.42 * ih)
    cv.circle(bx, by, 34, (226, 118, 44))
    cv.circle(bx - 12, by - 8, 22, (238, 138, 60))
    cv.line(bx, by + 34, bx + 4, by + 62, (40, 40, 44))
    cv.rect(bx - 4, by + 62, 16, 12, (120, 82, 40))
    for fx, fy, c in [(0.12, 0.30, RED), (0.22, 0.44, (240, 200, 60)),
                      (0.32, 0.34, (70, 140, 200)), (0.80, 0.36, RED),
                      (0.88, 0.50, (240, 200, 60)), (0.16, 0.58, (70, 140, 200)),
                      (0.74, 0.60, (240, 200, 60)), (0.44, 0.62, RED)]:
        cv.rect(ix + int(fx * iw), iy + int(fy * ih), 5, 5, c)
    for k in range(9):
        x0 = ix + 12 + k * 32
        cv.line(x0, iy + 70, x0 - 12, iy + 118, (178, 198, 220))
        cv.line(x0 + 14, iy + 120, x0 + 2, iy + 168, (178, 198, 220))
    sy = iy + int(ih * 0.82)
    cv.rect(ix, sy, iw, ih - int(ih * 0.82), (36, 36, 42))
    for bx0, bh in [(0.02, 30), (0.10, 44), (0.84, 40), (0.93, 28)]:
        cv.rect(ix + int(bx0 * iw), sy - bh, 22, bh, (28, 28, 34))


def draw_tanker(cv, ix, iy, iw, ih):
    cv.rect(ix, iy, iw, int(ih * 0.45), (148, 198, 228))
    cv.rect(ix, iy + int(ih * 0.45), iw, ih - int(ih * 0.45),
            (46, 110, 160))
    for wy in (0.52, 0.66, 0.82, 0.94):
        for wx in (0.06, 0.30, 0.55, 0.78):
            cv.rect(ix + int(wx * iw), iy + int(wy * ih), 34, 3, WHITE)
    hx = ix + int(0.08 * iw)
    hy = iy + int(0.55 * ih)
    cv.fill_poly([(hx, hy), (hx + int(0.62 * iw), hy - 8),
                  (hx + int(0.68 * iw), hy + 22),
                  (hx + int(0.60 * iw), hy + 44), (hx, hy + 44)],
                 (28, 28, 32))
    cv.rect(hx + 6, hy + 30, int(0.56 * iw), 14, (150, 40, 36))
    cv.rect(hx + int(0.10 * iw), hy - 34, int(0.30 * iw), 34, (238, 238, 234))
    cv.rect(hx + int(0.14 * iw), hy - 28, 14, 10, (30, 30, 34))
    cv.rect(hx + int(0.20 * iw), hy - 28, 14, 10, (30, 30, 34))
    cv.rect(hx + int(0.44 * iw), hy - 52, 16, 20, (40, 40, 44))
    cv.circle(hx + int(0.48 * iw), hy - 60, 8, (120, 120, 118))
    cv.circle(hx + int(0.52 * iw), hy - 72, 6, (140, 140, 138))
    rx = ix + int(0.80 * iw)
    ry = iy + int(0.72 * ih)
    cv.fill_poly([(rx, ry), (rx + int(0.10 * iw), ry - int(0.20 * ih)),
                  (rx + int(0.18 * iw), ry - int(0.12 * ih)),
                  (rx + int(0.16 * iw), ry)], (122, 96, 66))
    cv.line(rx + int(0.09 * iw), ry - int(0.20 * ih),
            rx + int(0.09 * iw), ry - int(0.32 * ih), (70, 90, 50))
    for dx, dy in [(-16, -8), (0, -14), (16, -8), (-10, 4), (12, 2)]:
        cv.line(rx + int(0.09 * iw), ry - int(0.32 * ih),
                rx + int(0.09 * iw) + dx, ry - int(0.32 * ih) + dy,
                (70, 110, 60))


def draw_gaza(cv, ix, iy, iw, ih):
    cv.rect(ix, iy, iw, ih // 2, (206, 206, 200))
    cv.rect(ix, iy + ih // 2, iw, ih - ih // 2, (188, 188, 182))
    for cx, cy, r in [(0.16, 0.14, 20), (0.30, 0.09, 26), (0.84, 0.12, 22)]:
        cv.circle(ix + int(cx * iw), iy + int(cy * ih), r, (232, 232, 226))
    base = iy + ih
    heights = [0.34, 0.52, 0.28, 0.62, 0.42, 0.56, 0.30, 0.46]
    bw = iw // 8
    for k, hf in enumerate(heights):
        bh = int(hf * ih * 0.62)
        cv.rect(ix + k * bw + 2, base - bh, bw - 4, bh, (74, 74, 76))
    cv.rect(ix + 3 * bw + 8, base - int(0.62 * ih * 0.62) - 26, 3, 26,
            (74, 74, 76))
    dx = ix + int(0.70 * iw)
    dy = iy + int(0.30 * ih)
    cv.circle(dx, dy, 11, WHITE)
    cv.circle(dx + 12, dy - 8, 7, WHITE)
    cv.fill_poly([(dx - 6, dy - 4), (dx - 30, dy - 26), (dx - 12, dy + 2)],
                 WHITE)
    cv.fill_poly([(dx - 4, dy + 6), (dx - 22, dy + 20), (dx + 2, dy + 10)],
                 (228, 228, 222))
    cv.rect(dx + 18, dy - 9, 6, 3, (220, 140, 60))


def draw_chess(cv, ix, iy, iw, ih):
    size = int(min(iw, ih) * 0.94)
    bx = ix + (iw - size) // 2
    by = iy + (ih - size) // 2
    cv.rect(bx - 6, by - 6, size + 12, size + 12, (60, 44, 30))
    cell = size // 8
    for r in range(8):
        for c in range(8):
            col = (238, 232, 220) if (r + c) % 2 == 0 else (42, 42, 46)
            cv.rect(bx + c * cell, by + r * cell, cell, cell, col)

    def king(cx, cy, body, edge):
        cv.rect(cx - cell // 3, cy + cell // 4, 2 * cell // 3, cell // 6, body)
        cv.circle(cx, cy - cell // 8, cell // 3, body)
        cv.ring(cx, cy - cell // 8, cell // 3, edge, 2)
        cv.rect(cx - 3, cy - cell // 2, 6, cell // 4, body)
        cv.rect(cx - cell // 6, cy - cell // 2 + 6, cell // 3, 5, body)

    king(bx + 2 * cell + cell // 2, by + 5 * cell + cell // 2,
         (250, 250, 248), (30, 30, 30))
    king(bx + 5 * cell + cell // 2, by + 2 * cell + cell // 2,
         (36, 36, 38), (220, 220, 214))


STORIES_TOP = [
    ("DRONE STRIKE IN KUWAIT",
     "Two Italian workers killed; Iran denies role", draw_drone),
    ("THANKSGIVING STORM",
     "Macy's 100th parade postponed; 500,000 lose power", draw_storm),
    ("TANKER CAPSIZES OFF IBIZA",
     "One dead; 7,000 tonnes of diesel aboard", draw_tanker),
]

STORIES_BOTTOM = [
    ("GAZA: 10 KILLED",
     "Hamas weighs its response", draw_gaza),
    ("CHESS: GAME 3 DRAWN",
     "Gukesh and Sindarov level at the World Championship", draw_chess),
]


def story_card(cv, x, y, w, h, headline, summary, draw_fn, img_h):
    cv.rect(x, y, w, h, CARD)
    cv.outline(x, y, w, h, BORDER, 2)
    draw_fn(cv, x + 12, y + 12, w - 24, img_h)
    cx = x + w // 2
    hy = y + 12 + img_h + 14
    n = cv.paragraph_centered(headline, cx, hy, w - 28, 3, INK, 28)
    sy = hy + n * 28 + 10
    cv.paragraph_centered(summary, cx, sy, w - 28, 2, (40, 40, 40), 19)


def build():
    cv = Canvas(W, H, PAPER)
    cv.rect(24, 24, 976, 104, NAVY)
    cv.text_centered("THE WORLD TODAY", W // 2, 48, 8, WHITE)
    cv.text_centered("FRIDAY 27 NOVEMBER 2026", W // 2, 144, 4, RED)
    cv.rect(24, 184, 976, 3, NAVY)
    top_y, top_h = 196, 380
    for k, (head, summ, fn) in enumerate(STORIES_TOP):
        x = 24 + k * (309 + 24) if k < 2 else 24 + 2 * (309 + 24) + 1
        w = 310 if k == 1 else 309
        story_card(cv, x, top_y, w, top_h, head, summ, fn, 176)
    bot_y, bot_h = 600, 360
    for k, (head, summ, fn) in enumerate(STORIES_BOTTOM):
        x = 24 + k * (476 + 24)
        story_card(cv, x, bot_y, 476, bot_h, head, summ, fn, 188)
    cv.text_centered("FIVE STORIES FROM AROUND THE GLOBE - "
                     "FRIDAY 27 NOVEMBER 2026", W // 2, 972, 2, INK)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    cv = build()
    write_png(os.path.join(out_dir, "entry.png"), W, H, cv.px)


if __name__ == "__main__":
    main()
