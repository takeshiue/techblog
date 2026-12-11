---
title: SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]
published: '2020-10-28'
updated: '2024-06-27'
categories:
- decentralized-identity
summary: はじめに GMOグローバルサイン・ホールディングスCTO室でデジタルアイデンティティーの研究開発をしている神沼(@t_kanuma)です。 この記事では次世代のID管理を担うと目される自己主権型アイデンティティー（Self-Sovereign
  Ide […]
cover: images/agify-blog-pic2-768x445.png
thumbnail: images/agify-blog-pic2-375x217.png
legacy_images:
  VCモデル.png: /wp-content/uploads/2020/10/VC%E3%83%A2%E3%83%87%E3%83%AB.png
  モデルと技術のマッピング.png: /wp-content/uploads/2020/10/%E3%83%A2%E3%83%87%E3%83%AB%E3%81%A8%E6%8A%80%E8%A1%93%E3%81%AE%E3%83%9E%E3%83%83%E3%83%94%E3%83%B3%E3%82%B0.png
  Controller-FW.png: /wp-content/uploads/2020/10/Controller-FW.png
  Aries_architecture_issue.png: /wp-content/uploads/2020/10/Aries_architecture_issue.png
  agify-blog-pic2-768x445.png: /wp-content/uploads/2020/10/agify-blog-pic2-768x445.png
  agify-blog-pic2-375x217.png: /wp-content/uploads/2020/10/agify-blog-pic2-375x217.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> SSIとVerifiable Credentialモデル</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 背景・課題</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_1"><span class="outline__number">2.1.1</span> パスワード認証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_2"><span class="outline__number">2.1.2</span> 中央集権による管理</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_3"><span class="outline__number">2.1.3</span> 情報の相関付け</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> VCモデル</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> 一言で言うと…</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> モデル図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_3"><span class="outline__number">2.2.3</span> 3つの登場人物と用語</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_3_1"><span class="outline__number">2.2.3.1</span> 3つの登場人物</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_3_2"><span class="outline__number">2.2.3.2</span> 用語</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_4"><span class="outline__number">2.2.4</span> Paper Credential Modelとの比較</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_5"><span class="outline__number">2.2.5</span> パスワード認証との比較</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_6"><span class="outline__number">2.2.6</span> Registryを使ったVerifierの検証方法</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> SSI/VCモデルの適用領域</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 仕様、実装、実運用ネットワーク</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> ルートオブトラスト</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 技術</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 目的</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> モデルと技術のマッピング</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> Indy</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> Indy上のTransaction</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> Ursa</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> Aries</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_1"><span class="outline__number">3.5.1</span> 他エージェントとの通信とプロトコル</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_2"><span class="outline__number">3.5.2</span> フレームワーク機能</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_3"><span class="outline__number">3.5.3</span> aca-pyアーキテクチャ</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_3_1"><span class="outline__number">3.5.3.1</span> アプリとは別プロセス、そしてアプリにREST APIを提供する。</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_3_2"><span class="outline__number">3.5.3.2</span> 非同期メッセージングアーキテクチャの具体例（Credentialの発行）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_3_3"><span class="outline__number">3.5.3.3</span> Proof提示・検証でのProtocol</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_4"><span class="outline__number">3.5.4</span> 各種フレームワーク</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 参考にした資料</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスCTO室でデジタルアイデンティティーの研究開発をしている神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。

この記事では次世代のID管理を担うと目される**自己主権型アイデンティティー**（Self-Sovereign Identity、SSI）について述べます。

前編となるこの記事では、SSIという思想、その思想を実現するVerifiable Credentialというモデル、そしてそのモデルを実現するための技術の1つであるHyperledger Indy、Ariesについて述べます。

<p>そして後編では、私が行った小さなPoC、<strong>ユースケース「年齢認証」でHyperledger Indy、Ariesを使い、実際にシステムを構築・開発できるか？</strong>について、アプリケーションのデモ動画を含めご説明します。</p>

<h2 id="outline_1__2">SSIとVerifiable Credentialモデル</h2>

<h3 id="outline_1__2_1">背景・課題</h3>

現在のインターネットは安全とは言い難い面があると思います。

<h4 id="outline_1__2_1_1">パスワード認証</h4>

<ul>
<li>パスワードは世界で4億件も漏洩しています。</li>
<li>現在の認証方式の主流であるパスワード認証は十分ではありません。</li>
</ul>

<h4 id="outline_1__2_1_2">中央集権による管理</h4>

<ul>
<li>私達のIDはプラットフォーマーによって管理されているのが実情だと思います。</li>
<li>プラットフォーマーへの依存度が高いと、次のようなリスクがあると思います。例えば、私はインターネットで利用するサービスのほとんどにGoogleのアカウントを使っています。万が一、私のIDがGoogleに破棄されたらものすごく困ってしまいます。</li>
</ul>

<h4 id="outline_1__2_1_3">情報の相関付け</h4>

<ul>
<li>複数のサービス提供者が共謀し、例えばメールアドレスをキーに互いが持つ情報を結合することで個人を特定できてしまう可能性があります。</li>
<li>シングルサインオンサービスを提供する事業者は、顧客のインターネット上の生活、すなわち「いつどのサービスを利用したか」を把握することが技術的には可能だと思います。</li>
</ul>

これらの課題を解決するため、中央集権を介さずに自分自身でデジタルアイデンティーを保持し、コントロールする。言い換えればIDの主権を個人に還す、その思想、概念が自己主権型アイデンティティー(SSI)です。そしてその思想を実現するモデルがVerifiable Credentialモデル(VCモデル)になります。  
ここで特筆すべき点として、非中央集権、分散型のコンセプトから、SSIの世界では弊社のような電子認証局の概念がありません。

<h3 id="outline_1__2_2">VCモデル</h3>

<h4 id="outline_1__2_2_1">一言で言うと…</h4>

<ul>
<li>一言で言えば、現実世界の紙や物理的実体を伴うPaper Credential Modelをオンライン化しましょう、というものです。</li>
<li>言うまでもありませんが、オフライン、現実世界では、私たちはCredential（運転免許証や社員証、卒業証明書のような私達の身元を特定するモノ）を自分の家の中や財布に保持し、自身で管理しています。インターネット上でもそうしましょうと言うことです。VCモデルでは、個人は主にスマートフォンにCredentialを格納することになります。</li>
<li>いつ、どこで、何のために自身のCredentialを使うか、それが私達次第になるモデルです。具体的な変化の一部として以下の点が挙げられると考えます。
<ol>
<li>Credentialを利用する能力が発行元（現在でいうIdentity Provider）に依存しなくなり自分次第になります。我々が普段の生活において物理的実体を伴う運転免許証や社員証をどこかで提示する度にいちいちその発行元に問い合わせて許可をもらうということはまず無いと思います。それと同様です。</li>
<li>発行元がCredentialの提示をトレースできなくなり、個人のプライバシーが保たれます。これはVCモデルではVerifierとIssuerの関係が疎結合になっているためです。普段の生活において、紙の資格証明書や住民票を何の目的でどこでどう提示しようと、その発行元はそれをトレースしていないのと同じです。</li>
</ol>
</li>
</ul>

<h4 id="outline_1__2_2_2">モデル図</h4>

![](images/VC%E3%83%A2%E3%83%87%E3%83%AB.png)  
[Daniel H Hardman](https://commons.wikimedia.org/w/index.php?title=User:Daniel_H_Hardman&action=edit&redlink=1),[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),[link](https://commons.wikimedia.org/wiki/File:VC_triangle_of_Trust.svg)

<h4 id="outline_1__2_2_3">3つの登場人物と用語</h4>

<h5 id="outline_1__2_2_3_1">3つの登場人物</h5>

<ol>
<li>Holder
<ul>
<li>Credentialを保持、管理、使用する個人です。</li>
</ul>
</li>
<li>Issuer
<ul>
<li>HolderにCredentialを発行する企業などの団体または個人です。</li>
</ul>
</li>
<li>Verifier
<ul>
<li>Holderから後述するProofを受け取り、その正当性を検証する企業などの団体または個人です。</li>
</ul>
</li>
</ol>

<h5 id="outline_1__2_2_3_2">用語</h5>

（いくつかの団体がSSI/VCモデルの実現に向けた仕様を策定している状況の中で、ここからはHyperledger Indy/Ariesのスコープに留まります。）

<ul>
<li>Registry
<ul>
<li>そこにあるデータが改竄されていないと信頼できるデータストレージです。後述するIssuerのパブリックなDIDを保管します。例としてブロックチェーンが挙げられます。</li>
<li>VerifierはRegistryに保管されている情報を使い、Holderが提示するProofを検証します。（詳しくは後述します。）</li>
<li>Registryには、Credentialなどのプライベートな情報は一切格納されません。（ここがHL Fabricなど他のブロックチェーンとの大きな差異になると思います。）</li>
</ul>
</li>
<li>Credential
<ul>
<li>前述のとおり、運転免許証や住民票のような私達の身元を特定する情報の集合です。</li>
</ul>
</li>
<li>Claim
<ul>
<li>Credentialの中の1つ1つの情報です。</li>
<li>例えば運転免許証であれば、住所や生年月日に当たります。</li>
</ul>
</li>
<li>Proof/Presentation
<ul>
<li>Verifierに提示するためのClaimの集合です。</li>
<li>詳しくは後述しますが、Proofは、異なるIssuerの複数のCredentialから必要なClaimを集めて作成することができます。</li>
</ul>
</li>
<li>Agent
<ul>
<li>Holder、Issuer、Verifierを代理するソフトウェアアプリケーションです。</li>
<li>Agentの形態はモバイルアプリ、Webアプリ、IoTデバイスなどです。</li>
<li>Agent間の通信は後述するPairwise DIDを用いて行ないます。</li>
<li>各Agent間に強弱、優劣は無く、互いが平等な立場でP2P型・非同期メッセージング方式で通信をします。</li>
<li>ちまたのメッセージ/チャットアプリのように互いにメッセージを送りあいながら（ただし中央集権的サーバを介さずに）、話を進めていきます。</li>
</ul>
</li>
<li>Wallet
<ul>
<li>各AgentがCredentialと後述のDIDの秘密鍵を保管するセキュアなストレージです。</li>
</ul>
</li>
<li>DID
<ul>
<li>DID(Decentralized IDentifier)は、UUIDのような、SSIの世界で各人を一意に識別するためのIDです。</li>
<li>DIDには公開鍵ペアが紐づいており、これを用いてセキュアな通信を実現します。</li>
<li>DIDにはPublicとPrivateの2種類があります。
<ul>
<li>Public DIDは、VerifierがProofを検証するための、IssuerのパブリックなDIDです。Indyにおいては、このDIDに対しそのメタデータである4つのタイプのTransactionが紐づき（詳細は後述します）、Registryに保管されます。</li>
<li>Pairwise DID(Private DID)は、Agent間で通信するためのDIDです。Agentは通信相手となるAgentごとに異なるPairwise DIDを生成します。（正確に言うと他Agentとの接続単位で異なるDIDを使います。）</li>
</ul>
</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_2_4">Paper Credential Modelとの比較</h4>

<ul>
<li>紙の偽造は容易にできてしまいます。もしVerifierが見抜けなければそれまでです。VCモデルでは、暗号技術を利用し偽造をとても難しくします。そしてそれは、Verifierの負担を軽減することにもなります。</li>
<li>現実世界で例えばお酒を買う際、年齢を確認するため運転免許証の提示を求めれることがあるかもしれません。その際、住所や生年月日など年齢以外の不要な情報まで提示してしまうことになります。VCモデルでは、ゼロ知識証明(Zero Knowledge Proof、 ZKP)と呼ばれる暗号技術によりそれらの不要な情報、さらには年齢までも隠します。VerifierにはHolderが特定の年齢以上であるかどうか、と言う情報しか渡しません。</li>
<li>VCモデルは前述のインターネットの課題を解決すると同時に、上記やペーパーレス化による効率性の向上というメリットを取り込みながら、オフラインでの現在のやり取りをそのままの形でデジタル化すると言えると思います。</li>
</ul>

<h4 id="outline_1__2_2_5">パスワード認証との比較</h4>

<ul>
<li>DIDに紐づく秘密鍵が、私達のIDの代理になります。すなわちパスワードは使いません。</li>
<li>私達がWebサービスを利用する際は、各サービスごとにDIDを作成します。そうすることで、前述の情報が相関付けされてしまう問題を解決します。</li>
</ul>

<h4 id="outline_1__2_2_6">Registryを使ったVerifierの検証方法</h4>

<ul>
<li>HolderがVerifierにProofを提示した際、Verifierは”発行元”を確認することで、Proofの正当性を検証します。（その他に、HolderがProofの素であるCredentialのオーナーであること、Claimが改竄されていないこと、Credentialが失効していないことを検証しますが詳細は割愛します。）</li>
<li>IssuerはCredential内の各Claimごとに異なる公開鍵ペアでデジタル署名をします。そうすることでVerifierは、Registry内のその公開鍵を使い、発行元を検証することができます。</li>
</ul>

<h3 id="outline_1__2_3">SSI/VCモデルの適用領域</h3>

以下の領域が有望視されています。

<ul>
<li>認証認可</li>
<li>対面での検証</li>
<li>トレーニング、資格の証明</li>
<li>透明で制御可能な権限移譲</li>
<li>デジタルな定期報告<br/>
など</li>
</ul>

<h3 id="outline_1__2_4">仕様、実装、実運用ネットワーク</h3>

[Verifiable Credential](https://www.w3.org/TR/vc-data-model/)と[DID](https://www.w3.org/TR/did-core/)についてはW3Cにて仕様の策定がなされています。その実装の1つがHyperledger [Indy](https://github.com/hyperledger/indy-node)と[Aries](https://github.com/hyperledger/aries)です。実運用されている代表的なIndyネットワークとして、非営利団体Sovrin Foundationが運営する[Sovrin](https://sovrin.org/)があります。

<h3 id="outline_1__2_5">ルートオブトラスト</h3>

特筆すべき点として、前述した通り非中央集権のコンセプトから電子認証局のようなルートオブトラストが存在しません。ではVerifierは何を根拠にRegistry上のIssuerの公開鍵を信用したら良いのでしょうか？  
ここは私見ですが、”大勢が使っているから大丈夫”という信頼がベースになるのではと思います。

<h2 id="outline_1__3">技術</h2>

<h3 id="outline_1__3_1">目的</h3>

Hyperledger ProjectのSSIに特化したOSSである、Indy(インディ)、Aries(エアリーズ)、Ursa(アーサ)について述べ、それを基盤とするSSIアプリケーションの構成、処理方式、及び構築のポイントについて説明します。

<h3 id="outline_1__3_2">モデルと技術のマッピング</h3>

![](images/%E3%83%A2%E3%83%87%E3%83%AB%E3%81%A8%E6%8A%80%E8%A1%93%E3%81%AE%E3%83%9E%E3%83%83%E3%83%94%E3%83%B3%E3%82%B0.png)  
[Daniel H Hardman](https://commons.wikimedia.org/w/index.php?title=User:Daniel_H_Hardman&action=edit&redlink=1),[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),[link](https://commons.wikimedia.org/wiki/File:VC_triangle_of_Trust.svg)

<h3 id="outline_1__3_3">Indy</h3>

モデルのRegistryにあたる、以下の性質を持つコンソーシアム型のDistributed Ledger(分散型台帳）です。

<ul>
<li>データ参照においては、パーミッション不要でパブリックにアクセスできます。（ネットワーク参加ノードになる必要もありません。）</li>
<li>ノードとしてトランザクション検証に参加するには、既にネットワークに参加している他ノードからのパーミッションが必要です。</li>
<li>前述の通り、プライバシーデータは保管されません。Issuerやトランザクション検証ノードのパブリックなDIDのみが保管されます。</li>
<li>IDに特化しています。資産交換やスマートコントラクトの能力は持っていません。</li>
<li>コンセンサスプロトコルは、ビザンチン障害トレランスベースです。
<ul>
<li>パブリックブロックチェーンで重要な要素となるインセンティブ設計はありません。</li>
<li>PoWのような改竄防御のための強い仕組みはありません。</li>
<li>PoWよりも弱い仕組みで改竄を防ぐと言えると思います。ノード参加は許可制で、3f+1ノードの内、悪意のあるノードの数がf以下であれば検証において問題は起きないプロトコルになっています。</li>
</ul>
</li>
<li>各ノードは、トランザクションをKVSとMerkle Treeで、また各トランザクションの積み重ねの中で、最新のデータ(State)をKVSとMerkle Patricia Trieで保管します。（資料を読む限り、ブロックをチェーンする構造はとらないように見えます。）</li>
<li>“SSIアプリケーションを作る”という目的の限りでは、関わりは薄くなります。自らネットワークを立ち上げたり、既存ネットワークに参加してトランザクション検証ノードを運用する場合は深く関わることになると考えます。</li>
</ul>

<h4 id="outline_1__3_3_1">Indy上のTransaction</h4>

Indy上には、Indy固有の何種類かのTransactionが保管されます。ここではメインと呼べる以下の４種類について簡単に述べます。(詳細は後編のPoCの説明にて述べます。)

<ol>
<li>NYM – Public DIDとそれに紐づく公開鍵を持ちます。一般的にDID Documentと呼ばれるモノに対し、それを構成する情報の一部を持ちます。</li>
<li>ATTRIB – Attribute。Public DIDを所有するAgentのEndpointを持ちます。一般的にDID Documentと呼ばれるモノに対し、それを構成する情報の一部を持ちます。</li>
<li>SCHEMA – VCのClaim定義を持ちます。</li>
<li>CRED_DEF- Credential Defiintion。Schemaの各Claimに対する公開鍵などを持ちます。</li>
</ol>

<h3 id="outline_1__3_4">Ursa</h3>

IndyとAriesをサポートする暗号技術ライブラリです。  
IndyとAriesの配下で動くため、SSIアプリ開発者は直接の関与や深堀は必要ないように思います。ゼロ知識証明もUrsaの担当範囲です。

<h3 id="outline_1__3_5">Aries</h3>

AgentすなわちSSIアプリケーションのコアとなるフレームワークです。  
SSIアプリ開発者はここに深く関わることになると思います。  
JavaでのSpringのような一般的なWebフレームワークのように、フレームワークの上に自前アプリが乗ることでAgentとなるイメージをするとわかりやすいと思います。

<h4 id="outline_1__3_5_1">他エージェントとの通信とプロトコル</h4>

他Agentとの通信すなわちメッセージのやり取りは、互いのフレームワークを通して行います。この通信には前述のPairwise DIDを使い、[DIDComm Protocol](https://github.com/hyperledger/aries-rfcs/tree/master/concepts/0005-didcomm)というAries独自のプロトコルの1種に則り行われます。DIDComm ProtocolはTransport-agnosticに設計されています。それはつまり、様々なネットワークプロトコル(HTTP、WebSockets、Bluetoothなど)上で機能するということです。（今回のPoCではDIDComm over HTTPで通信しています。）  
以下は、A AgentとB Agent間の通信のイメージです。  
(A Agentアプリ <---> A Agentフレームワーク) <-(DIDComm)-> (B Agentフレームワーク <---> B Agentアプリ)

Ariesは他にもいくつものProtocolを持ちます。これらは例えば、VCモデル内における各イベント（Credentialの発行、Proofの提示など）ごとに異なり、それを完了させるため何回やり取りが発生して、各シーケンスごとに何を送ればよいかなどを定めたプロトコルです。アプリ開発者は、このプロトコルを進めていくことに責務を持ちます。

まとめると大枠にVC発行やProof提示のための個々のProtocolがあり、その中の1つ1つのシーケンス、通信がDIDComm Protocolによって処理されるイメージです。

<h4 id="outline_1__3_5_2">フレームワーク機能</h4>

言い換えるとその細部をフレームワークが隠蔽してくれるものです。

<ul>
<li>Agent間のDIDCommプロトコルでのセキュアな通信</li>
<li>Indyへのアクセス（情報格納・取得）</li>
<li>Credentialの発行、署名、保存</li>
<li>Proofの提示、検証（ゼロ知識証明含む）</li>
<li>Walletの管理</li>
<li>アプリへのイベント通知、アプリからのリクエスト受付</li>
</ul>

上記により、アプリ開発者はAriesフレームワークが提供する高レベルなAPI群を適切に呼び出すことでアプリを開発できるわけです。

<h4 id="outline_1__3_5_3">aca-pyアーキテクチャ</h4>

Ariesフレームワーク実装にはいくつか種類があります（後述します）。その中でもサーバサイド用フレームワークとしては現時点でおそらく最も成熟していて、今回のPoCでも利用したaries-cloudagent-python(aca-py)について述べます。

<h5 id="outline_1__3_5_3_1">アプリとは別プロセス、そしてアプリにREST APIを提供する。</h5>

![](images/Controller-FW.png)  
まず初めに、Ariesの世界では一般的にアプリケーションと呼ぶ部分をControllerと呼びます。(この記事では以降も”アプリ”を言葉として使います。)  
Agent間のやり取りはDIDComm Protocolに則りますが、アプリとフレームワーク間については触れませんでした。  
aca-pyの特徴として、アプリとaca-pyが別プロセスで動作する点があります。そして、aca-pyはアプリにSwagger API(REST API)を提供します。ここは一般的なWebフレームワークと異なる点です。これにより開発者はアプリを好きな言語で書けるというメリットが生まれます。  
また、これまでの話からaca-pyは以下の2つのEndpointを構えることになります。

<ul>
<li>他AgentとDIDCommで通信するためのEndpoint</li>
<li>自身と1対1で紐づくアプリとHTTPで通信するためのAPI Endpoint</li>
</ul>

<h5 id="outline_1__3_5_3_2">非同期メッセージングアーキテクチャの具体例（Credentialの発行）</h5>

[![](images/Aries_architecture_issue.png)](images/Aries_architecture_issue.png)  
Credential発行のためProtocolである[Aries RFC 0036: Issue Credential Protocol 1.0](https://github.com/hyperledger/aries-rfcs/blob/main/features/0036-issue-credential/README.md)をケースに、アプリとaca-pyの間でのやりとりを述べます。  
以下、インデックス番号は処理の順序を表します。

<ol>
<li>Issuerアプリは自身のaca-py（ある意味キューと見なせます）のAPIにCredential発行オファーのメッセージをPostします。
<ul>
<li>このAPIはすぐにレスポンスを返します。</li>
<li>（大体のAPIで）正常に受け付けられたかどうかだけが返ってきます。</li>
</ul>
</li>
<li>Issuer aca-pyがメッセージを処理します。
<ul>
<li>既に接続状態にあるHolderエージェントのaca-pyとDIDComm Protocolでやりとりをします。</li>
<li>やりとりの結果は互いのローカルのストレージに保管されます。</li>
<li>VC発行のProtocolにおける状態が更新されます。上図で言うと青矢印の文言です。</li>
</ul>
</li>
<li>状態の更新が各aca-pyから各アプリに通知され、アプリの一部分である非同期のイベントハンドラー（言い換えればコールバックリスナー（馴染みは人それぞれだと思います。））が起動し、イベントを処理します。
<ul>
<li>青色の矢印、offer_sentとoffer_receivedが該当します。</li>
<li>次はHolderがCredentialのRequestメッセージを自身のaca-py APIに対して投げます。そしてまたDIDComm Protocolが走り、状態が更新されイベントハンドラーが起動し…とVC発行のProtocolが完了するまで進んでいきます。</li>
</ul>
</li>
</ol>

繰り返しになりますが、このようにP2Pで互いにメッセージを送り合いながらプロトコルを進めていきます。

開発者の責務は、この状態を適切に進めていくことです。  
イベントハンドラーはイベントをユーザに返してもよいですし、バックグラウンドの基幹システムに連携してもよいです。またイベントハンドラー内でaca-py APIを呼び返す場合も考えられます。これらはビジネスロジックの設計次第です。

アプリはaca-pyと別プロセスのため、このイベントハンドラーはAPI Endpointを持ちます。すなわち事前にaca-pyにそのエンドポイントを渡しておくWebhookになります。

<h5 id="outline_1__3_5_3_3">Proof提示・検証でのProtocol</h5>

先ほどはCredentialの発行におけるProtocolの進む様子について説明しました。ここでは別の具体例として、HolderがProofを提示してVerifierが検証するための[Aries RFC 0037: Present Proof Protocol 1.0](https://github.com/hyperledger/aries-rfcs/blob/main/features/0037-present-proof/README.md)における状態遷移を見ていきます。

Holder側の状態遷移です。  
proposal\_sent -> request\_received -> presentation\_sent -> presentation\_acked

Verifier側の状態遷移です。  
proposal\_received -> request\_sent -> presentation\_received -> verified

上記は次のように読み替えられます。数字は処理順序です。

<ol>
<li>検証のproposalがHolderからVerifierへ送られる。</li>
<li>Proof(Presentation)のrequestがVerifierからHolderへ送られる。</li>
<li>ProofがHolderからVerifierへ送られる。</li>
<li>VerifierはProofを受け取った事実をHolderに送り、検証を終わらす。</li>
</ol>

備考として、Holderのproposalからではなく、Verifierのproof requestからProtocolを開始することもできます。（今回のPoCではそうしています。）

<h4 id="outline_1__3_5_4">各種フレームワーク</h4>

Ariesを実装するフレームワークは以下のように様々なものがあり、開発が進められている模様です。各フレームワークはそれぞれ特徴を持っており、前述したaca-pyはフレームワークとアプリが別プロセスになりますが、aries-framework-dotnetは、一般的なWebフレームワークと同じでアプリと1つのプロセスになって動作します。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python">aries-cloudagent-python(aca-py)</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-javascript">aries-framework-javascript</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-go">aries-framework-go</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-dotnet">aries-framework-dotnet</a></li>
</ul>

また以下は上記フレームワークを使って開発が進められているモバイルアプリ型のHolder Agentです。（ここから言えることは、これらのフレームワークを使ってHolder Agentを自作することができると考えます。）

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobileagent-xamarin">aries-mobile-agent-xamarin</a>: aries-framework-dotnetを基盤にしています。</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native">aries-mobile-agent-react-native</a>: aries-framework-javascriptを基盤にしています。</li>
</ul>

<h2 id="outline_1__4">参考にした資料</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.edx.org/">edX</a>
<ul>
<li>Introduction to Hyperledger Sovereign Identity Blockchain Solutions:Indy,Aries&amp;Ursa</li>
<li>Becoming a Hyperledger Aries Developer</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://wiki.hyperledger.org/download/attachments/20024919/Understanding%20Hyperledger%20Indy%20Ledger.pdf?version=1&amp;modificationDate=1571126012000&amp;api=v2">Understanding Hyperledger Indy Ledger</a></li>
</ul>

---

以上が前編になります。  
最後までお読みいただきありがとうございました。

後編は[こちら](/ssi-poc-agify-latter/)からご覧ください。
