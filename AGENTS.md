# jeffreywu1996.github.io

Jeffrey's public blog: Hugo, with its own templates (no theme, no npm, no JavaScript), on GitHub Pages. How to write a post and where things are: `README.md`.

## Rules
- **This repo is public.** So are its issues, PRs and drafts. Keep private details out.
- **Never break an address.** `scripts/old-urls.txt` lists the ones that must keep working. Posts from before 2026 set `url:` for this; new posts don't need it.
- **Don't reword Jeffrey's posts** unless asked.

## Deploy
Merging to `main` publishes the site through `.github/workflows/site.yml`. To undo, revert the merge commit. The Pages source must be "GitHub Actions": check with `gh api repos/jeffreywu1996/jeffreywu1996.github.io/pages --jq .build_type` (`workflow`).

## Gotchas
- `make check` treats Hugo warnings as failures, so a Hugo upgrade shows deprecated settings right away.
- Hugo skips posts dated in the future without saying so. `check_site.py` catches it by counting posts.
- Feed entry ids have no trailing slash, matching the old Jekyll site. Changing them makes every old post show up as new in feed readers.
- CI uses the version in `.hugo-version`; `brew` installs the latest.
