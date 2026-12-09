#!/usr/bin/env python3
"""Check the landing pages (README.md and docs/index.md) against the family's common elements.

Usage: python3 scripts/check_landing.py [--root DIR]

README.md, in this order: the logo (a <picture> of docs/public/logo.svg and logo-dark.svg), the short explanation
(#### *...*), the name spelled by its bold initials (### **X**...), the headline (> ...), the badges (Version, CI,
Matrix when .github/workflows/matrix.yml exists, Fortran, one per LICENSE.*.md), the hero table (the docs features,
two per row), the gallery (one row of three images), the one line to the full documentation; then the Quick start
(git clone, the one-line installer, the fobos and fpm dependencies, Fortran, links to the docs), the sections of the
project, Authors (ironic titles), License (the SPDX table) and the copyright line.

docs/index.md: the hero (name, the short explanation as text, the tagline opening with the name spelled out and
holding the headline, the logo, the pills), the features with icons (the README hero, same titles), then Quick start,
Gallery, the sections of the project, Authors (VPTeamMembers, the README's people and titles) and License.

Every link to the documentation site resolves to a page or a public file; no landing page tells the project's
lineage. Exit status 1 with one line per failure.
"""

import argparse
import html
import os
import re
import subprocess
import sys

LINEAGE = re.compile(
    r"\b(ADAM|FOODIE|WenOOF|FORESEER|FLAIL|FLUME|[Ss]uccessor|extracted|pulled out|"
    r"grew from|ported from|spun off)\b"
)
LICENSES = {  # LICENSE.<key>.md: badge label, table row
    "gpl3": ("license-GPL%20v3-blue", "| GNU General Public License v3 | `GPL-3.0-or-later` | "),
    "bsd-2": ("license-BSD--2--Clause-blue", "| BSD 2-Clause | `BSD-2-Clause` | "),
    "bsd-3": ("license-BSD--3--Clause-blue", "| BSD 3-Clause | `BSD-3-Clause` | "),
    "mit": ("license-MIT-blue", "| MIT | `MIT` | "),
}
COPYRIGHT = "© [Stefano Zaghi](https://github.com/szaghi)"
PILLS = ["Quick start", "Tutorial", "Cookbook", "Reference", "API"]
failures = []


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def fail(where, message):
    failures.append(f"{where}: {message}")


def plain(text):
    """Text without Markdown emphasis, HTML tags, entities and emoji, whitespace collapsed."""
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = "".join(c for c in text if ord(c) < 0x2190 or c in "\u2013\u2014\u2018\u2019\u201c\u201d\u2026")
    return re.sub(r"\s+", " ", text).strip()


def site_target(root, path):
    """The docs source of a site path, or None (api/ pages are generated: accepted as they are)."""
    path = path.split("#")[0].split("?")[0].strip("/")
    if path.startswith("api") or path == "":
        return "api" if path else os.path.join(root, "docs", "index.md")
    docs = os.path.join(root, "docs")
    stem = re.sub(r"\.html$", "", path)
    for candidate in (f"{stem}.md", f"{stem}/index.md", os.path.join("public", path)):
        if os.path.exists(os.path.join(docs, candidate)):
            return os.path.join(docs, candidate)
    return None


def check_links(root, name, where, text, base_url):
    for url in re.findall(rf"{re.escape(base_url)}([^)\"'\s>]*)", text):
        if site_target(root, url) is None:
            fail(where, f"documentation link to a missing page: {base_url}{url}")
    if where == "README.md":
        targets = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r"(?:src|srcset|href)=\"([^\"]+)\"", text)
        for target in targets:
            if re.match(r"(https?:|mailto:|#)", target):
                continue
            if not os.path.exists(os.path.join(root, target.split("#")[0])):
                fail(where, f"relative link to a missing file: {target}")
    for match in LINEAGE.finditer(text):
        line = text[: match.start()].count("\n") + 1
        fail(where, f"line {line}: lineage word '{match.group(0)}' (landing pages do not tell the project's history)")


def front_matter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return (match.group(1), text[match.end() :]) if match else ("", text)


def yaml_value(block, key, indent):
    match = re.search(rf"^{' ' * indent}{key}: *(.*)$", block, re.M)
    if not match:
        return None
    value = match.group(1).strip()
    if value[:1] in "'\"" and value[-1:] == value[:1]:
        value = value[1:-1].replace("''", "'")
    return value


def readme(root, name, licenses, base_url):
    where = "README.md"
    text = read(os.path.join(root, where))
    facts = {}
    lines = text.split("\n")
    order = []  # (element, line index)

    def find(element, pattern, flags=re.M):
        match = re.search(pattern, text, flags)
        if not match:
            fail(where, f"missing: {element}")
            return None
        order.append((element, text[: match.start()].count("\n")))
        return match

    if not re.match(r'<div align="center">\s*<picture>', text):
        fail(where, 'does not open with <div align="center"> and the logo\'s <picture>')
    for logo in ("docs/public/logo.svg", "docs/public/logo-dark.svg"):
        if logo not in text[:1200]:
            fail(where, f"the opening <picture> does not show {logo}")
    m = find("the short explanation (#### *...*)", r"^#### \*(.+)\*\s*$")
    facts["short"] = plain(m.group(1)) if m else ""
    m = find("the name spelled by its bold initials (### **X**...)", r"^### (.*\*\*.+)$")
    if m:
        facts["acronym"] = plain(m.group(1))
        initials = "".join(re.findall(r"\*\*([^*]+)\*\*", m.group(1)))
        if re.sub(r"[^a-z0-9]", "", initials.lower()) != re.sub(r"[^a-z0-9]", "", name.lower()):
            fail(where, f"the bold initials spell '{initials}', not {name}")
    m = find("the headline (> ...)", r"^> \S.*(?:\n> .*)*")
    facts["headline"] = plain(re.sub(r"^> ?", "", m.group(0), flags=re.M)) if m else ""
    m = find("the badges", r"^\[!\[Version\]")
    badges = re.findall(r"^\[!\[([^\]]+)\]\(([^)]+)\)\]\(([^)]+)\)", text, re.M)
    labels = [b[0] for b in badges]
    expected = (
        ["Version", "CI"]
        + (["Matrix"] if os.path.exists(os.path.join(root, ".github", "workflows", "matrix.yml")) else [])
        + ["Fortran"]
    )
    expected += [f"License: {lic}" for lic in licenses]
    got_licenses = [b for b in badges if b[0].startswith("License")]
    if [b for b in labels if not b.startswith("License")] != expected[: len(expected) - len(licenses)]:
        fail(where, f"badges {labels}, expected {expected[: len(expected) - len(licenses)]} then the licenses")
    if sorted(os.path.basename(b[2]) for b in got_licenses) != sorted(f"LICENSE.{lic}.md" for lic in licenses):
        fail(where, f"license badges {[b[2] for b in got_licenses]} do not match the LICENSE.*.md files")
    m = find("the hero table", r"^<table>\s*\n<tr>\s*\n<td><b>")
    cells = re.findall(r"^<td><b>(.+?)</b>", text, re.M)
    facts["hero"] = [plain(c) for c in cells]
    if m and (len(cells) < 2 or len(cells) % 2):
        fail(where, f"the hero table has {len(cells)} cells, not an even number of at least 2")
    m = find("the gallery (one row of three images)", r'^<table>\s*\n<tr>\s*\n<td width="33%"')
    if m:
        end = text.index("</table>", m.start())
        gallery = text[m.start() : end]
        if gallery.count("<tr>") != 1 or gallery.count("<td") != 3 or len(re.findall(r"<img ", gallery)) != 3:
            fail(where, "the gallery is not one row of three cells, one image each")
    doc_lines = [ln for ln in lines if ln.startswith(f"**[Full documentation]({base_url})**")]
    if len(doc_lines) != 1:
        fail(where, f"{len(doc_lines)} lines open with **[Full documentation]({base_url})**, not one")
    else:
        order.append(("the full documentation line", lines.index(doc_lines[0])))
    sections = [(i, ln[3:].strip()) for i, ln in enumerate(lines) if ln.startswith("## ")]
    titles = [s for _, s in sections]
    if not titles or titles[0] != "Quick start":
        fail(where, f"the first ## section is {titles[:1]}, not Quick start")
    if titles[-2:] != ["Authors", "License"]:
        fail(where, f"the last ## sections are {titles[-2:]}, not Authors and License")
    for banned in ("Copyrights", "Install", "Installation", "Documentation", "Table of contents", "Contents"):
        if banned in titles:
            fail(where, f"the section '{banned}' belongs to the documentation, not to the landing page")
    if sections:
        order.append(("Quick start", sections[0][0]))
    rank = [ln for _, ln in sorted(order, key=lambda e: e[1])]
    wanted = [
        "the short explanation (#### *...*)",
        "the name spelled by its bold initials (### **X**...)",
        "the headline (> ...)",
        "the badges",
        "the hero table",
        "the gallery (one row of three images)",
        "the full documentation line",
        "Quick start",
    ]
    present = [w for w in wanted if w in rank]
    if [r for r in rank if r in present] != present:
        fail(where, f"the opening elements are out of order: {rank}")
    quick = re.search(r"^## Quick start\n(.*?)(?=^## )", text, re.M | re.S)
    quick = quick.group(1) if quick else ""
    for what, pattern in (
        ("git clone", rf"git clone https://github\.com/szaghi/{name}\b"),
        ("the one-line installer", rf"szaghi/{name}/releases/latest/download/install\.sh \| bash"),
        ("the fobos dependency", rf"```ini\n\[dependencies\][^`]*\n{name} +="),
        ("the fpm dependency", rf"```toml\n\[dependencies\][^`]*\n{name} *="),
        ("Fortran", r"```fortran\n"),
    ):
        if not re.search(pattern, quick):
            fail(where, f"the Quick start has no {what}")
    for page in ("tutorial", "cookbook", "reference"):
        exists = any(
            os.path.exists(os.path.join(root, "docs", p)) for p in (page, f"{page}s", f"guide/{page}", f"{page}.md")
        )
        if exists and not re.search(rf"{re.escape(base_url)}[^)]*{page}", quick):
            fail(where, f"the Quick start does not link the {page}")
    authors = re.search(r"^## Authors\n(.*?)(?=^## )", text, re.M | re.S)
    people = re.findall(
        r"^\*\*\[([^\]]+)\]\(([^)]+)\)\*\*.*\n> \*([^*]+)\* — \S", authors.group(1) if authors else "", re.M
    )
    if not people:
        fail(where, "Authors: no **[Name](link)** followed by '> *Title* — ...'")
    elif authors and len(people) != len(re.findall(r"^\*\*\[", authors.group(1), re.M)):
        fail(where, "Authors: every author needs a '> *Title* — ...' line")
    facts["people"] = {p[0]: p[2].strip() for p in people}
    table = re.search(r"^\| License \| SPDX \| File \|\n\|---\|---\|---\|\n((?:\|.*\n)+)", text, re.M)
    if not table:
        fail(where, "License: no | License | SPDX | File | table")
    else:
        rows = table.group(1).strip().split("\n")
        want = [LICENSES[lic][1] + f"[LICENSE.{lic}.md](LICENSE.{lic}.md) |" for lic in licenses]
        if rows != want:
            fail(where, f"License table rows {rows} differ from {want}")
    if text.rstrip().split("\n")[-1] != COPYRIGHT:
        fail(where, f"the last line is not '{COPYRIGHT}'")
    check_links(root, name, where, text, base_url)
    return facts


def index(root, name, licenses, base_url, facts):
    where = "docs/index.md"
    text = read(os.path.join(root, "docs", "index.md"))
    fm, body = front_matter(text)
    if yaml_value(fm, "layout", 0) != "home":
        fail(where, "layout is not home")
    hero_name = yaml_value(fm, "name", 2) or ""
    if hero_name.lower() != name.lower():
        fail(where, f"hero name '{hero_name}' is not {name}")
    hero_text = plain(yaml_value(fm, "text", 2) or "")
    if facts.get("short") and hero_text != facts["short"]:
        fail(where, f"hero text '{hero_text}' differs from the README's short explanation '{facts['short']}'")
    tagline = plain(yaml_value(fm, "tagline", 2) or "")
    if facts.get("acronym") and not tagline.startswith(facts["acronym"]):
        fail(where, f"the tagline does not open with the name spelled out: '{facts['acronym']}'")
    if facts.get("headline") and facts["headline"] not in tagline:
        fail(where, "the tagline does not hold the README's headline")
    for key in ("light", "dark"):
        image = yaml_value(fm, key, 4)
        if not image or not os.path.exists(os.path.join(root, "docs", "public", image.lstrip("/"))):
            fail(where, f"hero image {key}: '{image}' is not in docs/public")
    alt = plain(yaml_value(fm, "alt", 4) or "")
    if facts.get("acronym") and facts["acronym"] not in alt:
        fail(where, "the hero image's alt does not spell the name out")
    pills = re.findall(r"^    - theme: (\w+)\n      text: (.+)\n      link: (.+)$", fm, re.M)
    if not pills or pills[0][0] != "brand":
        fail(where, "the first pill is not the brand one")
    if not pills or pills[-1][1].strip() != "View on GitHub" or f"github.com/szaghi/{name}" not in pills[-1][2]:
        fail(where, "the last pill is not View on GitHub")
    common = [p[1].strip() for p in pills if p[1].strip() in PILLS]
    if common != [p for p in PILLS if p in common] or (common and common[0] != "Quick start"):
        fail(where, f"the common pills {common} are not in the order {PILLS}, from Quick start")
    for _, label, link in pills:
        link = link.strip().strip("'\"")
        if not link.startswith("http") and site_target(root, link) is None:
            fail(where, f"pill '{label.strip()}' links a missing page: {link}")
    features = re.split(r"^  - ", fm.split("\nfeatures:\n", 1)[1], flags=re.M)[1:] if "\nfeatures:\n" in fm else []
    titles = []
    for feature in features:
        title = re.search(r"^ *title: *(.+)$", feature, re.M)
        titles.append(plain(title.group(1).strip("'\"")) if title else "")
        for key in ("light", "dark"):
            icon = re.search(rf"^      {key}: *(\S+)", feature, re.M)
            if not icon or not os.path.exists(os.path.join(root, "docs", "public", icon.group(1).lstrip("/"))):
                fail(where, f"feature '{titles[-1]}' has no {key} icon in docs/public")
        for key in ("details", "link", "linkText"):
            if not re.search(rf"^    {key}:", feature, re.M):
                fail(where, f"feature '{titles[-1]}' has no {key}")
    if facts.get("hero") is not None and titles != facts["hero"]:
        fail(where, f"feature titles {titles} differ from the README hero {facts['hero']}")
    if "VPTeamMembers" not in body or "vitepress/theme-without-fonts" not in body:
        fail(where, "Authors are not VPTeamMembers imported from vitepress/theme-without-fonts")
    members = dict(re.findall(r"name: '([^']+)',\s*\n(?:.*\n)*?\s*title: '([^']+)'", body))
    members.update(re.findall(r'name: "([^"]+)",\s*\n(?:.*\n)*?\s*title: "([^"]+)"', body))
    if facts.get("people") and {k: v for k, v in members.items() if k in facts["people"]} != facts["people"]:
        fail(where, f"the authors {members} differ from the README's {facts['people']}")
    sections = re.findall(r"^## (.+)$", body, re.M)
    for needed in ("Quick start", "Gallery", "Authors", "License"):
        if needed not in sections:
            fail(where, f"no ## {needed} section")
    if sections[-2:] != ["Authors", "License"]:
        fail(where, f"the last ## sections are {sections[-2:]}, not Authors and License")
    if all(s in sections for s in ("Quick start", "Gallery")) and sections.index("Quick start") > sections.index(
        "Gallery"
    ):
        fail(where, "Gallery comes before Quick start")
    gallery = re.search(r"^## Gallery\n(.*?)(?=^## )", body, re.M | re.S)
    if gallery and len(re.findall(r"!\[|<img |<Plot |<picture", gallery.group(1))) < 3:
        fail(where, "the Gallery shows fewer than three images")
    blob = f"https://github.com/szaghi/{name}/blob/"
    for lic in licenses:
        row = rf"\| \[LICENSE\.{re.escape(lic)}\.md\]\({re.escape(blob)}[^/]+/LICENSE\.{re.escape(lic)}\.md\) \|"
        if not re.search(row, body):
            fail(where, f"License: no row linking LICENSE.{lic}.md on GitHub")
    if "©" not in body.rstrip().split("\n")[-1] and "©" not in "\n".join(body.rstrip().split("\n")[-3:]):
        fail(where, "the page does not end with the copyright line")
    check_links(root, name, where, text, base_url)
    for link in re.findall(r"\]\((/[^)\s]*)\)", body):
        if not link.startswith("/api") and site_target(root, link) is None:
            fail(where, f"link to a missing page: {link}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    root = os.path.abspath(parser.parse_args().root)
    remote = subprocess.run(["git", "-C", root, "remote", "get-url", "origin"], capture_output=True, text=True).stdout
    name = re.sub(r"\.git$", "", remote.strip().rstrip("/").split("/")[-1].split(":")[-1]) or os.path.basename(root)
    licenses = sorted(
        (f[len("LICENSE.") : -len(".md")] for f in os.listdir(root) if re.match(r"LICENSE\..+\.md$", f)),
        key=lambda k: list(LICENSES).index(k) if k in LICENSES else 99,
    )
    base_url = f"https://szaghi.github.io/{name}/"
    facts = readme(root, name, licenses, base_url)
    index(root, name, licenses, base_url, facts)
    for line in failures:
        print(f"check_landing: {line}")
    print(f"check_landing: {name}: {'ok' if not failures else f'{len(failures)} failures'}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
