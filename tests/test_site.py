"""Checks the site's HTML: every link, anchor and picture must be right."""

import re
from html.parser import HTMLParser
from pathlib import Path

import pytest
from PIL import Image

SITE = Path(__file__).resolve().parent.parent / "site"
GITHUB = "https://github.com/mahadsheikh644-ui"
EMAIL = "mahadsheikh644@gmail.com"
PROJECTS = ["docuchat", "bookeasy", "invoiceai", "pricewatch", "insightboard", "shopstack", "ratelimiter"]


class Page(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.tags: list[tuple[str, dict]] = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def all(self, tag: str) -> list[dict]:
        return [attrs for name, attrs in self.tags if name == tag]


@pytest.fixture(scope="module")
def page():
    return Page((SITE / "index.html").read_text(encoding="utf-8"))


def test_ids_are_unique_and_anchors_exist(page):
    ids = [attrs["id"] for _, attrs in page.tags if "id" in attrs]
    assert len(ids) == len(set(ids))
    anchors = {a["href"][1:] for a in page.all("a") if a["href"].startswith("#")}
    assert anchors <= set(ids)


def test_local_files_exist(page):
    files = [i["src"] for i in page.all("img")] + [l["href"] for l in page.all("link")]
    for name in files:
        if not name.startswith("https://"):
            assert (SITE / name).is_file(), name


def test_images_have_alt_text_and_true_sizes(page):
    for img in page.all("img"):
        assert len(img["alt"]) > 20, img["src"]
        assert Image.open(SITE / img["src"]).size == (int(img["width"]), int(img["height"])), img["src"]


def test_images_load_straight_away_and_stay_small(page):
    # Lazy loading left empty boxes while scrolling; the pictures are small enough without it.
    assert all("loading" not in img for img in page.all("img"))
    assert sum((SITE / img["src"]).stat().st_size for img in page.all("img")) < 500_000


def test_every_project_has_a_section_and_a_code_link(page):
    links = {a["href"] for a in page.all("a")}
    ids = {a.get("id") for a in page.all("article")}
    assert ids == set(PROJECTS)
    assert {f"{GITHUB}/{name}" for name in PROJECTS} <= links


def test_outside_links_only_go_to_github_or_email(page):
    for a in page.all("a"):
        assert a["href"].startswith(("#", GITHUB, "mailto:")), a["href"]


def test_page_basics(page):
    assert len(page.all("h1")) == 1
    assert page.all("html")[0]["lang"] == "en"
    names = {m.get("name") for m in page.all("meta")}
    assert {"viewport", "description"} <= names


def test_contact_email_is_the_only_address(page):
    # The button's text and its link must agree, and no other address may slip in.
    html = (SITE / "index.html").read_text(encoding="utf-8")
    assert set(re.findall(r"[\w.]+@[\w-]+\.\w+", html)) == {EMAIL}
    assert f"mailto:{EMAIL}" in {a["href"] for a in page.all("a")}
