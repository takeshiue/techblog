---
title: 【Hyperledger Aries】モバイルアプリ型Holder Agentの開発における選択肢
published: '2022-07-08'
updated: '2024-11-20'
categories:
- decentralized-identity
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 この記事では、Hyperledger
  Indy/Ariesの領域に限定し […]
cover: images/ama-rn-eyecatch-768x543.jpg
thumbnail: images/ama-rn-eyecatch-375x265.jpg
legacy_images:
  ama-rn-4.png: /wp-content/uploads/2022/07/ama-rn-4.png
  ama-rn-4-1024x510.png: /wp-content/uploads/2022/07/ama-rn-4-1024x510.png
  ama-rn-5.png: /wp-content/uploads/2022/07/ama-rn-5.png
  ama-rn-5-1024x369.png: /wp-content/uploads/2022/07/ama-rn-5-1024x369.png
  ama-rn-1.png: /wp-content/uploads/2022/05/ama-rn-1.png
  ama-rn-1-1024x372.png: /wp-content/uploads/2022/05/ama-rn-1-1024x372.png
  ama-rn-eyecatch-768x543.jpg: /wp-content/uploads/2022/07/ama-rn-eyecatch-768x543.jpg
  ama-rn-eyecatch-375x265.jpg: /wp-content/uploads/2022/07/ama-rn-eyecatch-375x265.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事では、Hyperledger Indy/Ariesの領域に限定して、私が考える現時点(2022/7)でのHolder Agentの開発の選択肢をご紹介します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 前提</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Holder Agent開発の選択肢</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 1. 商用のMobile SDKまたはWhite Label(OEM) Appを利用する</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_1"><span class="outline__number">2.1.1</span> Evernym社</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_2"><span class="outline__number">2.1.2</span> Trinsic社</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_3"><span class="outline__number">2.1.3</span> 備考:比較</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 2. Hyperledger Aries</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> Aries Mobile Agent Xamarin / Aries Framework for .NET</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> Aries Mobile Agent React Native / Aries Framework JavaScript</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2_1"><span class="outline__number">2.2.2.1</span> 概要</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2_2"><span class="outline__number">2.2.2.2</span> テックスタックとアーキテクチャ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2_3"><span class="outline__number">2.2.2.3</span> ソースコードリポジトリ構造(2022/3時点)</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_3"><span class="outline__number">2.2.3</span> Aries Framework Go</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">前提</h2>

Hyperledger Indy/Ariesとは何か、またAriesのアーキテクチャなどについては以下の拙著をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]</a></li>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify-latter/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]</a></li>
</ul>

<h2 id="outline_1__2">Holder Agent開発の選択肢</h2>

現時点において、現実的には2つの選択肢になるのではと考えています。

<ol>
<li>SSI/VCモデルの実現を助けてくれる汎用的なプラットフォームサービス。それを展開する米国の会社がいくつかある。その会社が商用提供するHolder Agent開発のためのMobile SDKまたはWhite Label(OEM) Appを利用する。</li>
<li>GitHubのHyperledger Aries公式のリポジトリ群の中に、Holder Agentをモバイルアプリとして開発できるフレームワークが3つあり、それらを利用して開発する。またその内の2つのフレームワークではそれを基盤にした、開発者から見ると参照実装的な位置付けとして捉えることができるモバイルアプリのリポジトリが2つあり、それらのコードを参考にできる。</li>
</ol>

それではそれぞれについて詳しく見ていきます。

<h3 id="outline_1__2_1">1. 商用のMobile SDKまたはWhite Label(OEM) Appを利用する</h3>

<h4 id="outline_1__2_1_1">Evernym社</h4>

Evernym社はアメリカのスタートアップで、Hyperledger Indy/Aries/Ursa、そしてSovrin Networkの発展に貢献してきたSSI分野のリーディングカンパニーです。（詳細は[こちら](https://www.evernym.com/about-evernym/)をご参照ください。）現在はAvastというサイバーセキュリティ会社の傘下に入っています。

Evernymは、以下のプロダクトを提供しています。

<ul>
<li>Holder向け
<ul>
<li>Connect.me
<ul>
<li>Holder Agentとなるモバイルアプリ。</li>
<li>エッジ型でありWalletはモバイルデバイス内に生成される。</li>
<li>App Store/Google Playからインストールできる。</li>
<li>VC発行とProof検証のデモを体験できる<a class="wp-editor-md-post-content-link" href="https://try.connect.me/#">ページ</a>が用意されている。</li>
</ul>
</li>
<li><strong><a class="wp-editor-md-post-content-link" href="https://gitlab.com/evernym/mobile/mobile-sdk/-/tree/main/">Mobile SDK</a></strong>
<ul>
<li>Holder Agentを開発するためのSDK。Walletはエッジ側（モバイルデバイス内）に生成される。</li>
<li>Android/iOSの両プラットフォームに対応している。</li>
<li>各Holderに対応するCloud AgentをEvernymプラットフォーム内に作る必要がある。（SDKだけを利用するとしてもプラットフォームも合わせて使う必要があるということ。）</li>
<li>Evernym社に問い合わせたところ、Holderの開発にMobile SDKを利用するとしても、IssuerとVerifierの環境をACA-Pyなどを使い独自に構築することは可能とのこと。（ただし、<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/concepts/0302-aries-interop-profile/README.md">Aries Interop Profile</a>のバージョンが一致しなくてはならないと推測する。）</li>
</ul>
</li>
<li><strong><a class="wp-editor-md-post-content-link" href="https://gitlab.com/evernym/mobile/react-native-white-label-app/-/tree/main">White Label App</a></strong>
<ul>
<li>Connect.meベースのReact Native製アプリで、画面デザインや文言、DIDCommメッセージの受信方式などをカスタマイズできる。</li>
<li>カスタマイズできる項目は<a class="wp-editor-md-post-content-link" href="https://gitlab.com/evernym/mobile/react-native-white-label-app/-/blob/main/docs/Customization.md">ここ</a>を参照。</li>
<li>Mobile SDKと比較したメリット: 開発工数を少なくできる。</li>
<li>Mobile SDKと比較したデメリット: 自由度が低い。（VC発行やProof検証など他エージェントとやりとりするフローについて変更できないのではないかと、ドキュメントを読んだ上で推測する。）</li>
</ul>
</li>
</ul>
</li>
<li>Issuer、Verifier向け
<ul>
<li>Verity
<ul>
<li>IssuerおよびVertifierを開発するためのREST API/SDK。</li>
<li>ControllerおよびWebhook部分はVertifyユーザー自身の環境に構築する。</li>
<li>Walletを含むAgentはEvernymの環境に構築される。</li>
<li>各種ドキュメント
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://app.swaggerhub.com/apis/evernym/verity-rest-api/1.0">APIのSwagger UI</a></li>
<li>API/SDKのGitLabリポジトリ
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://gitlab.com/evernym/verity/verity-sdk/-/tree/main/docs">開発ガイド</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://gitlab.com/evernym/verity/verity-sdk/-/tree/main/samples">サンプルコード</a></li>
</ul>
</li>
</ul>
</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/verityflow/">Verity Flow</a>
<ul>
<li>ノーコードでUIを操作しながらIssuerとVerifier（の管理画面）を構築する。</li>
<li>開発中の模様で未だサービス提供されていない。</li>
</ul>
</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_1_2">Trinsic社</h4>

[Trinsic社](https://trinsic.id/aries-openapi/)もアメリカのスタートアップです。Evernymと同様にHyperLedger Ariesの発展に貢献してきた会社です。

以下のプロダクトを提供しています。

<ul>
<li>Holder向け
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://trinsic.id/trinsic-wallet/">Trinsic Wallet</a>
<ul>
<li>Holder Agentとなるモバイルアプリ。</li>
<li>エッジ型でありWalletはモバイルデバイス内に作られる。</li>
<li>App Store/Google Playからインストールできる。</li>
</ul>
</li>
<li><strong><a class="wp-editor-md-post-content-link" href="https://trinsic.id/ssi-wallets-3-decisions/">Mobile Starter Kit</a></strong>
<ul>
<li>EvernymにおけるMobile SDKと同等のもので、エッジ側（モバイルデバイス内）にWalletを作る。</li>
<li>Xamarinでの開発が前提となる。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://trinsic.id/white-label/"><strong>White Label App</strong></a>
<ul>
<li>上記のTrinsic Walletをベースとしたもの</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://trinsic.id/identity-wallets/">クラウド型のMobile Wallet SDK</a>
<ul>
<li>上記のMobile Starter Kitとは別にSDKを提供している。</li>
<li>違いとしてWalletはエッジ側ではなく、クラウド側に持つ<a class="wp-editor-md-post-content-link" href="https://docs.trinsic.id/docs#wallet-api">Custodian Wallet</a>である。そのため、自己主権型の度合いは低くなると考える。</li>
<li>さまざまな言語、フレームワークでの開発ができる。</li>
</ul>
</li>
</ul>
</li>
<li>Issuer、Verifier向け
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://trinsic.id/trinsic-core/">Trinsic Core</a>
<ul>
<li>IssuerおよびVerifierのAgentを構築するためのREST API/SDKを提供する。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://trinsic.id/identity-wallets/">Trinsic Studio</a>
<ul>
<li>ノーコードでUIを操作しながらIssuerとVerifier（の管理画面）を構築する。</li>
<li>EvernymのVerity Flowとは異なり、既にサービス提供されている。</li>
</ul>
</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_1_3">備考:比較</h4>

こうして並べてみると、両社のプロダクトのラインナップは非常に似ていることがわかります。主な差異としては以下が挙げられると思います。

<ul>
<li>エッジ型のHolder Agent開発用のMobile SDKについて
<ul>
<li>EvenymはNative(Android/iOS)で開発する。</li>
<li>TrinsicはXamarinで開発する。</li>
</ul>
</li>
<li>ノーコードでIssuerとVerifierを開発できるサービスについて
<ul>
<li>Evernymは開発中で未だサービス提供していない。</li>
<li>Trinsicは既にサービス提供している。</li>
</ul>
</li>
</ul>

<h3 id="outline_1__2_2">2. Hyperledger Aries</h3>

<h4 id="outline_1__2_2_1">Aries Mobile Agent Xamarin / Aries Framework for .NET</h4>

[Aries Mobile Agent Xamarin](https://github.com/hyperledger/aries-mobile-agent-xamarin)(AMA-X)は前述のTrinsic社のエンジニアもContributerになり開発されているリポジトリ自体がモバイルアプリのAgentです。現時点でのリリースはバージョン0.1.0のpre-releaseのみです。GitHubのCode Frequencyなどを確認すると、後述のAries Mobile Agent React Nativeほど活発ではありません。

DIDCommで他Agentとやりとりする基盤/コア部分に、Hyperledger Aries公式の別リポジトリである[Aries Framework for .NET](https://github.com/hyperledger/aries-framework-dotnet)を使っています。  
公式DocによればAries Framework for .NETはクラウド、IoT、そしてモバイルアプリ形式のAgentの開発におけるSSIフレームワークとして利用できるモノです。  
ちなみにこのフレームワークは、当ブログでの筆者の記事でも度々登場する[Aries Cloud Agent – Python(ACA-Py)](https://github.com/hyperledger/aries-cloudagent-python)と同等の位置付けのものですが、ACA-Pyが対応するのはクラウド上のエージェントのみです。

<h4 id="outline_1__2_2_2">Aries Mobile Agent React Native / Aries Framework JavaScript</h4>

<h5 id="outline_1__2_2_2_1">概要</h5>

[Aries Mobile Agent React Native](https://github.com/hyperledger/aries-mobile-agent-react-native)(以降、AMA-RN ※正式な略称ではありません)もAMA-X同様、リポジトリ自体がモバイルアプリのAgentです。まだリリースは何もされていない状態ですが、AMA-Xと比較すると活発に開発が進められているように見えます。現在は[バージョン0.1.0のMVPリリース](https://github.com/hyperledger/aries-mobile-agent-react-native/milestone/1)に向かっている模様です。

DIDComm周りの基盤/コア部分にはACA-Pyや前述のAries Framework for .NETと同等の位置付けのフレームワークである[Aries Framework JavaScript](https://github.com/hyperledger/aries-framework-javascript "Aries Framework JavaScript")(AFJ)を使っています。AMA-RNは、そのコア部分を使いUIを構築しています。

公式DocのよればAFJはNode.js、React Native、およびElectron環境で動作するため、クラウドやモバイル、デスクトップ上のAgentを開発するために使えます。Node.jsとReact Native環境の[開発ガイド/チュートリアル](https://aries.js.org/)も用意されており取り組みやすいと思います。

AMA-Xとの差異として、AMA-RNでは[Hyperledger AriesのConfluence Wiki内](https://wiki.hyperledger.org/display/ARIES/Aries+Bifold+User+Group)で、開発者などコミュニティ関係者のミーティングの議事録がオープンにされています。そこでは今後の方針やロードマップなどを確認できます。

<h5 id="outline_1__2_2_2_2">テックスタックとアーキテクチャ</h5>

ソースコードを読んだ結果として、テックスタックを図示化します。  
[![](images/ama-rn-4-1024x510.png)](images/ama-rn-4.png)

次にアーキテクチャの図化です。  
[![](images/ama-rn-5-1024x369.png)](images/ama-rn-5.png)

以下、簡単な解説です。

<ul>
<li>テックスタックとしては、下層からIndy SDK、AFJ、AMA-RN独自部分（<strong>つまりはController</strong>）と積み重なっている。</li>
<li>Walletもモバイルデバイス内部に作成される。（詳細は<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/docs/design/aries-rfcs.md">AMA-RNの設計ドキュメント</a>を参照。）</li>
<li>流れとして、アプリ起動時に独自部分でAgentオブジェクトを生成、初期化する。それ以降は、AFJのAPIをラップしたAgentオブジェクトが提供するサービスを呼び出していく。</li>
<li>AMA-RN独自部分のコードを参考にしながら、ここを置き換えることで自作のHolder Agentを開発できると考える。</li>
<li>MediatorからHolder方向への通信において、そのプロトコルはDIDComm over WebSocketである。（詳細はAMA-RNの<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/docs/design/aries-rfcs.md">設計ドキュメント</a>を参照。）</li>
</ul>

<h5 id="outline_1__2_2_2_3">ソースコードリポジトリ構造(2022/3時点)</h5>

ソースコードを読みGitHubリポジトリの構造を図示化してみます。  
[![](images/ama-rn-1-1024x372.png)](images/ama-rn-1.png)

以下、簡単な解説です。

<ul>
<li>index.jsがエントリポイントになる。</li>
<li>App.tsxについて
<ul>
<li>AFJを利用して、Walletを包含するAgentオブジェクトの生成、初期化をしている。</li>
<li>Agentオブジェクトの初期化において、.envから以下の環境変数を読み込む。
<ul>
<li>MediatorのEndpoint</li>
<li>LedgerのEndpoint</li>
</ul>
</li>
<li>Agentオブジェクトの初期化において、configs配下に配置されているgenesis-transactionファイルをgenesis-utils経由で読み込む。</li>
</ul>
</li>
<li>App/componentsディレクトリはボタンなどの細かいUI要素を持つ。</li>
<li>App/navigatorディレクトリでUIスタックを用意する。その中にApp/screenディレクトリのビューを入れ込んでいる。</li>
<li>App/screenディレクトリの各ビューの中で
<ul>
<li>Agentオブジェクトが持つDIDComm周りのコアサービスを呼び出している。（このサービスはACA-PyにおけるAdmin APIに相当すると考える。）</li>
<li>useEffect(..)にて他エージェントとのやり取りで発生するイベントをリッスンしている。（ACA-PyにおけるWebhookに相当すると考える。）</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_2_3">Aries Framework Go</h4>

[Aries Framework Go](https://github.com/hyperledger/aries-framework-go)もACA-PyやAFJと同じ立ち位置のフレームワークです。公式Docによれば、REST APIを提供する他、GoやJavaScript環境、そして[モバイルアプリ開発](https://github.com/hyperledger/aries-framework-go/blob/main/cmd/aries-agent-mobile/README.md)にも利用できるようです。

AFJとの差異を述べると、AFJはReact Nativeを前提としていたのに対し、Aries Framework GoではNative(Android/iOS)環境を前提にしているように見えます。

<h2 id="outline_1__3">おわりに</h2>

Ariesのフレームワークにおいては、クラウド型のAgentのための実装が先に進んでいた印象ですが、エッジ型のHolder Agentを開発する土壌も整えられつつあると感じています。

次回の私の記事では、AFJを基盤にした独自のReact Native製Holder Agentを作り、Mediator、Issuer、Verifierと接続してVCモデルを一通り回してみる記事を投稿したいと思います。

どなたかのお役に立てたならば幸いです。
