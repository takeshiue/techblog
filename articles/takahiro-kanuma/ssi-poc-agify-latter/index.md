---
title: SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]
published: '2020-11-18'
updated: '2024-06-27'
categories:
- decentralized-identity
summary: はじめに GMOグローバルサイン・ホールディングスCTO室でデジタルアイデンティティーの研究開発をしている神沼(@t_kanuma)です。 この記事は、SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]の
  […]
cover: images/agify-blog-pic2-768x445.png
thumbnail: images/agify-blog-pic2-375x217.png
legacy_images:
  ユースケース概略.png: /wp-content/uploads/2020/10/%E3%83%A6%E3%83%BC%E3%82%B9%E3%82%B1%E3%83%BC%E3%82%B9%E6%A6%82%E7%95%A5.png
  agify-system-diagram.png: /wp-content/uploads/2020/10/agify-system-diagram.png
  DIDDoc1.png: /wp-content/uploads/2020/10/DIDDoc1.png
  DIDDoc2.png: /wp-content/uploads/2020/10/DIDDoc2.png
  DIDDoc3.png: /wp-content/uploads/2020/10/DIDDoc3.png
  DIDDoc4.png: /wp-content/uploads/2020/10/DIDDoc4.png
  Cred_Def公開鍵.png: /wp-content/uploads/2020/10/Cred_Def%E5%85%AC%E9%96%8B%E9%8D%B5.png
  agify-blog-pic2-768x445.png: /wp-content/uploads/2020/10/agify-blog-pic2-768x445.png
  agify-blog-pic2-375x217.png: /wp-content/uploads/2020/10/agify-blog-pic2-375x217.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> PoC</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 目的</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> テーマ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> フロー（エージェント間のやり取りの流れ）</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1"><span class="outline__number">2.3.1</span> フェーズ1: Issuer/Holder間の招待と接続</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1_1"><span class="outline__number">2.3.1.1</span> ポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_2"><span class="outline__number">2.3.2</span> フェーズ2: IssuerからHolderへのCredential発行</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_2_1"><span class="outline__number">2.3.2.1</span> ポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_3"><span class="outline__number">2.3.3</span> フェーズ3: Holder/Verifier間の接続とProofの提示・検証</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_3_1"><span class="outline__number">2.3.3.1</span> ポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_4"><span class="outline__number">2.3.4</span> 備考</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> PoCシステム構成</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_1"><span class="outline__number">2.4.1</span> システム構成概略図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_2"><span class="outline__number">2.4.2</span> 概要</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_3"><span class="outline__number">2.4.3</span> Indyネットワーク</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_4"><span class="outline__number">2.4.4</span> aca-py</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_5"><span class="outline__number">2.4.5</span> アプリケーション/イベントハンドラー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_6"><span class="outline__number">2.4.6</span> アプリケーション/UI周り</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_7"><span class="outline__number">2.4.7</span> その他</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_8"><span class="outline__number">2.4.8</span> フローと照らし合わせたポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> DIDを中心とした情報</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_5_1"><span class="outline__number">2.5.1</span> Issuerの準備：Indy上の4種類のTransaction</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5_2"><span class="outline__number">2.5.2</span> フロー内でのDID関連情報</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_6"><span class="outline__number">2.6</span> デモ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_6_1"><span class="outline__number">2.6.1</span> 「フェーズ1: 招待・接続」 &amp; 「フェーズ2: Credential発行」</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_6_2"><span class="outline__number">2.6.2</span> フェーズ3: Proof提示・検証</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_7"><span class="outline__number">2.7</span> 総括</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_7_1"><span class="outline__number">2.7.1</span> 実証結果</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_7_2"><span class="outline__number">2.7.2</span> 考察</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_7_2_1"><span class="outline__number">2.7.2.1</span> 開発の容易性について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_7_2_2"><span class="outline__number">2.7.2.2</span> 実運用を仮定した場合のシステムの差異について</a></li></ul></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 最後に</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 参考サイト</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 謝辞</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスCTO室でデジタルアイデンティティーの研究開発をしている神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。

この記事は、[SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]](/ssi-poc-agify/)の後編です。

<p>後編では、私が行った小さなPoC、<strong>テーマ「年齢認証」でHyperledger Indy、Ariesを使い、実際にシステムを構築・開発できるか？</strong>について、アプリケーションのデモ動画を含めご説明します。</p>

<h2 id="outline_1__2">PoC</h2>

<h3 id="outline_1__2_1">目的</h3>

前述の通り、Hyperledger Indy、Ariesを使い、実際にシステムを構築・開発できるか？を実証します。

<h3 id="outline_1__2_2">テーマ</h3>

**年齢認証**をテーマにします。

###### コンビニ、スーパー、酒屋などのレジに置いて、お酒を購入する顧客が20才以上であることを認証します。

3つの登場人物は以下の通りです。

<ol>
<li>アリス(Holder)
<ul>
<li>スーパーマーケットでお酒を買う顧客です。</li>
<li>Agentの形態はスマホアプリです。</li>
</ul>
</li>
<li>GMO GlobalSign Holdings、以下GSHD(Issuer)
<ul>
<li>アリスの買い物より前に、アリスからのWebフォーム申請を審査して年齢を含んだCredentialを発行します。</li>
<li>Agentの形態はWebアプリです。</li>
</ul>
</li>
<li>ボブマーケットと店員ボブ(Verifier)
<ul>
<li>アリスからのProofの提示を受け、20才以上であるか、そしてProofが正当なものか検証を行うスーパーマーケットです。</li>
<li>Agentの形態はWebアプリです。</li>
<li>ボブマーケットのレジには、アリスとのやりとりを始めるためのQRコードが置いてあります。</li>
</ul>
</li>
</ol>

[![](images/%E3%83%A6%E3%83%BC%E3%82%B9%E3%82%B1%E3%83%BC%E3%82%B9%E6%A6%82%E7%95%A5.png)](images/%E3%83%A6%E3%83%BC%E3%82%B9%E3%82%B1%E3%83%BC%E3%82%B9%E6%A6%82%E7%95%A5.png)  
[Daniel H Hardman](https://commons.wikimedia.org/w/index.php?title=User:Daniel_H_Hardman&action=edit&redlink=1),[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),[link](https://commons.wikimedia.org/wiki/File:VC_triangle_of_Trust.svg)

<h3 id="outline_1__2_3">フロー（エージェント間のやり取りの流れ）</h3>

3部構成です。

<h4 id="outline_1__2_3_1">フェーズ1: Issuer/Holder間の招待と接続</h4>

<ol>
<li>アリスはGSHDのWebフォームで所定の情報を入力、送信する。</li>
<li>GSHDはフォーム情報の真正性を審査してOKであれば、招待コードをアリスにメールで送信する。</li>
<li>アリスはスマホアプリを開いて招待コードを入力し、GSHDに送信する。</li>
<li>GSHDは招待コードを受理して、Credential発行のオファーをアリスに出す。</li>
</ol>

<h5 id="outline_1__2_3_1_1">ポイント</h5>

<ul>
<li>1及び2は、VCモデルの外で行われます。今回はメール認証を使っています。</li>
<li>4からVCモデルの中に入ります。ここからDIDComm Protocolによる通信が開始されます。</li>
</ul>

<h4 id="outline_1__2_3_2">フェーズ2: IssuerからHolderへのCredential発行</h4>

<ol>
<li>オファーを受けたアリスは、スマホアプリからGSHDに対しCredential発行の要求をする。</li>
<li>アリスの要求に対し、GSHDはWebアプリからCredentialを発行する。</li>
<li>アリスはスマホアプリで発行されたCredentialを確認する。</li>
</ol>

<h5 id="outline_1__2_3_2_1">ポイント</h5>

<ul>
<li>発行の要求、及び発行は、ユーザ操作がトリガーとなります。
<ul>
<li>これは私がそのように設計したためです。</li>
<li>後述の”Proof提示・検証フェーズ”とは、対照的になっています。</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_3_3">フェーズ3: Holder/Verifier間の接続とProofの提示・検証</h4>

<ol>
<li>ボブはWebアプリ（ブラウザ）上に接続のためのQRコードを表示する。</li>
<li>アリスはブラウザ上のQRコードをスマホアプリで読み取る。
<ul>
<li>読み取ったと同時にバックグラウンドで以下が行われる。
<ul>
<li>アリスAgentは読み取った招待コードからボブAgentと接続する。</li>
<li>ボブAgentはアリスAgentと接続後、Proofの要求をする。</li>
<li>アリスAgentは、CredentialからProofを作成し、ボブAgentに送信する。</li>
<li>ボブAgentは、Proofの提示を受け検証を行なう。</li>
</ul>
</li>
</ul>
</li>
<li>ボブは、Webアプリ上で検証結果を確認する。</li>
</ol>

<h5 id="outline_1__2_3_3_1">ポイント</h5>

<ul>
<li>Proofの要求及び検証は、ユーザ視点ではバックグラウンドで一気に行われます。
<ul>
<li>これは私がそのように設計したためです。</li>
<li>前述の”Credential発行フェーズ”とは、対照的になっています。</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_3_4">備考</h4>

以下は全て設計次第です

<ul>
<li>上記1.招待・接続フェーズのプロトコルは、<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0160-connection-protocol/README.md">Aries RFC 0160: Connection Protocol</a>に則っています。今回はIssuer/Verifierから開始しましたがHolderから開始することもできます。</li>
<li>上記2.Credential発行フェーズのプロトコルは、<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0036-issue-credential/README.md">Aries RFC 0036: Issue Credential Protocol 1.0</a>に則っています。今回はIssuerのofferから開始しましたが、Proposalという形でHolderから開始することもできます。</li>
<li>上記3.Proof提示・検証フェーズのプロトコルは、<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0037-present-proof/README.md">Aries RFC 0037: Present Proof Protocol 1.0</a>に則っています。今回はVerifierのRequestから開始しましたが、Proposalという形でHolderから開始することもできます。</li>
</ul>

<h3 id="outline_1__2_4">PoCシステム構成</h3>

<h4 id="outline_1__2_4_1">システム構成概略図</h4>

[![](images/agify-system-diagram.png)](images/agify-system-diagram.png)

<h4 id="outline_1__2_4_2">概要</h4>

<ul>
<li>主にAWS上でシステムを構築しました。</li>
<li>緑がHolder、青がIssuer、赤がVerifierのコンポーネントです。</li>
<li>大きな丸が1つのEC2インスタンスです。その中にある7つの四角はそれぞれがDockerコンテナになります。
<ul>
<li>内4つは、Indyネットワークを構成するノードです。</li>
<li>内3つは、各AgentのAriesフレームワーク(aca-py)です。</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_4_3">Indyネットワーク</h4>

4つのノードそれぞれがDockerコンテナとしてパッケージングされている[von-network](https://github.com/bcgov/von-network)を利用しました。コマンド1つで簡単にネットワークを構築できます。Dockerに加えてDocker Compose環境が必要となります。

<h4 id="outline_1__2_4_4">aca-py</h4>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python">aca-py</a>はその名の通り、Pythonプロセスです。</li>
<li>aca-py間の点線は、DIDComm Protocolによる通信を意味します。</li>
<li>aca-pyは、SQLiteを内蔵しており、そこにDIDの秘密鍵そしてHolderに関してはCredentialを保管しています。</li>
<li>aca-pyで用意されているスクリプトでDockerコンテナをデプロイします。ここでは、起動パラメータの精査と設定が大きな仕事にになります。以下にパラメーターをいくつか例示します。
<ul>
<li>アクセスするIndyネットワークのURL</li>
<li>自身のDIDComm ProtocolによるEndpointのURL、及びイベントハンドラー(Webhook)のURL</li>
<li>Walletのストレージタイプ（メモリ、SQLite、PostgreSQL）</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_4_5">アプリケーション/イベントハンドラー</h4>

<ul>
<li>各AgentのイベントハンドラーにはAPI GatewayとLambdaを利用し、Pythonで実装しています。</li>
<li>前編で述べた通り、aca-pyではアプリの言語、実行環境を開発側が自由に決められます。</li>
</ul>

<h4 id="outline_1__2_4_6">アプリケーション/UI周り</h4>

<ul>
<li>Issuer、VerifierのWebアプリはNext.jsで実装しています。
<ul>
<li>フロントエンドのホスティング手段としてAmplifyを利用しています。</li>
</ul>
</li>
<li>主にaca-pyの状態とUIの状態を同期させる目的で、リアルタイムでアプリと同期できるGoogle FirebaseのCloud Firestoreを利用しています。</li>
<li>HolderのスマホアプリはReact Nativeで実装しています。
<ul>
<li>今回は技術的、スケジュール的な都合上、Holderのスマホアプリにaca-pyを利用しました。しかし、aca-pyは本来クラウド側専用のフレームワークです。このやり方ではCredentialと秘密鍵はサーバ側に保管され、現実的には個人ではなくサービスプロバイダーが管理する形になってしまいます。これはSSIの考え方に合っていません。Credentialと秘密鍵はスマートフォンに保管されるのが基本形であるため、aries-framework-dotnetやaries-framework-javascriptなどモバイルアプリを開発可能なフレームワークを使うのが本来の姿だと考えます。</li>
</ul>
</li>
<li>前編で述べた通り、aca-pyではアプリの言語、実行環境を開発側が自由に決められます。
</li>
</ul>

<h4 id="outline_1__2_4_7">その他</h4>

<ul>
<li>Holder-Issuer間のVCモデル外での招待コードのメール認証にLambdaを利用し、Node.jsで実装しています。</li>
<li>aca-pyのAPI EndpointはHTTPSでなくHTTPです。WebアプリからのMixed Contentを回避するため、HTTPS化をするリバースプロキシとしてCloudFrontを利用しています。</li>
</ul>

<h4 id="outline_1__2_4_8">フローと照らし合わせたポイント</h4>

<ul>
<li>イベントハンドラーがイベントを受け取った際の処理は以下の2つに大別できます。
<ul>
<li>Cloud Firestoreに状態を書き込み、次のプロトコル推進をユーザに任せる。</li>
<li>イベントを受けとったハンドラー自身が、すぐさまaca-pyの所定のAPI Endpointを呼び出し、プロトコルを進める。</li>
</ul>
</li>
<li>Holder-Issuer間はイベントをUIまで返しユーザに操作を委ねる場合と、イベントハンドラー間で、すなわちユーザから見るとバックグラウンドでプロトコルを進める場合があります。</li>
<li>Holder-Verifier間は、接続から検証までをイベントハンドラー間で行います。ユーザから見るとバックグラウンドで一気に行われます。</li>
</ul>

<h3 id="outline_1__2_5">DIDを中心とした情報</h3>

デモの前に、フローを始める前とその最中におけるDIDを中心とした情報を見ていきます。

<h4 id="outline_1__2_5_1">Issuerの準備：Indy上の4種類のTransaction</h4>

フローを始める前に、GSHD(Issuer)は自身が発行するCredentialに対応する4種類のTransactionをIndy上に作成しておく必要があります。

<ol>
<li>TYPE:NYM
<ul>
<li>NYMはpseudo<strong>nym</strong>(作家のペンネーム、筆名)の略だと推測します。</li>
<li>NYMの値がGSHDのPublic DIDをBase58でエンコードしたものです。</li>
<li>Role:ENDORSERは、IssuerのIndy上でのRoleです。</li>
<li>VerkeyはこのDIDに紐づく公開鍵です。値はBase58でエンコードされたものです。</li>
<li>詳細は省きますが、このレコードはIndyの別ロール、Trustee（このネットワークの創始者、運営者）またはSteward（ネットワークに参加しているトランザクション検証ノード）により作成されます。<br/>
<img alt="" decoding="async" src="images/DIDDoc1.png"/></li>
</ul>
</li>
<li>TYPE:ATTRIB
<ul>
<li>GSHD(Issuer)のDIDComm ProtocolによるEndpoint情報を持ちます。</li>
<li>このレコードはaca-pyが自身の起動時に作成します。詳細は省きますが、起動パラメータにseedを指定します。これは擬似乱数のseedのようなもので、Trustee/Stewardが作成するNYMレコード、すなわちDIDとその公開鍵ペアの素になるものだと推測します。そうすると、IssuerはTrustee/Stewardからこのseedをセキュアな経路で受け取る必要が出てきます。このseedをパラメータに設定することで、IssuerはIndy上のDIDを所有することが認められるのだと思います。<br/>
<img alt="" decoding="async" src="images/DIDDoc2.png"/></li>
</ul>
</li>
<li>TYPE:SCHEMA
<ul>
<li>Credentialのスキーマ定義です。</li>
<li>このPoCではnameとageという2つのClaimを持っていることがわかります。</li>
<li>このレコードは、NYM/ATTRIBレコードを作成後、aca-py API経由でGSHD(Issuer)が作成します。<br/>
<img alt="" decoding="async" src="images/DIDDoc3.png"/></li>
</ul>
</li>
<li>TYPE:CRED_DEF
<ul>
<li>Credential Definitionです。ここでは以下を宣言します。
<ul>
<li>”私GSHDはIssuerとしてこのDIDを使い、このスキーマに則り、各Claimごとにこれらの公開鍵に対応する秘密鍵で署名して、Credentialを発行します。”</li>
</ul>
</li>
<li>このレコードは、NYM/Endopoint/Schemaレコードを記録後に、aca-py API経由でGSHD(Issuer)が作成します。</li>
<li>Schemaの各Claimごとの署名に対応する公開鍵が記録されています。Verifierはそれを利用しProofの検証をします。<br/>
<img alt="" decoding="async" src="images/DIDDoc4.png"/><br/>
<a class="wp-editor-md-post-content-link" href="images/Cred_Def%E5%85%AC%E9%96%8B%E9%8D%B5.png"><img alt="" decoding="async" src="images/Cred_Def%E5%85%AC%E9%96%8B%E9%8D%B5.png"/></a></li>
</ul>
</li>
</ol>

<h4 id="outline_1__2_5_2">フロー内でのDID関連情報</h4>

ここでは、このPoCの各フェーズにおいて、アプリがaca-py APIから取得できる実際の値をサンプルとして5つ列挙します。

<ul>
<li>Agent間で接続を確立した後のConnection情報
<ul>
<li>この接続における自身と相手のPairwise DID、接続ID、状態などを見れます。</li>
</ul>
</li>
</ul>

<pre><code class="language-json line-numbers">    {
          "request_id": "b8a1d47a-20e6-414d-87ae-d1e541974efa",
          "invitation_mode": "once",
          "initiator": "external",
          "routing_state": "none",
          "my_did": "AbejbTQ86GPKM9PVg3KrP3",
          "created_at": "2020-09-24 05:32:24.609925Z",
          "their_did": "NPBWhzn5MTic5W6YCKwmUy",
          "their_label": "agify-isser-acapy",
          "connection_id": "cf185942-cb4a-4567-adf3-1752ec29f091",
          "state": "active",
          "updated_at": "2020-09-24 05:32:25.826680Z",
          "invitation_key": "9gkERW9PQ2URngCEXrDF2LM1tabD1kj9fg9GWSs4z7or",
          "accept": "auto"
    }
</code></pre>

<ul>
<li>各AgentがWalletに持つDIDの一覧
<ul>
<li>自身のDIDとその公開鍵(verkey)が見て取れます。wallet_onlyはPairwise DIDであることを意味していると考えます。</li>
</ul>
</li>
</ul>

<pre><code class="language-json line-numbers">{
      "did": "2Bzip889RLZ57kxe2NZnrP",
      "verkey": "ec5HdZddLJAvj82qKLN1HKYiiMjKaynMroDTqkL39v3",
      "posture": "wallet_only"
    },
    {
      "did": "2Hmzbu7pKSWCQoxbyziL6p",
      "verkey": "hkouN5JpSQxYKLMzggq8Sy8ADivrLEzJxxbqUjuYs63",
      "posture": "wallet_only"
    }
</code></pre>

<ul>
<li>HolderがWalletに持つCredential
<ul>
<li>attrsからCredentialの各Claimの値が見てとれます。</li>
<li>schema_id及びcred_def_idから、Indy上のどのSchema、Credential Definitonに基づいたモノであるかがわかります。</li>
</ul>
</li>
</ul>

<pre><code class="language-json line-numbers">{
          "referent": "credential_sample",
          "attrs": {
            "age": "34",
            "name": "Taro Tanaka"
          },
          "schema_id": "Vc7MmqrjX1mj1ertBeA6vP:2:agify:1.0",
          "cred_def_id": "Vc7MmqrjX1mj1ertBeA6vP:3:CL:87:default",
          "rev_reg_id": null,
          "cred_rev_id": null
    }
</code></pre>

<ul>
<li>IssuerがHolderに送信するCredential発行オファーの内容抜粋
<ul>
<li>平たく言うと、”Holderさん、このschema_id、cred_def_idのCredential発行しません？”ということです。</li>
</ul>
</li>
</ul>

<pre><code class="language-json line-numbers">    {
          "auto_offer": false,
          "schema_id": "Vc7MmqrjX1mj1ertBeA6vP:2:agify:1.0",
          "comment": "Offer on cred def id Vc7MmqrjX1mj1ertBeA6vP:3:CL:87:default"
          },
          "trace": false,
          "credential_exchange_id": "6fc6ec52-a21f-4f27-a600-683ba4bd6c5d",
          "initiator": "self",
          "auto_remove": false,
          "connection_id": "9b324014-5807-49b8-b680-dc76d5e6786c",
          "credential_offer": {
            "schema_id": "Vc7MmqrjX1mj1ertBeA6vP:2:agify:1.0",
            "cred_def_id": "Vc7MmqrjX1mj1ertBeA6vP:3:CL:87:default",
          },
          "state": "offer_sent",
    }
</code></pre>

<ul>
<li>VerifierがHolderに送信するProof要求の内容抜粋
<ul>
<li>平たく言うと、”Holderさん、このIssuerが署名したnameとageデータでProofを作ってね。ゼロ知識証明の条件は、age&gt;=20だよ。”ということです。</li>
<li>ここで重要な点は、ProofがDIDと疎結合になっていることです。
<ul>
<li>これにより複数のIssuerが発行した複数のCredentialから必要なClaimを組み合わせてProofを作れます。</li>
<li>Issuerが各Claimごとに署名しているのはこのためです。</li>
</ul>
</li>
</ul>
</li>
</ul>

<pre><code class="language-json line-numbers">    {
          "state": "request_sent",
          "presentation_request": {
            "name": "age schema",
            "requested_attributes": {
              "0_name_uuid": {
                "name": "name",
                "restrictions": [
                  {
                    "issuer_did": "Vc7MmqrjX1mj1ertBeA6vP"
                  }
                ]
              }
            },
            "requested_predicates": {
              "0_age_GE_uuid": {
                "name": "age",
                "p_type": "&gt;=",
                "p_value": 20,
                "restrictions": [
                  {
                    "issuer_did": "Vc7MmqrjX1mj1ertBeA6vP"
                  }
                ]
              }
            }
</code></pre>

<h3 id="outline_1__2_6">デモ</h3>

以下の動画をご確認ください。流れはフローと照らし合わせてご覧ください。

<h4 id="outline_1__2_6_1">「フェーズ1: 招待・接続」 &amp; 「フェーズ2: Credential発行」</h4>

<ul>
<li>Holder
<ul>
<li>Webフォームの内容について、実運用を仮定すると運転免許証のコピーなどが必要になると思われますが、このPoCではこの通りです。</li>
<li>”クレデンシャル”ボタンから発行されたCredentialを確認できます。</li>
<li>”履歴”ボタンは、過去のProof提示履歴を表示します。</li>
<li>画面右上のボタンはIssuer及びVerifierからの通知を表示します。<br/>
<div class="wp-video" style="width: 1080px;"></div></li>
</ul>
</li>
<li>Issuer
<ul>
<li>メニュー”申請一覧”は、このアプリのメインの画面です。ここにHolderからのフォーム申請、Credential発行要求がリアルタイムで表示、更新されます。</li>
<li>メニュー”接続一覧”は、過去に行なった接続とその状態の情報を表示します。</li>
<li>メニュー”DIDDocs”は、自身のIndy上のCredentialのスキーマ情報を表示します。<div class="wp-video" style="width: 1140px;"></div></li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_6_2">フェーズ3: Proof提示・検証</h4>

<ul>
<li>Holder
<ul>
<li>VerifierのQRコードを読み取るのみのため、動画は割愛します。</li>
</ul>
</li>
<li>Verifier
<ul>
<li>メニュー”検証”は、更新するたびに変わるQRコードを表示します。検証結果を画面に緑丸(成功)か赤丸(失敗)でリアルタイムで表示します。</li>
<li>メニュー”履歴”は、過去の検証の結果を表示します。</li>
<li>メニュー”DIDDocs”は、IssuerのIndy上のCredentialのスキーマ情報を表示します。<div class="wp-video" style="width: 1140px;"></div></li>
</ul>
</li>
</ul>

<h3 id="outline_1__2_7">総括</h3>

<h4 id="outline_1__2_7_1">実証結果</h4>

フローを完遂し、年齢が20才以上であればVerifierの検証が成功し、20才未満であれば検証が失敗することを確認できました。以上から、テーマ「年齢認証」でHyperledger Indy、Ariesを使い、実際にシステムを構築・開発できることを実証できました。

<h4 id="outline_1__2_7_2">考察</h4>

<h5 id="outline_1__2_7_2_1">開発の容易性について</h5>

前編で述べた通り、以下のことはAriesフレームワークが隠蔽してくれます。

<ul>
<li>DIDの生成とAgent間のDIDComm Protocolでのセキュアな通信</li>
<li>Indyへのアクセス（情報格納・取得）</li>
<li>Credentialの発行、署名、保存</li>
<li>Proofの提示、検証（ゼロ知識証明含む）</li>
<li>Walletの管理</li>
<li>アプリへのイベント通知、アプリからのリクエスト受付</li>
</ul>

そのため、Webの知識・技術があればフレームワークが提供する高レベルなAPIを使うことでSSIアプリケーション・システムを構築できます。これはSSIを広く浸透させる、スケールさせるための作りだと思います。

Indyについては、自前でブロックチェーンネットワークを始めたり、既存ネットワークに参加してトランザクション検証ノードを運用する場合は、根本から理解が必要になると思われます。

<h5 id="outline_1__2_7_2_2">実運用を仮定した場合のシステムの差異について</h5>

<ul>
<li>Indyの環境
<ul>
<li>今回の環境はあくまでも開発用のネットワークです。 実運用では、ノードごとに別々の企業・団体によって厳格なガバナンスの元、管理・運用されるモノです。</li>
<li>SSIによるソリューションが目的であれば、現実的には前述のSovrinのような既存環境を使うことになると思います。</li>
</ul>
</li>
<li>WalletのDB
<ul>
<li>aca-pyは軽量なRDBであるSQLiteを内蔵しており今回はそれを使いましたが、Postgresqlを使うことも出来ます。</li>
<li>本番運用の信頼性を考えるとPostgresql化するのが望ましいと考えます。</li>
</ul>
</li>
<li>Holderアプリのフレームワーク
<ul>
<li>繰り返しになりますが、aca-pyではなくaries-framework-javascriptやaries-framework-dotnetを使う事になると考えます。</li>
<li>追記：ご興味をお持ちいただけましたら、この記事をご参照ください。<a class="wp-editor-md-post-content-link" href="/holder-agent-dev-option/">【Hyperledger Aries】モバイルアプリ型Holder Agentの開発における選択肢</a></li>
</ul>
</li>
<li>ルーティングエージェントの用意
<ul>
<li>インターネットの仕組み上、モバイルエージェントはそれだけではP2Pで他エージェントと通信できるわけではありません。ルーティング処理専門の別エージェントをインターネット上に用意する必要があります。これはGoogleのGCM/FCM、AppleのAPNsのような存在で、個人ではなく、例えばスマホアプリを提供するサービスプロバイダなどが用意する事になると考えます。</li>
<li>追記：ご興味をお持ちいただけましたら、この記事をご参照ください。<a class="wp-editor-md-post-content-link" href="/aca-py-try-mediation-mode/">【Hyperledger Aries】Aries Cloud Agent – PythonにおけるMediation機能を試す</a></li>
</ul>
</li>
<li>aca-pyコンテナのクラスタ化
<ul>
<li>今回は各aca-pyのコンテナは1つでしたが、スケーラビリティとアベイラビリティーを考えて、KubernetesやAWS ECSなどでクラスタ化することになると思います。</li>
<li>追記：ご興味をお持ちいただけましたら、この記事をご参照ください。<a class="wp-editor-md-post-content-link" href="/orchestrate-aca-py-on-fargate/">ECS on FargateでHyperledger Ariesをコンテナオーケストレートする</a></li>
</ul>
</li>
</ul>

<h2 id="outline_1__3">最後に</h2>

以上でこの記事を終わります。  
最後までお読みいただき、ありがとうございました。

<h2 id="outline_1__4">参考サイト</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.edx.org/">edX</a>
<ul>
<li>Introduction to Hyperledger Sovereign Identity Blockchain Solutions:Indy,Aries&amp;Ursa</li>
<li>Becoming a Hyperledger Aries Developer</li>
</ul>
</li>
</ul>

<h2 id="outline_1__5">謝辞</h2>

今回のPoCを私と共同開発してくれた（JavaScript周りの全部を開発してくれた）[yushimatenjin](https://github.com/yushimatenjin)こと弊社グローバルサービスプロバイダー部の羽賀にBig Thanksを送ります。
