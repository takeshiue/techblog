---
title: より正確な位置情報を取得するVPSについて
published: '2025-01-17'
updated: '2025-01-17'
categories:
- xr
summary: こんにちは。GMOグローバルサイン・ホールディングスの城戸（@sutobu000）です。 普段はビジュアルシステムの研究開発やインハウスでの映像制作・配信を担当しています。 今回は、AR（拡張現実）に関連する「VPS（ビジュアルポジショニングシステム
  […]
cover: images/vps-gps-thumbnail-768x439.png
thumbnail: images/vps-gps-thumbnail-375x214.png
legacy_images:
  vps-gps-thumbnail-768x439.png: /wp-content/uploads/2025/01/vps-gps-thumbnail-768x439.png
  vps-gps-thumbnail-375x214.png: /wp-content/uploads/2025/01/vps-gps-thumbnail-375x214.png
---

こんにちは。GMOグローバルサイン・ホールディングスの城戸（[@sutobu000](https://twitter.com/sutobu000)）です。  
普段はビジュアルシステムの研究開発やインハウスでの映像制作・配信を担当しています。

今回は、AR（拡張現実）に関連する「VPS（ビジュアルポジショニングシステム）」について詳しく紹介します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> VPSとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> AR（Augmented Reality）とは</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> VRとARの違い</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_1"><span class="outline__number">2.1.1</span> ARとMRの違い</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> ARの活用事例</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> ARにおけるGPSとVPS</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> GPSの課題</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> VPSのメリット</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> VPSの仕組み</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> ARでのVPSの活用</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 終わりに</a></li></ul>
</div>

<h2 id="outline_1__1">VPSとは</h2>

VPSは画像情報を利用して位置情報を特定するシステムであり、事前に作成された3Dマップやデータベースを基に、デバイスのカメラで取得した画像から周囲の環境を認識し、現在地や向きを特定します。  
この技術は、特に精度が求められるARアプリケーションにおいて有用であり、GPS以外の位置特定技術として注目されています。

まずはVPSについて説明する前に、ARやGPSについて簡単に触れたいと思います。

<h2 id="outline_1__2">AR（Augmented Reality）とは</h2>

ARはAugmented Realityの略で、日本語では「拡張現実」と訳されます。  
この技術は、現実の環境に仮想の情報や画像を重ね合わせることで、ユーザーに新たな体験を提供します。具体的には、スマートフォンを通じて現実の風景にデジタルオブジェクトを重ねたり、特定のマーカーを読み込むことでキャラクターを表示させたりといった使い方が可能です。

<h3 id="outline_1__2_1">VRとARの違い</h3>

ARとよく比較されるのがVR（Virtual Reality）です。  
VRはユーザーを完全にデジタル空間に没入させる体験を提供します。一方、ARは実際の風景に情報を加える技術です。以下にそれぞれの特徴を示します。

<ul>
<li><strong>VR (Virtual Reality)</strong>:
<ul>
<li>ユーザーはVRゴーグルを装着し、計算機生成された世界にいる感覚を得ます。主にゲームやシミュレーション、トレーニングに使われます。</li>
</ul>
</li>
<li><strong>AR (Augmented Reality)</strong>:
<ul>
<li>ARは現実世界を「拡張」する技術であり、ナビゲーション、教育、エンターテインメント、工業設計など多様な分野で利用されています。</li>
</ul>
</li>
<li><strong>MR (Mixed Reality)</strong>:
<ul>
<li>MRは現実と仮想を融合させた体験を提供します。デバイスのカメラやセンサーが実際の環境を捉えることで、仮想オブジェクトが現実と相互作用できるため、教育や設計プロセスでの活用が期待されています。</li>
</ul>
</li>
</ul>

<h4 id="outline_1__2_1_1">ARとMRの違い</h4>

ARとMRはどちらも現実環境に干渉していますが、以下の点で異なります。

<ul>
<li><strong>AR</strong>:
<ul>
<li>実世界に仮想情報を重ねて表示しますが、ユーザーが仮想情報に直接触れて相互作用することはできません。</li>
</ul>
</li>
<li><strong>MR</strong>:
<ul>
<li>仮想情報が現実の環境に密接に関わり、ユーザーが物理的に相互作用できる体験を提供します。</li>
</ul>
</li>
</ul>

ARは特定のデバイスを必要とせず、スマートフォンなどで簡単に体験できるため、開発から実験までのコストが比較的低いことも特徴の一つです。

<h3 id="outline_1__2_2">ARの活用事例</h3>

AR技術は、観光地での情報提供アプリ、教育現場でのインタラクティブ教材、DIYやメンテナンス作業を支援するアプリなど、多くのシーンで活用されています。しかし、AR技術には精度や実用性に関する課題もあります。

<h2 id="outline_1__3">ARにおけるGPSとVPS</h2>

AR技術で位置情報を取得する際、一般的に使用されるのがGPS（Global Positioning System）です。GPSは人工衛星からの信号を受信して位置情報を特定するシステムです。

ここでいうGPSは一般的な用語として広く使われていますが、実際にはアメリカが運用する衛星システムに特有の名称であり、もっと広義の概念を含む「GNSS（Global Navigation Satellite System）」という用語があります。  
GNSSは、世界中の多くの国によって運営されるさまざまな衛星ナビゲーションシステムを指し、多数の衛星を利用して位置情報を提供します。このため、特定の衛星システムに依存せず、各地域で利用可能な衛星を活用することができます。

例えば、アメリカではGPSが運用されていますが、日本では「みちびき」という衛星システムが利用されており、現在の日本での位置情報サービスはGPSだけでなくこのみちびきを利用しています。

<table>
<thead>
<tr>
<th></th>
<th>GNSS（単独測位）</th>
<th>GNSS（相対測位）</th>
<th>VPS</th>
</tr>
</thead>
<tbody>
<tr>
<td>測位</td>
<td>単独測位*</td>
<td>相対測位*</td>
<td>画像による測位</td>
</tr>
<tr>
<td>特定方法</td>
<td>複数の衛星から受信する未知点を特定</td>
<td>衛星から既知点を参照し未知点を特定</td>
<td>画像情報を基にした位置情報取得</td>
</tr>
<tr>
<td>精度</td>
<td>数m程度</td>
<td>数cm程度</td>
<td>数cm程度</td>
</tr>
<tr>
<td>屋内</td>
<td>難しい</td>
<td>難しい</td>
<td>比較的有効</td>
</tr>
<tr>
<td>環境</td>
<td>野外、開けた場所</td>
<td>野外、開けた場所</td>
<td>特定エリア、限定的な環境</td>
</tr>
</tbody>
</table>

\*単独測位と相対測位について

<ul>
<li>単独測位（Standalone Positioning）:
<ul>
<li>複数の衛星からの信号を利用して、受信機が自身の位置を特定する方法。単一の受信機が衛星から直接情報を取得し、位置を算出しますが、都市部や障害物が多い環境では信号が遮断されやすく、精度が低下することがあります。通常、精度は数メートル程度です。</li>
</ul>
</li>
<li>相対測位（Differential Positioning）:
<ul>
<li>既知の位置に設置された基準局（固定点）からの情報を利用して、受信機の位置をより高い精度で特定する方法。基準局が衛星信号を受信し、そのデータを用いて補正信号を送信することで、周囲の移動体の位置を正確に特定します。精度が数センチメートルにまで向上することができますが、基準局との距離や環境によっては、信号が受信できない場合もあります。</li>
</ul>
</li>
</ul>

参考: [GNSS測位とは | 国土地理院](https://www.gsi.go.jp/denshi/denshi_aboutGNSS.html)

<h3 id="outline_1__3_1">GPSの課題</h3>

GPS（GNSS）の主な課題は以下の通りです：

<ul>
<li><strong>精度の低下</strong>:
<ul>
<li>建物や障害物が多い都市部や屋内ではGPS信号が乱れ、時に不正確な位置特定を引き起こします。</li>
</ul>
</li>
<li><strong>立体的な位置情報の不足</strong>:
<ul>
<li>3D空間での位置特定が難しく、特に高層ビルや地下での正確な位置把握が課題です。</li>
</ul>
</li>
<li><strong>電波状況の影響</strong>:
<ul>
<li>雲や悪天候、地下、狭い通路などで信号受信状況が悪化し、位置情報取得が困難になることがあります。</li>
</ul>
</li>
</ul>

これらの問題を解決する技術として、VPS（Visual Positioning System）が注目されています。

<h3 id="outline_1__3_2">VPSのメリット</h3>

<ul>
<li><strong>高精度な位置特定</strong>:
<ul>
<li>VPSは3Dマップを基に周囲を認識するため、GPSよりも高精度に位置を特定できます。</li>
</ul>
</li>
<li><strong>マーカー不要</strong>:
<ul>
<li>特定のマーカーがなくても、周囲のランドマークや環境を基に位置を判断できます。</li>
</ul>
</li>
<li><strong>屋内外を問わない</strong>:
<ul>
<li>GPSが苦手とする屋内でも、高い環境認識能力を発揮します。</li>
</ul>
</li>
</ul>

事前にエリアマップデータなどが必要ではありますが、それらが整備されていれば高精度な位置特定が可能です。特に、通信が届きづらい屋内での利用において、その優位性が際立ちます。

<h3 id="outline_1__3_3">VPSの仕組み</h3>

VPSがどのように位置を特定するのか、その仕組みを簡単に説明します。

<ol>
<li><strong>画像取得</strong>:
<ul>
<li>デバイスのカメラが周囲を撮影し、特徴的な要素（看板、模様など）を記録します。</li>
</ul>
</li>
<li><strong>特徴点抽出</strong>:
<ul>
<li>撮影した画像から特徴点を検出して、特異なパターンや形状を捉えます。</li>
</ul>
</li>
<li><strong>マッチング</strong>:
<ul>
<li>抽出された特徴点を事前に取得したマッピングデータと照合し、環境内での位置を推定します。</li>
</ul>
</li>
<li><strong>位置推定</strong>:
<ul>
<li>マッチング結果を基に位置を特定し、複数のマッチングから最も信頼性の高い位置情報を選択します。</li>
</ul>
</li>
<li><strong>更新</strong>:
<ul>
<li>デバイスが移動する際には、リアルタイムで情報を更新します。</li>
</ul>
</li>
</ol>

この全てのプロセスを繰り返すことで、位置を高精度に特定することが可能です。既存のVPSを活用したアプリケーションでは、GPSの大体の場所を把握した後にVPSを用いてより詳細な位置を特定するというケースが多く見受けられます。

<h3 id="outline_1__3_4">ARでのVPSの活用</h3>

VPS技術はARにおいて特に活用される場面が多いと感じます。

例えば、観光地において、VPSを利用したアプリは観光客にリアルタイムで情報を提供することも可能です。カメラを通して周囲を見渡すと、名所や歴史的建物の詳細が表示されるほか、ナビゲーション機能も搭載されており、目的地までの最適なルートを示してくれます。GPSでも位置の特定はできますが、見ている方向や高度など詳細な位置についてはVPSを使うことでより精度の高い体験を提供することができそうです。

家庭や工場でのDIY作業、または設備のメンテナンスにおいても、VPSが活用することはできそうです。自身が作業している環境において、修理や組み立ての手順が画面上に表示され、正しい方法で作業を進めることができるといったサポートも期待できます。

商業施設でもVPSを利用したナビゲーションサービスを展開することもできます。モール内や大型店舗で、来店客は特定の商品への経路をリアルタイムで表示することができ、効率的に買い物を進めることができます。

<h2 id="outline_1__4">終わりに</h2>

VPS技術は現在注目されている技術であり、機械学習やコンピュータビジョンといった先進技術に支えられています。これにより、リアルタイムでの位置情報提供がさらに発展することが期待されます。特に、スマートシティやIoTの進展に伴い、VPSの利用が拡大するでしょう。

VPS技術を活用するには、事前に3Dマップなどのデータを準備する必要がありますが、近年ではLiDARセンサー搭載のデバイスや、PLATEAUプロジェクトが提供する3Dモデルなどを用いることで、データ収集が容易になっており、そのハードルは下がりつつあります。

また、XR（Extended Reality）分野として、AR、VR、MRは年々進化を遂げています。デバイスに関しては、特にVRが盛り上がりを見せていますが、ARのデバイスも開発が進んでいます。今後もこの分野はますます活発になることが予想されます。

今回お話ししたVPS技術も、ARの新たなデバイスの登場によって普及が加速したり、地下施設など通信環境が限られた場所でも高精度な案内が可能になるなど、多様なアプリケーションへ展開されて私たちの生活に密接に関連していくことが期待できる技術です。
