# 技術ブログの配信検証

`tech.quikvox.com` で、既存ブログのデザインと記事を静的ファイルとして複製し、配信を検証します。本番環境の切り替えは対象外です。記事と画像の公開利用およびテーマ素材の利用範囲を確認し、音声ファイルと MP4 を配信対象から外します。トップ、記事、一覧の静的表示を対象とし、動的検索などの WordPress 側の処理は対象外です。

## 更新方法

記事の追加・修正、公開、キャッシュ、証明書の更新は [ブログ更新手順](docs/blog-maintenance.md) にまとめています。

## 配信の構成

```text
tech.quikvox.com → CloudFront (SNI + Let's Encrypt) → OWNER.github.io/REPO/
```

- GitHub Pages は公開リポジトリの GitHub Actions を配信元とし、`articles/` と `theme/` から生成・検査した静的サイトを公開する。GitHub の標準 URL で独自ドメインと同じファイルを取得できることを確認する。
- CloudFront は月額 0 USD の Free 定額プランが選べる場合にそのプランを使う。プランに含まれる範囲でのみ WAF を使う。当該定額プランの対象外となる AWS Free Tier アカウントでは、配信作成前に費用条件を見直す。専用 IP、外部への有料ログ配送、有料の WAF 機能を追加しない。
- CloudFront のオリジンドメインは `OWNER.github.io`、オリジンパスは `/REPO`、オリジンプロトコルは HTTPS とする。ブラウザーの `Host` は GitHub Pages に転送せず、GitHub Pages のオリジンドメインを使う。
- Let's Encrypt は Cloudflare DNS の DNS-01 で `tech.quikvox.com` を検証する。発行した証明書はテスト用 AWS アカウントの ACM `us-east-1` にインポートし、CloudFront に SNI で設定する。更新時は同じ ACM 証明書に再インポートする。
- Cloudflare ではサブドメインに CloudFront 配信ドメインを指す CNAME を DNS のみで設定する。TLS は CloudFront で終端する。

参照先は [GitHub Pages の公開手順](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)、[CloudFront Free 定額プランの条件](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/flat-rate-pricing-plan.html)、[Let's Encrypt DNS-01](https://letsencrypt.org/docs/challenge-types/#dns-01-challenge)、[ACM 証明書のインポート](https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html)。

## ローカルでの確認

```sh
python3 -m venv .tmp/blog-venv
.tmp/blog-venv/bin/python -m pip install -r requirements.txt
.tmp/blog-venv/bin/python scripts/build_site.py --output .tmp/blog-preview
.tmp/blog-venv/bin/python scripts/check_site.py .tmp/blog-preview
python3 -m http.server 8768 --bind 127.0.0.1 --directory .tmp/blog-preview
```

ビルド先は空のディレクトリを指定する。元サイトの静的コピーを取得する初回用スクリプトは `scripts/export_site.py`。Markdown の編集と公開は [ブログ更新手順](docs/blog-maintenance.md) を参照する。
