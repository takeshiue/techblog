---
title: PlayCanvasを使って、150名以上の中高生が作成した3Dモデルを組み込んだドミノ倒しのプロジェクトを作りました。
published: '2022-12-15'
updated: '2024-11-30'
categories:
- 3dcg
- playcanvas
summary: はじめに GMOグローバルサイン・ホールディングス PlayCanvas推進室の羽賀(mxcn3)です。「前回の記事」を書いたあとから、まだ、ずっとVR関係にはまっております。業務では、ゲームエンジンPlayCanvasのコミュニティの運営や、テクニ
  […]
cover: images/thumbnail-3-768x432.png
thumbnail: images/thumbnail-3-375x211.png
legacy_images:
  wp_editor_md_a858c71eec11125b5ab0acc080730ed4.jpg: /wp-content/uploads/2022/11/wp_editor_md_a858c71eec11125b5ab0acc080730ed4.jpg
  スクリーンショット-2022-10-12-11.20.30-150x150.png: /wp-content/uploads/2022/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.20.30-150x150.png
  スクリーンショット-2022-10-12-11.20.17-150x150.png: /wp-content/uploads/2022/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.20.17-150x150.png
  スクリーンショット-2022-10-12-11.20.51-150x150.png: /wp-content/uploads/2022/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.20.51-150x150.png
  スクリーンショット-2022-10-12-11.21.36-150x150.png: /wp-content/uploads/2022/12/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.21.36-150x150.png
  構成-v2-1024x531.png: /wp-content/uploads/2022/12/%E6%A7%8B%E6%88%90-v2-1024x531.png
  wp_editor_md_6169de22d5bc3ac61fb6bf9f637dc8e4.jpg: /wp-content/uploads/2022/12/wp_editor_md_6169de22d5bc3ac61fb6bf9f637dc8e4.jpg
  wp_editor_md_1073552c97d63605fee29c95cb722199.jpg: /wp-content/uploads/2022/12/wp_editor_md_1073552c97d63605fee29c95cb722199.jpg
  17-300x240.png: /wp-content/uploads/2022/12/17-300x240.png
  04-300x240.png: /wp-content/uploads/2022/12/04-300x240.png
  16-300x240.png: /wp-content/uploads/2022/12/16-300x240.png
  2.開発画面-300x166.png: /wp-content/uploads/2022/12/2.%E9%96%8B%E7%99%BA%E7%94%BB%E9%9D%A2-300x166.png
  1.実行画面-300x168.png: /wp-content/uploads/2022/12/1.%E5%AE%9F%E8%A1%8C%E7%94%BB%E9%9D%A2-300x168.png
  domino-300x152.png: /wp-content/uploads/2022/12/domino-300x152.png
  1-150x150.png: /wp-content/uploads/2022/12/1-150x150.png
  2-150x150.png: /wp-content/uploads/2022/12/2-150x150.png
  wp_editor_md_7997c0c845bd8a2827a80f93ba86be4f.jpg: /wp-content/uploads/2022/12/wp_editor_md_7997c0c845bd8a2827a80f93ba86be4f.jpg
  map.gif: /wp-content/uploads/2022/12/map.gif
  wp_editor_md_2de3591c2b469d4ddc5029452b9e7d5a.jpg: /wp-content/uploads/2022/12/wp_editor_md_2de3591c2b469d4ddc5029452b9e7d5a.jpg
  models-1024x768.png: /wp-content/uploads/2022/12/models-1024x768.png
  wp_editor_md_f76c195ad5386bdd76ea4c3f7bf396b3.jpg: /wp-content/uploads/2022/12/wp_editor_md_f76c195ad5386bdd76ea4c3f7bf396b3.jpg
  イベントの前後-1024x574.png: /wp-content/uploads/2022/12/%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E5%89%8D%E5%BE%8C-1024x574.png
  thumbnail-3-768x432.png: /wp-content/uploads/2022/12/thumbnail-3-768x432.png
  thumbnail-3-375x211.png: /wp-content/uploads/2022/12/thumbnail-3-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> この記事について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> 作成したプロジェクトについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 概要</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 企画から制作からプロジェクトを作成するまでの流れ</a><ul class="outline__list outline__list-4"><li class="outline__item"><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_0_1"><span class="outline__number">2.1.0.1</span> VOXCELCANVASについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_1_0_2"><span class="outline__number">2.1.0.2</span> PLAYCANVASについて</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 事前準備</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> メンバー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> プロジェクトの準備</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2_1"><span class="outline__number">2.2.2.1</span> 1. 3Dデータの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2_2"><span class="outline__number">2.2.2.2</span> 2. PlayCanvasでの実装</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2_3"><span class="outline__number">2.2.2.3</span> 3. 見本・マニュアル時の準備</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_3"><span class="outline__number">2.2.3</span> アカウントの準備</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_4"><span class="outline__number">2.2.4</span> 備品について</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> イベント当日</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4_1"><span class="outline__number">3.2.4.1</span> 1. 3Dモデル作成体験について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4_2"><span class="outline__number">3.2.4.2</span> 2. ドミノ倒しについて</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> イベントを実施して</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> プロジェクトの実行方法</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> あとがき</a></li></ul></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングス PlayCanvas推進室の羽賀([mxcn3](https://twitter.com/mxcn3))です。「[前回の記事](/webxr-meta-quest2/)」を書いたあとから、まだ、ずっとVR関係にはまっております。業務では、ゲームエンジンPlayCanvasのコミュニティの運営や、テクニカルサポートをさせていただいております。また、今回のプロジェクトも業務の一環で携わらせていただきました。

<h3 id="outline_1__1_1">この記事について</h3>

10月5日・6日開催の[しものせき未来創造 jobフェア](http://job-fair.info/)に参加をさせていただきました。下関市内の中学生・高校生を対象にした職業体験のイベントです。実施についてレポートを含めて紹介させていただきます。出展の詳細については、弊社の「[ニュースリリース](https://www.gmogshd.com/news/info/221110_3398.html)」をご覧ください。

<h3 id="outline_1__1_2">作成したプロジェクトについて</h3>

下関市内を一周するドミノ倒しのフィールドに、総勢150名を超える中高生が自分で作った3Dモデルをドミノとして配置して作り上げたWebGL製のプロジェクトです。

[![](images/wp_editor_md_a858c71eec11125b5ab0acc080730ed4.jpg)](images/wp_editor_md_a858c71eec11125b5ab0acc080730ed4.jpg)

<div class="gallery galleryid-4158 gallery-columns-4 gallery-size-thumbnail" id="gallery-1"><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/%e3%82%b9%e3%82%af%e3%83%aa%e3%83%bc%e3%83%b3%e3%82%b7%e3%83%a7%e3%83%83%e3%83%88-2022-10-12-11-20-30/"><img alt="ドミノ倒しキャプチャ" class="attachment-thumbnail size-thumbnail" decoding="async" height="150" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.20.30-150x150.png" width="150"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/%e3%82%b9%e3%82%af%e3%83%aa%e3%83%bc%e3%83%b3%e3%82%b7%e3%83%a7%e3%83%83%e3%83%88-2022-10-12-11-20-17/"><img alt="" class="attachment-thumbnail size-thumbnail" decoding="async" height="150" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.20.17-150x150.png" width="150"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/%e3%82%b9%e3%82%af%e3%83%aa%e3%83%bc%e3%83%b3%e3%82%b7%e3%83%a7%e3%83%83%e3%83%88-2022-10-12-11-20-51/"><img alt="" class="attachment-thumbnail size-thumbnail" decoding="async" height="150" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.20.51-150x150.png" width="150"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/%e3%82%b9%e3%82%af%e3%83%aa%e3%83%bc%e3%83%b3%e3%82%b7%e3%83%a7%e3%83%83%e3%83%88-2022-10-12-11-21-36/"><img alt="" class="attachment-thumbnail size-thumbnail" decoding="async" height="150" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2022-10-12-11.21.36-150x150.png" width="150"/></a>
</dt></dl><br style="clear: both"/>
</div>

プロジェクトは[こちら](https://playcanv.as/e/p/J5S7SwTw)から体験できます。

<h2 id="outline_1__2">概要</h2>

今回出展させて頂いたイベントは海峡メッセ下関（山口県下関市）にて開催された、下関市の企業・団体を紹介する中学生向け職業体験イベントです。下関市内の企業が多く出展するイベントとなっており、市内のほとんどの中学校・中学生が参加するイベントでした。弊社では、3Dモデルを作り、それをゲームエンジンを利用するところまで体験頂くための内容を実施いたしました。

<h3 id="outline_1__2_1">企画から制作からプロジェクトを作成するまでの流れ</h3>

今回のイベントへの出展は、下関拠点のチームからなにか一緒に出来ることがないかと声をかけられたことがきっかけでした。その結果、今回は東京の拠点のチームと下関拠点のチームで協力をしてプロジェクトの作成から当日のイベント参加まで行いました。リモートワークや多拠点間の連携ということもあり、基本的には、全てオンライン約3ヶ月程の期間イベントの準備を進めました。

私たちの部署は、PlayCanvasという商材を販売している部署であり、PlayCanvasと職業体験を組み合わせた取り組みができないかという事で企画を進めました。イベントの特性上、ブースへの学生の滞在時間が10分〜30分程度ということだったので、プログラミングの学習というよりは体験に重きをおいた内容を考えました。

参加される学生のレベルなどにもバラツキがあるということを想定して、「VOXCELCANVAS」（弊社パートナーが作成したツール）というボクセルの3Dモデルを作成できるツールがちょうどイベントには向いているのではないかということでこちらと組み合わせてイベント企画をしました。内容として、3Dモデルを作る体験、それをゲームエンジンに取り込んで実際に動くところまでを見ていただく体験としました。

![](images/%E6%A7%8B%E6%88%90-v2-1024x531.png)

参加者の体験の流れ（企画段階）

<h5 id="outline_1__2_1_0_1">VOXCELCANVASについて</h5>

[VOXCELCANVAS](https://voxelcanvas.me/)はブラウザで動くボクセル作成が出来るウェブサービスです。マウス操作のみでボクセルの3Dモデルを作成できます。作成した3DモデルはOBJ形式などでエクスポートができます。

![](images/wp_editor_md_6169de22d5bc3ac61fb6bf9f637dc8e4.jpg)

<h5 id="outline_1__2_1_0_2">PLAYCANVASについて</h5>

[PlayCanvas](https://playcanvas.jp/)はゲームエンジンで、弊社が国内の代理店となっているウェブサービスです。今回はVOXELCANVASで作成したOBJ形式のフォーマットの3Dモデルをインポートして、それぞれの3Dモデルをドミノとしてステージ上に配置をし、作成したプロジェクトのホスティングまでを行っています。

![](images/wp_editor_md_1073552c97d63605fee29c95cb722199.jpg)

PlayCanvasについては本ブログに[いくつか記事](/category/playcanvas/)を書かせていただいております。興味がある方は合わせてご参照ください。

<h3 id="outline_1__2_2">事前準備</h3>

<h4 id="outline_1__2_2_1">メンバー</h4>

<ul>
<li>企画・各種調整 x 2名</li>
<li>フロントエンドエンジニア x 1名</li>
<li>デザイナー x 1名</li>
<li>テクニカルアーティスト(3Dモデラー) x 1名</li>
</ul>

私は、その中でフロントエンドのエンジニアとして、PlayCanvasでの実装を担当させていただきました。プロジェクトの準備については別のご担当いただいた方の内容も含んで紹介させていただきます。

<h4 id="outline_1__2_2_2">プロジェクトの準備</h4>

<h5 id="outline_1__2_2_2_1">1. 3Dデータの作成</h5>

今回のプロジェクトでは、企画を担当していた下関拠点メンバーから、「下関市の全ての中学校から学生が参加するというイベントなので、全ての学校を入れ込んだフィールドを作りたい」という要望がありました。、それを踏まえて、下関市内の名産品や下関市の中学校をモチーフにした3Dデータを作成しました。

<div class="gallery galleryid-4158 gallery-columns-3 gallery-size-medium" id="gallery-2"><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/attachment/17/"><img alt="" class="attachment-medium size-medium" decoding="async" height="240" src="images/17-300x240.png" width="300"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/attachment/04/"><img alt="" class="attachment-medium size-medium" decoding="async" height="240" src="images/04-300x240.png" width="300"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/attachment/16/"><img alt="" class="attachment-medium size-medium" decoding="async" height="240" src="images/16-300x240.png" width="300"/></a>
</dt></dl><br style="clear: both"/>
</div>

下関市をモチーフにした3Dモデルを作成

<h5 id="outline_1__2_2_2_2">2. PlayCanvasでの実装</h5>

<p>3Dモデルを作成の作成後は、PlayCanvasで上でドミノ倒しに加えてイベント会期中にモニターに映し出すための展示用の機能などを作成しています。<br/>
<div class="gallery galleryid-4158 gallery-columns-3 gallery-size-medium" id="gallery-3"><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/2-%e9%96%8b%e7%99%ba%e7%94%bb%e9%9d%a2/"><img alt="" class="attachment-medium size-medium" decoding="async" height="166" src="images/2.%E9%96%8B%E7%99%BA%E7%94%BB%E9%9D%A2-300x166.png" width="300"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/1-%e5%ae%9f%e8%a1%8c%e7%94%bb%e9%9d%a2/"><img alt="" class="attachment-medium size-medium" decoding="async" height="168" src="images/1.%E5%AE%9F%E8%A1%8C%E7%94%BB%E9%9D%A2-300x168.png" width="300"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/domino/"><img alt="" class="attachment-medium size-medium" decoding="async" height="152" src="images/domino-300x152.png" width="300"/></a>
</dt></dl><br style="clear: both"/>
</div>
<p align="center">
    PlayCanvasを利用してフィールドを作成
</p>
<h5 id="outline_1__2_2_2_3">3. 見本・マニュアル時の準備</h5>
<p>当日参加者の方が作成頂く見本のモデルを一部、VOXELCANVASを使用して作成しました。<br/>
また、ボクセルを作成する経験があるチームメンバーが少なかったため、チームメンバーに対してもツールの利用方法をロールプレイ形式で体験を実施しました。<br/>
<div class="gallery galleryid-4158 gallery-columns-2 gallery-size-thumbnail" id="gallery-4"><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/1-2/"><img alt="" class="attachment-thumbnail size-thumbnail" decoding="async" height="150" src="images/1-150x150.png" width="150"/></a>
</dt></dl><dl class="gallery-item">
<dt class="gallery-icon landscape">
<a href="https://tech.gmogshd.com/playcanvas-edu-shimonoseki/2-2/"><img alt="" class="attachment-thumbnail size-thumbnail" decoding="async" height="150" src="images/2-150x150.png" width="150"/></a>
</dt></dl><br style="clear: both"/>
</div>
<p align="center">
    VOXELCANVASで作成されたドミノの見本
</p>
<h4 id="outline_1__2_2_3">アカウントの準備</h4>
<p>事前に、VOXELCANVASのアカウントの作成および、PlayCanvasで、このプロジェクトのみアクセス権を持つユーザーを当日の会場のパソコンの台数分追加して同時編集できるように準備をしました。</p>
<p><a class="wp-editor-md-post-content-link" href="images/wp_editor_md_7997c0c845bd8a2827a80f93ba86be4f.jpg"><img alt="" decoding="async" src="images/wp_editor_md_7997c0c845bd8a2827a80f93ba86be4f.jpg"/></a></p>
<p align="center">
    一つのプロジェクトに対して11名のユーザーが編集可能になっている状態
</p>
<p>それぞれのユーザーがAdmin / Write / Readという権限に分かれており、権限を分けて開発が可能です。<br/>
また、このプロジェクトを複数ユーザーで同時に操作をした場合には、ユーザー1、ユーザー2それぞれの編集がリアルタイムに反映されます。</p>
<p align="center">
<img decoding="async" src="images/map.gif" width="600"/>
</p>
<p align="center">
    共同編集で開発した画面のキャプチャ(PlayCanvas)
</p>
<h4 id="outline_1__2_2_4">備品について</h4>
<p>会場にWi-Fiがないことが想定されたため、100GBまで試用できるのポケットWi-Fi、<br/>
パソコンは下記のスペックのパソコンを8台レンタルにて手配いたしました。</p>
<table>
<thead>
<tr>
<th>パソコンのスペック</th>
<th></th>
</tr>
</thead>
<tbody>
<tr>
<td>OS</td>
<td>Windows 10 Pro（64bit）</td>
</tr>
<tr>
<td>CPU</td>
<td>インテル Core i5-8265U 1.60GHz</td>
</tr>
<tr>
<td>メモリ</td>
<td>4 GB × 2</td>
</tr>
<tr>
<td>グラフィックアクセラレーター</td>
<td>Intel UHD Graphics 620（CPU内蔵）</td>
</tr>
<tr>
<td>ディスプレイ</td>
<td>15.6型ワイド</td>
</tr>
</tbody>
</table>
<h2 id="outline_1__3">イベント当日</h2>
<p>イベントについては、朝から夕方まで実施され、時間帯によっては、会場内の学生が600名以上の時間帯もあり、ブースに入れずお待ちいただくこともありました。</p>
<p align="center">
<img decoding="async" src="images/wp_editor_md_2de3591c2b469d4ddc5029452b9e7d5a.jpg" width="600px"/>
</p>
<p align="center">
イベント当日の風景
</p>
<h5 id="outline_1__3_2_4_1">1. 3Dモデル作成体験について</h5>
<p>ブースに来場いただいた学生の方には、3Dモデルを作る前にマニュアルを元に5分程度、操作の説明をさせていただいて、自由に3Dモデルの作成をいただきました。このようにブラウザ内でマウスを使用して自由に色を変えたり、モデルを変形させたりして3Dモデルを作成していただきました。</p>
<p align="center">
<div class="wp-video" style="width: 800px;"></div>
</p>
<p align="center">
    3Dモデル作りの体験(VOXELCANVAS)
</p>
<p align="center">
<img decoding="async" src="images/models-1024x768.png" width="600px"/>
</p>
<p align="center">
参加者の方が作成した3Dモデル（一部）
</p>
<h5 id="outline_1__3_2_4_2">2. ドミノ倒しについて</h5>
<p>作成した3Dモデルをドミノとしてフィールド上に配置をする際には、基本的にはスタッフがどこに配置をするかお聞きをして、フィールド上に配置をしました。多くの学生の方は、ご自身の通われている中学校の周りにドミノを配置されました。その際に、テクスチャやマテリアルといった言葉を既に知っている方も何名かいらっしゃいました。</p>
<p align="center">
<p><img decoding="async" src="images/wp_editor_md_f76c195ad5386bdd76ea4c3f7bf396b3.jpg" width="800px"/>
</p>
<p align="center">
  ドミノ倒しのプロジェクト(PlayCanvas)
</p>
<p>参加いただいた学生の方には、自宅などで遊んでいただけるようにプロジェクトのURLの二次元コードを含むパンフレットをお渡しいたしました。</p>
<h3 id="outline_1__3_3">イベントを実施して</h3>
<p>イベント終了後、集計をすると150個以上の3Dモデルが作成されました、見本となるような参考の3Dモデルを印刷したものを置いておりましたが、何も見ずに自分たちの想像で3Dモデルを作成されている方も何人もいらっしゃいました。</p>
<p>当初想定していた、ドミノの通り道以外にも好きなところに3Dモデルを配置した学生が多く、イベント会期後のプロジェクトはにぎやかになりました。</p>
<p align="center">
完成したPlayCanvasプロジェクト（キャプチャ）
</p>
<p align="center">
<img decoding="async" src="images/%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E5%89%8D%E5%BE%8C-1024x574.png" width="800px"/>
</p>
<p align="center">
イベント会期前・会期後の比較
</p>
<h4 id="outline_1__3_3_1">プロジェクトの実行方法</h4>
<p>このプロジェクトについてはURLにアクセス頂くことで体験ができます。</p>
<ol>
<li>プロジェクトについては、<a class="wp-editor-md-post-content-link" href="https://playcanv.as/e/p/J5S7SwTw">こちらのウェブページ</a>にアクセス</li>
<li>読み込み後、「スタートボタン」をクリック（タップ）してください。</li>
</ol>
<h3 id="outline_1__3_4">あとがき</h3>
<p>開催期間中には総勢150名を超える学生の方々にご参加いただき、3Dモデルの作成をしていただきました。</p>
<p>8台のパソコンで共同編集するという珍しいプロジェクトでしたが、定期的にバックアップを取っていたこともあり、特に問題なくプロジェクトを作成することができました。また、設備・環境についてもブラウザで3Dモデルを利用したプロジェクトですが、2日間Wi-Fiの利用量や、パソコンの動作については問題なくイベントが実施できました。</p>
<p>作成するのが早い方は10～15分程度で3Dモデルを作り終えましたが、中には30分～1時間程度時間を掛けて、滞在時間のギリギリまでこだわり抜いた3Dモデルを作っている方もいらっしゃいました。ほとんどの方が初めて触るツールでも簡単な説明をしただけで触ることができていることに驚きました。多くの学生の方々から「楽しかった」という感想をいただき、また保護者の方からも「子どもはパソコンを初めて触ったが、すぐに使いこなしていて驚いた。新しい一面が発見できた」という嬉しいお声をいただきました。</p>
<p>この記事を見ていただいて、このような取り組みに興味を持っていただいた方などがいらっしゃいましたら、お問い合わせもしくは、何か、ご質問や不明点などがありましたら<a class="wp-editor-md-post-content-link" href="https://twitter.com/mxcn3">@mxcn3</a>へご連絡お願いいたします。</p>
</p></p></p>
