# Ziho Shin — Personal Website

Compact Academic design with separate HTML pages and a personal research blog.

## Current access

This repository is private. GitHub Pages is disabled and there is no deployment workflow.
Files have been uploaded for private review; this is not a published website.
Private repository access is available to the owner and any explicitly authorized collaborators or integrations.

Publishing a personal-account GitHub Pages website would make the website publicly accessible, even if its source repository remains private. Do not enable Pages or change repository visibility without the owner's explicit approval.

## Preview privately on your computer

Download this repository using **Code → Download ZIP**, then extract it. Open a terminal in the extracted folder and run:

```bash
python -m http.server 8000 --bind 127.0.0.1
```

On Windows, `py -m http.server 8000 --bind 127.0.0.1` also works when the Python launcher is installed.
Visit **http://127.0.0.1:8000/** in your browser. Stop with Ctrl+C.
The server binds only to the local computer, not your network interfaces. Use this local server rather than opening HTML directly, so separate page routes and styles work correctly.

## Pages

| Address | Content |
| --- | --- |
| `/` | Introduction, news, selected publication |
| `/research/` | Research interests and PRISM |
| `/publications/` | Publication list |
| `/blog/` | Blog index |
| `/blog/digital-design/` | Digital design, RTL, FPGA, verification |
| `/blog/paper-reviews/` | Paper summaries and reviews |
| `/blog/research-ideas/` | Research interests and early ideas |
| `/blog/reading-list/` | Source links and personal annotations |
| `/cv/` | Existing draft retained; navigation disabled during content review |

Navigation uses real links between separate HTML documents. No client-side router or external scripts are required.

## Editing

Edit the page's `index.html` to change text. Shared presentation is in `assets/style.css`.
Blog lists include four clearly labeled TBD placeholders. They are not authored or published research posts and have no publication dates.
To add an article, create its body under `content/posts/`, add metadata to `content/blog.json`, and run `python scripts/build_blog.py`. The generator updates all category lists and creates a separate HTML article page.
Articles can contain Korean or English text, code blocks, figures, and links. Store figures under `assets/` and provide alternative text.
For saved reading material, include the original source link and your own summary or notes.
As the number of posts grows, these pages can be migrated to a Markdown-based static generator without changing the design or page addresses.

## Content still to review

- Complete CV dates and education/employment details.
- PRISM paper/download links.
- First blog posts.
- IEICE journal quartile reference year/category, if a quartile is to be displayed.

PRISM publication metadata was checked against https://nss.kaist.ac.kr/publications/ on 2026-11-16.

## Content review — 2026-11-16

- CV navigation is disabled throughout the website.
- Home links are Google Scholar and LinkedIn. The lab link is on “NSS Lab ↗”.
- Research uses “RISC-V–based Accelerator Architectures”, with PRISM beneath it; instruction-level details are removed.
- Publications include exactly HPCA 2027, IEEE Access 2022, and IEICE Electronics Express 2017, with separate Type and Tier / Index columns.
- HPCA “Top-Tier” is an editorial field classification; journal indexing and JCR quartiles use separate labels.
- IEEE Access uses SCIE-Q2, with JCR-JIF 2022 shown explicitly. IEICE is labeled SCIE without assigning an unverified publication-year quartile.

Bibliography references:
- https://nss.kaist.ac.kr/publications/
- https://doi.org/10.1109/ACCESS.2022.3220660
- https://www.jstage.jst.go.jp/article/elex/14/8/14_14.20170162/_article/-char/en
- https://www.iit.comillas.edu/publicacion/info_revista/en/457/IEEE_Access
- https://uefiscdi.gov.ro/resource-861733-JCR.iunie.2024.pdf

### Follow-up content refinement

- Shortened Home research introduction to include high-performance architecture, microarchitecture, reconfigurable-hardware accelerators, RISC-V, and SmartNICs.
- Added the 2022 IEEE Access paper to Earlier research.
- Removed visible publication table headers and reduced the two metadata column widths.
- Verified Home link attributes and exact user-supplied Google Scholar and LinkedIn URLs. NSS Lab resolves to the lab homepage; LinkedIn identity matches Ziho Shin in indexed search. Google Scholar blocks automated profile retrieval, so profile content could not be independently verified.

## Blog board

Each Blog category shows a title list. Clicking a title opens an independent article page. Each article links back to All posts and to its category list.

- Real posts use `/blog/posts/<slug>/`.
- Layout examples use `/blog/examples/<slug>/`, have the title `TBD`, and display no invented publication date or author attribution.
- Remove the sample entries from `content/blog.json` and rebuild when real content is ready. Remove the corresponding `blog/examples/` folders before public deployment.
- The generator is Python 3.9+ standard-library-only. No runtime server, client router, or external scripts are needed for the built website.

A real post entry has `slug`, `title`, `category`, `date` (YYYY-MM-DD), `sample` (false), and `body` (for example, `content/posts/my-first-post.html`). Category must be one of `digital-design`, `paper-reviews`, `research-ideas`, or `reading-list`.
Real posts are ordered newest first; layout examples follow. The article body is trusted, owner-authored HTML, suitable for headings, paragraphs, code, images and links. This is a read-only personal blog, not a public posting form.

### Blog placeholder refinement

Blog lists have no visible Title/Category/Date header row. All four placeholder post titles and bodies are exactly TBD; category labels, dates, routes, and return navigation are retained.
