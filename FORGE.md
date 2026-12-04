# Provenance

This project was built unattended by Forge 0.2.1 on 2026-12-04, from a one-line idea, with Claude Code doing the research, design, code and fixes.

Forge itself (plain code, no AI) ran every check below from a fresh clone in a sandbox and kept the output. Hidden acceptance tests were written from the contract alone by a session that never saw the code, and an independent read-only audit looked for faked tests and logic. The checks below are from the last verification before this documentation pass; it was verified again afterwards.

## Contract

A responsive single-page static site for Annex Coaching Online and Annex School, Maher (Bartara, Gaya), with director, toppers and channel links, ready for Vercel.

- **AC-1** site/index.html is a complete HTML document (lang=en, charset, viewport, description, exact title, one stylesheet) whose header nav and main sections appear with the exact ids, order, single h1 and section headings given in the interface
- **AC-2** The page links to exactly the two YouTube URLs and the Facebook URL from the brief (no si= parameter, no Instagram URL), each opening in a new tab with rel noopener noreferrer and the specified link text, with the #channels list in the specified order and an ADD-INSTAGRAM comment marking where Instagram goes
- **AC-3** The #director section presents Chandan Moser as Director with a figure using the labelled placeholder photo (data-placeholder, sized, alt naming Chandan Moser and placeholder, caption 'Photo to be added') and the Facebook link
- **AC-4** The #toppers section immediately follows #director and holds exactly 4 placeholder topper cards (labelled placeholder image, 'Name to be added', 'Class and result to be added') plus a consent note naming permission from a parent or guardian
- **AC-5** The stylesheet is mobile-first: images are fluid (max-width 100%), layout media queries use only min-width at 600px and 960px, no fixed width over 360px is declared, and long words wrap so nothing scrolls sideways at 360px
- **AC-6** Accessibility basics hold: skip link first in body targets #main, nav has aria-label, every img has alt plus numeric width and height, heading levels never skip, every link has non-empty accessible text, Hindi text is marked lang=hi, and a visible :focus-visible style exists
- **AC-7** The site is self-contained: no script, iframe or inline style, no external stylesheet/font/image, every local reference and #fragment resolves (check_site.py exits 0, and exits 1 on a broken fixture), SVG assets have no external or raster content, and index.html plus styles.css total under 80,000 bytes
- **AC-8** No unverified facts are invented: visible page text contains no phone-number-like digit runs, no percentages, no rupee amounts, no four-digit years, no tel: or mailto: links, and no lorem ipsum, while naming Bartara, Gaya, Maher and Chandan Moser
- **AC-9** The CSS follows DESIGN.md: only palette colours #FBF7EE #FFFDF8 #1C1B17 #5A5648 #D9D1BE #1F4D3A #E0A526 #A3271F (also in SVGs), font sizes only from the scale 0.875/1/1.125/1.375/1.75/2.25/3rem, at most two font-family stacks, and no gradients, box-shadow, backdrop-filter or text-shadow
- **AC-10** README.md documents deploying site/ to Vercel with the vercel deploy --prod command, replacing each placeholder photo path, the consent requirement, and where to add the Instagram link

## Last verification (round 12)

| tier | check | result | summary |
|---|---|---|---|
| T0 | setup | pass | setup: ok (0s) |
| T0 | lint | pass | lint: ok (0s) |
| T0 | secrets | pass | secret scan: clean |
| T0 | frozen | pass | frozen contract unchanged |
| T0 | hook | pass | commit-msg hook intact |
| T0 | canary | pass | no holdout leakage |
| T0 | test-shrink | pass | tests: 102, skipped: 0 |
| T0 | scope | pass | changes inside the scope fence |
| T1 | tests | pass | test suite: ok (0s) |
| T2 | AC-1 | pass | AC-1 site/index.html is a complete HTML document (lang=en, charse: ok (0s) |
| T2 | AC-2 | pass | AC-2 The page links to exactly the two YouTube URLs and the Faceb: ok (0s) |
| T2 | AC-3 | pass | AC-3 The #director section presents Chandan Moser as Director wit: ok (0s) |
| T2 | AC-4 | pass | AC-4 The #toppers section immediately follows #director and holds: ok (0s) |
| T2 | AC-5 | pass | AC-5 The stylesheet is mobile-first: images are fluid (max-width : ok (0s) |
| T2 | AC-6 | pass | AC-6 Accessibility basics hold: skip link first in body targets #: ok (0s) |
| T2 | AC-7 | pass | AC-7 The site is self-contained: no script, iframe or inline styl: ok (0s) |
| T2 | AC-8 | pass | AC-8 No unverified facts are invented: visible page text contains: ok (0s) |
| T2 | AC-9 | pass | AC-9 The CSS follows DESIGN.md: only palette colours #FBF7EE #FFF: ok (0s) |
| T2 | AC-10 | pass | AC-10 README.md documents deploying site/ to Vercel with the verce: ok (0s) |
| T3 | holdout | pass | hidden tests: 18 passed, 1 set aside (not in the contract) |
| T4 | setup | pass | clean-room setup: ok (0s) |
| T4 | quickstart-1 | pass | quickstart: python3 scripts/check_site.py site: ok (0s) |
| TD | ui-checks | pass | automated UI checks: clean |
| TD | review | pass | design review passed (hierarchy 8, typography 8, spacing_alignment 8, color 9, consistency 8, polish 7, distinctiveness 8, responsiveness 7) |
| T6 | ci-main | pass | GitHub Actions: 1 workflow run(s) green on main |
| T5 | audit | pass | audit: no blockers (1 note(s) go to Known limitations) |
| T0 | setup#2 | pass | setup: ok (0s) |
| T2 | AC-1#2 | pass | AC-1 site/index.html is a complete HTML document (lang=en, charse: ok (0s) |
| T2 | AC-2#2 | pass | AC-2 The page links to exactly the two YouTube URLs and the Faceb: ok (0s) |
| T2 | AC-3#2 | pass | AC-3 The #director section presents Chandan Moser as Director wit: ok (0s) |
| T2 | AC-4#2 | pass | AC-4 The #toppers section immediately follows #director and holds: ok (0s) |
| T2 | AC-5#2 | pass | AC-5 The stylesheet is mobile-first: images are fluid (max-width : ok (0s) |
| T2 | AC-6#2 | pass | AC-6 Accessibility basics hold: skip link first in body targets #: ok (0s) |
| T2 | AC-7#2 | pass | AC-7 The site is self-contained: no script, iframe or inline styl: ok (0s) |
| T2 | AC-8#2 | pass | AC-8 No unverified facts are invented: visible page text contains: ok (0s) |
| T2 | AC-9#2 | pass | AC-9 The CSS follows DESIGN.md: only palette colours #FBF7EE #FFF: ok (0s) |
| T2 | AC-10#2 | pass | AC-10 README.md documents deploying site/ to Vercel with the verce: ok (0s) |
| T3 | holdout#2 | pass | hidden tests: 18 passed, 1 set aside (not in the contract) |
| T4 | setup#2 | pass | clean-room setup: ok (0s) |
| T4 | quickstart-1#2 | pass | quickstart: python3 scripts/check_site.py site: ok (0s) |
