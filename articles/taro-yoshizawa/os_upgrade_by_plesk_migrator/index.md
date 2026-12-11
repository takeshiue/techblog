---
title: ALTUSで運用中のテックブログをCentOS7からAlmaLinuxにアップグレード～Plesk Migratorを使ったスムーズな移行～
published: '2024-07-04'
updated: '2026-05-29'
categories:
- infra
summary: はじめに GMOグローバルサイン・ホールディングスの吉澤です。R&Dやホスティングサービスの開発を担当しております。先日、本テックブログのサーバーOS(CentOS7)がEOLを迎える前に、OSのアップグレードを実施しました。アップグレード作
  […]
cover: images/system_update-1-768x432.png
thumbnail: images/system_update-1-375x211.png
legacy_images:
  newhost-1.png: /wp-content/uploads/2024/06/newhost-1.png
  dl-plesk-license-1024x355.png: /wp-content/uploads/2024/06/dl-plesk-license-1024x355.png
  fw-1024x307.png: /wp-content/uploads/2024/06/fw-1024x307.png
  mig-form-1.png: /wp-content/uploads/2024/06/mig-form-1.png
  plesk-version-err.png: /wp-content/uploads/2024/06/plesk-version-err.png
  clear-testdata-1024x402.png: /wp-content/uploads/2024/06/clear-testdata-1024x402.png
  wp-toolkit-1024x710.png: /wp-content/uploads/2024/06/wp-toolkit-1024x710.png
  system_update-1-768x432.png: /wp-content/uploads/2024/07/system_update-1-768x432.png
  system_update-1-375x211.png: /wp-content/uploads/2024/07/system_update-1-375x211.png
---

<figure class="wp-block-audio"></figure>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Pleskについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Plesk Migratorについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 実施環境</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 移行元サーバー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 移行先サーバー</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 作業の概要</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 移行先サーバーの作成</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> 仮想サーバーの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> Pleskライセンスの購入</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> Pleskライセンスの適用</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4"><span class="outline__number">6.4</span> SSHの許可</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_5"><span class="outline__number">6.5</span> Plesk Migrator非対応項目の手動設定</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> テスト移行</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__7_1"><span class="outline__number">7.1</span> 移行元のバックアップ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_2"><span class="outline__number">7.2</span> 移行先のファイアウォール追加</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_3"><span class="outline__number">7.3</span> Plesk Migratorの実行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4"><span class="outline__number">7.4</span> 移行後の動作確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_5"><span class="outline__number">7.5</span> 動作確認の結果</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> 本移行</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__8_1"><span class="outline__number">8.1</span> 移行先のテストデータの削除</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_2"><span class="outline__number">8.2</span> DNSレコードの更新準備</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_3"><span class="outline__number">8.3</span> メンテナンス画面の表示</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_4"><span class="outline__number">8.4</span> 移行元のバックアップ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_5"><span class="outline__number">8.5</span> Plesk Migratorの実行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_6"><span class="outline__number">8.6</span> 移行後の動作確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_7"><span class="outline__number">8.7</span> 移行先のファイアウォール変更</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_8"><span class="outline__number">8.8</span> Aレコードの書き換え</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> 作業を終えて</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスの吉澤です。R&Dやホスティングサービスの開発を担当しております。先日、本テックブログのサーバーOS(CentOS7)がEOLを迎える前に、OSのアップグレードを実施しました。アップグレード作業はPlesk Migratorで簡単に実施できたため、本記事で作業内容をご紹介いたします。

<h2 id="outline_1__2">Pleskについて</h2>

PleskはGUIベースのサーバー管理ツールです。Webサーバーを運用するのに必要な機能は一通り揃っています。主な管理対象は下記になります。

<ul>
<li>メール（スパムフィルタ、メーリングリスト、転送など）</li>
<li>Web（ファイル管理、PHPバージョン管理など）</li>
<li>セキュリティ（ファイアウォール、WAF、SSLなど）</li>
<li>運用関連（サービス管理、自動バックアップ、パッケージ更新、ログなど）</li>
<li>拡張機能(WPToolkit、ウイルスチェックなど)</li>
</ul>

※Pleskのライセンス種別により機能は異なります

詳細は

<a class="wp-editor-md-post-content-link" href="https://altus.gmocloud.com/basic/service/plesk/" title="ALTUSのPlesk紹介">弊社ALTUSのPlesk紹介</a>

をご参照ください。

<h2 id="outline_1__3">Plesk Migratorについて</h2>

Plesk MigratorはPleskの拡張機能で、サーバーの移行ツールです。現在運用中のサーバーから、新しいサーバーに設定やデータを移行できます。主な移行対象は下記となります。

<ul>
<li>Pleskのユーザーアカウント</li>
<li>Webサイトの設定とコンテンツ</li>
<li>データベース</li>
</ul>

移行対象外の設定も存在します。今回の作業では、以下の設定は手動で移行しました。

<ul>
<li>OSのユーザーアカウント</li>
<li>ファイアウオール</li>
<li>IP アドレスによるアクセス制限（Fail2ban）</li>
<li>ウェブアプリケーションファイアウォール（ModSecurity）</li>
<li>IP アクセス制限の管理</li>
</ul>

詳細は

<a class="wp-editor-md-post-content-link" href="https://docs.plesk.com/ja-JP/obsidian/migration-guide/%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB.75496/" title="Pleskの公式ガイド">Pleskの公式ガイド</a>

をご参照ください。

<h2 id="outline_1__4">実施環境</h2>

<h3 id="outline_1__4_1">移行元サーバー</h3>

<ul>
<li>CentOS7.9</li>
<li>Plesk Obsidian v18.0.60</li>
</ul>

<h3 id="outline_1__4_2">移行先サーバー</h3>

<ul>
<li>AlmaLinux 9.4</li>
<li>Plesk Obsidian v18.0.61</li>
</ul>

<h2 id="outline_1__5">作業の概要</h2>

今回は挙動確認のため、テスト移行を実施しました。Plesk Migratorは移行元を稼働したままでも移行可能ですので、テストをお勧めいたします。なお本移行時には、移行中の更新防止のため、一時的にメンテナンス画面を表示しました。

<ul>
<li>移行先サーバーの作成(ALTUS、Plesk)</li>
<li>テスト移行(Plesk)</li>
<li>本移行(Plesk)</li>
</ul>

<h2 id="outline_1__6">移行先サーバーの作成</h2>

<h3 id="outline_1__6_1">仮想サーバーの作成</h3>

ALTUSの設定管理にて、移行元サーバーと同じスペックで仮想サーバーを作成しました。作成手順は

<a class="wp-editor-md-post-content-link" href="https://helpcenter.gmocloud.com/altus/s/article/ch-3444" title="[ALTUS Basic ポータル] 仮想サーバーの作成">[ALTUS Basic ポータル] 仮想サーバーの作成</a>

をご参照ください。

<img alt="" decoding="async" src="images/newhost-1.png"/>

<h3 id="outline_1__6_2">Pleskライセンスの購入</h3>

ALTUSのPleskライセンス管理にて、移行先サーバー用のPleskのライセンス購入します。今回はWordPressの管理も可能な、Plesk×WPパック Backup x Smart Update Plan(10ドメイン) (2,970円/月)を利用しました。ライセンス購入後は操作メニューから、ライセンス(.xml)をダウンロードします。

<img alt="" decoding="async" src="images/dl-plesk-license-1024x355.png"/>

詳細な手順は

<a class="wp-editor-md-post-content-link" href="https://helpcenter.gmocloud.com/altus/s/article/ch-3844" title="[Plesk Obsidian マニュアル] ライセンスの追加（割り当て）">[Plesk Obsidian マニュアル] ライセンスの追加（割り当て）</a>

をご参照ください。

<h3 id="outline_1__6_3">Pleskライセンスの適用</h3>

移行先のPlesk画面にログインして、ライセンスファイルを適用します。適用手順は

<a class="wp-editor-md-post-content-link" href="https://helpcenter.gmocloud.com/altus/s/article/ch-3804" title="[Plesk Obsidian マニュアル] Pleskへアクセス">[Plesk Obsidian マニュアル] Pleskへアクセス</a>

に沿って実行しました。

<h3 id="outline_1__6_4">SSHの許可</h3>

Plesk Migratorは移行先から移行元へSSH接続します。認証方法はパスワード、もしくはSSHキーによる認証をサポートしています。今回、移行元はパスワード認証を許可していないので、

<code>ssh-keygen</code>

コマンドで新しいキーペアを生成しました。移行元への公開鍵の設置は、

<code>ssh-copy-id</code>

コマンドはパスワード認証が必要なため使用できず、手作業で実施しました。各コマンドの詳細は

<a class="wp-editor-md-post-content-link" href="https://docs.plesk.com/ja-JP/obsidian/migration-guide/%E3%82%B5%E3%83%9D%E3%83%BC%E3%83%88%E3%81%95%E3%82%8C%E3%82%8B%E3%83%9B%E3%82%B9%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E3%83%97%E3%83%A9%E3%83%83%E3%83%88%E3%83%95%E3%82%A9%E3%83%BC%E3%83%A0%E3%81%8B%E3%82%89%E7%A7%BB%E8%A1%8C%E3%81%99%E3%82%8B/ssh-%E3%81%AB%E3%82%88%E3%82%8B%E8%AA%8D%E8%A8%BC%EF%BC%88linux%EF%BC%89.77996/" title="SSH による認証（Linux）">SSH による認証（Linux）</a>

をご参照ください。

また、移行元のファイアウォールに、移行先からのSSH接続を許可する必要があります。ファイアウォールはALTUS、Pleskの両方に設定しました。

<h3 id="outline_1__6_5">Plesk Migrator非対応項目の手動設定</h3>

以下の項目はPlesk Migratorの移行対象外のため、手作業にて設定をコピーしました。

<ul>
<li>ファイアウオール</li>
<li>IP アドレスによるアクセス制限（Fail2ban）</li>
<li>ウェブアプリケーションファイアウォール（ModSecurity）</li>
<li>IP アクセス制限の管理</li>
</ul>

<h2 id="outline_1__7">テスト移行</h2>

<h3 id="outline_1__7_1">移行元のバックアップ</h3>

作業ミスの対策として、移行元のPleskでフルバックアップを作成しました。

<h3 id="outline_1__7_2">移行先のファイアウォール追加</h3>

移行先サイトへの不要なアクセスを防止するため、Pleskのファイアウォールにて、wwwへのアクセスを制限しました。

<img alt="" decoding="async" src="images/fw-1024x307.png"/>

<h3 id="outline_1__7_3">Plesk Migratorの実行</h3>

Plesk Migratorの動作確認のため、本移行の前にテスト移行を実施しました。アドレスに移行元のグローバルIP、SSHキーには事前に設置したキーのパスを設定します。開始すると移行先に拡張機能がインストールされていない旨の警告が表示されましたが、不要な拡張のため対応無しで進めています。
詳細な手順は

<a class="wp-editor-md-post-content-link" href="https://docs.plesk.com/ja-JP/obsidian/migration-guide/%E3%82%B5%E3%83%9D%E3%83%BC%E3%83%88%E3%81%95%E3%82%8C%E3%82%8B%E3%83%9B%E3%82%B9%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E3%83%97%E3%83%A9%E3%83%83%E3%83%88%E3%83%95%E3%82%A9%E3%83%BC%E3%83%A0%E3%81%8B%E3%82%89%E7%A7%BB%E8%A1%8C%E3%81%99%E3%82%8B/plesk-%E3%82%A4%E3%83%B3%E3%82%BF%E3%83%BC%E3%83%95%E3%82%A7%E3%83%BC%E3%82%B9%E7%B5%8C%E7%94%B1%E3%81%A7%E7%A7%BB%E8%A1%8C%E3%81%99%E3%82%8B.75721/" title="Plesk インターフェース経由で移行する">Plesk インターフェース経由で移行する</a>

をご参照ください。

<img alt="" decoding="async" src="images/mig-form-1.png"/>

なお、移行先のPleskが移行元より古いバージョンだとエラーとなります。

<img alt="" decoding="async" src="images/plesk-version-err.png"/>

<h3 id="outline_1__7_4">移行後の動作確認</h3>

Pleskのプレビュー機能もありますが、SSL等の動作も確認したかったので、今回はhostsを書き換えてテストしました。Windowsであれば、メモ帳を管理者機能で起動して、

<em>C:WindowsSystem32driversetchosts</em>

に設定を追加することで、移行先を参照できます。hostsファイルはシステムファイルなので、管理者権限が無い場合や、不安な方はプレビュー機能をご利用ください。

設定例

<strong>153.xxx.xxx.xxx tech.gmogshd.com</strong>

<h3 id="outline_1__7_5">動作確認の結果</h3>

動作確認の結果、Webサイトは問題なく移行されていることが確認できました。

<ul>
<li>ビューの目視確認</li>
<li>データベースのダンプファイルの照合(一部システム系は差分あり)</li>
</ul>

<h2 id="outline_1__8">本移行</h2>

<h3 id="outline_1__8_1">移行先のテストデータの削除</h3>

本移行前に、移行先のテストデータを削除します。ウェブサイトを削除すると、Webコンテンツとデータベースが削除されます。

<strong>誤って移行元を削除しないようご注意ください。</strong>

<img alt="" decoding="async" src="images/clear-testdata-1024x402.png"/>

<h3 id="outline_1__8_2">DNSレコードの更新準備</h3>

移行後にAレコードのIPを新サーバーに切り替える必要があります。変更手段とTTLの確認をお勧めします。

<h3 id="outline_1__8_3">メンテナンス画面の表示</h3>

移行作業中にエンドユーザーの書き込みが発生すると取りこぼしてしまうので、移行前にメンテナンス画面を表示しました。

<a class="wp-editor-md-post-content-link" href="https://altus.gmocloud.com/basic/service/plesk/wp_pack/" title="WPパック">WPパック</a>

であれば、Plesk上でメンテナンス画面の表示切替が可能です。

<img alt="" decoding="async" src="images/wp-toolkit-1024x710.png"/>

<h3 id="outline_1__8_4">移行元のバックアップ</h3>

書き込みを止めた状態で、再度バックアップを作成しました。

<h3 id="outline_1__8_5">Plesk Migratorの実行</h3>

テスト時と同様に、移行を実施します。

<h3 id="outline_1__8_6">移行後の動作確認</h3>

こちらもテスト時と同様、hostsを書き換えて検証しました。

<h3 id="outline_1__8_7">移行先のファイアウォール変更</h3>

一般公開のために、wwwへのアクセスを全許可します。

<h3 id="outline_1__8_8">Aレコードの書き換え</h3>

新しいサーバーのグローバルIPをAレコードに設定します。正しく反映されたか、digコマンドで確認できます。反映後はhostsを元に戻し、サイトへのアクセスを確認します。

<pre><code class="line-numbers">$ dig +short @8.8.8.8 tech.gmogshd.com A
153.xxx.xxx.xxx
</code></pre>

<h2 id="outline_1__9">作業を終えて</h2>

Plesk Migratorを利用することで、ほぼGUI上の操作のみでWebサイトが移行できました。移行先でも特に問題は見られず、非常に有用な機能だと実感しました。
最後に宣伝となりますが、弊社はPlesk国内シェアNo.1企業です。Pleskでのサーバー運用をご希望の方は、

<a class="wp-editor-md-post-content-link" href="https://altus.gmocloud.com/" title="弊社ALTUS">弊社ALTUS</a>

をご検討のほど、よろしくお願いいたします！　最後までご覧いただき、ありがとうございました。
