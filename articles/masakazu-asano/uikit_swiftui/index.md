---
title: UIKitとSwiftUI、どちらから学習するべきか
published: '2021-12-23'
updated: '2024-11-28'
categories:
- mobile
summary: こんにちは、GMOグローバルサイン・ホールディングスCTO室の井上です。日頃iOSの開発に近いことに携わらさせていただいています。今回の記事では、iOSアプリ開発をこれから始めたいとなった時に必ずぶつかる問題である「UIKitとSwiftUI、どち
  […]
cover: images/top_1844-768x432.png
thumbnail: images/top_1844-375x211.png
legacy_images:
  CleanShot-2021-12-24-at-04.42.05@2x-1024x534.png: /wp-content/uploads/2021/12/CleanShot-2021-12-24-at-04.42.05%402x-1024x534.png
  ChartBinariesUsingSwift-1024x691.png: /wp-content/uploads/2021/12/ChartBinariesUsingSwift-1024x691.png
  top_1844-768x432.png: /wp-content/uploads/2024/11/top_1844-768x432.png
  top_1844-375x211.png: /wp-content/uploads/2024/11/top_1844-375x211.png
---

こんにちは、GMOグローバルサイン・ホールディングスCTO室の井上です。日頃iOSの開発に近いことに携わらさせていただいています。今回の記事では、iOSアプリ開発をこれから始めたいとなった時に必ずぶつかる問題である「UIKitとSwiftUI、どちらから学習するべきか」について考察してみたいと思います。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 背景</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> UIKitとSwiftUIの比較</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> UIKit</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> SwiftUI</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> SwiftUIのメリット・デメリット</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1"><span class="outline__number">2.3.1</span> メリット</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_2"><span class="outline__number">2.3.2</span> デメリット</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> SwiftUIコード内でUIKitを使用する方法</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> SwiftUIの利用状況</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 実運用サービスから見るSwiftUIの利用状況</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> クックパッド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_2"><span class="outline__number">3.1.2</span> Appify</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> エンジニア求人数から見るSwiftUIの利用状況</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> iOSビルトインアプリから見るSwiftUIの利用状況</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> まとめ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 参考資料</a></li></ul>
</div>

<h2 id="outline_1__1">背景</h2>

現在、iOSフレームワークにはUIKitとSwiftUIの2つの選択肢があります。初心者がiOSアプリ開発を始める際にどちらにするか選択を迫られます。実際この問題に関してのブログ記事やTwitter投稿がたくさんあり議論されています。

<h2 id="outline_1__2">UIKitとSwiftUIの比較</h2>

UIKitとSwiftUIとはどのようなもので、どんな特徴があるのでしょうか。以下がそれぞれの概要になります。

<h3 id="outline_1__2_1">UIKit</h3>

<ul>
<li>UIの記述にStoryboard/XIB（xmlファイル）を利用<br/>
コードのみの実装も可能だがコード量が増える</li>
<li>APIが豊富で使える機能が多い</li>
<li>長い歴史があり、iOS12以前にも対応</li>
</ul>

<h3 id="outline_1__2_2">SwiftUI</h3>

<ul>
<li>UIを宣言的に記述する</li>
<li>プレビュー機能がある</li>
<li>iOS13以降でしか使用できない</li>
</ul>

<h3 id="outline_1__2_3">SwiftUIのメリット・デメリット</h3>

<h4 id="outline_1__2_3_1">メリット</h4>

<ul>
<li>プレビュー機能があるので都度ビルドの必要がない</li>
<li>宣言的UIなのでコード量が少ない</li>
<li>xmlファイル（Storyboard/XIB）の管理が必要ない</li>
</ul>

<h4 id="outline_1__2_3_2">デメリット</h4>

<ul>
<li>iOS13以降でしか使用できない</li>
<li>UIKitにある機能で使用できないものがある</li>
<li>2019年にリリースされたため、情報やサンプルコードが少ない</li>
</ul>

<h3 id="outline_1__2_4">SwiftUIコード内でUIKitを使用する方法</h3>

前述の通り、UIKitでは実装できるのに、SwiftUIでは対応するAPIが提供されていない機能があります。対処方法として、UIKitのコードをSwiftUI内で使用するためのラッパーとして[UIViewRepresentable](https://developer.apple.com/documentation/swiftui/uiviewrepresentable)が提供されています。逆にSwiftUIのコードをUIKit内で使用したい場合は[UIHostingController](https://developer.apple.com/documentation/swiftui/uihostingcontroller)を使用します。

<h2 id="outline_1__3">SwiftUIの利用状況</h2>

2019年にリリースされて2年経つSwiftUIですが、現在どれくらい利用されているのでしょうか。いくつかの視点から探ってみたいと思います。

<h3 id="outline_1__3_1">実運用サービスから見るSwiftUIの利用状況</h3>

まずは実際に運用されているアプリでSwiftUIを使用している例を紹介します。

<h4 id="outline_1__3_1_1">クックパッド</h4>

料理レシピ共有サービスのクックパッドはiOSアプリ内の買い物機能にSiwftUIを利用していることを[ブログで公開](https://techlife.cookpad.com/entry/2021/01/18/kaimono-swift-ui#%E5%AE%9F%E3%81%AF-SwiftUI-%E3%81%A7%E4%BD%9C%E3%82%89%E3%82%8C%E3%81%A6%E3%81%84%E3%82%8B)しています。 [採用ページ](https://cookpad.wd3.myworkdayjobs.com/ja-JP/jobs/job/-/iOS_R-000766-28)でもSwiftUIがわかるエンジニアを募集していることが分かります。

<h4 id="outline_1__3_1_2">Appify</h4>

ノーコードアプリ開発プラットフォームのAppifyは全てのiOSアプリ開発をSwiftUIで行なっていることを[明言](https://twitter.com/yuzushioh/status/1329621649918889989)しています。

![](images/CleanShot-2021-12-24-at-04.42.05%402x-1024x534.png)

国内の2例だけですが、著名なアプリでも実際にSwiftUIが使用されていることが分かります。

<h3 id="outline_1__3_2">エンジニア求人数から見るSwiftUIの利用状況</h3>

次にエンジニアの求人件数を見てみましょう。求人サイトIndeed内で募集されている数字を調べます。UIKitとSwiftUIでそれぞれ検索をかけた結果が以下のとおりです。

**Indeed アメリカ版**  
– UIKit 546件  
– SwiftUI 415件

**Indeed 日本版**  
– UIKit 183件  
– SwiftUI 55件

アメリカ、日本共に、まだUIKitの求人数のほうが多いもののSwiftUIも着実に増えているのがわかります。SwiftUIを使用している企業は思ったよりも多いのかもしれません。

<h3 id="outline_1__3_3">iOSビルトインアプリから見るSwiftUIの利用状況</h3>

iOSに元から付属しているビルトインアプリのバイナリの数量からSwiftUIの利用状況を推察している[ブログ](https://blog.timac.org/2021/1219-state-of-swift-and-swiftui-ios15/)があります。こちらを参考しますと2021年9月にリリースされたiOS15では着実にSwiftUIが増加していることがわかります。Apple内でもSwiftUIへの移行が着実に進んでおり、この傾向は今後も加速することが予想されます。

![](images/ChartBinariesUsingSwift-1024x691.png)

<h2 id="outline_1__4">まとめ</h2>

リリースから2年が経ち、SwiftUIの利用は着実に進んでいるものの、完全移行にはまだしばらくかかりそうです。  
　「UIKitとSwiftUI、どちらから学習するべきか」との問いへの答えですが、前章までの考察と、紹介しきれていないブログ記事やTwitter等の議論をまとめると以下のことが言えそうです。

<ul>
<li>デモ用途等の簡単なアプリを早く作りたい場合はSwiftUIのみで実装できる</li>
<li>複雑な機能を実装したい場合や、iOS12以前の多くのユーザーを獲得したい場合はUIKitを利用する必要がある</li>
<li>大規模開発に携わる場合や本格的にiOSデベロッパーとしてキャリアを築きたい場合はUIKitを学ぶ必要がある</li>
<li>いずれのフレームワークも言語としてSwiftを使用しているのでSwiftの習得が必須。Swift初心者は簡単にアプリが作れるSwiftUIを選択してSwiftに慣れるのがおすすめ</li>
</ul>

今回の考察は以上になります。  
最後まで読んでいただきありがとうございました。

<h2 id="outline_1__5">参考資料</h2>

[**Answering the big question: should you learn SwiftUI, UIKit, or both?** by *Paul Hudson*](https://www.hackingwithswift.com/quick-start/swiftui/answering-the-big-question-should-you-learn-swiftui-uikit-or-both)  
[**Learning Apple’s SwiftUI or UIKit: Which One Is Right for You Right Now?** by *Juan Pablo Claude*](https://bignerdranch.com/blog/learning-apples-swiftui-or-uikit-which-one-is-right-for-you-right-now/)  
[**Should I learn UIKit or SwiftUI** by *Sarun*](https://sarunw.com/posts/should-i-learn-uikit-or-swiftui/)
