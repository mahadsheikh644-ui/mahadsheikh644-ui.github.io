# Portfolio site

My portfolio: what I can build for a business, and the eight projects that show it.
Plain HTML and CSS, no framework and no build step, published with GitHub Pages.

![Home page](docs/home.jpg)

## How it's organised

| Part | Where |
|---|---|
| The page and its styles | `site/index.html`, `site/style.css` |
| Screenshots, cropped from the project repositories | `site/img/`, made by `scripts/make_images.py` |
| Checks for links, pictures and alt text | `tests/test_site.py` |
| Tests and publishing | `.github/workflows/pages.yml` |

**Design choices**

- **Problems first.** Visitors find their own problem in a list, and each line leads to the project
  that solves it.
- **No JavaScript.** There's nothing here that needs it, so the page is quick and can't break.
- **Light and dark** follow the visitor's device.

## Run it

Open `site/index.html` in a browser, or use Docker and go to http://localhost:8505:

```bash
docker compose up -d --build --wait
```

## Test it

```bash
pip install -r requirements-dev.txt
pytest
```

## Publish it

1. Make the project repositories public first. Until then, their "code" links show a 404 page to
   everyone else.
2. Make this repository public too. While it's private, the publish step is skipped.
3. In its settings, under Pages, set the source to **GitHub Actions**. Then open the Actions tab,
   choose **Test and publish** and click **Run workflow**.
   The site appears at https://mahadsheikh644-ui.github.io.

## What I can build for you

A fast, simple website for your business that works well on phones, says clearly what you offer, and
can include online booking or an AI assistant that answers your customers.
