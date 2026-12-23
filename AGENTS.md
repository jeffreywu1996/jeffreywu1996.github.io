# jeffreywu1996.github.io

Jeffrey's public blog: Hugo, with its own templates (no theme, no npm, no JavaScript), on GitHub Pages. How to write a post and where things are: `README.md`.

## Rules
- Everything here is public, including issues, PRs and drafts: no private details, and no names of private repos, hosts or addresses.
- Addresses in `.github/site-checks/urls.txt` must keep working. Posts from before 2026 set `url:` for this; new posts don't need it.
- Don't change the text of posts unless asked.
- Older posts contain raw HTML such as `<div class="message">`; styles must cover it.
- Colours follow the visitor's device (light or dark). Text needs readable contrast in both.

## Writing a post
When asked to turn notes into a post:
- **One new folder, nothing else.** Run `make new title="..."` and write in the file it creates. Don't touch the design, settings or other posts.
- **Only what the notes say.** Never invent results, numbers, steps, quotes or opinions. If something is missing, write around it and ask about it in the PR.
- **Sound like Jeffrey.** The 2017 and 2018 posts show how: first person, casual, short paragraphs. Start with what he wanted or what broke, then what he tried and what worked. Keep his own phrases from the notes. No sales talk, emoji, "in conclusion", or lists of bold labels.
- **Length follows the notes.** A few short paragraphs is a fine post.
- **Front matter:** a plain title that says what the post is about, one of the categories `Code`, `Guides` or `Misc`, and a one-sentence `description` for link previews.
- **Leave private things out**, even if the notes have them: names of family and friends, employer, email addresses, home network addresses, host and domain names, private repos, account numbers, personal finances (the price of something he bought is fine), and when nobody is home. Write "my NAS", not its name. In commands, use made-up values.
- **Pictures:** only files that are in the notes or the repo. Don't link to a picture that isn't there.

Finish with `make check`.

## Test
`make check` builds the site and checks it. CI runs the same, and on PRs also attaches phone and desktop screenshots in light and dark. It fails if a page scrolls sideways.

## Deploy
Merging to `main` publishes the site through `.github/workflows/site.yml`. To undo, revert the merge commit. The Pages source must be "GitHub Actions": check with `gh api repos/jeffreywu1996/jeffreywu1996.github.io/pages --jq .build_type` (`workflow`).

## Gotchas
- `make check` treats Hugo warnings as failures, so a Hugo upgrade shows deprecated settings right away.
- Hugo skips posts dated in the future without saying so. `check_site.py` catches it by counting posts.
- Feed entry ids have no trailing slash, matching the old Jekyll site. Changing them makes every old post show up as new in feed readers.
- Builder posts the `screenshots` artifact from each PR to its chat thread, so keep that name.
- CI uses the version in `.hugo-version`; `brew` installs the latest.
