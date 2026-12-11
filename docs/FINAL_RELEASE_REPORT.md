# Final release verification

## Link behavior update awaiting deployment approval

The existing production baseline is `679704cf48bcaaa3953baf02411eb1e1d3d841da`. The next release is a direct child of that baseline. Use the new release SHA from the preparation record after approval.

All 481 anchors across the nine public content pages were checked. The 272 external or document links have `target="_blank"` and `rel="noopener noreferrer"`. The remaining 209 use the current tab. The static DOM matched the approved site after excluding link behavior attributes, including the previous download hint on the local Japanese résumé. A server may still deliver a CV as a download according to its HTTP headers. Current and future Markdown references receive their attributes during generation. Full-size blog images use the current tab and the portfolio figure dialogs continue to open inline.

Chrome verified the English and Japanese profile links opened isolated tabs with no opener or referrer using a local test destination, local certificate images opened in separate tabs, and portfolio figure dialogs, blog and language navigation, articles and infographic links stayed in the original tab. The public manifest remains 87 website files plus the empty Pages marker.

## December 11 publication candidate

Both approved English articles have publication and modification date 2026-12-11. Only their draft flags changed in the supplied Markdown. The public build contains two English posts, their byte-identical original WebP covers, two English RSS items, zero Japanese RSS items and nine sitemap URLs. If deployment moves to another date, update both articles' dates to the actual publication day, regenerate and reverify the release before pushing main.

The reconstructed allowlist is recorded in `docs/PRODUCTION_FILES.txt`: 87 website files, plus the empty publishing-only `.nojekyll` marker. The review below this section records earlier development phases and counts. The final source commit includes the two approved Markdown files, source covers, example template and safe build tools. The public payload includes only generated and static website files.

Final Chrome checks passed on both homepages in light and dark modes at 390 and 1440 CSS pixels. Tests covered the HCI identity, both CV downloads, seven awards, news before publications, nine independent disclosures, lazy loading and visible playback of all three videos, pause on collapse, blog search, filtering, both article dates, covers, tables and page overflow. Generated article references matched the supplied Markdown. Nine distinct external destinations returned 200. The Logitech newsroom returned 403 to the automated request and its announcement had been confirmed separately in editorial review.

The verified remote baseline for main and backup/original-website is `54331acbdd5a73aa5cb8a16218045a4ab9c8a93a`. The source branch and prepared publishing commit are separate. Main deployment requires separate approval.
## HCI identity, awards and original article previews

The English and Japanese profile headlines now identify Human-Computer Interaction (HCI). The introduction and interests retain AI, XR, human motion generation and rehabilitation. Both localized homepages and their archive profile panels retain the research action, English release CV and local Japanese résumé.

The supplied screenshot showed the Awards and Scholarships timeline. Date and country now form one metadata group. The award title and description share the other column and the ABC certificate has a dedicated link. At narrow widths the metadata moves above each title. Both locales retain seven records.

The original English Markdown and both supplied WebP files were used without altering their contents. The spatial stylus article leads the private listing as the featured article. Emerging HCI directions follows as a normal article. The supplied comparison and infographic explicitly pair MX Ink with Meta Quest and Muse with Apple Vision Pro. Each article has an 832px maximum reading width, a linked contents list, an uncropped full-size figure link and its related article.

### Verification and approval status

- Both drafts remain private. Date fields supplied by the author have been preserved in Markdown. The private reader shows “Unpublished draft” until publication is approved. Assign the actual publication and modification dates when approving the public build.
- Chrome tested the homepages, localized blog navigation and both English articles at 320, 390, 768 and 1440 CSS pixels in both themes. Checks covered search, category filtering, reading times (5 and 6 minutes), contents anchors, tables, related links, full-size figures, copy-link feedback, awards certificate destinations and horizontal overflow. Both cover files matched their source bytes.
- All article-local destinations and fragments resolved. The 11 reference links map to 10 distinct external destinations. Nine returned HTTP 200. The Logitech Muse newsroom declined the automated GET with HTTP 403; its announcement was separately verified through the indexed newsroom page.
- Both public RSS feeds are empty. Both listings and the five existing site routes remain in the public sitemap. Neither draft appears in the public output, feed or sitemap. The recalculated allowlist contains **83 public files plus the release marker**. Publishing these two articles with their current covers would add four files. The release manifest derives the final list at build time.
- Changes cover the two homepages and archive profile panels, shared awards and blog CSS, blog builder and publishing guide. Private review screenshots and generated draft pages are outside the repository. Both original Markdown paths are Git-ignored.
- Local review: [draft listing](http://127.0.0.1:8751/blog/), [spatial stylus](http://127.0.0.1:8751/blog/posts/spatial-stylus-interaction/), [emerging HCI directions](http://127.0.0.1:8751/blog/posts/emerging-hci-research-directions/) and [awards](http://127.0.0.1:8751/#awards).

## Homepage hero CV actions

The English and Japanese homepages now offer Research, English CV and Japanese CV in that order, with localized labels. Both CV actions share the outlined style and a decorative download icon. The English action uses the existing GitHub release asset. The Japanese action uses `files/MdMustafizur_Rahman_rirekisho.pdf` from the English homepage and `../files/MdMustafizur_Rahman_rirekisho.pdf` from the Japanese homepage.

Chrome passed 36 layout checks across both locales, light and dark themes, and widths 320, 375, 390, 430, 768, 1024, 1440, 1920 and 3840 CSS pixels. Button heights matched throughout. At 320–430px the CV buttons fit side by side below Research. At tested widths of 1024px and above all three occupied one row. The Research action reached the local research section in both languages. All four CV clicks completed downloads with the expected filenames. Both PDF destinations returned the PDF file signature.

Changed files for this update are `index.html`, `ja/index.html`, `css/main.css` and this report. Both CV assets were preserved. The production manifest count remains 83 website files plus the release marker.

## Final section order and personal blog

Both homepages now read in this order: academic profile, about and research interests, recent news, publications, research, experience, education, awards, skills, training, additional projects, then contact. The HTML sections themselves moved. A before-and-after comparison verified identical section contents and ID sets for each homepage. The main and archive navigation follows About, News, Publications, Research, Background, Blog, Contact, Language and Theme in the corresponding language. Scroll tracking uses the reordered local navigation targets. Blog opens in the same tab.

### Blog and publishing

The public build contains two localized listings and two RSS feeds, with zero published articles. The only repository article source is an unpublished workflow example. Generated article pages support translations, author information, cover images, captions, code, equations, tables, optional video, sharing, related posts and BlogPosting metadata. The build regenerates search and category data in the static listing markup. It maintains the sitemap and removes withdrawn generated files using its output registry.

- Updated portfolio files: `index.html`, `ja/index.html`, `news.html`, `ja/news.html`, `js/portfolio.js`, `sitemap.xml` and `.gitignore`.
- Added publishing files: `scripts/build-blog.py`, `scripts/blog-requirements.txt`, `content/blog/example.md`, `css/blog.css`, `js/blog.js`, `blog/index.html`, `ja/blog/index.html`, `blog/feed.xml` and `ja/blog/feed.xml`.
- Updated release materials: this report, [publishing guide](BLOG_GUIDE.md), [generated blog file registry](BLOG_PUBLIC_FILES.txt) and eight screenshots below.
- The current publishing allowlist resolves to **83 existing website files**, plus the release-only `.nojekyll` marker. The procedure derives its file list from the portfolio allowlist and generated blog registry, allowing future articles and their referenced media to change the count. Markdown, scripts, drafts, QA fixtures, screenshots and review documentation are excluded from the publishing tree.

### Actual verification

| Area | Result |
| --- | --- |
| Responsive navigation and reading order | Chrome tested both homepages and both blog listings in light/dark at 320, 375, 390, 430, 768, 1024, 1440, 1920 and 3840 CSS pixels. No horizontal overflow. About, News, Publications, Research, Background and Contact each received the active highlight at its desktop destination. Mobile section links, Escape dismissal, same-tab Blog navigation, language switching and return to the homepage passed. |
| Portfolio interactions | Both homepages showed six initial news items and fourteen expanded. Each archive retained fourteen items. All/Journal/Conference yielded 5/1/4. All nine card disclosures, original figure dialogs, three visibility-triggered videos, pause on collapse, native details and local certificate targets passed in Chrome. |
| Empty public build | Rebuilding produced byte-identical public blog files and sitemap. Each feed parsed with zero items. The sitemap contained all five existing routes plus the two blog listings. Invalid publication dates and private previews directed into the repository were rejected. |
| Private article fixture build | Nine temporary fixture articles exercised featured selection, descending dates, translated and untranslated routes, code highlighting, MathML, a table, a captioned figure, missing-cover fallback and HTML escaping. Drafts stayed out of public output. Withdrawing a test article removed its page and sitemap entry. Two identical builds produced identical file hashes. |
| Populated listing and article interactions | Chrome, Firefox and WebKit passed search, combined category filtering, zero-result feedback, pagination, article links, translation switching, the single-language notice, share-control feedback and theme persistence. The embedded fixture MP4 was first requested on activation and played in all three engines. WebKit playback was verified on a local HTTP preview with byte-range support. Fixture articles stayed outside the repository and publishing tree. |
| Scope | Tests ran on local desktop engines with responsive viewport emulation. Live GitHub Pages, physical mobile devices, and sending external LinkedIn or email shares were outside this verification. |

| Blog view | English | Japanese |
| --- | --- | --- |
| Desktop | [Light](screenshots/blog-en-light-desktop.png) · [Dark](screenshots/blog-en-dark-desktop.png) | [Light](screenshots/blog-ja-light-desktop.png) · [Dark](screenshots/blog-ja-dark-desktop.png) |
| Mobile | [Light](screenshots/blog-en-light-mobile.png) · [Dark](screenshots/blog-en-dark-mobile.png) | [Light](screenshots/blog-ja-light-mobile.png) · [Dark](screenshots/blog-ja-dark-mobile.png) |

Local previews: [English blog](http://127.0.0.1:8744/blog/) · [Japanese blog](http://127.0.0.1:8744/ja/blog/).

## Full-width research and project details

The previous disclosure lived inside the right-hand grid cell. Opening it increased the height of that cell and recentered the adjacent figure. All six research cards and three additional projects now contain a two-column overview followed by a separate full-width panel. The overview retains its original responsive grid. Its button exposes the panel ID and expanded state. The bottom collapse button returns keyboard focus to the same control.

The two gait demonstrations and their clinical captions sit side by side above 800 CSS pixels and stack at narrower widths. The certificate and publication information follow the same breakpoint. The ARPoseTrainer action opens its own panel and reveals the centered 16:9 player, capped at 960 pixels.

### Responsive and interaction checks

| Check | Local browser results |
| --- | --- |
| Layout matrix | Chrome 158, Firefox 153 and WebKit 26.5 each passed EN and JA, light and dark, at 320, 375, 390, 430, 768, 1024, 1440, 1920 and 3840 CSS pixels. Across 972 card checks, each panel filled the interior width below its overview. Figure and overview geometry held steady during expansion. The gait and award layouts switched at the expected breakpoint. No horizontal overflow or JavaScript exceptions were observed. |
| Collapsed appearance | Chrome measurements taken before and after the edit showed zero difference in card, figure and text-column size or relative position across all nine widths and both languages. |
| Disclosure and enlargement | In each engine and language, all nine cards opened with Space. Enter on the bottom collapse control restored focus to the disclosure. Each original figure opened in the viewer and closed with Escape. |
| Content and resources | Existing detail nodes were moved into labeled sections, preserving the paper titles, author and supervisor links, technical descriptions, clinical captions, GIF links and sizes, DOI, award PDF and JSPS KAKENHI acknowledgment. HEAD requests succeeded for all 29 distinct local card destinations on each homepage. Both languages also exposed all nine detail panels and three direct MP4 links with scripting disabled in all three engines. |

### Video playback checks

This revision supersedes the earlier click-only playback results below. A shared IntersectionObserver controller attaches a video's source near the viewport and starts muted playback when at least half the available player height is visible. Users can explicitly play ARPoseTrainer from its overview. The three original MP4 files are unchanged.

- All three engines recorded zero initial MP4 requests with the panels closed. Opening the first panel while its players were offscreen also issued zero MP4 requests.
- On both homepages at a 390 × 844 viewport, each video advanced, started muted, accepted an unmute and seek, and looped across its endpoint. Scrolling away paused playback. Returning resumed playback after an automatic pause and preserved an explicit manual pause. Closing the tested gait and ARPoseTrainer panels stopped playback. ARPoseTrainer entered and exited fullscreen in each engine and language.
- Reduced-motion emulation, a simulated data-saving preference and a simulated autoplay-policy rejection each left the video paused and allowed explicit playback. A simulated tab-visibility change paused and resumed eligible playback in all three engines. These checks used desktop browser engines and mobile viewport emulation. Physical device playback, audible speaker output and operating-system backgrounding were not independently tested.

### Review files

Changed production files are `index.html`, `ja/index.html`, `css/main.css` and `js/portfolio.js`. At that stage the public allowlist covered the portfolio alone. This report and the following nine review PNGs are outside the publishing tree.

| View | Screenshots |
| --- | --- |
| ABCPL desktop | [Collapsed](screenshots/details-abc-collapsed.png) · [Expanded](screenshots/details-abc-expanded.png) · [Gait demonstrations](screenshots/details-gait.png) · [Publication and award](screenshots/details-award.png) |
| ABCPL mobile | [English light](screenshots/details-abc-mobile.png) · [Japanese dark](screenshots/details-ja-dark-mobile.png) |
| Other expanded cards | [Avatar-mediated rehabilitation](screenshots/details-avatar.png) · [ARPoseTrainer](screenshots/details-arpose.png) · [Handwrite AI](screenshots/details-handwrite.png) |

## Career timeline and visual review

Each of the six entries shows its date range, organization and logo, position, location or project designation, short responsibility summary and relevant techniques. A native disclosure holds the original responsibility list, including supervisor, organization and article links. The RealEzy entry keeps “Singapore Project” as the source’s location description. Dates remain readable above each record on mobile.

Reviewed the rendered education, awards, skills, training, additional projects and contact sections. Their existing headings, spacing and layouts were retained. The award entry and its existing preview image open the original local PDF in either language.

## Content and route verification

The read-only source was `backup/original-website` at `54331acbdd5a73aa5cb8a16218045a4ab9c8a93a`. It matches the redesign branch tip before these uncommitted changes. The inventory and migration report supplied the additional education, media and news reconciliation context.

- Both languages retain the original biography paragraphs, research titles, author credits, descriptions, development notes, affiliation and supervisor links. All five citation bodies matched the backup after whitespace normalization, including author order, venue, date, pages, status and DOI or proceedings link. ICRPSET 2026 retains its accepted-and-presented status.
- Compared every original work-list item and the work-entry link sets against the new records. Each locale now has six positions, three education entries, seven honors, twelve skill categories, four courses and three additional projects. Original training descriptions and award text were present. All five local CV PDFs opened. The local English CV corroborates the ongoing doctoral study, completed master's and Rajshahi bachelor's dates.
- Each home and archive contains fourteen news entries. All thirteen backup entries were matched per route. Both restored September 2026 acceptance texts matched the earlier `54331ac^` homepages.
- The Phase 4 baseline verified the four routes’ legacy fragments and original external destinations. Phase 4.1 intentionally replaced obsolete evidence/video destinations. Original research media, the CVs and Google verification HTML remain unchanged.
- The NAIST Interactive Media Design Laboratory now has separate Doctoral Researcher | PhD Student (October 2025–present) and Graduate Researcher | Master's Student (October 2023–September 2025) entries in both locales. The original Japanese doctoral and English master's descriptions were retained with their respective roles and used as translation sources for the other language. Compared each original responsibility list and its supervisor URLs with the corresponding final disclosure. The legacy `naist_img` fragment remains unique.

## Browser and accessibility results

The table records the Phase 4 baseline before the timeline split. The Phase 4.1 rerun below covers the affected routes.

| Test | Coverage and result |
| --- | --- |
| Chromium | Installed Chrome 158.0.8127.108. All 36 combinations passed at 320, 375, 390, 430, 768, 1024, 1440, 1920 and 3840px in EN/JA and light/dark. Four additional combinations passed at 844 × 390 landscape. |
| Firefox and WebKit | Playwright Firefox 153.0 and WebKit 26.5 on Windows. Each passed 12 combinations across 390px portrait, 844px landscape and 1440px desktop, both languages and both themes. |
| Interactions | All three engines passed compact-menu keyboard opening and Escape, all three publication filters, all then-existing experience disclosures, six study disclosures, image enlargement, actual-size viewing, focus return, citation-preserving language switching, archive navigation and theme persistence after reload. No horizontal overflow was observed when the experience details opened. No console errors or uncaught page exceptions were recorded on the tested portfolio routes. |
| Video | Both gait videos played and paused in all three engines. The matrix recorded zero GIF or MP4 requests before the explicit playback checks. |
| Keyboard and zoom | The skip link received the first Tab and Enter moved focus to main in both locales. Native Chrome page zoom at 200% produced a 632px CSS viewport from an initial 1264px viewport. Scroll width equaled viewport width on all four routes. |
| axe-core | Version 4.10.3, WCAG 2 A/AA and WCAG 2.1 A/AA tags. Zero automated violations in eight default page/theme runs and eight additional mobile runs with disclosures expanded or the figure dialog open. |

Mobile tests used browser viewports. WebKit on Windows does not establish iOS Safari or physical touch-device behavior. No manual screen-reader session was performed. Automated accessibility results do not establish full WCAG conformance.

## Performance and SEO

Cold Chrome DevTools Protocol measurements against the local preview, cache disabled, one run per row. Desktop used 1440 × 960. Mobile used 390 × 844, 4× CPU slowdown, 100ms latency, 200,000 bytes/s download and 100,000 bytes/s upload. Transfer totals include the document and resources observed through network idle. FCP and LCP are browser paint timings. These are lab observations, without a Lighthouse score or deployed field data.

| Page | Transfer | Requests | FCP | LCP | Load event | CLS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| EN desktop | 531 KiB | 10 | 0.468s | 0.468s | 0.168s | 0 |
| JA desktop | 523 KiB | 10 | 0.396s | 0.396s | 0.265s | 0 |
| EN mobile | 475 KiB | 9 | 1.176s | 1.176s | 2.573s | 0 |
| JA mobile | 467 KiB | 9 | 1.452s | 1.452s | 2.549s | 0 |

Three image-initiated requests on mobile and four on desktop were recorded before interaction. The pages use WebP previews, explicit image dimensions, below-fold lazy loading and user-initiated video. Original diagrams remain available at full resolution.

Checked page-specific titles and descriptions, self-canonical URLs, EN/JA/x-default alternates, Open Graph URL and image metadata, and parsed Person JSON-LD against the baseline. The sitemap contains all five public routes. Robots permits crawling and references the sitemap. The Google verification file and its token match the backup. Live Search Console ownership and indexing require account access and were not checked.

## Phase 4.1 verification and external links

Final certificate check: Chrome opened the linked ABC preview and the training certificate from each homepage in separate tabs with no opener. Both local resources returned HTTP 200 with the expected PDF/JPEG content types. PDFium rendered the single-page award, and the 1646 × 2331 training image decoded successfully. Verified all 11 local certificate anchors across both locales and both ARPoseTrainer video references per homepage.

- Rechecked the six experience records, both NAIST disclosures by keyboard, dates, language-specific text, local award certificate, both ARPoseTrainer links per homepage, 14 news items and horizontal reflow. Passed all 36 Chrome combinations. Firefox and WebKit also passed at 390px and 1440px in both languages and themes.
- The walking-motions paper page keeps its title, seven linked authors, affiliation markers, original teaser and abstract. Compared these elements to the backup. Its only resource button now opens the verified [CEUR proceedings paper](https://ceur-ws.org/Vol-3907/paper12.pdf) (HTTP 200). Removed the unused initialization and script/style imports for interpolation, carousels, sliders and icon fonts. The former script URL remains an inert compatibility file. There are no placeholder arXiv, Supplementary or Code controls.
- Cold page loads at `/walking-motions/` in Chrome, Firefox and WebKit decoded the figure with **zero failed local requests, console errors or JavaScript exceptions**. Chrome and Firefox requested five local resources each; WebKit requested four. No interpolation or icon-font requests occurred.
- **ARPoseTrainer:** both homepages now play the supplied [local MP4](../media/ARPoseTrainer_Demo.mp4). The original file is 1,674,289 bytes, 60.000 seconds, 1280 × 720 at 24 fps, with H.264 High (yuv420p) video and mono 24 kHz AAC-LC audio. Its existing encoding was retained.
- **Player verification:** Chromium, Firefox and WebKit passed all three cases: English desktop (1440px), Japanese mobile (390px) and English tablet (768px). HTTP request monitoring recorded zero demo MP4 requests before interaction, including after scrolling the poster into view. The current project card starts native playback from its visible demonstration action. Its figure opens the original image in the shared viewer. Pause, seeking to 30 seconds, entering/exiting fullscreen and viewport fit passed. The range-capable [English preview](http://127.0.0.1:8744/#project) and [Japanese preview](http://127.0.0.1:8744/ja/#project) served byte ranges with HTTP 206. The older port 8743 preview ignores range requests and is unsuitable for seek testing. Confirm range support on the published origin during the release smoke test.
- **ABC award:** every award evidence link in both portfolios opens the original [local PDF](../files/certificates/abc-2026-award.pdf). The original preview image remains in place and links to the PDF.
- **Mobile-game training certificate:** both training sections now open the original [local JPG](../files/certificates/mobile-game-training.jpg). No Drive sharing change is required.
- **Automated access limitations:** earlier requests to IEEE returned 202, researchmap returned 502, LinkedIn returned 999 and the University of Trento homepage returned 403. Those results leave interactive access unconfirmed. They do not establish that the underlying resources are missing.

## Final publication and project layout correction

**Publication root cause.** At a 1440px viewport in both languages, Chrome measured the C1 title at 80px and the other four titles at 1120px. J1, C2, C3 and C4 each had two direct grid children. C1 had a third: the zero-height legacy conference anchor preceded the year. Grid auto-placement put the anchor in column one, the year in column two and the citation in the 5rem first column of a new row. The inherited emergency word wrapping made the narrow column particularly visible.

Moved the legacy fragment ID onto C1’s year/ID element. Each paper now has exactly two direct children: metadata and a citation container. The existing flexible `minmax(0,1fr)` track and mobile stack are retained; titles use normal word wrapping. All five complete citation bodies matched the backup in each locale, including author order, venues, status and links.

**Additional projects.** ARPoseTrainer, Handwrite AI and Signature Authentication now use the same `.studies`, `.study`, figure plate, content panel and viewer as the six research projects. The two-column collection and its separate image/card styles were removed. Each project has a localized category, title, author, summary and disclosure. Original descriptions and development text were compared with the backup. ARPoseTrainer retains the source-code link and a visible local video action separate from figure enlargement. The other projects list only their available resources.

**Actual browser results.** Chrome passed all 36 combinations of EN/JA, light/dark and widths 320, 375, 390, 430, 768, 1024, 1440, 1920 and 3840px. In each combination, All showed five IDs, Journal showed J1, and Conference showed C1–C4. All 360 visible title placements matched the measured width and position of the citation track, or the full row beneath metadata on mobile. Across 108 project-card checks, images kept their aspect ratio, cards matched the 52/48 desktop or stacked layout, details toggled by keyboard, and enlargement opened the correct original, supported actual size and restored focus. No horizontal overflow or runtime exceptions were observed. The MP4 was never requested before activation in these Chrome tests; playback, pause and a seek to 30 seconds passed. Firefox and WebKit also passed the revised video action, pause, seek and fullscreen on EN desktop and JA mobile.

| Complete section | English desktop | English mobile | Japanese dark desktop | Japanese dark mobile |
| --- | --- | --- | --- | --- |
| Publications | [Desktop](screenshots/publications-en-desktop.png) | [Mobile](screenshots/publications-en-mobile.png) | [Desktop](screenshots/publications-ja-dark-desktop.png) | [Mobile](screenshots/publications-ja-dark-mobile.png) |
| Additional projects | [Desktop](screenshots/project-en-desktop.png) | [Mobile](screenshots/project-en-mobile.png) | [Desktop](screenshots/project-ja-dark-desktop.png) | [Mobile](screenshots/project-ja-dark-mobile.png) |

## Final changed files and release boundary

**Production candidate relative to the backup**

- `index.html`, `ja/index.html`, `news.html`, `ja/news.html`
- `css/main.css`, `js/portfolio.js`, `sitemap.xml`, `walking-motions/index.html`, `walking-motions/static/js/index.js`
- New original documents: `files/certificates/abc-2026-award.pdf` and `files/certificates/mobile-game-training.jpg`.
- Under `media/`: `mustafizur.webp`, `m.webp`, `AbcTeaserImage.webp`, `system_workflow.webp`, `AR Task Project.webp`, `SeriousGameImage.webp`, `1TeaserImage.webp`, `OverallArchitecture.webp`, `ARPoseTrainer.webp`, `HandwritingREcognition.webp`, `SignatureDetection.webp`, `MotionVideo1.webp`, `MotionVideo2.webp`, `MotionVideo1.mp4`, `MotionVideo2.mp4`, `ARPoseTrainer_Demo.mp4`.

**Review and repository files** include `docs/CONTENT_INVENTORY.md`, `docs/CONTENT_MIGRATION_REPORT.md`, `.gitignore`, this report, `docs/screenshots/experience.png` and `docs/screenshots/experience-ja-mobile.png`. Earlier planning documents, migration/testing reports, other screenshots and the prototype remain review material.

The earlier, pre-blog ZIP dry run verified the portfolio files and passed archive integrity checks. The public payload consists of the four HTML entry points, `robots.txt`, `sitemap.xml`, `google4093d438b8a309d1.html`, and the contents of `css/`, `js/`, `media/`, `image/`, `files/` and `walking-motions/`. The temporary ZIP was discarded. No QA dependencies or browser installations were added to the project.

The new ignore rules cover IDE files, local AI files, dependency caches and test output. Five IDE files are already tracked in the baseline, including the user's modified `.idea/workspace.xml`. Ignore rules cannot remove tracked files from a branch-based publication. Use the allowlisted public payload, and avoid staging the IDE modification or publishing the repository root wholesale.

## GitHub Pages publishing configuration

**Observed production source: Deploy from a branch, `main`, repository root (`/`).** GitHub runs its generated Pages build through Actions. There is no repository-authored deployment workflow or `docs/` source directory at the published commit. The built-in workflow's path was `dynamic/pages/pages-build-deployment`; its successful build checked out `main`, built with Jekyll, uploaded the artifact and deployed it. The public deployment API reported deployment `8461997648` on `main` at `54331acbdd5a73aa5cb8a16218045a4ab9c8a93a`. The live homepage matched that commit's root `index.html` after newline normalization. The anonymous Pages settings endpoint returned 404, so the conclusion is based on the successful workflow, deployment status, source tree and served content. No settings were changed. [Successful production run](https://github.com/mustafizur-r/mustafizur-r.github.io/actions/runs/48710924852) · [Deployment status](https://api.github.com/repos/mustafizur-r/mustafizur-r.github.io/deployments/8461997648/statuses)

## Release preparation and rollback

Run the blog builder and review the 87-entry production manifest for this release. Stage its paths and the explicit approved development files below on the redesign branch. Existing IDE changes and local screenshots are outside the staging list.

```powershell
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
if ((git branch --show-current) -ne 'redesign/academic-portfolio') { throw 'Unexpected branch' }
$sourceFiles = @('.gitignore','docs/BLOG_GUIDE.md','docs/BLOG_PUBLIC_FILES.txt','docs/PRODUCTION_FILES.txt','docs/FINAL_RELEASE_REPORT.md','scripts/build-blog.py','scripts/blog-requirements.txt','content/blog/example.md')
foreach ($slug in 'spatial-stylus-interaction','emerging-hci-research-directions') {
  $sourceFiles += "content/blog/$slug.md","media/blog/$slug.webp"
}
$public = @(Get-Content docs/PRODUCTION_FILES.txt)
git add -- $public $sourceFiles
git diff --cached --stat
git diff --cached --name-status
git commit -m "Complete academic portfolio redesign and launch blog"
git push origin HEAD:refs/heads/redesign/academic-portfolio
$candidate = git rev-parse HEAD
$live = '54331acbdd5a73aa5cb8a16218045a4ab9c8a93a'
function New-PublicTree([string]$revision, [string[]]$paths) {
  if ($env:GIT_INDEX_FILE) { throw 'A custom Git index is already active' }
  $tempIndex = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
  $marker = [IO.Path]::GetTempFileName()
  try {
    $env:GIT_INDEX_FILE = $tempIndex
    git read-tree --empty
    git restore --source=$revision --staged -- $paths
    $blob = git hash-object -w -- $marker
    git update-index --add --cacheinfo "100644,$blob,.nojekyll"
    $tree = git write-tree
    $actual = @(git ls-tree -r --name-only $tree)
    if (Compare-Object ($paths + '.nojekyll' | Sort-Object) ($actual | Sort-Object)) {
      throw 'Public tree differs from approved manifest'
    }
    return $tree
  } finally {
    Remove-Item Env:GIT_INDEX_FILE
    if (Test-Path -LiteralPath $tempIndex) { Remove-Item -LiteralPath $tempIndex }
    Remove-Item -LiteralPath $marker
  }
}
$tree = New-PublicTree $candidate $public
$release = git commit-tree $tree -p $live -m "Publish static portfolio from $candidate"
git update-ref refs/releases/portfolio-blog-20261211 $release
git diff --stat $live $release
```

After final approval and on the approved publication date, confirm remote main still equals the baseline, then fast-forward it using the prepared commit. Stop and reverify if main moved.

```powershell
git push origin refs/releases/portfolio-blog-20261211:refs/heads/main
```

For rollback after deployment, use the same New-PublicTree function above and the manifest in the source checkout. This restores the previous public site through a new fast-forward commit and keeps the backup branch intact.

```powershell
$release = git rev-parse refs/releases/portfolio-blog-20261211
$live = git rev-parse "${release}^"
git fetch origin main
if ((git rev-parse origin/main) -ne $release) { throw 'Production moved. Review rollback first.' }
$public = @(Get-Content docs/PRODUCTION_FILES.txt)
$previous = @(git ls-tree -r --name-only $live | Where-Object { $_ -in $public })
$rollbackTree = New-PublicTree $live $previous
$rollback = git commit-tree $rollbackTree -p $release -m "Restore public portfolio from $live"
git diff --stat $release $rollback
git push origin "${rollback}:refs/heads/main"
```
