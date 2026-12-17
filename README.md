# ahmadsardar.com — Research & Engineering Notebook

Static research monograph and engineering lab notebook built with [Zola](https://www.getzola.org/) (`0.22.1`), outputting directly to `docs/`.

## Publishing a Note & Attachments

1. Drop any downloadable artifacts (PDFs, `.ipynb` notebooks, `.py` verification scripts, figures) into `static/attachments/`.
2. Add a Markdown file inside the appropriate topic folder under `content/math/` with clean frontmatter:

```toml
+++
title = "Entry Title"
date = 2026-12-14
weight = 1

[extra]
pillar = "math"          # "math" | "ml" | "systems"
track = "Real Analysis"
status = "Verified"      # "Verified" | "Working Note" | "Archive"
summary = "1–2 sentence core mathematical claim, derivation result, or takeaway."
attachments = [
  { label = "Derivation Companion (PDF)", file = "/attachments/note.pdf", type = "PDF" },
  { label = "Verification Script", file = "/attachments/verify.py", type = "SCRIPT" }
]
related = [
  "math/analysis/real-number-system.md"
]
+++
```

3. Preview or build locally:

```sh
zola serve
zola build
```
