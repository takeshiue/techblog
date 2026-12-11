---
title: 社内イベント用にウェブ展示会場を作ってみた
published: '2021-03-01'
updated: '2024-06-27'
categories:
- 3dcg
- playcanvas
summary: はじめに GMOグローバルサイン・ホールディングス PlayCanvas推進室の羽賀(mxcn3)です。最近は、VR空間でのフルトラッキングに興味があります。そろそろ機器が欲しくなってきております。 私の所属する部署は、PlayCanvasというWe
  […]
cover: images/1av-768x451.png
thumbnail: images/1av-375x220.png
legacy_images:
  スクリーンショット-2021-03-01-1.37.35-1024x644.png: /wp-content/uploads/2021/03/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-03-01-1.37.35-1024x644.png
  wp_editor_md_a5aa4d3228374f2f40abeb25b90bfa95.jpg: /wp-content/uploads/2021/02/wp_editor_md_a5aa4d3228374f2f40abeb25b90bfa95.jpg
  wp_editor_md_1fc767852b53eb7c79b5f14936ff99f0.jpg: /wp-content/uploads/2021/02/wp_editor_md_1fc767852b53eb7c79b5f14936ff99f0.jpg
  wp_editor_md_2f50552a8d3f43bfd6b059f5add592c8.jpg: /wp-content/uploads/2021/02/wp_editor_md_2f50552a8d3f43bfd6b059f5add592c8.jpg
  スクリーンショット-2021-02-26-22.03.43-1024x664.png: /wp-content/uploads/2021/02/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-02-26-22.03.43-1024x664.png
  実装の流れ-1024x585.png: /wp-content/uploads/2021/02/%E5%AE%9F%E8%A3%85%E3%81%AE%E6%B5%81%E3%82%8C-1024x585.png
  wp_editor_md_436118d33f55d16a8b84ef8dc452b887.jpg: /wp-content/uploads/2021/02/wp_editor_md_436118d33f55d16a8b84ef8dc452b887.jpg
  1av-768x451.png: /wp-content/uploads/2021/02/1av-768x451.png
  1av-375x220.png: /wp-content/uploads/2021/02/1av-375x220.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 作成した展示会場について</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1_1"><span class="outline__number">1.1.1</span> ※操作方法</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_1_2"><span class="outline__number">1.1.2</span> 展示会場URL</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 社内イベント１ヶ月前に展示会場を制作することが決まる</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_1"><span class="outline__number">2.1.1</span> スケジュール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_2"><span class="outline__number">2.1.2</span> 社内イベント、本番までに行ったこと</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 1. モックの作成して企画の共有</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 2. ブース見本を作成し各商材の担当者から素材をもらう</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1"><span class="outline__number">2.3.1</span> ブース完成図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_2"><span class="outline__number">2.3.2</span> ブースタイプ毎の完成図</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 3.ウェブ展示会場の実装</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_1"><span class="outline__number">2.4.1</span> 制作にあたった人数</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_2"><span class="outline__number">2.4.2</span> PlayCanvasとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4_3"><span class="outline__number">2.4.3</span> PlayCanvas Editorについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> 実装の流れ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_6"><span class="outline__number">2.6</span> 展示会場を作成してみて</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_6_1"><span class="outline__number">2.6.1</span> Google Analyticsのイベント測定について</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_7"><span class="outline__number">2.7</span> あとがき</a></li></ul></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングス PlayCanvas推進室の羽賀([mxcn3](https://twitter.com/mxcn3))です。最近は、VR空間でのフルトラッキングに興味があります。そろそろ機器が欲しくなってきております。

私の所属する部署は、PlayCanvasというWebGLベースのゲームエンジンの販売・サポートを行っております。それに加えPhotonというネットワークエンジンの販売も行っております。

2020年12月に社内イベントがありました。  
本日は、その中の出し物の一環として、弊社が取り扱っている商材を展示するウェブ展示会場を作った時の実装までの流れを紹介します。

<h3 id="outline_1__1_1">作成した展示会場について</h3>

まず、作成したウェブで動く展示会場はこちらです。

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-03-01-1.37.35-1024x644.png)

<h4 id="outline_1__1_1_1">※操作方法</h4>

<ul>
<li>キャラクター移動 キーボード(WASD)</li>
<li>視点移動 マウス(ドラッグ)</li>
</ul>

<h4 id="outline_1__1_1_2"><strong>展示会場URL</strong></h4>

<https://playcanv.as/p/LDjCvGKZ/?overlay=false>

Webブラウザから体験いただけます。

※社内で公開したものから一部変更が加えられております

<h2 id="outline_1__2">社内イベント１ヶ月前に展示会場を制作することが決まる</h2>

11月中旬にチーム内で作る方針が決まりました。大まかなスケジュールはこのような流れで企画〜制作が決まりました。

<h4 id="outline_1__2_1_1">スケジュール</h4>

<ul>
<li>11月 中旬 チーム内で社内イベントに展示会場を作成することが決まる。社内イベントの運営の方へ展示会場の話を持ちかけ、必要な諸情報を整理して各社各部門に協力を依頼する。</li>
<li>11月 下旬 チャットツールにウェブ展示会用のチャンネルが作成された。</li>
<li>12月 上旬 展示会場の仕様が固まり、各展示ブースの情報が届き始める。</li>
<li>12月 中旬 社内イベント開催（本番)</li>
</ul>

<h4 id="outline_1__2_1_2">社内イベント、本番までに行ったこと</h4>

<ol>
<li>モックの作成して企画の共有</li>
<li>ブース見本を作成し各商材の担当者から素材をもらう</li>
<li>ウェブ展示会場の実装</li>
</ol>

<h3 id="outline_1__2_2">1. モックの作成して企画の共有</h3>

ウェブ展示会場を提供をしたいと、社内の運営の方に提案しました。この段階では、自分の担当をしている商材のブースが入った展示会場のデモを企画として、社内にお見せをしました。

[![](images/wp_editor_md_a5aa4d3228374f2f40abeb25b90bfa95.jpg)](images/wp_editor_md_a5aa4d3228374f2f40abeb25b90bfa95.jpg)

このようなデモを運営の方へお見せしたところ、快く承諾をいただき１２月中旬のイベントに展示会場を作成することが決まりました。

<h3 id="outline_1__2_3">2. ブース見本を作成し各商材の担当者から素材をもらう</h3>

展示ブースを作成するために各商材の担当者の方から商材の情報をいただく必要が出てきました。

各商材の担当者の方へは、イメージを沸かせていただくように事前にブース単体のデモを作成してこのような画像を作成いたしました。

<h4 id="outline_1__2_3_1">ブース完成図</h4>

[![](images/wp_editor_md_1fc767852b53eb7c79b5f14936ff99f0.jpg)](images/wp_editor_md_1fc767852b53eb7c79b5f14936ff99f0.jpg)

<h4 id="outline_1__2_3_2">ブースタイプ毎の完成図</h4>

[![](images/wp_editor_md_2f50552a8d3f43bfd6b059f5add592c8.jpg)](images/wp_editor_md_2f50552a8d3f43bfd6b059f5add592c8.jpg)

このような形でブースの形状を複数用意して、商材の担当者の方に希望するブースを送信してもらいました。

<h3 id="outline_1__2_4">3.ウェブ展示会場の実装</h3>

<h4 id="outline_1__2_4_1">制作にあたった人数</h4>

<ul>
<li>フロントエンドエンジニア(PlayCanvasを使用した展示会場の作成 / HTML, CSS ) 2名</li>
<li>テクニカルアーティスト（各ブースの3Dモデリング /  全体の調整 ) 1名</li>
</ul>

12月上旬に各展示ブースの素材の確定, 12月中旬に本番というスケジュールの中で、頂いた素材の情報を元に各商材のブースをPlayCanvasにて作成しました。

<h4 id="outline_1__2_4_2">PlayCanvasとは</h4>

<blockquote><p>
  PlayCanvasは、デスクトップとモバイルブラウザ向けに作られたWebGL/HTML5ゲームエンジンです。豊富な機能を揃えた3Dエンジンとクラウドホスティングされた開発環境およびツールセットを備えています。<br/>
  http://playcanvas.jp/
</p></blockquote>

<h4 id="outline_1__2_4_3">PlayCanvas Editorについて</h4>

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-02-26-22.03.43-1024x664.png)

PlayCanvas EditorはPlayCanvasを開発する際に使用するものでFBX, OBJなどの形式の3Dデータを読み込むことができ、リアルタイムで編集が同期されるエディタが特徴です。

展示会場作成についてはPlayCanvasのチュートリアルがあります。こちらのチュートリアルのプロジェクトを元にして実装を始めました。

[PlayCanvasを使ってブラウザ上で動くオンラインの展示会場を作ろう！](https://support.playcanvas.jp/hc/ja/sections/360011154354 "PlayCanvasを使ってブラウザ上で動くオンラインの展示会場を作ろう！")

<h3 id="outline_1__2_5">実装の流れ</h3>

![](images/%E5%AE%9F%E8%A3%85%E3%81%AE%E6%B5%81%E3%82%8C-1024x585.png)  
PlayCanvasでの実装方法ですが、今回はこのような役割でテクニカルアーティスト、エンジニアの作業分担を行いました。

<ol>
<li>各展示ブースごとにシーンを作成</li>
<li>メインシーンに作成した展示ブース配置</li>
</ol>

実装については、事前にチュートリアルのプロジェクトがあったこと、素材の用意までがスムーズに行ったことで無事に期限内に作成する事ができました。

<h3 id="outline_1__2_6">展示会場を作成してみて</h3>

[![](images/wp_editor_md_436118d33f55d16a8b84ef8dc452b887.jpg)](images/wp_editor_md_436118d33f55d16a8b84ef8dc452b887.jpg)

イベント期間中、Google Analyticsのを使用して、展示会場の効果測定を行いました。

今回は上の図の順位は、Google Analyticsで計測したブースごとの訪問数の順位です。ユーザーの行動は、黄色い丸の開始位置からユーザー行動を開始します。その後、別の場所に訪れたタイミングでイベントの測定をしております。

開始位置から、左側のPhotonへ進んで行く方が一番多い事がわかりました。遠くにあるブースと、開始時に後ろ側にあるブースの訪問率はかなり悪くなることがわかりました。

<h4 id="outline_1__2_6_1">Google Analyticsのイベント測定について</h4>

Google Analyticsの`gtag.js`を使用することでJavaScriptでのような関数を実行をすることで、イベント測定ができます。

<pre><code class="line-numbers"> gtag('event', 'visited', {'visited': "ブース名"});
</code></pre>

[Google アナリティクスのイベントを測定する](https://developers.google.com/analytics/devguides/collection/gtagjs/events?hl=ja "Google アナリティクスのイベントを測定する")

<h3 id="outline_1__2_7">あとがき</h3>

場所ごとの訪問数がわかるなどオンラインならではの効果測定ができました。

企画から実装までが１ヶ月程でしたが、チーム、社内の方の協力もあり、イベントの一部として展示会場を提供することができました。

技術のことに触れられていませんが、今回紹介しましたPlayCanvasについては、前回、私が書かせていただいた記事で紹介させていただいておりますので、もし、興味がありましたらこちらの記事もご覧ください。

[iPhoneのLiDARスキャナとPlayCanvasを使って、手軽に3Dモデルを作ってブラウザで動かしてみた。](/playcanvas-lidar-scanner/ "iPhoneのLiDARスキャナとPlayCanvasを使って、手軽に3Dモデルを作ってブラウザで動かしてみた。")

まだまだ、オンラインの展示会場制作の記事はインターネットであまり見かけないため、もし、オンラインの展示会場の作成を考えている方がおりましたら一つの参考としていただければ幸いです。
