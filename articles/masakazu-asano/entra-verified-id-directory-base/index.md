---
title: Entra Verified IDでAzure Active Directory(Azure AD)の社員情報をVerifiable Credentialとして発行する
published: '2023-01-12'
updated: '2024-06-27'
categories:
- decentralized-identity
summary: はじめに こんにちは。CTO室のringoです。 今年の8月にプレビュー版として提供されていたMicrosoftのAzure Active Directory Verifiable Credentialsが、Microsoft
  Entra Verif […]
cover: images/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB-768x440.png
thumbnail: images/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB-375x215.png
legacy_images:
  wp_editor_md_7c2f77e5e802e621bdeb30802f366bc8.jpg: /wp-content/uploads/2022/10/wp_editor_md_7c2f77e5e802e621bdeb30802f366bc8.jpg
  verifiable-credentials-architecture.png: /wp-content/uploads/2022/10/verifiable-credentials-architecture.png
  VC発行検証アプリアーキテクチャ3.png: /wp-content/uploads/2023/01/VC%E7%99%BA%E8%A1%8C%E6%A4%9C%E8%A8%BC%E3%82%A2%E3%83%97%E3%83%AA%E3%82%A2%E3%83%BC%E3%82%AD%E3%83%86%E3%82%AF%E3%83%81%E3%83%A33.png
  addsecret.png: /wp-content/uploads/2022/10/addsecret.png
  addsecret-1024x462.png: /wp-content/uploads/2022/10/addsecret-1024x462.png
  addapp.png: /wp-content/uploads/2022/10/addapp.png
  addapp-1024x504.png: /wp-content/uploads/2022/10/addapp-1024x504.png
  addvc1-1.png: /wp-content/uploads/2022/10/addvc1-1.png
  addvc1-1-1024x608.png: /wp-content/uploads/2022/10/addvc1-1-1024x608.png
  addvc2.png: /wp-content/uploads/2022/10/addvc2.png
  addvc.png: /wp-content/uploads/2022/10/addvc.png
  addvc-1024x780.png: /wp-content/uploads/2022/10/addvc-1024x780.png
  addvc3.png: /wp-content/uploads/2022/10/addvc3.png
  verifiedemployee1.png: /wp-content/uploads/2022/10/verifiedemployee1.png
  verifiedemployee1-1024x568.png: /wp-content/uploads/2022/10/verifiedemployee1-1024x568.png
  azuread1.png: /wp-content/uploads/2022/10/azuread1.png
  user.png: /wp-content/uploads/2022/10/user.png
  edituser.png: /wp-content/uploads/2022/10/edituser.png
  IMG_1520.png: /wp-content/uploads/2022/10/IMG_1520.png
  IMG_1525.png: /wp-content/uploads/2022/10/IMG_1525.png
  demopage.png: /wp-content/uploads/2022/10/demopage.png
  demopageQR.png: /wp-content/uploads/2022/10/demopageQR.png
  authentifcator1.png: /wp-content/uploads/2022/10/authentifcator1.png
  IMG_1531-576x1024.png: /wp-content/uploads/2022/10/IMG_1531-576x1024.png
  IMG_1532-576x1024.png: /wp-content/uploads/2022/10/IMG_1532-576x1024.png
  verify.png: /wp-content/uploads/2022/10/verify.png
  authenticator2.png: /wp-content/uploads/2022/10/authenticator2.png
  verifypage.png: /wp-content/uploads/2022/10/verifypage.png
  IMG_1536.png: /wp-content/uploads/2022/10/IMG_1536.png
  revoke.png: /wp-content/uploads/2022/10/revoke.png
  revoke-1024x441.png: /wp-content/uploads/2022/10/revoke-1024x441.png
  IMG_1537-576x1024.png: /wp-content/uploads/2022/10/IMG_1537-576x1024.png
  サムネイル-768x440.png: /wp-content/uploads/2022/10/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB-768x440.png
  サムネイル-375x215.png: /wp-content/uploads/2022/10/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB-375x215.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Entra Verified IDの概要</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> Entra Verified IDについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> Entra Verified IDの構成要素</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 想定するシナリオ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> VC発行検証システムの構成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> VCの発行および検証フロー</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> 発行フロー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> 検証フロー</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> VC発行検証システムのセットアップ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> セットアップに必要なモノ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> Azure ADテナントの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> アプリケーションへクライアントシークレットを登録する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4"><span class="outline__number">6.4</span> VCの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_5"><span class="outline__number">6.5</span> VC発行検証アプリの用意</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_5_1"><span class="outline__number">6.5.1</span> 構成設定ファイルの修正</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> シナリオを実行する</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__7_1"><span class="outline__number">7.1</span> ① Azure ADへ社員の情報を登録する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_2"><span class="outline__number">7.2</span> ② Authenticatorのセットアップ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_3"><span class="outline__number">7.3</span> ③ VCの発行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4"><span class="outline__number">7.4</span> ④ VCの検証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_5"><span class="outline__number">7.5</span> ⑤ VCの失効</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。CTO室のringoです。

今年の8月にプレビュー版として提供されていたMicrosoftのAzure Active Directory Verifiable Credentialsが、Microsoft Entra Verified IDとしてGAしました。  
この記事ではEntra Verified IDのサービスを使用してVerifiable Credential(検証可能な資格情報、以降VCと呼ぶ)の発行検証システムを構築し、その発行から検証、失効までの流れを試したことについて書きます。

Entra Verified IDについてはMicrosoftが公開している以下の概要とチュートリアルに目を通してもらえると本記事について理解がしやすいと思います。  
[Microsoft Entra Verified ID の概要](https://learn.microsoft.com/ja-jp/azure/active-directory/verifiable-credentials/decentralized-identifier-overview)  
[検証可能な資格情報のスタート ガイド](https://learn.microsoft.com/ja-jp/azure/active-directory/verifiable-credentials/verifiable-credentials-configure-tenant)

上記のチュートリアルではEntra Verified IDを使用するためのセットアップ方法と、サンプルプログラムを動かしてVCの発行と検証を行う方法について書いています。  
サンプルプログラムではVCに載せる情報をハードコードしていましたが、この記事では架空の会社が社員に対してVCを発行する。というシナリオを想定して試しました。

以降、VCモデルやトラストトライアングルと呼ばれる、VCのやり取りにおいて基本になるモデルの理解を前提にしています。参考資料として以下をご参照ください。  
[SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]](/ssi-poc-agify/)

<h2 id="outline_1__2">Entra Verified IDの概要</h2>

<h3 id="outline_1__2_1">Entra Verified IDについて</h3>

[![](images/wp_editor_md_7c2f77e5e802e621bdeb30802f366bc8.jpg)](images/wp_editor_md_7c2f77e5e802e621bdeb30802f366bc8.jpg)  
[Introduction to Microsoft Entra Verified ID](https://learn.microsoft.com/en-us/azure/active-directory/verifiable-credentials/decentralized-identifier-overview)より

Entra Verified IDがどんなサービスかざっくり説明すると、VC発行および検証のAPIを提供するプラットフォームです。IssuerとVerifierは、APIを使用することで自前のアプリケーションやサービスにカスタマイズされたVCの発行、およびVCの検証を簡単に組み込むことができます。

上の図はMicrosoftの実装による分散型ID(Decentralized Identity)がどのような構成要素で構築されているかを示す図です。この図の中でEntra Verified IDがどの部分かというと、右下のAzure AD Verifiable Credential APIになります。  
中心にいるUsersがVCモデルのHolderとなり、Microsoft Authenticator AppがHolderのAgentです。下のTrust SystemはDIDとDID Documentを保管するシステムで、Entra Verified IDではdid:ionとdid:webメソッドをサポートしています。

そのほかのEntra Verified IDがサポートしている標準については以下のページで確認することができます。  
[Microsoft Entra 確認済み ID でサポートされている標準](https://learn.microsoft.com/ja-jp/azure/active-directory/verifiable-credentials/verifiable-credentials-standards)

<h3 id="outline_1__2_2">Entra Verified IDの構成要素</h3>

Entra Verified IDは次の図に示すコンポーネントによって構成されています。

[![](images/verifiable-credentials-architecture.png)](images/verifiable-credentials-architecture.png)  
[Tutorial – Configure your tenant for Microsoft Entra Verified ID](https://learn.microsoft.com/en-us/azure/active-directory/verifiable-credentials/verifiable-credentials-configure-tenant) より

図中左の“Your Application”はEntra Verified IDを扱うアプリケーションで、IssuerおよびVerifierが自前で用意するものです。  
このアプリケーションはAzure ADに登録され、アクセストークンを用いてAPIへアクセスすることができます。  
Azure AD verifiable credentialsはVCの発行や検証のAPIの提供や、Trust SystemへのDIDのプロビジョニングを行います。  
Azure Key-VaultはVCへ署名する秘密鍵の管理とVCへの署名をします。

<h2 id="outline_1__3">想定するシナリオ</h2>

今回想定するシナリオは架空のMalus社が新入社員のTaroさんに、社内サービスの認証に使うVCを発行し、その提示に際し検証するというものです。VCモデルにあてはめるとHolderはTaroさん、IssuerおよびVerifierはMalus社です。  
Malus社は、IssuerおよびVerifierのAgentとしてEntra Verified IDを使用したVC発行検証アプリを構築しており、社員の情報をAzure ADで管理しています。このVC発行検証アプリが前述の“Your Application”に該当します。ポイントとして今回のシナリオでは、発行および検証フローのトリガーを引くのはMalus社の既存社員（つまりはIssuer/Verifier）ではなくHolderであるTaroさんであるという設計にしています。そのために、このVC発行検証アプリが表示する画面はTaroさんが操作するものです。（システム的な発行および検証フローは後述します。）  
Malus社とTaroさんが行うのは次のシナリオです。

<ol>
<li>Azure ADへ社員情報の登録<br/>
人事部員がMalus社の新入社員であるTaroさんの情報をAzure ADへ登録します。</li>
<li>Authenticatorのセットアップ<br/>
TaroさんはVCを受け取るためのWalletとしてAuthenticatorを自分のスマホへインストールします。そしてAuthenticator上で①で登録したAzure ADアカウントへログインします。</li>
<li>VCの発行<br/>
TaroさんはVC発行検証アプリとAuthenticatorを操作します。その結果としてEntra Verified IDがAuthenticatorにVCを発行します。VCには①で登録された社員情報が記載されます。</li>
<li>VCの検証<br/>
TaroさんMalus社の社内サービスにアクセスしたいとします。このとき、そのサービスからMalus社が発行したVCを提出するように求められます。TaroさんはVC発行検証アプリとAuthenticatorを操作し、自身のVCを提出します。そしてEntra Verified IDがその検証をします。</li>
<li>VCの失効<br/>
TaroさんがMalus社から退職したとします。そのときMalus社の人事部員は発行したVCを失効しなければなりません。人事部員はAzureポータル上からTaroさんのVCを失効します。</li>
</ol>

この記事では上記のシナリオを実現するためにVC発行検証システムを構築し、Azure ADに登録された社員情報を基にAuthenticatorへVCを発行します。そして発行されたVCの検証および失効について動作を確認します。

<h2 id="outline_1__4">VC発行検証システムの構成</h2>

[![](images/VC%E7%99%BA%E8%A1%8C%E6%A4%9C%E8%A8%BC%E3%82%A2%E3%83%97%E3%83%AA%E3%82%A2%E3%83%BC%E3%82%AD%E3%83%86%E3%82%AF%E3%83%81%E3%83%A33.png)](images/VC%E7%99%BA%E8%A1%8C%E6%A4%9C%E8%A8%BC%E3%82%A2%E3%83%97%E3%83%AA%E3%82%A2%E3%83%BC%E3%82%AD%E3%83%86%E3%82%AF%E3%83%81%E3%83%A33.png)

構築するVC発行検証システムの全体像について説明します。  
VC発行検証アプリはMicrosoftが配布しているサンプルアプリをダウンロードしローカルPC内で動かします。このアプリはNode.jsのWebフレームワークであるExpressを使用したWebアプリケーションであり、以下の3つの機能を持ちます。

<ol>
<li>Holderに対する以下の画面の表示
<ul>
<li>後述する発行および検証フローを開始するための画面</li>
<li>VCを発行、検証するためのQRコードを表示する画面</li>
</ul>
</li>
<li>Request Service REST APIへのアクセス</li>
<li>後述するEntra Verified IDからのコールバックの受け取り</li>
</ol>

ngrokはローカルのネットワークへ外部からアクセスするために使用します。これはEntra Verified IDからコールバックを受け取るためです。このコールバックはVC発行および検証のステータスをVC発行検証アプリに通知します。例えばVCの発行であればHolderがVCの受け取りを完了したことが通知されます。  
Trust SystemはEntra Verified IDとAuthenticatorが、DIDの登録と問い合わせに使うもので開発者は触れません。  
なお、上記のシナリオ上で便宜的に登場させた、VC発行検証アプリの背後に存在するべき社内サービスと、そこにおける認証のついては、動作確認では登場しません。ご了承ください。

<h2 id="outline_1__5">VCの発行および検証フロー</h2>

<h3 id="outline_1__5_1">発行フロー</h3>

本記事でのVC発行検証システムの発行フローは以下の順序で行われます。

<ol>
<li>TaroさんはVC発行検証アプリの画面にて発行フローを開始するボタンを押下する。</li>
<li>VC発行検証アプリはVerified IDにVC発行要求をリクエストする。</li>
<li>Verified IDからVCの発行を開始するためのリンクがレスポンスとして返却されるため、VC発行検証アプリはQRコードとして画面に表示する。</li>
<li>TaroさんはAuthenticatorでQRコードを読み取る。</li>
<li>AuthenticatorはIssuerのDIDを検証するためにTrust Systemへ問い合わせる。</li>
<li>Authenticator上でAzure ADへログインが求められるので、TaroさんはMalus社のAzure ADへログインする。</li>
<li>AuthenticatorはAzure ADへのログインが完了すると、Azure ADからTaroさんの社員情報のクレームが含まれるIDトークンを取得しVerified IDへ渡す。</li>
<li>Verified IDはIDトークンをもとにAuthenticatorへVCを発行する。</li>
<li>VC発行検証アプリはVerified IDからコールバックを受け取ることでVCの発行のステータスを確認する。</li>
</ol>

ここでのポイントは3つです。

<ol>
<li>VC発行検証アプリとAuthenticatorは直接通信をしないことです。VC発行検証アプリはVerified IDからのコールバックのみで発行したVCのステータスを知ることができます。</li>
<li>VCを発行する際にHolderにAuthenticator上でAzure ADへのログインを求めます。これはAzure ADに登録されたHolderの情報を取得してVCへ載せるための処理です。</li>
<li>前述した通り、今回の設計ではIssuerおよびVerifierであるMalus社の既存社員はフローに介在しません。セットアップしたVC発行検証アプリとVerified IDが処理を代理します。<br/>
<!---
5.1.5. に書かれてる方法で、ユースケースとして
Appendix D.5に書かれている。
---></li>
</ol>

<h3 id="outline_1__5_2">検証フロー</h3>

検証フローの順序です。1~5の手順は発行フローとほぼ同じですが、6以降の検証部分が異なります。

<ol>
<li>TaroさんはVC発行検証アプリの画面にて検証フローを開始するボタンを押下する。</li>
<li>VC発行検証アプリはVerified IDにVC検証要求をリクエストする。</li>
<li>Verified IDからVCの検証を開始するためのリンクがレスポンスとして返却されるため、VC発行検証アプリはQRコードとして画面に表示する。</li>
<li>TaroさんはAuthenticatorでQRコードを読み取る。</li>
<li>AuthenticatorはVerifierのDIDを検証するためにTrust Systemへ問い合わせる。</li>
<li>Malus社が発行したVCの提出が求められるので、TaroさんはAuthenticator上で提出するVCを選択する。</li>
<li>Verified IDはAuthenticatorから提出されたVCを検証する。</li>
<li>AuthenticatorはVerified IDから検証結果を受け取る。</li>
<li>VC発行検証アプリはVerified IDから検証結果と提出されたVCの内容が含まれたコールバックを受け取る。</li>
</ol>

検証フローのポイントも、発行フローのそれと同様です。  
Verified ID では指定されたIssuerから発行されたVCであるか、失効していないか、有効期限内であるかを見てVCの有効性を判断し、検証結果をVC検証要求を出したアプリケーションに返します。

<h2 id="outline_1__6">VC発行検証システムのセットアップ</h2>

ここからは手を動かして、前述のシナリオ/処理フローを実現していきます。  
その実行の前に、まずは環境をセットアップします。

<h3 id="outline_1__6_1">セットアップに必要なモノ</h3>

<ul>
<li>Azureアカウント<br/>
この記事で試すことはすべて無料で試すことができます。</li>
<li>NodeJSの実行環境<br/>
VC発行検証アプリを動作させるのに使用します。</li>
<li>ngrok<br/>
ローカルネットワークを外部へ公開するために使用します。<br/>
実験的に使用するので本番での利用はお控えください。</li>
<li>Microsoft Authenticator アプリ<br/>
HolderがVCを受け取るときに使用するスマホアプリです。<br/>
この記事ではiOS版を使用しています。</li>
</ul>

<h3 id="outline_1__6_2">Azure ADテナントの作成</h3>

[チュートリアル – Microsoft Entra 確認済み ID 用にテナントを構成する – Microsoft Entra](https://learn.microsoft.com/ja-jp/azure/active-directory/verifiable-credentials/verifiable-credentials-configure-tenant)  
上記のチュートリアルを参考にしてVerified IDを使用するためのテナントを作成します。このチュートリアルでは次の方法について説明があります。

<ul>
<li>Verified ID用のKey Vaultの作成</li>
<li>Verified IDサービスの設定</li>
<li>アプリケーションをAzure ADに登録</li>
<li>Verified IDのAPIへアクセスするためのアクセストークンを取得するためのアクセス許可の設定</li>
</ul>

ここで登録するアプリケーションが本記事でのVC発行検証アプリになります。

サービスエンドポイントの構成についての補足説明です。  
ドメインを登録する箇所がありますが、テストとして使用する分にはドメインを登録しなくてもVerified IDを使用することはできます。  
これはDNSの仕組みを用いてIssuerを信頼する方法で[Well Known DID Configuration](https://identity.foundation/.well-known/resources/did-configuration/)として定められています。  
ドメインを登録しなかった場合Holderに対して未検証なドメインとして表示されます。  
参考：[ドメインを分散識別子 (DID) にリンクする](https://learn.microsoft.com/ja-jp/azure/active-directory/verifiable-credentials/how-to-dnsbind)

<h3 id="outline_1__6_3">アプリケーションへクライアントシークレットを登録する</h3>

VC発行検証アプリからVerified IDのAPIにアクセスするため、Azure ADに登録したアプリケーションにシークレットを登録します。

[![](images/addsecret-1024x462.png)](images/addsecret.png)

Azure ADからアプリの登録を選択し、作成したアプリケーションを選択します。  
”証明書とシークレット”を選択し”新しいクライアントシークレット”を選択します。説明にクライアントシークレットの説明を入力し追加を選択します。  
クライアントシークレットが追加されポータル上にシークレットの値が表示されます。  
ここで登録したシークレットは1度しか表示されないため、忘れずメモしてください。

[![](images/addapp-1024x504.png)](images/addapp.png)

アプリケーションIDも必要になるので画像の赤枠で囲った部分の値をメモしておきます。

<h3 id="outline_1__6_4">VCの作成</h3>

VC発行検証システムで発行するVCのセットアップを行います。Verified IDを使用してAuthenticatorにVCを発行するにはAzureポータル上で、どんなVCを発行するかあらかじめ登録する必要があります。登録するのはVCのひな型のようなもので、発行するVCのタイトルやVCに載せるスキーマを定義します。

[![](images/addvc1-1-1024x608.png)](images/addvc1-1.png)

Azureのサービスから確認済みIDを選択し”資格情報の作成”を選びます。

[![](images/addvc2.png)](images/addvc2.png)

”検証済み従業員”にチェックが入っていることを確認して次へを選択します。

[![](images/addvc-1024x780.png)](images/addvc.png)

発行するVCのカラーとロゴを決める画面が表示されるので入力します。  
今回はAzure Blob StorageにアップロードしたアイコンのURLを指定しました。テキストの色・背景色はお好みで大丈夫です。

ここでVCのスキーマ定義を設定することができるのですが、今回使用するAzure ADベースのVC発行方法ではスキーマの定義は自動的に設定されます。

作成をクリックすると資格情報の一覧にVerified employeeが追加されます。

[![](images/addvc3.png)](images/addvc3.png)

追加されたVerified employeeを選択すると追加されたVCの詳細が確認できます。

[![](images/verifiedemployee1-1024x568.png)](images/verifiedemployee1.png)

下部に表示されるマニフェストURLがVCを発行するときに必要になるのでメモしてください。

<h3 id="outline_1__6_5">VC発行検証アプリの用意</h3>

VC発行検証アプリはMicrosoftがGitHub上で公開しているサンプルプログラムを使用します。  
[Azure-Samples/active-directory-verifiable-credentials-node](https://github.com/Azure-Samples/active-directory-verifiable-credentials-node)  
Verified IDを利用するサンプルはいくつかのプログラミング言語のプロジェクトが公開されているのですが、本記事ではNodeJS版を使用します。  
[Verifiable Credentials Code Samples](https://github.com/Azure-Samples/active-directory-verifiable-credentials)

<h4 id="outline_1__6_5_1">構成設定ファイルの修正</h4>

修正する構成設定ファイルは以下の3つです。

<ol>
<li>1-node-api-idtokenhint/config.json</li>
<li>issuance_request_config.json</li>
<li>presentation_request_config.json</li>
</ol>

まず自分の環境に合わせて1-node-api-idtokenhintフォルダ内のconfig.jsonを編集します。  
azTenantIdにはAzure ADのテナントIDを入力します。テナントIDはポータル上で確認できます。  
azClientIdとazClientSecretには”アプリケーションへクライアントシークレットを登録する”でメモした値を入力します。  
CredentialManifestはVCの作成でメモしたマニフェストURLを入力します。  
IssuerAuthorityとVerifierAuthorityは確認済みIDの組織の設定から確認できるDIDを入力します。これはVC発行検証アプリが発行と検証の両方を行うためです。

次にVerify Employee型のVCを発行するようにissuance\_request\_config.jsonを変更します。

<pre><code class="language-Diff line-numbers">- "type": "VerifiedCredentialExpert",
+ "type": "VerifiedEmployee",
- "pin": {
-    "value": "123456",
-    "length": 4
-  },
-  "claims": {
-    "given_name": "FIRSTNAME",
-    "family_name": "LASTNAME"
-  }
</code></pre>

VCのtypeをVerifiedEmployeeに変更することと、pinとclaimsの項目を削除します。

最後にpresentation\_request\_config.jsonを開き以下のように変更します。

<pre><code class="language-Diff line-numbers">-  "type": "VerifiedCredentialExpert",
+  "type": "VerifiedEmployee",
</code></pre>

ここまででVC発行検証システムのセットアップができました。

<h2 id="outline_1__7">シナリオを実行する</h2>

ここからは想定するシナリオの番号に従ってMalus社とTaroさんの立場で作業を行います。

<h3 id="outline_1__7_1">① Azure ADへ社員の情報を登録する</h3>

この章ではAzure ADへの社員情報の登録について説明します。  
新しいユーザーから新しいユーザーの作成をクリックします。

[![](images/azuread1.png)](images/azuread1.png)

ユーザー名とユーザーIDを入力してユーザーを作成します。  
ユーザーがAzure ADに追加されたらユーザー名をクリックしてプロパティの編集を選択し役職とメールアドレスを追加します。

[![](images/user.png)](images/user.png)　　[![](images/edituser.png)](images/edituser.png)

ここで追加した情報がこれから発行するVCに追加される情報になります。

<h3 id="outline_1__7_2">② Authenticatorのセットアップ</h3>

VC発行検証アプリからVCを受け取るためのAuthenticatorのセットアップについて説明します。  
TaroさんのアカウントをAzure ADへ追加したので、Authenticatorをスマホにインストールし作成したアカウントでログインします。

![](images/IMG_1520.png)

Authenticatorの右上の＋マークを選択し、アカウントを追加から”職場または学校アカウント”を選択します。画像のようなポップアップが表示されるのでサインインを選択します。  
Authenticatorでログインしたあと、ブラウザーが表示されるので再度ログインします。

![](images/IMG_1525.png)

AuthenticatorにTaroさんのアカウントが追加されたらAuthenticatorのセットアップは完了です。

<h3 id="outline_1__7_3">③ VCの発行</h3>

VC発行検証アプリでVCを発行する方法について説明します。  
1-node-api-idtokenhintのフォルダに移動し、以下のコマンドでVC発行検証アプリを起動させます。

<pre><code class="language-powershell line-numbers">npm install
run.cmd
</code></pre>

ngrokを起動し、ローカルネットワークへ外部からアクセスできるようにします。

<pre><code class="language-powershell line-numbers">ngrok http 8080
</code></pre>

ngrokで公開されたURLへアクセスすると、次のHolderが発行/検証フローを開始する画面が表示されます。

[![](images/demopage.png)](images/demopage.png)

左側の”GET CREDENTIAL”をクリックするとQRコードが表示されます。  
発行フローの①～③が行われていることになります。

[![](images/demopageQR.png)](images/demopageQR.png)

表示されたQRコードをAuthenticatorで読み取ります。

![](images/authentifcator1.png)

発行元のAzure ADへログインが求められるので、先程作成したユーザーでログインすると、追加ボタンが選択できるようになります。  
追加をタップするとVCが発行され、Authenticatorの検証済みIDの欄にVCが追加されました。

![](images/IMG_1531-576x1024.png)　![](images/IMG_1532-576x1024.png)

発行されたVCを選択すると詳細を確認することができます。  
詳細には①で追加したユーザーの詳細が表示されています。

<h3 id="outline_1__7_4">④ VCの検証</h3>

VC発行検証アプリでVCを検証する方法について説明します。  
ngrokで公開されたURLへアクセスし”VERIFY CREDENTIAL”を選択します。

[![](images/verify.png)](images/verify.png)

検証開始のQRコードが表示されるのでAuthenticatorで読み取ります。

![](images/authenticator2.png)

Authenticatorで読み取ると、Malus社（ここではNode.js SDK API Verifier）に対してVerifiedEmployeeの検証済みIDを共有しますか？と聞かれるので先程発行したVCを選び、共有を選択します。

[![](images/verifypage.png)](images/verifypage.png)

検証が成功するとVC発行検証アプリにはHolderが提出したVCのクレームが表示されます。

![](images/IMG_1536.png)

Authenticatorではアクティビティのタブを選択することでVCを提示した履歴を確認することができます。

<h3 id="outline_1__7_5">⑤ VCの失効</h3>

VCの失効の方法について説明します。  
VerifiedEmployeeではRevocation idを使って発行したIDを失効することができます。

Revocation idは何なのかとクレームを見ると、Azure ADのユーザープリンシパル名(UPN)がRevocation idとして登録されています。

発行したVCを失効するには、確認済みIDから、Verified employeeの資格情報の取り消しを開きます。ここで、検索窓に発行したVCのUPNを入力して検索すると発行されたVCが表示されます。

[![](images/revoke-1024x441.png)](images/revoke.png)

取り消しをクリックすると発行したVCが失効されます。  
試しに失効したVCを④の手順で提出すると、検証に失敗します。

![](images/IMG_1537-576x1024.png)

エラーの内容を見ると提示されたVCは失効されました。とのメッセージを確認することができます。

<pre><code class="language-JSON line-numbers">{
    "code": "tokenError",
    "message": "The presented verifiable credential with jti
    'urn:pic:d45784da3baf4b28aed19444514a6555' is revoked."
}
</code></pre>

<h2 id="outline_1__8">おわりに</h2>

この記事ではEntra Verified IDを使用してVC発行検証システムを構築し、Azure ADに登録されたユーザーにVCを発行しました。  
Verified IDのAPIにアクセスするIssuerとVerifierのアプリを用意する必要はあるものの、Azureのアカウントとスマートフォンがあれば簡単にDID/VCを扱うことができるのは便利だなと思いました。

また今回はサンプルプログラムによるシンプルなフローを試しましたが、例えば以下のようなユースケースを試すのも面白いかもしれません。

<ul>
<li>今回発行したADベースのVCと別のIssuerから発行したVCをまとめてVerifierに提示する。</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/Azure-Samples/active-directory-verifiable-credentials/tree/main/B2C">Verified IDとAzure AD B2Cを統合する。</a></li>
</ul>

今後ID管理の新たな方法としてDID/VCが採用されるケースも出てくるのかと思うと期待に胸が膨らみます。

お読みいただきありがとうございました。
