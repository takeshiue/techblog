from __future__ import annotations

import argparse
import collections
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import posixpath
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urljoin, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

from bs4 import BeautifulSoup, Tag


SOURCE = "https://tech.gmogshd.com"
HOST = urlsplit(SOURCE).hostname
ASSET_SUFFIXES = {".avif", ".css", ".gif", ".ico", ".jpeg", ".jpg", ".otf", ".png", ".ttf", ".txt", ".webp", ".woff", ".woff2"}
EXCLUDED_SUFFIXES = {".aac", ".aiff", ".flac", ".m4a", ".m4v", ".mov", ".mp3", ".mp4", ".oga", ".ogg", ".wav", ".webm"}
CSS_REFERENCE = re.compile(r'''url\(\s*(["']?)(.*?)\1\s*\)|@import\s+(["'])(.*?)\3''', re.IGNORECASE)
STATIC_LINKS = {"icon", "apple-touch-icon", "stylesheet"}
EXECUTABLE_TYPES = {"text/html", "application/javascript", "text/javascript", "image/svg+xml"}
MAX_BYTES = 100 * 1024 * 1024
PRIVATE_KEY_MARKER = re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")


def fetch_once(path: str) -> bytes:
    address = SOURCE + quote(path, safe="/%")
    with urlopen(Request(address, headers={"Accept-Encoding": "identity"}), timeout=25) as response:
        if urlsplit(response.geturl()).hostname != HOST:
            raise ValueError(f"Unexpected host for {path}")
        size = response.headers.get("Content-Length", "")
        if size.isdigit() and int(size) > MAX_BYTES:
            raise ValueError(f"File exceeds the GitHub limit: {path}")
        if Path(path).suffix.lower() in ASSET_SUFFIXES and response.headers.get_content_type() in EXECUTABLE_TYPES:
            raise ValueError(f"Unexpected file type for {path}")
        content = response.read(MAX_BYTES + 1)
        if len(content) > MAX_BYTES:
            raise ValueError(f"File exceeds the GitHub limit: {path}")
        return content


def fetch(path: str) -> bytes:
    for delay in (1, 3, 0):
        try:
            return fetch_once(path)
        except HTTPError as error:
            if not delay or error.code not in {429, 500, 502, 503, 504}:
                raise
        except (URLError, TimeoutError, ConnectionError):
            if not delay:
                raise
        sleep(delay)
    raise RuntimeError(f"Unable to fetch {path}")


def local_path(reference: str, context: str) -> str | None:
    parsed = urlsplit(urljoin(SOURCE + quote(context, safe="/%"), reference.strip()))
    if parsed.scheme != "https" or parsed.hostname != HOST:
        return None
    path = unquote(parsed.path or "/")
    if "\\" in path or any(part in {".", ".."} or part.startswith(".") for part in path.split("/") if part):
        return None
    return path


def relative_url(source: str, target: str) -> str:
    parent = source if source.endswith("/") else posixpath.dirname(source)
    relative = posixpath.relpath(target, parent)
    if target.endswith("/"):
        relative += "/"
    return quote(relative, safe="/")


def page_path(path: str) -> str:
    return path if path.endswith("/") else path + "/"


def sitemap_paths(sitemap: str) -> list[str]:
    root = ET.fromstring(fetch(sitemap))
    return [path for node in root.findall(".//{*}loc") if node.text and (path := local_path(node.text, "/"))]


def page_sources() -> dict[str, bytes]:
    feeds = [
        path for path in sitemap_paths("/wp-sitemap.xml")
        if "-posts-" in path or "-taxonomies-category-" in path
    ]
    with ThreadPoolExecutor(max_workers=4) as pool:
        listed = set().union(*pool.map(sitemap_paths, feeds))
    sources = {"/": fetch("/")}
    pagination = set()
    while True:
        new_paths = sorted({page_path(path) for path in listed | pagination} - sources.keys())
        if not new_paths:
            return sources
        with ThreadPoolExecutor(max_workers=6) as pool:
            sources.update(zip(new_paths, pool.map(fetch, new_paths)))
        for path in ["/", *(item for item in new_paths if item.startswith("/page/"))]:
            soup = BeautifulSoup(sources[path], "html.parser")
            for link in soup.select(".pager a[href]"):
                destination = local_path(str(link["href"]), path)
                if destination and re.fullmatch(r"/page/\d+/", destination):
                    pagination.add(destination)


def css_references(css: str, context: str, collect: set[str], available: set[str] | None) -> str:
    def replace(match: re.Match[str]) -> str:
        raw = match[2] if match[2] is not None else match[4]
        if raw.startswith(("data:", "#")):
            return match[0]
        path = local_path(raw, context)
        importing = match[4] is not None or css[max(0, match.start() - 8):match.start()].lower().endswith("@import ")
        if path and Path(path).suffix.lower() in ASSET_SUFFIXES:
            collect.add(path)
            if available is None or path in available:
                target = relative_url(context, path)
                return f'@import "{target}"' if match[4] is not None else f'url("{target}")'
        return 'url("data:text/css,")' if importing and match[4] is None else '@import "data:text/css,"' if importing else 'url("data:,")'
    return CSS_REFERENCE.sub(replace, css)


def image_reference(value: str, context: str, collect: set[str], available: set[str] | None) -> str | None:
    if value.startswith(("data:image/png", "data:image/jpeg", "data:image/gif", "data:image/webp")):
        return value
    asset = local_path(value, context)
    if asset is None or Path(asset).suffix.lower() not in ASSET_SUFFIXES:
        return None
    collect.add(asset)
    return relative_url(context, asset) if available is None or asset in available else None


def update_images(soup: BeautifulSoup, context: str, collect: set[str], available: set[str] | None) -> None:
    for node in soup.find_all(["img", "source", "link"]):
        is_link = node.name == "link"
        if is_link and not STATIC_LINKS.intersection(node.get("rel", [])):
            node.decompose()
            continue
        if not is_link:
            if node.has_attr("data-src"):
                node["src"] = node["data-src"]
            if node.has_attr("data-srcset"):
                node["srcset"] = node["data-srcset"]
        attr = "href" if is_link else "src"
        if node.has_attr(attr):
            target = image_reference(str(node[attr]), context, collect, available)
            if target:
                node[attr] = target
            elif is_link:
                node.decompose()
                continue
            else:
                del node[attr]
        if node.has_attr("srcset"):
            candidates = []
            srcset = str(node["srcset"])
            if not srcset.startswith("data:"):
                for candidate in srcset.split(","):
                    parts = candidate.split()
                    if parts and (url := image_reference(parts[0], context, collect, available)):
                        candidates.append(" ".join([url, *parts[1:]]))
            if candidates:
                node["srcset"] = ", ".join(candidates)
            else:
                del node["srcset"]
        for key in ("data-src", "data-srcset", "data-lazy-src", "data-lazy-srcset"):
            node.attrs.pop(key, None)
        if node.name in {"img", "source"} and not node.has_attr("src") and not node.has_attr("srcset"):
            node.decompose()


def update_links(soup: BeautifulSoup, context: str, pages: set[str], collect: set[str], available: set[str] | None) -> None:
    for link in soup.find_all("a", href=True):
        href = str(link["href"]).strip()
        parsed = urlsplit(href)
        destination = local_path(href, context)
        if parsed.scheme not in {"", "https", "http", "mailto", "tel"}:
            del link["href"]
        elif destination and Path(destination).suffix.lower() in EXCLUDED_SUFFIXES:
            del link["href"]
        elif href.startswith("#"):
            continue
        elif destination and not parsed.query and page_path(destination) in pages:
            target = relative_url(context, page_path(destination))
            link["href"] = target + ("#" + parsed.fragment if parsed.fragment else "")
        elif destination and Path(destination).suffix.lower() in ASSET_SUFFIXES:
            target = image_reference(href, context, collect, available)
            if target:
                link["href"] = target
            else:
                del link["href"]
        elif destination:
            link["href"] = urljoin(SOURCE + quote(context, safe="/%"), href)


def redact_private_key_examples(soup: BeautifulSoup) -> int:
    count = 0
    for block in soup.find_all(["pre", "code"]):
        if block.parent is None or not PRIVATE_KEY_MARKER.search(block.get_text()):
            continue
        block.clear()
        block.string = "[秘密鍵を含む可能性のあるコード例を省略]"
        count += 1
    return count


def render(source: bytes, context: str, pages: set[str], collect: set[str], available: set[str] | None = None) -> str:
    soup = BeautifulSoup(source, "html.parser")
    redact_private_key_examples(soup)
    for node in soup.select("script, iframe, audio, video, object, embed, form, noscript, base, #comments, #respond, .comments-area"):
        node.decompose()
    for node in soup.find_all("meta"):
        if node.get("charset") or str(node.get("name", "")).lower() == "viewport":
            continue
        node.decompose()
    for node in soup.find_all(True):
        for attribute in tuple(node.attrs):
            if attribute.lower().startswith("on") or attribute in {"ping", "background", "integrity", "crossorigin"}:
                del node[attribute]
        if node.has_attr("style"):
            node["style"] = css_references(str(node["style"]), context, collect, available)
    for style in soup.find_all("style"):
        style.string = css_references(style.get_text(), context, collect, available)
    update_images(soup, context, collect, available)
    update_links(soup, context, pages, collect, available)
    if soup.head is None or soup.body is None:
        raise ValueError(f"Missing HTML structure: {context}")
    noindex = soup.new_tag("meta", attrs={"name": "robots", "content": "noindex, nofollow"})
    soup.head.append(noindex)
    notice = soup.new_tag("aside", attrs={"style": "padding:.4rem 1rem;text-align:center;background:#f1f3f5;color:#30343b;font:14px sans-serif"})
    notice.string = "配信検証用のコピーです。元サイトは tech.gmogshd.com です。"
    soup.body.insert(0, notice)
    return str(soup)


def download(path: str) -> tuple[str, bytes | None]:
    try:
        return path, fetch(path)
    except HTTPError as error:
        if error.code != 404:
            raise
        return path, None


def save_assets(paths: set[str], output: Path) -> tuple[set[str], set[str]]:
    available: set[str] = set()
    missing: set[str] = set()
    styles: dict[str, str] = {}
    while batch := sorted(paths - available - missing):
        for name in batch:
            if not name.endswith(".css") and (output / name.lstrip("/")).is_file():
                available.add(name)
        pending = [name for name in batch if name not in available]
        with ThreadPoolExecutor(max_workers=5) as pool:
            for name, content in pool.map(download, pending):
                if content is None:
                    missing.add(name)
                    continue
                available.add(name)
                if name.endswith(".css"):
                    styles[name] = content.decode("utf-8-sig")
                    css_references(styles[name], name, paths, None)
                else:
                    target = output / name.lstrip("/")
                    target.parent.mkdir(parents=True, exist_ok=True)
                    temporary = target.with_name(target.name + ".download")
                    temporary.write_bytes(content)
                    temporary.replace(target)
    for name, css in styles.items():
        target = output / name.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(css_references(css, name, set(), available))
    return available, missing


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--resume", action="store_true", help="Reuse downloaded assets in a previous export directory")
    args = parser.parse_args()
    if not args.resume and args.output.exists() and any(args.output.iterdir()):
        parser.error("Output directory must be empty")
    args.output.mkdir(parents=True, exist_ok=True)
    sources = page_sources()
    pages = set(sources)
    print(f"取得した静的ページ {len(pages)} 件", flush=True)
    paths: set[str] = set()
    for path, source in sources.items():
        render(source, path, pages, paths)
    print(f"HTML が参照する静的ファイル {len(paths)} 件", flush=True)
    available, missing = save_assets(paths, args.output)
    for path, source in sources.items():
        target = args.output / path.lstrip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(source, path, pages, set(), available))
    (args.output / ".nojekyll").touch()
    summary = {
        "pages": len(pages),
        "assets": len(available),
        "missing_assets": len(missing),
        "bytes": sum(file.stat().st_size for file in args.output.rglob("*") if file.is_file()),
        "asset_types": dict(collections.Counter(Path(path).suffix.lower() for path in available)),
    }
    print(json.dumps(summary, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
