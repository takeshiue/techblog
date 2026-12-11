---
title: 3D Gaussian Splattingに対応したScaniverseから.PLYファイルをWebにインポートしビュワーとして共有してみた
published: '2024-05-10'
updated: '2024-10-29'
categories:
- 3dcg
- playcanvas
summary: はじめに こんにちは。GMOグローバルサイン・ホールディングスの城戸(@sutobu000)です。 CREやビジュアルシステムの研究開発、インハウスでの映像制作・配信業務を担当しています。 今回は3Dスキャナーアプリ「Scaniverse」でスキャン
  […]
cover: images/thumbnail-fhd-min-768x432.png
thumbnail: images/thumbnail-fhd-min-375x211.png
legacy_images:
  onetech-scaniverse-01-min-472x1024.png: /wp-content/uploads/2024/03/onetech-scaniverse-01-min-472x1024.png
  onetech-scaniverse-02-min-472x1024.png: /wp-content/uploads/2024/03/onetech-scaniverse-02-min-472x1024.png
  onetech-scaniverse-03-min.png: /wp-content/uploads/2024/03/onetech-scaniverse-03-min.png
  onetech-scaniverse-04-min.png: /wp-content/uploads/2024/03/onetech-scaniverse-04-min.png
  onetech-scaniverse-05-min.png: /wp-content/uploads/2024/03/onetech-scaniverse-05-min.png
  onetech-scaniverse-06-min.png: /wp-content/uploads/2024/03/onetech-scaniverse-06-min.png
  onetech-scaniverse-07-min.png: /wp-content/uploads/2024/03/onetech-scaniverse-07-min.png
  onetech-scaniverse-ss01-min.gif: /wp-content/uploads/2024/03/onetech-scaniverse-ss01-min.gif
  onetech-scaniverse-08-min-1024x612.png: /wp-content/uploads/2024/03/onetech-scaniverse-08-min-1024x612.png
  onetech-scaniverse-09-min-1024x612.png: /wp-content/uploads/2024/03/onetech-scaniverse-09-min-1024x612.png
  onetech-scaniverse-10-min-1024x576.png: /wp-content/uploads/2024/03/onetech-scaniverse-10-min-1024x576.png
  onetech-scaniverse-11.png: /wp-content/uploads/2024/03/onetech-scaniverse-11.png
  onetech-scaniverse-12.png: /wp-content/uploads/2024/03/onetech-scaniverse-12.png
  onetech-scaniverse-pc01-1024x474.png: /wp-content/uploads/2024/03/onetech-scaniverse-pc01-1024x474.png
  onetech-scaniverse-pc02-1024x326.png: /wp-content/uploads/2024/03/onetech-scaniverse-pc02-1024x326.png
  onetech-scaniverse-pc04-min.gif: /wp-content/uploads/2024/03/onetech-scaniverse-pc04-min.gif
  onetech-scaniverse-pc05-min.gif: /wp-content/uploads/2024/03/onetech-scaniverse-pc05-min.gif
  onetech-scaniverse-pc06.png: /wp-content/uploads/2024/03/onetech-scaniverse-pc06.png
  onetech-scaniverse-pc07-1024x586.png: /wp-content/uploads/2024/03/onetech-scaniverse-pc07-1024x586.png
  thumbnail-fhd-min-768x432.png: /wp-content/uploads/2024/03/thumbnail-fhd-min-768x432.png
  thumbnail-fhd-min-375x211.png: /wp-content/uploads/2024/03/thumbnail-fhd-min-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Scaniverseについて</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 3D Gaussian Splattingについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 準備</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> スマホを使って3Dモデルを生成します</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> アプリをインストールする</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> スキャンを始める</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> SuperSplatでエクスポートしたPLYファイルを整形する</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> SuperSplatで整形する</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> PlayCanvasでPLYファイルをWeb上で閲覧できるようにする</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> PLYファイルをインポートする</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> PlayCanvasサーバーに公開する</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。GMOグローバルサイン・ホールディングスの城戸([@sutobu000](https://twitter.com/sutobu000 "@sutobu000"))です。  
CREやビジュアルシステムの研究開発、インハウスでの映像制作・配信業務を担当しています。

今回は3Dスキャナーアプリ「**Scaniverse**」でスキャンした3D Gaussian SplattingをWebにインポートして誰でも閲覧できるように共有するまで紹介します。

<h2 id="outline_1__2">Scaniverseについて</h2>

公式サイト: <https://scaniverse.com/>

Scaniverseは、iOSデバイス向けの3Dスキャナーアプリです。  
スマホで手軽にリアルな3Dモデルを作成できる一方、LiDARセンサーを使った高精細なスキャンも可能でした。そして今回3.0にバージョンアップされてから、LiDARセンサーがなくても3D Gaussian Splattingによる3Dスキャンが可能になりました。

また、スキャンしたデータはOBJなど3Dモデルデータのファイル形式でエクスポートできましたが、3D Gaussian Splattingでスキャンしたデータを.PLYファイルでエクスポートすることもできます。

<h3 id="outline_1__2_1">3D Gaussian Splattingについて</h3>

3D Gaussian Splattingとは、3Dのポイント（点）データを綺麗にレンダリングする手法です。  
通常、点を描くと穴が空いたりギザギザになったりすることがあるので、代わりに点をぼやっと広がる形、ガウス関数に基づく形に変えます。これによりそれぞれの点が周りに影響を与える範囲を持つことになり、点と点の間が自然につながって見えるようになります。最終的にレンダリングされる画像ではエイリアシングなどの問題を最小限に抑えた滑らかな画像となります。

この技術はScaniverse以外のアプリでも活用されており、[LumaAI](https://lumalabs.ai/)でも利用することが可能です。  
今回Scaniverseが今までのアプリと異なる点として実装したのが、ローカル3D Gaussian Splattingです。

LumaAIなどの他アプリでは、通常3D Gaussian Splattingの処理を実行するためにクラウド上のサーバーへデータをアップロードして処理を行う必要がありました。これは処理するデータ量が大きく、サーバー内でGPUによる処理を実行する必要があるため、この処理が不可欠でした。

しかし、Scaniverseはクラウド上のサーバーを使わず、ローカルで3D Gaussian Splattingの処理を実現しました。これにより、ネットワークに左右されずにローカルでレンダリング処理を実行することが可能になりました。現代のスマートフォンの性能の高さからローカル処理を実現できたようです。  
ネット環境不要でレンダリングできるようになったのは画期的と思います。

今回はこのScaniverseのローカル3D Gaussian Splattingを使ってPLYファイルを生成し、PlayCanvasを使ってWeb上で共有を行ってみたいと思います。

<h2 id="outline_1__3">準備</h2>

<ul>
<li>スマートフォン(今回はiPhone15 Pro)</li>
<li>PlayCanvas(PlayCanvasログイン必要)
<ul>
<li>Model Viewer テンプレート(新規プロジェクト作成時にテンプレート選択)</li>
<li><a class="wp-editor-md-post-content-link" href="https://playcanvas.com/supersplat/editor">Super Splat</a></li>
</ul>
</li>
</ul>

<h2 id="outline_1__4">スマホを使って3Dモデルを生成します</h2>

早速3D Gaussian Splattingに対応したScaniverseを使って3Dモデルを生成します。

<h3 id="outline_1__4_1">アプリをインストールする</h3>

まだScaniverseをインストールしていない場合は、以下のリンクからインストールしてください。

<https://apps.apple.com/us/app/scaniverse-3d-scanner/id1541433223>

<h3 id="outline_1__4_2">スキャンを始める</h3>

下部のボタンからスキャンを始めます。

![](images/onetech-scaniverse-01-min-472x1024.png)

SplatかMeshを選択することができます。  
今回はSplatを選択し、スキャンを始めましょう。

![](images/onetech-scaniverse-02-min-472x1024.png)

スキャンを始めたら、被写体の周りを高い角度、低い角度から撮影します。  
上下にスマホを動かしながら被写体の周りを横に移動してスキャンすると良いかもしれません。

![](images/onetech-scaniverse-03-min.png)

スキャンを終えると、Splatの処理を実行するか下書きで保存するか選べます。  
「Process Splat」を選択して処理を実行します。

![](images/onetech-scaniverse-04-min.png)

処理を終えると保存することができます。「Enhance」でもう一度処理をやり直してより良い結果を作成します。  
また、スキャンしたRAWデータを保存することも選択することができます。

![](images/onetech-scaniverse-05-min.png)

Shareを押して、「Export Model」を選択します。

![](images/onetech-scaniverse-06-min.png)

記事投稿時ではPLYファイルのみエクスポートすることが可能です。  
これをエクスポートしてPlayCanvasに使用する準備をします。

![](images/onetech-scaniverse-07-min.png)

<h2 id="outline_1__5">SuperSplatでエクスポートしたPLYファイルを整形する</h2>

エクスポートしたPLYファイルをそのまま使用することもできますが、余分な点群も読み込んでしまいます。  
今回はスキャンした棚にフォーカスして点群を整形します。

整形に使うのは、PlayCanvasのアプリケーションである、[SuperSplat](https://playcanvas.com/supersplat/editor)です。  
これは点群データを編集することができるアプリであり、編集したデータをPLYファイルでエクスポートすることもできます。

![](images/onetech-scaniverse-ss01-min.gif)

<h3 id="outline_1__5_1">SuperSplatで整形する</h3>

先ほどScaniverseでエクスポートしたPLYファイルをドラッグ&ドロップでインポート。

すると、大きな球体が表示されます。

![](images/onetech-scaniverse-08-min-1024x612.png)

この球体の中にスキャンしたオブジェクトの点群があります。

球体となっていたのが環境マップの役割を成しているようですが、このまま使用するには点群のデータ量が多くなってしまうので不要な点群を削除し整形する処理を行います。

![](images/onetech-scaniverse-09-min-1024x612.png)

点群を選択するには、左のツールにあるSELECTIONから「RECT」「BRUSH」で点群を選択することができます。  
青色の点群は選択していない状態を表しており、黄色の点群は選択した状態を表しています。

![](images/onetech-scaniverse-10-min-1024x576.png)

点群を選択する項目を簡単に説明します。

<ul>
<li>SELECTION
<ul>
<li>Rect: 長方形ツールで点群を選択</li>
<li>Brush: ブラシツールで点群を選択</li>
<li>All: すべての点群を選択</li>
<li>None: すべての点群の選択を解除</li>
<li>Invert: 点群の選択状態を反転</li>
</ul>
</li>
<li>MODIFY
<ul>
<li>Delete Selected Splats: 選択した点群を削除</li>
<li>Reset Splats: 編集した点群を初期に戻す</li>
<li>Undo: 一つ前の処理に戻す(Ctrl+Z または Cmd+Z)</li>
<li>Redo: 一つ先の処理に進める(Ctrl+Shift+Z または Cmd+Shift+Z)</li>
</ul>
</li>
</ul>

![](images/onetech-scaniverse-11.png)

主な使い方としては、RectやBrushで点群を選択して「Delete Selected Splats」で削除します。  
今回は棚だけの点群を使用したいので、棚を選択し、Invertで反転させて余分な点群を削除しています。

点群を編集したら、「EXPORT TO」のパネルからPLYファイルをエクスポートします。  
「Compressed Ply File」を選択すると、PLYファイルを1/4ほどにデータサイズを圧縮してエクスポートすることができます。(圧縮サイズの詳細についてはこちらを[参照](https://support.playcanvas.jp/hc/ja/articles/26147337230617))

![](images/onetech-scaniverse-12.png)

<h2 id="outline_1__6">PlayCanvasでPLYファイルをWeb上で閲覧できるようにする</h2>

PlayCanvasは、ウェブブラウザ上で動作するゲームエンジンであり、同時にオンライン開発環境でもあります。ユーザーが直接ブラウザ内でリアルタイムのコラボレーションを行いながら、インタラクティブな3Dアプリケーションやゲームを開発できるツールセットを提供します。

今回使用するオンラインエディターはPLYファイルに対応しており、インポートするだけで3Dシーン内で扱えるアセットになります。これを使用して先ほど編集したPLYファイルをインポートします。

<h3 id="outline_1__6_1">PLYファイルをインポートする</h3>

PlayCanvasにログインし、新規プロジェクトから「Model Viewer」テンプレートでプロジェクトを作成します。  
PlayCanvasアカウント作成については[こちらを参照ください](https://youtu.be/9PJWwnonH7k?si=zXp7ZMyfW055plGg)

![](images/onetech-scaniverse-pc01-1024x474.png)

新規プロジェクトを作成したらプロジェクトのEditorへ遷移します。

Editor画面へ遷移したら、下部のASSETSにエクスポートしたPLYファイルをインポートします。  
ロードが終えるとインポートが完了します。

本記事では比較のため該当のファイルをインポートしました。

<ul>
<li>Scaniverse~.cleaned.ply       : SuperSplatで編集したファイル</li>
<li>Scaniverse~.compressed.ply : SuperSplatで編集し圧縮したファイル</li>
<li>Scaniverse~.ply                    : 編集する前のファイル</li>
</ul>

不要な点群を編集したものと比較しても1/2になっているのがわかります。  
また、圧縮をすると34.1MBから2.34MBになりWebでも扱えるレベルのデータサイズになりました。

![](images/onetech-scaniverse-pc02-1024x326.png)

今回は圧縮したファイルを使用します。  
ASSETSからファイルを上部シーンへドラッグ&ドロップすると配置されます。

SuperSplatで編集済みのデータが表示されるはずです。  
表示を確認できたら、Launchでモデルビュワーとしても確認してみます。

![](images/onetech-scaniverse-pc04-min.gif)

マウス操作で3D Gaussian Splattingのデータを三次元で見れることが確認できました。

<h3 id="outline_1__6_2">PlayCanvasサーバーに公開する</h3>

これをPlayCanvasをログインしなくてもURLだけで共有できるように、PlayCanvasのサーバーへ公開します。  
これはユーザーが作成したゲームやアプリケーションを簡単に公開するための機能です。この機能を使用することで、自分の作品をWeb上でシェアすることができます。

![](images/onetech-scaniverse-pc05-min.gif)

左のツールバーにある「Publish/Download」から公開を行います。

![](images/onetech-scaniverse-pc06.png)

BUILDSモーダルが表示され、「PUBLISH TO PLAYCANVAS」を選択し、PlayCanvasのサーバーへアップロードを行います。  
すると、BUILDSモーダルの上部にURLが発行されます。

![](images/onetech-scaniverse-pc07-1024x586.png)

今回発行されたURLは <https://playcanv.as/p/9TdLZTo1/> です。  
これはPlayCanvasアカウントを持っていないユーザーでも閲覧可能な公開されたURLになります。

<h2 id="outline_1__7">まとめ</h2>

今回はScaniverseのローカル3D Gaussian Splattingを使ってPLYファイルをエクスポートしてWebで共有まで行いました。

Gaussian Splattingの処理をローカルのスマホから行えるようになったことはとても敷居を下げたものと思います。　　  
LumaAIなど他のアプリもクラウドサーバーのよる処理で行い、時間がかかりますが精度の高い結果を出力してくれます。

LiDARセンサーやGPUのサーバーがなくてもGaussian Splattingが体験できるので、ぜひLiDARのないスマホでも体験してみてください。

また、PLYファイルのサイズは今回スキャンしたものでも60MBほどの大きさになるため扱いが難しくなりますが、SuperSplatで必要な点群に編集し、圧縮ことで3MBまで小さくすることができます。ひと工夫は必要ですが、これによりWebでも扱えるレベルに持っていくことができました。

3Dスキャンは盛り上がっている分野のため、これからの進展に注目です。
