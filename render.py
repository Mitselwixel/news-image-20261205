"""Rendering helpers for the 5 December 2026 world-news infographic.

Pure Pillow drawing: masthead, numbered news cards, wrapped text,
and a restrained newspaper palette. No network access.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = (1024, 1024)

# Newspaper palette
INK = (18, 18, 20)            # near-black text
PAPER = (250, 247, 238)       # warm paper
MASTHEAD_BG = (12, 28, 58)    # deep navy
MASTHEAD_FG = (250, 247, 238)
ACCENT = (178, 34, 34)        # brick red
RULE = (160, 155, 145)        # hairline rule
CARD_BG = (255, 255, 255)
CARD_BORDER = (205, 200, 190)
MUTED = (90, 86, 78)
SOURCE_BG = (232, 228, 218)


def _load_font(size, bold=False):
    """DejaVu if available, otherwise Pillow's built-in bitmap font."""
    candidates = []
    if bold:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/dejavu/DejaVuSans.ttf",
        ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except (OSError, IOError):
            continue
    return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_news_card(draw, box, index, headline, summary, source, fonts):
    """Draw one numbered news card inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD_BG, outline=CARD_BORDER, width=2)

    # Number badge
    badge_r = 17
    cx, cy = x0 + 30, y0 + 30
    draw.ellipse(
        [cx - badge_r, cy - badge_r, cx + badge_r, cy + badge_r],
        fill=ACCENT,
    )
    num = str(index)
    tw = draw.textlength(num, font=fonts["num"])
    draw.text((cx - tw / 2, cy - 11), num, font=fonts["num"], fill=(255, 255, 255))

    # Headline
    text_x = x0 + 58
    max_w = x1 - text_x - 18
    head_lines = wrap_text(draw, headline, fonts["head"], max_w)
    y = y0 + 14
    for line in head_lines[:2]:
        draw.text((text_x, y), line, font=fonts["head"], fill=INK)
        y += 30

    # Summary
    y += 2
    for line in wrap_text(draw, summary, fonts["body"], max_w):
        draw.text((text_x, y), line, font=fonts["body"], fill=MUTED)
        y += 22

    # Source tag
    tag = "SOURCE: " + source.upper()
    tag_w = draw.textlength(tag, font=fonts["tag"])
    tag_x = x1 - tag_w - 28
    tag_y = y1 - 30
    draw.rounded_rectangle(
        [tag_x - 8, tag_y - 4, tag_x + tag_w + 8, tag_y + 18],
        radius=6,
        fill=SOURCE_BG,
    )
    draw.text((tag_x, tag_y), tag, font=fonts["tag"], fill=INK)


def draw_news_image(masthead, headlines, out_path):
    """Render the full 1024x1024 infographic and save it to out_path."""
    img = Image.new("RGB", SIZE, PAPER)
    draw = ImageDraw.Draw(img)

    fonts = {
        "mast": _load_font(44, bold=True),
        "sub": _load_font(22),
        "num": _load_font(20, bold=True),
        "head": _load_font(25, bold=True),
        "body": _load_font(19),
        "tag": _load_font(15, bold=True),
        "foot": _load_font(16),
    }

    # Masthead band — shrink the masthead font until it fits the width
    mast_size = 44
    while mast_size > 20:
        mast_font = _load_font(mast_size, bold=True)
        if draw.textlength(masthead, font=mast_font) <= SIZE[0] - 48:
            break
        mast_size -= 2
    fonts["mast"] = mast_font
    draw.rectangle([0, 0, SIZE[0], 128], fill=MASTHEAD_BG)
    draw.rectangle([0, 128, SIZE[0], 134], fill=ACCENT)
    mw = draw.textlength(masthead, font=fonts["mast"])
    draw.text(((SIZE[0] - mw) / 2, 22), masthead, font=fonts["mast"], fill=MASTHEAD_FG)
    sub = "SATURDAY  •  TOP STORIES FROM AROUND THE WORLD  •  ALL HEADLINES VERIFIED"
    sw = draw.textlength(sub, font=fonts["sub"])
    draw.text(((SIZE[0] - sw) / 2, 82), sub, font=fonts["sub"], fill=(200, 205, 220))

    # News cards: single column, equal height
    margin = 24
    gap = 12
    top = 150
    bottom = 986
    n = len(headlines)
    card_h = (bottom - top - gap * (n - 1)) // n
    y = top
    for i, (headline, summary, source) in enumerate(headlines, start=1):
        box = (margin, y, SIZE[0] - margin, y + card_h)
        draw_news_card(draw, box, i, headline, summary, source, fonts)
        y += card_h + gap

    # Footer rule
    foot = "Infographic generated from verified news reports  •  5 December 2026"
    fw = draw.textlength(foot, font=fonts["foot"])
    draw.text(((SIZE[0] - fw) / 2, 992), foot, font=fonts["foot"], fill=MUTED)

    img.save(out_path, format="PNG")
    return out_path
