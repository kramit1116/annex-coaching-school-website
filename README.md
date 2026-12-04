# Annex Coaching Online & Annex School, Maher

A single-page website for **Annex Coaching Online** and **Annex School, Maher**
(Bartara, Gaya), directed by **Chandan Moser**. It is for students and parents, most of
whom browse on phones: they can read about the coaching and the school, meet the
director, see the toppers section, and follow the two YouTube channels and the director's
Facebook profile.

The site is plain HTML and CSS in `site/`. It has no JavaScript, no framework, no build
step and no runtime dependencies, so the folder can be published as it is.

## What is in the repository

```
site/index.html                     the only page
site/css/styles.css                 all styles
site/assets/favicon.svg             browser tab icon
site/assets/img/                    placeholder photos
scripts/check_site.py               checks local links and #fragments
tests/                              Python standard-library tests
```

## Install

There is nothing to install to use the site. It runs in any current browser, and the
checks use only the Python 3 standard library. Confirm that Python 3 is available from the
repository root:

```sh
python3 --version
```

The command should print a Python 3 version such as `Python 3.11.2`. There is no package
manager, no `requirements.txt`, no `npm install` and no build step.

## Usage

Run every command from the repository root.

### Preview the site locally

```sh
python3 -m http.server -d site 8000
```

Then open <http://127.0.0.1:8000/> in a browser. Stop the server with `Ctrl+C`.

### Check the local references

```sh
python3 scripts/check_site.py site
```

`check_site.py` prints `OK: <N> references checked` and exits 0 when every local `href`,
`src` and `#fragment` in `site/index.html` resolves. It exits 1 and prints the broken
references when something is missing, and exits 2 when `site/index.html` is absent. It
checks local files only; it does not request the external social URLs.

### Run the tests

```sh
python3 -m unittest discover -s tests -t . -v
```

Run one criterion at a time by naming its module, for example:

```sh
python3 -m unittest tests.test_structure -v
```

The modules map to the contract criteria: `test_structure` (AC-1), `test_links` (AC-2),
`test_director` (AC-3), `test_toppers` (AC-4), `test_responsive_css` (AC-5),
`test_accessibility` (AC-6), `test_self_contained` (AC-7), `test_honesty` (AC-8),
`test_design_tokens` (AC-9) and `test_readme` (AC-10). Additional modules cover the HTML
helper and design-review fixes.

### Check the Python syntax

```sh
python3 -m py_compile scripts/check_site.py
```

### Deploy to Vercel

The site is already static. Deploy the contents of `site/`, not the repository root, so the
tests, scripts and notes are not published. From the repository root:

```sh
cd site && vercel deploy --prod
```

The first deploy may ask you to log in and to link the folder to a Vercel project. Follow
the prompts. For later releases, run `cd site && vercel deploy --prod` again from the
repository root. Vercel needs a login and network access, so deployment is not part of the
local checks.

If you prefer Vercel's Git integration, import this repository in the Vercel dashboard and
set the project's **Root Directory** to `site`. Leave the build command empty: there is
nothing to build. After that, each push to the connected branch deploys the site.

## Configuration

There are no environment variables, API keys or build settings to configure. The site is
configured by editing three kinds of file:

| What to change | Where |
|---|---|
| Words, links, sections and images | `site/index.html` |
| Colours, spacing and type | `site/css/styles.css` (tokens in `:root`) |
| Photos and icons | `site/assets/img/` and `site/assets/favicon.svg` |

The page has one `<h1>` and one section each for home, about, school, director, toppers and
channels. Keep the section ids and their order, the single `<h1>`, and the `#toppers`
section directly after `#director`.

The stylesheet uses only the agreed colours and font sizes. When editing it, keep to the
palette `#FBF7EE #FFFDF8 #1C1B17 #5A5648 #D9D1BE #1F4D3A #E0A526 #A3271F`, the font sizes
`0.875 / 1 / 1.125 / 1.375 / 1.75 / 2.25 / 3rem`, and at most two font-family stacks. Do
not add gradients, shadows, web fonts, CDNs, `@import`, `<script>` or `<iframe>`.

### Editing the words

The copy is plain English for parents and students. Please do not invent courses, fees,
results, phone numbers, years, addresses or testimonials. When a fact is not known yet,
leave it out and keep a `.placeholder-note` block that starts with "To be added", as the
about and school sections do now. Hindi text belongs in a `<span lang="hi">` element.

The visible page text must not contain phone-number-like digit runs, percentages, rupee
amounts or four-digit years. The tests in `tests/test_honesty.py` enforce this.

### Replace the placeholder photos

No real photos were supplied, so the page uses labelled SVG placeholders. They keep the
space and shape that the real photos will use, and they are not photos of people.

| What | Placeholder path | Recommended real path | Shape |
|---|---|---|---|
| Director | `site/assets/img/director-placeholder.svg` | `site/assets/img/director.jpg` | 4:5 portrait |
| Topper 1 | `site/assets/img/topper-placeholder.svg` | `site/assets/img/toppers/topper-1.jpg` | square |
| Topper 2 | `site/assets/img/topper-placeholder.svg` | `site/assets/img/toppers/topper-2.jpg` | square |
| Topper 3 | `site/assets/img/topper-placeholder.svg` | `site/assets/img/toppers/topper-3.jpg` | square |
| Topper 4 | `site/assets/img/topper-placeholder.svg` | `site/assets/img/toppers/topper-4.jpg` | square |

The four topper cards share one placeholder file. Save the real photos under the
recommended paths (create the `site/assets/img/toppers/` folder) and keep the 4:5 crop for
the director and a square crop for each topper. JPG or WebP both work.

Open `site/index.html` and update each image in place:

1. Change `src=` to the new file, for example
   `src="assets/img/director.jpg"` or `src="assets/img/toppers/topper-1.jpg"`. Paths are
   relative to `site/index.html`, so do not add `site/` inside the attribute.
2. Write a meaningful `alt=` that names the person and, for the director, the role.
3. Set the integer `width=` and `height=` to the real image dimensions. Keeping the same
   ratio avoids a layout jump.
4. Remove `data-placeholder="true"`. That attribute marks the image as a placeholder.

The director figure also has `<figcaption>Photo to be added</figcaption>`. Replace that
text with a real caption, or remove the `figcaption` element once the photo is in place.

For each topper card, also replace the `h3` text "Name to be added" with the student's
name and the paragraph "Class and result to be added" with the class and result. The
consent note below the list must stay on the page.

#### Consent is required

Publish a student's photo or result only with permission from the student **and** a parent
or guardian. Do not add a photo, name or result until that consent has been given. If
consent is withdrawn, remove the photo, name and result from the page and from the
repository.

The page currently says:

> Photos and results are published only with permission from the student and a parent or guardian.

Keep that consent requirement visible whenever the toppers section is updated.

### Add the Instagram link

No Instagram URL was supplied, so the page has no Instagram link. The place to add one is
marked by this comment inside the `ul.social-links` list in the `#channels` section of
`site/index.html`:

```html
<!-- ADD-INSTAGRAM: add the Instagram link here when the URL is available. -->
```

Replace the comment with an `li` that matches the existing social link items. Paste the
real Instagram profile URL and handle supplied by Annex in place of the two placeholders
below:

```html
<li class="social-link-item">
  <a href="PASTE-THE-ANNEX-INSTAGRAM-PROFILE-URL-HERE" target="_blank" rel="noopener noreferrer">
    <span class="social-links__label">Instagram</span>
    <span class="social-links__name">@REPLACE-WITH-ANNEX-HANDLE</span>
    <span class="social-links__note">Opens in a new tab</span>
  </a>
</li>
```

Keep `target="_blank"` and `rel="noopener noreferrer"` so the link opens safely in a new
tab. Do not add tracking parameters to the URL.

### Update the tests after content changes

The checks in `tests/test_director.py` and `tests/test_toppers.py` assert today's
placeholder state on purpose. After real photos are added, update their expected `src`,
`alt`, `data-placeholder` and caption or name values to match the new content, and keep the
checks in place. If an Instagram link is added, update the three-link expectations in
`tests/test_links.py` at the same time. Do not delete or skip a check to make the suite
pass; fix the page or update the expectation to the real content.

## Known limitations

The following assumptions were made at intake and are still true of this repository:

- A single-page static site in plain HTML, CSS and minimal JavaScript, with no backend,
  database, CMS or required build step. This build uses no JavaScript because none was
  needed.
- The page covers both Annex Coaching Online and Annex School, Maher, Bartara. The names
  and the director's name, Chandan Moser, are used as the user spelled them.
- The user-supplied links are the sources:
  `https://youtube.com/@annexcoachingonline-hx6xm`, `https://youtube.com/@eduannex` and
  `https://www.facebook.com/chandan.moser.2025`. The share-tracking `si` parameters are
  dropped.
- No Instagram URL was included in the idea, although Instagram was mentioned. The
  Instagram link is left out rather than guessed, and the site keeps one easy place to add
  it.
- Research is limited to what is publicly readable without logging in. Facts that cannot
  be verified (courses, classes, fees, results, phone number, founding year, achievements,
  testimonials) are not invented. They are omitted or shown as clearly marked "to be
  added" content.
- Real photos of Chandan Moser and the toppers were not supplied. The page uses clearly
  labelled placeholders in a finished-looking layout, with documented file paths so real
  photos can be dropped in. Photos are not scraped from social media, and no stock or
  AI-generated faces stand in for real people.
- Toppers' names, marks and ranks are placeholders until the owner supplies them.
  Publishing real student photos requires consent from the students or, for minors, their
  guardians.
- The page is written in English, with Hindi limited to optional short headings or
  taglines.
- The layout is mobile-first, responsive and accessible, and works without paid services
  or API keys. YouTube channels are linked rather than integrated through the YouTube Data
  API.
- Deployment targets the Vercel free tier using the user's existing CLI login if the
  deploying environment has it. If not, the delivery is a Vercel-ready folder with deploy
  instructions, and no live URL is claimed.
- This repository-level instruction file is outside the contract's scope_allow list. It
  adds project notes but no out-of-contract product feature (`CLAUDE.md`).

Other limits worth knowing:

- `scripts/check_site.py` verifies local `href`, `src` and `#fragment` references only. It
  does not confirm that the external YouTube or Facebook URLs are still reachable.
- The checks are structural and run on the real files. They do not replace a manual
  screen-reader, browser or small-screen audit before publishing.
- The placeholders and the "to be added" notes remain visible until the owner supplies the
  missing facts and photos. The page is ready to publish, but it is not complete content.
- Vercel deployment requires a Vercel login and network access, so it was not run as part
  of the local verification.
