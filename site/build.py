"""Build the website from the Markdown files into docs/, which GitHub Pages serves.

    pip install -r site/requirements.txt
    python3 site/build.py

Edit the .md files, run this, commit docs/. New page? Add it to NAV below.
"""
import hashlib
import html
import json
import os
import posixpath
import re
import shutil
import unicodedata
from pathlib import Path

import markdown
from pygments.formatters import HtmlFormatter

ROOT = Path(__file__).resolve().parent.parent
SITE, OUT = ROOT / "site", ROOT / "docs"
REPO = "https://github.com/arafatomer66/digital-marketing-guide"
URL = "https://arafatomer66.github.io/digital-marketing-guide/"

PHASES = [
    ("ভিত্তি", "Customer, offer, লাভের হিসাব, psychology আর funnel।", range(0, 5)),
    ("Content", "Brand, লেখা, social আর video।", range(5, 9)),
    ("নিজের জায়গা", "Landing page, SEO, WhatsApp আর tracking।", range(9, 13)),
    ("Paid ads", "Meta, Google, TikTok: চালানো, test করা, বাড়ানো।", range(13, 19)),
    ("Growth", "Creator, CRO, আসল মাপ, automation আর AI।", range(19, 23)),
    ("মাঠে নামা", "90 দিনের launch, তারপর এই skill দিয়ে আয়।", range(23, 25)),
]
# Weeks for each phase. Keep in step with ROADMAP.md.
WEEKS = [3, 4, 4, 6, 4, 3]


def title_of(path):
    return (ROOT / path).read_text().split("\n", 1)[0].lstrip("# ").strip()


GUIDE = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "guide").glob("*.md"))]
ADVANCED = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "advanced").glob("[0-9]*.md"))]
EXAMPLES = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "example").glob("0*.md"))]
TEMPLATES = [str(p.relative_to(ROOT)) for p in sorted((ROOT / "templates").glob("*.md")) if p.name != "README.md"]
NAV = [("শুরু", ["MINDSET.md", "ROADMAP.md"])]
NAV += [(name, [GUIDE[i] for i in idx]) for name, _, idx in PHASES]
NAV += [
    ("Advanced", ADVANCED),
    ("পুরো উদাহরণ", ["example/README.md"] + EXAMPLES),
    ("Templates", ["templates/README.md"] + TEMPLATES),
    ("Reference", ["tools/README.md", "GLOSSARY.md", "RESOURCES.md"]),
]
PAGES = [p for _, pages in NAV for p in pages]
TITLES = {p: re.sub(r"^(উদাহরণ \d+: |গভীরে \d+: |\d+\. )", "", title_of(p)) for p in PAGES}
TITLES.update({"templates/README.md": "সব template", "example/README.md": "উদাহরণ নিয়ে"})


def out_path(md):
    return md[:-9] + "index.html" if md.endswith("README.md") else md[:-3] + ".html"


def href(target, page_out):
    """Relative link from one output page to another source page."""
    path = posixpath.relpath(out_path(target), posixpath.dirname(page_out) or ".")
    return re.sub(r"(^|/)index\.html$", r"\1", path) or "./"


def label(src):
    """Module 06 or উদাহরণ 2. Empty for other pages."""
    m = re.match(r"(?:(উদাহরণ|গভীরে) (\d+): |(\d+)\. )", title_of(src))
    return "" if not m else f"Module {m[3]}" if m[3] else f"{m[1]} {m[2]}"


def length(src):
    m = re.search(r"\*\*সময়:\*\* (\d+) (ঘণ্টা|দিন)", unicodedata.normalize("NFC", (ROOT / src).read_text()))
    return f"{m[1]} {m[2]}" if m else ""


def icon(name):
    svg = (SITE / "assets/icons" / f"{name}.svg").read_text()
    return svg.replace("<svg ", '<svg class="i" aria-hidden="true" ', 1)


TICK = f'<i class="tickmark">{icon("check")}</i>'


def esc(text):
    return html.escape(text, quote=True)


def fix_links(body, src, page_out):
    def swap(m):
        link = html.unescape(m[1])
        if re.match(r"(https?:|mailto:|#)", link):
            extra = ' rel="noopener"' if link.startswith("http") else ""
            return f'href="{esc(link)}"{extra}'
        path, _, anchor = link.partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(src), path))
        anchor = f"#{anchor}" if anchor else ""
        if target == "README.md":
            return f'href="{posixpath.relpath(".", posixpath.dirname(page_out) or ".")}/{anchor}"'
        if target in PAGES:
            return f'href="{href(target, page_out)}{anchor}"'
        if not (ROOT / target).exists():
            raise SystemExit(f"Broken link in {src}: {link}")
        return f'href="{REPO}/blob/main/{target}{anchor}"'
    return re.sub(r'href="([^"]*)"', swap, body)


def chart_id(chart):
    return hashlib.sha256(chart.encode()).hexdigest()[:10]


def diagram(chart, src):
    """The diagram drawn by site/diagrams.py, once for each theme. CSS shows the right one."""
    label = re.search(r"accTitle: (.*)", chart)
    if not label:
        raise SystemExit(f"{src}: start the diagram with an accTitle line, for screen readers")
    pictures = ""
    for theme in ("light", "dark"):
        path = SITE / "diagrams" / f"{chart_id(chart)}-{theme}.svg"
        if not path.exists():
            raise SystemExit(f"{src}: diagram changed. Run python3 site/diagrams.py first")
        pictures += f'<div class="only-{theme}">{path.read_text().strip()}</div>'
    return f'<div class="diagram" role="img" aria-label="{esc(label[1].strip())}">{pictures}</div>'


def slug(value, sep="-"):
    """Same anchors as GitHub, so links work in both places."""
    return re.sub(r"[^\w\u0980-\u09ff\- ]", "", value.lower()).strip().replace(" ", sep)


def space_lists(text):
    """GitHub starts a list right after a paragraph line. Python-Markdown wants a blank line first."""
    out, code = [], False
    item = re.compile(r"\s*(?:[-*]|\d+\.) ")
    for line in text.split("\n"):
        if line.startswith("```"):
            code = not code
        before = out[-1] if out else ""
        if not code and re.match(r"(?:[-*]|\d+\.) ", line) and before.strip() and not item.match(before) and not before.startswith((" ", "#")):
            out.append("")
        out.append(line)
    return "\n".join(out)


def render(src):
    text = (ROOT / src).read_text()
    text = re.sub(r"^# .*\n", "", text, count=1)
    mermaid = []

    def keep(m):
        mermaid.append(m[1])
        return f"\n\nMERMAID{len(mermaid) - 1}\n\n"
    text = re.sub(r"```mermaid\n(.*?)```", keep, text, flags=re.S)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "codehilite", "toc", "sane_lists", "md_in_html"],
        extension_configs={
            "codehilite": {"guess_lang": False, "css_class": "code"},
            "toc": {"slugify": slug, "toc_depth": "2-3"},
        }, tab_length=2)
    body = md.convert(space_lists(text))
    for i, chart in enumerate(mermaid):
        body = body.replace(f"<p>MERMAID{i}</p>", diagram(chart, src))
    body = body.replace("<table>", '<div class="table" tabindex="0" role="group" aria-label="Table, scrolls sideways"><table>')
    body = body.replace("</table>", "</table></div>")
    body = re.sub(r"<li>\s*(?:<p>)?\[ \] ", '<li class="box">', body)
    body = re.sub(r'(<h2 id="(?:এখন-করো|তোমার-কাজ)">.*?</h2>\s*)<ol>', r'\1<ol class="todo">', body, flags=re.S)
    return body, md.toc_tokens


def no_strip(body):
    return re.sub(r"^\s*<blockquote>\s*<p>[^\n]*<strong>সময়:</strong>.*?</blockquote>", "", body, count=1, flags=re.S)


def meta_strip(body):
    """Turn the first '> **Time:** ...' line of a module into lesson facts and a goal."""
    m = re.match(r"\s*<blockquote>\s*<p>(.*?)</p>\s*</blockquote>", body, re.S)
    if not m or "<strong>সময়:</strong>" not in m[1]:
        return "", body
    facts = goal = ""
    for part in re.split(r"\s+·\s+", m[1].strip()):
        k = re.match(r"<strong>(.*?):</strong>\s*(.*)", part, re.S)
        text = k[2][:1].upper() + k[2][1:]
        if k[1].startswith("শেষে"):
            goal = f'<div class="goal">{icon("target")}<p><b>শেষে পারবে:</b> {k[2]}</p></div>'
        else:
            facts += f"<div><dt>{k[1]}</dt><dd>{text}</dd></div>"
    return f'<dl class="facts">{facts}</dl>{goal}', body[m.end():]


BOXES = {"এখন-করো": "list-checks", "এগোনোর-আগে": "flag", "তোমার-কাজ": "list-checks"}


def boxes(body):
    """Put the study, exercise and checkpoint parts of a lesson in their own panels."""
    parts = re.split(r'(?=<h2 id=")', body)
    for i, part in enumerate(parts):
        m = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', part, re.S)
        if m and m[1] in BOXES:
            rest = part[m.end():]
            if BOXES[m[1]] == "flag":
                rest = rest.replace("<ul>", '<ul class="todo">', 1)
            parts[i] = f'<section class="panel"><h2 id="{m[1]}">{icon(BOXES[m[1]])}{m[2]}</h2>{rest}</section>'
    return "".join(parts)


def sidebar(current, page_out):
    parts = []
    for name, pages in NAV:
        links = ""
        for p in pages:
            step = p in GUIDE
            data = f' data-page="{p}"' if step else ""
            here = ' aria-current="page"' if p == current else ""
            size = f"<small>{length(p)}</small>" if step else ""
            links += (f'<li><a href="{href(p, page_out)}"{data}{here}>{TICK if step else ""}'
                      f'<span>{esc(TITLES[p])}</span>{size}</a></li>')
        is_open = " open" if current in pages else ""
        parts.append(f'<details{is_open}><summary>{name}</summary><ul>{links}</ul></details>')
    return "".join(parts)


def toc(tokens):
    items = "".join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in tokens if t["level"] == 2)
    return f'<nav class="toc" aria-label="এই পাতায়"><p>এই পাতায়</p><ul>{items}</ul></nav>' if items else ""


def shell(title, description, content, page_out, page_class, nav, version):
    root = posixpath.relpath(".", posixpath.dirname(page_out) or ".") + "/"
    values = {
        "title": esc(title), "description": esc(description), "content": content, "root": root,
        "class": page_class, "nav": nav, "v": version, "repo": REPO,
        "canonical": URL + re.sub(r"(^|/)index\.html$", r"\1", page_out), "url": URL,
        "roadmap": href("ROADMAP.md", page_out), "templates": href("templates/README.md", page_out),
        "examples": href("example/README.md", page_out),
    }
    page = (SITE / "layout.html").read_text()
    page = re.sub(r"\{\{icon:([\w-]+)\}\}", lambda m: icon(m[1]), page)
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], page)


def description_of(body):
    for p in re.findall(r"<p>(.*?)</p>", body, re.S):
        text = html.unescape(re.sub(r"<[^>]+>", "", p)).replace("\n", " ").strip()
        if len(text) > 40:
            return text if len(text) < 156 else text[:152].rsplit(" ", 1)[0] + "..."
    return "Bangla তে free ডিজিটাল মার্কেটিং guide।"


def doc_page(src, version):
    page_out = out_path(src)
    body, tokens = render(src)
    index = search_rows(src, body, page_out)
    description = description_of(no_strip(body))
    intro, body = meta_strip(body)
    body = fix_links(boxes(body), src, page_out)
    intro = fix_links(intro, src, page_out)
    section = next(name for name, pages in NAV if src in pages)
    i = PAGES.index(src)
    pager = ""
    if i > 0:
        pager += f'<a class="prev" href="{href(PAGES[i-1], page_out)}">{icon("arrow-left")}<span><small>আগের</small>{esc(TITLES[PAGES[i-1]])}</span></a>'
    if i + 1 < len(PAGES):
        pager += f'<a class="next" href="{href(PAGES[i+1], page_out)}"><span><small>পরের</small>{esc(TITLES[PAGES[i+1]])}</span>{icon("arrow-right")}</a>'
    code = ""
    done = ""
    if src in GUIDE:
        after = PAGES[i + 1]
        done = (f'<section class="finish"><div><h2>Module টা শেষ?</h2>'
                f'<p class="after">এরপর: {esc(TITLES[after])}</p></div>'
                f'<a class="btn primary" data-finish="{src}" href="{href(after, page_out)}">শেষ, পরেরটায় যাই{icon("arrow-right")}</a>'
                f'<button class="undo" data-undo="{src}" hidden>শেষ হয়নি</button></section>')
    heading = title_of(src)
    phase = next((f" p{n + 1}" for n, (_, _, idx) in enumerate(PHASES) if src in [GUIDE[k] for k in idx]), "")
    where = f'<span>{section}</span>' + (f'<span>{label(src)}</span>' if label(src) else "")
    content = (
        f'<article class="doc{phase}"><header class="lesson"><p class="crumb">{where}</p><h1>{esc(TITLES[src])}</h1>{intro}{code}</header>'
        f'<div class="prose">{body}</div>{done}'
        f'<nav class="pager" aria-label="Pages">{pager}</nav>'
        f'<p class="edit"><a href="{REPO}/edit/main/{src}">ভুল পেলে ঠিক করে দাও</a></p></article>{toc(tokens)}')
    page = shell(f"{heading} | ডিজিটাল মার্কেটিং guide", description, content, page_out,
                 "is-doc", sidebar(src, page_out), version)
    return page_out, page, index


def search_rows(src, body, page_out):
    rows, url = [], re.sub(r"(^|/)index\.html$", r"\1", page_out)
    pieces = re.split(r'<h[23] id="([^"]+)">(.*?)</h[23]>', body)
    clean = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
    rows.append([TITLES[src], "", url, clean(pieces[0])[:600]])
    for anchor, heading, text in zip(pieces[1::3], pieces[2::3], pieces[3::3]):
        rows.append([TITLES[src], clean(heading), f"{url}#{anchor}", clean(text)[:600]])
    return rows


def home(version):
    out = "index.html"
    phases, week = "", 1
    for n, ((name, text, idx), weeks) in enumerate(zip(PHASES, WEEKS)):
        rows = "".join(
            f'<li><a href="{href(GUIDE[i], out)}" data-page="{GUIDE[i]}">{TICK}<span>{esc(TITLES[GUIDE[i]])}</span>'
            f'<small>{label(GUIDE[i])}</small><small>{length(GUIDE[i])}</small></a></li>' for i in idx)
        phases += (f'<details class="part p{n + 1}"{" open" if n == 0 else ""}><summary><span class="num" aria-hidden="true">{n + 1}</span><span><b>{name}</b><span>{text}</span></span>'
                   f'<small>{len(idx)}টা module, সপ্তাহ {week} থেকে {week + weeks - 1}</small></summary><ol>{rows}</ol></details>')
        week += weeks
    deep = "".join(f'<li><a href="{href(p, out)}"><span>{esc(TITLES[p])}<small>{length(p)}</small></span>{icon("arrow-right")}</a></li>' for p in ADVANCED)
    values = dict(phases=phases, deep=deep, modules=str(len(GUIDE)), weeks=str(sum(WEEKS)),
                  ntemplates=str(len([p for p in (ROOT / "templates").iterdir() if p.name != "README.md"])),
                  mindset=href("MINDSET.md", out), roadmap=href("ROADMAP.md", out), first=href(EXAMPLES[0], out),
                  growth=href(EXAMPLES[1], out), money=href(GUIDE[2], out), templates=href("templates/README.md", out),
                  tools=href("tools/README.md", out))
    text = re.sub(r"\{\{icon:([\w-]+)\}\}", lambda m: icon(m[1]), (SITE / "home.html").read_text())
    content = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m[1]], text)
    return shell("ডিজিটাল মার্কেটিং, শূন্য থেকে advanced",
                 "Bangla তে free, ধাপে ধাপে ডিজিটাল মার্কেটিং guide: offer, content, Meta আর Google ads, tracking, scaling।",
                 content, out, "is-home", sidebar(None, out), version)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    css = (SITE / "style.css").read_text()
    css += re.sub(r"\.code \{ background: #\w+;?", ".code {", HtmlFormatter(style="xcode").get_style_defs(".code"))
    dark = HtmlFormatter(style="github-dark").get_style_defs('[data-theme="dark"] .code')
    css += "\n@media screen {\n" + "\n".join(l for l in dark.splitlines() if l.startswith("[data-theme") and "background: #0d1117" not in l) + "\n}\n"
    js = (SITE / "app.js").read_text()
    version = hashlib.sha256((css + js).encode()).hexdigest()[:8]
    (OUT / "assets/style.css").write_text(css)
    (OUT / "assets/app.js").write_text(js)
    for f in ("geist.woff2", "geist-mono.woff2", "geist-LICENSE.txt", "favicon.svg", "social.png"):
        if (SITE / "assets" / f).exists():
            shutil.copy(SITE / "assets" / f, OUT / "assets" / f)
    (OUT / ".nojekyll").touch()
    rows = []
    for src in PAGES:
        path, page, index = doc_page(src, version)
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(page)
        rows += index
    (OUT / "index.html").write_text(home(version))
    (OUT / "assets/search.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
    missing = f'<article class="doc"><h1>এই পাতাটা নেই</h1><div class="prose"><p>হয়তো সরে গেছে। Search করো, অথবা ফিরে যাও <a href="{URL}">শুরুতে</a>।</p></div></article>'
    page = shell("পাতা নেই", "পাতা নেই", missing, "404.html", "is-doc", sidebar(None, "404.html"), version)
    page = re.sub(r'(href|src|data-root)="(?!https?:|#|data:|mailto:)(?:\./)?([^"]*)"', rf'\1="{URL}\2"', page)
    (OUT / "404.html").write_text(page)
    urls = [""] + [re.sub(r"(^|/)index\.html$", r"\1", out_path(p)) for p in PAGES]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{URL}{u}</loc></url>" for u in urls) + "</urlset>\n")
    for path in OUT.rglob("*.html"):
        ids = re.findall(r'<(?!svg|g |path|marker|defs|rect|line)[a-z0-9]+ [^>]*?\bid="([^"]+)"', path.read_text())
        twice = {i for i in ids if ids.count(i) > 1}
        if twice:
            raise SystemExit(f"{path}: these ids appear twice: {twice}")
    print(f"Built {len(PAGES) + 1} pages")


if __name__ == "__main__":
    main()
