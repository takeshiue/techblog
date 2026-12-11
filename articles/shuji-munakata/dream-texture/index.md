---
title: Dream Textureを使用したワークフロー例
published: '2024-07-16'
updated: '2024-07-16'
categories:
- 3dcg
- ai
- playcanvas
summary: はじめに こんにちは。GMOグローバルサイン・ホールディングスの宗形@shujimunaです。 ビジュアルシステムの研究開発、3Dモデル全般のデザイン/作成を担当しています。 この記事ではstable diffusionをベースとしたBlendera
  […]
cover: images/%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E3%83%86%E3%82%AF%E3%82%B9%E3%83%81%E3%83%A3%E3%83%BC%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-1.png
thumbnail: images/%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E3%83%86%E3%82%AF%E3%82%B9%E3%83%81%E3%83%A3%E3%83%BC%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-1-375x387.png
legacy_images:
  image-1024x645.png: /wp-content/uploads/2024/06/image-1024x645.png
  ドリームテクスチャーサムネイル01-1.png: /wp-content/uploads/2024/06/%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E3%83%86%E3%82%AF%E3%82%B9%E3%83%81%E3%83%A3%E3%83%BC%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-1.png
  ドリームテクスチャーサムネイル01-1-375x387.png: /wp-content/uploads/2024/06/%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E3%83%86%E3%82%AF%E3%82%B9%E3%83%81%E3%83%A3%E3%83%BC%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-1-375x387.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> DreamTextureとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> PlayCanvas とは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 本題</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 3Dモデルをモデリングする</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> テクスチャ生成用のモデルを配置する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> BlenderでUV展開する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> Dream Textureでテクスチャを生成する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> PlayCanvasへインポートする</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__10"><span class="outline__number">10</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。GMOグローバルサイン・ホールディングスの宗形[@shujimuna](https://x.com/shujimuna "@shujimuna")です。  
ビジュアルシステムの研究開発、3Dモデル全般のデザイン/作成を担当しています。

この記事ではstable diffusionをベースとしたBlenderaアドオンの**DreamTexture**を使用して、3Dモデルに対して統一されたイメージのテクスチャを生成する一連のワークフローを説明致します。

<h2 id="outline_1__2">DreamTextureとは</h2>

「Dream Texture」はCarson Katri氏作の「Blender」用アドオンです。 入力したキーワードや画像情報などを元に、画像生成AI「Stable Diffusion」を使ってテクスチャ画像を自動生成します。

<h2 id="outline_1__3">PlayCanvas とは</h2>

[PlayCanvas](https://playcanvas.jp "PlayCanvas")は、JavaScriptで作られたHTML5/WebGLで動作するゲームエンジンです。  
インストールの必要もなく、開発から公開までWebブラウザ一つで動くクラウドにホストされるため、URLにWebブラウザからアクセスすることで複数人で開発、公開したコンテンツを一緒に遊ぶことも可能です。

かなりのハイポリゴン＆テクスチャサイズと量を持っているキャラクターでも、問題無くweb上で動かすことができるのがPlayCanvasの特徴です。  
品質の高いマテリアルセットをデフォルトで持っていますので、リアルな質感を出すことも容易に出来ます。

<h2 id="outline_1__4">本題</h2>

現状、Blenderアドオンとして使用できる[DreamTexture]は、編集モードで選択したポリゴン且つビューポート上から見える部分だけのテクスチャを生成することしかできません。そこで、シンプルなワークフロー(力技)で対象オブジェクト全体のテクスチャを生成し、シーンを構成する例をご紹介します。  
DreamTextureのインストール方法は下記URLをご参照ください。  
[https://github.com/carson-katri/dream-textures](https://github.com/carson-katri/dream-textures "https://github.com/carson-katri/dream-textures")

記事の内容は以下になります。

<ul>
<li><strong>3Dモデルをモデリングする</strong></li>
<li><strong>テクスチャ生成用のモデルを配置する</strong></li>
<li><strong>BlenderでUV展開する</strong></li>
<li><strong>Dream Textureでテクスチャを生成する</strong></li>
<li><strong>PlayCanvasへインポートする</strong></li>
</ul>

<h2 id="outline_1__5">3Dモデルをモデリングする</h2>

Blenderで、Boxを中央でカットし家っぽい形状にします。  
  
現状では、複雑な形状を持つオブジェクトでは全面をカバーする統一されたイメージを生成できません。今回はシンプルな家のような形状のモデルで作成していきます。

<h2 id="outline_1__6">テクスチャ生成用のモデルを配置する</h2>

DreamTextureは複数オブジェクトに対して1度の生成で複数イメージを生成するのではなく、共通イメージを生成します。  
そこで、各面に対し統一性のあるイメージを生成するために、オリジナルの3Dモデルを複製し、前後と左右のモデルを用意し、重ならないように配置します。  
  
ここでは前後と左右の4つを用意しました。  
  
ライト情報も影響してくるので、影にならないように位置をずらしておきます。

<h2 id="outline_1__7">BlenderでUV展開する</h2>

UV展開は４つのオブジェクトを選択し、各面がUV画面上でぴったり重なるようにしてください。これにより、一つのUVマップ上に前後左右に統一されたイメージのテクスチャが生成されます。  
![UV展開](images/image-1024x645.png)

<h2 id="outline_1__8">Dream Textureでテクスチャを生成する</h2>

設定は画像の通りです。  
  
編集モードで全選択してください。その後、[Project Dream Texture]ボタンをクリックし、生成を開始してください。  
生成結果は以下となります。  
  
オリジナルのモデルのUVを生成された画像に合わせていきます。  
  
これで、統一されたテクスチャを持つモデルが完成しました。  
  
プロンプトを操作して色々なパターンを生成してみましょう。

<h2 id="outline_1__9">PlayCanvasへインポートする</h2>

glbデータとしてエクスポートします。  
PlayCanvasに新規プロジェクトを作成し、glbデータをアップロードします。  
  
色々生成したテクスチャもアップロードします。  
  
マテリアルを操作して見えやすい感じに整えます。  
EMISSIVEに DIFFUSE と同じ画像を drag＆drop し、SPECULAR の Glossiness を 100 へ変更します。  
  
Materialを複製し、各テクスチャを割り当て、家のオブジェクトを複製し、作成したMaterialをdrag＆dropしましょう。こんな感じで短時間で色々なパターンのオブジェクトを作成できました。

以上となります。

<h2 id="outline_1__10">まとめ</h2>

いかがでしたでしょうか？基本的に１方向からのイメージしか生成できないstable diffusionですが、複数オブジェクトに対して統一されたイメージを生成する特性を活かし、各側面にある程度の一貫性を持たせたテクスチャを生成することが出来ました。０ベースでテクスチャを作成するにはかなりの時間が掛かりますが、生成AIを活用することで、短時間に大量のイメージを生成することが可能です。是非、ご活用ください。
