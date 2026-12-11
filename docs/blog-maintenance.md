# tech.quikvox.com のブログ更新手順

日常の更新は、`articles/` の Markdown と画像を編集し、GitHub Pages に公開して、独自ドメインで確認する流れです。証明書の更新は、記事の更新とは別のタイミングで行います。

| 項目 | 現在の構成 |
| --- | --- |
| 公開サイト | [tech.quikvox.com](https://tech.quikvox.com/) |
| リポジトリ | [takeshiue/techblog](https://github.com/takeshiue/techblog) の `main` |
| 配信元 | [GitHub Pages](https://takeshiue.github.io/techblog/) の静的ビルド出力 |
| CDN | CloudFront の `dqz1wjk2rgx2h.cloudfront.net`、Free 定額プラン |
| DNS・HTTPS | Cloudflare の DNS-only CNAME、Let’s Encrypt 証明書を ACM の `us-east-1` に登録 |

## 記事を追加・修正する

```text
articles/
  <担当者ID>/
    <記事のスラッグ>/
      index.md
      images/
        cover.png
        diagram.png
theme/
  layouts/             共通のヘッダー、記事、記事カード、一覧
  assets/              共通の CSS、ロゴ、フォントなど
site/                  ローカルビルドの例で使う公開用の出力先
```

1. 新規記事は担当者のフォルダに置きます。既存記事はその記事の `index.md` を編集します。
2. `index.md` の冒頭にタイトル、公開日、カテゴリ、概要、サムネイルを設定し、その下に本文を Markdown で書きます。カテゴリには [カテゴリ設定](../theme/categories.yml) にあるキーを使います。
3. サムネイルと図は記事の `images/` に入れ、Markdown から `images/diagram.png` のように参照します。音声と MP4 は配信対象外です。

```markdown
---
title: キャッシュの動作を確認する
published: 2027-01-15
categories:
  - infra
summary: 小さな静的サイトを使ってキャッシュの動作を確認します。
cover: images/cover.png
---

## 確認したこと

![キャッシュの図](images/diagram.png)
```

公開 URL は `/<記事のスラッグ>/` です。担当者が変わってフォルダを移動しても URL を維持できます。記事のスラッグは担当者をまたいで一意にします。トップ、カテゴリ一覧、ページ送りはビルド時に自動生成します。

既存記事の画像は、記事ごとのフォルダに保存しながら従来の公開 URL で配信します。その対応を各記事の `legacy_images` に記録しています。装飾や埋め込み方が複雑な既存ブロックは、新しい HTML を生成するときにも元の HTML を使います。

ロゴや共通の CSS は [theme/assets](../theme/assets) で、全ページ共通の HTML や記事・一覧のデザインは [theme/layouts](../theme/layouts) で管理します。

### 最初の担当者 ID

元ブログの公開著者ページ8件には、すべてローマ字の著者スラッグがありました。その表記を担当者フォルダの初期 ID に使います。GitHub ユーザー名は、本人との対応を確認できた時点で担当者 ID に紐づけます。

| 担当者 ID | 記事を置くフォルダ | 元ブログ |
| --- | --- | --- |
| `masakazu-asano` | `articles/masakazu-asano/` | [著者ページ](https://tech.gmogshd.com/author/masakazu-asano/) |
| `naoya-miyakoshi` | `articles/naoya-miyakoshi/` | [著者ページ](https://tech.gmogshd.com/author/naoya-miyakoshi/) |
| `ryuto-haga` | `articles/ryuto-haga/` | [著者ページ](https://tech.gmogshd.com/author/ryuto-haga/) |
| `shuji-munakata` | `articles/shuji-munakata/` | [著者ページ](https://tech.gmogshd.com/author/shuji-munakata/) |
| `takahiro-kanuma` | `articles/takahiro-kanuma/` | [著者ページ](https://tech.gmogshd.com/author/takahiro-kanuma/) |
| `takeshi-uematsu` | `articles/takeshi-uematsu/` | [著者ページ](https://tech.gmogshd.com/author/takeshi-uematsu/) |
| `taro-yoshizawa` | `articles/taro-yoshizawa/` | [著者ページ](https://tech.gmogshd.com/author/taro-yoshizawa/) |
| `yuta-kido` | `articles/yuta-kido/` | [著者ページ](https://tech.gmogshd.com/author/yuta-kido/) |

## 確認して公開する

1. リポジトリのルートで、`requirements.txt` を入れた Python 環境から、空のディレクトリにビルドしてリンクと画像を確認します。

   ```sh
   python scripts/build_site.py --output .tmp/blog-preview
   python scripts/check_site.py .tmp/blog-preview
   python3 -m http.server 8768 --bind 127.0.0.1 --directory .tmp/blog-preview
   ```

   ビルドをやり直すときは、空の出力先を指定します。[ローカルプレビュー](http://127.0.0.1:8768/) で、変更した記事、一覧からのリンク、画像を確認します。

2. 変更をレビューし、コミットを `main` に反映します。GitHub で **Actions → Publish GitHub Pages → Run workflow** を開き、`main` を選んで実行します。現在のワークフローは手動起動で、Markdown のビルドとリンク検査を行ってから、生成したファイルを公開します。CLI でも実行できます。 [GitHub の手動実行手順](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)

   ```sh
   gh workflow run pages.yml --repo takeshiue/techblog --ref main
   gh run list --repo takeshiue/techblog --workflow pages.yml --branch main --limit 1
   ```

3. ワークフローが成功したら、まず [GitHub Pages](https://takeshiue.github.io/techblog/) で更新を確認し、次に [独自ドメイン](https://tech.quikvox.com/) で同じ記事と画像を開きます。
4. 独自ドメインで古い内容が残る場合は、AWS コンソールで対象の CloudFront を開き、**Invalidations → Create invalidation** で変更した URL のパスを指定します。トップと記事を変更した場合は `/` と `/記事のスラッグ/` が例です。画像も置き換えた場合はそのパスを追加し、完了後に再確認します。 [CloudFront のキャッシュ無効化](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation_Requests.html)
5. 公開内容を戻す場合は、対象コミットを元に戻すコミットを `main` に反映し、同じワークフローを再実行します。その後、戻したページを独自ドメインで確認します。

GitHub Pages は表示できるのに独自ドメイン側で 404 の場合は、CloudFront のオリジンが `takeshiue.github.io`、オリジンパスが `/techblog`、キャッシュポリシーが `CachingOptimized`、オリジンリクエストポリシーが `None` か確認します。この組み合わせで CloudFront が GitHub Pages に適切な `Host` を送ります。 [AWS のキャッシュポリシーの仕様](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html)

## Let’s Encrypt 証明書を更新する

現行の証明書は **2027年3月11日 13:12 JST** まで有効です。更新時は新しい証明書を発行し、CloudFront が参照している **同じ ACM 証明書に再インポート**します。現在の構成では、ACM への自動再インポートは設定されていません。 [ACM の再インポート手順](https://docs.aws.amazon.com/acm/latest/userguide/import-reimport.html)

1. Certbot で `tech.quikvox.com` を対象に、`certonly --manual --preferred-challenges dns` で申請します。現在と同じ RSA 2048 ビットを指定します。
2. Cloudflare の `quikvox.com` ゾーンで、Certbot が表示した値を `_acme-challenge.tech.quikvox.com` の TXT に設定します。DNS で新しい値が確認できたら発行を続け、発行後に今回の検証用 TXT を削除します。 [Let’s Encrypt の DNS-01 検証](https://letsencrypt.org/docs/challenge-types/#dns-01-challenge)
3. AWS コンソールで **ACM → 米国東部（バージニア北部）`us-east-1`** を開き、CloudFront が参照する既存の証明書を選んで再インポートします。Certbot の `cert.pem` が証明書、`chain.pem` が中間証明書、`privkey.pem` が秘密鍵です。初回のファイルは作業環境の `.tmp/quikvox-certificate/config/live/tech.quikvox.com/` にあります。秘密鍵はローカルファイルから ACM に渡し、GitHub やチャットには入れません。 [AWS CLI のインポートコマンド](https://docs.aws.amazon.com/cli/latest/reference/acm/import-certificate.html)
4. CloudFront に新しい証明書が反映されたら、公開 URL の証明書を確認します。発行元が Let's Encrypt、対象名が `tech.quikvox.com`、有効期限が更新後の日付であることを確認します。

   ```sh
   openssl s_client -connect tech.quikvox.com:443 -servername tech.quikvox.com \
     -verify_hostname tech.quikvox.com -verify_return_error </dev/null 2>/dev/null |
     openssl x509 -noout -issuer -dates -ext subjectAltName
   curl -fsS -o /dev/null -w '%{http_code}\n' https://tech.quikvox.com/
   ```

初回配備で確認した項目は [検証結果](tests/preview-test-results.md) にあります。
