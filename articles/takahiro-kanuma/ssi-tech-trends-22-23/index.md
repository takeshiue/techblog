---
title: Hyperledger Ariesを中心にSSIの技術的な動向について(2022年後半~2023年前半)
published: '2023-05-15'
updated: '2024-11-21'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 この記事では、Hyperledger Indy/Ariesを中心に、私が観測できた2022年後半から2023前半までのSSIの技
  […]
cover: images/eyecatch-dec-id-2-768x432.jpg
thumbnail: images/eyecatch-dec-id-2-375x211.jpg
legacy_images:
  eyecatch-dec-id-2-768x432.jpg: /wp-content/uploads/2023/05/eyecatch-dec-id-2-768x432.jpg
  eyecatch-dec-id-2-375x211.jpg: /wp-content/uploads/2023/05/eyecatch-dec-id-2-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事では、Hyperledger Indy/Ariesを中心に、私が観測できた2022年後半から2023前半までのSSIの技術的な動きを述べたいと思います。[ToIP Technology Stack](https://trustoverip.org/toip-model/)のレイヤー2と3、すなわちEntity間の通信(e.g. DIDComm)と、その上での、Issuer/Holder/Verifierで作られる所謂Trust TriangleにおけるVC発行とVP検証のレイヤーにおける話がメインです。

**大きな流れとしては、Ariesの脱Indyがあると思います。**

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 1. Indy AnonCredsの現状</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 備考</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 2.  AIP2.0とAries Framework実装</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 2.1 オープンスタンダード</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_1"><span class="outline__number">2.1.1</span> W3C、DIF、Aries、OIDCの各仕様の関係の全体像</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_2"><span class="outline__number">2.1.2</span> DIFへのエクスポート</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_3"><span class="outline__number">2.1.3</span> W3C/DIFからAIP2.0へのインポート</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 2.2 各Aries Frameworkの実装状況(本記事公開時点)</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> AFJ(Aries Framework JavaScript) 0.3.3</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> ACA-Py(Aries Cloud Agent – Python) 0.8.1</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 3. EUDI Walletの動き</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">1. Indy AnonCredsの現状</h2>

Indy/Ariesで使われるVC種別の1つである[Indy AnonCreds](https://hyperledger-indy.readthedocs.io/projects/sdk/en/latest/docs/design/002-anoncreds/README.html)は、各種VCと比較して、プライバシー保護機能に最も優れているのが大きな特徴だと考えます。(詳細は後述の備考を参照ください。)

また、現時点で世界で最も広く使われているVC種別であるということをコミュニティは以下で強調しています。  
[Announcing Hyperledger AnonCreds: Open Source, Open Specification Privacy Preserving Verifiable Credentials](https://www.hyperledger.org/blog/2022/11/15/announcing-hyperledger-anoncreds-open-source-open-specification-privacy-preserving-verifiable-credentials)

このIndy AnonCredsを含むIndy/Aries全体に対し、Identity Womanとして業界で有名な[Kaliya Young氏](https://twitter.com/IdentityWoman)が2022年9月に以下の自身のブログ記事にて、そのチャレンジングな面、および懸念点を表明し、業界で反響を呼びました。  
[Being “Real” about Hyperledger Indy & Aries / Anoncreds](https://identitywoman.net/being-real-about-hyperledger-indy-aries-anoncreds/)

Young氏は、その中でIndy AnonCredsに関しても懸念点を挙げており一部を抜粋します。（詳細は記事をご参照ください。）

<ul>
<li>データフォーマットが<a class="wp-editor-md-post-content-link" href="https://www.w3.org/TR/vc-data-model/">W3CのVCs Data Model</a>に準拠していない。</li>
<li>署名アルゴリズムにRSAを用いており古い。</li>
<li>Indy AnonCreds自体の仕様が明確にドキュメント化されておらず、明確な存在がIndy SDKのコードしかない。</li>
</ul>

上記に加えたIndy/Ariesに対する諸々の懸念に対し、最近界隈でプレゼンスを発揮している[Indicio](https://twitter.com/IndicioID)のCTO、[Sam Curren](https://twitter.com/TelegramSam)氏が以下の記事で、いくつか誤解があると同月に反論を出しています。

[Hyperledger Aries is the Present and the Future of Internet-Scale Trusted Verifiable Credential Ecosystems](https://indicio.tech/hyperledger-aries-is-the-present-and-the-future-of-internet-scale-trusted-verifiable-credential-ecosystems/)

そのような中でAnonCredsは、以下の記事の通り、2022年11月にその仕様プロジェクトがIndy配下から独立してHyperledger直下に置かれました。記事によれば、今後はW3C VCs Data Modelへの準拠を目指し、さらに国際標準化団体まで持っていくかもしれないということです。また、その仕様には以下の通り、Indy Ledgerに依存しない、すなわちLedger Agnositicの形を目指すことが明記されています。

<blockquote><p>
  This is a proposal for version v1.0 of AnonCreds which aims at AnonCreds being ledger agnostic.
</p></blockquote>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.biometricupdate.com/202211/anoncreds-graduate-to-hyperledger-project-for-vcs-with-zero-knowledge-proof">AnonCreds graduate to Hyperledger project for VCs with zero-knowledge proof</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://hyperledger.github.io/anoncreds-spec/">Hyperledger Project: AnonCreds Spec</a></li>
</ul>

<h3 id="outline_1__1_1">備考</h3>

各種VCの特徴と比較については、以下のコンテンツが参考になります。

<ul>
<li>Covid-19 Credentials Initiativeのホワイトペーパー
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.lfph.io/wp-content/uploads/2021/02/Verifiable-Credentials-Flavors-Explained.pdf">Verifiable Credentials Flavors Explained</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.lfph.io/wp-content/uploads/2021/04/Verifiable-Credentials-Flavors-Explained-Infographic.pdf">Verifiable Credentials Flavors Explained (Infographic)</a></li>
</ul>
</li>
<li>Indicioの記事
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://indicio.tech/five-things-you-need-to-know-about-json-ld-credentials-in-hyperledger-aries-cloudagent-python/">Five Things You Need to Know About JSON-LD Credentials in Hyperledger Aries Cloudagent Python</a></li>
</ul>
</li>
<li>Evernymの記事
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/blog/categorizing-verifiable-credentials/">Categorizing Verifiable Credentials</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/blog/how-does-a-verifier-know-the-credential-is-yours/">How Does a Verifier Know the Credential is Yours?</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/blog/bbs-verifiable-credentials/">Why the Verifiable Credentials Community Should Converge on BBS+</a></li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0646-bbs-credentials/README.md">Aries RFC 0646: W3C Credential Exchange using BBS+ Signatures</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://hyperledger.github.io/anoncreds-spec/#introduction">AnonCreds Specification: 4.Introduction</a></li>
</ul>

<h2 id="outline_1__2">2.  AIP2.0とAries Framework実装</h2>

W3Cや[DIF(Decentralized Identity Foundation)](https://identity.foundation/)よりも仕様策定が先行していたために結果的に独自的になり、その部分が批判されがちなAriesですが、それは最新ではない[AIP1.0(Aries Interop Profile)](https://github.com/hyperledger/aries-rfcs/blob/main/concepts/0302-aries-interop-profile/README.md#aries-interop-profile-version-10)の話だと考えます。（Profileとは前述のToIP Layer1,2,3を実現するための仕様セットです）

最新の[AIP2.0](https://github.com/hyperledger/aries-rfcs/blob/main/concepts/0302-aries-interop-profile/README.md#aries-interop-profile-version-20)からはDIF持ちの仕様群をインポートしており、相互運用性を高めています。その結果Indy LedgerやAnonCredsに依存しない形を取ることができ、W3C VC Data Model準拠のJSON-LD Credentialsを発行できます。

以下では、その仕様群の関係と、AFJやACA-PyなどのAries Framework実装の現況について述べます。

<h3 id="outline_1__2_1">2.1 オープンスタンダード</h3>

<h4 id="outline_1__2_1_1">W3C、DIF、Aries、OIDCの各仕様の関係の全体像</h4>

私が把握した中ではW3C及びDIFが抱えるSSIに関する仕様は現在25個前後あります。  
そこにAriesのAIP2.0、さらに[OIDC4VCI](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0.html) / [VP](https://openid.net/specs/openid-connect-4-verifiable-presentations-1_0-07.html)を加えることで、SSIのオープンスタンダードの全体像が見えてくると考えます。

オランダの[TNO](https://www.tno.nl/en/technology-science/technologies/self-sovereign-identity/)という企業が、前述したToIP Technology Stackのレイヤーごとに、これらの団体が保持する各仕様を分類し、互いの関係を整理した結果をGitHubで公開しています。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://tno-ssi-lab.github.io/standardisation-overview/docs.html">ドキュメント版</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://tno-ssi-lab.github.io/standardisation-overview/">グラッフィック版</a></li>
</ul>

各仕様に対し、compatible with/competitive toが書かれており、他の仕様との関係がわかるようになっています。SSI/DID/VCの現状の全体像を把握するのに役立つと思います。  
例として、以下のように読むことができます。

*Layer3において、Ariesから移管されたDIFのIssue Credential Protocol 3.0はDIDCommと共生可能で、OIDFのOIDC4VCIと競合する。*

ここからは、Ariesに焦点を絞ります。Ariesの相互運用性の動きは、W3CとDIFに対し仕様のインポートとエクスポートの2面があります。

<h4 id="outline_1__2_1_2">DIFへのエクスポート</h4>

<ul>
<li>Layer2のDIDComm <a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/concepts/0005-didcomm/README.md">v1</a>は、エクポート後、DIFにて<a class="wp-editor-md-post-content-link" href="https://identity.foundation/didcomm-messaging/spec/v2.1/">v2</a>にアップデートされています。</li>
<li>Layer3の<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0453-issue-credential-v2/README.md">Issue Credential</a> / <a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0454-present-proof-v2/README.md">Present Proof Protocol</a> v2は、エクスポート後、DIFにて<a class="wp-editor-md-post-content-link" href="https://github.com/decentralized-identity/waci-didcomm">WACI-DIDComm Profile</a>の中でv3にアップデートされています。</li>
</ul>

<h4 id="outline_1__2_1_3">W3C/DIFからAIP2.0へのインポート</h4>

<ul>
<li>DIFでv2にアップグレードされたDIDCommを逆輸入しています。</li>
<li>W3CのVCs Data Modelに則ったJSON-LD Credentials（とそのVP）を扱うことができます。</li>
<li>DIFの<a class="wp-editor-md-post-content-link" href="https://identity.foundation/credential-manifest/">Credential Manifest</a>: VC発行プロトコル上でのデータモデルの仕様です。主となる概念を記載します。
<ul>
<li>Manifest: IssuerがHolderに送るVC発行オファーメッセージのデータモデル</li>
<li>Application: HolderがIssuerに送るVC要求メッセージのデータモデル</li>
<li>Fullfilment: IssuerがHolderに送るVC発行メッセージのデータモデル</li>
</ul>
</li>
<li>DIFの<a class="wp-editor-md-post-content-link" href="https://identity.foundation/presentation-exchange/">Presentation Exchange</a>: VP提示検証プロトコル上でのデータモデルの仕様です。主となる概念を記載します。
<ul>
<li>Presentation Definition: VerifierがHolderに送るVP要求メッセージのデータモデル</li>
<li>Presentation Submission: HolderがVerifierに送るVP提示メッセージのデータモデル</li>
</ul>
</li>
</ul>

<h3 id="outline_1__2_2">2.2 各Aries Frameworkの実装状況(本記事公開時点)</h3>

<h4 id="outline_1__2_2_1">AFJ(Aries Framework JavaScript) 0.3.3</h4>

<ul>
<li>AIP2.0をフルサポートしています。</li>
<li>特筆すべき点が2つあります。
<ol>
<li>Layer3でAriesと競合する<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-javascript/tree/main/packages/openid4vc-client">OpenID4VCIのHolder用パッケージ</a>の開発が進められています。
<ul>
<li>OIDC4VCIのフローの実装は、後述するSphereonのOSSを利用しています。</li>
<li>発行されたVCのIssuerによる署名の検証、及びWalletへのVCの保存はAFJのコードで対応しています。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://animo.id/">AnimoSolutions</a> CTOのTimo Glastra氏の<a class="wp-editor-md-post-content-link" href="https://twitter.com/TimoGlastra/status/1639194377741537282">ツイート</a>で、v0.4からIndy SDK/Ledgerに完全に依存せずにAFJを利用できるとのことです。</li>
</ol>
</li>
</ul>

<h4 id="outline_1__2_2_2">ACA-Py(Aries Cloud Agent – Python) 0.8.1</h4>

AIP2.0の大部分は実装済みで、現在v1.0のメジャーアップデートに向かっている最中の模様です。v1.0ではAIP2.0を完全に実装するようです。（詳細は以下をご参照ください。）

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python/blob/main/SupportedRFCs.md#aip-20">Aries AIP and RFCs Supported in Aries Cloud Agent Python</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python/releases/tag/1.0.0-rc1">ACA-Py 1.0.0-rc1</a></li>
</ul>

<h2 id="outline_1__3">3. EUDI Walletの動き</h2>

EUDI(European Digital Identity) Walletにおいては、これまでIndy/Aries界隈をリードしてきたEvernymを買収したAvastなどにより、既にいくつかのパイロットプロジェクトの開発が進められていると認識してます。（以下の2022年12月の記事をご参照ください。）  
[EU Digital Identity Wallet Consortium selected for large-scale pilot](https://www.biometricupdate.com/202212/eu-digital-identity-wallet-consortium-selected-for-large-scale-pilot)

その中で2023年2月にEuropean CommissionがEUDI Walletの[ARF(Architecture and Reference Framework)](https://digital-strategy.ec.europa.eu/en/library/european-digital-identity-wallet-architecture-and-reference-framework)を発表しました。

このARFは、一般に知られている標準とプラクティスに則り、相互運用性のあるEUDI Walletを開発するための仕様群ですが、その中で前述した[OpenID4VCI/VPが採択されています。](https://twitter.com/lissi_id/status/1625412245994844164)

その流れを受けて、これまでIndy/Aries界隈をリードしてきた、ヨーロッパの企業、団体である[Lissi](https://twitter.com/lissi_id)と[IDUnion](https://twitter.com/IDunion_SCE)がOpenID4VCI/VPに対応する[動きを見せています。](https://twitter.com/lissi_id/status/1631290387934445569)

またヨーロッパとOpenID繋がりの動きでは、オランダの[Sphereon](https://twitter.com/niels_klomp/status/1624047394944868353)という企業が、OIDC4VCI/VPの[実装をGitHubで公開しています。](https://github.com/Sphereon-Opensource)

<h2 id="outline_1__4">おわりに</h2>

先月(2023年4月)、世界最大のアイデンティティのカンファレンス/ワークショップである[IIW#36(Internet ID Workshop)](https://twitter.com/idworkshop)が開催されました。この記事の内容から、さらなる進展が成されているのではないかと思います。また情報をキャッチアップしていきたいです。

次回の私の記事では、ACA-PyとAFJを用いて、W3C VC Data Modelに準拠する**JSON-LD Credentialsの発行とVP検証**を試した記録を発信したいと思います。

以上でこの記事を終わります。  
どなたかのお役に立てたならば幸いです。
