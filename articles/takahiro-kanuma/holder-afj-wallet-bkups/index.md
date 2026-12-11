---
title: 【Hyperledger Aries】Holder Agent(Wallet)のマスターキー管理とバックアップ&リストアを実装する
published: '2023-05-24'
updated: '2024-11-21'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究をしている開発者の神沼@t_kanumaです。 Holder Agent(Wallet)の運用においては、以下の2つが重要になると考えます。
  マスターキー管理 バックアップ […]
cover: images/eyecatch-dec-id-2-768x432.jpg
thumbnail: images/eyecatch-dec-id-2-375x211.jpg
legacy_images:
  holder-backup-restore.png: /wp-content/uploads/2023/05/holder-backup-restore.png
  holder-backup-restore-1024x248.png: /wp-content/uploads/2023/05/holder-backup-restore-1024x248.png
  eyecatch-dec-id-2-768x432.jpg: /wp-content/uploads/2023/05/eyecatch-dec-id-2-768x432.jpg
  eyecatch-dec-id-2-375x211.jpg: /wp-content/uploads/2023/05/eyecatch-dec-id-2-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究をしている開発者の神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

Holder Agent(Wallet)の運用においては、以下の2つが重要になると考えます。

<ul>
<li>マスターキー管理</li>
<li>バックアップ/リストア</li>
</ul>

この記事では、その一例として、弊社の[ringo](https://tech.gmogshd.com/?s=ringo)がそれぞれに対し行った方式設計と実装について、デモ動画を交えながら共有したいと思います。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 前提</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> マスターキー管理</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 処理方式</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> アプリ実装</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> デモ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1"><span class="outline__number">2.3.1</span> 初回起動時のPINコード登録</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 起動2回目以降の認証</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Walletのバックアップとリストア</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 処理方式</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> アプリ実装</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> バックアップ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> リストア</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> デモ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> 上記No.1のバックアップ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2"><span class="outline__number">3.3.2</span> 上記No.3のリストア</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2_1"><span class="outline__number">3.3.2.1</span> バックアップファイル選択前</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2_2"><span class="outline__number">3.3.2.2</span> 選択中</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2_3"><span class="outline__number">3.3.2.3</span> 選択後</a></li></ul></li></ul></li></ul></li></ul>
</div>

<h2 id="outline_1__1">前提</h2>

これまでのHolder Agentに関する[拙著群](https://tech.gmogshd.com/?s=kanuma+AFJ&cat=3)と同様に

<ul>
<li>Holder Agentの形態は<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-javascript">Aries Framework JavaScript(v0.3.3)</a>を利用して作ったAndroidアプリです。</li>
<li>WalletはAgentと一体化しています、すなわちAndroidデバイスの中に、暗号化されたSQLiteとして実装されています。</li>
</ul>

Agentのソースコードリポジトリは[こちら](https://bitbucket.org/gmogshd-cto-office-ssi/medical-checkup-holder/src/1.4/)をご参照ください。

<h2 id="outline_1__2">マスターキー管理</h2>

<h3 id="outline_1__2_1">処理方式</h3>

WalletのマスターキーはWallet内のコンテンツを暗号化をするためのKEK(Key Encryption Key)になるわけですが、今回の管理の方式は以下の拙著で述べたそれと同じです。

[【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(中編)](/afj-rn-holder-2nd/)

掻い摘んで述べれば、Holderがアプリの初期設定で入力するPINコードとUUIDを元にパスフレーズを生成し、それをAndroid Keystore Systemを使い暗号化した上でSharedPreferencesに保管します。そしてアプリ起動時にパスフレーズをロードしてマスターキーを導出し、Walletと接続する仕組みです。

なお、今回はマスターキーのローテーションは実装していませんが、上記の記事にも書いてある通り、AFJにそのメソッドが用意されています。詳細は記事をご参照ください。

<h3 id="outline_1__2_2">アプリ実装</h3>

<ul>
<li>初期設定でのPINコードとUUIDを基にしたパスフレーズ生成と保管: <a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/medical-checkup-holder/src/1.4/src/screens/SignUp.tsx">SignUp.tsx</a></li>
<li>アプリ起動におけるPINコード認証からのWallet接続: <a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/medical-checkup-holder/src/1.4/src/screens/SignIn.tsx">SignIn.tsx</a></li>
</ul>

<h3 id="outline_1__2_3">デモ</h3>

<h4 id="outline_1__2_3_1">初回起動時のPINコード登録</h4>

<div class="wp-video" style="width: 270px;"></div>

<h3 id="outline_1__2_4">起動2回目以降の認証</h3>

<div class="wp-video" style="width: 270px;"></div>

<h2 id="outline_1__3">Walletのバックアップとリストア</h2>

<h3 id="outline_1__3_1">処理方式</h3>

私はWebサービスへのログインパスワードの管理にAndroidアプリの1Passwordを利用しています。私の運用手法としては、クラウドではなくデバイス内にパスワードを保管し、バックアップファイルを定期的にGoogle Driveにアップしています。そして、スマートフォンの買い替えの際などに、バックアップファイルをインポートしています。

今回、ringoが実装した方式も以下の図のように、上記と同じです。  
バックアップでは、Holderがリストア用パスフレーズを設定した上で、UIからWalletをローカルストレージにエクスポートします。リストアでは、HolderがUIからローカルストレージ上のバックアップファイルを選択しインポートします。

上記のマスターキー管理に記載した記事の中で述べている通り、AFJはIndy SDKを通してWallet(SQLite)を生成します。（正確に言うとv0.3までのAFJです。詳細は[こちら](https://aries.js.org/guides/next/updating/versions/0.3-to-0.4)をご参照ください）Indy SDKが上記の方式のため、そこに依存した形になっています。

[![](images/holder-backup-restore-1024x248.png)](images/holder-backup-restore.png)

Indy SDKのWalletエクスポート/インポートの設計は[こちらのドキュメント](https://hyperledger-indy.readthedocs.io/projects/sdk/en/latest/docs/design/009-wallet-export-import/README.html)に記述されています。

それによれば、エクスポート/インポート機能は以下の特徴を持つと書かれています。

<ul>
<li>Walletはエクスポート時に暗号化される。</li>
<li>パスフレーズからargon2で暗号鍵が生成される。</li>
<li>暗号化のアルゴリズムは、ChaCha20-Poly1305-IETFである。</li>
<li>インポートはWalletが空の状態である時だけ、可能である。</li>
</ul>

Wallet自体は上記のマスターキーにより最初から暗号化されて存在します。この内容から読み取れることは、エクスポートの際に、暗号化されたWalletをさらに暗号化するのではないかと考えます。また、インポートに関する記述から、今回はインポート前に一度既存のWalletを削除する実装にしています。

<h3 id="outline_1__3_2">アプリ実装</h3>

<h4 id="outline_1__3_2_1">バックアップ</h4>

以下、Walletをバックアップするコードの一部です。

<pre><code class="language-typescript line-numbers">const exportConfig: WalletExportImportConfig = {
    path: RNFS.DownloadDirectoryPath + "/wallet.bak",
    key: "YourBackupPassphrase",
};

agent?.wallet.export(exportConfig);
</code></pre>

AFJにWalletをバックアップするためのメソッドが用意されており、エクスポート先のファイルパスと、リストアで入力するパスフレーズをメソッドに渡すと、現在のWalletが出力されます。今回は上記のコードの通り、ファイルパスを固定にしています。詳しい実装は以下をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/medical-checkup-holder/src/1.4/src/screens/WalletExport.tsx">WalletExport.tsx</a></li>
</ul>

<h4 id="outline_1__3_2_2">リストア</h4>

以下、Walletをファイルからリストアするコードの一部です。

<pre><code class="language-typescript line-numbers">// 既存のWalletを削除します。
await agent?.wallet.close();
await agent?.wallet.delete();

// keyは上記の"マスターキー管理"で述べた、マスターキーの導出元となる、PINコードとUUIDから作られるパスフレーズです。
const walletConfig: WalletConfig = {
    id: "rn-holder-wallet",
    key: "YourPassphraseForWallet",
};

// keyはバックアップ時に設定したパスフレーズです。
// backupFilePathは、HolderがUIから選択したバックアップファイルのパスです。
const importConfig: WalletExportImportConfig = {
    path: backupFilePath,
    key: "YourBackupPassphrase",
};

await agent?.wallet.import(walletConfig, importConfig);
</code></pre>

詳しい実装は以下をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/medical-checkup-holder/src/1.4/src/screens/WalletImport.tsx">WalletImport.tsx</a></li>
</ul>

<h3 id="outline_1__3_3">デモ</h3>

完遂したストーリーは以下の通りです。

<ol>
<li>ringoのスマートフォンにて、AgentアプリのUIから、発行済みのVCを保有するWalletをバックアップする。（バックアップファイルはローカルストレージにエクスポートされる。）</li>
<li>バックアップファイルを私に受け渡す。</li>
<li>私のスマートフォンにてAgentアプリをインストールし、UIからバックアップファイルをインポートする。発行済みのVCと、Proof提示履歴が存在することを確認する。</li>
<li>発行済みのVCをVerifierに提示して検証に成功する。</li>
</ol>

<h4 id="outline_1__3_3_1">上記No.1のバックアップ</h4>

<div class="wp-video" style="width: 270px;"></div>

<h4 id="outline_1__3_3_2">上記No.3のリストア</h4>

<h5 id="outline_1__3_3_2_1">バックアップファイル選択前</h5>

<div class="wp-video" style="width: 1140px;"></div>

<h5 id="outline_1__3_3_2_2">選択中</h5>

“ファイルを選択する”ボタンを押下すると、デバイスのファイル一覧が表示されファイルを選択できます。私のデバイス内のプライベートな情報がどうしても写ってしまうため、ここは割愛しています。（また選択後、ファイルパスをUIに表示すればわかりやすかったのですが、できておりません。）

<h5 id="outline_1__3_3_2_3">選択後</h5>

<div class="wp-video" style="width: 1140px;"></div>

無事、バックアップとリストアが成功し、そこから発行済みVCの検証が通るところまでを確認できました。

以上でこの記事を終わります。  
どなたかのお役に立てたならば幸いです。
