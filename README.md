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
| `/cv/` | Education and current role |

Navigation uses real links between separate HTML documents. No client-side router or external scripts are required.

## Editing

Edit the page's `index.html` to change text. Shared presentation is in `assets/style.css`.
Blog categories start empty: no sample posts are presented as published work.
To add an article, create a new directory under `blog/` containing `index.html`, then add a title/date/summary link to the blog index and appropriate category index.
Articles can contain Korean or English text, code blocks, figures, and links. Store figures under `assets/` and provide alternative text.
For saved reading material, include the original source link and your own summary or notes.
As the number of posts grows, these pages can be migrated to a Markdown-based static generator without changing the design or page addresses.

## Content still to review

- Complete CV dates and education/employment details.
- Earlier publications and PRISM paper/download links.
- First blog posts.

PRISM publication metadata was checked against https://nss.kaist.ac.kr/publications/ on 2026-11-16.
