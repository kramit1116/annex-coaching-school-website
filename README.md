# Annex Coaching Online & Annex School, Maher

A single-page website for **Annex Coaching Online** and **Annex School, Maher**
(Bartara, Gaya), directed by **Chandan Moser**. Students and parents can read about the
coaching and the school, meet the director, see the toppers section, and follow the two
YouTube channels and the director's Facebook profile.

The site is plain HTML and CSS in `site/`. There is no JavaScript, no framework, no build
step and nothing to install, so the folder can be published as it is.

## What is in the repository

```
site/index.html                     the only page
site/css/styles.css                 all styles
site/assets/favicon.svg             browser tab icon
site/assets/img/                    placeholder photos
scripts/check_site.py               checks local links and #fragments
tests/                              Python standard-library tests
```

## Preview the site locally

From the repository root, run:

```sh
python3 -m http.server -d site 8000
```

Then open <http://127.0.0.1:8000/> in a browser. Stop the server with `Ctrl+C`.

## Run the checks

The checks use only the Python 3 standard library. From the repository root:

```sh
python3 --version
python3 -m unittest discover -s tests -t . -v
python3 scripts/check_site.py site
python3 -m py_compile scripts/check_site.py
```

`check_site.py` prints `OK: <N> references checked` and exits 0 when every local `href`,
`src` and `#fragment` in `site/index.html` resolves. It exits 1 and prints the broken
references when something is missing, and exits 2 when `site/index.html` is absent.

## Deploy to Vercel

The site is already static. Deploy the contents of `site/`, not the repository root, so the
tests, scripts and notes are not published. From the repository root:

```sh
cd site && vercel deploy --prod
```

The first deploy may ask you to log in and to link the folder to a Vercel project. Follow
the prompts. For later releases, run `cd site && vercel deploy --prod` again from the
repository root.

If you prefer Vercel's Git integration, import this repository in the Vercel dashboard and
set the project's **Root Directory** to `site`. Leave the build command empty: there is
nothing to build. After that, each push to the connected branch deploys the site.

## Replace the placeholder photos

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

### Consent is required

Publish a student's photo or result only with permission from the student **and** a parent
or guardian. Do not add a photo, name or result until that consent has been given. If
consent is withdrawn, remove the photo, name and result from the page and from the
repository.

The page currently says:

> Photos and results are published only with permission from the student and a parent or guardian.

Keep that consent requirement visible whenever the toppers section is updated.

## Add the Instagram link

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

## Tests after the content changes

The checks in `tests/test_director.py` and `tests/test_toppers.py` assert today's
placeholder state on purpose. After real photos are added, update their expected `src`,
`alt`, `data-placeholder` and caption or name values to match the new content, and keep the
checks in place. If an Instagram link is added, update the three-link expectations in
`tests/test_links.py` at the same time. Do not delete or skip a check to make the suite
pass; fix the page or update the expectation to the real content.

## Editing the words

The copy is plain English for parents and students. Please do not invent courses, fees,
results, phone numbers, years, addresses or testimonials. When a fact is not known yet,
leave it out and keep a `.placeholder-note` block that starts with "To be added", as the
about and school sections do now. Hindi text belongs in a `<span lang="hi">` element.

The page has one `<h1>` and one section each for home, about, school, director, toppers and
channels. Keep the section ids and their order, the single `<h1>`, and the `#toppers`
section directly after `#director`. Run the checks above after every edit; the tests read
the real files and the real `scripts/check_site.py`.
