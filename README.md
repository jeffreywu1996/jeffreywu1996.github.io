# jeffreywu1996.github.io

My blog: <https://jeffreywu1996.github.io>. Posts are Markdown files, built with [Hugo](https://gohugo.io) and hosted on GitHub Pages.

## Write a post

**In the browser or on a phone:** [start a new post](https://github.com/jeffreywu1996/jeffreywu1996.github.io/new/main?filename=content%2Fposts%2Fmy-post.md&value=---%0Atitle%3A%20%22My%20post%22%0Adate%3A%20YYYY-MM-DD%0Acategories%3A%20%5BMisc%5D%0A---%0A%0AWrite%20here.%0A). Change the file name, title and date, write, and commit.

**On a computer:**

```sh
make new title="My post"   # creates content/posts/my-post/index.md
make serve                 # preview at http://localhost:1313, updates as you type
```

Merging to `main` publishes the post within a few minutes, at `/posts/my-post/`. If a check fails, the live site stays as it was.

- **Pictures:** put the file in the post's folder and write `![What it shows](photo.jpg)`. Large ones are shrunk for you. The check stops photos that contain GPS coordinates, but only `make check` catches them before they reach this public repo.
- **Not ready yet?** Add `draft: true` under the title. Drafts show in `make serve` only, but anyone can read them in this repo.
- **Categories:** use `Code`, `Guides` or `Misc`, or make up a new one.

## Set up a computer

```sh
brew install hugo
git clone --single-branch https://github.com/jeffreywu1996/jeffreywu1996.github.io.git
```

`--single-branch` skips the old `master` branch, which makes the download about 9 MB instead of 112 MB.

## Change the site

| To change | Edit |
|---|---|
| Name, description, links, menu | `hugo.toml` |
| About page | `content/about.md` |
| Colours, fonts, spacing | `assets/css/main.css` |
| Page structure | `layouts/` |
| Hugo version | `.hugo-version` |

`make check` runs the same build and checks as GitHub.

## License

[MIT](LICENSE.md)
