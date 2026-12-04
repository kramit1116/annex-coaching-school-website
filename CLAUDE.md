# CLAUDE.md: Annex Coaching & Annex School, Maher website

This is a single-page static site for Annex Coaching Online and Annex School, Maher (Bartara, Gaya),
directed by Chandan Moser. The contract is in GOAL.md, and the visual rules are in DESIGN.md. Both
files are frozen, so do not edit them. Read them before changing anything.

## Stack
- Plain HTML + CSS in `site/`. There is **no JavaScript**, no framework, no package manager and no
  build step.
- Tests and scripts use only the **Python 3 standard library**, so nothing needs installing.

## Commands (run from repo root)
- Setup: `python3 --version`
- All tests: `python3 -m unittest discover -s tests -t . -v`
- One criterion: `python3 -m unittest tests.test_structure -v` (the module names are listed below)
- Reference check: `python3 scripts/check_site.py site`. It exits 0 when OK, 1 for broken refs,
  and 2 when index.html is missing.
- Lint: `python3 -m py_compile scripts/check_site.py`
- Local preview: `python3 -m http.server -d site 8000`, then open http://127.0.0.1:8000/
- Deploy (owner machine, needs Vercel login): `cd site && vercel deploy --prod`

## Layout
```
site/index.html                       the only page
site/css/styles.css                   all styles (tokens in :root)
site/assets/favicon.svg
site/assets/img/director-placeholder.svg   400x500
site/assets/img/topper-placeholder.svg     400x400
scripts/check_site.py                 local href/src + #fragment checker
tests/sitehtml.py                     stdlib HTML tree helper used by all tests
tests/test_*.py                       one module per AC (see TEST_PLAN.md)
README.md                             owner-facing edit + deploy guide
```

## Hard rules
- Section ids and their order inside `<main id="main">` are fixed by the contract:
  home, about, school, director, toppers, channels. `#toppers` must come right after `#director`.
- The only external URLs allowed are these three, and each must have `target="_blank"` and
  `rel="noopener noreferrer"`:
  `https://youtube.com/@annexcoachingonline-hx6xm`, `https://youtube.com/@eduannex`,
  `https://www.facebook.com/chandan.moser.2025`. Never add `si=` parameters or an Instagram URL.
  Keep the `ADD-INSTAGRAM` HTML comment inside `ul.social-links`.
- **Never invent facts.** Do not add courses, fees, results, phone numbers, years, addresses,
  testimonials or student names. Unknown content shows as a `.placeholder-note` with the words
  "To be added". Visible text must not contain 7+ digit runs, `%`, `₹`, or years from 1900 to 2099.
- No real, stock, scraped or AI-generated photos of people. The placeholders are palette-only
  SVGs, with no faces.
- No `<script>`, `<iframe>`, inline `style=""`, web fonts, CDNs or `@import`.
- CSS rules:
  - Colours: use only these hex values: `#FBF7EE #FFFDF8 #1C1B17 #5A5648 #D9D1BE #1F4D3A #E0A526 #A3271F`.
  - Font sizes: use only `0.875 / 1 / 1.125 / 1.375 / 1.75 / 2.25 / 3rem`.
  - Font-family stacks: at most two.
  - Forbidden: `gradient`, `box-shadow`, `text-shadow` and `backdrop-filter`.
  - Border radius: 4px or less.
  - Media queries: `min-width` only, at 600px and 960px.
  - Fixed widths: none above 360px.
- Every `<img>` needs a meaningful `alt` and integer `width`/`height`. Keep a single `<h1>` and
  never skip heading levels. Hindi text goes in `<span lang="hi">`.

## Conventions
- Commits use Conventional Commits, for example `feat(site): ...` or `test(site): ...`, with a
  `Refs: AC-n` footer.
- Copy comes from DESIGN.md §6. Keep it plain English for parents and students.
- Tests must read the real files and run the real script. Do not mock, skip, or weaken an assertion
  to make a test pass. Fix the site instead.
- When the owner later swaps in real photos, follow the README steps for the new `src`, `alt` and
  `data-placeholder`. The placeholder tests in `tests/test_director.py` and `tests/test_toppers.py`
  describe the placeholder state on purpose, and the README explains how they change.

## Built by Forge

- Commits follow Conventional Commits 1.0.0; the commit-msg hook enforces it.
- The contract lives outside this repo and is frozen; work within it.
- Never skip, delete or weaken tests to make a check pass.

