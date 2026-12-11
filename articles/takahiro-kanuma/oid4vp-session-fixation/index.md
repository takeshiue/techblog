---
title: OID4VPのSession Fixationについての整理
published: '2025-06-27'
updated: '2025-08-21'
categories:
- decentralized-identity
- security
summary: こんにちは。GMOグローバルサイン・ホールディングスでVerifiable Credentialsの研究をしている開発者の神沼@t_kanumaです。 本稿は、以下の記事の続編です： 2024年の分散型アイデンティティ領域の潮流の考察とKERIについ
  […]
cover: images/eyecatch-dec-id-3-768x432.jpg
thumbnail: images/eyecatch-dec-id-3-375x211.jpg
legacy_images:
  wp_editor_md_2457fd9c2c7f44769ed3fcec43140521.jpg: /wp-content/uploads/2025/06/wp_editor_md_2457fd9c2c7f44769ed3fcec43140521.jpg
  wp_editor_md_2632c2bb1a7941d04df34f85da6829f4.jpg: /wp-content/uploads/2025/06/wp_editor_md_2632c2bb1a7941d04df34f85da6829f4.jpg
  wp_editor_md_5172a985f2f85400baa3f0b86750d39e.jpg: /wp-content/uploads/2025/06/wp_editor_md_5172a985f2f85400baa3f0b86750d39e.jpg
  wp_editor_md_4a29978c4392872cd65ed2c06fbce36d.jpg: /wp-content/uploads/2025/06/wp_editor_md_4a29978c4392872cd65ed2c06fbce36d.jpg
  wp_editor_md_e4cc14eeeea62d287f1e639ec4aacbbc.jpg: /wp-content/uploads/2025/06/wp_editor_md_e4cc14eeeea62d287f1e639ec4aacbbc.jpg
  eyecatch-dec-id-3-768x432.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-768x432.jpg
  eyecatch-dec-id-3-375x211.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスでVerifiable Credentialsの研究をしている開発者の神沼[@t\_kanuma](https://x.com/t_kanuma)です。

本稿は、以下の記事の続編です：

[2024年の分散型アイデンティティ領域の潮流の考察とKERIについて](/domain-overall-keri/)

上記記事の中で、現在のメインストリームにおいてはWallet Attestationがホットトピックであると述べましたが、それと並行して、**リモート提示におけるVerifierからHolderへのCredential提示要求に対し、User AgentとWalletがどう連携するか**という点も、非常に重要なテーマになっていると思います。

この点については、EUDIW ARF、ISO 18013-7、OIDF OID4VP、OIDF OID4VC HAIPといった文書内でも、現在標準化が進められている新しい仕組みであるDigital Credentials API(およびOID4VP over Digital Credentials API)に関する事項を含めて、一定の記載があります。例えばEUDIW ARFでは、以下の通り、Digital Credentials APIの標準化が完了したらその利用が必須になるものの、現在はオプションであり、カスタムURLスキームは引き続き許容されるという内容になっています。

<blockquote><p>
  The use of this API by Wallet Units and Relying Parties is optional, and custom URL schemes may be used as well. If a Wallet Unit implements a custom URL scheme, it will need to implement mitigations for the challenges described in this section.
</p></blockquote>

[引用元 – EUDIW ARF v2.0.0: 4.4.3 Remote presentation flows](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/architecture-and-reference-framework-main.md#443-remote-presentation-flows)

<blockquote><p>
  Wallet Units and Relying Party Instances SHALL support the <a class="wp-editor-md-post-content-link" href="https://wicg.github.io/digital-credentials/">W3C Digital Credentials API</a> for remote presentation flows, provided that a) this API is fully standardised, b) this API complies with the expectations outlined in Chapter 3 of the Topic F discussion paper, and c) this API is broadly supported by relevant browsers and operating systems.
</p></blockquote>

[引用元 – EUDIW ARF v2.0.0 Annex 2: A.2.3 High-Level Requirements: OIA\_08](https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/annexes/annex-2/annex-2-high-level-requirements.md#hlrs-)

カスタムURLスキームには、UXとセキュリティの両面で課題があると理解していますが、セキュリティ面においては、OID4VP(draft 29)に記載の「14. Security Considerations – [14.2 Session Fixation](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html#section-14.2)」の章が、このトピックを理解する上での出発点として重要だと考えています。ただ、この仕様上の説明だけでは、少し抽象度が高いと感じ、私自身すんなりと理解できなかったため、もう少し具体的なシステム構成や方式設計を仮定し、思考した内容を以下に共有します。(本稿は「Session Fixation」の章を一読された方を前提にしています。ご了承ください。)

内容に誤解や不備などがあれば、ぜひコメント等でご指摘いただけますと幸いです。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 攻撃の概要</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 仮定するシナリオと方式設計</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> VP提示方式の場合分け</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> ケースごとの詳細な説明</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> ケース No.1,2 : Fragment Mode + Same Device or Cross Device</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> ケース No.3、4: Direct Post Mode + Same or Cross Device</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> ケース No.5: Direct Post Mode + Same Device</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> ケース No.6: Direct Post Mode + Cross Device</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 最後に</a></li></ul>
</div>

<h2 id="outline_1__1">攻撃の概要</h2>

攻撃者は、Relying Party(RP)/Verifierのサイト上でVP提示セッションを開始し、カスタムURLを取得します。攻撃者はこのURIを被害者にメールやチャットなどで送信します。被害者がそれをWalletで読み込み、提示に応じると、Authorization ResponseがRPに送られます。しかしそのResponseが、**もともと攻撃者が開始した提示セッションに紐づいてしまう、言い換えれば固定化されてしまい**、最終的に攻撃者が認証や認可された状態になってしまう、というのがSession Fixationの問題という理解でいます。

[![](images/wp_editor_md_2457fd9c2c7f44769ed3fcec43140521.jpg)](images/wp_editor_md_2457fd9c2c7f44769ed3fcec43140521.jpg)

<h2 id="outline_1__2">仮定するシナリオと方式設計</h2>

ここでは、シンプルなSPA(Single Page Application)構成を基に以下の設計を想定します。

RPバックエンドは、何らかの方法でログイン認証を行い、アプリの利用を許可するJWTを発行します。RPフロントエンド(User Agent)は、そのJWTを自身(ブラウザ上のCookie)に保持し、バックエンドAPIの呼び出しに際しその認可を受けるという典型的な動作をします。

ユーザがアプリを操作して、VP提示セッション開始画面にたどり着くと、RPバックエンドはVP提示セッションを管理する識別子とAuthorization Requestを生成します。このセッション識別子文字列をTransaction IDと呼ぶことにします。このTransaction IDは一時的なVP提示の文脈を維持するためのアプリケーション状態を表すものとして、RESTfulな設計上フロントエンド側に保持します。(また、Transaction IDは上記のバックエンドAPI認可JWTとは独立した一時的・操作単位の識別子であり目的が異なるため、関心の分離のため、別々に管理する設計とします。)

Request/Responseペアの識別子は、実質それらに含まれる`nonce`(または`state`)を利用できる理解です。そしてRPバックエンドのDB上でTransaction IDとnonceを対応ずけて管理します。(OID4VPにおいてVP提示セッションの作成や完了のプロセスは仕様の外側にあり、この部分の設計は実装者側に委ねられている部分だと理解しています。)

VP提示方式の細かいパターンは後述しますが、最終的にRPバックエンドは、RPフロントエンドからTransaction IDとAuthorization Response(`nonce`または`state`を含む)を受け取り、その紐付けを確認することで、「このVP提示が元々のセッションを開始したユーザから行われたものであるか」を確認します。

こういった実装を仮定したときに問題となるのが、提示パターンのケースによってはSession Fixationが起きてしまうことです。では、ここから詳細に提示方式を場合分けして見ていきます。

<h2 id="outline_1__3">VP提示方式の場合分け</h2>

Same DeviceとCross Deviceの2つの環境、そしてFragment Mode、Direct Post Mode(OID4VPに記載のSession Fixation対策有り)、Direct Post Mode(Session Fixation対策無し)の3つのモードよる計6つのパターンにおいて、攻撃されるケースと正常なケースの成否を考えます。

ここでの「Same Device」「Cross Device」とは、攻撃者側ではなく、被害者(VP提示を行う側)のデバイス構成を指します。

ポイントは2つあります。1つ目は「攻撃は成立しないが、正常ケースは通る」という状態を実現できるかどうかを判断するということです。2つ目は「Direct Postの場合、Responseがどのセッションから来たものかをRPが直接的に判別できない」という技術的制約があるということです。(それ故にSession Fixation対策が施される。)

以下に整理した表から先に結論を述べると：

<ul>
<li>Same Device環境では、Fragment ModeあるいはDirect Post Modeのどちらを使っても、正常に防御が成立します。</li>
<li>一方、Cross Device環境では、「攻撃を防ごうとすると正常ケースも通らない」「正常ケースを通そうとすると攻撃も成立してしまう」という結果になり、カスタムURLスキームによる連携では課題が残ってしまいます。ここはOID4VP over Digital Credentials APIにて解決される認識です。(それが実装されるまでCross Deviceの利用は禁止にするのも1つ選択肢なのかもしれません。)</li>
</ul>

<table>
<thead>
<tr>
<th>No</th>
<th>モード</th>
<th>デバイス環境</th>
<th>攻撃ケース</th>
<th>正常ケース</th>
<th>結果</th>
<th>備考</th>
</tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td>Fragment Mode</td>
<td>Same Device</td>
<td>成立しない</td>
<td>成立する</td>
<td>OK</td>
<td></td>
</tr>
<tr>
<td>2</td>
<td>Fragment Mode</td>
<td>Cross Device</td>
<td>成立しない</td>
<td>成立しない</td>
<td>NG</td>
<td>正常ケースが通らない</td>
</tr>
<tr>
<td>3</td>
<td>Direct Post(対策無)</td>
<td>Same Device</td>
<td>成立する</td>
<td>成立する</td>
<td>NG</td>
<td>攻撃が成立してしまう</td>
</tr>
<tr>
<td>4</td>
<td>Direct Post(対策無)</td>
<td>Cross Device</td>
<td>成立する</td>
<td>成立する</td>
<td>NG</td>
<td>攻撃が成立してしまう</td>
</tr>
<tr>
<td>5</td>
<td>Direct Post(対策有)</td>
<td>Same Device</td>
<td>成立しない</td>
<td>成立する</td>
<td>OK</td>
<td></td>
</tr>
<tr>
<td>6</td>
<td>Direct Post(対策有)</td>
<td>Cross Device</td>
<td>成立しない</td>
<td>成立しない</td>
<td>NG</td>
<td>正常ケースが通らない</td>
</tr>
</tbody>
</table>

<h2 id="outline_1__4">ケースごとの詳細な説明</h2>

<h3 id="outline_1__4_1">ケース No.1,2 : Fragment Mode + Same Device or Cross Device</h3>

[![](images/wp_editor_md_2632c2bb1a7941d04df34f85da6829f4.jpg)](images/wp_editor_md_2632c2bb1a7941d04df34f85da6829f4.jpg)

被害者はWalletからRPフロントエンド上で、Authorization Responseを受け取り、それをバックエンドに送信します。FragmentとしてWalletからブラウザにリダイレクトされる形式であり、フロントエンドはAuthorization Responseに加えて、保持していたTransaction IDもあわせて送信する実装になると考えます。このとき、フロントエンド上にTransaction IDが存在しない(提示セッションが存在しない)とすると、そもそもバックエンドへ送信できない設計になっているはずです。また仮に送信してもバックエンドがそれを受け入れない設計になっているはずです。したがって、攻撃は成立しません。仮に、被害者がTransaction IDを保持していたとしても、そのIDはResponseには紐づいていない別セッションであるため、バックエンドでの検証が失敗すると考えます。(バックエンドまで送信されてしまう実装では意図しない提示が成されているという認識もできますが、いずれにしてもDirect Postと異なりセッションコンテキスト内でResponseが送信されるFragementモードではSession Fixation攻撃自体は起きません。)

一方、正常なユースケースにおいて、Same Deviceでは、ユーザが自身のセッション上でAuthorization Responseを(Transaction IDと共に)送るため、問題なくVP提示が完了します。また、Cross Deviceにおいて正常ケースが成立しないことは自明であり割愛します。

<h3 id="outline_1__4_2">ケース No.3、4: Direct Post Mode<session fixation対策無し=""> + Same or Cross Device</session></h3>

[![](images/wp_editor_md_5172a985f2f85400baa3f0b86750d39e.jpg)](images/wp_editor_md_5172a985f2f85400baa3f0b86750d39e.jpg)

被害者のWalletはAuthorization Responseを直接RPのバックエンドにPOSTします。Walletから直接送信するということは、セッションが所在するフロントエンド(User Agent)から一度そのコンテキストを離脱しているということであり、必ずセッションコンテキスト上からResponseが送信されるFragmentモードとは異なり、Direct Postモードでは、RPはそのResponseがどのセッションをオリジンにしてきたのかを判別する術がありません。(また仮にTransaction IDをAuthorization ResponseのPayloadに含めたとしても、それはWallet側で任意に指定された情報であり、セッションオリジンの証明にはならず、何の信用も置けない情報です。)

この状態において、以下のような攻撃が成立する認識です。攻撃者は、自身のUser AgentでVP提示セッションを開始し、Transaction IDを保持し続けてポーリングを続けます。被害者がVPを提示すると、RPバックエンドは受け取ったAuthorization Responseと、攻撃者が保持するTransaction IDの紐付けを「成立したもの」として認識してしまう可能性があります。その結果、攻撃者が本来被害者のものである提示結果をもとに、次のアクションに進めてしまうことが起こり得ます。

このケースでは、正常なVP提示も成立しますが、それと同時にSession Fixationという脆弱性が成立してしまうことになります。正常ケースを成立させるためにRP側がReponseとは別経路でTransaction ID単体を受け取る方式を許容する設計にせざるを得ないからです。

<h3 id="outline_1__4_3">ケース No.5: Direct Post Mode<sesson fixation対策あり=""> + Same Device</sesson></h3>

[![](images/wp_editor_md_4a29978c4392872cd65ed2c06fbce36d.jpg)](images/wp_editor_md_4a29978c4392872cd65ed2c06fbce36d.jpg)

このケースでは、Session Fixation対策として、WalletがAuthorization ResponseをRPバックエンドに対してdirect postした後、RPバックエンドがWalletにResponse Codeを返却し、Walletはそのコードを使って指定されたRedirect URIへリダイレクトを行うという仕組みが採られます。

このリダイレクトの過程で、フロントエンド(User Agent)は、保持していたTransaction IDとともに、RPバックエンドにResponse Codeを送信します。RPバックエンドは、事前に保持していたセッション情報を用いて、Transaction IDとnonceの対応関係を確認し、そのセッションに対して発行されたAuthorization Requestに基づいたAuthorization Responseと、それに対応するResponse Codeの整合性を検証する実装になると考えます。

この検証によって、RPは「このResponse Codeを受け取った」ということから「実際にdirect postを行ったのがこのユーザである」ことを確認できます。また同時に、Transaction IDを保持していたという点から「この提示セッションを開始した者である」ことも確認できます。つまりTransaction IDとResponse Code両方を知っていることで、「提示セッションを開始した者」かつ「実際に提示(direct post)した者」であるいう証明が成立し脆弱性を防ぎます。

そして攻撃者は通常このResponse Codeを知る術を持ちません。一方、正常ケースではユーザは両方を保持することができます。このようにして攻撃ケースは成立せず、正常なユースケースのみが成立する構成となります。

<h3 id="outline_1__4_4">ケース No.6: Direct Post Mode<session fixation対策あり=""> + Cross Device</session></h3>

[![](images/wp_editor_md_e4cc14eeeea62d287f1e639ec4aacbbc.jpg)](images/wp_editor_md_e4cc14eeeea62d287f1e639ec4aacbbc.jpg)

No.5と同様、攻撃者はResponse Codeを取得できないため、攻撃ケースは成立しません。一方、正常ケースにおいては、Transaction IDとResponse Codeの所在が異なるデバイスに分かれてしまい(例えば、Transaction IDはユーザのPC上にあり、Response Codeはユーザのモバイルデバイス上にある)、この2つを同時にバックエンドに送ることができません。このように、Cross Device構成においては、このResponse Code対策がそもそも成立しないことになります。これはOID4VPの文書内でも以下のように述べられています。

<blockquote><p>
  Note that this protection technique is not applicable to cross-device scenarios because the browser used by the Wallet will not have the original session.
</p></blockquote>

[引用元 – OID4VP 14.2 Session Fixation](https://openid.net/specs/openid-4-verifiable-presentations-1_0.html#section-14.2)

<h2 id="outline_1__5">最後に</h2>

OID4VP over Digital Credentials APIでは、Same Device + Direct Post Modeの構成において、Response Codeのような手段を使わなくとも、ブラウザからWalletへOSレベルでセッションを識別する情報を安全に渡すことで、Direct Postの送信元がセッションを開始したユーザーかどうかを、RPが判別できる仕組みであるいう予想をしています。またCross Device構成においても、User AgentとWallet間で近接通信をすることで、同様に安全にセッション情報を引き継いで解決するという予想をしています。

これについては、以下の文書を読みこれから理解を深めていきたい所存です。

<ul>
<li>OID4VP(draft 29): <a class="wp-editor-md-post-content-link" href="https://openid.net/specs/openid-4-verifiable-presentations-1_0.html#appendix-A">Appendix A. OpenID4VP over the Digital Credentials API</a></li>
<li>OID4VC HAIP(draft 03): <a class="wp-editor-md-post-content-link" href="https://openid.net/specs/openid4vc-high-assurance-interoperability-profile-1_0.html#name-openid-for-verifiable-presen">6. OpenID for Verifiable Presentations over W3C Digital Credentials API</a></li>
<li>EUDIW ARF(v2.0.0):
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/architecture-and-reference-framework-main.md#4432-same-device-remote-presentation-flows">4.4.3.2 Same-device remote presentation flows</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/eu-digital-identity-wallet/eudi-doc-architecture-and-reference-framework/blob/v2.0.0/docs/architecture-and-reference-framework-main.md#4433-cross-device-remote-presentation-flows">4.4.3.3 Cross-device remote presentation flows</a></li>
</ul>
</li>
</ul>

本稿はこれにて終わります。最後までお読みいただきありがとうございました。
