"""Build public blog files from Markdown. See docs/BLOG_GUIDE.md for usage."""
import argparse
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from html import escape
import json
import math
from pathlib import Path
import re
from shutil import copyfile
from urllib.parse import quote, urljoin, urlsplit
import xml.etree.ElementTree as ET

import yaml
from latex2mathml.converter import convert
from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://mustafizur-r.github.io"
SOURCE = ROOT / "content/blog"
CATEGORIES = {
    "Research Insights": "研究の視点", "AI & XR": "AI・XR", "Academic Life": "研究生活",
    "Technical Tutorials": "技術解説", "Personal Thoughts": "随想", "Career & Education": "キャリア・教育",
}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
ASSET = r"[A-Za-z0-9_-][A-Za-z0-9._-]*\.(?:png|jpe?g|webp|gif|avif|mp4)"
MATH_ELEMENTS = set("""math mrow mi mn mo mtext mspace ms mglyph mfrac msqrt mroot
    mstyle merror mpadded mphantom mfenced menclose msub msup msubsup munder mover
    munderover mmultiscripts mprescripts none mtable mtr mtd mlabeledtr""".split())
FIELDS = set("title slug date updated author category tags description cover language translation featured draft".split())
REGISTRY = "docs/BLOG_PUBLIC_FILES.txt"


def loc(lang, en, ja):
    return ja if lang == "ja" else en


def base(lang):
    return loc(lang, "/blog/", "/ja/blog/")


def category(post):
    return loc(post["language"], post["category"], CATEGORIES[post["category"]])


def read_posts(source, drafts):
    posts = {}
    for file in sorted(source.glob("*.md")):
        try:
            document = file.read_text(encoding="utf-8-sig")
            match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", document, re.S)
            if not match:
                raise ValueError("Start the file with a YAML front matter block")
            header, body = match.groups()
            p = yaml.safe_load(header)
            if not isinstance(p, dict) or set(p) != FIELDS:
                raise ValueError("Check the front matter fields against example.md")
            if type(p["draft"]) is not bool or type(p["featured"]) is not bool:
                raise ValueError("draft and featured require true or false")
            if p["draft"] and not drafts:
                continue
            for field in ("title", "slug", "description", "category", "author", "language"):
                if not isinstance(p[field], str) or not p[field].strip():
                    raise ValueError("Missing " + field)
            if not re.fullmatch(SLUG, p["slug"]) or p["language"] not in ("en", "ja"):
                raise ValueError("Invalid slug or language")
            if p["category"] not in CATEGORIES or not isinstance(p["tags"], list) or not all(isinstance(t, str) for t in p["tags"]):
                raise ValueError("Invalid category or tags")
            if p["translation"] is not None and not re.fullmatch(SLUG, p["translation"]):
                raise ValueError("Invalid translation slug")
            for key in ("date", "updated"):
                if key == "updated" and not p[key]:
                    p[key] = p["date"]
                p[key] = date.fromisoformat(str(p[key])).isoformat()
            if p["updated"] < p["date"] or not body.strip():
                raise ValueError("Check modification date and article body")
            if p["author"] != "Md Mustafizur Rahman":
                raise ValueError("This personal blog template uses the portfolio owner's photo and biography")
            p["url"] = base(p["language"]) + "posts/" + p["slug"] + "/"
            if p["url"] in posts:
                raise ValueError("Duplicate article URL")
            words = len(re.findall(r"[\w'-]+", re.sub(r"[\u3040-\u30ff\u3400-\u9fff]", " ", body)))
            chars = len(re.findall(r"[\u3040-\u30ff\u3400-\u9fff]", body))
            p["minutes"] = max(1, math.ceil(words / 210 + chars / 500))
            p["body"] = body
            posts[p["url"]] = p
        except (TypeError, ValueError, KeyError, yaml.YAMLError) as err:
            raise ValueError(f"{file.name}: {err}") from err
    for p in posts.values():
        lang = loc(p["language"], "ja", "en")
        target = base(lang) + "posts/" + str(p["translation"]) + "/"
        p["alternate"] = target if target in posts else None
        if p["alternate"] and posts[target]["translation"] != p["slug"]:
            raise ValueError("Translation slugs must point to each other")
    return sorted(posts.values(), key=lambda p: (-date.fromisoformat(p["date"]).toordinal(), p["slug"]))


def read_time(p):
    return loc(p["language"], f'{p["minutes"]} min read', f'読了約{p["minutes"]}分')


def media(name, post, source, assets, optional=False):
    if not name and optional:
        return ""
    folder = source / "assets" / post["slug"]
    allowed = source
    if optional and isinstance(name, str) and name.startswith("/media/blog/"):
        folder = allowed = ROOT / "media/blog"
        name = name.removeprefix("/media/blog/")
    if not isinstance(name, str) or not re.fullmatch(ASSET, name, re.I):
        raise ValueError(f"Use a local media filename in {post['slug']}: {name}")
    path = folder / name
    if not path.is_file() and optional:
        return ""
    if not path.is_file() or not path.resolve().is_relative_to(allowed.resolve()):
        raise ValueError(f"Missing local media: {path}")
    url = post["url"] + name
    assets[url.lstrip("/")] = path
    return url


def render_body(p, source, assets):
    def link_open(renderer, tokens, idx, options, env):
        link = tokens[idx]
        url = urlsplit(urljoin(SITE + p["url"], link.attrGet("href")))
        if url.scheme in ("http", "https") and (
            url.netloc != urlsplit(SITE).netloc
            or url.path.lower().endswith(".pdf")
            or "/files/certificates/" in url.path
        ):
            link.attrSet("target", "_blank")
            link.attrSet("rel", "noopener noreferrer")
        return renderer.renderToken(tokens, idx, options, env)

    def fence(tokens, idx, options, env):
        token = tokens[idx]
        language = token.info.strip()
        if language == "math":
            # Keep MathML structure and text only. Drop URL, style and event attributes.
            tree = ET.fromstring(convert(token.content))
            for node in tree.iter():
                if not node.tag.startswith("{http://www.w3.org/1998/Math/MathML}"):
                    raise ValueError("Unexpected math markup")
                node.tag = node.tag.split("}", 1)[1]
                if node.tag not in MATH_ELEMENTS:
                    raise ValueError(f"Unsupported math element: {node.tag}")
                node.attrib = {k: v for k, v in node.attrib.items() if k in {"display", "mathvariant", "stretchy", "rowspan", "columnspan", "linethickness"}}
            return '<div class="equation">' + ET.tostring(tree, encoding="unicode") + '</div>'
        if language == "video":
            name = token.content.strip()
            if not name.lower().endswith(".mp4"):
                raise ValueError("Video fences require a local MP4")
            url = escape(media(name, p, source, assets))
            label = loc(p["language"], "Play video", "動画を再生")
            return f'<a class="blog-video" href="{url}">{label}</a>'
        try:
            lexer = get_lexer_by_name(language)
        except ClassNotFound:
            return "<pre><code>" + escape(token.content) + "</code></pre>"
        return highlight(token.content, lexer, HtmlFormatter(cssclass="syntax"))

    parser = MarkdownIt("commonmark", {"html": False}).enable("table")
    parser.add_render_rule("link_open", link_open)
    parser.renderer.rules["fence"] = fence
    tokens = parser.parse(p["body"])
    p["contents"] = []
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            title = tokens[index + 1].content
            anchor = f"section-{len(p['contents']) + 1}"
            token.attrSet("id", anchor)
            p["contents"].append((anchor, title))
        for child in token.children or []:
            if child.type == "image":
                name = child.attrGet("src")
                if name.lower().endswith(".mp4"):
                    raise ValueError("Use a video fence for MP4")
                child.attrSet("src", media(name, p, source, assets))
                child.attrSet("loading", "lazy")
        children = token.children or []
        if len(children) == 1 and children[0].type == "image":
            image = children[0]
            caption = image.attrGet("title")
            if caption and tokens[index - 1].type == "paragraph_open":
                figure = parser.renderer.renderInline(children, parser.options, {})
                token.children = []
                token.type = "html_block"
                token.content = f'<figure>{figure}<figcaption>{escape(caption)}</figcaption></figure>'
                tokens[index - 1].hidden = tokens[index + 1].hidden = True
    return parser.renderer.render(tokens, parser.options, {})


def cover_figure(p):
    if not p["image"]:
        return ""
    label = loc(p["language"], "Open full-size figure", "図を原寸で開く")
    return f'''<a class="blog-figure" href="{escape(p['image'])}">
<img src="{escape(p['image'])}" alt="{escape(p['title'])}" loading="lazy"><span>{label} ↗</span></a>'''


def publication_label(p):
    if p["draft"]:
        return loc(p["language"], "Unpublished draft", "未公開の草稿")
    return f'<time datetime="{p["date"]}">{p["date"]}</time>'


def card(p, featured=False):
    lead = loc(p["language"], "Featured article", "注目の記事") + " · " if featured else ""
    return f'''<article class="article-card">{cover_figure(p)}<div><p class="study-meta">{lead}{escape(category(p))}</p>
<h3><a href="{p['url']}">{escape(p['title'])}</a></h3><p>{escape(p['description'])}</p>
<p class="article-meta">{escape(p['author'])}<br>{publication_label(p)} · {read_time(p)}</p>
<a class="read-article" href="{p['url']}">{loc(p["language"],"Read Article","記事を読む")} →</a></div></article>'''


def listing(lang, posts):
    t = lambda en, ja: loc(lang, en, ja)
    title = t("Thoughts &amp; Perspectives", "思考と視点")
    subtitle = t("Exploring research, technology, academic life, and ideas beyond my publications.",
                 "研究、テクノロジー、アカデミックライフ、そして論文の枠を超えたアイデアを綴ります。")
    opts = "".join(f'<option value="{escape(key)}">{escape(t(key, val))}</option>' for key, val in CATEGORIES.items())
    featured = next((p for p in posts if p["featured"]), None)
    ordered = ([featured] if featured else []) + [p for p in posts if p is not featured]
    cards = "".join(f'<div class="{"featured" if p is featured else "standard"}" data-category="{escape(p["category"])}" data-tags="{escape(" ".join(p["tags"]))}">{card(p, p is featured)}</div>' for p in ordered)
    empty = t("No articles published yet.", "記事はまだ公開されていません。")
    return f'''<div class="wrap blog-content"><div class="blog-intro"><p class="kicker">{t("Personal blog","個人ブログ")}</p><h1>{title}</h1><p class="lede">{subtitle}</p></div>
<section class="articles"><h2>{t("Latest articles","最新の記事")}</h2>
<div class="blog-tools"><label>{t("Search articles","記事を検索")}<input type="search" id="article-search"></label>
<label>{t("Category","カテゴリー")}<select id="article-category"><option value="">{t("All categories","すべて")}</option>{opts}</select></label></div>
<div class="article-grid">{cards}</div><p id="article-status" role="status">{"" if posts else empty}</p>
<div class="blog-pagination" hidden><button type="button" data-page="-1">{t("Previous","前へ")}</button><span></span><button type="button" data-page="1">{t("Next","次へ")}</button></div>
<a class="rss-link" href="{base(lang)}feed.xml">RSS</a></section></div>'''


def article(p, posts):
    lang = p["language"]
    t = lambda en, ja: loc(lang, en, ja)
    cover = cover_figure(p)
    entries = "".join(f'<li><a href="#{anchor}">{escape(title)}</a></li>' for anchor, title in p["contents"])
    toc = f'<details class="post-contents" open><summary>{t("On this page","目次")}</summary><ol>{entries}</ol></details>' if entries else ""
    related = [other for other in posts if other is not p and (other["category"] == p["category"] or set(other["tags"]) & set(p["tags"]))][:3]
    more = f'<section><h2>{t("Related articles","関連記事")}</h2>{"".join(card(other) for other in related)}</section>' if related else ""
    url = quote(SITE + p["url"], safe="")
    bio = t("I explore the intersection of artificial intelligence, extended reality, and human-computer interaction to develop intelligent systems for healthcare and rehabilitation.", "人工知能、拡張現実、ヒューマンコンピュータインタラクションの交差領域で、医療・リハビリテーションを支援する知的システムを研究しています。")
    available = "" if p["alternate"] else f'<p class="article-meta">{t("Available in English only.","この記事は日本語のみです。")}</p>'
    return f'''<div class="wrap"><article class="post"><a href="{base(lang)}">← {t("Back to blog","ブログに戻る")}</a><p class="study-meta">{escape(category(p))}</p><h1>{escape(p["title"])}</h1>
<div class="byline"><img alt="" width="48" height="48" src="/media/mustafizur.webp"><div>{escape(p["author"])}<br>{publication_label(p)} · {read_time(p)}</div></div>{available}{cover}{toc}
<div class="post-body">{p["html"]}</div><div class="share"><button type="button" id="copy-link">{t("Copy article link","記事のリンクをコピー")}</button>
<a href="https://www.linkedin.com/sharing/share-offsite/?url={url}" target="_blank" rel="noopener noreferrer">LinkedIn</a> <a href="mailto:?subject={quote(p["title"],safe="")}&amp;body={url}">{t("Email","メール")}</a><span role="status"></span></div>
<section><h2>{t("About the author","著者について")}</h2><p>{escape(p["author"])}</p><p>{bio}</p><a href="{t("/","/ja/")}#about">{t("Academic profile","プロフィール")}</a></section>{more}</article></div>'''


def page(lang, url, title, description, body, alternate, post=None):
    home = loc(lang, "/", "/ja/")
    original = (ROOT / home.strip("/") / "index.html").read_text(encoding="utf8")
    header = re.search(r"<header\b.*?</header>", original, re.S)[0]
    header = header.replace('href="#', f'href="{home}#')
    header = header.replace(f'href="{base(lang)}"', f'aria-current="page" href="{base(lang)}"')
    header = re.sub(r'href="[^"]+"(?= hreflang=)', f'href="{alternate or base(loc(lang,"ja","en"))}"', header)
    footer = re.search(r"<footer\b.*?</footer>", original, re.S)[0].replace('href="#profile"', 'href="#top"')
    alt_lang = loc(lang, "ja", "en")
    alt_tags = (f'<link rel="alternate" hreflang="{alt_lang}" href="{SITE}{alternate}">'
                f'<link rel="alternate" hreflang="{lang}" href="{SITE}{url}">') if alternate else ""
    metadata = ""
    if post and not post["draft"]:
        info = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": title,
                "description": description, "url": SITE + url, "inLanguage": lang,
                "author": {"@type": "Person", "name": post["author"], "url": SITE + home + "#about"},
                "datePublished": post["date"], "dateModified": post["updated"]}
        if post["image"]:
            info["image"] = SITE + post["image"]
        metadata = '<script type="application/ld+json">' + json.dumps(info, ensure_ascii=False).replace("<", "\\u003c") + '</script>'
    image = SITE + ((post or {}).get("image") or "/media/mustafizur.webp")
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · M. Rahman</title><meta name="description" content="{escape(description)}">
<link rel="canonical" href="{SITE}{url}">{alt_tags}
<meta property="og:type" content="{"article" if post else "website"}"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:url" content="{SITE}{url}"><meta property="og:image" content="{image}">
<link rel="alternate" type="application/rss+xml" title="RSS" href="{base(lang)}feed.xml">
<link rel="icon" href="/media/m.webp"><link rel="stylesheet" href="/css/main.css"><link rel="stylesheet" href="/css/blog.css">
<script defer src="/js/portfolio.js"></script><script defer src="/js/blog.js"></script>{metadata}</head>
<body class="blog-page" id="top"><a class="skip" href="#blog-main">{loc(lang,"Skip to content","本文へ移動")}</a>{header}<main id="blog-main">{body}</main>{footer}</body></html>
'''


def rss(lang, posts):
    tree = ET.Element("rss", version="2.0")
    channel = ET.SubElement(tree, "channel")
    for key, val in {"title": loc(lang, "Thoughts & Perspectives", "思考と視点"), "link": SITE + base(lang),
                     "description": loc(lang, "Personal blog of Md Mustafizur Rahman", "Md Mustafizur Rahman の個人ブログ"), "language": lang}.items():
        ET.SubElement(channel, key).text = val
    for post in posts:
        item = ET.SubElement(channel, "item")
        stamp = datetime.combine(date.fromisoformat(post["date"]), time.min, timezone.utc)
        for key, val in {"title": post["title"], "link": SITE + post["url"], "guid": SITE + post["url"],
                         "description": post["description"], "pubDate": format_datetime(stamp, usegmt=True)}.items():
            ET.SubElement(item, key).text = val
    return ET.tostring(tree, encoding="unicode", xml_declaration=True) + "\n"


def build(source, output, drafts):
    if drafts and (output == ROOT or output.is_relative_to(ROOT)):
        raise ValueError("Use an output directory outside the repository for private previews")
    posts = read_posts(source, drafts)
    generated, assets, urls = {}, {}, []
    for p in posts:
        p["image"] = media(p["cover"], p, source, assets, optional=True)
        if p["image"].lower().endswith(".mp4"):
            raise ValueError("Cover must be an image")
        p["html"] = render_body(p, source, assets)
    for lang in ("en", "ja"):
        items = [p for p in posts if p["language"] == lang]
        url = base(lang)
        title = loc(lang, "Thoughts & Perspectives", "思考と視点")
        desc = loc(lang, "Exploring research, technology, academic life, and ideas beyond my publications.",
                   "研究、テクノロジー、アカデミックライフ、そして論文の枠を超えたアイデアを綴ります。")
        generated[url[1:] + "index.html"] = page(lang, url, title, desc, listing(lang, items), base(loc(lang,"ja","en")))
        generated[url[1:] + "feed.xml"] = rss(lang, [p for p in items if not p["draft"]])
        urls.append((url, None))
        for p in items:
            generated[p["url"][1:] + "index.html"] = page(lang, p["url"], p["title"], p["description"], article(p, items), p["alternate"], p)
            if not p["draft"]:
                urls.append((p["url"], p["updated"]))
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf8")
    sitemap = re.sub(r'\s*<!-- Generated blog URLs -->.*?<!-- End generated blog URLs -->', '', sitemap, flags=re.S)
    entries = ["    <!-- Generated blog URLs -->"]
    for url, modified in urls:
        lastmod = f"<lastmod>{modified}</lastmod>" if modified else ""
        entries.append(f"    <url><loc>{SITE}{url}</loc>{lastmod}</url>")
    entries.append("    <!-- End generated blog URLs -->")
    sitemap = sitemap.replace("</urlset>", "\n".join(entries) + "\n</urlset>")
    manifest = sorted(set(generated) | set(assets))
    registry = output / REGISTRY
    old = registry.read_text(encoding="utf8").splitlines() if registry.exists() else []
    for name in set(old) - set(manifest):
        if not re.fullmatch(rf"(?:ja/)?blog/(?:posts/{SLUG}/(?:index\.html|{ASSET})|index\.html|feed\.xml)", name):
            raise ValueError(f"Invalid generated manifest entry: {name}")
        path = output / name
        if not path.resolve().is_relative_to(output):
            raise ValueError("Generated file outside output directory")
        path.unlink(missing_ok=True)
    for name, data in {**generated, "sitemap.xml": sitemap, REGISTRY: "\n".join(manifest) + "\n"}.items():
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf8", newline="\n")
    for name, src in assets.items():
        path = output / name
        path.parent.mkdir(parents=True, exist_ok=True)
        copyfile(src, path)
    print(f"{len(posts)} articles; {len(manifest)} generated public blog files.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--source", type=Path, default=SOURCE)
    cli.add_argument("--output", type=Path, default=ROOT)
    cli.add_argument("--include-drafts", action="store_true", help="Private preview outside the repository only")
    args = cli.parse_args()
    build(args.source.resolve(), args.output.resolve(), args.include_drafts)
