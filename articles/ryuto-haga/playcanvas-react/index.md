---
title: ReactでPlayCanvasが使えるライブラリが公開されたので早速使ってみました！
published: '2024-11-28'
updated: '2024-11-28'
categories:
- 3dcg
- frontend
- playcanvas
summary: こんにちは。GMOグローバルサイン・ホールディングス CTO室 所属のはが（@mxcn3）です。 前回の記事では、「Meta Questでのボディトラッキングについて」を紹介をさせて頂きました。 今回は、PlayCanvasのリポジトリに公開された@
  […]
cover: images/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-1-768x432.png
thumbnail: images/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-1-375x211.png
legacy_images:
  logo.png: /wp-content/uploads/2024/11/logo.png
  editor.png: /wp-content/uploads/2024/11/editor.png
  playcanvas-react.png: /wp-content/uploads/2024/11/playcanvas-react.png
  glb-animation.webp: /wp-content/uploads/2024/11/glb-animation.webp
  splat-animation.webp: /wp-content/uploads/2024/11/splat-animation.webp
  glb-viewer.webp: /wp-content/uploads/2024/11/glb-viewer.webp
  splat-viewer.png: /wp-content/uploads/2024/11/splat-viewer.png
  editor-compatible-1024x371.png: /wp-content/uploads/2024/11/editor-compatible-1024x371.png
  【サンプル】背景画像が暗い時-1-768x432.png: /wp-content/uploads/2024/11/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-1-768x432.png
  【サンプル】背景画像が暗い時-1-375x211.png: /wp-content/uploads/2024/11/%E3%80%90%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%80%91%E8%83%8C%E6%99%AF%E7%94%BB%E5%83%8F%E3%81%8C%E6%9A%97%E3%81%84%E6%99%82-1-375x211.png
---

こんにちは。GMOグローバルサイン・ホールディングス CTO室 所属のはが（[**@mxcn3**](https://twitter.com/mxcn3)）です。

前回の記事では、「[**Meta Questでのボディトラッキングについて**](/webxr-body-tracking/ "Meta Quest Browserの新機能であるボディトラッキングAPIについて")」を紹介をさせて頂きました。

<p>今回は、PlayCanvasのリポジトリに公開された<strong>@playcanvas/react</strong>というライブラリについて、その特徴と使い方を解説します。</p>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> まず、PlayCanvasとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> この記事について</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> PlayCanvasのESMへの対応について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 早速使ってみました</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> デモの実行方法</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 1. リポジトリのクローン</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 2. プロジェクトディレクトリへの移動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 3. 依存パッケージのインストール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> 4. 実行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> デモの画面</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> PlayCanvas Reactの実装について</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> アセットデータの非同期読み込み</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 3D Gaussian Splatting ビューア</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> まとめ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 参考リンク</a></li></ul>
</div>

<h2 id="outline_1__1">まず、PlayCanvasとは</h2>

![PlayCanvas Logo](images/logo.png)  
PlayCanvasロゴ

PlayCanvasは、WebGLを利用した3Dグラフィックスを作成できるJavaScriptライブラリです。オープンソースソフトウェアとして開発されており、[**Three.js**](https://threejs.org/)や[**Babylon.js**](https://www.babylonjs.com/)といった他のWebGLライブラリと同様に利用できます。

![PlayCanvas Editor](images/editor.png)  
PlayCanvas エディター

PlayCanvasには、開発環境としてエディターが付属しています。これはブラウザベースの統合開発環境（IDE）で、3Dアセットの管理、シーンの編集、スクリプトの作成などが行えます。

プロジェクトの作成から編集、公開までをブラウザ上で完結できるため、特別なソフトウェアをインストールする必要はなく、UnityやUnreal Engineといった他のゲームエンジンのエディターと似た操作性を持っているため、これらのエンジンを使った経験がある方ならスムーズに使い始めることができます。

<h2 id="outline_1__2">この記事について</h2>

![@playcanvas/react Repository](images/playcanvas-react.png)  
@playcanvas/react リポジトリ

2024年11月に[**playcanvas/react**](https://github.com/playcanvas/react/)リポジトリが公開されました。ライブラリの開発を進めているのはPlayCanvasのコア開発者であり、PlayCanvasのバージョン2.0.0から導入された[**ESMスクリプト対応**](https://github.com/playcanvas/engine/issues/6666)の開発を進めている、[**@marklundin**](https://github.com/marklundin)さんです。

<blockquote><p>
  ESM（ECMAScript Modules）は、<a class="wp-editor-md-post-content-link" href="https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Modules"><strong>JavaScriptのモジュールシステム</strong></a>の仕様です。コード内で<code>import</code>と<code>export</code>を使用することで、コードをモジュール単位で開発できます。<br/>
  PlayCanvas内のオブジェクトを制御するスクリプトもESMスクリプトとして対応が進めれています。
</p></blockquote>

PlayCanvasの開発では、エディターでの開発とエンジンでの開発の２つの方法があり、どちらかというと専用のPlayCanvasエディターでの開発をされる方の方が多いため、今まではこういったReactでの開発と統合をするような仕組みはほとんありませんでした。

**Three.js**というWebGL開発のフレームワークでは、既に、「[**React Three Fiber (R3F)**](https://github.com/pmndrs/react-three-fiber)」といった、ライブラリを使うことでReactのフロントエンドのエコシステムで開発をすることができます。

<blockquote><p>
  React Three Fiber (R3F)は、ReactでThree.jsを使用できるようにするためのライブラリです。コンポーネントベースで3Dシーンの構築や管理を行えます。
</p></blockquote>

そして、この **@playcanvas/react** を使うとPlayCanvasでも、Reactアプリケーションに統合することができるので、特に、ウェブフロントエンドの開発者の方々がPlayCanvasを使うための手助けになるような仕組みだと思います。

この背景には、PlayCanvasの**ESMへの対応**も関わっているためそちらも紹介をします。

<h3 id="outline_1__2_1">PlayCanvasのESMへの対応について</h3>

PlayCanvasでは、PlayCanvasエンジン[**v2.0.0**](https://github.com/playcanvas/engine/releases/tag/v2.0.0)、PlayCanvasエディターのバージョン[**v1.45.3**](https://github.com/playcanvas/editor/releases/tag/v1.45.3)から、エディターとエンジンの両方で**ESMスクリプト**として利用できるようになりました。

**対応を時系列でまとめると、以下のようになります。**

<ul>
<li>2024年8月: PlayCanvasエンジン <strong>v2.0.0公開</strong> (エンジンのみ対応)</li>
<li>2024年9月: PlayCanvasエディター <strong>v1.45.3でESMスクリプト対応</strong></li>
<li>2024年11月: <strong>@playcanvas/react</strong> 公開</li>
</ul>

---

<h3 id="outline_1__2_2">早速使ってみました</h3>

![GlbViewer](images/glb-animation.webp)  
GLBビューア

![SplatViewer](images/splat-animation.webp)  
3D Gaussian Splattingビューア

<p>今回は<strong>@playcanvas/react</strong>を使った2つのデモページを作成いたしました。</p>

<ul>
<li>「<strong>3Dモデル</strong>」を表示する <a class="wp-editor-md-post-content-link" href="https://yushimatenjin.github.io/playcanvas-react-next/glb-viewer"><strong>GLBビューア</strong></a></li>
<li>「<strong>3D Gaussian Splatting</strong>」を表示する<a class="wp-editor-md-post-content-link" href="https://yushimatenjin.github.io/playcanvas-react-next/splat-viewer"><strong>3D Gaussian Splattingビューア</strong></a></li>
</ul>

<blockquote><p>
  3D Gaussian Splattingは、レンダリング手法の一つであり、点群データを滑らかな表現に変換する技術です。PlayCanvasでは、エディター・エンジンともに描画に対応をしています。また、<a class="wp-editor-md-post-content-link" href="https://github.com/playcanvas/supersplat"><strong>SuperSplat</strong></a>というブラウザ上で点群データを編集できるソフトも公開をしています。
</p></blockquote>

ソースコードは、GitHub ( [**yushimatenjin/playcanvas-react-next**](https://github.com/yushimatenjin/playcanvas-react-next))で公開しています。

PlayCanvasのバージョンは、本ブログ執筆時点の最新バージョンのPlayCanvas エンジン (v2.2.2)を利用しています。

**@playcanvas/react**は公開されたばかりのライブラリです。

早速その使い方を見ていきましょう。

<h2 id="outline_1__3">デモの実行方法</h2>

今回は、私が作成をした[**playcanvas-react-next**](https://github.com/yushimatenjin/playcanvas-react-next)のリポジトリを元にモデルビューアを動かす手順を紹介します。

実行には、[**Node.js**](https://nodejs.org/en/)の実行環境が必要です。

<h3 id="outline_1__3_1">1. リポジトリのクローン</h3>

<pre><code class="language-bash line-numbers">git clone git@github.com:yushimatenjin/playcanvas-react-next.git
</code></pre>

<h3 id="outline_1__3_2">2. プロジェクトディレクトリへの移動</h3>

<pre><code class="language-bash line-numbers">cd playcanvas-react-next
</code></pre>

<h3 id="outline_1__3_3">3. 依存パッケージのインストール</h3>

<pre><code class="language-bash line-numbers">npm install
</code></pre>

<h3 id="outline_1__3_4">4. 実行</h3>

以下のコマンドでローカル環境にデモを起動します。

<pre><code class="language-bash line-numbers">npm run dev
</code></pre>

起動後、以下のURLでデモにアクセスできます。

<ul>
<li>GLBビューア: <a class="wp-editor-md-post-content-link" href="http://localhost:3000/glb-viewer"><strong>http://localhost:3000/glb-viewer</strong></a></li>
<li>3D Gaussian Splatting ビューア: <a class="wp-editor-md-post-content-link" href="http://localhost:3000/splat-viewer"><strong>http://localhost:3000/splat-viewer</strong></a></li>
</ul>

<h3 id="outline_1__3_5">デモの画面</h3>

![GlbViewer](images/glb-viewer.webp)  
GLBビューア

![SplatViewer](images/splat-viewer.png)  
3D Gaussian Splattingビューア

それでは、これらのコードを見ていきましょう。

<h2 id="outline_1__4">PlayCanvas Reactの実装について</h2>

<p>このデモプロジェクトは、Next.jsフレームワークと<strong>@playcanvas/react</strong>を組み合わせてビューアを構築しています。</p>

主要なコードは以下のファイルに含まれています。

<ul>
<li><strong>/app/glb-viewer/layout.tsx</strong></li>
<li><strong>/app/glb-viewer/page.tsx</strong></li>
</ul>

**@playcanvas/react**の実装部分を中心に解説します。

<pre><code class="language-tsx line-numbers">// /app/glb-viewer/layout.tsx
'use client';
// FILLMODE_FILL_WINDOWの設定をインポート
import { FILLMODE_FILL_WINDOW } from 'playcanvas';
// @playcanvas/reactライブラリからApplicationをインポート
import { Application } from '@playcanvas/react';
// アセットのロード管理のためにreact-queryというライブラリを利用
import { QueryClientProvider, QueryClient } from '@tanstack/react-query';

const queryClient = new QueryClient();

export default function GlbViewerLayout({
  children,
}: Readonly&lt;{
  children: React.ReactNode;
}&gt;) {
  return (
    &lt;QueryClientProvider client={queryClient}&gt;
      &lt;Application fillMode={FILLMODE_FILL_WINDOW}&gt;
        {children}
      &lt;/Application&gt;
    &lt;/QueryClientProvider&gt;
  );
}
</code></pre>

まず、**/app/glb-viewer/layout.tsx** ファイルでは、**@playcanvas/react**の`Application`コンポーネントを使用して、PlayCanvasのアプリケーション環境を設定しています。  
**FILL\_MODE\_FILL\_WINDOW**などPlayCanvasアプリケーションの設定も行うことができます

<blockquote><p>
  FILL_MODE_FILL_WINDOWは、PlayCanvasアプリケーションに設定ができる項目で、有効にすると画面サイズに応じてコンテンツが自動的にスケーリングされます。<br/>
  PlayCanvasドキュメント<br/>
<a class="wp-editor-md-post-content-link" href="https://api.playcanvas.com/classes/Engine.Application.html"><strong>https://api.playcanvas.com/classes/Engine.Application.html</strong></a>
</p></blockquote>

<pre><code class="language-tsx line-numbers">&lt;Application fillMode={FILLMODE_FILL_WINDOW}&gt;
  {children}
&lt;/Application&gt;
</code></pre>

非同期でのモデルやテクスチャのアセットデータを取得するために、**react-query**の**QueryClientProvider**を使用しています。

<pre><code class="language-jsx line-numbers">&lt;QueryClientProvider client={queryClient}&gt;
&lt;/QueryClientProvider&gt;
</code></pre>

次に、ページの設定を見ていきます。**/app/glb-viewer/page.tsx**ではエンティティーのヒエラルキーを宣言的に設定をして3Dシーンを構築しています。

以下が**page.tsx**のコードです。

<pre><code class="language-tsx line-numbers">// /app/glb-viewer/page.tsx
"use client";
// playcanvasライブラリからColorをインポート
import { Color } from "playcanvas";
// Entity, Containerをインポート
import { Entity, Container } from "@playcanvas/react";
// カメラ、ライト、スカイボックスの設定コンポーネントをインポート
import { Camera, Light, EnvAtlas } from "@playcanvas/react/components";
// オービットコントロールのスクリプトをインポート
import { OrbitControls } from "@playcanvas/react/scripts";
// アセットのロード用のHooksをインポート
import { useModel, useEnvAtlas } from "../../utils/hooks";

const Scene = () =&gt; {
  // public/environment-map.pngからスカイボックス用の画像をロード
  const { data: envMap, isPending: isEnvLoading } = useEnvAtlas(
    "./environment-map.png"
  );
  // public/guitar.glbからギターのモデルデータをロード
  const { data: model, isPending: isModeLoading } = useModel("./guitar.glb", {
    autoRelease: true,
  });
  // ロードが完了したらシーンを表示
  if (isEnvLoading || isModeLoading || !envMap || !model) return null;
  return (
    &lt;&gt;
      &lt;EnvAtlas asset={envMap} /&gt;
      &lt;Entity name="light" rotation={[45, 45, 0]}&gt;
        &lt;Light type="directional" color={Color.WHITE} /&gt;
      &lt;/Entity&gt;
      &lt;Entity name="camera" position={[0, 0.5, 2]}&gt;
        &lt;Camera clearColor="#ccccff" /&gt;
        &lt;OrbitControls inertiaFactor={0.6} distanceMin={1.4} /&gt;
      &lt;/Entity&gt;
      &lt;Entity name="model"&gt;
        &lt;Container name="guitar" asset={model} /&gt;
      &lt;/Entity&gt;
    &lt;/&gt;
  );
};

export default Scene;
</code></pre>

これらを設定した上での表示はこのようになります。

![GlbViewer](images/glb-viewer.webp)  
[GLBビューア](https://yushimatenjin.github.io/playcanvas-react-next/glb-viewer)の実行画面

<h3 id="outline_1__4_1">アセットデータの非同期読み込み</h3>

<pre><code class="language-tsx line-numbers">import { useModel, useEnvAtlas } from "../../utils/hooks";
// ...
const { data: envMap, isPending: isEnvLoading } = useEnvAtlas( "./environment-map.png" );
const { data: model, isPending: isModeLoading } = useModel("./guitar.glb", { autoRelease: true });
</code></pre>

この部分では、`useModel`と`useEnvAtlas`というカスタムフックを使用して、非同期で3Dアセットを読み込んでいます。これらは`/utils/hooks.ts`に定義されていますが、パッケージには含まれていないため、`@playcanvas/react`のリポジトリ内のソースコードからコピーする必要があります。

<h3 id="outline_1__4_2">3D Gaussian Splatting ビューア</h3>

3D Gaussian Splattingの読み込みコードも見ていきましょう。

**/app/splat-viewer/page.tsx**のコードです。

<pre><code class="language-tsx line-numbers">// /app/splat-viewer/page.tsx
"use client";
// playcanvasライブラリからColorをインポート
import { Color } from "playcanvas";
// Entityをインポート
import { Entity } from "@playcanvas/react";
// カメラ、ライト、 3D Gaussian Splattingの設定コンポーネントをインポート
import { Camera, Light, GSplat } from "@playcanvas/react/components";
// オービットコントロールのスクリプトをインポート
import { OrbitControls } from "@playcanvas/react/scripts";
// アセットのロード用のHooksをインポート
import { useSplat } from "../../utils/hooks";

const Scene = () =&gt; {
  // public/stone.plyから石のデータ( 3D Gaussian Splatting) をロード
  const { data: model, isPending: isModeLoading } = useSplat("./stone.ply", { autoRelease: true });
   // ロードが完了したらシーンを表示
  if (isModeLoading || !model) return null;
  return (
    &lt;&gt;
      &lt;Entity name="light" rotation={[45, 45, 0]}&gt;
        &lt;Light type="directional" color={Color.WHITE} /&gt;
      &lt;/Entity&gt;
      &lt;Entity name="camera" position={[4, 2, 4]}&gt;
        &lt;Camera clearColor="#ccccff" /&gt;
        &lt;OrbitControls inertiaFactor={0.6} distanceMax={5} distanceMin={3} /&gt;
      &lt;/Entity&gt;
      &lt;Entity name="model"&gt;
        &lt;GSplat asset={model} /&gt;
      &lt;/Entity&gt;
    &lt;/&gt;
  );
};

export default Scene;
</code></pre>

コードは、**GLBビューア**と大きな違いはありません。

`GSplat`コンポーネントを使用して、**3D Gaussian Splatting**のデータを表示しています。

表示結果はこのようになります。

![GlbViewer](images/splat-viewer.png)  
[3D Gaussian Splattingビューア](https://yushimatenjin.github.io/playcanvas-react-next/splat-viewer)の実行画面

<h2 id="outline_1__5">まとめ</h2>

まず、今回触ってみて分かった点としてライブラリの内での機能使い分けは以下のようになっているようです。

<ul>
<li><strong>playcanvas</strong>: PlayCanvasエンジンの機能を提供するライブラリ</li>
<li><strong>@playcanvas/react</strong>: 主に<strong>Entity</strong>と<strong>Container</strong>というコンポーネントを提供するライブラリ</li>
<li><strong>@playcanvas/react/components</strong>: <strong>Camera</strong>、<strong>Light</strong> など、PlayCanvasエディターでも使用されるコンポーネントを提供するライブラリ。<strong>Entity</strong> の子要素として設定することで、エンティティにコンポーネントを追加できます。</li>
<li><strong>@playcanvas/react/scripts</strong>: <strong>OrbitControls</strong>など、便利なスクリプトがいくつか提供されています。</li>
</ul>

---

また、今回実装した内容をPlayCanvasエディターで再現すると、  
以下のようになります。  
![](images/editor-compatible-1024x371.png)

このように、ヒエラルキー構造がPlayCanvasエディターでの構成と同じになっているため、PlayCanvasエディターの操作に慣れている方は、Reactアプリケーションでもスムーズにコードを書くことができ、フロントエンドの開発者の方は、Reactのエコシステム上で開発ができるため、多くの人がPlayCanvasを利用できるようになる可能性のあるライブラリだと思います。

<h2 id="outline_1__6">参考リンク</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/playcanvas/react">PlayCanvas React GitHub</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://developer.playcanvas.com/">PlayCanvas ドキュメント</a></li>
</ul>

質問や不明点がありましたら、Twitterの[@mxcn3](https://twitter.com/mxcn3)までお気軽にお問い合わせください。
