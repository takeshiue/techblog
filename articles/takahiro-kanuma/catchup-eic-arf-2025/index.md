---
title: EUDIW ARF v2.0やEIC2025に関するキャッチアップ
published: '2025-07-01'
updated: '2025-08-21'
categories:
- ai
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスでVerifiable Credentialsの研究をしている開発者の神沼@t_kanumaです。 本稿は、以下の記事の続編として執筆したものです。 2024年の分散型アイデンティティ領域の潮流の考
  […]
cover: images/eyecatch-dec-id-3-768x432.jpg
thumbnail: images/eyecatch-dec-id-3-375x211.jpg
legacy_images:
  eyecatch-dec-id-3-768x432.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-768x432.jpg
  eyecatch-dec-id-3-375x211.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスでVerifiable Credentialsの研究をしている開発者の神沼[@t\_kanuma](https://x.com/t_kanuma)です。

本稿は、以下の記事の続編として執筆したものです。

[2024年の分散型アイデンティティ領域の潮流の考察とKERIについて](/domain-overall-keri/)

当時は「EUDI Wallet – Architecture and Reference Framework(以下、ARF)」のバージョンが1.4でしたが、2025年6月現在、ARFはv2.0にアップデートされています。本記事では、前回の記事で深掘りしたいと述べていたポイントを中心に、最新のARF v2.0やEIC2025で得た情報を整理しつつ、自身の理解や注目点について記録しておきたいと思います。

もし誤った理解や違和感のある表現等があれば、ぜひコメント等でご指摘いただければ幸いです。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> インプットした情報</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 1. EIC 2025</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 1.1 AIdentity</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 1.2 ユースケースの一部としての電子署名</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 1.3 Business Wallet / Organization Wallet</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 2. ISO mDL / mdoc</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 2.1 AAMVA Trusted List の解析</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 2.2 ISO 18013-7</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 3. EUDIW ARF v2.0.0</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 3.1 Digital Credentials API</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 3.2 Trusted List</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 3.3 Wallet Unit Attestation</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 最後に</a></li></ul>
</div>

<h2 id="outline_1__1">インプットした情報</h2>

前回の記事以降、以下のような新たな情報をキャッチアップしました。

<ul>
<li>EIC 2025(European Identity and Cloud Conference 2025)</li>
<li>ISO mDL/mdoc関連
<ul>
<li>ISO 18013-7:2024</li>
<li>AAMVA Trusted List</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/architecture-and-reference-framework-main.md">EUDIW ARF v2.0.0</a></li>
</ul>

<h2 id="outline_1__2">1. EIC 2025</h2>

<h3 id="outline_1__2_1">1.1 AIdentity</h3>

昨年に引き続き、EIC2025を聴講しました。分散型アイデンティティに関するセッションも引き続き活発でしたが、今年の最大のテーマは「AIとアイデンティティ(AIdentity)」でした。

AIdentityに関する自身が聴講したセッション数を比較すると、昨年は18件だったのに対し、今年は32件と大きく増えており、注目度の高さが伺えます。

AIdentityには大きく2つの側面があると理解しています。

<ol>
<li>AI for Identity: IAM(Identity and Access Management)やIGA(Identity Governance and Administration)といった既存の枠組みに生成AIを組み込み、効率化やセキュリティ強化を図る取り組み。</li>
<li>Identity for AI: AIエージェントそのものを対象とし、アイデンティティをどのように付与・管理するかという側面。</li>
</ol>

特に後者のIdentity for AIについて、以下のような議論やトピックが挙げられていました。

<ul>
<li>AIエージェントが人間の代理として自律的に行動する時代において、「誰が所有者で」「誰のために行動しているのか」といった情報の明確化が求められている。</li>
<li>AIエージェントをIAM上の主体として扱い、人間と同様に認証・認可・監査の対象とするという考え方が広まりつつある。</li>
<li>認証・認可の基盤として、OAuth 2.xやMCP等、AIエージェント向けのフローの標準化が進められている。</li>
<li>AIエージェントによるデータおよびサービスへのアクセスが増加する中、アクセス制御ポリシーの高度化や行動ログの監査性がますます重要になっている。</li>
<li>AIによるなりすましや不正利用に対する対策として、「Proof of Personhood(人間性の証明？)」への注目が高まっており、プライバシー保護と両立させた信頼性のあるエコシステムの構築が模索されている。</li>
</ul>

これらの動きは、将来的にはVerifiable CredentialsやDigital Identity Walletとも結びついてくる可能性があると考えられ、今後も注視していきたい分野です。

<h3 id="outline_1__2_2">1.2 ユースケースの一部としての電子署名</h3>

まずEUDIWにおける主要機能は以下の3つだと理解しています。

<ul>
<li>PIDやQEAAなどのAttestation(いわゆるVerifiable Credentials)</li>
<li>Qualified Electronic Signature(QES)</li>
<li>Pseudonyms: 各Relying Partyに対して異なる公開鍵ペアを用いた認証手法(標準としてFIDO2、実装としてPasskeyが該当)</li>
</ul>

今年のEICでは、複数のセッションにおいてEUDIWのユースケースにおける電子署名の存在が強調されている点が印象的でした。ARFではAttestationが主要なトピックとして扱われていますが、例えば以下のような一連のプロセスにおいて、電子署名との組み合わせがユースケースの中で意識されていると感じました。

<ol>
<li>PIDの提示による身元確認</li>
<li>Attestationの提示によるアクセス権や認可の取得</li>
<li>その結果として契約や規約への同意を電子署名で実施</li>
</ol>

<h3 id="outline_1__2_3">1.3 Business Wallet / Organization Wallet</h3>

今年のEICにおいて、分散型アイデンティティ関連のセッションの中で目立っていたトレンドの1つがBusiness Wallet(組織向けウォレット)の話題でした。

ARFでも、法人によるPID/Wallet運用の可能性が記述されていますが、とあるセッションでは、これまでのEUDIWのユースケースでは、個人向けの身元確認・当人認証が主題であり、企業・組織のユースケースが軽視されているという課題意識が共有されていました。

提示された具体的なユースケースは以下の通りです。

<ul>
<li>新たなビジネスパートナーのオンボーディング(Know your Supplier / Know your Business)</li>
<li>法人名義での銀行口座開設(KYC)</li>
<li>他国での支社開設</li>
<li>会社代表者が法人を代表して行動する場合の証明</li>
</ul>

重要な動きの一つとして捉えられるのが、2025年9月に終了予定のパイロットプロジェクトである[EWC](https://eudiwalletconsortium.org/)の後を継ぐ形で、[WE BUILD](https://www.webuildconsortium.eu/)というコンソーシアムが新たに立ち上がり、Business Walletに特化したパイロットプロジェクトを実施するという取り組みです。

他には、Business Walletは単独では存在しえず、自然人のWalletとの連携が不可欠である点が強調されていました。ここに通じると予想している事として、ARFにおいて[Wallet-to-Wallet Interaction](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/discussion-topics/j-wallet-to-wallet-interactions.md)が議論されています。また技術的には、個人向けWalletがモバイルデバイスベースであるのに対し、法人向けは常時稼働するサーバーサイドWalletが前提とされ、業務システムとの統合性が重視されている説明もありました。

取り扱うVerifiable Credentialsの種類についても説明があり、eIDAS 2.0の文脈においては組織用のPIDであるLPID(Legal Person Identification Data)があり、EU Digital Company Law Directiveという枠組みの中では、EU Company Certificate(EUCC)やDigital Power of Attorney(PoA)といった要素も存在している模様です。

私自身、現在の研究テーマがKERIやvLEIであるため、この領域はまさに注視すべき対象です。vLEIはBusiness Walletを前提とした仕組みですが、EU圏内においてはLPID等の標準が整備されつつあり、vLEIはEU内では第一選択肢にはなりにくく、クロスボーダーでの利用に使われる可能性の方が高いのではないかと思っています。

まだ個人向けほど注目されてはいませんが、Relying Partyにおける不正行為やなりすましの防止や検出、コンプライアンス対応、透明性の確保といったビジネス上の観点から、今後確実に重要度が増していくと考えられます。

<h2 id="outline_1__3">2. ISO mDL / mdoc</h2>

<h3 id="outline_1__3_1">2.1 AAMVA Trusted List の解析</h3>

Trusted Listに対する理解を深める上で、実際にその実例を確認することが有効だと考えました。以下の理由から、解析対象としてAAMVAが運用するTrusted List(VICAL)を選びました。

<ul>
<li>EUのeIDAS 2.0のTrusted Listは現時点ではまだ整備中である。(未公開?)</li>
<li>日本のマイナンバーカードmdocではTrusted Listが存在しないと思われる。</li>
<li>VICALは実運用されており公開されている、かつISO 18013-5に準拠している。</li>
</ul>

このTrusted ListはCBOR形式のファイルであり、中にX.509証明書群が含まれています。解析の目的は、ISO 18013-5で定義されているTrust ModelおよびCertificate Profileに対し、実際の実装が一致していることを確認することでした。（実際に抽出し一致することを確認できました。)

VICALの規約により詳細をここで開示することはできませんが、理解を深めるための実践的アプローチの一例として紹介しました。

<h3 id="outline_1__3_2">2.2 ISO 18013-7</h3>

ISO 18013-7はmDL/mdocのRemote Presentationに関する標準です。  
こちらも文書の規約上、技術的な内容には具体的に触れられませんが、後述するDigital Credentials APIに関連して、OID4VPにおいてどのようにオプションを絞るかが、1つのポイントになっている印象を受けました。

<h2 id="outline_1__4">3. EUDIW ARF v2.0.0</h2>

<h3 id="outline_1__4_1">3.1 Digital Credentials API</h3>

前回の記事の中で、現在のメインストリームにおいてはWallet Attestationがホットトピックであると述べましたが、それと並行して、リモート提示におけるVerifierからHolderへのCredential提示要求に対し、User AgentとWalletがどう連携するかという点も、非常に重要なテーマになっていると思います。

v1.4では明記されていなかったこの領域について、v2.0ではDigital Credentials APIに関する記述が新たに追加されました。

本トピックに関しては、間接的な事項になりますが別途以下の記事で解説していますので、ご興味があればご覧ください:

[OID4VPのSession Fixationについての整理](/oid4vp-session-fixation/)

<h3 id="outline_1__4_2">3.2 Trusted List</h3>

Trusted Listにおいて、v1.4では以下の概念レベルの記述にとどまり、PIDやAttestation、Access Certificate等のトラストモデルにおける具体的な実装、特に公開鍵証明書のフォーマットについては各加盟国に委ねるというスタンスでした。

<blockquote><p>
  This trust model does not presume a specific implementation. In particular, the use of term ‘certificate’ does not imply a specific format. Depending on implementation, it may be an X.509 certificate or another format specified in the context of any other trust framework. Similarly, a ‘Certificate Authority’ may be implemented as a ‘classical’ X509-based CA according to [RFC5280] and [RFC3647], or as a trusted third party binding public keys to entities in any other trust framework.
</p></blockquote>

引用元：[ARF v1.4.0: 6. Trust model](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v1.4.0/docs/arf.md#6-trust-model)

一方、v2.0では次のように記述が変更されており、非QualifiedなEAAを除いて、PKI/X.509証明書を用いることが明示されている模様です。

<blockquote><p>
  For Access Certificates, PIDs, qualified EAAs, and PuB-EAAs, interoperability is essential (Section 4.2.2) and is achieved by using a PKI following X.509 certificate standards (RFC5280, RFC3647). Non-qualified EAAs may adopt alternative trust models and verification mechanisms.
</p></blockquote>

引用元：[ARF v2.0.0: 6. Trust model](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/architecture-and-reference-framework-main.md#6-trust-model)

<h3 id="outline_1__4_3">3.3 Wallet Unit Attestation</h3>

このトピックは分量が多いため、以下の記事に分けました。

[EUDIW ARF v2におけるWallet Unit Attestationの整理](/eudiw-arf-v2-wua/)

<h2 id="outline_1__5">最後に</h2>

簡潔ではありますが、EIC2025やEUDIW ARFを中心とした最近の動向について、自身の理解を整理しつつキャッチアップを行いました。今後もこの領域の変化を引き続き追っていく所存です。

本記事が、どなたかのお役に立てれば幸いです。
