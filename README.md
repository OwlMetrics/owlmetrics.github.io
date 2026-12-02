# owlmetrics.github.io

Source for Fu Ouyang's academic website, built with [Quarto](https://quarto.org) and deployed to GitHub Pages by GitHub Actions on every push to `main`.

## Editing

| Page | File |
|---|---|
| Home | `index.qmd` |
| Research | `research.qmd` |
| Teaching | `teaching.qmd` |
| Resources | `resources.qmd` |
| Colors, fonts, layout | `styles.scss` |
| Navigation bar, footer, site metadata | `_quarto.yml` |

Edit a file on GitHub (pencil icon) or locally, commit to `main`, and the site rebuilds in about a minute.

Collapsible entries (publication abstracts, course details) are `<details class="collapse-item">` blocks; copy an existing one to add a new entry. Leave a blank line after `<div class="collapse-body">` and before `</div>` so the Markdown inside is rendered.

## Local preview

```sh
quarto preview
```

Requires Quarto ≥ 1.4. Static files (PDFs, images) go in `assets/` and are linked as `assets/filename.pdf`.
