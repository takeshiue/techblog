---
title: Windows標準機能で出来る、FTPを用いたAIエージェントでのデプロイ体験
published: '2026-04-17'
updated: '2026-05-28'
categories:
- infra
summary: はじめに こんにちは。GMOグローバルサイン・ホールディングスのCTO室の吉澤です。 昨今のWeb開発では、GitHub Actionsなどを用いたCI/CDが当たり前になっていますが、レガシーな環境や共用サーバーなど、「デプロイ手段がFTPしかない
  […]
cover: images/Gemini_Generated_Image_kpyvqhkpyvqhkpyv-1.png
thumbnail: images/Gemini_Generated_Image_kpyvqhkpyvqhkpyv-1-375x209.png
legacy_images:
  ps.png: /wp-content/uploads/2026/04/ps.png
  Gemini_Generated_Image_kpyvqhkpyvqhkpyv-1.png: /wp-content/uploads/2026/04/Gemini_Generated_Image_kpyvqhkpyvqhkpyv-1.png
  Gemini_Generated_Image_kpyvqhkpyvqhkpyv-1-375x209.png: /wp-content/uploads/2026/04/Gemini_Generated_Image_kpyvqhkpyvqhkpyv-1-375x209.png
---

<figure class="wp-block-audio"></figure>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 安全面への配慮</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 構築手順</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> PowerShellスクリプトの設置</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 接続先FTPサーバーの設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 認証情報の暗号化と保存</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> Skillsの生成</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 使い方</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 注意事項</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> Tips</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> DPAPIについて</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_1"><span class="outline__number">6.1.1</span> 特徴</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_2"><span class="outline__number">6.1.2</span> なぜ安全なのか？</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> スキルの例(.github/skills/upload-web-files/SKILL.md)</a></li></ul></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1">はじめに</h2>

こんにちは。GMOグローバルサイン・ホールディングスのCTO室の吉澤です。

<p class="wp-block-paragraph">昨今のWeb開発では、GitHub Actionsなどを用いたCI/CDが当たり前になっていますが、レガシーな環境や共用サーバーなど、<strong>「デプロイ手段がFTPしかない」</strong>というケースに遭遇することも少なくありません。Linux環境であれば <code>.netrc</code>ファイルとアクセス権の設定で自動化することもありますが、Windows環境で標準の<code>ftp.exe</code>では通常、パスワードを平文でファイルに保存する必要があり、また暗号化通信（FTPSなど）にも対応しておらず、セキュリティ面に不安が残ります。</p>

そこで今回は、AI（LLM）との対話を通じて構築した、PowerShellによる安全かつセキュアなFTP自動デプロイ環境の構築方法をご紹介します。

<h2 class="wp-block-heading" id="outline_1__2">安全面への配慮</h2>

自動化において最も懸念されるのが「認証情報の管理」です。Linuxの `.netrc` は非常に便利ですが、パスワードが平文で保存されるため、ファイルが流出した際のリスクがあります。

今回採用したPowerShellの手法では、Windows標準の暗号化技術である**DPAPI**（Data Protection API） を活用します。具体的には、`Export-Clixml`というコマンドレットを使用し、以下の特性を持たせています。

<ul class="wp-block-list">
<li>ユーザー特定の暗号化: 作成したWindowsユーザーアカウント本人しか復号できません。</li>
<li>マシン特定の暗号化: ファイルを別のPCにコピーしても、他のPCでは読み取ることができません。</li>
</ul>

これにより、万が一設定ファイルが外部に漏れたとしても、第三者にパスワードを盗み見られるリスクを極限まで抑えています。

<h2 class="wp-block-heading" id="outline_1__3">構築手順</h2>

下記を実行することで、AIエージェントからFTPサーバーへのアップロードが可能になります。

<ul class="wp-block-list">
<li>PowerShellスクリプトの設置</li>
<li>認証情報の暗号化と保存</li>
<li>接続先FTPサーバーの設定</li>
<li>Skillsの生成</li>
</ul>

<h3 class="wp-block-heading" id="outline_1__3_1">PowerShellスクリプトの設置</h3>

FTPサーバーへのアップロードを行うPowerShellスクリプトをローカルの任意のディレクトリに設置します。スクリプトは下記Gitリポジトリからダウンロードできます。  
[FTPアップロードスクリプト](https://github.com/taro-yoshizawa-gmogshd/powershell-ftp-deploy.git)

<ul class="wp-block-list">
<li>FTPS用のスクリプト: <code>ftps_upload.ps1</code></li>
<li>FTP用のスクリプト: <code>ftp_upload.ps1</code></li>
</ul>

※~~PowerShellのスクリプトの文字コードはShift-JISになります。~~(加筆)BOM付きUTF-8に変更しました

<h3 class="wp-block-heading" id="outline_1__3_2">接続先FTPサーバーの設定</h3>

接続先のFTPサーバー情報を設定ファイル`ftp_settings.json`に記述します。内容は下記です。ファイルはスクリプトと同じディレクトリに設置してください。

<pre class="wp-block-code"><code>{
    "FtpServer": "ftp.example.com"
}</code></pre>

<h3 class="wp-block-heading" id="outline_1__3_3">認証情報の暗号化と保存</h3>

まず、PowerShellを起動します。  
`powershell` とスタートメニューから検索して起動してください。

次に、以下のコマンドを実行してFTPサーバーの認証情報を安全に保存します。  
`Get-Credential | Export-Clixml -Path ".ftp_cred.xml"`

コマンドを実行すると、ユーザー名とパスワードの入力ダイアログが表示されます。FTPの認証情報を入力してください。入力後、同じディレクトリに `ftp_cred.xml` というファイルが生成されます。ファイルにはパスワードが暗号化された状態で保存されており、セキュリティが確保されています。ファイルはスクリプトと同じディレクトリに設置してください。

<div class="wp-block-image">
<figure class="aligncenter size-full"><img alt="" class="wp-image-7984" decoding="async" fetchpriority="high" height="270" src="images/ps.png" width="333"/></figure>
</div>

※  
私の環境だと、ダイアログが表示されない現象が見られました。その時は、Windowsに再ログインすると直りました。

<h3 class="wp-block-heading" id="outline_1__3_4">Skillsの生成</h3>

Webアプリのプロジェクト内にSkillsを設置します。私はAIエージェントにSkillsを生成・設置してもらいました。その際のプロンプトは下記です。

<pre class="wp-block-code"><code>このプロジェクトのディレクトリに置かれたファイルを、PowerShellを使ってアップロードするスキルを作って欲しいです。コマンド例は下記です。
スキルに、隠しファイルはアップロードしないよう、記述してください。

ドキュメントルートの、`index.html`をアップロードする場合:
powershell -ExecutionPolicy Bypass -File "C:Users&lt;YourUsername&gt;DocumentsFTPCodingftps_upload.ps1" -RemoteDir "/" -LocalFile ".index.html"

サブディレクトリ `/assets/img` 内の `sample.jpg` をアップロードする場合:
powershell -ExecutionPolicy Bypass -File "C:Users&lt;YourUsername&gt;DocumentsFTPCodingftps_upload.ps1" -RemoteDir "/assets/img/" -LocalFile ".assetsimgsample.jpg"</code></pre>

※参考として、私の環境で生成されたスキルをTips（後述）に記載します。

<h2 class="wp-block-heading" id="outline_1__4">使い方</h2>

`「～をアップロードして」` といった指示をAIエージェントに与えると、FTPサーバーへのアップロードが自動で行われます。コンテンツを全てアップロードしたり、更新されたファイルのみアップロードする指示も、私の環境(Github Copilot + Codex5.3)では受け付けてくれました。

<h2 class="wp-block-heading" id="outline_1__5">注意事項</h2>

<ul class="wp-block-list">
<li>アップロードされてはならないファイルが無いか、十分にご注意ください。</li>
<li>FTPなので、上書きアップロードされます。</li>
<li>FTPはパスワードが平文で送信されるため、FTPSなどの安全なプロトコルをご利用ください。</li>
</ul>

<h2 class="wp-block-heading" id="outline_1__6">Tips</h2>

<h3 class="wp-block-heading" id="outline_1__6_1">DPAPIについて</h3>

<h4 class="wp-block-heading" id="outline_1__6_1_1">特徴</h4>

DPAPIの最大の特徴は、暗号化・復号するための「鍵（キー）」をユーザーが用意する必要がないことです。代わりに、以下の2つの情報を組み合わせてWindowsが自動的に鍵を生成します。

<ul class="wp-block-list">
<li>現在ログインしているWindowsユーザーのアカウント情報</li>
<li>実行しているPC本体（システム）の情報</li>
</ul>

<h4 class="wp-block-heading" id="outline_1__6_1_2">なぜ安全なのか？</h4>

<ul class="wp-block-list">
<li>ファイルが盗まれても安全<br/>万が一 ftp_cred.xml をUSBメモリなどで盗み出され、別のPCにコピーされたとしても、PC環境が異なるため復号（パスワードの読み取り）ができません。
<ul class="wp-block-list">
<li>ActiveDirectory環境下で移動ユーザープロファイルが有効な場合を除く</li>
</ul>
</li>
<li>同じPCの別のユーザーからも安全<br/>同じPCを使っている別のWindowsユーザー（例えば同僚や家族など）がこのXMLファイルを開こうとしても、ユーザーアカウントが異なるため復号できません。</li>
<li>スクリプト内に「鍵」を書かなくてよい<br/>独自の暗号化方式を使うと「暗号化を解くためのパスワード（鍵）」自体をスクリプト内に書かなければならず、それが漏洩の原因になりがちですが、DPAPIはその弱点を克服しています。</li>
</ul>

<h3 class="wp-block-heading" id="outline_1__6_2">スキルの例(.github/skills/upload-web-files/SKILL.md)</h3>

<pre class="wp-block-code"><code>---
name: upload-web-files
description: "Use when: プロジェクトのファイルをPowerShellでアップロードしたい、FTPアップロードを実行したい、ftps_upload.ps1を使ってファイル送信したい"
---

# Web Files Upload (PowerShell)

このスキルは、プロジェクトのファイルを PowerShell スクリプト経由でアップロードするときに使用します。

## 目的

- ディレクトリ内の対象ファイルを選ぶ
- `ftps_upload.ps1` を使ってアップロードする
- 失敗時に原因を特定しやすい形で実行する

## 前提

- PowerShell が利用可能
- アップロードスクリプトが存在する
    - `C:Users&lt;YourUsername&gt;DocumentsFTPCodingftps_upload.ps1`
- 対象ファイルが存在する

## 手順

1. 対象ファイルがあることを確認する。
2. アップロード先ディレクトリ（例: `/`）を決める。
3. 以下の形式でコマンドを実行する。

`powershell -ExecutionPolicy Bypass -File "C:Users&lt;YourUsername&gt;DocumentsFTPCodingftps_upload.ps1" -RemoteDir "/&lt;dir&gt;/" -LocalFile ".&lt;dir&gt;&lt;filename&gt;"`

## 実行例

`powershell -ExecutionPolicy Bypass -File "C:Users&lt;YourUsername&gt;DocumentsFTPCodingftps_upload.ps1" -RemoteDir "/" -LocalFile ".index.html"`

`powershell -ExecutionPolicy Bypass -File "C:Users&lt;YourUsername&gt;DocumentsFTPCodingftps_upload.ps1" -RemoteDir "/assets/img/" -LocalFile ".assetsimgsample.jpg"`

## 運用ルール

- 既定では `-RemoteDir "/"` を使う。必要時のみ変更する。
- `-LocalFile` は必ず対象ファイルのパスを指定する。
- 隠しファイルはアップロードしない。
    - 先頭が `.` のファイル（例: `.env`）を除外する。
    - Windows の Hidden 属性を持つファイルを除外する。
- ファイル名に空白がある場合は `-LocalFile` の値を必ず二重引用符で囲む。
- 実行前に対象ファイルの存在確認を行う。

## トラブルシュート

- `Cannot find path` が出る場合:
    - カレントディレクトリがプロジェクトルートか確認する。
    - 対象ファイルのパスが正しいか確認する。
- `File not found` が出る場合:
    - `ftps_upload.ps1` の配置場所を確認する。
- 認証エラーが出る場合:
    - `ftps_upload.ps1` 内の接続設定を確認する。</code></pre>

<p class="wp-block-paragraph"></p>
