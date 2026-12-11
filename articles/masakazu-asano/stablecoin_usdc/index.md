---
title: ステーブルコインの概要とテストネットでのUSDCの使用について
published: '2024-11-11'
updated: '2026-04-09'
categories:
- blockchain
summary: はじめに GMOグローバルサイン・ホールディングスCTO室の井上です。ブロックチェーン技術に関する調査や実証実験を担当しています。今回は、暗号資産の一種であるステーブルコインの概要を説明した後、普及が進んでいるステーブルコインの一つであるUSD
  Co […]
cover: images/eyecatch-768x768.webp
thumbnail: images/eyecatch-375x375.webp
legacy_images:
  APIキー設定-1024x588.png: /wp-content/uploads/2024/10/API%E3%82%AD%E3%83%BC%E8%A8%AD%E5%AE%9A-1024x588.png
  usdc発行_ver2-1024x726.png: /wp-content/uploads/2024/10/usdc%E7%99%BA%E8%A1%8C_ver2-1024x726.png
  入金確認-1024x344.png: /wp-content/uploads/2024/10/%E5%85%A5%E9%87%91%E7%A2%BA%E8%AA%8D-1024x344.png
  transfer-1024x328.png: /wp-content/uploads/2024/10/transfer-1024x328.png
  ethアドレス選択-1024x413.png: /wp-content/uploads/2024/10/eth%E3%82%A2%E3%83%89%E3%83%AC%E3%82%B9%E9%81%B8%E6%8A%9E-1024x413.png
  continue-1024x400.png: /wp-content/uploads/2024/10/continue-1024x400.png
  transfer実行_ver2-1024x386.png: /wp-content/uploads/2024/10/transfer%E5%AE%9F%E8%A1%8C_ver2-1024x386.png
  etherscan_ver2-1024x444.png: /wp-content/uploads/2024/10/etherscan_ver2-1024x444.png
  eyecatch-768x768.webp: /wp-content/uploads/2024/10/eyecatch-768x768.webp
  eyecatch-375x375.webp: /wp-content/uploads/2024/10/eyecatch-375x375.webp
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> ステーブルコインとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> ステーブルコインの市場動向</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> USDCについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> テストネットでのUSDCの発行と送金</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> 1. Circle Sandboxアカウントの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> 2. Sandbox APIキーの取得</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> 3. APIキーの設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_4"><span class="outline__number">5.4</span> 4. USDCの発行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_5"><span class="outline__number">5.5</span> 5. USDCの送金</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> おわりに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 参考</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスCTO室の井上です。ブロックチェーン技術に関する調査や実証実験を担当しています。今回は、暗号資産の一種であるステーブルコインの概要を説明した後、普及が進んでいるステーブルコインの一つであるUSD Coin（USDC）を、テストネット環境で発行し、送金する方法をご紹介したいと思います。

<h2 id="outline_1__2">ステーブルコインとは</h2>

ステーブルコインとは、価格の安定性を保つことを目的とした暗号資産（仮想通貨）です。ビットコインに代表される従来の暗号資産は価格の変動が激しく、日常的な取引や価値保存手段として使いにくいことが課題でした。これに対して、ステーブルコインは特定の法定通貨（米ドルなど）や資産（金など）に価値を連動させることで、価格の安定性を保つように設計されています。以下に、ステーブルコインの主な特徴を説明します。

<ol>
<li><strong>価格の安定性</strong><br/>
ステーブルコインは、その名の通り、価値を安定させることを目的とした仮想通貨です。価格が特定の資産（通常は米ドルなどの法定通貨）にペッグ（連動）されるように設計されています。これにより、ビットコインやイーサリアムなどの価格変動が激しい仮想通貨とは異なり、日常的な取引や決済に利用しやすいという利点があります。</li>
<li><strong>裏付け資産の種類</strong><br/>
ステーブルコインは、その価値を担保する方法によって以下のように分類されます。
<ul>
<li><strong>法定通貨担保型</strong>: Tether（USDT）やUSDCなど、発行量と同額の法定通貨（通常は米ドル）を準備金として保有し、これを裏付けにステーブルコインを発行します。</li>
<li><strong>暗号資産担保型</strong>: Dai（DAI）のように、担保としてビットコインやイーサリアムなどの暗号資産を利用します。この場合、価格の変動に対応するために、通常は超過担保を必要とします。</li>
<li><strong>無担保（アルゴリズム）型</strong>: 特定の担保を持たず、アルゴリズムを使って供給量を調整し、価格を安定させます。代表例としてAmpleforthなどが挙げられます。</li>
</ul>
</li>
<li><strong>流動性の高さ</strong><br/>
ステーブルコインは、仮想通貨市場だけでなく、分散型金融（DeFi）や国際送金、オンラインショッピングなど、幅広い分野で利用されています。例えば、USDTやUSDCは、日常的な決済やトレードの手段としても広く採用されています。また、国際送金においては、従来の銀行送金に比べて迅速かつ低コストであるため、特に人気があります。</li>
<li><strong>規制への対応</strong><br/>
ステーブルコインは、規制対応が進んでいることも特徴です。USDCなどのステーブルコインは、定期的に監査され、資金の裏付けが確認されています。また、多くのステーブルコイン発行体が、KYC（本人確認）やAML（マネーロンダリング防止）のための対策を講じており、規制当局との連携も進んでいます。</li>
<li><strong>DeFiでの利用</strong><br/>
ステーブルコインは、分散型金融（DeFi）においても重要な役割を果たしています。DeFiプラットフォーム上で流動性プールに預けたり、貸し借りに利用することで、ユーザーは利息や報酬を得ることができます。価格が安定しているため、投資リスクを抑えた運用が可能です。</li>
</ol>

このように、ステーブルコインは、安定性、流動性、規制対応の高さから、仮想通貨や伝統的な金融の両分野で広く利用されています。

<h2 id="outline_1__3">ステーブルコインの市場動向</h2>

2024年におけるステーブルコイン市場は、引き続き成長を見せています。以下が主な動向です。

<ol>
<li><strong>市場の成長</strong><br/>
ステーブルコインの市場規模は、2024年中頃で約1,650億ドルに達しました。その中でも、Tether（USDT）が最大のシェアを持ち、時価総額は1,140億ドルを超えています。次いでUSD Coin（USDC）が約330億ドル程度で、この2つが市場の大部分を占めています。
</li>
<li>
<p><strong>多様な分野での利用拡大</strong><br/>
ステーブルコインは、分散型金融（DeFi）や国際送金の分野で特に重要な役割を果たしています。DeFiでは、流動性プールやレンディングプロトコルにおいてステーブルコインが大半の取引を占め、安定した価値を持つ資産として利用されています。また、国際送金においてもステーブルコインが活用されており、低コストかつ迅速な取引が可能になったため、利用が増えています。</p>
</li>
<li>
<p><strong>規制の進展</strong><br/>
テラUSD（UST）の崩壊などの事例をきっかけに、ステーブルコインに対する規制が強化されています。特にUSDCのような法定通貨担保型ステーブルコインは、アメリカやヨーロッパで進行中のMiCA（Markets in Crypto-Assets）法などの規制枠組みの下で信頼性を維持しています。このような規制は、ステーブルコイン市場の透明性を向上させ、利用者や投資家の信頼をさらに深める方向に進んでいます。</p>
</li>
<li>
<p><strong>ボラティリティと安定性</strong><br/>
USDTやUSDCなどの主要ステーブルコインは比較的安定した価格を維持していますが、新しいアルゴリズム型ステーブルコインは、市場の不確実性が高まる時期にはペッグを維持しづらい傾向にあります。</p>
</li>
</ol>

このように、ステーブルコインはDeFiの分野のみならず、従来の金融領域でも利用が拡大しており、今後も成長が見込まれています。

<h2 id="outline_1__4">USDCについて</h2>

USDC（USD Coin）は、米ドルに1:1で連動する法定通貨担保型のステーブルコインです。Circle社とCoinbaseによる共同プロジェクトである**Centre Consortium**によって発行され、ブロックチェーン上での安定した取引手段として広く使用されています。以下に、USDCの主要な特徴を紹介します。

<ol>
<li><strong>価格安定性</strong><br/>
USDCは1USDCが1米ドルにペッグされており、常にその価値を維持することを目指しています。これにより、暗号資産市場のボラティリティに影響されることなく、ユーザーは安定した取引手段として利用できます。
</li>
<li>
<p><strong>透明性と準備金</strong><br/>
Circle社は、発行されたUSDCと同額の米ドルやそれに準じた資産を準備金として保有しています。この準備金は定期的に監査され、その結果は公開されるため、ユーザーはUSDCに確実な裏付けがあることを確認できます。Circle社は監査報告書を提供することで、透明性を高めています。</p>
</li>
<li>
<p><strong>規制対応</strong><br/>
USDCは、アメリカ、ヨーロッパおよびその他の国々での規制を遵守するよう設計されています。特に、KYC（本人確認）やAML（マネーロンダリング防止）規制に準拠しており、信頼性の高いステーブルコインとして多くの企業や投資家に利用されています。</p>
</li>
<li>
<p><strong>多様な利用用途</strong></p>
<ul>
<li><strong>決済手段</strong>：USDCを商品やサービスの支払い手段として利用できる店舗やプラットフォームが徐々に増えています。</li>
<li><strong>国際送金</strong>：USDCを使うことで、低コストで迅速な国際送金が可能です。</li>
<li><strong>DeFi（分散型金融）</strong>：USDCはDeFiプロジェクトにおいて、流動性提供、レンディング、ステーキングなどで重要な役割を果たしています。安定した価値を持つため、リスクを最小限に抑えつつ高利回りを目指す投資家に好まれています。</li>
</ul>
</li>
<li><strong>成長と普及</strong><br/>
USDCは現在までに時価総額約330億ドルに達し、USDTに次ぐ時価総額第2位のステーブルコインとなっています。USDCは、特に規制に厳しい国々での信頼が厚く、今後もその利用範囲が拡大すると予想されています。
</li>
<li>
<p><strong>開発者向けツールの提供</strong><br/>
Circle社は、開発者向けに以下のようなツールを提供しています：</p>
<ul>
<li><strong>Circle API</strong>: USDCの発行、償還、送金などの機能を利用可能。</li>
<li><strong>SDK</strong>: 主要プログラミング言語向けのソフトウェア開発キット。</li>
<li><strong>ドキュメンテーション</strong>: 詳細な技術ドキュメントと開発ガイド。</li>
</ul>
</li>
</ol>

これにより、USDCを活用したサービスやアプリケーションの開発が容易になり、開発者がブロックチェーン上での取引やアプリケーションにUSDCを統合しやすくなっています。

<h2 id="outline_1__5">テストネットでのUSDCの発行と送金</h2>

この章では、Circle SandoboxとEthereumのテストネットの一つであるSepoliaテストネットを利用して、テスト用のUSDCを発行して送金するまでの方法を紹介します。

USDCの発行や送金のテストは、USDTのテスト環境である[Circle Sandbox](https://app-sandbox.circle.com/signup/sandbox)を利用すること実行できます。Circle Sandboxは、Circle社が提供するUSDCのテスト環境で、実際の金融取引を発生させることなく、本番環境と同様にUSDTのテストが可能です。Circle Sandboxは、Ethereumブロックチェーン環境としてSepoliaテストネットを利用しています。Sepoliaテストネットは、Ethereumのテストネットの一つで、実際のEthereumメインネットワークと同様の機能を持ち、テスト用の仮想通貨（ETH）やステーブルコインなどのERCトークンの取引を実行できます。

以下に、テスト用USDCの発行と送金の手順を説明します。

<h3 id="outline_1__5_1"><strong>1. Circle Sandboxアカウントの作成</strong></h3>

まず、[Circle Sandbox](https://app-sandbox.circle.com/signup/sandbox)でアカウントを作成します。サインアップ後、開発者向けダッシュボードにアクセスできるようになります。

<h3 id="outline_1__5_2"><strong>2. Sandbox APIキーの取得</strong></h3>

ダッシュボードから、テスト環境用の**Sandbox APIキー**を取得します。このAPIキーを使って、開発環境でAPIを呼び出してテストします。

<h3 id="outline_1__5_3"><strong>3. APIキーの設定</strong></h3>

CircleのAPIは、USDCの発行、送金、受け取り、管理を行うためのさまざまなエンドポイントを提供しています。取得したSandbox APIキーを使って、様々な操作を実行できます。取得したAPIキーを[Circle開発環境APIプレイグラウンド](https://sample-sandbox.circle.com/)に設定します。  
![](images/API%E3%82%AD%E3%83%BC%E8%A8%AD%E5%AE%9A-1024x588.png)

<h3 id="outline_1__5_4"><strong>4. USDCの発行</strong></h3>

<ul>
<li>APIプレイグラウンドの<a class="wp-editor-md-post-content-link" href="https://sample-sandbox.circle.com/flow/charge">USDC発行（カード払い）</a>で、架空のクレジットカードからの入金により、USDCを発行します。<br/>
<img alt="" decoding="async" src="images/usdc%E7%99%BA%E8%A1%8C_ver2-1024x726.png"/>
</li>
<li>
<p>ダッシュボードでUSDCが発行できたことが確認できます。<br/>
<img alt="" decoding="async" src="images/%E5%85%A5%E9%87%91%E7%A2%BA%E8%AA%8D-1024x344.png"/></p>
</li>
</ul>

<h3 id="outline_1__5_5"><strong>5. USDCの送金</strong></h3>

<ul>
<li>
<p>発行したUSDCは任意のEthereumアドレスに送金することが出来ます。USDCの送金にはダッシュボードのTrnsfer機能を利用します。<br/>
<img alt="" decoding="async" src="images/transfer-1024x328.png"/></p>
</li>
<li>
<p>送付先を指定します。任意のEthereumアドレスを指定することができます。<br/>
<img alt="" decoding="async" src="images/eth%E3%82%A2%E3%83%89%E3%83%AC%E3%82%B9%E9%81%B8%E6%8A%9E-1024x413.png"/></p>
</li>
<li>
<p>送金したいUSDCの金額を指定します。<br/>
<img alt="" decoding="async" src="images/continue-1024x400.png"/></p>
</li>
<li>
<p>Transferを押下して送金を実行します。<br/>
<img alt="" decoding="async" src="images/transfer%E5%AE%9F%E8%A1%8C_ver2-1024x386.png"/></p>
</li>
<li>
<p><a class="wp-editor-md-post-content-link" href="https://sepolia.etherscan.io/">Etherscan</a>にて指定したEthereumアドレスへの送金が完了していることが確認できます。<br/>
（Etherscanは、Ethereumブロックチェーン上のトランザクションやアドレス、スマートコントラクトのデータを確認・追跡できるブロックチェーンエクスプローラーです。）<br/>
<img alt="" decoding="async" src="images/etherscan_ver2-1024x444.png"/><br/>
</p>
</li>
</ul>

USDCは[ERC-20トークン規格](https://ethereum.org/ja/developers/docs/standards/tokens/erc-20/)に準拠しているため、Ethereumブロックチェーン上で標準的なERC-20トークンとして動作します。このため、Ethereumのスマートコントラクト開発にUSDCを統合することができます。また、Web3.jsやEthers.jsのようなEthereum用のライブラリを使えば、DApps内でUSDCの送受信や他のスマートコントラクトとのやり取りも簡単に実装することが可能です。

<h2 id="outline_1__6">おわりに</h2>

本ブログでは、価格の安定性を保つことを目的とした暗号資産であるステーブルコインについてと、主要なステーブルコインであるUSDCについて説明しました。そのあとに、USDCの発行元であるCircle社が提供する開発者向けのテスト環境を利用して、Sepoliaテストネットでの、USDCの発行、送金の機能を紹介しました。  
最後まで読んでくださりありがとうございました。

<h2 id="outline_1__7">参考</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.coingecko.com/research/publications/state-of-stablecoins-2024">State of Stablecoins: 2024 | CoinGecko</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://thepaypers.com/expert-opinion/navigating-stablecoin-evolution-outlook-and-opportunities-for-2024--1267356">Navigating stablecoin evolution: outlook and opportunities for 2024 | The Paypers</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.cryptoglobe.com/latest/2024/02/stablecoin-market-cap-explodes-to-138-billion-in-2024-reveals-ccdata/">Stablecoins’ Total Market Cap Explodes to $138 Billion in 2024, Reveals CCData | CryptoGlobe</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.riseworks.io/blog/stablecoin-stats">24 Incredible Stablecoin Stats From 2024 | RiseWorks</a></li>
</ul>
