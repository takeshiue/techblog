---
title: M5Paperでデジタルモノクロフォトフレームを作る（前編）
published: '2021-11-09'
updated: '2021-11-09'
categories:
- iot
summary: はじめに こんにちは。CTO室のringoです。電子ペーパーが搭載されたガジェットであるM5Paperを使ってフォトフレームを作成したことについて書きます。 簡単に実装できると思っていたのですが、Google
  Drive APIを使用するところで手間 […]
cover: images/1636344708301-768x576.jpg
thumbnail: images/1636344708301-375x281.jpg
legacy_images:
  1636344708301-1024x768.jpg: /wp-content/uploads/2021/12/1636344708301-1024x768.jpg
  m5photopaper1.png: /wp-content/uploads/2021/12/m5photopaper1.png
  1636344708301-768x576.jpg: /wp-content/uploads/2021/12/1636344708301-768x576.jpg
  1636344708301-375x281.jpg: /wp-content/uploads/2021/12/1636344708301-375x281.jpg
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> M5Paper</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> フォトペーパー概要</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_1"><span class="outline__number">3.0.1</span> SDカードに保存した画像を表示する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_2"><span class="outline__number">3.0.2</span> WiFi経由でサーバーから画像取得して表示する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_3"><span class="outline__number">3.0.3</span> スマホから直接M5Paperに送信する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_4"><span class="outline__number">3.0.4</span> ESP32のFlashに直接書き込む</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> プロトタイプを作る</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。CTO室のringoです。電子ペーパーが搭載されたガジェットであるM5Paperを使ってフォトフレームを作成したことについて書きます。  
簡単に実装できると思っていたのですが、Google Drive APIを使用するところで手間取ってしまい記事が長くなったので前後編に分けました。今回はwebサーバーから画像をダウンロードしてM5Paperで表示するところまでを説明します。  
部屋に設置して、勝手に変化したり動いたりするインテリアが好きなので、スマホからお気に入りの画像を送信して、時間が立つと自動的に次の画像へと更新されるのが理想です。  
M5Paperはモノクロ16段階調の表現が可能なので、どのように描画されるかも気になります。

<h2 id="outline_1__2">M5Paper</h2>

ESP32が搭載された電子ペーパーです。スイッチサイエンスさんで買うことができます。  
[M5Paper V1.1](https://www.switch-science.com/catalog/7359/)  
タッチセンサで操作可能で、デフォルトで書き込まれているプログラムでもある程度遊ぶことができます。

![](images/1636344708301-1024x768.jpg)  
左はiPhone8、右がM5Paperです。  
サイズ感的にはiPhone8より少し小さくて軽いです。  
Twitterで[M5paper](https://twitter.com/search?q=m5paper&src=typed_query)で検索をかけるといろいろな人の工作を見ることができて参考になります。  
自分でカスタマイズ可能なkindleみたいで色々できそうです。  
書き換えたら電源を落としても表示が残り続けるので、消費電力が少なくてすむという電子ペーパーの利点と、WiFiモジュール搭載のESP32マイコンの特徴を合わせると定期的にデータを送受信して画面を更新するアプリケーションにM5Paperは向いてそうです。

<h2 id="outline_1__3">フォトペーパー概要</h2>

「実生活で使える」というのを目標にしたいと思います。理由としては、買ったはいいけどサンプルプログラムを書き込んで以降、埃かぶって部屋の隅に放置されるのを避けたいからです。そうならないために何が必要か考えたときに使いやすさが大事だと考えました。

M5Paperに画像を転送する方法としては

<ul>
<li>SDカードに保存した画像を表示する</li>
<li>WiFi経由でサーバーから画像取得して表示する</li>
<li>スマホから直接M5Paperに送信する。WiFi or Bluetooth？</li>
<li>ESP32のFlashに直接書き込む</li>
</ul>

他にも方法はあると思いますが、ざっくり分けるとこんな感じだと思います。  
それぞれシチュエーションや開発を考慮してもう少し考えてみます。

<h4 id="outline_1__3_0_1">SDカードに保存した画像を表示する</h4>

SDカードに保存して表示するのはシンプルだけど、画像を更新するたびにSDカードに画像を入れるのは面倒な気がします。

<h4 id="outline_1__3_0_2">WiFi経由でサーバーから画像取得して表示する</h4>

WiFi経由だとサーバー側をどうするかについて考えなければなりません。  
自分でサーバーを用意するのもいいですが、GoogleDriveやDropboxなどと連携すればスマホから直接アップロードした画像をM5Paperが自動でダウンロードして表示できそうな気がします。  
シチュエーションを考えると、外出先で画像をアップロードしておいて帰宅したら反映されてるとか、遠方に住んでる家族にフォトフレーム経由のコミュニケーションをするとか活用方法が思い浮かびます。

<h4 id="outline_1__3_0_3">スマホから直接M5Paperに送信する</h4>

家庭内で使用する分にはスマホから直接M5Paperにアップロードするのが楽かもしれません。  
方法としては、M5Paper自身をサーバーにしてスマホからアップロードすることもできなくはないと思います。ですが、サーバーとして常に待機させておくのは低消費電力なフォトフレームとは逆になってしまいます。

<h4 id="outline_1__3_0_4">ESP32のFlashに直接書き込む</h4>

Flashに直接書き込む方法は、画像を更新するたびにPCと接続して書き込まなければなりません。スマホから直接書き込むのも不可能ではないと思うのですが、実装するのが大変そうです。

悩んだ結果、今回はGoogleDriveにスマホから画像をアップロードし、定期的、または手動でDriveの更新を確認する方法にしました。

![](images/m5photopaper1.png)

理由としては

<ul>
<li>普段からGoogleDriveを使用している。</li>
<li>自分でサーバーを用意する必要がない</li>
<li>GoogleDriveのAPIをESP32から使ってみたかった</li>
</ul>

などの理由です。

<h2 id="outline_1__4">プロトタイプを作る</h2>

いきなりGoogleDriveと接続して画像を表示しても良かったのですが、M5PaperのサンプルにURLから画像を取得して表示するプログラムがありました。  
[DISPLAY\_URL\_JPG.ino](https://github.com/m5stack/M5EPD/blob/main/examples/Basics/DISPLAY_URL_JPG/DISPLAY_URL_JPG.ino)  
ソースコードを見るとHttpClientとjpgDecodeがラップされています。これでも良さそうですが最終的にはAPIを叩いて画像データをダウンロードしたいのでそのまま使うことはできません。  
ただ、プロトタイプを作成し、フォトペーパーの雰囲気を掴むには十分です。  
というわけでプロトタイプとして画像をスライドショーにして表示するプログラムを作成します。  
開発環境はVSCodeとPlatformIOを使用しています。  
参考：[M5PaperのFactoryTest書込み手順メモ](https://qiita.com/Nabeshin/items/197d1e864d195f4c9edd)

<pre><code class="language-c line-numbers">#include &lt;string.h&gt;
#include &lt;M5EPD.h&gt;
#include &lt;WiFi.h&gt;

M5EPD_Canvas canvas(&amp;M5.EPD);

String host = "http://192.168.xxx.xxx/images/:8080/";
String url[9] = {"img01.jpg", "img02.jpg", "img03.jpg", "img04.jpg", "img05.jpg", "img06.jpg", "img07.jpg", "img08.jpg", "img09.jpg"};

void setup()
{
    M5.begin();
    M5.EPD.SetRotation(90);
    M5.EPD.Clear(true);
    WiFi.begin("Your SSID", "Your Password");

    while (WiFi.status() != WL_CONNECTED)
    {
        delay(500);
        Serial.print(".");
    }
    int i = 0;
    while (1)
    {
        canvas.createCanvas(540, 960);
        canvas.setTextSize(3);
        canvas.drawJpgUrl(host + url[i]);
        canvas.pushCanvas(0, 0, UPDATE_MODE_GC16);
        i++;
        if (i == 9)
            i = 0;
        delay(5000);
    }
}

void loop()
{
}

</code></pre>

画像のパスを配列として格納しておき、ループの中でdrawJpgUrlを呼び出しているシンプルなプログラムです。  
プログラムをloopの中に書くとエラーでM5Paperが再起動してしまうのでsetupの中でwhile文作って動かしています。  
画像は適当にwebサーバーを用意し、リサイズした画像を配置しておきます。

<div class="wp-video" style="width: 540px;"></div>

動画用に切り替わる時間を短くしてますがいい感じです。思ったよりキレイに表示されて満足です。  
モノクロの画像を用意する必要があると思っていたのですが、フルカラーの画像をいい感じに変換して表示してくれるみたいです。  
少し白色が暗いですが解像度はフォトフレームとして使用するには申し分なさそうです。16階調なのでグラデーションがある画像よりコントラストが強めのパキっとした画像のほうが映えるのかなとも思います。元写真部として今後M5Paperで映える加工など試してみたいところです。

<h2 id="outline_1__5">おわりに</h2>

プロトタイプのおかげでなんとなく完成形は見えてきました。  
今の方法だとスマホでリサイズした画像をPCに転送して、さらにwebサーバーに配置しています。また、プログラムに画像のURIをハードコートしているので毎回ビルドする必要があります。  
このままでは画像の更新が手間で放置される可能性大です。  
そこで次回の記事ではGoogle Driveから画像を取得することについて書きたいと思います。  
お読みいただきありがとうございました。
