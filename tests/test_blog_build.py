import base64
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from bs4 import BeautifulSoup

PROJECT = Path(__file__).resolve().parents[1]
TEST_IMAGE = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j9L8AAAAASUVORK5CYII="
)


class BlogBuildTest(unittest.TestCase):
    def setUp(self):
        scratch = PROJECT / ".tmp"
        scratch.mkdir(exist_ok=True)
        temporary = TemporaryDirectory(dir=scratch)
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        self.source = self.workspace / "source"
        for file in (PROJECT / "theme").rglob("*"):
            target = self.source / file.relative_to(PROJECT)
            if file.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(file.read_bytes())

    def article(self, owner, slug):
        path = self.source / "articles" / owner / slug
        (path / "images").mkdir(parents=True)
        (path / "images/diagram.png").write_bytes(TEST_IMAGE)
        (path / "index.md").write_text(
            "---\n"
            "title: 検証用の新規記事\n"
            "published: 2027-01-01\n"
            "categories: [infra]\n"
            "cover: images/diagram.png\n"
            "---\n\n"
            "## 検証用の見出し\n\n![図](images/diagram.png)\n",
            encoding="utf-8",
        )
        return path

    def build(self, name):
        return subprocess.run(
            [
                sys.executable,
                str(PROJECT / "scripts/build_site.py"),
                "--source",
                str(self.source),
                "--output",
                str(self.workspace / name),
            ],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_author_move_keeps_article_and_image_urls(self):
        original = self.article("first-owner", "new-post")
        first = self.build("first")
        self.assertEqual(first.returncode, 0, first.stderr)
        destination = self.source / "articles/second-owner/new-post"
        destination.parent.mkdir()
        original.rename(destination)
        second = self.build("second")
        self.assertEqual(second.returncode, 0, second.stderr)
        for output in ("first", "second"):
            root = self.workspace / output
            article = BeautifulSoup(
                (root / "new-post/index.html").read_text(), "html.parser"
            )
            self.assertEqual(
                article.select_one(".postContents h2").get_text(), "検証用の見出し"
            )
            self.assertEqual(
                article.select_one(".postContents img")["src"], "images/diagram.png"
            )
            self.assertEqual(
                (root / "new-post/images/diagram.png").read_bytes(), TEST_IMAGE
            )
            for archive in (root / "index.html", root / "category/infra/index.html"):
                page = BeautifulSoup(archive.read_text(), "html.parser")
                self.assertEqual(
                    page.select_one(".archive__item h2 a").get_text(),
                    "検証用の新規記事",
                )
        self.assertEqual(
            (self.workspace / "first/new-post/index.html").read_bytes(),
            (self.workspace / "second/new-post/index.html").read_bytes(),
        )

    def test_duplicate_slug_is_rejected(self):
        self.article("first-owner", "collision")
        self.article("second-owner", "collision")
        result = self.build("duplicate")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unique slugs", result.stderr)


if __name__ == "__main__":
    unittest.main()
