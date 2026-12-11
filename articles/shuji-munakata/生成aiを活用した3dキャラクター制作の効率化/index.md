---
title: 生成AIを活用した3Dキャラクター制作の効率化
published: '2025-05-21'
updated: '2025-05-21'
categories:
- 3dcg
- ai
summary: こんにちは。GMOグローバルサイン・ホールディングスの宗形 (@shujimuna)です。 ビジュアルシステムの研究開発、3Dモデル全般のデザイン/作成を担当しています。 本記事では、2D/3D生成AIを活用した3Dキャラクター制作の事例について、そ
  […]
cover: images/c8399f8c-7952-495e-8aba-7ccd1e4d0025.jpg
thumbnail: images/c8399f8c-7952-495e-8aba-7ccd1e4d0025-375x375.jpg
legacy_images:
  画像1.png: /wp-content/uploads/2025/05/%E7%94%BB%E5%83%8F1.png
  画像2.png: /wp-content/uploads/2025/05/%E7%94%BB%E5%83%8F2.png
  c8399f8c-7952-495e-8aba-7ccd1e4d0025.jpg: /wp-content/uploads/2025/05/c8399f8c-7952-495e-8aba-7ccd1e4d0025.jpg
  c8399f8c-7952-495e-8aba-7ccd1e4d0025-375x375.jpg: /wp-content/uploads/2025/05/c8399f8c-7952-495e-8aba-7ccd1e4d0025-375x375.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスの宗形 ([@shujimuna](https://x.com/shujimuna))です。  
ビジュアルシステムの研究開発、3Dモデル全般のデザイン/作成を担当しています。

本記事では、2D/3D生成AIを活用した3Dキャラクター制作の事例について、その効率化と技術的側面を深掘りしてご紹介します。  
3Dキャラクター制作は、ゲーム、映画、VR/ARコンテンツなど、多岐にわたる分野で不可欠な技術ですが、従来の制作プロセスは多くの課題を抱えていました 。本稿では、生成AIの導入がこれらの課題にどのように対応し、制作ワークフローをどのように変えていくのかを具体的に解説します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 3Dキャラクター制作の現状と課題</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 従来の制作フローの詳細</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 生成AIによる新たな制作フローの可能性</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 生成AIを活用した制作フロー</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 1. 方向性を決定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 2. キャラクター画像を生成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 3. 3Dモデルを生成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 4. 3Dモデルの調整とアニメーション自動リグ＆ウェイト設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 生成AIを活用した成果と今後の展望</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">3Dキャラクター制作の現状と課題</h2>

従来の3Dキャラクター制作は、複雑で時間とコストがかかるプロセスです。これには、専門知識と技術が要求され、制作期間が長期化する要因となっていました 。

<h3 id="outline_1__1_1">従来の制作フローの詳細</h3>

<ul>
<li><strong>ネタ出し（文字ベース）：</strong> 2～3時間 – キャラクターの基本的なコンセプトをテキストベースで考案する段階。</li>
<li><strong>ラフスケッチ：</strong> 1～2日 – 複数のラフスケッチを制作し、キャラクターの初期デザインを模索する段階。</li>
<li><strong>選定：</strong> 2～3時間 – 作成されたラフスケッチから、最も有望なデザインを選び出す段階。</li>
<li><strong>コンセプトアート制作：</strong> 1～2日 – 選定されたデザインを基に、詳細なコンセプトアートを制作する段階。</li>
<li><strong>選定：</strong> 1～2時間 – コンセプトアートの最終確認と修正を行う段階。</li>
<li><strong>3面図作成（指示書込み）：</strong> 1日 – キャラクターの正面、側面、背面図を作成し、3Dモデリングのための詳細な指示を記述する段階。</li>
<li><strong>3Dモデル＆テクスチャー制作：</strong> 約4日 – 3Dモデリングソフトウェアを用いて、キャラクターの形状を作成し、テクスチャを適用する段階。</li>
<li><strong>リグ（ボーン）ウェイト設定：</strong> 1～2日 – 3Dモデルにボーン（骨格）を設定し、アニメーションのためのウェイトを調整する段階 。</li>
</ul>

このフローを見ると、各工程に多くの時間と専門知識が必要であり、制作プロセス全体の効率化が重要な課題であることが明確になります。

<h2 id="outline_1__2">生成AIによる新たな制作フローの可能性</h2>

近年、2D/3D生成AIの急速な発展により、これらの課題を解決し、制作フローを大幅に効率化できる可能性が見えてきました 。

<h3 id="outline_1__2_1">生成AIを活用した制作フロー</h3>

<ul>
<li><strong>方向性を決定：</strong> 2～3時間 – キャラクターの基本的な方向性を決定する段階。</li>
<li><strong>画像を複数枚生成：</strong> 数分 – 2D画像生成AIを用いて、複数のキャラクター画像を生成する段階。</li>
<li><strong>選定：</strong> 2～3時間 – 生成された画像から最適なものを選択する段階。</li>
<li><strong>3Dモデルを生成：</strong> 数分 – 3Dモデル生成AIを用いて、2D画像から3Dモデルを生成する段階。</li>
<li><strong>自動リグ＆ウェイト設定：</strong> 数分 – 生成された3Dモデルに自動でリグとウェイトを設定する段階 。</li>
</ul>

この新しいフローでは、2D画像生成AIが **[ネタ出し/ラフスケッチ/コンセプトアート工程]** を効率化し、3Dモデル生成AIが **[3面図作成/3Dモデリング＆テクスチャー制作工程]** を自動化・高速化します。これにより、制作期間の大幅な短縮と、クリエイターの負担軽減が期待できます 。

<h2 id="outline_1__3">1. 方向性を決定</h2>

今回はアニメーションを入れるところまでが分かりやすい、キャラクターにしてみましょう

<h2 id="outline_1__4">2. キャラクター画像を生成</h2>

実際に、生成AIを活用して3Dキャラクターを制作するプロセスを具体的に見ていきましょう。  
「Deep AI, Inc.」の提供をする「**AI image Generator**」を利用します。  
画像生成に関しては立ち絵を生成できるものであれば、ChatGPTなどの画像生成でも代用ができます。  
ログインなど無しで手軽に使えるのでこちらのサービスを利用しています。

今回のプロンプト（指示文）：

<ul>
<li>正面を向く</li>
<li>2.5等</li>
<li>2足立</li>
<li>デフォルメされた可愛い猫</li>
<li>未来的なサイボーグの体</li>
<li>両腕を広げる</li>
<li>背景は黒</li>
</ul>

<img alt="AI Image Generator" decoding="async" src="images/%E7%94%BB%E5%83%8F1.png"/>

**生成時間：約1分**

<h2 id="outline_1__5">3. 3Dモデルを生成</h2>

「**Image to 3D Asset with TRELLIS**」を使用し1枚の画像から3Dモデルを生成します。  
3Dモデルの生成に関しては、1枚の画像から3Dモデルを生成するサービスや技術が登場しています。  
「Rodin」や「Tripo AI」があります。  
今回は、Microsoftの開発・公開している「TRELLIS」を利用します。  
こちらもHugging Faceから手軽に利用ができるので下記の手順で生成をします。  
手順：

<ul>
<li>「<strong>AI image Generator</strong>」で生成した画像をアップロード</li>
<li>「<strong>Generate</strong>」ボタンをクリック</li>
<li>「<strong>Extract GLB</strong>」ボタンをクリック（メッシュデータ生成）</li>
</ul>

<img alt="" decoding="async" src="images/%E7%94%BB%E5%83%8F2.png"/>

**生成時間：2～3分**

Extract GLBボタンをクリックすることで **.glb** ファイルの生成と **ダウンロード** が行えるようになります。

<h2 id="outline_1__6">4. 3Dモデルの調整とアニメーション自動リグ＆ウェイト設定</h2>

「**Blender**」で3Dモデルを確認し、必要に応じて修正していきます。今回は不要なメッシュの除去と **.glb**を **.fbx**に変換する作業をおこないました。修正箇所が無い場合は **Aspose.3D** というサイトから.glbを.fbxにコンバートすることが可能です。

「**Adobe Mixamo**」に**FBX**データとしてインポートし、自動リグ＆ウェイト設定とアニメーション付けをおこないます。

手順：

<ul>
<li>FBXをインポート</li>
<li>基本設定</li>
<li>任意のアニメーションを選択</li>
<li>アニメーション付きFBXをエクスポート</li>
</ul>

<div class="wp-video" style="width: 1140px;"></div>

**所要時間：3～4分**

<p>最終的に、Blenderでアニメーションを確認し、UnityやUnreal Engineなどのゲームエンジンで利用可能な状態にしました 。<br/>
<div class="wp-video" style="width: 320px;"></div>
<h2 id="outline_1__7">生成AIを活用した成果と今後の展望</h2>
<p>今回の検証により、生成AIを活用することで、3Dモデル制作の生産性を大幅に向上させることができました 。</p>
<p>生成AIの活用度合いや制作物の複雑さによって削減率は変動しますが、非常に大きな効果が期待できます 。</p>
<p>今後は、生成AIの精度がさらに向上することで、プランナーやディレクターがより直感的に理想のキャラクターを制作できるようになるでしょう。これにより、クリエイティブなプロセスがさらに加速し、より多様で高品質な3Dコンテンツの制作が期待されます。</p>
<h2 id="outline_1__8">まとめ</h2>
<p>本事例では、「<strong><a class="wp-editor-md-post-content-link" title="AI image Generator">AI image Generator</a></strong>」「<strong><a class="wp-editor-md-post-content-link" href="https://trellis3d.co/ja/online" title="TRELLIS">TRELLIS</a></strong>」「<strong><a class="wp-editor-md-post-content-link" href="https://www.blender.org/" title="Blender">Blender</a></strong>」「<strong><a class="wp-editor-md-post-content-link" href="https://www.mixamo.com/#/" title="Mixamo">Mixamo</a></strong>」という4つのツールを組み合わせることで、3Dモデル制作の効率化を実現しました 。生成AIは、3Dキャラクター制作の未来を大きく変える可能性を秘めており、今後の発展が非常に楽しみです。</p>
</p>
