# federicosiano.com

Source of Federico Siano's personal academic website, built with [Jekyll](https://jekyllrb.com/) and the
[al-folio](https://github.com/alshedivat/al-folio) starter (v1.x).

## How the site is published

Every push to the `main` branch runs the **Deploy site** workflow (`.github/workflows/deploy.yml`), which builds the
site and publishes the result to the `gh-pages` branch. GitHub Pages serves that branch. Do not edit `gh-pages` by hand.

Before publishing, the workflow runs `.github/scripts/prune_site.py`, which deletes from the built site the theme files
that no page uses (the scripts of features that are switched off, and the blog feed while there are no posts). If a page
ever misses a file after a theme update, the notes at the top of that script explain how to keep it.

## Where things live

| What                                 | File                                   |
| ------------------------------------ | -------------------------------------- |
| Site-wide settings                   | `_config.yml`                          |
| Home page (bio, photo)               | `_pages/about.md`                      |
| Research page                        | `_pages/research.md`                   |
| Papers shown on the research page    | `_bibliography/papers.bib`             |
| Talks and conferences, year by year  | `_data/talks.yml` (laid out by `_pages/talks.md`) |
| Teaching, service                    | `_pages/teaching.md`, `_pages/service.md` |
| Email, Google Scholar and SSRN links | `_data/socials.yml`                    |
| Profile photo and site icon          | `assets/img/prof_pic.jpg`, `assets/img/favicon.png` |
| Colours and other site-specific styles | `_sass/_site.scss`                   |

To add a paper, add an entry to `_bibliography/papers.bib`; the comments at the top of that file list the optional
fields (abstract, DOI, PDF, code) that add buttons to an entry.

To highlight words in a page with the site's blue, wrap them in `<span class="accent">…</span>`.

## Credits

The theme is [al-folio](https://github.com/alshedivat/al-folio) by Maruan Al-Shedivat and contributors, released under
the MIT License (see `LICENSE`). Profile photo © 2018 Dan Watkins.
