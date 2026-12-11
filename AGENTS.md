# 技術ブログの配信検証

配置に応じた共通 AGENTS.md と共通のタスク管理規約を参照する。

## 開発と検証

- 記事原稿は `articles/<担当者ID>/<記事スラッグ>/index.md`、記事画像は同じフォルダの `images/`、共通デザインは `theme/` に置く。
- ビルドは `python3 scripts/build_site.py --output site`、ローカル配信は `python3 -m http.server 8768 --bind 127.0.0.1 --directory site`。
- Phase 5 は `python3 -m py_compile scripts/build_site.py scripts/blog_urls.py scripts/check_site.py` と `python3 scripts/check_site.py site`。
- Phase 6 は `docs/tests/` の計画に従い、ルートとプロジェクト配下の URL で動作を確認する。

## 公開

GitHub Actions は記事原稿から静的サイトを生成・検査し、その出力を GitHub Pages に配信する。AWS と DNS の設定は `README.md` を参照する。
