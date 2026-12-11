---
title: 【WebXR】WebXR Device APIを使ってMeta Questのブラウザで動く空間を作ってみよう！【PlayCanvas】
published: '2022-04-05'
updated: '2024-11-27'
categories:
- 3dcg
- playcanvas
- xr
summary: はじめに GMOグローバルサイン・ホールディングス所属の羽賀@mxcn3です。「前回の記事」を書いたあとから、フルボディトラッキングでVRのジムに通い続けていました。結果、半年間で8.3kg程体重を落とすことができました。
  業務では、ゲームエンジンP […]
cover: images/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-768x432.png
thumbnail: images/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-375x211.png
legacy_images:
  wp_editor_md_0cc454c2dbeb774946db225e00d277c6.jpg: /wp-content/uploads/2022/04/wp_editor_md_0cc454c2dbeb774946db225e00d277c6.jpg
  wp_editor_md_81ff4c5f983cee471aa35b0d38ff5050.jpg: /wp-content/uploads/2022/04/wp_editor_md_81ff4c5f983cee471aa35b0d38ff5050.jpg
  wp_editor_md_85877fba3c3de12f2554adb75221a106.jpg: /wp-content/uploads/2022/04/wp_editor_md_85877fba3c3de12f2554adb75221a106.jpg
  wp_editor_md_68a34b08ab12d0ed58c4e63f86a2406f.jpg: /wp-content/uploads/2022/04/wp_editor_md_68a34b08ab12d0ed58c4e63f86a2406f.jpg
  wp_editor_md_809cf67e704ae8e1243c2763aa3a4cd3.jpg: /wp-content/uploads/2022/04/wp_editor_md_809cf67e704ae8e1243c2763aa3a4cd3.jpg
  wp_editor_md_0d66621bfcb6752a628473c111c8dff7.jpg: /wp-content/uploads/2022/04/wp_editor_md_0d66621bfcb6752a628473c111c8dff7.jpg
  wp_editor_md_4a126993f5b91689ecec9c07eeb159f0.jpg: /wp-content/uploads/2022/04/wp_editor_md_4a126993f5b91689ecec9c07eeb159f0.jpg
  output5.gif: /wp-content/uploads/2022/04/output5.gif
  wp_editor_md_93ae2b99c884a28b54d886505bd9b548.jpg: /wp-content/uploads/2022/04/wp_editor_md_93ae2b99c884a28b54d886505bd9b548.jpg
  スクリーンショット-2022-02-25-11.07.37-1.png: /wp-content/uploads/2022/04/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-02-25-11.07.37-1.png
  wp_editor_md_91f5090e4d31b459cbf64c9ccea15137.jpg: /wp-content/uploads/2022/04/wp_editor_md_91f5090e4d31b459cbf64c9ccea15137.jpg
  output56.gif: /wp-content/uploads/2022/04/output56.gif
  ab-1024x321.png: /wp-content/uploads/2022/04/ab-1024x321.png
  Group-4.png: /wp-content/uploads/2022/04/Group-4.png
  output-1.gif: /wp-content/uploads/2022/04/output-1.gif
  【サンプル】背景画像が暗い時-768x432.png: /wp-content/uploads/2022/04/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-768x432.png
  【サンプル】背景画像が暗い時-375x211.png: /wp-content/uploads/2022/04/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Meta Questのブラウザで動く空間を作ってみよう！</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> WebXR Device APIについて</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_1"><span class="outline__number">2.1.1</span> WebXR Device APIの各ブラウザの対応状況について</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> PlayCanvasについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> プロジェクトの作成</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> このような手順でシーンを作成します。</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> 1. PlayCanvasエディタから新規作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_3"><span class="outline__number">3.2.3</span> 2. 新規作成されたプロジェクト</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4"><span class="outline__number">3.2.4</span> 3. 起動</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 1. 空のプロジェクトをVRに対応させる</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> PlayCanvasでVRのシーンを作成する手順</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_1"><span class="outline__number">4.1.1</span> 1. カメラを選択</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_2"><span class="outline__number">4.1.2</span> 2. 「ADD COMPONENT」をクリックしコンポーネントを追加</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_3"><span class="outline__number">4.1.3</span> 3. スクリプトを追加</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_4"><span class="outline__number">4.1.4</span> 4. コードエディタを起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_5"><span class="outline__number">4.1.5</span> 5. VRに対応させるコードを追加</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> プロジェクトを確認してみよう</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_1"><span class="outline__number">4.2.1</span> エミュレーター（拡張機能）を利用を利用した確認方法</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_2"><span class="outline__number">4.2.2</span> Android端末での見え方について</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 追加したコードの解説</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_1"><span class="outline__number">5.2.1</span> ① 端末がVRに対応しているかを確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_2"><span class="outline__number">5.2.2</span> ② カメラのstartXrメソッドを実行してVRのシーンに入る</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_3"><span class="outline__number">5.2.3</span> startXrメソッドについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_4"><span class="outline__number">5.2.4</span> type</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_5"><span class="outline__number">5.2.5</span> spaceType</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_6"><span class="outline__number">5.2.6</span> Optionsについて（コールバックの設定）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_7"><span class="outline__number">5.2.7</span> その他、PlayCanvasのスクリプティングについて</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 2. Meta Questのコントローラーに対応させる</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> コントローラーへの対応</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_1"><span class="outline__number">6.1.1</span> 1. コードを書き換える</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_2"><span class="outline__number">6.1.2</span> 2. vr-starter-kit.jsを書き換える</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> 追加したコードの解説</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_1"><span class="outline__number">6.2.1</span> ① コントローラーをVRシーンへ追加</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_1_1"><span class="outline__number">6.2.1.1</span> コントローラーの追加を検知</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_1_2"><span class="outline__number">6.2.1.2</span> コントローラーをVRシーンに配置</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_2"><span class="outline__number">6.2.2</span> ② コントローラーの位置を同期</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_2_1"><span class="outline__number">6.2.2.1</span> 毎フレーム位置を同期</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> 動作の確認（コントローラーへの対応）</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 3. ジョイスティックでの視点移動を追加する</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__7_3_1"><span class="outline__number">7.3.1</span> 1. コードを書き換える</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4"><span class="outline__number">7.4</span> 追加したコードの解説</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_1"><span class="outline__number">7.4.1</span> ① ジョイスティック（コントローラー）の入力について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_2"><span class="outline__number">7.4.2</span> ② 左手の処理（移動）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_3"><span class="outline__number">7.4.3</span> ③ 右手の処理（回転）</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_5"><span class="outline__number">7.5</span> 動作の確認（ジョイスティックへの対応）</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> あとがき</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングス所属の羽賀[@mxcn3](https://twitter.com/mxcn3)です。「[前回の記事](/playcanvas-web-expo/ "前回の記事")」を書いたあとから、フルボディトラッキングでVRのジムに通い続けていました。結果、半年間で8.3kg程体重を落とすことができました。

業務では、ゲームエンジンPlayCanvasのコミュニティマネージャーやテクニカルサポートをさせていただいております。JavaScriptを利用してブラウザ上でVRの体験を１から作成する手順を紹介します。

<h2 id="outline_1__2">Meta Questのブラウザで動く空間を作ってみよう！</h2>

今回は、WebXR Device APIを利用してコントローラーによる視点移動のできる空間を作成します。VRのシーンの描画部分にはWebGLのライブラリ「[PlayCanvas](https://playcanvas.jp/)」を利用します。

<h3 id="outline_1__2_1">WebXR Device APIについて</h3>

[WebXR Device API](https://developer.mozilla.org/ja/docs/Web/API/WebXR_Device_API "WebXR Device API \"WebXR Device API")は対応しているブラウザにて利用する事ができるJavaScript APIです。このAPIを利用することでVRの他にも、ブラウザ上で動作するARやMRのコンテンツを作成する事ができます。

<h4 id="outline_1__2_1_1">WebXR Device APIの各ブラウザの対応状況について</h4>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://caniuse.com/?search=WebXR%20Device%20API">各ブラウザの対応状況</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://developer.oculus.com/documentation/web/browser-release-notes/">Oculus Browser 9.0</a>から、以前までのVRのAPI(WebVR)のAPIが廃止され、WebXR Device APIが利用出来るようになりました。</li>
<li>iPhone(iOS)では、WebXR Device APIの対応について詳細は、<a class="wp-editor-md-post-content-link" href="https://twitter.com/ikkou">@ikkou</a>さんの<a class="wp-editor-md-post-content-link" href="https://zenn.dev/ikkou/articles/6f546b11ced571">iOS 15.4におけるWebXR Device APIの現状確認</a>が参考になります。</li>
</ul>

<h3 id="outline_1__2_2">PlayCanvasについて</h3>

シーンの構築は、[PlayCanvas](http://playcanvas.jp/ "PlayCanvas")を利用します。PlayCanvasは、デスクトップとモバイルブラウザ向けに作られたWebGL/HTML5ゲームエンジンです。豊富な機能を揃えた3Dエンジンとクラウドホスティングされた開発環境およびツールセットを備えています。PlayCanvas社は2017年よりSnap.Incに買収されましたが、現在も開発は継続されています

<h2 id="outline_1__3">プロジェクトの作成</h2>

<h4 id="outline_1__3_2_1">このような手順でシーンを作成します。</h4>

<ol>
<li>空のプロジェクトをVRに対応させる</li>
<li>Meta Questのコントローラーに対応させる</li>
<li>ジョイスティックでの視点移動を追加する</li>
</ol>

プロジェクトの作成はPlayCanvas エディターの開発環境を利用します。ソフトウェアのインストール等は必要ありませんが、[アカウント](https://playcanvas.com/)が必要となります。無料で利用ができますので興味がある方はご登録をお願いいたします。

<h4 id="outline_1__3_2_2">1. PlayCanvasエディタから新規作成</h4>

「[PlayCanvas](https://playcanvas.com/)」を利用してプロジェクトの新規作成をします。プロジェクト名は、お好きなプロジェクト名を入力してください。  
[![](images/wp_editor_md_0cc454c2dbeb774946db225e00d277c6.jpg)](images/wp_editor_md_0cc454c2dbeb774946db225e00d277c6.jpg)

<h4 id="outline_1__3_2_3">2. 新規作成されたプロジェクト</h4>

新規作成されたプロジェクトはエディタ上で確認できます。作成した「Blank Project」では、このような空のシーンが構築されています。こちらのビジュアルエディタで開発を進めていきます。

[![](images/wp_editor_md_81ff4c5f983cee471aa35b0d38ff5050.jpg)](images/wp_editor_md_81ff4c5f983cee471aa35b0d38ff5050.jpg)

<h4 id="outline_1__3_2_4">3. 起動</h4>

[現在のシーン](https://playcanv.as/b/iu4UxaqU?overlay=false "現在のシーン")はこのような状態です。PlayCanvasエディターから開発中のプロジェクトの起動ができます。初期状態で起動した結果がこちらとなります。初期シーンではこのようなキューブが１つ描画されております。

[![](images/wp_editor_md_85877fba3c3de12f2554adb75221a106.jpg)](images/wp_editor_md_85877fba3c3de12f2554adb75221a106.jpg)

<h2 id="outline_1__4">1. 空のプロジェクトをVRに対応させる</h2>

空の状態プロジェクト（シーン）をVRに対応したシーンに変更していきます。

<h3 id="outline_1__4_1">PlayCanvasでVRのシーンを作成する手順</h3>

<ol>
<li>端末がVRに対応しているかを確認</li>
<li>WebXR Device APIのメソッド実行してVRのシーンに入る</li>
</ol>

今回は最低限のシーンの状態でVRに入ることのみを行いますが、通常であればこのタイミングで3Dモデルのインポートやマテリアル・テクスチャの設定などを行いシーンの構築を行います。

<h4 id="outline_1__4_1_1">1. カメラを選択</h4>

PlayCanvasのエディタからCameraを選択します。

[![](images/wp_editor_md_68a34b08ab12d0ed58c4e63f86a2406f.jpg)](images/wp_editor_md_68a34b08ab12d0ed58c4e63f86a2406f.jpg)

<h4 id="outline_1__4_1_2">2. 「ADD COMPONENT」をクリックしコンポーネントを追加</h4>

カメラを選択するとエディタに「ADD COMPONENT」というボタンが表示されます。  
「ADD COMPONENT」をクリックし`SCRIPT`を追加します。

[![](images/wp_editor_md_809cf67e704ae8e1243c2763aa3a4cd3.jpg)](images/wp_editor_md_809cf67e704ae8e1243c2763aa3a4cd3.jpg)

<h4 id="outline_1__4_1_3">3. スクリプトを追加</h4>

次に、エディタからスクリプト作成します。画像の入力欄に`vr-starter-kit`と入力してください。入力後エンターキーを押すことで「vr-starter-kit.js」というファイルが新規作成されます。

[![](images/wp_editor_md_0d66621bfcb6752a628473c111c8dff7.jpg)](images/wp_editor_md_0d66621bfcb6752a628473c111c8dff7.jpg)

<h4 id="outline_1__4_1_4">4. コードエディタを起動</h4>

「vr-starter-kit.js」をエディター上でクリックしエディタを起動してください。

[![](images/wp_editor_md_4a126993f5b91689ecec9c07eeb159f0.jpg)](images/wp_editor_md_4a126993f5b91689ecec9c07eeb159f0.jpg)

PlayCanvasでWebXRに対応させるためコードエディタからこちらのスクリプトを追加します。

<h4 id="outline_1__4_1_5">5. VRに対応させるコードを追加</h4>

下記のコードをPlayCanvasのコードエディタに貼り付け、エディタ上で保存をしてください。

<pre><code class="language-javascript line-numbers">class VRStarterKit extends pc.ScriptType {
  initialize() {
    this.app.isSupported = this.app.xr.supported &amp;&amp; pc.XRTYPE_VR; // ① 起動時XRのサポートをしているか確認
    if (!this.app.isSupported) return;
    this.app.mouse.on(pc.EVENT_MOUSEDOWN, this.enterVr, this); // マウスがクリックされた際にenterVr関数を実行
    if (this.app.touch) {
      this.app.touch.on(pc.EVENT_TOUCHSTART, this.enterVr, this); // タッチ端末にてがタッチされた際にenterVr関数を実行
    }
  }
  async enterVr() {
    // ② カメラコンポーネントのstartXr実行しVRのシーンへ切り替える
    this.entity.camera.startXr(pc.XRTYPE_VR, "local-floor", {
      callback: (error) =&gt; {
        if (error !== null) alert(error);
      },
    });
  }
}

pc.registerScript(VRStarterKit);
</code></pre>

<h3 id="outline_1__4_2">プロジェクトを確認してみよう</h3>

![](images/output5.gif)

[デモURL](https://playcanv.as/b/BGICx8N5/ "デモ")  
実機がお手元にある方は実機でアクセスをしてみてください。  
また、実機がない場合はエミュレーターでも確認できます。

<h4 id="outline_1__4_2_1">エミュレーター（拡張機能）を利用を利用した確認方法</h4>

パソコンのChromeを利用している場合には確認の為に[WebXR API Emulator](https://chrome.google.com/webstore/detail/webxr-api-emulator/mjddjgeghkdijejnciaefnkjmkafnnje)の拡張機能を入れる必要があります。拡張機能を入れた状態で確認をするとこのようにシーンが表示されるかと思います。エミュレーター（Oculus)の視点を移動させることでヘッドマウントディスプレイをかぶった際の動きでどのように動作するか確認できます。

<h4 id="outline_1__4_2_2">Android端末での見え方について</h4>

[![](images/wp_editor_md_93ae2b99c884a28b54d886505bd9b548.jpg)](images/wp_editor_md_93ae2b99c884a28b54d886505bd9b548.jpg)  
Androidで確認をするとこのような形でシーンを閲覧することができます。この状態で、「VRゴーグル」を使用することでVRのシーンを閲覧できます。

<h2 id="outline_1__5">追加したコードの解説</h2>

<h4 id="outline_1__5_2_1">① 端末がVRに対応しているかを確認</h4>

今回のプロジェクトでは、`pc.app.xr.supported`と`pc.XRTYPE_VR`に対応しているかどうかを確認しています。`this.app.isSupported`の場合にその他のVR関係の処理を追加していきます。

<pre><code class="language-javascript line-numbers">this.app.isSupported = this.app.xr.supported &amp;&amp; pc.XRTYPE_VR; // 起動時XRのサポートをしているか確認
    // WebXR(VR)のAPIに対応してる場合
if (this.app.isSupported) {
}
</code></pre>

<h4 id="outline_1__5_2_2">② カメラのstartXrメソッドを実行してVRのシーンに入る</h4>

カメラエンティティ内の`startXr`を利用してVRのシーンに入ります。このメソッドを実行するためには、事前にユーザーから入力が必要です。そのため次にUIを作成して、ユーザーがボタンをクリックしたらメソッドを実行するようにします。

<h4 id="outline_1__5_2_3">startXrメソッドについて</h4>

<pre><code class="language-javascript line-numbers">startXr(type, spaceType, options) {
   this.system.app.xr.start(this, type, spaceType, options);
}
</code></pre>

startXrでは実行するとブラウザの`navigator.xr.requestSession`を実行しており`type` / `spaceType` / `options`の3つの引数を与えることができます。

<table>
<thead>
<tr>
<th>引数</th>
<th>説明</th>
<th>備考</th>
</tr>
</thead>
<tbody>
<tr>
<td>type</td>
<td>実行するXRセッションのタイプを指定します。VRの場合はXRTYPE_VRまたはXRTYPE_INLINEを渡して実行します。</td>
<td>​<a class="wp-editor-md-post-content-link" href="https://developer.mozilla.org/ja/docs/Web/API/WebXR_Device_API/Startup_and_shutdown">WebXR セッションの起動と停止</a>​</td>
</tr>
<tr>
<td>spaceType</td>
<td>着席 / ルームスケールの指定をします。</td>
<td>​<a class="wp-editor-md-post-content-link" href="https://developer.mozilla.org/ja/docs/Web/API/XRSession/requestReferenceSpace">XRReferenceSpaceType</a> / <a class="wp-editor-md-post-content-link" href="https://developer.playcanvas.com/ja/user-manual/xr/types-of-xr/">Types of XR experiences</a>​</td>
</tr>
<tr>
<td>options</td>
<td>オプション(コールバック等を設定できます)</td>
<td>​<a class="wp-editor-md-post-content-link" href="https://github.com/playcanvas/engine/blob/d5bef0eed6b3d1f1c8970b6d33e089139d39773e/src/xr/xr-manager.js">xr-manager.js</a></td>
</tr>
</tbody>
</table>

<h4 id="outline_1__5_2_4">type</h4>

実行するXRセッションのタイプを指定します。VRの場合はXRTYPE\_VRまたはXRTYPE\_INLINEを渡して実行します。

<h4 id="outline_1__5_2_5">spaceType</h4>

この引数で渡す値によってVRの体験を変えることができます。今回のプロジェクトでは着席時の利用を想定している`local-floor`を設定しています。

<h4 id="outline_1__5_2_6">Optionsについて（コールバックの設定）</h4>

<pre><code class="language-javascript line-numbers">// vr-starter-kit.js
 {
    callback: (error) =&gt; {
      if (error !== null) alert(error);
    },
  }
</code></pre>

XRのシーンに入るタイミングでオプションで設定しているcallback を呼ばれます。エラーが発生している場合にはerrorの値にnull以外が渡されます。

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-02-25-11.07.37-1.png)

今回はそのタイミングでエラーがある場合にはアラートを出しています。

<h4 id="outline_1__5_2_7">その他、PlayCanvasのスクリプティングについて</h4>

JavaScriptで記述することができます。詳しくは[スクリプトの構造](https://developer.playcanvas.com/ja/user-manual/scripting/anatomy/)をご覧ください。

<h2 id="outline_1__6">2. Meta Questのコントローラーに対応させる</h2>

<h3 id="outline_1__6_1">コントローラーへの対応</h3>

コントローラーを持たないWebXRの端末への対応はできました。Meta Questのコントローラーのへの対応をします。`vr-starter-kit.js`のコードを書き換えて実装します。

<h4 id="outline_1__6_1_1">1. コードを書き換える</h4>

先程と同様にコードエディタを起動して`vr-starter-kit.js`のコードを書き換えます。  
[![](images/wp_editor_md_91f5090e4d31b459cbf64c9ccea15137.jpg)](images/wp_editor_md_91f5090e4d31b459cbf64c9ccea15137.jpg)

<h4 id="outline_1__6_1_2">2. vr-starter-kit.jsを書き換える</h4>

<pre><code class="language-javascript line-numbers">class VRStarterKit extends pc.ScriptType {
  initialize() {
    this.app.isSupported = this.app.xr.supported &amp;&amp; pc.XRTYPE_VR;
    if (!this.app.isSupported) return;
    this.app.mouse.on(pc.EVENT_MOUSEDOWN, this.enterVr, this); 
    if (this.app.touch) {
      this.app.touch.on(pc.EVENT_TOUCHSTART, this.enterVr, this);
    }
    this.player = new pc.Entity("player");
    this.entity.parent.addChild(this.player);

    this.controllers = []; 
    this.app.xr.input.on("add", this.createController, this);
  }

  async enterVr() {
    this.entity.reparent(this.player);
    this.entity.camera.startXr(pc.XRTYPE_VR, "local-floor", {
      callback: (error) =&gt; {
        if (error !== null) alert(error);
      },
    });
  }

  // ① コントローラーをVRシーンに追加
  createController(inputSource) {
    // コントローラー用のエンティティを作成
    const controller = new pc.Entity();
    controller.addComponent("render", { type: "sphere" });
    controller.setLocalScale(0.25, 0.25, 0.25);
    controller.setPosition(0, 0, 0);
    this.player.addChild(controller);

    // コントローラーの情報を登録
    controller.inputSource = inputSource;
    this.controllers.push(controller);

    // コントローラー削除の処理
    inputSource.on("remove", () =&gt; {
      // コントローラー削除された際の処理を追加
      this.controllers.splice(this.controllers.indexOf(controller), 1);
      controller.destroy();
    });
  }

  // ② コントローラーの位置を同期
  update() {
    for (let i = 0; i &lt; this.controllers.length; i++) {
      const inputSource = this.controllers[i].inputSource;
      if (inputSource.grip) {
        this.controllers[i].setLocalPosition(inputSource.getLocalPosition()); // コントローラーの位置を合わせる
      }
    }
  }
}

pc.registerScript(VRStarterKit);

</code></pre>

<h3 id="outline_1__6_2">追加したコードの解説</h3>

<ol>
<li>コントローラーをVRシーンに追加</li>
<li>コントローラーの位置を同期</li>
</ol>

こちらの２つの処理を追加しました。

<h4 id="outline_1__6_2_1">① コントローラーをVRシーンへ追加</h4>

コントローラーが追加された場合にVRシーンに配置する処理を追加しています。コントローラーの存在しないAndroid端末などではコントローラーは追加されません。

<h5 id="outline_1__6_2_1_1">コントローラーの追加を検知</h5>

<pre><code class="language-javascript line-numbers">this.app.xr.input.on("add", this.createController, this);
</code></pre>

<h5 id="outline_1__6_2_1_2">コントローラーをVRシーンに配置</h5>

<pre><code class="language-javascript line-numbers">const controller = new pc.Entity();
controller.addComponent("render", { type: "sphere" });
controller.setLocalScale(0.25, 0.25, 0.25);
controller.setPosition(0, 0, 0);
this.player.addChild(controller);
</code></pre>

プリミティブな形状の球体(`shpere`)を追加し、コントローラーと１対１で対応させます。

<h4 id="outline_1__6_2_2">② コントローラーの位置を同期</h4>

<h5 id="outline_1__6_2_2_1">毎フレーム位置を同期</h5>

<pre><code class="language-javascript line-numbers"> this.controllers[i].setLocalPosition(inputSource.getLocalPosition()); // コントローラーの位置を合わせる
</code></pre>

PlayCanvasのスクリプトでは`update`内に記述することで毎フレーム呼び出すことができます。このタイミングで接続されているコントローラーを位置を同期します。

<h3 id="outline_1__6_3">動作の確認（コントローラーへの対応）</h3>

![](images/output56.gif)

[デモURL](https://playcanv.as/b/4TUSBTv4/ "デモURL")

この状態で動作を確認してみます。エミュレーターでもコントローラーがありますので、そちらを利用してみると、VRのシーン上でコントローラーが同期されていることがわかります。

<h2 id="outline_1__7">3. ジョイスティックでの視点移動を追加する</h2>

最後に、コントロールのジョイスティックを使った視点移動を実装します。  
この章を実装することでヘッドマウントディスプレイを被りながら両手にコントローラーを持った状態でシーンに入ることで自由にVRシーンを内を移動できるようになります。

<h4 id="outline_1__7_3_1">1. コードを書き換える</h4>

![](images/ab-1024x321.png)

`vr-starter-kit.js`内のコードを`update`を一部コードに書き換えます。

<pre><code class="language-javascript line-numbers">update() {
  for (let i = 0; i &lt; this.controllers.length; i++) {
    const inputSource = this.controllers[i].inputSource;
    if (inputSource.grip) {
      this.controllers[i].setLocalPosition(inputSource.getLocalPosition()); // コントローラーの位置を合わせる
      // ①追加部分 ここから
      if (inputSource.handedness === pc.XRHAND_LEFT) {
        this.player.translateLocal(0, 0, inputSource.gamepad.axes[3] * 0.1);
      } else if (inputSource.handedness === pc.XRHAND_RIGHT) {
        this.player.rotateLocal(0, -inputSource.gamepad.axes[2] * 0.75, 0);
        // 追加部分 ここまで
      }
    }
  }
}

</code></pre>

<h3 id="outline_1__7_4">追加したコードの解説</h3>

<ol>
<li>ジョイスティック（コントローラー）の入力について</li>
<li>左のジョイスティックで移動</li>
<li>右のジョイスティック操作で回転</li>
</ol>

<h4 id="outline_1__7_4_1">① ジョイスティック（コントローラー）の入力について</h4>

左右のコントローラーの判定は`inputSource.handedness`のプロパティから確認できます。

ジョイスティックの値は`inputSource.gamepad.axes`としてアクセスできます。押し込んだ強さによって`-1 ~ 1`の値が取得できます。

![](images/Group-4.png)

ブラウザ上でコントローラー挙動が確認出来る便利なサイト[WebXR Input Profile Viewer](https://immersive-web.github.io/webxr-input-profiles/packages/viewer/dist/index.html "WebXR Input Profile Viewer")もありますのでMeta Quest以外に対応する場合にはこちらを確認してください。

<h4 id="outline_1__7_4_2">② 左手の処理（移動）</h4>

左手の処理は移動となります。左のジョイスティックが前に押された場合に、PlayCanvasのエンティティのメソッド([translateLocal](https://developer.playcanvas.com/api/pc.Entity.html#translateLocal "translateLocal"))を利用して前後に移動するようにしています。

<pre><code class="language-javascript line-numbers">this.player.translateLocal(0, 0, inputSource.gamepad.axes[3] * 0.1);
</code></pre>

<h4 id="outline_1__7_4_3">③ 右手の処理（回転）</h4>

右手の処理は回転となります。([rotatelocal](https://developer.playcanvas.com/api/pc.Entity.html#rotateLocal "rotatelocal"))を実行してキャラクターの視点を変えます。

<pre><code class="language-javascript line-numbers"> this.player.rotateLocal(0, -inputSource.gamepad.axes[2] * 0.75, 0);
</code></pre>

<h3 id="outline_1__7_5">動作の確認（ジョイスティックへの対応）</h3>

![](images/output-1.gif)

<p><a class="wp-editor-md-post-content-link" href='https://playcanv.as/p/v51MjQwp/?overlay=false,"デモURL"'>デモURL</a></p>

これでMeta Questで動く下VRのシーンを作成する事ができました。このような流れでWebXR Device APIとWebGLのライブラリと組み合わせることでVRのシーンを作ることができました。

作成したプロジェクトはAndroid、Oculus Browser、PC + ヘッドマウントディスプレイ（Steam VR）で遊ぶことができます。

<h2 id="outline_1__8">あとがき</h2>

今回はWebXRのプロジェクトを作成してみました。PlayCanvasなどWebGLのライブラリでは3Dモデルのインポート機能などもありますので、こちらを拡張をしていただくことで自分の好きなVRのシーンが構築できるかと思います。

なにかありましたら[@mxcn3](https://twitter.com/mxcn3 "@mxcn3")へお願いします。
