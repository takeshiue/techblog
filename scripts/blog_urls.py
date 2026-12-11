from __future__ import annotations

import posixpath
import re
from collections.abc import Callable
from urllib.parse import quote, unquote, urlsplit, urlunsplit

from bs4 import BeautifulSoup

CSS_URL = re.compile(r"""url\(\s*(["']?)(.*?)\1\s*\)""", re.IGNORECASE)


def local_url(value: str, route: str) -> str | None:
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or not parsed.path:
        return None
    path = unquote(parsed.path)
    absolute = posixpath.normpath(path if path.startswith("/") else route + path)
    if path.endswith("/") or path in {".", ".."}:
        absolute = absolute.rstrip("/") + "/"
    return urlunsplit(("", "", quote(absolute), parsed.query, parsed.fragment))


def relative_url(value: str, route: str) -> str:
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or not parsed.path.startswith("/"):
        return value
    target = posixpath.relpath(unquote(parsed.path), route)
    if parsed.path.endswith("/"):
        target += "/"
    return urlunsplit(("", "", quote(target), parsed.query, parsed.fragment))


def rewrite_html(soup: BeautifulSoup, transform: Callable[[str], str]) -> None:
    for element in soup.find_all(True):
        for attr in ("href", "src"):
            if element.has_attr(attr):
                element[attr] = transform(str(element[attr]))
        if element.has_attr("srcset") and not str(element["srcset"]).startswith(
            "data:"
        ):
            candidates = []
            for candidate in str(element["srcset"]).split(","):
                items = candidate.strip().split(maxsplit=1)
                if items:
                    candidates.append(" ".join([transform(items[0]), *items[1:]]))
            element["srcset"] = ", ".join(candidates)
        if element.has_attr("style"):
            element["style"] = CSS_URL.sub(
                lambda m: f'url("{transform(m[2])}")', str(element["style"])
            )
        if element.name == "style" and element.string:
            element.string = CSS_URL.sub(
                lambda m: f'url("{transform(m[2])}")', str(element.string)
            )
