---
title: Tensorflow.jsで人物セグメンテーションを使いWebカメラ映像から背景を透過する
published: '2024-08-21'
updated: '2024-08-21'
categories:
- frontend
summary: こんにちは。GMOグローバルサイン・ホールディングスの城戸(@sutobu000)です。 普段はビジュアルシステムの研究開発、インハウスの映像制作・配信など担当しております。 今回は「TensorFlow」という機械学習とディープラーニングのためのO
  […]
cover: images/onetech-tensorflow-1-768x439.png
thumbnail: images/onetech-tensorflow-1-375x214.png
legacy_images:
  tensorflow-body-segmentation-01.png: /wp-content/uploads/2024/08/tensorflow-body-segmentation-01.png
  tensorflow-body-segmentation-02.png: /wp-content/uploads/2024/08/tensorflow-body-segmentation-02.png
  tensorflow-body-segmentation-03.png: /wp-content/uploads/2024/08/tensorflow-body-segmentation-03.png
  onetech-tensorflow-1-768x439.png: /wp-content/uploads/2024/08/onetech-tensorflow-1-768x439.png
  onetech-tensorflow-1-375x214.png: /wp-content/uploads/2024/08/onetech-tensorflow-1-375x214.png
---

こんにちは。GMOグローバルサイン・ホールディングスの城戸([@sutobu000](https://twitter.com/sutobu000))です。  
普段はビジュアルシステムの研究開発、インハウスの映像制作・配信など担当しております。

今回は「TensorFlow」という機械学習とディープラーニングのためのOSSライブラリを使って、GoogleMeetのような背景合成を試してみましょう。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> TensorFlow.jsとは</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> MediaPipeとは</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Body Segmentationを試す</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> Canvas用意</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> Webカメラ映像をCanvasに描画</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> TensorFlowとMediaPipeを追加</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> TensorFlowとMediaPipeの処理追加</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 背景のアルファを0にする</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">TensorFlow.jsとは</h2>

[TensorFlow.js](https://www.tensorflow.org/js?hl=ja)は、機械学習ライブラリ「[TensorFlow](https://www.tensorflow.org/?hl=ja)」をJavaScriptで使用可能にしたもの。

ブラウザ上で機械学習モデルを利用することができるようになります。  
これによりWebフロントエンド開発者でも機械学習技術を容易に利用することができます。

機械学習モデルには以下のようなものがあります。

<ul>
<li>オブジェクト検出</li>
<li>画像分類・セグメンテーション</li>
<li>ジェスチャー認識</li>
<li>顔検出</li>
<li>姿勢ランドマーク検出</li>
<li>テキスト分類</li>
<li>言語検出機能</li>
</ul>

など、多くの用途に合うモデルを活用することができます。

これらの機械学習モデルはTensorFlowに備わっているものもありますが、MediaPipeというマルチモーダル機械学習パイプラインを構築するオープンソースのクロスプラットフォームフレームワークも使用します。

<h3 id="outline_1__1_1">MediaPipeとは</h3>

[MediaPipe](https://ai.google.dev/edge/mediapipe/solutions/guide?hl=ja)は、オープンソースのクロスプラットフォームフレームワークです。主にビジョン、音声、ジェスチャーなどのマルチモーダルな機械学習パイプラインを構築するために使用されます。

高度なコンピュータビジョンタスクを実行するためのパイプラインを簡単に構築できるように設計されており、ビデオや画像の処理、オブジェクト検出、姿勢推定、手のジェスチャー認識など、主にリアルタイム処理などに特化しています。

TensorFlowもMediaPipeどちらもGoogleが開発しており、MediaPipeの機械学習モデルはGoogleMeetなどにも使われています。

GoogleMeet開発記事：<https://research.google/blog/background-features-in-google-meet-powered-by-web-ml/>

<h2 id="outline_1__2">Body Segmentationを試す</h2>

今回はGoogleMeetと同じ人体認証であるBody Segmentationを実行するためにTensorFlow.jsとMediaPipeのモデルを用いてWebカメラの映像から人物以外の背景を透過させるまで試します。

背景透過といえば、グリーンバックのスクリーンを使うクロマキー処理といったものが主流かつ一般的かと思います。

その背景をクロマキー処理のように削除するために、MediaPipeのBody Segmentationのモデルにより、人物を検出した前景とそれ以外の背景とで区別し背景のalphaを0にするといった処理を実行していきます。

<h3 id="outline_1__2_1">環境</h3>

静的環境で実行するため特にこれといった環境は用意しません。  
今回は私が慣れているSvelteを使って実装していきます。

SvelteKitのSkelton Projectから始めます。

<pre><code class="language-bash line-numbers">npm create svelte@lastest my-app

Which Svelte app template?
│  Skeleton project (テンプレートはBlankであるSkeltonを選択)
~~
cd my-app
npm install
npm run dev -- --open (ブラウザが開いて、Welcome to SvelteKitが表示されたらOK)
</code></pre>

<h3 id="outline_1__2_2">Canvas用意</h3>

<ul>
<li>src/routes
<ul>
<li>+page.svelte (これを編集)</li>
</ul>
</li>
</ul>

---

**以降全て+page.svelteに記載**

<pre data-language="HTML"><code class="language-markup line-numbers">&lt;!-- Webカメラ映像取得用 --&gt;
&lt;video id="video" width="1920" height="1080"&gt;
  &lt;track kind="captions" /&gt;
&lt;/video&gt;
&lt;!-- 出力用キャンバス --&gt;
&lt;canvas id="output"&gt;&lt;/canvas&gt;

&lt;style&gt;
  video {
  display: none;
  }
  canvas {
  width: 640px;
  height: auto;
  aspect-ratio: 16/9;
  }
&lt;/style&gt;
</code></pre>

<h3 id="outline_1__2_3">Webカメラ映像をCanvasに描画</h3>

Webカメラの映像を使用するため、その映像を取得してCanvasに試しに描画しています。

<p><!-- _header: SelfieSegmentation - 人物セグメーション --></p>

<pre><code class="language-ts line-numbers">&lt;script lang="ts"&gt;
  import { onMount } from 'svelte';

  let video: HTMLVideoElement;
  let canvas: HTMLCanvasElement;
  let ctx: CanvasRenderingContext2D;

  onMount(async () =&gt; {
    // DOM要素の取得
    video = document.getElementById('video') as HTMLVideoElement;
    canvas = document.getElementById('output') as HTMLCanvasElement;
    ctx = canvas.getContext('2d');

    // カメラからの映像ストリームを取得し、ビデオ要素にセット
    const stream = await navigator.mediaDevices.getUserMedia({
      video: {
        width: { ideal: 1920 },
        height: { ideal: 1080 }
      }
    });
    video.srcObject = stream;
    video.play();

    // ビデオのメタデータが読み込まれたら、キャンバスのサイズを設定し初期化
    video.onloadedmetadata = () =&gt; {
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;

      processFrame();
    };
  });

  async function processFrame() {
    if (!video || !ctx) return;

      // ビデオフレームをCanvasに描画
    ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    // 次のフレームの処理
    requestAnimationFrame(processFrame);
  }
&lt;/script&gt;
</code></pre>

<h3 id="outline_1__2_4">TensorFlowとMediaPipeを追加</h3>

こちらを参考に進めます↓  
<https://github.com/tensorflow/tfjs-models/tree/master/body-segmentation>

<pre><code class="language-bash line-numbers">npm i @tensorflow/tfjs-core @tensorflow/tfjs-converter @tensorflow/tfjs-backend-webgl @mediapipe/selfie_segmentation @tensorflow-models/body-segmentation
</code></pre>

<ul>
<li>@tensorflow/tfjs-core: TensorFlow.jsのコアライブラリ</li>
<li>@tensorflow/tfjs-converter: TensorFlowモデルをフロントで使用できるように変換</li>
<li>@tensorflow/tfjs-backend-webgl: GPUを利用して高速な数値計算を行う</li>
<li>@mediapipe/selfie_segmentation: MediaPipeのモデル</li>
<li>@tensorflow-models/body-segmentation: TensorFlow.js用のモデル</li>
</ul>

参照: <https://github.com/tensorflow/tfjs>

<h3 id="outline_1__2_5">TensorFlowとMediaPipeの処理追加</h3>

<pre><code class="language-ts line-numbers">  import { onMount } from 'svelte';

+ import '@mediapipe/selfie_segmentation';
+ import '@tensorflow/tfjs-core';
+ import '@tensorflow/tfjs-backend-webgl';
+ import * as bodySegmentation from '@tensorflow-models/body-segmentation';


  let video: HTMLVideoElement;
  let canvas: HTMLCanvasElement;
  let ctx: CanvasRenderingContext2D;
+ let segmenter: any;

</code></pre>

TensorFlow.jsとMediaPipeをimportしてsegmenterも用意。

---

<pre><code class="language-ts line-numbers">  onMount(async () =&gt; {
    // DOM要素の取得
    video = document.getElementById('video') as HTMLVideoElement;
    canvas = document.getElementById('output') as HTMLCanvasElement;
    ctx = canvas.getContext('2d');

    // カメラからの映像ストリームを取得し、ビデオ要素にセット
    const stream = await navigator.mediaDevices.getUserMedia({
      video: {
        width: { ideal: 1920 },
        height: { ideal: 1080 }
      }
    });
    video.srcObject = stream;
    video.play();

    // ビデオのメタデータが読み込まれたら、キャンバスのサイズを設定し初期化
    video.onloadedmetadata = () =&gt; {
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;

-     processFrame();
+     init();
    };

+   async function init() {
+     // ボディセグメンテーションモデルの作成
+     await createBodySegmentation();
+     // フレーム処理の開始
+     processFrame();
+   }
</code></pre>

モデルを作成してから `processFrame()` を実行するために追加と一部書き換え。

---

<pre><code class="language-ts line-numbers">  async function processFrame() {
    if (!video || !ctx) return;

+   // 人物のセグメンテーションを実行
+   const segmentation = await segmentPeople();

+   const coloredPartImage = await bodySegmentation.toBinaryMask(segmentation);
+   const opacity = 0.7;
+   const flipHorizontal = false;
+   const maskBlurAmount = 0;
+   await bodySegmentation.drawMask(canvas, video, coloredPartImage, opacity, maskBlurAmount, flipHorizontal);

-   // ビデオフレームをCanvasに描画
-   ctx.drawImage(video, 0, 0, canvas.width, canvas.height);

    // 次のフレームの処理
    requestAnimationFrame(processFrame);
  }

+ async function createBodySegmentation() {
+   // ボディセグメンテーションモデルの設定
+   const model = bodySegmentation.SupportedModels.MediaPipeSelfieSegmentation;
+   const segmenterConfig = {
+     runtime: 'mediapipe' as const,
+     solutionPath: '/node_modules/@mediapipe/selfie_segmentation',
+     modelType: 'general'
+   };
+   // セグメンターの作成
+   segmenter = await bodySegmentation.createSegmenter(model, segmenterConfig);
+ }

+ async function segmentPeople() {
+   // ビデオフレームから人物のセグメンテーションを実行
+   const estimationConfig = { flipHorizontal: false };
+   return await segmenter.segmentPeople(video, estimationConfig);
+ }
});
</code></pre>

`processFrame()` は Webカメラからの映像をただ描画するだけではなく、人物のセグメンテーションを実行するために `bodySegmentation.toBinaryMask(segmentation);` を追加し実行しています。

その後の `await bodySegmentation.drawMask()` では引数にoptionを追加することで背景マスクの透過具合やマスクする境界のブラー数値なども指定ができます。

`createBodySegmentation()` では人物のセグメンテーション、ボディセグメンテーションをimportしたMediaPipeから指定し、セグメンターを作成を行なっています。

`segmentPeople()` は作成したセグメンターを使ってWebカメラの映像から人物のセグメンテーションを実行します。

実行すると以下の画像のように人物の前景とそれ以外の背景で区分けできているのが確認できます。  
![](images/tensorflow-body-segmentation-01.png)

<h2 id="outline_1__3">背景のアルファを0にする</h2>

ここまでで前景と背景を分けて処理することができました。  
opacityで背景マスクの透過具合を指定できますが、背景自体を透過するものでは無いので、次はこの背景のカラー情報からアルファ値を0にします。

<pre><code class="language-ts line-numbers">    // 人物のセグメンテーションを実行
    const segmentation = await segmentPeople();

+   const foregroundColor = {r: 12, g: 12, b: 12, a: 12};
+   const backgroundColor = {r: 16, g: 16, b: 16, a: 16};

-   const coloredPartImage = await bodySegmentation.toBinaryMask(segmentation);
+   const backgroundDarkeningMask = await bodySegmentation.toBinaryMask(segmentation, foregroundColor, backgroundColor);

-   const opacity = 0.7;
-   const flipHorizontal = false;
-   const maskBlurAmount = 0;
-   await bodySegmentation.drawMask(canvas, video, coloredPartImage, opacity, maskBlurAmount, flipHorizontal);
+   const opacity = 1;
+   const maskBlurAmount = 10;
+   const flipHorizontal = false;
+   await bodySegmentation.drawMask(canvas, video, backgroundDarkeningMask, opacity, maskBlurAmount, flipHorizontal);

+   const mask = backgroundDarkeningMask;
+   const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

+   // マスクを使用して背景ピクセルを透明に設定
+   for (let i = 0; i &lt; imageData.data.length; i += 4) {
+     const maskValue = mask.data[i];
+     if (maskValue &gt; 12) { // 閾値を調整して結果を改善できます
+       imageData.data[i + 3] = 0; // アルファチャンネルを0に設定して透明にする
+     }
+   }

+   // 処理後の画像データをキャンバスに描画
+   ctx.putImageData(imageData, 0, 0);

    // 次のアニメーションフレームで再度処理を実行
    requestAnimationFrame(processFrame);
</code></pre>

背景と前景を `foregroundColor` と `backgroundColor` で色をベタ塗りします。  
このベタ塗りの色で区分けすることで指定の色だけアルファ値を0に指定するという処理を行う準備ができました。

その色分けしたmask情報はImageDataとしてピクセルデータの配列として出力します。  
Webカメラからの映像も同様に `getImageData()` を使いピクセルデータを配列で出力します。  
これらは同じ映像から出力された配列で、ピクセル位置は互いに一致しています。

その後for文ではmask情報のピクセル配列から閾値を参照して背景の色と一致すれば、Webカメラからの映像のピクセル配列を同様に参照してアルファを0にする処理を行っています。

実行すると以下の画像のように前景のみ描画され、背景は透過されています。  
![](images/tensorflow-body-segmentation-02.png)

これでアルファを0にして背景を抜いて前景だけを表示させることができました。

しかし、上の画像ではアルファが0になっているか分かりづらいため、背景のbackgroundをcssでグラデーションしてみると以下の画像のようになります。  
![](images/tensorflow-body-segmentation-03.png)

これでアルファを0にして背景を抜いて前景だけを表示させられたことがわかりやすくなったと思います。

<h2 id="outline_1__4">まとめ</h2>

TensorFlow.jsでGoogleMeetのようなWebカメラの映像から背景を透過する、人物セグメンテーションの技術について紹介でした。

映像の背景透過をリアルタイム処理する技術自体は、ZoomやXSplitなどのネイティブアプリケーションでは珍しくはありませんでしたが、Webフロントから実行できるようになったのは大きな変化だったと思います。  
それを実現したのがMediaPipeによるパイプライン構築でありました。

GoogleMeetの背景ぼかし機能も今回の背景透過機能と同じモデルにある、 `bodySegmentation.drawBokehEffect()` で簡単に実行できました。  
参考: <https://github.com/tensorflow/tfjs-models/tree/master/body-segmentation>

リモート会議などで多用するGoogleMeetの背景壁紙差し替えや背景ぼかし機能なども自身で実装でき、今後の開発などにも活用ができるのはとても有益だと改めて感じました。

今回は人物セグメンテーションでしたが、それ以外にも顔認証など手軽にできるだろうモデルはあるので、ぜひ試してみてください。

最後までお読みいただきありがとうございました。
