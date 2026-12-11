# Publishing a blog article

The English listing is at [/blog/](https://mustafizur-r.github.io/blog/) and the Japanese listing is at [/ja/blog/](https://mustafizur-r.github.io/ja/blog/) after deployment. Both are static GitHub Pages sites. Python is needed only when preparing a release.

## Set up once

From the repository root on Windows, use Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r scripts/blog-requirements.txt
```

The builder uses markdown-it-py for CommonMark and tables, PyYAML for front matter, Pygments for fenced code, and latex2mathml for static equations. All rendering happens locally.

## Write and save a draft

Copy `content/blog/example.md` to a new `.md` file in the same directory. Leave the example unchanged. The template and two approved December 11 articles are allowlisted for Git. Other Markdown files and source media in this directory are ignored. Keep a separate private backup of your writing. Review `git ls-files content/blog` before committing because ignore rules do not remove previously tracked files.

Keep all template fields. Use a unique lowercase, hyphenated slug, an ISO publication date, the portfolio owner's name, a short description, and `en` or `ja`. Set `updated` to the revision date, or leave it null to use the publication date. Tags are a YAML list such as `[rehabilitation, XR]`. Quote text containing a colon. Use either `true` or `false` for `featured` and `draft`. A draft with a null date is skipped by the public build. Supply its intended publication date before previewing.

Choose one category, using its English key in both languages.

- Research Insights
- AI & XR
- Academic Life
- Technical Tutorials
- Personal Thoughts
- Career & Education

Each locale lists its own articles newest first. Search matches the title, description, category, date or tags. The newest featured article leads the listing and appears once. Results paginate after six articles. The estimate uses 210 words or 500 Japanese characters per minute, with a one-minute minimum.

## Add images, videos, code and equations

Place each article's source media under `content/blog/assets/<slug>/`. Use simple ASCII filenames with letters, numbers, dots, underscores and hyphens. Set `cover` to an image filename or null. Missing covers fall back to a text-led layout. An original cover in the repository can also be referenced as `/media/blog/filename.webp`. The public build copies it into the article directory only when the article is published. Both translations can reference the same source folder when their slugs match.

```markdown
![Describe what the figure shows](diagram.webp "Caption displayed beneath the figure")
```

Use PNG, JPEG, WebP, AVIF or GIF for images. Reference figures with Markdown, including a descriptive alt and optional caption. Put a figure on its own line. For an optional MP4, put its filename alone inside a fenced code block labeled `video`. Readers activate a playback link to load it. Only files actually referenced by eligible articles are copied into the public output.

Use standard Markdown headings, lists, links and pipe tables. Use a language such as `python` in a code fence for highlighting. For equations, put LaTeX inside a fence labeled `math`. For references, use a Markdown heading and linked list. Arbitrary HTML in article text is escaped.

## Link translations

Use separate English and Japanese Markdown files. Set each file's `translation` to the other file's slug. Leave it null for a single-language article. When both versions are public the language control opens the matching article. Otherwise it opens the other listing, and the article shows its available language.

## Preview privately

To inspect only the approved public site, build it and serve the repository over loopback.

```powershell
.\.venv\Scripts\python scripts/build-blog.py
.\.venv\Scripts\python -m http.server 8000 --bind 127.0.0.1
```

Open [English](http://127.0.0.1:8000/blog/) or [Japanese](http://127.0.0.1:8000/ja/blog/). The article URL is `/blog/posts/<slug>/` in English or `/ja/blog/posts/<slug>/` in Japanese.

For a private draft preview, use a separate temporary directory. Give drafts a date first. Copy only the drafts you wish to review, plus their assets, into the preview input directory. Run from the repository root:

```powershell
$preview = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
$inputDir = Join-Path $preview 'source'
$outputDir = Join-Path $preview 'site'
New-Item -ItemType Directory -Path $inputDir,$outputDir | Out-Null
Copy-Item content/blog/my-article.md $inputDir
if (Test-Path content/blog/assets) { Copy-Item content/blog/assets $inputDir -Recurse }
Copy-Item css,js,media $outputDir -Recurse
.\.venv\Scripts\python scripts/build-blog.py --include-drafts --source $inputDir --output $outputDir
.\.venv\Scripts\python -m http.server 8001 --bind 127.0.0.1 --directory $outputDir
```

Open [the private preview](http://127.0.0.1:8001/blog/). This preview serves the blog and its shared styles and media. Use the public-site preview above for links back to the main portfolio. Never upload the private preview directory.

## Approve, build and maintain

1. Review the draft, its media rights, dates, profile details, translation links and citations.
2. After publication approval, change `draft` to `false` and run `.\.venv\Scripts\python scripts/build-blog.py`.
3. Review both listings, the article, feeds, sitemap and `docs/BLOG_PUBLIC_FILES.txt`. Use the release report's publishing procedure after deployment approval. The generated HTML, feeds and approved public media go into the publishing tree. Keep private Markdown, scripts and documentation outside that tree.
4. For updates, edit the Markdown, set `updated`, and rebuild. For withdrawal, set `draft: true` or remove the source from the input folder, then rebuild. The build removes previously generated article pages and assets listed in its registry, and regenerates the feeds, listings and sitemap. Review removals before the next release. An already published file may still exist in Git history or external caches.

For future Codex work, provide the Markdown filename, language, assets and whether you want a private preview or an approved public build. Deployment is a separate decision.
