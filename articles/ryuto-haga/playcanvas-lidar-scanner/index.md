---
title: iPhoneのLiDARスキャナとPlayCanvasを使って、手軽に3Dモデルを作ってブラウザで動かしてみた。
published: '2020-12-15'
updated: '2024-06-27'
categories:
- 3dcg
- mobile
- playcanvas
summary: はじめに GMOグローバルサイン・ホールディングスで、フロントエンドエンジニア / テクニカルサポートエンジニアをやらせていただいております、羽賀@mxcn3です。 iPhone 12 Proを買いましたが、最近の作業はもっぱらパソコン中心なので、最
  […]
cover: images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2020-12-15-18.53.55-768x366.png
thumbnail: images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2020-12-15-18.53.55-375x179.png
legacy_images:
  1-1.png: /wp-content/uploads/2020/12/1-1.png
  Untitled-1024x811.png: /wp-content/uploads/2020/12/Untitled-1024x811.png
  aama.gif: /wp-content/uploads/2020/12/aama.gif
  2020-12-15_11.08.49-1024x567.png: /wp-content/uploads/2020/12/2020-12-15_11.08.49-1024x567.png
  Untitled-14-1024x811.png: /wp-content/uploads/2020/12/Untitled-14-1024x811.png
  Untitled-15-1024x811.png: /wp-content/uploads/2020/12/Untitled-15-1024x811.png
  Untitled-16-1024x811.png: /wp-content/uploads/2020/12/Untitled-16-1024x811.png
  aamaa2-1.gif: /wp-content/uploads/2020/12/aamaa2-1.gif
  Untitled-3-1024x811.png: /wp-content/uploads/2020/12/Untitled-3-1024x811.png
  スクリーンショット-2020-12-15-18.53.55-1024x488.png: /wp-content/uploads/2020/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2020-12-15-18.53.55-1024x488.png
  2020-12-15_16.24.45-1024x555.png: /wp-content/uploads/2020/12/2020-12-15_16.24.45-1024x555.png
  Untitled-6-1024x489.png: /wp-content/uploads/2020/12/Untitled-6-1024x489.png
  Untitled-7-1024x664.png: /wp-content/uploads/2020/12/Untitled-7-1024x664.png
  Untitled-8-1024x630.png: /wp-content/uploads/2020/12/Untitled-8-1024x630.png
  Untitled-9-1024x630.png: /wp-content/uploads/2020/12/Untitled-9-1024x630.png
  Untitled-10-1024x630.png: /wp-content/uploads/2020/12/Untitled-10-1024x630.png
  faamaa2.gif: /wp-content/uploads/2020/12/faamaa2.gif
  Untitled-11-1024x629.png: /wp-content/uploads/2020/12/Untitled-11-1024x629.png
  Untitled-12-1024x632.png: /wp-content/uploads/2020/12/Untitled-12-1024x632.png
  Untitled-13-1024x629.png: /wp-content/uploads/2020/12/Untitled-13-1024x629.png
  スクリーンショット-2020-12-15-18.53.55-768x366.png: /wp-content/uploads/2020/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2020-12-15-18.53.55-768x366.png
  スクリーンショット-2020-12-15-18.53.55-375x179.png: /wp-content/uploads/2020/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2020-12-15-18.53.55-375x179.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 準備するもの</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> この記事の流れ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> iPhoneを使って3Dモデルを生成する</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> LiDARスキャナ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> スキャン 〜　モデルのエクポートまで</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1"><span class="outline__number">2.3.1</span> 1. アプリのインストール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_2"><span class="outline__number">2.3.2</span> 2. スキャン開始</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_3"><span class="outline__number">2.3.3</span> 3. スキャン中</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_4"><span class="outline__number">2.3.4</span> 4. スキャン終了</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_5"><span class="outline__number">2.3.5</span> 5.生成されたモデルが表示される</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_6"><span class="outline__number">2.3.6</span> 5. テクスチャを設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_7"><span class="outline__number">2.3.7</span> 7.確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_8"><span class="outline__number">2.3.8</span> 8. エクスポート</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> PlayCanvasを使用してブラウザで簡単なモデルビューワーを作成するf</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> 準備するもの</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2"><span class="outline__number">3.3.2</span> PlayCanvasとは</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> アカウント登録 〜 モデルビューワー作成まで</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_1"><span class="outline__number">3.4.1</span> 1. アカウント作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_2"><span class="outline__number">3.4.2</span> 2. 新規のプロジェクトを作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_3"><span class="outline__number">3.4.3</span> 3.モデルビューワーのテンプレートを使ってプロジェクトを作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_4"><span class="outline__number">3.4.4</span> 4. モデルをインポート</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_5"><span class="outline__number">3.4.5</span> 5. シーン上に配置</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_6"><span class="outline__number">3.4.6</span> 6. マテリアルを設定</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> 作ったプロジェクトを共有する</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_1"><span class="outline__number">3.5.1</span> 1. PUBLISH / DONWLOADをクリック</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_2"><span class="outline__number">3.5.2</span> 2. PUBLISH TO PLAYCANVASをクリック</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_3"><span class="outline__number">3.5.3</span> 3. 共有可能なURLが生成される</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_6"><span class="outline__number">3.6</span> まとめ</a></li></ul></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスで、フロントエンドエンジニア / テクニカルサポートエンジニアをやらせていただいております、羽賀[@mxcn3](https://twitter.com/mxcn3 "@mxcn3")です。

iPhone 12 Proを買いましたが、最近の作業はもっぱらパソコン中心なので、最近の趣味のUnsplashにアップロードをするための写真を取るために使用しています。

本日は、そのiPhone 12 ProのLiDARスキャナを使って3Dモデルを作成して、ブラウザで動かしてみたいと思います。

<h3 id="outline_1__1_1">準備するもの</h3>

<ul>
<li>iPhone 12 Pro / iPhone 12 Pro Max (LiDARスキャナー搭載端末)</li>
<li>パソコン</li>
</ul>

<h3 id="outline_1__1_2">この記事の流れ</h3>

<ol>
<li>まず、iPhoneのLiDARスキャン機能を使って3Dモデルを生成します。</li>
<li>次に、ブラウザで簡単なモデルビューワーを作成します。</li>
</ol>

<h2 id="outline_1__2">iPhoneを使って3Dモデルを生成する</h2>

iPhoneのLidarスキャナを使用して、3Dモデルを作成していきます。今まではiPad Proに搭載されておりましたが、iPhone 12 Pro, iPhone 12 Pro Maxにも搭載されました。

<h4 id="outline_1__2_2_1">LiDARスキャナ</h4>

iOSに搭載されたLiDARスキャナは、深度の測れるセンサーで、光を使用して深度の測定をするため、iPhoneの標準アプリの「測定」を利用する場合などに、周囲を測定する必要がなくなりました。Appleの商品ページからは、ARKitとの連携でARでの利用に期待されていることが分かります。

<h3 id="outline_1__2_3">スキャン 〜　モデルのエクポートまで</h3>

<h4 id="outline_1__2_3_1">1. アプリのインストール</h4>

今回は、3Dモデルを作成するために、「[3d Scanner App](https://apps.apple.com/jp/app/3d-scanner-app/id1419913995)」というアプリを使用します。

![](images/1-1.png)

このアプリを使用することで、

<ul>
<li>空間のスキャンして3Dモデルの作成</li>
<li>スキャンした3Dモデルのエクスポート</li>
</ul>

をすることができます。

<h4 id="outline_1__2_3_2">2. スキャン開始</h4>

![](images/Untitled-1024x811.png)

アプリを起動するとこの画面になります。  
ボタンを押して撮影を開始します。

<h4 id="outline_1__2_3_3">3. スキャン中</h4>

![](images/aama.gif)

アプリの撮影ボタンを押して、スマートフォンをぐるぐる回しながら、  
近くの空間のスキャンをしていきます。

<h4 id="outline_1__2_3_4">4. スキャン終了</h4>

![](images/2020-12-15_11.08.49-1024x567.png)

周辺をスキャンしながら歩きます。  
ある程度スキャンが出来たところで撮影を停止します。

<h4 id="outline_1__2_3_5">5.生成されたモデルが表示される</h4>

![](images/Untitled-14-1024x811.png)

生成されるメッシュはこのような形です。今まで歩いてきた場所がある程度再現されていることが分かります。

<h4 id="outline_1__2_3_6">5. テクスチャを設定</h4>

![](images/Untitled-15-1024x811.png)

<p>撮影直後はテクスチャ（色）の設定がされていない状態です。<br/>
1. アプリ下部のColorizeをタップ<br/>
2. Texture Mode → High Quality<br/>
の順で、テクスチャを設定していきます。<br/>
今回は、実験的にHigh Qualityのテクスチャを使用します。</p>

![](images/Untitled-16-1024x811.png)

テクスチャの設定は少し待つと完了します。  
これで、3Dモデルにテクスチャ（色）を設定できました。

<h4 id="outline_1__2_3_7">7.確認</h4>

![](images/aamaa2-1.gif)

生成した3Dモデルはこのままこのアプリ上で確認する事もできます。

<h4 id="outline_1__2_3_8">8. エクスポート</h4>

![](images/Untitled-3-1024x811.png)

現実世界をスキャンして3Dのモデルを作成することができました。  
これから、このモデルを使用して、ブラウザで動くモデルビューワーを作成します。  
まず、3Dモデルをエクスポートします。

<ol>
<li><code>Share</code>ボタンをタップ</li>
<li>OBJ形式を選択</li>
</ol>

この手順で3Dモデルをエクスポートします。  
エクスポートは、`AirDrop`等でパソコンに送信することができます。

OBJエクスポートをすると、この３つのファイルがエクスポートされます  
– textured\_output.mtl  
– textured\_output.obj  
– textured\_output.jpg

今回エクスポートをした 、OBJ形式は広く使われている形式なので、モデルの確認などはBlenderやSketchfabのようなサービスを使うことで確認や共有をすることもできます。  
今回は、ブラウザで動かせるモデルビューワとしてPlayCanvasを使用します。

<p><span id="more-520"></span></p>

<h2 id="outline_1__3">PlayCanvasを使用してブラウザで簡単なモデルビューワーを作成するf</h2>

3DモデルをPlayCanvasでモデルビューワーを作成し、  
ブラウザで共有できるようにしていきます。

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2020-12-15-18.53.55-1024x488.png)

こちらが、今回作成した成果物です。  
<https://playcanv.as/p/JrbB9QNR/>

<h4 id="outline_1__3_3_1">準備するもの</h4>

<ul>
<li>パソコン( Google Chrome )</li>
<li>PlayCanvasアカウント</li>
</ul>

<h4 id="outline_1__3_3_2">PlayCanvasとは</h4>

![](images/2020-12-15_16.24.45-1024x555.png)

PlayCanvasは、デスクトップとモバイルブラウザ向けに作られたWebGL/HTML5ゲームエンジンです。豊富な機能をそろえた3Dエンジンとクラウドホスティングされた開発環境およびツールセットを備えています。

公式サイト

<https://playcanvas.jp/>

ソースコード

<https://github.com/playcanvas/engine>

<h3 id="outline_1__3_4">アカウント登録 〜 モデルビューワー作成まで</h3>

<h4 id="outline_1__3_4_1">1. アカウント作成</h4>

PlayCanvasのアカウントを[こちら](https://playcanvas.jp/)から作成します。

新規登録は、  
– メールアドレス  
– Googleアカウント  
のどちらかを使い登録できます。

<h4 id="outline_1__3_4_2">2. 新規のプロジェクトを作成</h4>

![](images/Untitled-6-1024x489.png)

アカウント作成後には、PlayCanvasのホーム画面が表示されます。  
こちらから新規のプロジェクトを作成します。

<h4 id="outline_1__3_4_3">3.モデルビューワーのテンプレートを使ってプロジェクトを作成</h4>

![](images/Untitled-7-1024x664.png)

3Dモデルビューワーを作成するには、`Model Viewer Starter Kit`を選択します。  
こちらは、3Dのモデルビューワーを作るためのスクリプトが事前に入っているテンプレートです。  
他には  
– Blank Project  
– VR Starter Kit  
の２つがありますが、今回は`Model Viewer Starter Kit`を選択して、プロジェクト名を入力しCREATEをクリックします。

その後、プロジェクトの画面に入ります。

<h4 id="outline_1__3_4_4">4. モデルをインポート</h4>

![](images/Untitled-8-1024x630.png)

作成したプロジェクトにエクスポートした3Dモデル

<ul>
<li>textured_output.mtl</li>
<li>textured_output.obj</li>
<li>textured_output.jpg</li>
</ul>

この３つのファイルをPlayCanvasにドラッグ・アンド・ドロップをしてインポートします。  
これでPlayCanvasにモデルのインポートをすることができました。  
作成した、モデルの大きさによっては表示までに時間がかかる場合があります。

<h4 id="outline_1__3_4_5">5. シーン上に配置</h4>

![](images/Untitled-9-1024x630.png)

次に、現在表示されている3Dモデルを、箱状の3Dモデルから、  
自分のスキャンした3Dモデルに置き換えていきます。

<ol>
<li>画面上にある箱状の3Dモデルを選択</li>
<li>texture_outputをドラックアンドドロップ</li>
</ol>

これで、シーン上に3Dモデルを配置することができました。  
3Dモデルの配置に関してはこれで完了です。

<h4 id="outline_1__3_4_6">6. マテリアルを設定</h4>

このままではマテリアルにテクスチャが設定されていませんので設定していきます。

![](images/Untitled-10-1024x630.png)

<ol>
<li>画面上の<code>defaultMat</code>を選択</li>
<li><code>texutered_output.png</code>を<code>DIFFUSE</code>, <code>EMMISIVE</code>に設定</li>
</ol>

これで、テクスチャの設定をすることができました。

<h3 id="outline_1__3_5">作ったプロジェクトを共有する</h3>

ひととおりの設定が終わりました。  
![](images/faamaa2.gif)

PlayCanvasでは作成したゲームをウェブ上ですぐに公開できます。  
これから、作成したモデルビューワーを公開していきます。

<h4 id="outline_1__3_5_1">1. PUBLISH / DONWLOADをクリック</h4>

![](images/Untitled-11-1024x629.png)

<h4 id="outline_1__3_5_2">2. PUBLISH TO PLAYCANVASをクリック</h4>

![](images/Untitled-12-1024x632.png)

<h4 id="outline_1__3_5_3">3. 共有可能なURLが生成される</h4>

![](images/Untitled-13-1024x629.png)

PUBLISHが成功するとBUILDSに共有できるURLが生成されます。  
こちらを共有することで、第三者に完成したプロジェクトを公開できます。

成果物  
<https://playcanv.as/p/JrbB9QNR/?overlay=false>

このような形で共有することが出来ます。

<h3 id="outline_1__3_6">まとめ</h3>

iPhone 12 ProのLiDARスキャナを使って、3Dモデルを生成してみました。

`OBJ`で、エクスポートしたモデルは、10分のスキャンで`100MB`の容量がありました。これ以上、大きなもののスキャンをするとそのままモデルをウェブで使用するには少し工夫が必要そうです。

簡単に3Dモデルを作成をすることができるので、まだまだ色々な場所で利用が考えられそうです。
