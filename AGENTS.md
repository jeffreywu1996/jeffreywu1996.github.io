# jeffreywu1996.github.io

Jeffrey's public blog, built with Jekyll. GitHub Pages publishes `main` as soon as something is merged.

## Rules
- Everything here is public: no private details, and no names of private repos, hosts or addresses.
- Addresses in `.github/site-checks/urls.txt` must keep working. Don't change the text or file names of posts unless asked.
- Only plugins that GitHub Pages supports. There is no `Gemfile` and no custom build.
- Older posts contain raw HTML such as `<div class="message">`; styles must cover it.
- Themes follow the visitor's device (light or dark). Text needs readable contrast in both.

## Test
```bash
jekyll build -d _site && python3 .github/site-checks/check_site.py _site
```
CI builds with GitHub's own Pages builder, runs the same check, and attaches phone and desktop screenshots in light and dark
(`.github/site-checks/screenshots.py`). It fails if a page scrolls sideways. Add new posts to `urls.txt`.

## Layout
- `_posts/`: posts; the address is `/<category>/<yyyy>/<mm>/<dd>/<slug>/`
- `_layouts/`, `_includes/`, `public/css/`: theme
- `index.html`: home page and its later pages (`/page2/`), 5 posts each
- `about.md`, `categories.md`, `privacy-policy.md`, `404.html`, `atom.xml`
