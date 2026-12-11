---
title: 立体物をARマーカーとしたARアプリを試しました
published: '2024-12-06'
updated: '2024-12-06'
categories:
- xr
summary: こんにちは。GMOグローバルサイン・ホールディングスの城戸（@sutobu000）です。 普段はビジュアルシステムの研究開発やインハウスの映像制作・配信などを担当しています。 マーカーを読み込むとキャラクターがマーカー上に表示されたり、目的地までの経
  […]
cover: images/object-ar-thumbnail-768x439.png
thumbnail: images/object-ar-thumbnail-375x214.png
legacy_images:
  object-ar-01.png: /wp-content/uploads/2024/12/object-ar-01.png
  object-ar-02-1024x713.png: /wp-content/uploads/2024/12/object-ar-02-1024x713.png
  object-ar-03.png: /wp-content/uploads/2024/12/object-ar-03.png
  object-ar-04-1024x668.png: /wp-content/uploads/2024/12/object-ar-04-1024x668.png
  object-ar-05-1024x658.png: /wp-content/uploads/2024/12/object-ar-05-1024x658.png
  object-ar-06-1024x668.png: /wp-content/uploads/2024/12/object-ar-06-1024x668.png
  object-ar-07-1024x499.png: /wp-content/uploads/2024/12/object-ar-07-1024x499.png
  object-ar-08.png: /wp-content/uploads/2024/12/object-ar-08.png
  object-ar-09-1024x740.png: /wp-content/uploads/2024/12/object-ar-09-1024x740.png
  object-ar-thumbnail-768x439.png: /wp-content/uploads/2024/12/object-ar-thumbnail-768x439.png
  object-ar-thumbnail-375x214.png: /wp-content/uploads/2024/12/object-ar-thumbnail-375x214.png
---

こんにちは。GMOグローバルサイン・ホールディングスの城戸（[@sutobu000](https://twitter.com/sutobu000)）です。  
普段はビジュアルシステムの研究開発やインハウスの映像制作・配信などを担当しています。

マーカーを読み込むとキャラクターがマーカー上に表示されたり、目的地までの経路が示されたり、スマートフォンなどを通じて現実の風景に3DCGを重ねて表示する技術がARです。

今回はこのARで読み取るマーカーを立体物としたオブジェクトトラッキングを試してみたいと思います。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 立体物をターゲットにしたARについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 試すプロジェクト</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 1. AR Foundation</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> ビルド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> 実機で確認する</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 2. Vuforia</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 設定</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_1"><span class="outline__number">4.2.1</span> Vuforiaアカウント作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_2"><span class="outline__number">4.2.2</span> Vuforia Model Target Generatorを用意</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_3"><span class="outline__number">4.2.3</span> Unityでの設定</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 実機で確認する</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> AR FoundationとVuforiaを比較</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 終わりに</a></li></ul>
</div>

<h2 id="outline_1__1">立体物をターゲットにしたARについて</h2>

ARマーカーは、ARコンテンツを再生・表示させるための目印を指します。  
通常はQRコードのようなマーカーが使用されますが、ARマーカーを使用しないものを「マーカーレスAR」と呼ぶこともあります。

マーカーレスARにはGPSなどからの位置情報を基にARコンテンツを表示させるものや、特定の画像や空間などのオブジェクトを認識して表示させるものがあります。

今回は後者にあたる、立体物をターゲットにしたARマーカーを試してみたいと思います。

<h2 id="outline_1__2">試すプロジェクト</h2>

今回はUnityを使ったARパッケージである以下のものを試していきます。

<ol>
<li><a class="wp-editor-md-post-content-link" href="https://unity.com/ja/solutions/xr/ar#arfoundation">AR Foundation</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.ptc.com/en/products/vuforia/vuforia-engine/ar-app-development">Vuforia</a></li>
</ol>

Unity向けに提供されている[Vuforia](https://www.ptc.com/en/products/vuforia)(PTC社)はUnity4の頃からサポートされているため、SDKやサポートが充実しています。  
また、Vuforiaを用いたアプリをストアに申請する際には有料ライセンスが必要なため、留意が必要です。

AR FoundationはUnity製のパッケージですが、Vuforiaのように簡単に設定することはできず、自身で設定を行う必要があります。

今回はこれらAR FoundationとVuforiaを使って、立体物をARマーカーとして試してみたいと思います。

<h2 id="outline_1__3">1. AR Foundation</h2>

AR Foundationはサンプルが提供されているため、こちらで試してみます。

<h3 id="outline_1__3_1">環境</h3>

<ul>
<li>Unity 6000.0.10f1</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/Unity-Technologies/arfoundation-samples">AR Foundation Samples</a></li>
<li>iOS/Android デバイス（今回は、iPhone15 Pro, iOS 18.2）</li>
</ul>

<h3 id="outline_1__3_2">設定</h3>

Unity HubからGitHubの[AR Foundationのサンプル](https://github.com/Unity-Technologies/arfoundation-samples)を「Add project from disk」で追加することでプロジェクトを開くことができます。

![](images/object-ar-01.png)

プロジェクトが開かれたら、AssetsにあるScenes > ObjectTrackingから対象のアセットを確認します。

CubeとCylinderのアセットがあり、これは`.arobject`というAppleが提供する独自のファイルです。AppleのARKitフレームワークを使用してAR体験を作成するための特定の形式となっています。

<blockquote><p>
  既存の.arobjectファイルを使用しますが、自身でスキャンするオブジェクトを設定したい場合は、事前にiOSでスキャンする必要があります。<a class="wp-editor-md-post-content-link" href="https://developer.apple.com/documentation/arkit/arkit_in_ios/content_anchors/scanning_and_detecting_3d_objects">こちらを参照して作成してください</a>。
</p></blockquote>

`ReferenceObjectLibrary`にこれらの`.arobject`を設定することで、事前にスキャンで作成した立体物をカメラで映すとオブジェクトが反映されます。

また、立体物をARマーカーとして表示させるオブジェクトは、ヒエラルキーの`XR Origin`にあるAR Tracked Object Manager内のTracked Object Prefabから設定可能です。  
デフォルトでは、TriAxisという三軸が表示されます。

![](images/object-ar-02-1024x713.png)

サンプルですので、特に変更せずにビルドしてスマホで確認してみましょう。

<h3 id="outline_1__3_3">ビルド</h3>

今回はiOSにビルドして確認します。

UnityのBuild ProfilesからiOSを選択し、`Switch Platform`を実行します。  
iOSへ切り替えができたら、`Build`を実行します。

![](images/object-ar-03.png)

実行したファイル内にある`.xcodeproj`ファイルをXcodeで開きます。  
iPhoneを接続してビルドします。

<blockquote><p>
  ビルドする際には、XcodeにAppleIDを登録し証明書の作成とチーム設定を行う必要がありますのでご留意ください。
</p></blockquote>

<h3 id="outline_1__3_4">実機で確認する</h3>

実際にARマーカーとなる立体物をカメラを通して確認してみましょう。

<div class="wp-video" style="width: 720px;"></div>

<blockquote><p>
  使用している立体物、つまりCubeやCylinderは印刷物を組み立てて使用しています。<br/>
  AR Foundation Sampleプロジェクトの<code>Assets &gt; Scenes &gt; ObjectTracking &gt; Printable Templates</code>に印刷用の画像データがあります。これをプリントして組み立てて試してみましょう。
</p></blockquote>

<h2 id="outline_1__4">2. Vuforia</h2>

次はVuforiaを試していきます。  
サンプルではなく提供されているソリューションから試すので、AR Foundationより手順が多くなります。

<h3 id="outline_1__4_1">環境</h3>

<ul>
<li>Unity 2022.3.50f1</li>
<li>Vuforia Engine for Unity（Vuforia提供のパッケージ）</li>
<li>Vuforia Model Target Generator
<ul>
<li>モデルターゲット用の3Dモデルを用意</li>
</ul>
</li>
<li>iOS/Androidデバイス（今回は、iPhone15 Pro, iOS 18.2）</li>
</ul>

<h3 id="outline_1__4_2">設定</h3>

<h4 id="outline_1__4_2_1">Vuforiaアカウント作成</h4>

Vuforiaを利用するにはアカウントを作成する必要があります。  
まずはアカウントを作成しましょう。

<https://developer.vuforia.com/auth/register>

アカウント作成が完了したら、次はライセンスのキーコードを取得します。  
「Generate Basic License」から新しく発行しましょう。

<https://developer.vuforia.com/develop/licenses>

<h4 id="outline_1__4_2_2">Vuforia Model Target Generatorを用意</h4>

Vuforiaで立体マーカーを扱うには、「Vuforia Model Target Generator」というツールでマーカーにするモデルを登録する必要があります。

[Downloadsページ](https://developer.vuforia.com/downloads/tools)からModel Target Generatorをダウンロードしてインストールします。

Model Target Generatorを起動させると、次のような画面になります。

![](images/object-ar-04-1024x668.png)

**Create New Model**から新しいターゲットを作成します。

<ul>
<li>CAD Model
<ul>
<li>読み込む3Dモデルを設定します（<a class="wp-editor-md-post-content-link" href="https://developer.vuforia.com/library/objects/model-target-generator-user-guide#:~:text=ignored%20upon%20import.-,Supported%20formats,Adapter%20for%20JT%20is%20installed%2C%20then%20JT%20data%20is%20also%20supported.,-NOTE%3A%C2%A0The">対応しているフォーマットはこちら</a>）。</li>
</ul>
</li>
<li>Model Target Name
<ul>
<li>モデルターゲットの名前を設定します。</li>
</ul>
</li>
<li>Location
<ul>
<li>保存場所を設定します。</li>
</ul>
</li>
</ul>

次に進むと3Dモデルが読み込まれます。

![](images/object-ar-05-1024x658.png)

ここではモデルターゲットとなる3Dモデルの設定を行っています。  
モデルの向き、モデルのスケーリング単位、色から外観を特定するかなど、トラッキングに必要な情報を設定できます。

今回は以下のような設定を行っています。

<ul>
<li>モデルの上向ベクトル: Y</li>
<li>モデルの単位: デシメートル</li>
<li>色分け: 色分けなし</li>
<li>複雑度: 高</li>
<li>トラッキングを最適化: デフォルト</li>
<li>ガイドビュー: アドバンスビューを作成 → フル360°ガイド設定</li>
</ul>

設定が完了したら、モデルターゲットがDatabasesに追加されます。  
追加されたモデルターゲットの**TRAIN**を選択し、指示に従って進めます。  
TRAINのプロセスはやや時間がかかるようです。

![](images/object-ar-06-1024x668.png)

TRAINが完了すると、先ほどのTRAINボタンが**EXPORT**に変わります。  
これを選択すると、Unity Packageフォーマットとしてダウンロードできます。

ダウンロードができたら、次はUnityの設定に進みます。

<h4 id="outline_1__4_2_3">Unityでの設定</h4>

[Downloadsページ](https://developer.vuforia.com/downloads/sdk)から**Vuforia Engine**を選択し、**Download for Unity**で必要なパッケージをダウンロードします。

![](images/object-ar-07-1024x499.png)

Unityの`Assets > Import Package > Custom Package`から、先ほどダウンロードしたパッケージをインポートします。

インポート後、ヒエラルキーを右クリックしてVuforia Engineの項目が増えていることを確認します。

![](images/object-ar-08.png)

ヒエラルキーにある既存の**Main Cameraを削除**し、Vuforia Engineの項目から**AR Camera**を追加します。  
AR CameraのVuforia Behaviorというスクリプトコンポーネントにある**Open Vuforia Engine Configuration**というボタンを押すと、ライセンスキーを登録する項目が表示されるので、先に取得していたライセンスキーコードを登録しておきます。

ここまでできたら、Model Target GeneratorからExportしてきたパッケージを`Assets > Import Package > Custom Package`からインポートします。

インポートしたモデルターゲットをヒエラルキーに追加するために、Vuforia Engineの項目から**Model Target**を選択して追加します。

![](images/object-ar-09-1024x740.png)

追加すると先ほどインポートしたモデルターゲットが表示されます。

今回は分かりやすく赤い矢印をヒエラルキーに追加して、iOSにビルドして確認してみます。

<h3 id="outline_1__4_3">実機で確認する</h3>

実際に立体物をカメラを通して確認してみます。

<div class="wp-video" style="width: 720px;"></div>

トラッキングするとしっかりと追従して表示されるのが確認できます。また、BasicプランのためVuforiaのウォーターマークが付いています。

<h2 id="outline_1__5">AR FoundationとVuforiaを比較</h2>

見栄えとしてはどちらもUnityを通しているので大きな差はありませんし、処理速度についても特に違いはないように思います。

トラッキングのしやすさについては、Vuforiaの方がAR Foundationよりも良いと感じましたが、AR Foundationで設定する`.arobject`をより上手にスキャンしたものを用意すれば、トラッキングがしやすくなる可能性があります。

また、設定のしやすさについては、AR Foundationの方がサンプルがあったため即座に設定できましたが、Vuforiaも提供されるツールなどを用いるものでガイドはしっかりしており非エンジニアでも設定はしやすいものになっている印象でした。  
大きな違いとしては、AR Foundationは`.arobject`、Vuforiaは`3Dモデルデータ`のファイルフォーマットでモデルターゲットを生成するという点です。

`.arobject`は[iOSによるスキャンデータ](https://developer.apple.com/documentation/arkit/arkit_in_ios/content_anchors/scanning_and_detecting_3d_objects)が必要になり、これが障壁になるかもしれません。  
また、Vuforiaについても`3Dモデルデータ`を用意する必要があり、これも障壁となることがあります。  
しかし近年はスマートフォンを利用したスキャンからobjデータなどをエクスポートできるようになっていますので、それほど大きな障壁にはならないかもしれません。

<h2 id="outline_1__6">終わりに</h2>

今回は、ARで読み取るマーカーを立体物としたオブジェクトトラッキングを2つ試しました。  
画像などのARマーカーとは異なり、手順やマーカーのフォーマットが異なるため、まだ難しい部分がありますが、前述の通りスマホによるスキャンの普及が進んでいるため、これらの設定も簡単にできるようになれば、開発の難易度も大きく下がるのではないかと思います。

現在はQRコードなどのマーカーが主流ですが、これらがマーカーレスに置き換わるようになれば、マーカーを印刷したり探してスキャンする必要もなくなり、よりスムーズなフローになると思います。

今回試した立体物のARマーカーも非常に有用なソリューションだと改めて感じました。同じような技術にVPS（Visual Positioning System）などもあり、この分野が当たり前のものとなるよう、知見を広げていけたらと思います。

同じ分野を学んでいる方々のお役に立てれば幸いです。
