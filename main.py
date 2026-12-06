#!/usr/bin/env python3
"""make.fun bounty: Sum up 5 December's world news in one image.

Draws a 1024x1024 newspaper-style front page summarising Saturday
5 December 2026, using only the Python standard library + Pillow.

Deterministic: no network, no clock, no randomness. Running it twice
writes byte-identical PNGs. Output: /output/entry.png
(override with OUTPUT_PATH env var for local testing).

Stories verified against Dec 5 2026 reporting (Reuters/AP/BBC/Dawn
digests and the Augerton Digest afternoon edition):
  1. US F-16 crashes near the Strait of Hormuz; pilot rescued by an
       unmanned US boat; Iran claims another US F-16 shot it down.
         2. Russian missiles kill at least 12 across Ukraine, hitting Kyiv
              and a dam on the Dnipro river.
                3. China's Tianwen-2 samples asteroid Kamo'oalewa, the smallest
                     body ever sampled; samples return in 2027.
                       4. Generic lenacapavir, a near-100% effective HIV prevention shot,
                            reaches Zambia at ~$40/person/year; ~190,000 people covered.
                              5. Trump names UN ambassador Mike Waltz White House press
                                   secretary from Jan 1.
                                     6. Nvidia delays its 10-Q filing; Jensen Huang repeatedly answers
                                          "I do not recall" in Senate testimony; Nasdaq falls 2.4%.
                                          """

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUTPUT = os.environ.get("OUTPUT_PATH", "/output/entry.png")

BG = (247, 243, 234)      # paper
INK = (24, 28, 38)        # near-black
NAVY = (18, 38, 66)       # masthead
RED = (178, 34, 34)       # accent rule
MUTED = (90, 92, 98)      # grey text
CARD = (255, 255, 255)    # story card
LINE = (214, 208, 194)    # hairline

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
      return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
      """Greedy word wrap, returns list of lines."""
      lines, cur = [], ""
      for word in text.split(" "):
                trial = (cur + " " + word).strip()
                if draw.textlength(trial, font=fnt) >= max_w:
                              cur = trial
else:
            if cur:
                              lines.append(cur)
                          cur = word
    if cur:
              lines.append(cur)
          return lines


STORIES = [
      ("GULF  \u2022  MIDDLE EAST", "F-16 DOWN NEAR HORMUZ",
            "US jet crashes by the Strait of Hormuz; pilot rescued by a "
            "drone boat. Iran blames another US jet.",
            "1 PILOT SAFE", (178, 34, 34)),
      ("UKRAINE  \u2022  WAR", "MISSILES HIT KYIV AND A DAM",
            "Russian strikes kill at least 12 across Ukraine, hitting Kyiv "
            "and a dam on the Dnipro river.",
       "12+ KILLED", (146, 96, 0)),
      ("SPACE  \u2022  CHINA", "CHINA TOUCHES AN ASTEROID",
            "Tianwen-2 samples Kamo'oalewa, the smallest body ever sampled. "
            "Samples return to Earth in 2027.",
            "SMALLEST SAMPLED", (24, 90, 110)),
      ("HEALTH  \u2022  GLOBAL", "HIV SHOT FOR $40 A YEAR",
            "Near-perfect HIV prevention drug lenacapavir reaches Zambia "
            "at about $40 a person a year.",
            "~190,000 PEOPLE", (34, 120, 70)),
      ("WASHINGTON  \u2022  USA", "WALTZ TO RUN THE BRIEFING ROOM",
            "Trump names UN ambassador Mike Waltz press secretary from Jan 1, "
            "ending a vacancy since mid-October.",
            "STARTS JAN 1", (18, 38, 66)),
      ("MARKETS  \u2022  AI", "CHIPS HIT THE BRAKES",
            "Nvidia delays its 10-Q filing as Jensen Huang tells senators "
            "\u201cI do not recall\u201d. Nasdaq falls 2.4%.",
            "NASDAQ -2.4%", (110, 60, 140)),
]


def draw_card(draw, x, y, w, h, kicker, headline, body, stat, accent):
      draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                                                        fill=CARD, outline=LINE, width=2)
    draw.rectangle([x, y, x + 8, y + h], fill=accent)
    f_kick = font(FONT_BOLD, 19)
    f_head = font(FONT_BOLD, 29)
    f_body = font(FONT_REG, 20)
    f_stat = font(FONT_BOLD, 24)
    pad = 26
    cx = x + pad + 8
    cw = w - pad * 2 - 8
    cy = y + 20
    draw.text((cx, cy), kicker, font=f_kick, fill=accent)
    cy += 30
    for line in wrap(draw, headline, f_head, cw):
              draw.text((cx, cy), line, font=f_head, fill=INK)
          cy += 35
    cy += 4
    # Body is capped at 3 lines so it can never hit the stat line.
    for line in wrap(draw, body, f_body, cw)[:3]:
              draw.text((cx, cy), line, font=f_body, fill=(52, 56, 66))
              cy += 27
          draw.text((cx, max(y + h - 40, cy + 6)), stat, font=f_stat, fill=accent)


def main():
      img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Masthead
    draw.rectangle([0, 0, W, 160], fill=NAVY)
    draw.text((48, 26), "THE WORLD IN ONE PAGE",
                            font=font(FONT_BOLD, 26), fill=(255, 214, 90))
    draw.text((48, 54), "SATURDAY 5 DECEMBER 2026",
                            font=font(FONT_BOLD, 56), fill=(255, 255, 255))
    draw.text((48, 118), "Six stories that defined the day",
                            font=font(FONT_REG, 21), fill=(196, 205, 220))
    draw.rectangle([0, 160, W, 168], fill=RED)

    # Story grid: 2 columns x 3 rows
    gx, gy = 32, 186
    cw, ch = 464, 250
    gap_x, gap_y = 32, 16
    for i, (kicker, headline, body, stat, accent) in enumerate(STORIES):
              x = gx + (i % 2) * (cw + gap_x)
              y = gy + (i // 2) * (ch + gap_y)
              draw_card(draw, x, y, cw, ch, kicker, headline, body, stat, accent)

    # Footer
    fy = 186 + 3 * ch + 2 * gap_y + 12
    draw.line([(48, fy), (W - 48, fy)], fill=LINE, width=2)
    draw.text((48, fy + 12),
                            "Sources: Reuters, AP, BBC, Dawn, Augerton Digest  \u2022  All figures as reported on 5 Dec 2026",
                            font=font(FONT_REG, 19), fill=MUTED)

    out_dir = os.path.dirname(OUTPUT)
    if out_dir:
              os.makedirs(out_dir, exist_ok=True)
          img.save(OUTPUT, format="PNG", optimize=True)
    print("wrote", OUTPUT, img.size)


if __name__ == "__main__":
      main()
