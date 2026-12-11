---
title: KERI Suiteを実装するオープンソースを利用してACDCの発行を試す
published: '2025-04-08'
updated: '2025-08-20'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型アイデンティティの研究をしている開発者の神沼@t_kanumaです。 この記事は、以下の記事の続編です。 2024年の分散型アイデンティティ領域の潮流の考察とKERIについて
  今回は […]
cover: images/keri-blog-1-768x430.png
thumbnail: images/keri-blog-1-375x210.png
legacy_images:
  vlei-arch.png: /wp-content/uploads/2025/04/vlei-arch.png
  vlei-arch-1024x408.png: /wp-content/uploads/2025/04/vlei-arch-1024x408.png
  vlei-anchoring.png: /wp-content/uploads/2025/04/vlei-anchoring.png
  vlei-anchoring-1024x440.png: /wp-content/uploads/2025/04/vlei-anchoring-1024x440.png
  kel-basic.png: /wp-content/uploads/2024/10/kel-basic.png
  kel-basic-1024x288.png: /wp-content/uploads/2024/10/kel-basic-1024x288.png
  keri-oobi.png: /wp-content/uploads/2025/04/keri-oobi.png
  keri-oobi-1024x454.png: /wp-content/uploads/2025/04/keri-oobi-1024x454.png
  keri-ipex.png: /wp-content/uploads/2025/04/keri-ipex.png
  keri-ipex-1024x320.png: /wp-content/uploads/2025/04/keri-ipex-1024x320.png
  vlei-impl.png: /wp-content/uploads/2025/04/vlei-impl.png
  vlei-impl-1024x389.png: /wp-content/uploads/2025/04/vlei-impl-1024x389.png
  vlei-env.png: /wp-content/uploads/2025/04/vlei-env.png
  vlei-env-1024x408.png: /wp-content/uploads/2025/04/vlei-env-1024x408.png
  keri-blog-1-768x430.png: /wp-content/uploads/2024/10/keri-blog-1-768x430.png
  keri-blog-1-375x210.png: /wp-content/uploads/2024/10/keri-blog-1-375x210.png
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型アイデンティティの研究をしている開発者の神沼[@t\_kanuma](https://x.com/t_kanuma)です。

この記事は、以下の記事の続編です。

[2024年の分散型アイデンティティ領域の潮流の考察とKERIについて](/domain-overall-keri/)

今回は、KERI Suite（[KERI](https://trustoverip.github.io/tswg-keri-specification/)、[OOBI](https://trustoverip.github.io/tswg-keri-specification/#out-of-band-introduction-oobi)、[ACDC](https://trustoverip.github.io/tswg-acdc-specification/)、[IPEX](https://trustoverip.github.io/tswg-acdc-specification/#issuance-and-presentation-exchange-ipex)、[CESR](https://trustoverip.github.io/tswg-cesr-specification/)）を実装するいくつかのオープンソースを用い、各々にAID（Autonomous Identifier）とKEL（Key Event Log）を持つ2つのエンティティを用意し、ACDCを発行するプロセスを共有します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 1. KERIベースのシステム全体像</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 2. KERI Suiteを構成する要素</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> KELと外部イベントのアンカリング</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> Witness</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> 他者による攻撃からの防御</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> コントローラーによるDuplicity(二枚舌)の防止</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> ACDC（Authentic Chained Data Container）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> OOBI（Out-Of-Band Introduction）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> IPEX（Issuance and Presentation Exchange）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_6"><span class="outline__number">2.6</span> CESR（Composable Event Stream Representation）</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 3. オープンソースを使った試行</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> アプリ開発の全体像と処理方式</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 実行環境と実装方式</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 構成要素とライブラリ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> 発行するVCのスキーマ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> リポジトリ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_6"><span class="outline__number">3.6</span> 参考にしたコード</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 4. 試行とデモの流れ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> アプリ初期化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> OOBI Session確立</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> ACDC発行と受領</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> ACDC失効と削除</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_1"><span class="outline__number">4.4.1</span> 2025/7 失効に関する追記</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 5. 所感</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 6. おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">1. KERIベースのシステム全体像</h2>

[![](images/vlei-arch-1024x408.png)](images/vlei-arch.png)

全体の構成としては、Hyperledger AriesやDIF DWNと同様に、各エンティティが自身のエンドポイントを持ち、P2Pでメッセージをやり取りします。各メッセージはAIDに紐づくKEL上の最新の公開鍵で署名され、HTTPを通じて通信されます。GitHub上で[質問](https://github.com/WebOfTrust/signify-ts/issues/309)したところ、現時点ではAriesと異なり標準的な暗号化は実装されていないようです。（仕様と実装がまだ発展途上であるためと考えられます）

Witnessは、公開鍵を保存・参照するための場所として機能します。詳細は後述します。

<h2 id="outline_1__2">2. KERI Suiteを構成する要素</h2>

前回の記事でご紹介したAIDやKELの仕組みを踏まえたうえで、本記事ではそれに加えてKERI Suiteの各構成要素について解説します。

<h3 id="outline_1__2_1">KELと外部イベントのアンカリング</h3>

[![](images/vlei-anchoring-1024x440.png)](images/vlei-anchoring.png)

<p>KELには鍵に関するイベントだけでなく、任意の外部イベントのダイジェストをイベントとしてアンカリングすることが可能です。本記事の試行においても、VCの発行および失効がイベントとしてKELにアンカリングされています。その目的は<del>、AIDによって実行されたアクションを時系列で記録し、公開することで否認防止につなげたり、ある外部イベントに対してどの時点の公開鍵ペアで署名がなされたかを検証可能にすることなどが考えられます。</del> VerifierによるACDCの検証のためです。<a class="wp-editor-md-post-content-link" href="https://github.com/GLEIF-IT/vlei-trainings">GLEIF公式のvLEIトレーニング用リポジトリ</a>における説明によれば、W3C VCDMやSD-JWT VCとは異なり、ACDCにはIssuerによる署名がついていません。Verifierは検証として、受領したACDCのDigestがTransaction EventとしてIssuerのKELにアンカリング、すなわちハッシュチェーンの中の1つの要素として正当に追加されていることを確認します。要素であるTransaction Eventは直前でActiveな公開鍵ペアの秘密鍵により署名されており、Verifierはどの公開鍵で検証すればよいかも判別できます。 (2025/7追記)</p>

<h3 id="outline_1__2_2">Witness</h3>

Witnessのインフラ構成は、各エコシステムのガバナンスによって定義されます。たとえばGLEIFの場合、いくつかの選択肢が用意されていますが、最もシンプルな構成としては、KELをホストするコントローラー自身が管理するWebサーバー群（最低5台）をWitnessとして利用する方法が挙げられます。

Witnessの役割として、セキュリティに関する2つの主要な目的があると考えられます。

<h4 id="outline_1__2_2_1">他者による攻撃からの防御</h4>

[![](images/kel-basic-1024x288.png)](images/kel-basic.png)

例えば、攻撃者が秘密鍵Bを盗むことに成功した場合、イベントB’ → C’というような、本来とは異なる不正なチェーンを分岐させることが可能になります。これはブロックチェーンにおけるフォークに似た挙動です。ブロックチェーンでは「最も長いチェーンが正」とされる一方で、KERIでは複数のWitnessを介してチェーンの正当性が担保されます。

KERIでは、攻撃者がすべてのWitnessを乗っ取らない限り、チェーンの不正な分岐は成立しません。他者は、各Witness上のKELが一致しているかどうかを検証することで、信頼性を確認します。一致していない場合は検証に失敗し、不正が検出されます。現在はこのように理解しています。

<h4 id="outline_1__2_2_2">コントローラーによるDuplicity(二枚舌)の防止</h4>

コントローラーが、通信相手ごとに同じAIDに対して異なるKELを提示することは、技術的には可能です。しかし、そのような操作を行うとKELの整合性および信頼性が損なわれてしまいます。これを防止するため、Inception EventにはWitness群の情報が明示的に紐付けられます。他者は、これらWitnessに記録されたKELがすべて一致しているかを検証することで、提示された情報の真正性を確認できると理解しています。

<h3 id="outline_1__2_3">ACDC（Authentic Chained Data Container）</h3>

ACDCはKERI SuiteにおけるVerifiable Credentialに相当するものであり、以下のような特徴があります：

<ul>
<li>複数の署名者によるマルチ署名が可能</li>
<li>他のACDCとチェーン関係を構築可能（内部に別ACDCのダイジェストを含む）</li>
<li>IETFのSD-JWTやmDLにおけるMSOと同等の仕組みによるSelective Disclosureに対応</li>
</ul>

マルチ署名は、特に組織IDの発行や管理において重要な役割を果たすと考えています。また、ACDCのチェーン構造は、Issuerの信頼性検証に活用されると理解しています。

さらに、KERIでは前述の「KELと外部イベントのアンカリング」で述べた通り、Holderに送付されたACDC自体にIssuerの署名がアタッチされていないという点も特徴的です。(KEL内でACDCのDigestに対し署名が入る。)  
もちろんIssuerとHolderの間で発生するTransactionにおいては、そのデータ全体に対しIssuerの署名が入るわけですが、そのデータの一部であるACDC自体への署名ではありません。これはOID4VCやAriesにおける一般的なVCの形式とは異なります。

<h3 id="outline_1__2_4">OOBI（Out-Of-Band Introduction）</h3>

OOBIは、AriesにおけるOut-Of-BandでのDID Document交換に相当する仕組みです。通信相手のエンドポイントと公開鍵を取得するためのプロセスとなります。

[![](images/keri-oobi-1024x454.png)](images/keri-oobi.png)

流れとしては下記の理解でいます。  
まず、信頼できる手段（例えばZoomやGoogle Meetなどのビデオ通話など）を使ってOOBI URLを相互に交換し、そのURLからKEL（公開鍵）を取得します。次にKELとURL内に含まれるAIDとのバインドを検証します。

次にAIDのコントローラーであることを証明するために、Challenge-Responseプロトコルを双方向で実施します。ここで、Challenge Wordの送信についても、OOBI URLと同様に、信頼できるOut-Of-Band（OOB）ルートを通じて渡すのが一般的とされています。仕様上はこれに関する明確な規定はなく、KERI上のP2Pメッセージで送信することも技術的には可能と考えていましたが、GitHub上で[質問](https://github.com/WebOfTrust/signify-ts/issues/308)したところ、Challenge WordもOOB経由で渡すべきという見解が示されました。これは、KELの取得と同様に、OOBI URLがインターネット上で公開されている、あるいは悪意ある第三者によって置き換えられるといった、OOBルートの信頼性が確保されていない場合を想定し、なりすましのリスクを防ぐためであると理解しています。

<h3 id="outline_1__2_5">IPEX（Issuance and Presentation Exchange）</h3>

[![](images/keri-ipex-1024x320.png)](images/keri-ipex.png)

IPEXは、ACDCを発行および提示するためのプロトコルであり、IssuerとHolder間のインタラクションを規定します。apply、offer、agreeのステップはすべて任意であり、ユースケースに応じて柔軟にプロセス設計を行うことができます。

<h3 id="outline_1__2_6">CESR（Composable Event Stream Representation）</h3>

CESRはKERIが採用する独自のデータシリアライゼーション方式です。その中には、Base64やBase58、Hexといった一般的なエンコーディングとは異なる独自のバイナリエンコーディング方式も含まれています。KERIにおいて対象となるデータは、識別子（AID）、公開鍵、署名値、ハッシュ（Digest）などの暗号プリミティブです。

CESRでは、こうしたプリミティブを自己フレーミング形式で表現し、バイナリおよびテキストの両形式で、型やサイズ、値そのものを自己完結的に示すことが可能です。そのため、JOSEのように別途メタデータを付与する必要がありません。

また、複数のプリミティブを連結あるいは階層化して構造化できるGroupingの機能も備えており、JSONとは異なりラッパー全体を解析せずにストリーム処理を行える点も特徴です。たとえば、JSONをパースしてメッセージ本体と署名部分を照合するといった処理を行わなくても済みます。

さらに、CESR形式でシリアライズされたデータは、そのままでも構造化された形式として転送や保存に適しているわけですが、それに加えてJSONやCBORのプロパティ値としても埋め込むことができます。

ただし、SDKを利用してアプリケーションを開発する開発者は、CESRの詳細な仕様を深く理解していなくても問題はないと考えられます。というのも、これらの処理はSDK側が内部で担っているためです。

<h2 id="outline_1__3">3. オープンソースを使った試行</h2>

<h3 id="outline_1__3_1">アプリ開発の全体像と処理方式</h3>

[![](images/vlei-impl-1024x389.png)](images/vlei-impl.png)

KERIにはKATE（Key At The Edge）という方針があり、暗号処理（Cryptographic Operation）はフロントエンド側で行い、バックエンドのエージェントは鍵やデータの保管、メッセージのルーティングを担う構成になっていると理解しています。

Web5（DWN）やAries Mobile Appと同様にアプリはフロントエンドのみで構成されています。また同様にバックエンドのWeb APIを直接コールするのではなく、フロントエンド上のSDKを通じて機能にアクセスします。

Ariesと比較すると、Ariesでは、OOBでの鍵交換やVCの発行・提示プロトコルにおける状態管理、他ピアからのメッセージ受信、それに伴うコールバック処理の仕組みなどがSDKによって提供されていました。しかしKERIのライブラリでは、これらの処理は開発者自身が実装する必要があります。

また、アプリケーション、エージェント、Witnessがそれぞれ独自にAIDを持つ構成となっている点もKERIの特徴の一つです。

<h3 id="outline_1__3_2">実行環境と実装方式</h3>

[![](images/vlei-env-1024x408.png)](images/vlei-env.png)

いくつかポイントを列挙します。

<ul>
<li>すべてローカルで完結する。</li>
<li>アプリはVueで構築し、ブラウザ上で動作する。</li>
<li>アプリ側でのOOBIおよびIPEXの状態管理については、今回の試行ではLocal Storageを用いて実装した。</li>
<li>他ピアからのメッセージ受信については、ユーザーによるUI上のリロードボタンのクリックをトリガーとして、エージェントに対してメッセージを問い合わせる方式を採用した。</li>
</ul>

<h3 id="outline_1__3_3">構成要素とライブラリ</h3>

<ul>
<li>Signify-TS
<ul>
<li>フロントエンドアプリのSDK。</li>
</ul>
</li>
<li>KERIA
<ul>
<li>バックエンド側でのアプリのエージェント。</li>
<li>DBを内包している。</li>
<li>WebOfTrustが提供する既成イメージからDockerコンテナとして起動する。</li>
<li>keripyというKERIの仕様を実装するローレベルなライブラリをラップしている。</li>
</ul>
</li>
<li>Witness Demo
<ul>
<li>デモ用に構成済みのWitness群。</li>
<li>WebOfTrustが提供する既成イメージからDockerコンテナとして起動する。</li>
<li>各Witnessの中身は、前述のkeripyである。</li>
</ul>
</li>
<li>vLEI Server
<ul>
<li>vLEI Credentialの全種別のスキーマを保持する。</li>
<li>OOBIプロトコルでアプリ側にスキーマを取り込む。</li>
<li>GLEIFが提供する既成イメージからDockerコンテナとして起動する。</li>
</ul>
</li>
</ul>

<h3 id="outline_1__3_4">発行するVCのスキーマ</h3>

[*vLEI Demystified Part 1: Comprehensive Overviewより引用*](https://medium.com/finema/vlei-demystified-part-1-comprehensive-overview-212349c09643)

上図は、vLEIにおける各Entityと、それぞれの間で発行されるvLEI Credentialの種別（図中のNo.1〜6）を示しています。今回は、その中からQVI vLEI Credentialのスキーマ（プロパティとしてLEIのみを持つシンプルな形式）を使用しました。

<h3 id="outline_1__3_5">リポジトリ</h3>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/GMO-GlobalSign-Holdings-K-K-CTO-office/vlei-issuer">Issuerアプリ</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/GMO-GlobalSign-Holdings-K-K-CTO-office/vlei-holder">Holderアプリ</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/GMO-GlobalSign-Holdings-K-K-CTO-office/keria-witness-vlei_schema">バックエンドインフラ</a></li>
</ul>

<h3 id="outline_1__3_6">参考にしたコード</h3>

<ul>
<li>アプリ側: <a class="wp-editor-md-post-content-link" href="https://github.com/WebOfTrust/signify-ts/tree/main/test/app">Signifyのテストコード</a></li>
<li>バックエンドのインフラ側: <a class="wp-editor-md-post-content-link" href="https://github.com/WebOfTrust/signify-ts/blob/main/docker-compose.yaml">Signifyにあるdocker-compose</a></li>
</ul>

<h2 id="outline_1__4">4. 試行とデモの流れ</h2>

以下の手順でACDCの発行から受領、失効までを実施しました：

<ol>
<li>アプリ初期化（AID/KEL生成、KERIA接続、ACDC Registry作成、スキーマ取り込み）</li>
<li>OOBIセッションの確立</li>
<li>ACDC発行と受領（IPEXでの交換）</li>
<li>ACDC失効と削除</li>
</ol>

<h3 id="outline_1__4_1">アプリ初期化</h3>

<div class="wp-video" style="width: 1140px;"></div>

マスターシークレット（Signify内ではPasscodeと呼ばれます）は、AIDおよびKELの源泉となるものであり、コントローラーが厳密に管理すべき重要な情報です。具体的な管理手段としては、Password Managerソフト(e.g. Chrome Password Manager)を用いる方法が考えられます。

<h3 id="outline_1__4_2">OOBI Session確立</h3>

<div class="wp-video" style="width: 1140px;"></div>

GLEIF vLEIでの実際の運用では、OOBI URLおよびチャレンジワードは、ZoomやGoogle Meetなどのビデオ通話を通じて、信頼できる手段で相手に手渡されると理解しています。

<h3 id="outline_1__4_3">ACDC発行と受領</h3>

<div class="wp-video" style="width: 1140px;"></div>

<h3 id="outline_1__4_4">ACDC失効と削除</h3>

<div class="wp-video" style="width: 1140px;"></div>

~~SignifyとKERIAの実装における失効の仕組みですが、テストコードや試行した結果として、以下の流れであると理解しています。~~

~~1. Issuerが自身のRegistry上の該当のACDCを失効する。~~  
~~1. Registry上のACDCの状態がアップデートされる。~~  
~~2. 失効イベントがKELにアンカリングされる。~~  
~~2. IssuerがOut-Of-BandルートでHolder側に、失効したことを連絡する。~~  
~~3. Holderが自身のRegistry上の該当のACDCを削除する。~~

<h4 id="outline_1__4_4_1">2025/7 失効に関する追記</h4>

最近作られた[GLEIF公式のvLEIトレーニング用リポジトリ](https://github.com/GLEIF-IT/vlei-trainings)における説明によれば、上の動画の内容とは異なり、Revokeの仕組みとして以下の2つのいずれかになる模様です。

<ol>
<li>Push方式:  IssuerがRevokeしたACDCを再度Holderに発行する。Holderは最新のACDCをVerifierに提示する。</li>
<li>Pull方式:  Issuer側がいわゆるRevocation List、Status Listを用意し、VerifierがStatusを問い合わせる。(こちらが推奨ではあるが、実装としてまだ開発途上の段階の模様です。)</li>
</ol>

詳細は、上記リポジトリの「ACDC Presentation and Revocation with KLI: Using the IPEX Protocol」をご参照ください。

<h2 id="outline_1__5">5. 所感</h2>

<ul>
<li>SignifyのSDKは抽象度が高く使いやすいものの、Ariesと比較して型定義やガイドが未整備な部分が多く、現時点の成熟度ではやや劣ると感じました。</li>
<li>AriesではEntityの役割に応じてシステム構成が異なっていましたが、KERIではIssuer・Holder・Verifierのすべてが同様の構成で統一されている点も印象的です。</li>
<li>Ariesと異なり、プロトコルの状態管理やメッセージ受信のハンドリングをフロントエンドアプリ側で担う必要がある点には注意が必要です。</li>
</ul>

<h2 id="outline_1__6">6. おわりに</h2>

本記事では、KERI Suiteを用いたACDC（QVI vLEI Credential）の発行、失効について、一連のプロセスを実践的に試行しました。

今後さらに理解を深めていくにあたって、以下の点が検討事項として挙げられるかもしれません。

<ul>
<li>動画内でのマスターシークレット(Signifyではパスコードと呼ぶ)を起点とした秘密鍵の管理方式の理解</li>
<li>マルチ署名によるACDC発行の試行</li>
<li>複数のACDCをチェーン形式で発行・検証する手法の確認</li>
<li>今回は出来合いのデモ用Witnessを使ったが、keripyを直接使ったWitnessの構築</li>
</ul>

vLEIの普及とともに、KERI Suiteがどのように社会実装されていくのかを引き続き注視していきたいと思います。

本記事がどなたかの参考になれば幸いです。内容に誤り等ございましたら、ご指摘いただけますと幸いです。
