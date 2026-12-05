# portfolio

Personal portfolio website of Fowzan Khan, Head of Commercial, Media & Entertainment.

A single static page (`index.html`), built with the tasteskill 2.5.1 frontend skill. The kit's CSS and scripts live in `assets/` (only the files the page loads), the three official promo stills in `assets/img/`. Fonts load from Google Fonts. See `DESIGN.md` for the dealt design and the rules the page keeps.

## Publish on GitHub Pages

Settings → Pages → Source: "Deploy from a branch" → pick the branch and `/ (root)`. The site is then live at `https://<username>.github.io/portfolio/`.

## Editing

All copy lives in `index.html`. Figures, show names and statuses come from the 2026 resume. The promo stills link to the official promos on YouTube. Don't edit files under `assets/`: they belong to the kit.

## Scraper tooling

`scraper/requirements.txt` pins [Scrapling](https://github.com/D4Vinci/Scrapling) v0.5.2 for scraping work. The site doesn't use it.

```bash
pip install -r scraper/requirements.txt
scrapling install
```
