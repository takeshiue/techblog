---
title: EUDIW ARFのアップデートを追ってみる (v2.6 ~ v2.7.3)
published: '2026-06-26'
updated: '2026-07-09'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室でVerifiable Credentialsの研究開発をしている神沼@t_kanumaです。 前回の記事ではv2.4.0からv2.6.0への更新内容を整理しました。今回はその続編としてv2
  […]
cover: images/eudiw-ref-impl.png
thumbnail: images/eudiw-ref-impl.png
legacy_images:
  eudiw-ref-impl.png: /wp-content/uploads/2025/08/eudiw-ref-impl.png
---

<figure class="wp-block-audio"></figure>

こんにちは。GMOグローバルサイン・ホールディングスCTO室でVerifiable Credentialsの研究開発をしている神沼[@t\_kanuma](https://x.com/t_kanuma)です。

[前回の記事](/eudiw-arf-update-24-26/)ではv2.4.0からv2.6.0への更新内容を整理しました。今回はその続編としてv2.6.0からv2.7.3（2025/11/13リリース）へのアップデートを追っていきたいと思います。

2026年5月に開催されたEuropean Identity Conferenceにおいても、（あくまで個人的に注目したセッションの範囲内ではありますが）Agentic AIとIdentityに関するセッションはおおよそ15件、一方EUDI WalletやVerifiable Credentialsに関するセッションはおおよそ25件と、年末のリリースを間近に控えていることもあり、これらを取り巻く盛り上がりはさらに加速しているように感じました。それゆえ、引き続きアップデートを追いかけておくことは今後に向けて非常に有益だと感じており、少しずつでも理解を深めていきたいと考えています。

もし誤った理解や違和感のある表現があれば、ぜひご指摘ください。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> v2.6.0からv2.7.3への主要なアップデート</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Topic F: Digital Credentials API</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Topic P: Wallet Instance – WSCA間のインターフェース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> Topic R: ユーザーのデバイスに対する認証</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 背景：WSCDの定義の明確化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> WSCDとキーストアの分離</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 認証におけるユーザ負担の軽減</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> まとめ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> Topic S: Certificate Transparency</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> おわりに</a></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1">v2.6.0からv2.7.3への主要なアップデート</h2>

[Change Log](https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#16-change-log-v272)を見ると、Discussion Topic F, P, R, SがARF本体およびAnnex 2へ統合されたことが大きな変更点です。

それぞれを詳しく見ていきます。

<h2 class="wp-block-heading" id="outline_1__2">Topic F: Digital Credentials API</h2>

<ul class="wp-block-list">
<li>背景: <a href="https://eudi.dev/2.7.3/discussion-topics/f-digital-credential-api/">Discussion Topic F</a></li>
<li>反映先: <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#4431-introduction">4.4.3.1</a>, <a href="https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.7.3/docs/annexes/annex-2/annex-2.02-high-level-requirements-by-topic.md#a23-high-level-requirements">Annex 2 (OIA_08)</a></li>
</ul>

大枠での大きな変更はありません。 引き続き、Digital Credentials API（DC API）がW3C勧告（Recommendation）となり実装が普及次第、そのサポートが必須になるという方針です。現状、まだDC APIの仕様はDraft状態であるため必須ではなく、引き続きカスタムURIを使うことが許容されていると理解しています。

細かな変更点としては、以下のようなものが挙げられます。

<ul class="wp-block-list">
<li>DC APIの実装が満たすべき、機能性、中立性、プライバシー、およびガバナンスに関する重要な期待事項がARF本体に追記されています。その中では、ユーザーによるウォレット選択において、Attestaionの提示時だけではなく、発行時においてもDC APIを使うことが必須になることが明示されています。</li>
<li>Cross DeviceフローにおけるUser AgentとWallet Instanceの間のCTAPプロトコルにて、以下の特定の要求事項が追記されています。
<ul class="wp-block-list">
<li>短距離トランスポート（BLE, NFC, USB）を優先するが、Hybridトランスポート方式（BLEによる近距離に存在することの証明に加えて、データ通信ではインターネット上のリレーサーバを介する方式）もサポートしなければならないとされています。</li>
<li>Hybrid方式において、ブラウザおよびOSはEUの監視配下にあるトンネルエンドポイントをサポートしなければならず、またユーザーはトンネルエンドポイントを選択できることが望ましいとされています。（これは、例えばGoogleなど特定のサービスプロバイダに依存しないことを目的とするためにあると理解しています。）</li>
</ul>
</li>
</ul>

<h2 class="wp-block-heading" id="outline_1__3">Topic P: Wallet Instance – WSCA間のインターフェース</h2>

<ul class="wp-block-list">
<li>背景: <a href="https://eudi.dev/2.7.3/discussion-topics/p-secure-cryptographic-interface-between-the-Wallet-Instance-and-WSCA/">Discussion Topic P</a></li>
<li>反映先: <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#45-wscd-architecture-types">4.5 WSCD architecture types</a></li>
</ul>

Topic Pでは、Wallet InstanceとWallet Secure Cryptographic Application（WSCA）の間のインターフェースについて、調和（harmonization）の必要性が議論されています。ここでの”harmonization”とは、間のインターフェース仕様を統一すべきかどうかという論点を指していると解釈しています。

議論の背景として、WSCAを誰が提供するのかによって状況が異なる点が挙げられています。具体的には、Wallet Providerが提供する場合と、WSCAの背後に位置するWallet Secure Cryptographic Device（WSCD）のProviderが提供する場合では、責任分界点や実装形態が異なることが指摘されています。前者では、WSCAとして例えばJava Cardアプレットが挙げられると思いますが、WalletもWSCAも自社提供であるため、インターフェースは自由に設計できる一方、後者ではWallet ProviderはWSCD Providerが定めたAPI（例: OS標準のAPI）に合わせるしかないといったことが考えられます。

検討にあたっては、既存のHLR（High-Level Requirements）の各項目の整理、および既存技術の整理がまずされています。WSCAの候補としては、Android Keystore API、Apple Keychain Services/CryptoKit、JavaCardアプレット、PKCS#11モジュール、KMIPクライアントなどが挙げられています。WSCDとしては、eSIM、eSE、リモートHSMが明示されているほか、Android環境ではStrongBoxやTEE、Apple環境ではSecure Enclaveについて言及されています。

このように、多様な実装方式を踏まえて検討が行われた模様ですが、最終的にARF Annex 2への新たなHLRの追加や既存要件の変更は提案されていません。 (これは、WSCDのアーキテクチャごとにWSCAが異なるのは自然であり、それを無理に統一する必要はないという結論だと解釈しています。)

その代わりとして、WSCAとWSCDは必ずしも密結合されたコンポーネントではないことが明確化され、反映されています。これにより、WSCAはWSCDの種類に応じて様々な形態で実装され得ること、また両者の関係は必ずしも一対一ではないことが、より明確化された形になったと理解しています。

<h2 class="wp-block-heading" id="outline_1__4">Topic R: ユーザーのデバイスに対する認証</h2>

<ul class="wp-block-list">
<li>背景: <a href="https://eudi.dev/2.7.3/discussion-topics/r-authentication-of-user-to-device/">Discussion Topic R</a></li>
<li>反映先: <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#22-identification-and-authentication">2.2</a>, <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#432-components-of-a-wallet-unit">4.3.2</a>, <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#6533-wallet-unit-requests-user-to-set-up-two-user-authentication-mechanisms">6.5.3.3</a>, <a href="https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.7.3/docs/annexes/annex-2/annex-2.02-high-level-requirements-by-topic.md#a2323-topic-40---wallet-instance-installation-and-wallet-unit-activation-and-management">Annex 2 Topic 40</a></li>
</ul>

<h3 class="wp-block-heading" id="outline_1__4_1">背景：WSCDの定義の明確化</h3>

従来のARFでは、暗号鍵を管理するセキュアなデバイスはWSCDとして定義されており、TEEやSecure Enclaveのように、LoA Highを満たせるか不確定なものもWSCDに含まれていました。LoA Highはあくまで別に課された要件にすぎず、WSCDの定義自体には含まれていなかったと理解しています。

また、あらゆる暗号操作の前にWSCA/WSCDレイヤーでのユーザー認証が求められており、これはOS認証とは概念的に別のレイヤーです。実装によってはユーザーが二重に認証を求められる場合があり、PIDの提示もイベントチケットの提示も同じ厳格さが求められることになっているなどユーザー体験が最適化されていない面があったと理解してます。

Topic Rでは、これらが以下のように整理されました。

<h3 class="wp-block-heading" id="outline_1__4_2">WSCDとキーストアの分離</h3>

まず、WSCDはLoA Highの評価を満たすデバイスであることが明確化されました。PIDやWUA（Wallet Unit Attestation）など、本人確認の根幹に関わる暗号鍵はここで管理されます。

そして、LoA Highの要件を満たさないものはKeystore（KS）として分離されました。Keystoreはハードウェアに裏付けられた鍵管理の仕組みであり、SE、TPM、TEE、Secure Enclave、リモートHSMなどが例として挙げられています。LoA Highの評価は求められず、高い保証レベルを必要としないアテステーションの鍵を管理する用途が想定されています。

<h3 class="wp-block-heading" id="outline_1__4_3">認証におけるユーザ負担の軽減</h3>

この分離がユーザー体験に直結します。WSCDで管理される鍵を使う場合、認証は2段階になります：

<ol class="wp-block-list">
<li>Wallet InstanceへのOS認証</li>
<li>WSCA/WSCDによる認証（例：SE自体のPIN入力、リモートHSMへのネットワーク認証など）</li>
</ol>

キーストアで管理される鍵であれば、No.2のWSCA/WSCDによる認証が不要となります。ユーザーから見れば、OS認証1回で暗号操作まで完了します。日常的に頻繁に使うアテステーションほど、この差がユーザー体験に効いてくることになります。

また、付随する情報として、No.1のWallet Instanceへの認証についても見直しがなされました。デバイスのOS認証が基本かつ必須であり、ウォレット固有のPINはOS認証に加えて使うオプションという位置付けに整理されました。

<h3 class="wp-block-heading" id="outline_1__4_4">まとめ</h3>

全体として、WSCDの定義を明確化し、キーストアを分離することで、PIDやWUAなど高保証が必要な場面ではLoA Highの厳格な認証を維持しつつ、日常的な用途では認証負担を軽減する方向で整理が進められています。

<h2 class="wp-block-heading" id="outline_1__5">Topic S: Certificate Transparency</h2>

<ul class="wp-block-list">
<li>背景: <a href="https://eudi.dev/2.7.3/discussion-topics/s-certificate-transparancy/">Discussion Topic S</a></li>
<li>反映先: <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#6323-pid-provider-or-attestation-provider-receives-an-access-certificate-and-a-registration-certificate">6.3.2.3</a>, <a href="https://eudi.dev/2.7.3/architecture-and-reference-framework-main/#642-relying-party-registration">6.4.2</a>, <a href="https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.7.3/docs/annexes/annex-2/annex-2.02-high-level-requirements-by-topic.md#a2333-topic-55---certificate-transparency">Annex 2 Topic 55 (新設)</a></li>
</ul>

Access Certificateとは、[以前の記事](/domain-overall-keri/)でも触れましたが、Attestation Provider（Issuer）およびRelying Party（Verifier）に対し発行されるX.509証明書のことです。Attestationの発行および提示の際に、Wallet UnitがそれをTrusted Listを用いて検証することで、Attestation ProviderおよびRelying Partyの信頼性を担保する仕組みになっていると理解しています。

今回のアップデートにより、このAccess Certificateに対し、Web PKIですでに実施されているCertificate Transparency（CT）の導入が必須とされました（ただしCTログが利用可能になった場合）。おおまかな仕組みは以下の通りです。

<ol class="wp-block-list">
<li>Access Certificateの発行において、Access Certificate Authority（CA）はCTログに対してそれを登録します。</li>
<li>CTログは登録の証拠として、Signed Certificate Timestamp（SCT）をCAに返却します。</li>
<li>CAはSCTをAccess Certificateに埋め込み、Attestation ProviderおよびRelying Partyに証明書を渡します。</li>
<li>Web PKIにおけるブラウザと同じように、Wallet UnitはこのSCTの有効性を検証することで、CTログに直接問い合わせることなく（プライバシーを保ちつつ）、証明書が正しく記録されていることを確認します。</li>
</ol>

ここで気になるのが、EUDIWにおけるCTログプロバイダーの存在ですが、結論としては、CTログの提供主体もインフラの構築方針も未定で、「今後議論・決定すべき課題」として残されている状態だと理解しています。

Discussion Paperには、現時点では欧州にCTログプロバイダーは存在せず、この状況への対処はARFの範囲外であるとの記述があります。また、同ペーパーでは以下の2つの選択肢が提示されています。

<ul class="wp-block-list">
<li>既存のCTログプロバイダー（Google、Cloudflare等）に、EUDIエコシステムのCAが発行した証明書も受け入れてもらう。</li>
<li>欧州委員会が独自のCTログインフラストラクチャを構築する。</li>
</ul>

<h2 class="wp-block-heading" id="outline_1__6">おわりに</h2>

次回はv2.7.3からv2.8.0へのアップデートを追っていきたいと思います。

どなたかの参考になれば幸いです。
