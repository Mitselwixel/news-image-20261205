#!/usr/bin/env python3
"""THE WORLD TODAY - front page for Saturday 5 December 2026.

Draws a 1024x1024 newspaper front page as a PNG using only the Python
standard library (zlib + struct for PNG encoding, a small built-in 5x7
bitmap font for all text). No Pillow, no third-party libraries, no
external images or fonts. Run with: python3 main.py
Writes /output/entry.png
"""

import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- colours
WHITE = (255, 255, 255)
PAPER = (252, 250, 244)
INK = (18, 18, 18)
BLACK = (0, 0, 0)
GREY = (110, 110, 105)
LGREY = (228, 225, 216)
MIDGREY = (180, 178, 170)
RED = (178, 34, 34)
DARKRED = (120, 20, 20)
ORANGE = (228, 118, 20)
YELLOW = (240, 198, 40)
BLUE = (40, 90, 160)
LBLUE = (198, 220, 240)
GREEN = (96, 140, 84)
TAN = (212, 196, 162)
DARK = (42, 42, 46)
SMOKE = (150, 150, 148)
ROAD = (90, 90, 92)

canvas = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        canvas[i], canvas[i + 1], canvas[i + 2] = c


def fill_rect(x, y, w, h, c):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = yy * W * 3 + x0 * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            canvas[i], canvas[i + 1], canvas[i + 2] = c


def hline(x, y, w, c):
    fill_rect(x, y, w, 1, c)


def vline(x, y, h, c):
    fill_rect(x, y, 1, h, c)


def rect(x, y, w, h, c, t=1):
    fill_rect(x, y, w, t, c)
    fill_rect(x, y + h - t, w, t, c)
    fill_rect(x, y, t, h, c)
    fill_rect(x + w - t, y, t, h, c)


def line(x0, y0, x1, y1, c):
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        set_px(x0, y0, c)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def fill_circle(cx, cy, r, c, clip=None):
    # clip, when given, is (x0, y0, x1, y1): no pixel is drawn outside it.
    for yy in range(cy - r, cy + r + 1):
        if clip is not None and not (clip[1] <= yy < clip[3]):
            continue
        d = yy - cy
        if abs(d) > r:
            continue
        dx = int((r * r - d * d) ** 0.5)
        x0 = cx - dx
        w = 2 * dx + 1
        if clip is not None:
            if x0 < clip[0]:
                w -= clip[0] - x0
                x0 = clip[0]
            if x0 + w > clip[2]:
                w = clip[2] - x0
            if w <= 0:
                continue
        fill_rect(x0, yy, w, 1, c)


def fill_poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                t = (y - y0) / (y1 - y0)
                xs.append(x0 + t * (x1 - x0))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            fill_rect(int(xs[i]), y, int(xs[i + 1]) - int(xs[i]) + 1, 1, c)


# ---------------------------------------------------------------- 5x7 font
def _g(*rows):
    return rows


FONT = {
    'A': _g("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': _g("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': _g("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': _g("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': _g("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': _g("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': _g("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': _g("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': _g("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': _g("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': _g("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': _g("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': _g("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': _g("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': _g("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': _g("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': _g("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': _g("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': _g("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': _g("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': _g("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': _g("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': _g("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    'X': _g("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': _g("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': _g("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': _g("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': _g("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': _g("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': _g("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': _g("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': _g("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': _g("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': _g("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': _g("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': _g("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': _g("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': _g("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': _g("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': _g("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': _g("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": _g("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '-': _g("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '(': _g("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': _g("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': _g("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '%': _g("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '$': _g("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '&': _g("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '!': _g("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': _g("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '"': _g("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    '+': _g("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': _g("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '*': _g("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    '>': _g("10000", "01000", "00100", "00010", "00100", "01000", "10000"),
    '<': _g("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
}


def text_w(s, sc):
    return len(s) * 6 * sc - sc


def draw_text(x, y, s, sc, c, bold=False):
    s = s.upper()
    cx = x
    for ch in s:
        g = FONT.get(ch, FONT[' '])
        for r in range(7):
            row = g[r]
            for col in range(5):
                if row[col] == '1':
                    fill_rect(cx + col * sc, y + r * sc, sc, sc, c)
                    if bold:
                        fill_rect(cx + col * sc + 1, y + r * sc, sc, sc, c)
        cx += 6 * sc
    return cx


def draw_centered(x, y, w, s, sc, c, bold=False):
    tw = text_w(s, sc)
    draw_text(x + (w - tw) // 2, y, s, sc, c, bold)


def wrap(s, maxw, sc):
    words = s.split()
    lines = []
    cur = ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if text_w(t, sc) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def para(x, y, w, s, sc, c, leading=3):
    for ln in wrap(s, w, sc):
        draw_text(x, y, ln, sc, c)
        y += 7 * sc + leading
    return y


def story(x, y, w, head, body, head_sc=1):
    """One column story: bold headline, then body text. Returns new y."""
    y = para(x, y, w, head, head_sc, INK, leading=2)
    y += 2
    y = para(x, y, w, body, 1, INK, leading=3)
    return y + 6


def section_bar(x, y, w, label):
    fill_rect(x, y, w, 22, BLACK)
    draw_text(x + 8, y + 7, label, 1, WHITE, bold=True)
    return y + 22


# ---------------------------------------------------------------- page build
def build():
    fill_rect(0, 0, W, H, PAPER)
    M = 28                      # margin
    CW = W - 2 * M              # content width = 968

    # ---- masthead
    hline(M, 14, CW, BLACK)
    draw_centered(M, 24, CW, "THE WORLD TODAY", 6, INK, bold=True)
    hline(M, 76, CW, BLACK)
    # dateline row
    draw_text(M, 84, "SATURDAY 5 DECEMBER 2026", 2, INK, bold=True)
    right = "NO. 339  -  PRICE $2.50"
    draw_text(M + CW - text_w(right, 1), 88, right, 1, GREY)
    hline(M, 106, CW, BLACK)
    hline(M, 109, CW, BLACK)

    # ---- lead headline
    draw_text(M, 122, "TUNNEL FIRE KILLS 26", 4, INK, bold=True)
    draw_text(M, 158, "IN FUJIAN, CHINA", 4, DARKRED, bold=True)
    draw_text(M, 192,
              "A TRUCK FIRE IN A HIGHWAY TUNNEL KILLS 26 PEOPLE IN FUJIAN PROVINCE.",
              1, GREY)

    # ---- lead illustration (tunnel scene), left; lead text + index, right
    ix, iy, iw, ih = M, 210, 532, 168
    rect(ix, iy, iw, ih, BLACK, 2)
    fill_rect(ix + 2, iy + 2, iw - 4, ih - 4, DARK)
    # tunnel arch (clipped to the illustration box so it cannot spill
    # below the box onto the columns underneath)
    fill_circle(ix + 266, iy + 150, 118, BLACK,
                clip=(ix + 2, iy + 2, ix + iw - 2, iy + ih - 2))
    fill_rect(ix + 148, iy + 150, 236, 16, BLACK)
    # road
    fill_rect(ix + 2, iy + 132, iw - 4, 34, ROAD)
    fill_rect(ix + 2, iy + 147, iw - 4, 2, YELLOW)
    # tunnel wall lights (emergency lights)
    for lx in (ix + 40, ix + 130, ix + 400, ix + 490):
        fill_circle(lx, iy + 46, 7, RED)
        fill_circle(lx, iy + 46, 3, YELLOW)
    # truck
    fill_rect(ix + 180, iy + 96, 150, 38, ORANGE)
    fill_rect(ix + 330, iy + 108, 46, 26, ORANGE)
    fill_rect(ix + 338, iy + 112, 22, 12, LBLUE)
    fill_rect(ix + 180, iy + 96, 150, 6, DARKRED)
    fill_circle(ix + 210, iy + 136, 9, BLACK)
    fill_circle(ix + 300, iy + 136, 9, BLACK)
    fill_circle(ix + 352, iy + 136, 9, BLACK)
    # flames above the truck
    fill_poly([(ix + 210, iy + 96), (ix + 228, iy + 62), (ix + 246, iy + 96)], YELLOW)
    fill_poly([(ix + 250, iy + 96), (ix + 272, iy + 70), (ix + 292, iy + 96)], ORANGE)
    fill_poly([(ix + 296, iy + 96), (ix + 312, iy + 74), (ix + 326, iy + 96)], YELLOW)
    # smoke
    fill_circle(ix + 240, iy + 52, 16, SMOKE)
    fill_circle(ix + 268, iy + 38, 20, SMOKE)
    fill_circle(ix + 300, iy + 52, 14, SMOKE)
    fill_circle(ix + 330, iy + 40, 12, SMOKE)
    # light beams
    line(ix + 40, iy + 52, ix + 150, iy + 120, YELLOW)
    line(ix + 490, iy + 52, ix + 380, iy + 120, YELLOW)
    draw_text(ix + 8, iy + ih - 16,
              "EMERGENCY CREWS AT THE TUNNEL AFTER THE FIRE.", 1, WHITE)

    # lead text, right of illustration
    lx = ix + iw + 20
    lw = M + CW - lx
    y = iy + 2
    y = para(lx, y, lw,
             "A TRUCK CAUGHT FIRE INSIDE A HIGHWAY TUNNEL IN FUJIAN "
             "PROVINCE, CHINA, ON SATURDAY, KILLING 26 PEOPLE. RESCUE "
             "TEAMS WORKED THROUGH SMOKE AND HEAT TO REACH THOSE "
             "TRAPPED INSIDE. THE CAUSE OF THE FIRE IS UNDER "
             "INVESTIGATION.", 1, INK, leading=3)
    y += 8
    hline(lx, y, lw, MIDGREY)
    y += 8
    # index box
    fill_rect(lx, y, lw, 62, LGREY)
    rect(lx, y, lw, 62, BLACK, 1)
    draw_text(lx + 8, y + 6, "INSIDE TODAY", 1, RED, bold=True)
    para(lx + 8, y + 20, lw - 16,
         "WORLD - INDONESIA - MARKETS - SCIENCE - PEOPLE - MAP - TIMELINE",
         1, INK, leading=3)
    y += 62
    draw_text(lx, y + 10, "26 DEAD IN FUJIAN - THE DAY'S TOP STORY.",
              1, GREY)

    # ---- three columns
    col_y = 396
    hline(M, col_y - 6, CW, BLACK)
    col_w = 312
    gap = 16
    xs = [M, M + col_w + gap, M + 2 * (col_w + gap)]

    # WORLD
    y = section_bar(xs[0], col_y, col_w, "WORLD")
    y = story(xs[0], y + 8, col_w, "MINE ATTACK IN PAKISTAN",
              "Militants attack the Reko Diq copper-gold mine, kill five "
              "and take foreign hostages, including Australians. Hundreds "
              "are rescued.")
    y = story(xs[0], y, col_w, "F-16 DOWN NEAR HORMUZ",
              "A US F-16 crashes near the Strait of Hormuz and its pilot "
              "is rescued. US strikes on Iran's Qeshm Island are reported.")
    y = story(xs[0], y, col_w, "KYIV HIT BY MISSILES",
              "A Russian missile barrage on Kyiv kills at least two people "
              "and wounds 17. A missile hits a shopping centre.")
    y = story(xs[0], y, col_w, "BLAST AT SAROV CENTRE",
              "An explosion at a Russian nuclear research centre in Sarov "
              "kills five people.")
    y = story(xs[0], y, col_w, "MIGRANTS DIE OFF TUNISIA",
              "At least 23 migrants, including four children, die off the "
              "coast of Tunisia.")
    y = story(xs[0], y, col_w, "MI6: 600,000 RUSSIANS KILLED",
              "Britain's MI6 chief says more than 600,000 Russian troops "
              "have been killed in Ukraine since 2022, with total "
              "casualties above 1.6 million.")

    # INDONESIA
    y = section_bar(xs[1], col_y, col_w, "INDONESIA")
    y = story(xs[1], y + 8, col_w, "JOKOWI DENIES PLOT CLAIMS",
              "Former president Jokowi denies involvement in wiretapping, "
              "treason and an alleged plot against President Prabowo.")
    y = story(xs[1], y, col_w, "PAPUA UNREST: 62 DEAD",
              "Unrest in Papua leaves 62 dead, worst in Wamena with 39.")
    y = story(xs[1], y, col_w, "KENDARI DORMITORY ATTACK",
              "Police name three suspects in the Kendari attack on a "
              "Papuan student dormitory in which two students died.")
    y = story(xs[1], y, col_w, "BALIKPAPAN REFINERY FIRE OUT",
              "A fire in tank R3 at Pertamina's Balikpapan refinery is put "
              "out in under two hours. No casualties; operations normal.")
    y = story(xs[1], y, col_w, "30% TOLL CUT FOR HOLIDAYS",
              "The government plans a 30% toll discount for the "
              "Christmas-New Year holiday.")
    y = story(xs[1], y, col_w, "LAYOFFS HIT 80,801 IN 2026",
              "Layoffs across 2026 reach 80,801 workers.")

    # MARKETS & SCIENCE
    y = section_bar(xs[2], col_y, col_w, "MARKETS & SCIENCE")
    y = story(xs[2], y + 8, col_w, "MARKETS FALL ON WEAK JOBS",
              "Dow around 50,761, down 0.8%. S and P around 7,297, down "
              "1.5%. Nasdaq down 2.4%.")
    y = story(xs[2], y, col_w, "BITCOIN BELOW $50,000",
              "Bitcoin slides below $50,000. Gold rises 3.73% on the week "
              "after weak US jobs data.")
    y = story(xs[2], y, col_w, "US JOBS FLAT IN NOVEMBER",
              "November payrolls essentially unchanged, down 6,000. "
              "Unemployment 4.0%.")
    y = story(xs[2], y, col_w, "TIANWEN-2 SAMPLES ASTEROID",
              "China's Tianwen-2 samples near-Earth asteroid Kamo'oalewa "
              "(2016 HO3). Samples return in 2027.")
    y = story(xs[2], y, col_w, "HIV SHOT REACHES ZAMBIA",
              "Lenacapavir, a twice-yearly HIV prevention injection nearly "
              "100% effective, reaches Zambia at about $40 per person "
              "per year.")
    y = story(xs[2], y, col_w, "AI: COGNITION AT $78BN",
              "Cognition raises more than $3 billion at a $78 billion "
              "valuation. Alibaba releases open Qwen4 with a 1-million-"
              "token context window. Nvidia delays its 10-Q filing.")

    # ---- people strip
    py = 712
    hline(M, py - 6, CW, BLACK)
    draw_text(M, py, "PEOPLE", 1, RED, bold=True)
    pboxes = [
        ("WALTZ TO BE PRESS SECRETARY",
         "Mike Waltz is named White House press secretary, starting "
         "1 January 2027."),
        ("BOLTON SENTENCED",
         "John Bolton is sentenced to six months in prison in a "
         "classified-documents case."),
        ("EUROVISION LEGEND DIES AT 81",
         "Ralph Siegel, the Eurovision legend behind 'Ein bisschen "
         "Frieden', dies in Munich at 81."),
    ]
    bw = 312
    for i, (head, body) in enumerate(pboxes):
        bx = xs[i]
        by = py + 16
        fill_rect(bx, by, bw, 62, LGREY)
        rect(bx, by, bw, 62, BLACK, 1)
        para(bx + 8, by + 6, bw - 16, head, 1, INK, leading=2)
        para(bx + 8, by + 22, bw - 16, body, 1, INK, leading=2)

    # ---- world map panel
    my = 800
    hline(M, my - 6, CW, BLACK)
    draw_text(M, my, "WHERE THE NEWS HAPPENED", 1, RED, bold=True)
    map_x, map_y, map_w, map_h = M, my + 16, 640, 88
    fill_rect(map_x, map_y, map_w, map_h, LBLUE)
    rect(map_x, map_y, map_w, map_h, BLACK, 1)
    # rough continents
    fill_poly([(map_x + 30, map_y + 18), (map_x + 95, map_y + 8),
               (map_x + 170, map_y + 14), (map_x + 180, map_y + 36),
               (map_x + 140, map_y + 48), (map_x + 90, map_y + 52),
               (map_x + 40, map_y + 40)], TAN)                       # N America
    fill_poly([(map_x + 170, map_y + 56), (map_x + 205, map_y + 52),
               (map_x + 215, map_y + 74), (map_x + 195, map_y + 88),
               (map_x + 175, map_y + 76)], TAN)                       # S America
    fill_poly([(map_x + 330, map_y + 12), (map_x + 368, map_y + 8),
               (map_x + 378, map_y + 22), (map_x + 352, map_y + 30),
               (map_x + 334, map_y + 24)], TAN)                       # Europe
    fill_poly([(map_x + 340, map_y + 34), (map_x + 380, map_y + 32),
               (map_x + 392, map_y + 50), (map_x + 378, map_y + 76),
               (map_x + 352, map_y + 70), (map_x + 340, map_y + 52)], TAN)  # Africa
    fill_poly([(map_x + 390, map_y + 10), (map_x + 510, map_y + 6),
               (map_x + 590, map_y + 14), (map_x + 600, map_y + 38),
               (map_x + 550, map_y + 50), (map_x + 490, map_y + 48),
               (map_x + 430, map_y + 40), (map_x + 398, map_y + 28)], TAN)  # Asia
    fill_poly([(map_x + 545, map_y + 66), (map_x + 585, map_y + 64),
               (map_x + 590, map_y + 78), (map_x + 552, map_y + 80)], TAN)  # Australia
    # pins: (number, x, y)
    pins = [(1, 560, 34), (2, 468, 34), (3, 448, 42), (4, 352, 18),
            (5, 392, 14), (6, 348, 40), (7, 606, 74), (8, 596, 68),
            (9, 576, 66)]
    for num, px, py2 in pins:
        fill_circle(map_x + px, map_y + py2, 6, RED)
        draw_text(map_x + px - 2, map_y + py2 - 3, str(num), 1, WHITE)
    # legend
    lx = map_x + map_w + 16
    lw = M + CW - lx
    draw_text(lx, map_y, "MAP KEY", 1, INK, bold=True)
    legend = ["1 FUJIAN, CHINA", "2 REKO DIQ, PAKISTAN", "3 STRAIT OF HORMUZ",
              "4 KYIV", "5 SAROV, RUSSIA", "6 TUNISIA", "7 PAPUA",
              "8 KENDARI", "9 BALIKPAPAN"]
    ly = map_y + 14
    for item in legend:
        draw_text(lx, ly, item, 1, INK)
        ly += 8

    # ---- markets strip
    ky = 920
    hline(M, ky - 6, CW, BLACK)
    markets = [("DOW", "50,761  -0.8%"), ("S&P 500", "7,297  -1.5%"),
               ("NASDAQ", "DOWN 2.4%"), ("BITCOIN", "BELOW $50,000"),
               ("GOLD", "+3.73% THIS WEEK")]
    bw = (CW - 4 * 8) // 5
    for i, (lab, val) in enumerate(markets):
        bx = M + i * (bw + 8)
        fill_rect(bx, ky, bw, 34, BLACK)
        draw_text(bx + 8, ky + 5, lab, 1, YELLOW, bold=True)
        draw_text(bx + 8, ky + 18, val, 1, WHITE)

    # ---- timeline strip
    ty = 966
    hline(M, ty - 6, CW, BLACK)
    draw_text(M, ty, "TODAY'S TIMELINE", 1, RED, bold=True)
    events = ["FUJIAN TUNNEL FIRE", "KYIV MISSILE BARRAGE",
              "REKO DIQ MINE ATTACK", "US MARKETS CLOSE LOWER"]
    line(M + 10, ty + 26, M + CW - 10, ty + 26, MIDGREY)
    for i, ev in enumerate(events):
        ex = M + 60 + i * 240
        fill_circle(ex, ty + 26, 5, RED)
        draw_centered(ex - 110, ty + 36, 220, ev, 1, INK)

    # ---- footer
    fy = 1016
    hline(M, fy - 4, CW, BLACK)
    draw_text(M, fy, "SOURCES: BBC, REUTERS, AP, NPR, THE GUARDIAN, "
                     "THE STRAITS TIMES - 5 DECEMBER 2026", 1, GREY)


# ---------------------------------------------------------------- PNG encode
def save_png(path):
    raw = b''.join(b'\x00' + bytes(canvas[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(typ, data):
        c = struct.pack('>I', len(data)) + typ + data
        return c + struct.pack('>I', zlib.crc32(typ + data) & 0xffffffff)

    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
           + chunk(b'IDAT', zlib.compress(raw, 6)) + chunk(b'IEND', b''))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(png)
    return len(png)


def main():
    build()
    out = '/output/entry.png'
    size = save_png(out)
    print('wrote %s (%dx%d, %d bytes)' % (out, W, H, size))


if __name__ == '__main__':
    main()
