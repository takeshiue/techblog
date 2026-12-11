---
title: Plesk Migratorを使ったスムーズな移行 ~コマンドライン編~
published: '2024-08-28'
updated: '2024-11-28'
categories:
- infra
summary: はじめに GMOグローバルサイン・ホールディングスの宮越です。ホスティングサービスの運用を担当しております。今回はPlesk Migratorを利用したサーバの移行方法をご紹介したいと思います。 本題に入る前に、同じテーマを取り扱った記事に言及させて
  […]
cover: images/system_update-1-768x432.png
thumbnail: images/system_update-1-375x211.png
legacy_images:
  system_update-1-768x432.png: /wp-content/uploads/2024/07/system_update-1-768x432.png
  system_update-1-375x211.png: /wp-content/uploads/2024/07/system_update-1-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> コマンド実行の意義</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 実施環境</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 移行元サーバー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 移行先サーバー</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 作業の概要</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 移行先サーバーの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> Plesk Migrator インストール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 構成ファイル(config.ini)作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> 移行リスト作成・編集</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__8_1"><span class="outline__number">8.1</span> 移行リスト作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_2"><span class="outline__number">8.2</span> 移行リスト編集</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__8_2_1"><span class="outline__number">8.2.1</span> 移行リスト編集例</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> テスト移行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__10"><span class="outline__number">10</span> Plesk Migratorの実行(本移行)</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__10_1"><span class="outline__number">10.1</span> 移行後の事後確認</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__11"><span class="outline__number">11</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスの宮越です。ホスティングサービスの運用を担当しております。今回はPlesk Migratorを利用したサーバの移行方法をご紹介したいと思います。

本題に入る前に、同じテーマを取り扱った記事に言及させてもらいます。  
先日、One Tech BlogのWebサイトをPlesk Migratorで移行した内容の記事を弊社の吉澤より公開いただきました。

<blockquote class="wp-embedded-content" data-secret="HVHUgSmhgv"><p><a href="/os_upgrade_by_plesk_migrator/">ALTUSで運用中のテックブログをCentOS7からAlmaLinuxにアップグレード～Plesk Migratorを使ったスムーズな移行～</a></p></blockquote>

<p></p>

こちらの記事にて既にPlesk Migratorについての基本解説と実行方法が簡潔明瞭に叙述されています。その内容を踏まえ、私のほうからはコマンドライン(CLI)からPlesk Migratorを実行するやり方を紹介いたします。

直感的に操作が可能なWeb UIでの実行と異なり、CLIでの実行には専門性が一層伴われます。そのため、当記事は先日の記事よりも技術者向けの内容となります。

以上ご了承の旨、以降の内容をご参照頂けると幸いです。

<h2 id="outline_1__2">コマンド実行の意義</h2>

どうしてWeb UIで提供されている機能をわざわざCLIで実行するのかを最初に言語化します。  
いくつか考えられますが、今回は以下の二点を強調します。

<ul>
<li>作業の高速化と安全性が確保できる</li>
<li>自動化・スクリプトに応用できる</li>
</ul>

まず一つに、決まったコマンドや手順を予め用意しておくことで移行作業をWebで操作するより速く実行することができます。移行元/移行先のサーバ数やドメイン数が複雑多岐にわたると、Web UIで一つずつ実行するのは大変な手間と手数がかかります。手間と手数がかかれば、操作ミスを起こす可能性も出てきます。あらかじめコマンドを組んでおくことで移行作業をよりスムーズに且つミスなく安全に執り行うことができるようになります。

そして用意したコマンドをスクリプト化して自動化させることができます。スクリプトで実行できるようになれば、大きな業務効率になることはもちろん、ご自身の業務環境や移行計画にマッチした移行を安全に執り行うことが叶います。

<h2 id="outline_1__3">実施環境</h2>

<h3 id="outline_1__3_1">移行元サーバー</h3>

<ul>
<li>CentOS7.9</li>
<li>Plesk Obsidian v18.0.63.2</li>
</ul>

<h3 id="outline_1__3_2">移行先サーバー</h3>

<ul>
<li>AlmaLinux 9.4</li>
<li>Plesk Obsidian v18.0.63.2</li>
</ul>

<h2 id="outline_1__4">作業の概要</h2>

次の工程を行い、CLIでPlesk Migratorを実行します。

<ul>
<li>移行先サーバーの作成(ALTUS、Plesk)</li>
<li>移行先サーバーでPlesk Migratorをインストール</li>
<li>構成ファイル(config.ini)作成</li>
<li>移行リスト作成・編集</li>
<li>テスト移行(Plesk)</li>
<li>本移行(Plesk)</li>
</ul>

<h2 id="outline_1__5">移行先サーバーの作成</h2>

先述の記事内の[移行先サーバーの作成の手順](/os_upgrade_by_plesk_migrator/ "移行先サーバーの作成の手順")を参照ください。移行先の仮想サーバーの作成ならびにライセンスの設定やSSHの許可などを実施します。

<h2 id="outline_1__6">Plesk Migrator インストール</h2>

以降は移行先サーバにroot権限でSSH接続して作業します。  
まずはじめに移行先サーバーにPlesk Migratorがインストールされているかどうかを以下コマンドで確認します。

<pre><code class="language-shell line-numbers">$ plesk bin extension -l | grep migrator
</code></pre>

インストールされていない場合は下記コマンドでインストールを行います。

<pre><code class="language-shell line-numbers">$ plesk bin extension -i panel-migrator
</code></pre>

再度参照コマンドを実行して`panel-migrator - Plesk Migrator`の表示が返ったらOKです。

<h2 id="outline_1__7">構成ファイル(config.ini)作成</h2>

次の構成ファイルを作成します。

<pre><code class="language-text line-numbers">(構成ファイルパス)
/usr/local/psa/var/modules/panel-migrator/conf/config.ini
</code></pre>

このファイルは移行に際して必要な設定やオプション、移行元サーバの情報などを登録するためのファイルになります。plesk migratorは実行時にこのファイルの情報を読み取って、実行者が意図する形で移行を行うという仕組みです。

ファイル作成の方法は問いませんが、今回はcatコマンドを用いた方法を一例として掲載します。

<pre><code class="language-shell line-numbers">$ mkdir -p /usr/local/psa/var/modules/panel-migrator/conf/
$ cat &lt;&lt; EOS &gt; /usr/local/psa/var/modules/panel-migrator/conf/config.ini
[GLOBAL]
skip-log-priority-check = "true"
skip-set-session-directory-permissions = "true"
use-separate-log = "true"
session-dir = "20240823"
source-type = "plesk"
sources = "source"

[plesk]
ip = "172.***.***.***"
os = "unix"

[source]
ip = "172.***.***.***"
session-dir = "/root/migration/plesk-migrator-session/"
os = "unix"
ssh-username = "root"
ssh-auth-type = "key"
ssh-port = "22"
ssh-key = "/root/.ssh/id_rsa"
copy-mail-content: none
copy-web-content: full
EOS
</code></pre>

<h2 id="outline_1__8">移行リスト作成・編集</h2>

<h3 id="outline_1__8_1">移行リスト作成</h3>

以下のコマンドを実行して、移行リストを生成します。  
今回はオプションに`--skip-services-checks`を付けています。一度オプション無しで実行したところ、移行元でftpサービスが動いていない旨のエラーが出て、正常終了しなかったので、オプションを付ける形になりました。  
ftpサービスが不要なのでオプションで無視しましたが、最初はオプションを付けず実行することをお勧めします。なお、以降のplesk-migratorコマンドでも同オプションを付けての実行をしたので、コードブロック内に付記しています。

<pre><code class="language-shell line-numbers">$ /usr/local/psa/admin/sbin/modules/panel-migrator/plesk-migrator generate-migration-list --skip-services-checks
</code></pre>

正常終了すると、次の場所に移行リストファイルが生成されます。

<pre><code class="language-text line-numbers">(保存先ディレクトリ)
/usr/local/psa/var/modules/panel-migrator/sessions/{session-dir(※1)}
</code></pre>

※1: {session-dir}はconfig.iniのsession-dirに対して指定した値となります。

**実行例**

<pre><code class="language-shell line-numbers">$ /usr/local/psa/admin/sbin/modules//panel-migrator/plesk-migrator generate-migration-list --skip-services-checks
[2024-08-23 18:01:59][INFO] Initialize Plesk Migrator
[2024-08-23 18:01:59][INFO] Target Plesk host: 172.**.**.**
[2024-08-23 18:01:59][INFO] Source Plesk 'source' host: 172.**.**.**
[2024-08-23 18:01:59][INFO] Target Plesk host: 172.**.**.**
[2024-08-23 18:01:59][INFO] START: Check connections
[2024-08-23 18:02:01][INFO] FINISH: Check connections
[2024-08-23 18:02:01][INFO] Check migration compatibility of source and target Plesk versions
[2024-08-23 18:02:01][INFO] Check that all required components are installed on source Plesk
[2024-08-23 18:02:01][INFO] START: Fetch basic information about resellers, clients and domains data from source servers
[2024-08-23 18:02:01][INFO] Deploy migration agent to '172.**.**.**'
[2024-08-23 18:02:02][INFO] Create source shallow dump.
[2024-08-23 18:02:04][INFO] FINISH: Fetch basic information about resellers, clients and domains data from source servers
[2024-08-23 18:02:04][INFO] START: Generate migration list file
[2024-08-23 18:02:04][INFO] Checking, if webspaces exist in the target panel
[2024-08-23 18:02:04][INFO] Browsing service templates which could be used for migration
[2024-08-23 18:02:04][INFO] Migration list file template is saved to '/usr/local/psa/var/modules/panel-migrator/sessions/20240823/migration-list'
[2024-08-23 18:02:04][INFO] FINISH: Generate migration list file
[2024-08-23 18:02:04][INFO] Perform final clean up

$ ll /usr/local/psa/var/modules/panel-migrator/sessions/20240823/migration-list 
-rw-rw---- 1 root psaadm 947 Aug 23 18:02 /usr/local/psa/var/modules/panel-migrator/sessions/20240823/migration-list
</code></pre>

<h3 id="outline_1__8_2">移行リスト編集</h3>

以下のケースに該当する場合は移行リストの内容を編集する必要があります。

<pre><code class="language-text line-numbers">・移行対象外にしたいドメインがある場合
・移行対象のオブジェクトのサービスプランを変更、追加したい場合
</code></pre>

移行リストには移行元のオブジェクト(ドメイン, 契約, サービスプランetc)がすべて登録されてしまいます。移行元サーバのすべてを移行対象にするのであれば問題ないです。しかし、今その時点では移行させたくないものがあれば、事前に移行リストからコメントアウトもしくは削除しておく必要があります。

また、あるドメインは移行先では移行元と異なるサービスプランを割当てたい場合は移行リストから設定することが可能です。サービスプランというのは平たく言うと、そのドメインや契約に割り当てられるディスク容量やパーミッション(管理者が管理できる範囲)に関する設定です。移行先ではより高位のプランに変更したいなどの要件があれば、編集しておく必要があります。

<h4 id="outline_1__8_2_1">移行リスト編集例</h4>

example2.comを移行対象外するためにコメントアウトしました。

<pre><code class="language-shell line-numbers">        Plan: Unlimited
            example1.com
            # example2.com ←この行を編集
</code></pre>

<h2 id="outline_1__9">テスト移行</h2>

Plesk Migratorの動作確認のため、以下コマンドで本移行の前にテスト移行を実施します。移行元/移行先とでアプリのバージョン差異があるなどの問題が存在する場合は警告が発せられます。私が実行した際は移行先のPHPのバージョンが移行元よりも古いという警告をされました。

<pre><code class="language-shell line-numbers">$ /usr/local/psa/admin/sbin/modules/panel-migrator/plesk-migrator check --skip-services-checks

# 実行結果例(一部)
Detected potential issues
|- warning: The PHP handler 8.3 FPM application (id=plesk-php83-fpm) is not available on the destination server. Instead, Plesk will use the following PHP handler: 8.2.22 FPM application served by Apache (id=plesk-php82-fpm).
|  
|  Affected subscriptions:
|  - example1.com

</code></pre>

<h2 id="outline_1__10">Plesk Migratorの実行(本移行)</h2>

以上で移行に向けた下準備は整いました。下記コマンドでPlesk Migratorを起動し、移行を開始させます。

<pre><code class="language-shell line-numbers">$ /usr/local/psa/admin/sbin/modules/panel-migrator/plesk-migrator transfer-accounts --skip-services-checks

# 実行結果(一部)
      The PHP handler 8.3 FPM application served by Apache (id=plesk-php83-fpm) is not available. Instead, Plesk will use 8.2.22 FPM application served by Apache (id=plesk-php82-fpm) for the following websites: example1.com

[2024-08-23 19:04:22][INFO] The report was saved into the file /usr/local/psa/var/modules/panel-migrator/sessions/20240823/accounts_report_tree.2024.08.23.19.04.22
[2024-08-23 19:04:22][INFO] ******************** Summary ********************
[2024-08-23 19:04:22][INFO] Operation finished successfully for 1 out of 1 subscriptions
To verify that the transfer completed correctly, run 'plesk-migrator test-all config.ini'.
This command will check the operation of web, mail, DNS, database, FTP/SSH/RDP services for each transferred domain.

</code></pre>

テスト実行時と同じ警告が出ましたが、正常に移行できました。

<h3 id="outline_1__10_1">移行後の事後確認</h3>

当記事はCLIでのPlesk Migratorの実行方法のみを扱うものなので、事後確認は最低限ドメインが移行されたかどうかだけを確認するにとどめます。

<pre><code class="language-shell line-numbers">$ plesk bin domain -l
</code></pre>

移行後の動作確認としては、DNSレコードの更新やWebサイトの動作チェック、ファイアウォールの設定等々が必要です。  
それらの点についても、[GUIでの移行を紹介した記事](/os_upgrade_by_plesk_migrator/ "GUIでの移行を紹介した記事")の内容をご参照頂けると幸いです。

<h2 id="outline_1__11">おわりに</h2>

今回はCLIでのPlesk Migratorの基本的な使い方をご紹介させていただきました。サーバー運用を続けると、OSやアプリケーションのサポート切れでどうしてもサーバー移行を行わなければいけないときが来ます。Plesk Migratorは移行を容易に行ってくれる非常に有用な機能です。GUI上での直感的な操作で使用できることは言わずもがな、CLIでも比較的容易に使用できます。今回紹介した方法をスクリプトなどに応用させることで、大規模かつ複雑な移行要件にも対応することが可能です。

最後に宣伝となりますが、弊社はPlesk国内シェアNo.1企業です。Pleskでのサーバー運用をご希望の方は、[弊社ALTUS](https://altus.gmocloud.com/ "弊社ALTUS")をご検討のほど、よろしくお願いいたします！最後までご覧いただき、ありがとうございました。
