---
title: 画像生成/背景除去/3Dメッシュ生成までを一気通貫で行えるツールを作ってみた
published: '2026-05-14'
updated: '2026-05-14'
categories:
- 3dcg
- ai
summary: GMOグローバルサイン・ホールディングス CTO室 所属の宗形（@S_muna112）です。Stable Diffusion、ComfyUI、Trellis2を統合し、プロンプトから高品質な3Dアセットを自動出力する統合ワークフローを構築しました。本
  […]
cover: images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-13-231545-768x693.png
thumbnail: images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-13-231545-375x338.png
legacy_images:
  スクリーンショット-2026-05-14-084732-1024x441.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084732-1024x441.png
  スクリーンショット-2026-05-14-084157-1024x473.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084157-1024x473.png
  スクリーンショット-2026-05-14-084224.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084224.png
  スクリーンショット-2026-05-14-084243.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084243.png
  スクリーンショット-2026-05-14-084300.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084300.png
  スクリーンショット-2026-05-14-084317.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084317.png
  スクリーンショット-2026-05-13-231545-768x693.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-13-231545-768x693.png
  スクリーンショット-2026-05-13-231545-375x338.png: /wp-content/uploads/2026/05/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-13-231545-375x338.png
---

GMOグローバルサイン・ホールディングス CTO室 所属の宗形（[@S\_muna112](https://x.com/S_muna112)）です。Stable Diffusion、ComfyUI、Trellis2を統合し、プロンプトから高品質な3Dアセットを自動出力する統合ワークフローを構築しました。本ツールのこだわりは、ComfyUIの複雑なノード構成をエンドユーザー（非エンジニア）が直接触れずに済むようGradioでラップし、誰でも手軽に扱える操作感に落とし込んだ点にあります。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 1. はじめに：1時間程度で「使える3D」が手に入る</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 2. パイプラインの全体像：3つのステージ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> システム構成の裏側</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 3. コンポーネント別の役割</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 3-1. 画像生成（Stable Diffusion / A1111）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 3-2. 背景除去（rembg）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 3-3. 3D生成の核心（Trellis2）</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> 1. 入力と前処理（Input &amp; Pre-processing）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2"><span class="outline__number">3.3.2</span> 2. コア生成（AdvancedGenerator）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_3"><span class="outline__number">3.3.3</span> 3. メッシュの基本構築（Basic Mesh Construction）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_4"><span class="outline__number">3.3.4</span> 4. ディテールのリファイン（Detail Refinement）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_5"><span class="outline__number">3.3.5</span> 5. テクスチャリングと書き出し（Texturing &amp; Export）</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 4. 処理時間とGPU別ベンチマーク</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 5. 実用ノウハウ：なぜ「2ステップ操作」なのか？</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 6. セットアップとプロンプトのコツ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> 起動方法</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> 3D化に強いプロンプト</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 7. まとめと将来性</a></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1">1. はじめに：1時間程度で「使える3D」が手に入る</h2>

本稿では、パイプラインの設計思想とコンポーネント構成、そして実運用における最適化のポイントを紹介します。3Dモデリングおよび画像生成AIの経験者であれば、本システムがもたらすワークフローの効率化を即座に理解いただけるはずです。

「光沢のある青い龍、複雑な装飾」——。 このプロンプトを入力してから、テクスチャ付きのGLBファイルが完成するまでわずか1時間程度。

通常、これほど複雑なモデルをゼロから手作業でモデリングし、テクスチャリングまで完結させるには、熟練の技術者でも**数日から、場合によっては数週間の工数**を要します。本パイプラインは、その膨大な制作時間をわずか60分前後にまで凝縮。DCCツール（Blender等）へ即座に投入可能なアセット制作において、**従来の常識を覆す圧倒的なスピードアップ**を実現しました

<figure class="wp-block-video"></figure>

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"><strong>ここがポイント：</strong></p>
<p class="wp-block-paragraph">高価なサーバークラスタは不要です。一般的な <strong>RTX 4070 (12GB VRAM)</strong> 搭載のPC一台で、画像生成から3D化までを完結できるよう設計されています。</p>
</blockquote>

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__2">2. パイプラインの全体像：3つのステージ</h2>

処理は大きく分けて3つのステージを、REST APIを介してリレー形式で進みます。

<ul class="wp-block-list">
<li><strong>Stage 1: Stable Diffusion (txt2img)</strong>
<ul class="wp-block-list">
<li>プロンプトからベースとなる2D画像を生成（数秒〜数十秒）</li>
</ul>
</li>
<li><strong>Stage 2: rembg (背景除去)</strong>
<ul class="wp-block-list">
<li>画像をRGBA変換し、3D化に必要な「抜き」を作成（5〜10秒）</li>
</ul>
</li>
<li><strong>Stage 3: Trellis2 (3D生成)</strong>
<ul class="wp-block-list">
<li>2D画像から3Dメッシュを再構成し、4096pxのテクスチャを焼き込み（30〜80分）</li>
</ul>
</li>
</ul>

<h3 class="wp-block-heading" id="outline_1__2_1">システム構成の裏側</h3>

フロントエンドには **Gradio** を採用し、バックエンドでは **SD WebUI (Port: 7861)** と **ComfyUI (Port: 8188)** をヘッドレスモードで並列稼働させています。メインの制御プログラム（`app.py`）がこれらをREST APIで操る仕組みです。

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__3">3. コンポーネント別の役割</h2>

<h3 class="wp-block-heading" id="outline_1__3_1">3-1. 画像生成（Stable Diffusion / A1111）</h3>

APIエンドポイントを通じて画像を生成します。設定（stepsやcfg\_scale等）は `config.py` で一括管理可能です。重要なのは、Stage 1終了後に **VRAMを明示的にアンロード** することで、後続のTrellis2にリソースを全開放する点にあります。

<figure class="wp-block-image size-large"><img alt="" class="wp-image-8033" decoding="async" fetchpriority="high" height="441" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084732-1024x441.png" width="1024"/></figure>

<h3 class="wp-block-heading" id="outline_1__3_2">3-2. 背景除去（rembg）</h3>

ONNX Runtimeベースで動作する背景除去ライブラリです。この工程では、Stable Diffusionで生成した2D画像を、3D再構成に適した「透過情報付き画像」へ変換します。  
**主な特徴とメリット**

**・RGBA PNGによる透過情報の維持**  
 出力はAlphaチャンネル付きPNGとして生成され、透明領域情報を保持したまま後続の3D再構成処理へ受け渡せます。

**・CPU実行によるVRAM節約**  
 CPU版ONNX Runtimeを利用することで、背景除去処理時のGPUメモリ消費を抑えられます。

**・GPUワークロードとの分離**  
 背景除去をCPU側へオフロードすることで、Stable DiffusionなどGPU負荷の高い処理とのVRAM競合を回避しやすくなります。

<h3 class="wp-block-heading" id="outline_1__3_3">3-3. 3D生成の核心（Trellis2）</h3>

本プロジェクトの心臓部。最大の特徴は、**FP8量子化版（TRELLIS.2-4B-FP8）** の採用です。

<ul class="wp-block-list">
<li><strong>FP32（通常版）</strong>: 約16GB以上のVRAMが必要。</li>
<li><strong>FP8（量子化版）</strong>: 約4GBまでメモリ使用量を圧縮。これにより、12GB VRAMのRTX 4070環境でも、実用的な品質を維持したまま動作が可能になりました。</li>
</ul>

<figure class="wp-block-image size-large"><img alt="" class="wp-image-8034" decoding="async" height="473" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084157-1024x473.png" width="1024"/></figure>

<hr class="wp-block-separator has-alpha-channel-opacity"/>

本パイプラインの核心であるComfyUI上のTrellis2ワークフローは、以下のような緻密なノード構成で構築されています。

<h4 class="wp-block-heading" id="outline_1__3_3_1"><strong>1. 入力と前処理（Input &amp; Pre-processing）</strong></h4>

まずはベースとなる画像を読み込み、3D生成に適した形に整えます。

<ul class="wp-block-list">
<li><strong>使用ノード:</strong> <code>LoadImage</code> → <code>PreProcess</code></li>
</ul>

<p class="wp-block-paragraph"></p>

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<figure class="wp-block-image size-full"><img alt="" class="wp-image-8036" decoding="async" height="746" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084224.png" width="471"/></figure>
</blockquote>

<h4 class="wp-block-heading" id="outline_1__3_3_2"><strong>2. コア生成（AdvancedGenerator）</strong></h4>

本パイプラインの心臓部であり、最も計算リソースを消費する工程です。

<ul class="wp-block-list">
<li><strong>使用ノード:</strong> <code>AdvancedGenerator</code></li>
<li><strong>ポイント:</strong> 全体の処理時間の50〜75%を占める最大のボトルネックとなります。ここでの潜在空間生成が最終的な形状の質を決定します。</li>
</ul>

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"></p>
<figure class="wp-block-image size-full"><img alt="" class="wp-image-8037" decoding="async" height="879" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084243.png" width="726"/></figure>
</blockquote>

<h4 class="wp-block-heading" id="outline_1__3_3_3"><strong>3. メッシュの基本構築（Basic Mesh Construction）</strong></h4>

生成されたデータから、立体的なメッシュ構造を組み立てます。

<ul class="wp-block-list">
<li><strong>使用ノード:</strong> <code>ReconstructMesh</code> → <code>SimplifyMesh</code>（軽量化） → <code>FillHoles</code>（穴埋め） → <code>ToTrimesh</code></li>
<li><strong>ポイント:</strong> ここで一度、形状のみの「ホワイトメッシュ」が形成されます。</li>
</ul>

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"></p>
<figure class="wp-block-image size-full"><img alt="" class="wp-image-8038" decoding="async" height="689" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084300.png" width="545"/></figure>
</blockquote>

<h4 class="wp-block-heading" id="outline_1__3_3_4"><strong>4. ディテールのリファイン（Detail Refinement）</strong></h4>

粗いメッシュを磨き上げ、細部の精度を高めます。

<ul class="wp-block-list">
<li><strong>使用ノード:</strong> <code>MeshRefiner</code> を中心とした再構成フロー</li>
<li><strong>ポイント:</strong> <code>MeshRefiner</code> を通じて、より高精細なメッシュへとブラッシュアップされます。</li>
</ul>

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"></p>
<figure class="wp-block-image size-full"><img alt="" class="wp-image-8039" decoding="async" height="395" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-05-14-084317.png" width="445"/></figure>
</blockquote>

<h4 class="wp-block-heading" id="outline_1__3_3_5"><strong>5. テクスチャリングと書き出し（Texturing &amp; Export）</strong></h4>

最終的な仕上げとして、色と質感を設定しファイルを出力します。

<ul class="wp-block-list">
<li><strong>使用ノード:</strong> <code>MeshTexturing</code> → <code>SmoothNormals</code> → <code>ExportMesh</code></li>
<li><strong>ポイント:</strong> <code>MeshTexturing</code> では<strong>4096pxの高解像度</strong>でテクスチャが生成されます。最終的に <strong>GLB形式</strong> で出力され、Blender等ですぐに利用可能になります。</li>
</ul>

<h2 class="wp-block-heading" id="outline_1__4">4. 処理時間とGPU別ベンチマーク</h2>

ボトルネックは主に `AdvancedGenerator`（潜在空間生成）にあります。お手持ちの環境での目安を確認してください。

**※RTX 4070は個人による実測値です。他GPUは参考推定値であり、環境・プロンプト複雑度により大きく変動します。**

<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><td><strong>搭載GPU</strong></td><td><strong>想定処理時間</strong></td></tr></thead><tbody><tr><td><strong>RTX 4090</strong></td><td>20〜30分</td></tr><tr><td><strong>RTX 4070 Ti</strong></td><td>30〜50分</td></tr><tr><td><strong>RTX 4070 (推奨)</strong></td><td><strong>40〜80分</strong></td></tr><tr><td><strong>RTX 4060 Ti</strong></td><td>90〜120分</td></tr><tr><td><strong>RTX 3060</strong></td><td>120〜180分</td></tr></tbody></table></figure>

※ テクスチャ解像度を4096pxから2048pxへ変更することで、全体の時間を **10〜15%短縮** できます。

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__5">5. 実用ノウハウ：なぜ「2ステップ操作」なのか？</h2>

本ツールはあえて完全自動化せず、画像生成後に「確認ステップ」を挟んでいます。

<ol class="wp-block-list" start="1">
<li><strong>時間のロスを防ぐ</strong>: Stage 3には最長80分かかります。低品質な画像で無駄な時間を過ごさないよう、2D段階で選別を行います。</li>
<li><strong>VRAMの動的管理</strong>: 次のコード（<code>utils.py</code>より）のように、ステージ間で強制的にメモリをクリアすることで、単一GPUでの安定動作を支えています。</li>
</ol>

Python

<pre class="wp-block-code"><code># Stage 1完了後のVRAMクリア（utils.pyより抜粋）
def release_vram(target="all"):
    if target in ("all", "sd_webui"):
        requests.post("http://127.0.0.1:7861/sdapi/v1/memory",
                      json={"unload_models": True}) # SDモデルのアンロード
    import torch
    if torch.cuda.is_available():
        torch.cuda.empty_cache() # キャッシュクリア
        torch.cuda.synchronize()
</code></pre>

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__6">6. セットアップとプロンプトのコツ</h2>

<h3 class="wp-block-heading" id="outline_1__6_1">起動方法</h3>

Stability Matrix環境で、ディレクトリ移動後に `start.bat` を叩くだけで、依存パッケージのインストールからGradioの立ち上げまで自動で行われます。

<h3 class="wp-block-heading" id="outline_1__6_2">3D化に強いプロンプト</h3>

「単色背景」「スタジオ照明」「正面〜斜め45度」を意識してください。

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"><strong>例:</strong> 「青の龍、透きとおった翼、複雑な鱗、スタジオ照明、ホワイト背景、高品質」</p>
</blockquote>

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__7">7. まとめと将来性</h2>

FP8量子化と緻密なVRAM管理により、ついに **「手元のPC」でend-to-endの3D生成** が現実のものとなりました。

現在はTrellis2固定ですが、構成はモジュール化されているため、将来的に他の3D生成モデルへの差し替えも容易です。ゲームアセットのラフ起こしやコンセプトアートの立体確認など、クリエイティブの上流工程を劇的に変える可能性を秘めています。

最後に、**本記事はあくまで概念実証（PoC）としてのアーキテクチャ紹介です。** 今後の技術発展により、さらに最適化されたワークフローが登場することを期待しています。
