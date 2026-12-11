---
title: Meta Questブラウザに新しく追加されたブラウザだけでボディトラッキングができるAPIについて
published: '2024-04-19'
updated: '2024-11-30'
categories:
- 3dcg
- playcanvas
summary: はじめに こんにちは。GMOグローバルサイン・ホールディングス所属のはが(@mxcn3)です。 2024年に入って初めてのこのテックブログの投稿となりますが、過去にどんな記事を書いていたのかを見ていたところ、約2年前、このテックブログに「社内イベント
  […]
cover: images/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-2-768x432.png
thumbnail: images/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-2-375x211.png
legacy_images:
  release-notes.png: /wp-content/uploads/2024/03/release-notes.png
  meta-quest-browser.png: /wp-content/uploads/2024/03/meta-quest-browser.png
  quest-02.png: /wp-content/uploads/2024/03/quest-02.png
  quest-03.png: /wp-content/uploads/2024/03/quest-03.png
  body-tracking3.gif: /wp-content/uploads/2024/03/body-tracking3.gif
  demo-2.jpeg: /wp-content/uploads/2024/03/demo-2.jpeg
  demo-5.png: /wp-content/uploads/2024/03/demo-5.png
  demo-6.jpeg: /wp-content/uploads/2024/03/demo-6.jpeg
  demo-4.jpeg: /wp-content/uploads/2024/03/demo-4.jpeg
  【サンプル】背景画像が暗い時-2-768x432.png: /wp-content/uploads/2024/04/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-2-768x432.png
  【サンプル】背景画像が暗い時-2-375x211.png: /wp-content/uploads/2024/04/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-2-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> この記事について</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Meta Questでボディトラッキングを使う方法</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 1. 実行環境の準備</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 2. デモページにアクセス</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 3. XRセッションの許可と開始</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 4. 開始されたXRセッション</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 実装について</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> PlayCanvasを使ったWebXRの実装</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 1. HTML / JavaScript の作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 2. WebXR対応</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> AR / VRそれぞれ対応について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> 3. ボディトラッキングに対応</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_6"><span class="outline__number">3.6</span> 取得できる体の部位について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_7"><span class="outline__number">3.7</span> WebXRセッションでのデバッグについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。GMOグローバルサイン・ホールディングス所属のはが([@mxcn3](https://twitter.com/mxcn3))です。

2024年に入って初めてのこのテックブログの投稿となりますが、過去にどんな記事を書いていたのかを見ていたところ、約2年前、このテックブログに「[社内イベント用にウェブ展示会場を作ってみた](/playcanvas-web-expo/)」という記事を寄稿しました。

その中で**ボディトラッキング**用の機材の購入に言及していました。現在はいくつかのVRプラットフォームで楽しんでいます。私自身、VRで遊んでいるときに周りのVRユーザーの話を聞くと、多くが「Vive Tracker」「Haritora」「Uni-motion」などの機器を使ってフルボディトラッキングを実現しているようです。

<h3 id="outline_1__1_1">この記事について</h3>

約1週間ほど前、「Meta Quest Browser 32.0」のリリースノートが公開されました。このリリースノートを見ると、「**WebXR: ボディトラッキングの実験的サポート**」という新機能が追加されていることがわかります。

![](images/release-notes.png)

[Meta Quest Browser 32.0 リリースノート](https://www.meta.com/help/quest/articles/oculus-browser-release-notes/)

今回の記事は、ボディトラッキングに関連する内容で、「Meta Quest単体」と「Meta Quest Browser」を使ってボディトラッキングのAPIを利用した記事になります。

<h2 id="outline_1__2">Meta Questでボディトラッキングを使う方法</h2>

<ol>
<li>実行環境の準備</li>
<li>デモページにアクセス</li>
<li>XRセッションの許可と開始</li>
<li>開始されたXRセッション</li>
</ol>

<h3 id="outline_1__2_1">1. 実行環境の準備</h3>

Meta Questを使用している場合、特別なアプリケーションのインストールは必要ありません。標準でインストールされている「Meta Quest Browser」を利用します。このブラウザは、「WebXR Device API」に対応しており、ARおよびVRの体験を作成することが可能です。

![](images/meta-quest-browser.png)

<h3 id="outline_1__2_2">2. デモページにアクセス</h3>

<p>こちらの<strong><a class="wp-editor-md-post-content-link" href="https://gmocloud-adp.github.io/webxr-bt/">デモページ</a></strong>のURLをブラウザから開きます。</p>

![](images/quest-02.png)

<h3 id="outline_1__2_3">3. XRセッションの許可と開始</h3>

Meta Quest BrowserでWebページにアクセスをして「Enter XR」をクリックをすると、「没入タイプのエクスペリエンスを開始」をするための権限の選択がでてきます。

![](images/quest-03.png)

許可をすることで、XRのセッションを開始をすることができます。

<h3 id="outline_1__2_4">4. 開始されたXRセッション</h3>

**実際のMeta Quest 3**の動作はこちらとなります。

![](images/body-tracking3.gif)

軽くジャンプをしたり、椅子に座ったりする動作を行ってみましたが、ある程度の精度で自分の動きをトラッキングできているように見えます。

<h2 id="outline_1__3">実装について</h2>

WebXRの体験を作るために、ウェブサイトには、「JavaScript」・「WebGL」・「WebXR Device API」を組み合わせて実装をする必要があります。これらを組み合わせて開発するのに適しているJavaScriptライブラリとしては、「Three.js」「Babylon.js」「A-Frame」「PlayCanvas」などの選択肢がありますが、デモコードでは、PlayCanvasを採用しました。

<h3 id="outline_1__3_1">PlayCanvasを使ったWebXRの実装</h3>

このデモのコードは、「[Glitch](https://glitch.com/edit/#!/webxr-bt)」で公開しています。ページはHTML、JavaScript、CSSを使用して作成された静的なWebページです。

PlayCanvasでWebXRを実装する方法については、「[PlayCanvasでのWebXRの使用方法](https://developer.playcanvas.com/ja/user-manual/xr/using-webxr/)」というマニュアルがありますので、これを参考に実装を進めていきます。

<ol>
<li>HTML / JavaScript の作成</li>
<li>WebXR対応</li>
<li>ボディトラッキングに対応</li>
</ol>

<h3 id="outline_1__3_2">1. HTML / JavaScript の作成</h3>

以下は、デモの一部を実装するための手順です。

まず、Canvasを使用してWebページを作成します。（CSSの設定等一部省略しています。詳細は[コード](https://glitch.com/edit/#!/webxr-bt)を参照してください。）

<pre data-language="HTML"><code class="language-markup line-numbers">&lt;html&gt;
&lt;head&gt;
    &lt;title&gt;WebXRによるボディトラッキングの実装&lt;/title&gt;
    &lt;!-- PlayCanvasライブラリの読み込み --&gt;
    &lt;script src="https://code.playcanvas.com/playcanvas-stable.min.js"&gt;&lt;/script&gt;
    &lt;script type="module" src="script.js"&gt;&lt;/script&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;!-- Canvas要素 --&gt;
    &lt;canvas id="application-canvas"&gt;&lt;/canvas&gt;
    &lt;!-- XRセッションを開始するボタン --&gt;
    &lt;button id="startXr"&gt;Enter XR&lt;/button&gt;
&lt;/body&gt;
&lt;/html&gt;
</code></pre>

次に、WebXRを実行するためのPlayCanvasのJavaScriptの実装です。

<pre><code class="language-javascript line-numbers">// Canvas要素を取得
const canvas = document.getElementById("application-canvas");

// PlayCanvasアプリケーションの初期化
const app = new pc.Application(canvas, {
  mouse: new pc.Mouse(canvas),
  touch: new pc.TouchDevice(canvas),
  keyboard: new pc.Keyboard(window),
});

// ライトの設定
const light = new pc.Entity("light");
light.addComponent("light");
app.root.addChild(light);
light.setEulerAngles(45, 0, 0);

// カメラの設定
const camera = new pc.Entity("camera");
camera.addComponent("camera", {});
camera.setPosition(0, 0, 3);
app.root.addChild(camera);

// アプリケーションの起動
app.start();

// XRセッションの開始
const startXr = () =&gt; {
  if (app.xr.isAvailable(pc.XRTYPE_AR)) {
    camera.camera.enabled = true;
    camera.camera.clearColor = new pc.Color(0, 0, 0, 0);
    app.xr.start(camera.camera, pc.XRTYPE_AR, pc.XRSPACE_LOCALFLOOR, {
      anchors: true,
      meshDetection: true,
      planeDetection: true,
      optionalFeatures: ["body-tracking"],
    });
  } else if (app.xr.isAvailable(pc.XRTYPE_VR)) {
    app.xr.start(camera.camera, pc.XRTYPE_VR, pc.XRSPACE_LOCALFLOOR, {
      optionalFeatures: ["body-tracking"],
    });
  }
};

// XRセッション開始ボタンのイベントリスナー設定
document.getElementById("startXr").addEventListener("click", startXr);
</code></pre>

PlayCanvasの初期化手順については、[PlayCanvasリポジトリ](https://github.com/playcanvas/engine/blob/main/README-ja.md#%E4%BD%BF%E7%94%A8%E6%96%B9%E6%B3%95)を参考にして実装をしています。

<h3 id="outline_1__3_3">2. WebXR対応</h3>

<pre><code class="language-javascript line-numbers">// XRセッションを開始する
app.xr.start(camera.camera, pc.XRTYPE_AR, pc.XRSPACE_LOCALFLOOR, {
      anchors: true,
      meshDetection: true,
      planeDetection: true,
      optionalFeatures: ["body-tracking"],
});
</code></pre>

XRセッションを開始するには、`app.xr.start`を実行します。第一引数には「カメラ」を、第二引数にはセッションのタイプ（ARまたはVR）を、第三引数には体験の種類（視点）の設定を行います。

第四引数では、使用するAPIを設定することで、WebXR Device APIの各機能が有効になります。今回の例では、`anchors`、`meshDetection`、`planeDetection`の機能を要求しています。

また、今回使用するボディトラッキングについて、PlayCanvasはまだ対応していませんが、新しいAPIを使用する方法も提供されており、`optionalFeatures`に配列として使用する機能を含めることで、PlayCanvasでは未実装のAPIを使用することができます。

現在、PlayCanvasが対応している機能については「[Capabilities](https://developer.playcanvas.com/ja/user-manual/xr/capabilities/)」を参照してください。

<h3 id="outline_1__3_4">AR / VRそれぞれ対応について</h3>

Meta Quest 3や他のWebXR対応デバイスを使用している場合でアクセスをしたときに、ARとVRのどちらにも対応していないデバイスがあります。このようなデバイスでアクセスされたことを考慮する場合には、このように設定することでARを優先して実行し、VRのみに対応している場合はVRで実行するように設定できます。

<pre><code class="language-javascript line-numbers">const startXr = () =&gt; {
  // ARが利用可能かどうかを確認
  if (app.xr.isAvailable(pc.XRTYPE_AR)) {
    // カメラを有効にし、カメラのクリアカラーを透明に設定します。
    camera.camera.enabled = true;
    camera.camera.clearColor = new pc.Color(0, 0, 0, 0);
    // WebXRのARセッションを開始します。
    app.xr.start(camera.camera, pc.XRTYPE_AR, pc.XRSPACE_LOCALFLOOR, {
      anchors: true, // アンカーの使用を有効にします。
      meshDetection: true, // メッシュ検出を有効にします。
      planeDetection: true, // 平面検出を有効にします。
      optionalFeatures: ["body-tracking"], // 追加機能としてボディトラッキングを指定します。
    });
  } else if (app.xr.isAvailable(pc.XRTYPE_VR)) { // VRが利用可能かどうかを確認
    // WebXRのVRセッションを開始します。
    app.xr.start(camera.camera, pc.XRTYPE_VR, pc.XRSPACE_LOCALFLOOR, {
      optionalFeatures: ["body-tracking"], // 追加機能としてボディトラッキングを指定します。
    });
  }
};
</code></pre>

この設定を行うことで、PlayCanvasを使用してWebXRセッションを開始するプログラムを作成できました。この状態でWebページにアクセスし、「ボタン」を押すと、WebXRセッションを開始することができます。許可後、パススルー表示を体験できます。

![](images/demo-2.jpeg)

こちらを許可すると、パススルー表示が可能なWebページを体験できます。

<h3 id="outline_1__3_5">3. ボディトラッキングに対応</h3>

PlayCanvasの初期化コードの下に、ボディトラッキング機能を実装するためのスクリプトを追加します。全身のジョイント位置と角度を取得できるBody TrackingのAPIを使用し、PlayCanvas上でこれらをシンプルな形状（Cone）にマッピングすることで、体の位置をリアルタイムで可視化します。

<pre><code class="language-javascript line-numbers">// Body Tracking機能を実装するためのスクリプトを定義します。
const ModuleBodyTracking = pc.createScript("moduleBodyTracking");

// 初期化関数です。ボディトラッキングに必要な設定を行います。
ModuleBodyTracking.prototype.initialize = function () {
  this.jointEntities = {}; // 各ジョイントを表すエンティティのマップです。

  // 自分自身を表すエンティティを作成し、初期位置と向きを設定します。
  this.selfEntity = new pc.Entity("selfEntity");
  this.selfEntity.setLocalPosition(0, 0, -1);
  this.selfEntity.setLocalEulerAngles(0, 180, 0);
  app.root.addChild(this.selfEntity); // シーンのルートに追加します。

  // WebXRのフレーム更新時に呼び出される関数を登録します。
  app.xr.on("update", this.xrUpdate, this);
};

// WebXRのフレーム更新時に実行される関数です。
ModuleBodyTracking.prototype.xrUpdate = function (frame) {
  if (frame.body) { // ボディトラッキングのデータがある場合
    const body = frame.body;
    body.forEach((xrBodySpace, idx) =&gt; {
      const jointName = xrBodySpace.jointName; // ジョイントの名前
      if (!this.jointEntities[jointName]) { // ジョイントのエンティティが未作成の場合
        const jointEntity = new pc.Entity(jointName); // ジョイントエンティティを作成
        jointEntity.addComponent("render", { type: "cone" }); // レンダリングコンポーネントを追加
        // ジョイントのサイズを設定（手のジョイントは小さく、それ以外はやや大きくします）
        const scale = new pc.Vec3(jointName.includes("hand") ? 0.01 : 0.02, jointName.includes("hand") ? 0.01 : 0.02, jointName.includes("hand") ? 0.01 : 0.02);
        jointEntity.setLocalScale(scale);
        this.selfEntity.addChild(jointEntity); // 自身のエンティティにジョイントエンティティを追加
        this.jointEntities[jointName] = jointEntity; // マップにジョイントエンティティを登録
      }

      // ジョイントのポーズ（位置と回転）を取得し、エンティティに反映します。
      const pose = frame.getPose(xrBodySpace, app.xr._referenceSpace);
      if (pose) { // ポーズが取得できた場合
        const position = new pc.Vec3(pose.transform.position.x, pose.transform.position.y, pose.transform.position.z);
        const rotation = new pc.Quat(pose.transform.orientation.x, pose.transform.orientation.y, pose.transform.orientation.z, pose.transform.orientation.w);
        this.jointEntities[jointName].setLocalPosition(position);
        this.jointEntities[jointName].setLocalRotation(rotation);
      }
    });
  }
};

// スクリプトコンポーネントをルートに追加し、ボディトラッキングモジュールを作成します。
app.root.addComponent("script");
app.root.script.create("moduleBodyTracking");
</code></pre>

<h3 id="outline_1__3_6">取得できる体の部位について</h3>

![](images/demo-5.png)

全身の各部位の位置と角度を取得できます。全体で84箇所のデータを取得できました。これらのデータをPlayCanvasのプログラムでシンプルな球体（Sphere）にマッピングし、可視化することができます。

![](images/demo-6.jpeg)

この状態で表示をするとこのようなデモのような形で表示をすることができます。PlayCanvas上のプリミティブな形状の位置に反映させることで、体の動きに合わせたアバターを表示できます。

<h3 id="outline_1__3_7">WebXRセッションでのデバッグについて</h3>

![](images/demo-4.jpeg)

Meta QuestなどのブラウザでWebXRのセッション中にJavaScriptのコンソールを確認する際のコンソールの情報を確認するために、「[vConsole](https://github.com/Tencent/vConsole)」といったライブラリを利用してコンソールに表示しています。

<h2 id="outline_1__4">まとめ</h2>

PlayCanvasとWebXR Body Tracking APIを組み合わせることで、ボディトラッキングを利用したWebXRアプリケーションの開発を比較的簡単に行うことができました。

本記事では基本的な実装方法を紹介しましたが、さらに洗練されたアバター表示やボディトラッキングを用いたインタラクションなど、多様な応用が考えられます。

質問や不明点がありましたら、Twitterの[@mxcn3](https://twitter.com/mxcn3)までお問い合わせください。
