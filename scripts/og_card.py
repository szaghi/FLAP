#!/usr/bin/env python3
"""Generate the Open Graph card of the documentation site: python3 scripts/og_card.py [--check] [--output FILE]

Writes docs/public/og.png (1280x640): the preview that social sites and chats show for a link to the documentation
(docs/.vitepress/config.mts, transformHead, points og:image at it), and the image to upload as the GitHub social
preview (Settings > General > Social preview). Everything specific to the project comes from the repository:

  docs/index.md                 the hero name and image (its light variant)
  docs/.vitepress/config.mts    the site description, the card's tagline, and the base, the card's address
  docs/.vitepress/theme/*.css   the accent: --vp-c-brand-1 of the light theme, var() references resolved
  git remote origin             the GitHub owner, the card's address host (<owner>.github.io)

The rest is the family's: the washi ground and sumi ink, and the family's fonts (docs/.vitepress/theme/fonts.css):
IBM Plex Sans, 560 with the tracking -0.025em for the name as in the documentation's display, 400 for the text.
The output is deterministic: the same inputs and tools give the same bytes. --check renders the card and exits 1 if
docs/public/og.png differs, without writing it.

Needs Pillow, Inkscape (the hero SVG) and the variable IBM Plex Sans, found by fc-match
(https://github.com/google/fonts/tree/main/ofl/ibmplexsans, OFL: IBMPlexSans[wdth,wght].ttf).
"""
import argparse
import io
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 640
WASHI = dict(ground="#f3ede1", ink="#1d1b18", text="#3d3a35", mesh="#6f6a62")
FONTS = {  # fc-match pattern, a substring the matched file must contain, the weight (the variable font's axis)
    "name": ("IBM Plex Sans", "IBMPlexSans[", 560),
    "text": ("IBM Plex Sans", "IBMPlexSans[", 400),
    "address": ("IBM Plex Sans", "IBMPlexSans[", 500),
}
TRACKING = -0.025              # the name's tracking, in em, as the documentation's display
PAD = 96                       # outer margin
LOGO_BOX = 400                 # the hero image fits in a LOGO_BOX square, left
TEXT_X = PAD + LOGO_BOX + 72   # the text column, right
TEXT_W = W - TEXT_X - PAD
BAR = 12                       # the accent bar along the bottom edge


def fail(message):
    sys.exit(f"og_card: {message}")


def font(key, size):
    """The family's font at a weight: IBM Plex Sans is variable, its weight axis is set by name."""
    face = ImageFont.truetype(font_file(key), size)
    axes = face.get_variation_axes()
    face.set_variation_by_axes([FONTS[key][2] if a["name"] == b"Weight" else a["default"] for a in axes])
    return face


def font_file(key):
    pattern, expect, _ = FONTS[key]
    path = subprocess.run(["fc-match", "-f", "%{file}", pattern], capture_output=True, text=True).stdout.strip()
    if expect not in os.path.basename(path):
        fail(f"font {pattern!r} not installed (fc-match gives {path or 'nothing'})")
    return path


def front_matter(text):
    match = re.match(r"---\n(.*?)\n---", text, re.S)
    return match.group(1) if match else ""


def hero(root):
    """The hero name and the path of its (light) image, from docs/index.md."""
    fm = front_matter(open(os.path.join(root, "docs", "index.md"), encoding="utf-8").read())
    block = re.search(r"^hero:\n((?:[ \t]+.*\n?|\n)*)", fm, re.M)
    if not block:
        fail("docs/index.md has no hero")
    block = block.group(1)
    name = re.search(r"^  name:\s*['\"]?(.*?)['\"]?\s*$", block, re.M)
    image = re.search(r"^  image:\s*\n((?:    .*\n?)*)", block, re.M)
    if not name or not image:
        fail("the hero of docs/index.md has no name or no image")
    src = re.search(r"^\s+(?:light|src):\s*['\"]?(.*?)['\"]?\s*$", image.group(1), re.M)
    if not src:
        fail("the hero image of docs/index.md has no src/light")
    return name.group(1), os.path.join(root, "docs", "public", src.group(1).lstrip("/"))


def config(root):
    """The site description and base, from docs/.vitepress/config.mts (the 2-space indented, top-level keys)."""
    text = open(os.path.join(root, "docs", ".vitepress", "config.mts"), encoding="utf-8").read()
    values = {}
    for key in ("description", "base"):
        match = re.search(rf"^  {key}:\s*(['\"])(.*?)(?<!\\)\1,?\s*$", text, re.M)
        if not match:
            fail(f"docs/.vitepress/config.mts has no top-level {key}")
        values[key] = match.group(2).replace("\\'", "'").replace('\\"', '"')
    return values["description"], values["base"]


def accent(root):
    """--vp-c-brand-1 of the light theme: custom properties outside dark-only rules, var() resolved."""
    theme = os.path.join(root, "docs", ".vitepress", "theme")
    css = "".join(open(os.path.join(theme, f), encoding="utf-8").read() for f in sorted(os.listdir(theme))
                  if f.endswith(".css"))
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    props = {}
    for selector, body in re.findall(r"([^{}]*)\{([^{}]*)\}", css):
        if all(".dark" in s for s in selector.split(",")):  # dark-only rules; ':root, .dark' holds for light too
            continue
        for name, value in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", body):
            props.setdefault(name, value.strip())  # the first light definition wins
    value, seen = props.get("--vp-c-brand-1"), set()
    while value and value.startswith("var("):
        ref = re.match(r"var\(\s*(--[\w-]+)", value).group(1)
        if ref in seen:
            fail(f"circular var({ref})")
        seen.add(ref)
        value = props.get(ref)
    if not value or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        fail(f"--vp-c-brand-1 does not resolve to a #rrggbb colour ({value})")
    return value


def owner(root):
    url = subprocess.run(["git", "-C", root, "remote", "get-url", "origin"], capture_output=True, text=True).stdout
    match = re.search(r"github\.com[:/]([^/]+)/", url)
    if not match:
        fail(f"the origin remote is not on GitHub ({url.strip()})")
    return match.group(1)


def raster(svg, box):
    """The SVG rendered by Inkscape at twice the box, then fitted into a box x box square."""
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, "logo.png")
        run = subprocess.run(["inkscape", svg, "--export-type=png", f"--export-filename={png}",
                              f"--export-width={2 * box}"], capture_output=True, text=True)
        if run.returncode or not os.path.exists(png):
            fail(f"inkscape could not render {svg}: {run.stderr.strip()}")
        image = Image.open(png).convert("RGBA")
        image.load()
    scale = box / max(image.size)
    return image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))), Image.LANCZOS)


def wrap(draw, text, font, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=font) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line] if line else lines


def tracked_length(draw, text, face):
    return draw.textlength(text, font=face) + TRACKING * face.size * (len(text) - 1)


def draw_tracked(draw, xy, text, face, fill):
    """The text with the display's tracking: each glyph at the kerned advance of the text before it, plus the tracking."""
    x, y = xy
    for i, char in enumerate(text):
        draw.text((x + draw.textlength(text[:i], font=face) + TRACKING * face.size * i, y), char, font=face, fill=fill,
                  anchor="ls")


def card(root):
    name, logo_svg = hero(root)
    description, base = config(root)
    colour = accent(root)
    address = f"{owner(root)}.github.io{base.rstrip('/')}"

    image = Image.new("RGB", (W, H), WASHI["ground"])
    draw = ImageDraw.Draw(image)

    logo = raster(logo_svg, LOGO_BOX)
    image.paste(logo, (PAD + (LOGO_BOX - logo.width) // 2, (H - BAR - logo.height) // 2), logo)

    # the name: the largest size up to 120 px that fits the column
    for size in range(120, 47, -4):
        name_font = font("name", size)
        if tracked_length(draw, name, name_font) <= TEXT_W:
            break
    # the tagline: at most 5 lines, shrinking from 36 px
    for size in (36, 34, 32, 30, 28, 26):
        text_font = font("text", size)
        lines = wrap(draw, description, text_font, TEXT_W)
        if len(lines) <= 5:
            break
    else:
        fail("the description does not fit the card in 5 lines")
    address_font = font("address", 26)

    name_box = draw.textbbox((0, 0), name, font=name_font, anchor="ls")
    name_h = -name_box[1]
    line_h = round(text_font.size * 1.4)
    rule_gap, rule_h = 30, 6
    block_h = name_h + rule_gap + rule_h + rule_gap + line_h * len(lines)
    top = (H - BAR - 64 - block_h) // 2 + 8

    y = top + name_h
    draw_tracked(draw, (TEXT_X, y), name, name_font, WASHI["ink"])
    y += rule_gap
    draw.rectangle((TEXT_X, y, TEXT_X + 96, y + rule_h - 1), fill=colour)
    y += rule_h + rule_gap
    for line in lines:
        draw.text((TEXT_X, y), line, font=text_font, fill=WASHI["text"], anchor="la")
        y += line_h
    draw.text((TEXT_X, H - BAR - 48), address, font=address_font, fill=WASHI["mesh"], anchor="ls")
    draw.rectangle((0, H - BAR, W - 1, H - 1), fill=colour)

    out = io.BytesIO()
    image.save(out, format="PNG", optimize=True)
    return out.getvalue()


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if docs/public/og.png is out of date")
    parser.add_argument("--root", default=root, help="the repository (default: the one holding this script)")
    parser.add_argument("--output", help="the card file (default: ROOT/docs/public/og.png)")
    args = parser.parse_args()
    root = os.path.abspath(args.root)
    args.output = args.output or os.path.join(root, "docs", "public", "og.png")
    data = card(root)
    if args.check:
        current = open(args.output, "rb").read() if os.path.exists(args.output) else b""
        if current != data:
            sys.exit(f"og_card: {os.path.relpath(args.output, root)} is out of date: run python3 scripts/og_card.py")
        print(f"og_card: {os.path.relpath(args.output, root)} is up to date")
        return
    with open(args.output, "wb") as f:
        f.write(data)
    print(f"og_card: wrote {os.path.relpath(args.output, root)} ({len(data) // 1024} KiB)")


if __name__ == "__main__":
    main()
