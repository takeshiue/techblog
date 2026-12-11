---
title: 【WebXR】Meta Questのカメラ映像をブラウザで利用する
published: '2025-07-30'
updated: '2026-07-10'
categories:
- xr
summary: はじめに GMOグローバルサイン・ホールディングス CTO室 所属のはが（@mxcn3）です。 以前の記事では、「Meta Questでのボディトラッキングについて」を紹介しました。 今回は、Meta Quest
  の v77 アップデートで WebX […]
cover: images/a-768x432.jpg
thumbnail: images/a-375x211.jpg
legacy_images:
  Group-633034.png: /wp-content/uploads/2025/07/Group-633034.png
  a-768x432.jpg: /wp-content/uploads/2025/07/a-768x432.jpg
  a-375x211.jpg: /wp-content/uploads/2025/07/a-375x211.jpg
---

<figure class="wp-block-audio"></figure>

<p class="wp-block-paragraph"></p>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> パススルーカメラ APIについて</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> v76とv77以降の違い</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 検証環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 実装手順とデモ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> デバイスに接続されているカメラ情報の取得</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_1"><span class="outline__number">4.1.1</span> 1. フロントカメラ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_2"><span class="outline__number">4.1.2</span> 2. バックカメラ（左・右）</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> カメラ映像の取得</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> デモ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 参考リンク</a></li></ul>
</div>

<h3 id="outline_1__1">はじめに</h3>

GMOグローバルサイン・ホールディングス CTO室 所属のはが（[@mxcn3](https://x.com/mxcn3 "null")）です。

以前の記事では、「[Meta Questでのボディトラッキングについて](/webxr-body-tracking/)」を紹介しました。

今回は、Meta Quest の v77 アップデートで WebXR に追加された パススルーカメラ API を実際に試した内容を紹介します。

<h3 id="outline_1__2">パススルーカメラ APIについて</h3>

Meta Quest v77で提供開始されたパススルーカメラ APIは、WebXRアプリケーションがブラウザからカメラにアクセスするための機能です。デバイスのカメラ映像をWebブラウザからリアルタイムで取得し利用できます。

<h4 id="outline_1__2_1">v76とv77以降の違い</h4>

<table>
<thead>
<tr>
<th>項目</th>
<th>v76まで</th>
<th>v77以降</th>
</tr>
</thead>
<tbody>
<tr>
<td>パススルーカメラ API</td>
<td>ネイティブアプリのみ利用可能</td>
<td><strong>ブラウザから<code>getUserMedia()</code> で直接取得可能</strong></td>
</tr>
</tbody>
</table>

Meta Questでは、v76まではネイティブアプリのみが対応していましたが、アップデートによりウェブページからもパススルーカメラ映像を利用できるようになりました。これにより、ビデオ通話などカメラを使用するウェブアプリケーションもヘッドマウントディスプレイから利用できます。

<h3 id="outline_1__3">検証環境</h3>

今回の検証で使用した環境は以下の通りです。

<table>
<thead>
<tr>
<th>項目</th>
<th>内容</th>
</tr>
</thead>
<tbody>
<tr>
<td>デバイス</td>
<td>Meta Quest 3（v78）</td>
</tr>
<tr>
<td>ブラウザ</td>
<td>Quest Browser 39.0</td>
</tr>
</tbody>
</table>

<h3 id="outline_1__4">実装手順とデモ</h3>

まずは、今回作成した[デモページ](https://yushimatenjin.github.io/web-camera-browser-viewer/ "null")をご覧ください。

<div class="wp-video" style="width: 1140px;"></div>

Meta Quest 3でのデモ動作風景

Webページを開くと、最初に「**没入体験でアバターの写真や動画を撮影することを許可しますか？**」というダイアログが表示されますので、**許可してください**。

Meta Quest 3でアクセスすると、デバイスに搭載されている3つのカメラを切り替えて表示できることが確認できます。

<h4 id="outline_1__4_1">デバイスに接続されているカメラ情報の取得</h4>

デモでは、まずカメラの一覧をウェブページ上に表示し、ユーザーが選択したカメラに切り替えて映像を取得しています。これらの実装は、JavaScriptで`enumerateDevices()`メソッドを実行することで、デバイスの一覧を取得しカメラのみを抽出しています。

<pre><code class="language-javascript line-numbers">// デバイスの一覧を取得
const devices = await navigator.mediaDevices.enumerateDevices();
// カメラのみ抽出
const cameras = devices.filter(device =&gt; device.kind === 'videoinput');
</code></pre>

このメソッドは、モバイルやデスクトップ環境でも同様に利用できます。

Meta Quest 3で実行した場合、以下の3つのカメラデバイスが取得できます。

<h5 id="outline_1__4_1_1">1. フロントカメラ</h5>

ユーザーのアバター用映像を取得できます。ビデオ会議などでも利用できます。

<h5 id="outline_1__4_1_2">2. バックカメラ（左・右）</h5>

バックカメラは左と右のそれぞれを取得できます。これらは実際のカラーパススルー映像を取得できます。

<h4 id="outline_1__4_2">カメラ映像の取得</h4>

![](images/Group-633034.png)

enumerateDevicesの実行結果

カメラの映像を取得するには、`enumerateDevices`の結果で取得したデバイスIDを使って`getUserMedia()`を呼び出し、特定のカメラを起動します。

<pre><code class="language-javascript line-numbers">const stream = await navigator.mediaDevices.getUserMedia({
  video: { deviceId }, // デバイスIDを指定
  audio: false
});
</code></pre>

この`getUserMedia()`の結果を`<video>要素`やWebGLで利用することで、カメラ映像をリアルタイムで利用できます。

<h3 id="outline_1__5">デモ</h3>

この方法で、Meta Quest単体およびMeta Quest Browser上で、アバターの動きと左右のカメラのパススルー映像を確認できました。

応用例として、パススルー映像をマルチモーダルLLM（今回はGemini Flash 2.5）へ送信し、ユーザーの目の前にある物体を説明するデモを作成しました。

<div class="wp-video" style="width: 1140px;"></div>

パススルー映像とマルチモーダルLLMを組み合わせたデモ

パススルーカメラ APIの登場により、ブラウザからパススルー映像を直接扱えるようになりました。パススルー映像はヘッドマウントディスプレイと相性が良く、ブラウザから手軽にアクセスできるようになったため、今後の応用が期待できます。

この記事で紹介した内容や実装について、ご質問や不明点がありましたら、お気軽にX: [@mxcn3](https://x.com/mxcn3 "null")までご連絡ください。

<h3 id="outline_1__6">参考リンク</h3>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://developers.meta.com/horizon/blog/new-era-mixed-reality-passthrough-camera-api-machine-learning-computer-vision/">パススルーカメラ API Meta 公式ブログ</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/yushimatenjin/web-camera-browser-viewer">デモプロジェクト</a></li>
</ul>
