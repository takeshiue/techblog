# 技術ブログの配信検証

配置に応じた共通 AGENTS.md と共通のタスク管理規約を参照する。

## 開発と検証

- 配信対象は `site/`。公開 HTML と参照される静的素材を `scripts/export_site.py` で出力する。
- ローカル配信は `python3 -m http.server 8768 --bind 127.0.0.1 --directory site`。
- Phase 5 は `python3 -m py_compile scripts/export_site.py` で構文を確認し、公開対象のファイル・リンクを検査する。
- Phase 6 は `docs/tests/` の計画に従い、ルートとプロジェクト配下の URL で動作を確認する。

## 公開

GitHub Actions は `site/` のみを GitHub Pages に配信する。公開先の AWS と DNS の設定は `README.md` を参照する。
