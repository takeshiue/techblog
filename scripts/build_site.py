from __future__ import annotations

import argparse
import hashlib
import re
import shutil
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit

import yaml
from blog_urls import relative_url, rewrite_html
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markdown_it import MarkdownIt
from markdown_it.token import Token
from markupsafe import Markup

PROJECT = Path(__file__).resolve().parents[1]
AUTHOR_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
MEDIA = {".avif", ".gif", ".ico", ".jpeg", ".jpg", ".png", ".webp"}
MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
render_fence = MARKDOWN.renderer.rules["fence"]


def render_code_block(tokens: list[Token], index: int, options, env) -> str:
    # Some imported HTML contains blank lines that otherwise interrupt Markdown's HTML blocks.
    if tokens[index].info == "preserved-html":
        return tokens[index].content
    return render_fence(tokens, index, options, env)


MARKDOWN.renderer.rules["fence"] = render_code_block


@dataclass
class Article:
    author: str
    slug: str
    source: Path
    title: str
    published: date
    updated: date
    categories: list[str]
    summary: str
    cover: str
    thumbnail: str
    image_paths: dict[str, str]
    body: str

    @property
    def route(self) -> str:
        return f"/{self.slug}/"


def read_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise TypeError(f"Expected a YAML mapping in {path}")
    return data


def read_article(source: Path, categories: dict[str, dict]) -> Article:
    author = source.parent.parent.name
    slug = source.parent.name
    if not AUTHOR_ID.fullmatch(author) or slug in {
        "wp-content",
        "wp-includes",
        "category",
        "page",
        "images",
    }:
        raise ValueError(f"Invalid article path {source}")
    if not slug or slug.startswith(".") or any(char in slug for char in "\\?#"):
        raise ValueError(f"Invalid article slug {slug}")
    prefix, separator, remainder = source.read_text(encoding="utf-8").partition("\n")
    metadata, end, body = remainder.partition("\n---\n")
    if prefix != "---" or not separator or not end:
        raise ValueError(f"Missing YAML front matter in {source}")
    fields = yaml.safe_load(metadata)
    if not isinstance(fields, dict) or not all(
        fields.get(key) for key in ("title", "published", "categories")
    ):
        raise ValueError(f"Incomplete article metadata in {source}")
    selected = fields["categories"]
    if not isinstance(selected, list) or any(
        name not in categories for name in selected
    ):
        raise ValueError(f"Unknown article category in {source}")
    published = date.fromisoformat(str(fields["published"]))
    updated = date.fromisoformat(str(fields.get("updated", published)))
    if updated < published:
        raise ValueError(f"Update is earlier than publication in {source}")
    image_paths = fields.get("legacy_images", {})
    if not isinstance(image_paths, dict) or any(
        not isinstance(name, str)
        or not isinstance(path, str)
        or not path.startswith("/wp-content/uploads/")
        for name, path in image_paths.items()
    ):
        raise ValueError(f"Invalid legacy image paths in {source}")
    return Article(
        author,
        slug,
        source,
        str(fields["title"]),
        published,
        updated,
        selected,
        str(fields.get("summary", "")),
        str(fields.get("cover", "")),
        str(fields.get("thumbnail", "")),
        image_paths,
        body,
    )


def copy_asset(source: Path, output: Path, route: str) -> None:
    parts = urlsplit(route)
    decoded = unquote(parts.path)
    if (
        parts.scheme
        or parts.netloc
        or not decoded.startswith("/")
        or any(piece in {".", ".."} for piece in decoded.split("/"))
    ):
        raise ValueError(f"Invalid asset path {route}")
    target = output / decoded.lstrip("/")
    if target.is_file():
        if (
            hashlib.sha256(target.read_bytes()).digest()
            != hashlib.sha256(source.read_bytes()).digest()
        ):
            raise ValueError(f"Different files publish to the same path {route}")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as input_file, target.open("wb") as output_file:
        shutil.copyfileobj(input_file, output_file)


def article_asset(article: Article, value: str) -> str:
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or not parsed.path.startswith("images/"):
        return value
    name = unquote(parsed.path.removeprefix("images/"))
    if not name or any(part in {"", "..", "."} for part in name.split("/")):
        raise ValueError(f"Invalid image path in {article.source}")
    if not (article.source.parent / "images" / name).is_file():
        raise ValueError(f"Missing image {name} in {article.source}")
    published = article.image_paths.get(name, article.route + "images/" + quote(name))
    return urlunsplit(("", "", published, parsed.query, parsed.fragment))


def render_body(article: Article) -> Markup:
    soup = BeautifulSoup(MARKDOWN.render(article.body), "html.parser")
    rewrite_html(soup, lambda value: article_asset(article, value))
    return Markup(str(soup))


def write_page(output: Path, route: str, content: str) -> None:
    soup = BeautifulSoup(content, "html.parser")
    rewrite_html(soup, lambda value: relative_url(value, route))
    file = output / route.lstrip("/") / "index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(str(soup), encoding="utf-8")


def pages(items: list[Article], start: str, size: int):
    count = max(1, (len(items) + size - 1) // size)
    routes = [start] + [f"{start}page/{i}/" for i in range(2, count + 1)]
    for i, route in enumerate(routes):
        yield route, items[i * size : (i + 1) * size], routes, i


def build(source: Path, output: Path) -> None:
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Output directory must be empty: {output}")
    theme = source / "theme"
    category_data = read_yaml(theme / "categories.yml")
    articles = [
        read_article(path, category_data)
        for path in sorted((source / "articles").glob("*/*/index.md"))
    ]
    if not articles or len({entry.slug for entry in articles}) != len(articles):
        raise ValueError("The blog must have articles with unique slugs")
    articles.sort(key=lambda entry: (entry.published, entry.slug), reverse=True)
    output.mkdir(parents=True, exist_ok=True)
    shared_assets = theme / "assets"
    for file in shared_assets.rglob("*"):
        if file.is_symlink():
            raise ValueError(f"Unsupported shared asset {file}")
        if file.is_file():
            copy_asset(
                file, output, "/" + quote(file.relative_to(shared_assets).as_posix())
            )
    for article in articles:
        images = article.source.parent / "images"
        for file in images.rglob("*"):
            if file.is_file():
                if file.suffix.lower() not in MEDIA or file.is_symlink():
                    raise ValueError(f"Unsupported image {file}")
                name = file.relative_to(images).as_posix()
                route = article.image_paths.get(
                    name, article.route + "images/" + quote(name)
                )
                copy_asset(file, output, route)
    templates = Environment(
        loader=FileSystemLoader(theme / "layouts"),
        autoescape=select_autoescape(),
        undefined=StrictUndefined,
    )
    templates.globals.update(
        categories=category_data, asset=article_asset, quoted=quote
    )
    article_template = templates.get_template("article.html")
    for index, article in enumerate(articles):
        older = articles[index + 1] if index + 1 < len(articles) else None
        newer = articles[index - 1] if index else None
        related = [
            entry
            for entry in articles
            if entry.slug != article.slug
            and set(entry.categories).intersection(article.categories)
        ][:4]
        content = article_template.render(
            article=article,
            body=render_body(article),
            older=older,
            newer=newer,
            related=related,
            title=article.title,
        )
        write_page(output, article.route, content)
    listing = templates.get_template("listing.html")
    listings = [("/", None, articles)]
    for slug, category in category_data.items():
        listings.append(
            (
                f"/category/{slug}/",
                category,
                [entry for entry in articles if slug in entry.categories],
            )
        )
    for start, category, items in listings:
        for route, entries, navigation, index in pages(items, start, 12):
            title = category["name"] if category else "One Tech Blog"
            write_page(
                output,
                route,
                listing.render(
                    title=title,
                    category=category,
                    articles=entries,
                    navigation=navigation,
                    index=index,
                ),
            )
    (output / ".nojekyll").touch()
    print(
        f"Built {len(articles)} articles and {len(list(output.rglob('index.html')))} pages"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=PROJECT)
    parser.add_argument("--output", type=Path, required=True)
    options = parser.parse_args()
    build(options.source.resolve(), options.output.resolve())


if __name__ == "__main__":
    main()
