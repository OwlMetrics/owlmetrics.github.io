# owlmetrics.github.io

Source for Fu Ouyang's academic website, built with [Quarto](https://quarto.org) and deployed to GitHub Pages by GitHub Actions on every push to `main`.

## Editing

| Page | File |
|---|---|
| Home | `index.qmd` |
| Research page layout | `research.qmd` |
| Publications | `papers/publications.yml` |
| Working papers | `papers/working-papers.yml` |
| Grants | `papers/grants.yml` |
| Paper entry template | `papers/paper.ejs` (grants: `papers/grant.ejs`) |
| Work in progress | bottom of `research.qmd` |
| Teaching page layout, earlier teaching list | `teaching.qmd` |
| Current / previous courses | `courses/current.yml`, `courses/previous.yml` |
| Resources | `resources/resources.yml` (entries with the same `group` are listed together) |
| Colors, fonts, layout | `styles.scss` |
| Navigation bar, footer, site metadata | `_quarto.yml` |

Edit a file on GitHub (pencil icon) or locally, commit to `main`, and the site rebuilds in about a minute.

To add a paper, copy an entry in `papers/publications.yml` or `papers/working-papers.yml` and edit the fields (`title`, `url`, `coauthors`, `journal` + `cite` or `status` + `status_journal`, `links`, `abstract`). Entries appear in the order listed. To add a grant, copy the entry in `papers/grants.yml` (`title`, `coauthors`, `scheme`, `scheme_full`, `funder`, `year`, `duration`, `status`, `links`, `summary`); change `status` from Awarded to Ongoing to Completed as the project progresses. Use plain text and Unicode (e.g. “ ” – L₁); HTML tags are not rendered in these fields.

Collapsible entries on the Teaching and Resources pages are `<details class="collapse-item">` blocks; copy an existing one to add a new entry. Leave a blank line after `<div class="collapse-body">` and before `</div>` so the Markdown inside is rendered.

## Site-wide extras

- `assets/og-card.png`: the image shown when the site is shared (LinkedIn, Slack, email). Regenerate it if your title changes.
- Structured data (schema.org Person) for search engines is in the front matter of `index.qmd`; update it with new profile links.
- The footer's "Last updated" date is written by `scripts/stamp-date.py` on every build.

## Local preview

```sh
quarto preview
```

Requires Quarto ≥ 1.4. Static files (PDFs, images) go in `assets/` and are linked as `assets/filename.pdf`.
