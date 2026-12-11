from __future__ import annotations

import argparse
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup


BLOCKED = "script, iframe, audio, video, object, embed, form, base, meta[http-equiv]"
ASSET_TAGS = {"img": "src", "link": "href", "source": "src"}


def inspect_reference(reference: str, page: Path, root: Path) -> bool:
    parts = urlsplit(reference)
    if parts.scheme == "data":
        return True
    if parts.scheme or parts.netloc or parts.path.startswith("/"):
        return False
    target = (page.parent / unquote(parts.path)).resolve()
    if not target.is_relative_to(root):
        return False
    return (target / "index.html" if target.is_dir() else target).is_file()


def inspect_page(page: Path, root: Path) -> list[str]:
    soup = BeautifulSoup(page.read_text(encoding="utf-8"), "html.parser")
    problems: list[str] = []
    if soup.select_one(BLOCKED):
        problems.append("contains active, embedded, or interactive content")
    if not soup.select_one('meta[name="robots"][content="noindex, nofollow"]'):
        problems.append("missing crawler directive")
    for node in soup.find_all(True):
        if any(key.startswith("on") for key in node.attrs):
            problems.append("contains an inline event handler")
        attribute = ASSET_TAGS.get(node.name)
        if attribute and (value := node.get(attribute)) and not inspect_reference(str(value), page, root):
            problems.append(f"unavailable resource {value}")
        if node.name in ("img", "source") and (srcset := node.get("srcset")):
            for candidate in str(srcset).split(","):
                parts = candidate.split()
                if parts and not inspect_reference(parts[0], page, root):
                    problems.append(f"unavailable resource {parts[0]}")
        if node.name == "a" and (href := str(node.get("href", ""))):
            parsed = urlsplit(href)
            if parsed.scheme and parsed.scheme not in {"http", "https", "mailto", "tel"}:
                problems.append("contains a link with an unsupported scheme")
            if parsed.path and not (parsed.scheme or parsed.netloc) and not inspect_reference(href, page, root):
                problems.append(f"unavailable local link {href}")
    return problems


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory.resolve()
    pages = sorted(root.rglob("index.html"))
    if not (root / "index.html").is_file():
        parser.error("Missing the site's index.html")
    total = 0
    for page in pages:
        issues = inspect_page(page, root)
        for issue in issues[:8]:
            print(f"{page.relative_to(root)}: {issue}")
        total += len(issues)
    if total:
        raise SystemExit(f"{total} diagnostics across {len(pages)} pages")
    print(f"{len(pages)} static pages; all local HTML links and resource references exist")


if __name__ == "__main__":
    main()
