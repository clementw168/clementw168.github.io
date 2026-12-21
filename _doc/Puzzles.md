# Puzzles

Each puzzle is one markdown file in `_puzzles/`. The file name becomes the URL:
`_puzzles/tigers-and-sheep.md` → `/puzzles/tigers-and-sheep/`.
The list page `puzzles.html` picks it up automatically, with filters for time, "no paper" and tags.

## Template

```markdown
---
title: "Short title"
description: "One-line teaser shown on the card. Don't give the answer away."
date: 2026-12-18     # sets the order: newest first on the list, previous/next on the pages
time: 15             # 5, 15 or 60 (minutes); other values won't match a filter
no_paper: true       # leave out if you need pen and paper
tags: [Light brain teaser]
source: "Heard on the Street"   # optional
---

Problem statement. Math works: $E[X] = \sum_i x_i p_i$, or $$ ... $$ on its own line.

<!-- hint -->

Optional. Delete this marker and section if there is no hint.
Repeat the marker for more hints: they show up as "Hint 1", "Hint 2", ...

<!-- solution -->

The solution.

<!-- thoughts -->

Optional. Why I like it, variations, related problems.

<!-- follow-up -->

Optional. A follow-up question, shown openly after the thoughts.

<!-- follow-up-solution -->

Its answer, hidden until clicked.
```

The markers (`<!-- hint -->`, `<!-- solution -->`, `<!-- thoughts -->`, `<!-- follow-up -->`, `<!-- follow-up-solution -->`)
must be written exactly like this, each alone on its own line and in this order.
Hints, solution, thoughts and the follow-up solution are hidden until the reader clicks.

Tips:
- Tags describe the kind of puzzle (e.g. "Light brain teaser"; tags are case-sensitive), never the method: a tag like "induction" gives the answer away.
  Reuse existing tags where you can, so filters stay useful.
- The search bar on `/puzzles/` only looks at title, description, source, tags and problem statement, never at hints or solutions.
- Figures: put an SVG in `_includes/puzzles/` and write `{% include puzzles/my-figure.svg %}` alone on its own line.
  Wrap it in `<figure class="pz-fig">...</figure>`; use `var(--text-secondary)` etc. in `style=` so it follows the light/dark theme.
- When a puzzle comes from a book, write it in your own words and credit it in `source`.
