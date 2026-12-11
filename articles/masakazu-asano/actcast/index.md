---
title: RaspberryPiにActcastをインストールしてAIカメラを試す
published: '2021-03-17'
updated: '2021-03-17'
categories:
- iot
summary: はじめに GMOグローバルサイン・ホールディングス、CTO室でIoTの研究開発をしているringoです。最近は緊急事態宣言ということで外に飲みに行くことも減ったので、自宅でカクテル作りにはまっています。 さて、今回の記事はActcastの紹介と実際に
  […]
cover: images/ogp-768x403.png
thumbnail: images/ogp-375x197.png
legacy_images:
  6q0tLGbP.jpg-small.jpg: /wp-content/uploads/2021/03/6q0tLGbP.jpg-small.jpg
  スクリーンショット-2021-03-15-16.01.51.png: /wp-content/uploads/2021/03/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-03-15-16.01.51.png
  actcastwriter.jpg: /wp-content/uploads/2021/03/actcastwriter.jpg
  03PyIOG-.jpg-small.jpg: /wp-content/uploads/2021/03/03PyIOG-.jpg-small.jpg
  device1.png: /wp-content/uploads/2021/03/device1.png
  hookbin-1024x706.png: /wp-content/uploads/2021/03/hookbin-1024x706.png
  ogp-768x403.png: /wp-content/uploads/2021/03/ogp-768x403.png
  ogp-375x197.png: /wp-content/uploads/2021/03/ogp-375x197.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Actcastとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Actcastのチュートリアル</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 用意するもの</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> デバイスの追加</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> microSDへの書き込み</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> Actcastの起動</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> Actの作成</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> ImageNet Classification (Free)</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> Pedestrian Counter (Free)</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> Castの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 終わりに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 参考</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングス、CTO室でIoTの研究開発をしているringoです。最近は緊急事態宣言ということで外に飲みに行くことも減ったので、自宅でカクテル作りにはまっています。

さて、今回の記事はActcastの紹介と実際にチュートリアルを試したレポートになります。  
ここ数年でAIによる画像認識技術の向上は目覚ましいものがあります。ほんの数年前までは研究レベルだったものが実際に製品に組み込まれていたりと身近に感じることが多いです。  
論文や学会誌などを読んでいて、この技術があればこんなことできそうだな！と思ったことはありませんか？私はよくあります。でも実際にやりたいことを実現するためには乗り越えないといけないハードルが多く、手軽に実験するのは難しかったりします。こういった問題の解決策の一つにIdein株式会社のActcastというサービスがあります。

<h2 id="outline_1__2">Actcastとは</h2>

<blockquote><p>
  Actcast とは、エッジコンピューティングによって、高度なAI解析を利用したIoTシステムを手軽に安価に構築できる 開発者向け Platform as a Service (PaaS) です。
</p></blockquote>

[Product| Idein inc.](https://idein.jp/ja/product)

<div class="youtube"></div>

画像認識という重たい処理を小型のシングルボードコンピュータであるRaspberryPiでこの速度で処理できるのは凄いです。ActcastではRaspberryPi上で動作する学習モデルの配布と、デバイスを管理するためのダッシュボードやmicroSD書き込み用のソフト（Actcast Writer）を提供しています。  
今回はRaspberryPi ZeroWにActcastをインストールして簡単なデモアプリを動かしたいと思います。

<h2 id="outline_1__3">Actcastのチュートリアル</h2>

本記事では[Getting Started with Actcast](https://actcast.io/docs/ja/GettingStarted/)にしたがってActcastで通知アプリを作成します。

<h3 id="outline_1__3_1">用意するもの</h3>

![ラズパイzero](images/6q0tLGbP.jpg-small.jpg)

<ul>
<li>Actcastへの登録</li>
<li>RaspberryPi Zero W</li>
<li>microSD</li>
<li>Raspberry Pi カメラモジュール V2</li>
</ul>

その他にもモニタに表示する場合はモニタとケーブルを用意してください。

<h3 id="outline_1__3_2">デバイスの追加</h3>

Actcastへの登録は[Actcast](https://actcast.io/)からできます。  
登録が完了しログインするとダッシュボードが表示されます。  
まずはデバイスの追加のために、左のメニューからDevicesを選択します。

![Add device](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-03-15-16.01.51.png)

認証が有効な期間を設定しプロビジョニングトークンを発行します。  
Actcastのアカウントとラズパイの接続はトークンを発行して行うため、表示されたトークンをメモしておきます。

<h3 id="outline_1__3_3">microSDへの書き込み</h3>

ActcastにはActcast Writerと言われる専用の書き込みソフトが用意されているのでAdd Deviceの画面でダウンロードします。  
ここで先ほど発行したトークンを入力します。トークンのほかにwifiのSSID、パスワード、デバイス名を入力しmicroSDを選択して書き込みます。

![actcastwriter](images/actcastwriter.jpg)

write successと表示されると書き込み完了です。

<h3 id="outline_1__3_4">Actcastの起動</h3>

![actcast1](images/03PyIOG-.jpg-small.jpg)

初回起動時はActcastのインストールが始まるのでしばらく待ちます。  
インストールに成功しwifiに繋がると自動的にプロビジョニングされます。  
ここまで手順通りに進むとActcastのダッシュボードのデバイス画面からラズパイが追加されていることが確認できます。

![actcast2](images/device1.png)

Updateのアイコンが表示されているのでクリックすると自動的にアップデートが始まります。

<h2 id="outline_1__4">Actの作成</h2>

Actcastではデバイス上で実行され、デバイスに様々な振舞いをさせるソフトウェアを[Act](https://actcast.io/docs/ja/GettingStarted/Act/)と呼びます。  
想定されるユースケースに合わせたActが用意されています。Demoのカテゴリにいくつか無料で試せるActが用意されているのでインストールします。  
せっかくなのでいくつか試してみます。

<h3 id="outline_1__4_1">ImageNet Classification (Free)</h3>

チュートリアルにしたがってImageNet ClassificationのActを作成します。  
デバイスの画面から作成したActを選択すると自動的にラズパイにActがインストールされます。

動かしている様子をご覧ください。

<div class="wp-video" style="width: 1140px;"></div>

4fps前後で動作して、マウスやバナナといった分かりやすいものは高い確率を表示していることが確認できます。  
ちなみにラズパイ3b+だと15fpsぐらいで動作しました。

<h3 id="outline_1__4_2">Pedestrian Counter (Free)</h3>

このActは指定したライン↑を通過した人数を数えるActになります。  
こちらは無料版でデータを送ることはできませんが、Actの機能を試すことはできます。  
先ほどと同じようにActを追加し、デバイスにActを割り当てると自動的にラズパイにインストールされます。

<div class="wp-video" style="width: 500px;"></div>

ラインを人が通り過ぎると画面の上に表示されたカウンタの数字が増えていることが確認できます。  
Freeで使えそうなら有料版でサービス構築してみてね。といった使い方を想定しているように感じます。価格設定も安いので気軽に試せそうです。

<h2 id="outline_1__5">Castの作成</h2>

Cast とは Act から届いたデータをインターネット上のサービスに送信する仕組みです。Actで得られた結果に対して、トリガーを設定することでアクションを起こすことができます。

webhookの送り先はhookbinを使用します。  
トリガーはデフォルトのままで送り先のURLと送るデータの形式を入力してCastを作成します。  
比較的認識率が高かったマグカップを映して、hookbinを確認してみると、

![hookbin](images/hookbin-1024x706.png)

検出された物体と認識率が送信されています。  
ImageNet Classificationのデフォルトのしきい値は90%以上となっていますが、うまく認識しなかったため70%にしきい値を変更して行いました。  
Actのログの確認はDevices -> Device Detailes -> Act -> Show Act Logから確認することもできます。

今回はチュートリアルにしたがってhookbinを使用しましたが、他のサービスと連携することで手軽に様々な応用の効くアプリケーションができそうです。

<h2 id="outline_1__6">終わりに</h2>

ActcastのチュートリアルにしたがっていくつかのActとCastによるイベントの送信を行いました。  
感想になりますが、画像認識を使ったアプリケーションを構築するときに必要な、AIモデルやOTA(Over The Air)アップデート、デバイス管理のダッシュボードがひと通り揃っているため、プログラムが書けない人でも組み合わせてアプリケーションが作成できるのはいいと思いました。  
ここで紹介したこと以外にも開発者向け機能として、Actcastアプリケーションを開発するためのツールが配布されています。開発したモデルをActcast上で公開することもできます。

AI x IoTアプリケーション開発にActcastという選択肢を考えてみるのもいいかもしれませんね。

<h2 id="outline_1__7">参考</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://idein.jp/ja/">Idein株式会社</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://actcast.io/docs/">Actcast Documents</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://prtimes.jp/main/html/rd/p/000000016.000026271.html">ActcastパートナーにエッジAIソースコードの無償提供を開始 </a></li>
</ul>
