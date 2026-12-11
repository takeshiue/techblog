---
title: Self Sovereign Identity (SSI)の現在地
published: '2020-12-02'
updated: '2021-06-09'
categories:
- decentralized-identity
summary: こんにちは。CTO室長の浅野@masakz5です。 今までSSI/VCモデルについては、神沼から主に実装サイドからアプローチした記事を掲載していました。 今回は私の方から、SSIの考え方が出現した背景や標準化についての様々な団体の活動、またSSIの現
  […]
cover: images/AdobeStock_338818400-768x432.jpeg
thumbnail: images/AdobeStock_338818400-375x211.jpeg
legacy_images:
  VC-300x224.png: /wp-content/uploads/2020/11/VC-300x224.png
  P-300x241.png: /wp-content/uploads/2020/11/P-300x241.png
  DIF.png: /wp-content/uploads/2020/11/DIF.png
  AdobeStock_338818400-768x432.jpeg: /wp-content/uploads/2020/11/AdobeStock_338818400-768x432.jpeg
  AdobeStock_338818400-375x211.jpeg: /wp-content/uploads/2020/11/AdobeStock_338818400-375x211.jpeg
---

こんにちは。CTO室長の浅野[@masakz5](https://twitter.com/masakz5)です。  
今までSSI/VCモデルについては、神沼から主に実装サイドからアプローチした[記事](/ssi-poc-agify/ "記事")を掲載していました。  
今回は私の方から、SSIの考え方が出現した背景や標準化についての様々な団体の活動、またSSIの現在地について解説していきたいと思います。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 自己主権型アイデンティティ（Self Sovereign Identity – SSI)登場の背景</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_1"><span class="outline__number">1.0.1</span> フェーズ１：中央主権型（Centralized） Identity</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_2"><span class="outline__number">1.0.2</span> フェーズ2：連邦型（Federated）Identity</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_3"><span class="outline__number">1.0.3</span> フェーズ３：ユーザー中心型（User-Centric）Identity</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_4"><span class="outline__number">1.0.4</span> フェーズ4：自己主権型（Self-Sovereign）Identity</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> SSI/DIDの基本的な概念</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> DID</a><ul class="outline__list outline__list-4"><li class="outline__item"><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_0_1"><span class="outline__number">2.1.0.1</span> 　　did:example:123456789abcdefghi</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> DID Document</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> PII（個人識別情報）の取り扱いについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> Verifiable CredentialとClaims</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 標準化と実装に向けた動き</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 標準化団体</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> W3C</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_2"><span class="outline__number">3.1.2</span> DIF</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_3"><span class="outline__number">3.1.3</span> Sovrin Foundation</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_4"><span class="outline__number">3.1.4</span> ERC725</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> DIFによる標準化の例</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> まとめ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> [参考資料]</a></li></ul>
</div>

<h2 id="outline_1__1">自己主権型アイデンティティ（Self Sovereign Identity – SSI)登場の背景</h2>

インターネットの世界の中での“Identity”の扱いについては長らく議論がされており、様々に形を変えながら実装がされてきました。  
Christopher Allen氏は2016年の[The Path to Self-Sovereign Identity](http://www.lifewithalacrity.com/2016/04/the-path-to-self-soverereign-identity.html)というブログポストの中で、ネットの中の“Identity”は以下のような変遷を辿ってきたと記しています。

<h4 id="outline_1__1_0_1"><strong>フェーズ１：中央主権型（Centralized） Identity</strong></h4>

電子認証局やドメインレジストラ、あるいは個々のサイトによってIdentityが中央集権的にコントロールされる形態。インターネットの世界が広がるに従ってIdentityのコントローラは増殖し、１人のユーザのIdentityがサイト毎に分散するようになる。

<h4 id="outline_1__1_0_2"><strong>フェーズ2：連邦型（Federated）Identity</strong></h4>

異なるID基盤を相互連携させる形態で、Identityの分散の問題を解決し、１つのIDを複数のサービスで使用できるようにすることを目的とする。ただし、依然としてそれぞれのIDはそれぞれの基盤で管理される。

<h4 id="outline_1__1_0_3"><strong>フェーズ３：ユーザー中心型（User-Centric）Identity</strong></h4>

Identityの管理をユーザ自身が行い、それを使用して様々なサービスを使用できるようにすることを目的する。OpenIDやOpenID Connect, OAuth, FIDOなどを仕様として策定したが、技術的な制約から実装上IDの登録や管理を特定のサービスサイトやプラットフォーマーに依存することが多くなり、結果的にIdentity管理が中央集権的になる。

<h4 id="outline_1__1_0_4"><strong>フェーズ4：自己主権型（Self-Sovereign）Identity</strong></h4>

ユーザ自身が完全にIdentityの管理（コントロール）を行う。ユーザが自身のIdentityの「支配者」になる。

---

上記のように、Identityの管理方法は（インターネット上の他のテクノロジーと同様に）形態を変えながら集中と分散を繰り返してきました。ただ、フェーズ３までは結果的に持ち主以外の第３者にIdentity（及び付帯する属性等の情報）の管理を任せる形になっており、Identityと付帯する情報の「主権者」であるべき持ち主が完全にそれらをコントロールできない状態でした。その要因の一つとして、テクノロジー的な制約によってこれらの情報を管理するコストが高くなってしまい、個人が管理することが現実的ではなかった、ということが考えられます。

自己主権型（Self-Sovereign）Identity（SSI）では主権者であるIdentityの持ち主がこれらの情報を完全にコントロールできるようになることを目指しています。分散台帳技術の出現等によって、個人レベルにまで分散してIdentityを管理するためのコストが下がったことも、SSIを進める原動力の１つになっていると思われます。

以降では、W3CでのSSI関連の標準化について簡単にご紹介し、続いてその周辺で行われている各団体の動きについてご紹介します。

<h2 id="outline_1__2">SSI/DIDの基本的な概念</h2>

<h3 id="outline_1__2_1">DID</h3>

SSIの世界で中心となるのが、まずDIDと呼ばれるIDの持ち主（Subjectと呼ばれる。個人やモノ、法人など）の識別子です。

W3CによるDIDの定義は以下のとおりです。

<blockquote><p>
  A globally unique identifier that does not require a centralized registration authority because it is registered with distributed ledger technology or other form of decentralized network.<br/>
  （分散台帳あるいはその他の非中央集権ネットワークに登録されるため中央集権的な登録機関を必要としない、グローバルに一意な識別子。）
</p></blockquote>

DIDは以下の形式をとります。

<h5 id="outline_1__2_1_0_1">　　did:example:123456789abcdefghi</h5>

上記のように、DIDはコロンで区切られた３つのパートから成り立っています。  
1つ目のパート(“did”)は固定値で、これがDIDであることを表しています。  
2つ目のパート(“example”)はメソッド名を表しています。  
メソッド内で定義されたIDメソッドというのはDIDが格納される分散台帳ネットワークの実装方式に紐付いて定義された名称です。

以下はW3Cで定義されたメソッドの一例です。

<table>
<thead>
<tr>
<th>Method Name</th>
<th>DLT or Network</th>
<th>Authors</th>
</tr>
</thead>
<tbody>
<tr>
<td>did:erc725:</td>
<td>Ethereum</td>
<td>Markus Sabadello, Fabian Vogelsteller, Peter Kolarov</td>
</tr>
<tr>
<td>did:example:</td>
<td>DID Specification</td>
<td>W3C Credentials Community Group</td>
</tr>
<tr>
<td>did:ipid:</td>
<td>IPFS</td>
<td>TranSendX</td>
</tr>
<tr>
<td>did:sov:</td>
<td>Sovrin</td>
<td>Mike Lodder</td>
</tr>
<tr>
<td>did:uport:</td>
<td>Ethereum</td>
<td>uPort</td>
</tr>
<tr>
<td>did:ethr:</td>
<td>Ethereum</td>
<td>uPort</td>
</tr>
<tr>
<td>did:ion:</td>
<td>Bitcoin</td>
<td>Various DIF contributors</td>
</tr>
<tr>
<td>did:jolo:</td>
<td>Ethereum</td>
<td>Jolocom</td>
</tr>
</tbody>
</table>

3つ目のパート(“123456789abcdefghi”)は各メソッド内で定義された、メソッド内でユニークな識別子です。

<h3 id="outline_1__2_2">DID Document</h3>

上記のDIDに対し、DIDの持ち主（サブジェクト）について述べたデータのセットをDID Documentといいます。DID Documentには、サブジェクトが自身の認証およびDIDとの紐付けを証明するために使用できる、公開鍵や匿名化された生体データ等のメカニズムを含みます。また、後述するVCを取得するポイントなどをサービスエンドポイントとして示すことができます。  
W3CによるDID Documentの定義は以下のとおりです。

<blockquote><p>
  A set of data that describes the subject of a DID, including mechanisms, such as public keys and pseudonymous biometrics, that the DID subject can use to authenticate itself and prove their association with the DID.<br/>
  (DIDの主体（サブジェクト）について述べたデータのセットであり、DIDサブジェクトが自身の認証およびDIDとの紐付けを証明するために使用できる、公開鍵や匿名化された生体データ等のメカニズムを含む。)
</p></blockquote>

以下が最小単位のDIDドキュメントのサンプルです。

<pre><code class="language-json line-numbers">{
  "@context": "https://www.w3.org/2019/did/v1",
  "id": "did:example:123456789abcdefghi",
  "authentication": [{
    // used to authenticate as did:...fghi
    "id": "did:example:123456789abcdefghi#keys-1",
    "type": "RsaVerificationKey2018",
    "controller": "did:example:123456789abcdefghi",
    "publicKeyPem": "-----BEGIN PUBLIC KEY...END PUBLIC KEY-----\r\n"
  }],
  "service": [{
    // used to retrieve Verifiable Credentials associated with the DID
    "id":"did:example:123456789abcdefghi#vcs",
    "type": "VerifiableCredentialService",
    "serviceEndpoint": "https://example.com/vc/"
  }]
}
</code></pre>

“Id”で修飾されている項目がDIDです。”authentication”の項目は、認証方法を表しています。このサンプルの場合、RSA鍵の検証を行うことで認証を行います。実際の公開鍵が”publicKeyPem”に記されています。  
“service”という項目には、このサブジェクトに関連する情報を取得するためのサービスのエンドポイントが記載されます。  
ここでは、後に解説するVerifiable Credentialの取得場所を記載しています。

<h3 id="outline_1__2_3">PII（個人識別情報）の取り扱いについて</h3>

DID及びDID DocumentにおけるPII（個人識別情報）について、W3Cでは以下のように定義しています。

<blockquote><p>
  If a DID method specification is written for a public DID Registry where all DIDs and DID Documents will be publicly available, it is STRONGLY RECOMMENDED that DID Documents contain no PII. （中略）<br/>
  This also enables subjects and relying parties to implement the GDPR right to be forgotten, as no PII will be written to an immutable ledger.<br/>
  (もしDIDメソッドの仕様が、全てのDIDやDID Documentを誰もが入手可能になるようなパブリックなDIDレジストリのために書かれるのだとしたら、DIDドキュメントにはPIIを含めないことを強く推奨します。 （中略）<br/>
  これによって、PIIが変更不可能な台帳に書かれることがなくなり、サブジェクトと信頼者がGDPRの「忘れられる権利」を実装することが可能になります。)
</p></blockquote>

つまり、DID及びDID Documentがいわゆるパブリックなブロックチェーンのような、誰でもアクセス可能な場所に格納されるのであれば、その中にPIIを含めるべきではない、ということです。

<h3 id="outline_1__2_4">Verifiable CredentialとClaims</h3>

W3Cの定義によると、Claimとは、発行者によるDIDの持ち主（Subject/Holder）に関する「表明」であり、主にサブジェクトの属性情報等を表します。同じ発行者(Issuer)から発行された１つあるいは複数のClaimのセットをCredentialといい、耐タンパ性を持ち、発行者を暗号的に検証可能な状態であるCredentialをVerifiable Credentialといいます。  
Verifiable Credentialは以下のように、Credentialの種類や発行者、発行日等が記載されたMetadata、Claim、そして電子署名データ等のProofから構成されます。

![Verifiable Credential](images/VC-300x224.png)

また、状況により複数のCredential(あるいはClaim)を検証者(Verifier)に提示する必要がある場合には、Verifiable Presentationとしてまとめて提示することが可能です。この場合内包され得るそれぞれのVerifiable Credentialについては発行者が異なっていても問題ありません。

![Verifiable Presentation](images/P-300x241.png)

以下は卒業証明書のVerifiable Credentialの例です。

<pre><code class="language-json line-numbers">{
  // set the context, which establishes the special terms we will be using
  // such as 'issuer' and 'alumniOf'.
  "@context": [
    "https://www.w3.org/2018/credentials/v1",
    "https://www.w3.org/2018/credentials/examples/v1"
  ],
  // specify the identifier for the credential
  "id": "http://example.edu/credentials/1872",
  // the credential types, which declare what data to expect in the credential
  "type": ["VerifiableCredential", "AlumniCredential"],
  // the entity that issued the credential
  "issuer": "https://example.edu/issuers/565049",
  // when the credential was issued
  "issuanceDate": "2010-01-01T19:73:24Z",
  // claims about the subjects of the credential
  "credentialSubject": {
    // identifier for the only subject of the credential
    "id": "did:example:ebfeb1f712ebc6f1c276e12ec21",
    // assertion about the only subject of the credential
    "alumniOf": {
      "id": "did:example:c276e12ec21ebfeb1f712ebc6f1",
      "name": [{
        "value": "Example University",
        "lang": "en"
      }, {
        "value": "Exemple d'Université",
        "lang": "fr"
      }]
    }
  },
  // digital proof that makes the credential tamper-evident
  // see the NOTE at end of this section for more detail
  "proof": {
    // the cryptographic signature suite that was used to generate the signature
    "type": "RsaSignature2018",
    // the date the signature was created
    "created": "2017-06-18T21:19:10Z",
    // purpose of this proof
    "proofPurpose": "assertionMethod",
    // the identifier of the public key that can verify the signature
    "verificationMethod": "https://example.edu/issuers/keys/1",
    // the digital signature value
    "jws": "eyJhbGciOiJSUzI1NiIsImI2NCI6ZmFsc2UsImNyaXQiOlsiYjY0Il19..TCYt5X
      sITJX1CxPCT8yAV-TVkIEq_PbChOMqsLfRoPsnsgw5WEuts01mq-pQy7UJiN5mgRxD-WUc
      X16dUEMGlv50aqzpqh4Qktb3rk-BuQy72IFLOqV0G_zS245-kronKb78cPN25DGlcTwLtj
      PAYuNzVBAh4vGHSrQyHUdBBPM"
  }
</code></pre>

上記では、発行者の情報(issuer)、サブジェクト(あるいはHolderと呼ばれます)の情報(Subject)、Credentialの種類が卒業証明書であること(alumniOf)、学校名の英語とフランス語の表記、そしてProofの情報とJSON Web Signature(JWS)形式の電子署名が記載されていることがわかります。

<h2 id="outline_1__3">標準化と実装に向けた動き</h2>

<h3 id="outline_1__3_1">標準化団体</h3>

現在様々な団体が様々な観点からSSIの標準化あるいは実装に向けた活動を行なっています。ここでは、その中のいくつかの団体についてその活動内容をご紹介します。

<h4 id="outline_1__3_1_1">W3C</h4>

W3C(World Wide Web Consortium)では、主にDIDやVerifiable Credentialのアーキテクチャやデータモデル、ユースケース等を検討、ドキュメント化しています。DIDの検討はDIDワーキンググループ、Verifiable Credential関連の検討はVerifiable Credentials Working Groupで行われています。

<h4 id="outline_1__3_1_2">DIF</h4>

DIF(Decentralized Identity Foundation)は、非中央集権型アイデンティティ（Decentralized Identity）のエコシステムの構築に必要となるエレメントの開発を目的とした団体で、さまざまなワーキンググループでその検討が行われています。具体的にはDIDそのもののやり取りの方法やDIDを使用した認証の方法、クレデンシャルの実装、データの保管方法などが議論されています。

<h4 id="outline_1__3_1_3">Sovrin Foundation</h4>

Sovrin FoundationはSSIをインターネット上で実現するための”Sovrin Network”の実装を目的として2016年に結成された非営利団体です。様々なツールやライブラリ等がオープンソースで開発されていますが、その中の分散台帳に関する部分のソースコードがLinux Foundation配下でブロックチェインを専門に行っているHyperledgerプロジェクトに寄付され、Hyperledger Indyの基礎となりました。

<h4 id="outline_1__3_1_4">ERC725</h4>

ERC725はブロックチェーン上でSSIの実現と管理を行うために提案されたEthereumの標準規格案で、ERC20およびWeb3.jsの作成者であるFabian Vogelsteller氏によって提案されました。  
当初提案されたERC725は、2018年10月にERC725-v2とERC734の２つの規格案に分割され、最新の企画案はプロキシアカウントの規格であるERC725-v2、鍵管理の規格であるERC734、クレームホルダーの規格ERC735の３つから構成されています。

<h3 id="outline_1__3_2">DIFによる標準化の例</h3>

ここでは、DIFが検討しているSSIの実装の全体像をご紹介します。

![DIF](images/DIF.png)

User Agentはスマートフォンのアプリケーション等の形で実装されることが想定されており、ユーザの鍵やDID及びDIDドキュメントの生成の他、Verifiable Credentialの管理やVerifier(検証者)とのやり取り等を行います。User Agent によって生成されたDID/DID Documentは分散台帳やブロックチェーンのようなネットワークに保管されますが、前述のメソッド（＝分散台帳の実装）毎の差分を解決するのがUniversal Resolverです。Universal Resolverを介することで、分散台帳側の実装に依存しない形でDIDのやり取りを行うことができます。

Credential Issuerは、DIDの持ち主に対してVerifiable Credentialの発行を行います。学籍証明書のCredentialを発行するのであれば、一般的には学校がCredential Issuerになります。発行されたVerifiable CredentialはUser Agentを介してIdentity Hubに保管されます。Identity Hubは、オフチェーンでセキュリティが確保された保管庫です。常にUser Agentと同期されており、User AgentからVerifiable Credentialの削除の指示があればすぐに削除します。

Verifier(検証者)がユーザの属性を検証したい場合、たとえば学校の売店が、来店者がその学校の生徒であることを検証したい場合、売店は来店者に対して該当するVerifiable Credentialの提示を求めます。売店が来店者によって提示されたVerifiable CredentialのProof部分を検証し、確かに該当の学校が発行した学籍証明書であることを確認することができます。

ユーザは複数のDIDを持つことができます。自分の様々な属性を表す複数のVerifiable Credentialをそれぞれ異なるDIDに対して発行することで、DIDによる「名寄せ」を防ぐことができ、より高いレベルでプライバシーを保護することができます。

<h2 id="outline_1__4">まとめ</h2>

今回は、SSI/DIDに関連した標準化や実装の動向をご紹介しました。  
ご紹介したように現在はまだ様々な団体によって標準化や実装の方法が検討され、PoC等が行われている段階で、本格的に利用されているものは多くありません。ただ、ヨーロッパではSSIとeIDASの整合性についての評価・検討が行われ、また日本でも政策会議の１つである「デジタル市場競争会議」において検討が行われるなど、その存在価値を徐々に増している状況です。  
我々も日々その動向をウォッチし、またこのブログ上で共有したいと考えています。

なお、私と神沼が所属する日本クラウドセキュリティアライアンスのBlockChainワーキンググループのIdentityサブワーキンググループより、本ブログに掲載した内容を含むホワイトペーパーを発表予定です。ご期待ください。

<h2 id="outline_1__5">[参考資料]</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="http://www.lifewithalacrity.com/2016/04/the-path-to-self-soverereign-identity.html" title="- The Path to Self-Sovereign Identity (by Christopher Allen)">The Path to Self-Sovereign Identity (by Christopher Allen)</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://w3c.github.io/did-core/" title="- Decentralized Identifiers (DIDs) v1.0">Decentralized Identifiers (DIDs) v1.0</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.w3.org/TR/vc-data-model/" title="- Verifiable Credentials Data Model 1.0">Verifiable Credentials Data Model 1.0</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://w3c-ccg.github.io/did-use-cases/" title="- Use Cases for Decentralized Identifiers">Use Cases for Decentralized Identifiers</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://identity.foundation/" title="- DIF">DIF</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://sovrin.org/" title="- Sovrin">Sovrin</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://erc725alliance.org/" title="- ERC725 Alliance">ERC725 Alliance</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.uport.me/" title="- uPort">uPort</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/decentralized-identity/ion" title="- Microsoft ION">Microsoft ION</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://ec.europa.eu/futurium/en/system/files/ged/eidas_supported_ssi_may_2019_0.pdf" title="- eIDASとSSI">EIDAS SUPPORTED SELF-SOVEREIGN IDENTITY</a></li>
</ul>
