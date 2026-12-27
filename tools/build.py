"""Turn each project README into a web page beside it.

Usage: pip install markdown, then python tools/build.py
"""
import html
import posixpath
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/Yousuf-El-Naggar/Yousuf-El-Naggar.github.io/blob/main/"
PAGES = [p for p in ROOT.glob("projects/**/README.md")
         if "_template" not in p.parts and p.parent.name not in ("images", "analysis")]

# Picture at the top of each page
COVERS = {
    "projects/blood-cell-detection": "cells.png",
    "projects/surge-biosensing-board": "filter-breadboard.jpg",
    "projects/tremor-measurement": "tremor.svg",
    "projects/ecg-front-end": "ecg.svg",
    "projects/pytorch-imaging": "network.svg",
}

CAPTIONS = {
    "projects/blood-cell-detection": '<p>Part of the program\'s output for one image. '
                                     'The full image is in <a href="#7-the-final-pipeline">step 7</a>.</p>',
    "projects/surge-biosensing-board": "<p>The filter circuit on a breadboard.</p>",
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} | Yousuf El-Naggar</title>
<meta name="description" content="{summary}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{root}assets/css/site.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header><a href="{root}index.html">Yousuf El-Naggar</a><nav aria-label="Main"><a href="{root}index.html#about">About</a><a href="{root}index.html#projects">Projects</a><a href="{root}index.html#contact">Get in touch</a></nav></header>
<main class="doc">
<article id="content">
{body}
</article>
</main>
<footer><a href="{root}index.html#projects">All projects</a><a href="{source}">View this page on GitHub</a></footer>
</body>
</html>
"""


def fix_link(match, folder):
    """Point README links at built pages, and other repository files at GitHub."""
    url = match[1]
    if re.match(r"[a-z]+:|#", url):
        return match[0]
    target = posixpath.normpath(posixpath.join(folder, url))
    if ROOT / target in PAGES:
        return f'href="{url[:-len("README.md")]}index.html"'
    return f'href="{REPO}{target}"'


def build(path):
    folder = path.parent.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    text = text.replace("- [ ] ", "- ")
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = md.convert(text)
    body = re.sub(r'href="([^"]+)"', lambda m: fix_link(m, folder), body)
    body = body.replace('<p><img src="images/', '<p class="pics"><img src="images/')
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    root = "../" * len(Path(folder).parts)
    if folder in COVERS:
        art = COVERS[folder]
        note = CAPTIONS.get(folder, "")
        cover = f'<div class="cover"><img src="{root}assets/art/{art}" alt="">{note}</div>'
        # The cover goes above the summary table, or above the first heading if there is none.
        top = body.split("<h2", 1)[0]
        spot = '<div class="scroll">' if '<div class="scroll">' in top else "<h2"
        body = body.replace(spot, cover + spot, 1)
    summary = re.search(r"<h1.*?</h1>\s*<p>(.*?)</p>", body, re.S)[1]
    page = TEMPLATE.format(
        title=md.toc_tokens[0]["name"], body=body,
        summary=html.escape(re.sub(r"<.*?>", "", summary), quote=True).replace("&amp;", "&"),
        root=root, source=f"{REPO}{folder}/README.md")
    (path.parent / "index.html").write_text(page, encoding="utf-8")
    print("built", folder)


if __name__ == "__main__":
    for page in sorted(PAGES):
        build(page)
