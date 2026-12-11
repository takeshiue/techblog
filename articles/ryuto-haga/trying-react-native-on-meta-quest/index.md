---
title: 【React Native】Meta Quest向けVRアプリを Expoで作れるようになったので試してみた。
published: '2026-03-11'
updated: '2026-03-11'
categories:
- frontend
- xr
summary: GMOグローバルサイン・ホールディングス CTO室 所属のはが（@mxcn3）です。以前の記事では、「Meta Questのカメラ映像をブラウザで利用する」方法を紹介しました。 今回は、2026年2月に発表された
  React Native の Met […]
cover: images/thunbnails-768x432.png
thumbnail: images/thunbnails-375x211.png
legacy_images:
  スクリーンショット-2026-03-06-2.51.43-1024x589.png: /wp-content/uploads/2026/03/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-03-06-2.51.43-1024x589.png
  ecpo01-1024x678.png: /wp-content/uploads/2026/03/ecpo01-1024x678.png
  Group-18-1024x666.png: /wp-content/uploads/2026/03/Group-18-1024x666.png
  Group-19-1024x666.png: /wp-content/uploads/2026/03/Group-19-1024x666.png
  0101-1024x576.webp: /wp-content/uploads/2026/03/0101-1024x576.webp
  thunbnails-768x432.png: /wp-content/uploads/2026/03/thunbnails-768x432.png
  thunbnails-375x211.png: /wp-content/uploads/2026/03/thunbnails-375x211.png
---

GMOグローバルサイン・ホールディングス CTO室 所属のはが（[@mxcn3](https://x.com/mxcn3)）です。  
以前の記事では、「[Meta Questのカメラ映像をブラウザで利用する](/webxr-camera-api/)」方法を紹介しました。

今回は、2026年2月に発表された React Native の Meta Quest 公式対応 を実際に試してみました。以前はReact Nativeを利用してアプリケーションの開発をしていたので、今回の公式サポート開始のニュースを見て気になって試してみました。結論から言うと、Expo Go を Meta Quest にインストールして `expo start` するだけで、いつもの React Native 開発とほぼ同じ感覚でアプリの動作確認ができました。

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> React Native が Meta Quest に対応した背景</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 検証環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 事前準備</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 空のプロジェクトの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> Meta Questの実機で確認をする</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> QRコードの生成 ( PC )</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> QRコードの読み取り ( Meta Quest )</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> アプリケーションの起動</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> まとめ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 参考リンク</a></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1">React Native が Meta Quest に対応した背景</h2>

2025年の React Conf で発表され、2026年2月24日の[公式ブログ](https://reactnative.dev/blog/2026/02/24/react-native-comes-to-meta-quest)で Meta Quest デバイスへの対応の詳細が公開されました。Meta Quest は Meta Horizon OS という Android ベースの OS で動作しています。つまり既存の React Native の Android ツールチェーンやビルドシステムがほぼそのまま使えるということです。特別な VR フレームワークを導入する必要はなく、expo-horizon-core というプラグインを追加するだけで Quest 固有の設定が適用されるようです。

<h2 class="wp-block-heading" id="outline_1__2">検証環境</h2>

今回の検証で使用した環境は以下の通りです。

<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>項目</th><th>内容</th></tr></thead><tbody><tr><td>OS</td><td>Windows 11</td></tr><tr><td>Node.js</td><td>22.17.0</td></tr><tr><td>Expo SDK</td><td>54</td></tr><tr><td>React Native</td><td>0.81.5</td></tr><tr><td>expo-horizon-core</td><td>1.0.7</td></tr><tr><td>対象デバイス</td><td>Meta Quest 3 (v2.1)</td></tr></tbody></table></figure>

<h2 class="wp-block-heading" id="outline_1__3">事前準備</h2>

まず、[Meta Horizon Store の Expo Go ページ](https://www.meta.com/ja-jp/experiences/expo-go/25322546364000780/) から Expo Go をインストールします。リンクをタップするだけでストアページに飛べるので、そのまま「入手する」を押すだけです。あとは PC 側で `npx expo start` を実行し、Quest の Expo Go で QR コードをスキャンするだけ。コードを変更すればライブリロードで即反映されます。

<figure class="wp-block-image"><img alt="Expo Go ストアページ" decoding="async" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-03-06-2.51.43-1024x589.png"/></figure>

<h2 class="wp-block-heading" id="outline_1__4">空のプロジェクトの作成</h2>

Expo の blank テンプレートでプロジェクトを作成します。

<pre class="wp-block-code"><code>npx create-expo-app@latest my-quest-app # テンプレートからアプリケーションを作成
cd my-quest-app # アプリケーションのディレクトリに移動
npm install # 依存パッケージをインストール</code></pre>

<h2 class="wp-block-heading" id="outline_1__5">Meta Questの実機で確認をする</h2>

<h3 class="wp-block-heading" id="outline_1__5_1">QRコードの生成 ( PC )</h3>

下記のコマンドで開発用のアプリケーションを起動します。

<pre class="wp-block-code"><code>npx expo start # 開発サーバーの起動</code></pre>

<figure class="wp-block-image"><img alt="expo start の実行画面" decoding="async" src="images/ecpo01-1024x678.png"/></figure>

<h3 class="wp-block-heading" id="outline_1__5_2">QRコードの読み取り ( Meta Quest )</h3>

<figure class="wp-block-image"><img alt="QRコード読み取り手順1" decoding="async" src="images/Group-18-1024x666.png"/></figure>

<h3 class="wp-block-heading" id="outline_1__5_3">アプリケーションの起動</h3>

<figure class="wp-block-image"><img alt="QRコード読み取り手順2" decoding="async" src="images/Group-19-1024x666.png"/></figure>

手順をまとめると、たったこれだけです。

<ol class="wp-block-list">
<li><a href="https://www.meta.com/ja-jp/experiences/expo-go/25322546364000780/">Expo Go</a> を Quest にインストール</li>
<li>PC で <code>npx expo start</code> を実行</li>
<li>Quest の Expo Go で QR コードをスキャン</li>
</ol>

Web 開発に近い感覚で Questで動くアプリを開発できるのは、かなり快適でした。実際に Todo アプリを作って Quest 上で動かしてみたところ、コントローラーを使ってボタン操作できることも確認できました。

ただし、**VR 空間内に表示される 2D アプリ** という形式です。Quest の目の前にパネルが浮いている状態で、没入感のあるイマーシブな VR 体験ではありませんでした。そこで、イマーシブな体験を実現するために **WebXR** を組み合わせられないかと考えました。

「WebXR Report」のページを確認したところ、スクリーンショットの通り、すべて未対応でした。

<figure class="wp-block-image"><img alt="WebXR サポート状況" decoding="async" src="images/0101-1024x576.webp"/></figure>

React Native + WebView の組み合わせでイマーシブな WebXR 体験を実現することは、現時点ではできないということがわかりました。WebXR を使いたい場合は、Quest のネイティブブラウザ（Meta Quest Browser）から直接アクセスする必要があります。

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__6">まとめ</h2>

React Native の Meta Quest 対応を試してみた結果、Expo Go のおかげで導入のハードルは非常に低いことがわかりました。

<ul class="wp-block-list">
<li><strong>Expo Go をインストールして <code>expo start</code> するだけ</strong>で、Quest 上で即座に動作確認ができる</li>
<li>React Native の通常の開発フローがそのまま使え、<strong>ライブリロードも動作する</strong></li>
<li>ただし現時点では <strong>2D パネル表示であり、イマーシブな VR 体験ではない</strong></li>
<li>WebXR で没入体験を実現しようとしたが、<strong>WebViewer 環境では WebXR が動作しなかった</strong></li>
</ul>

React Native でモバイルアプリを開発している方にとって、Quest 対応は既存の知識をそのまま活かせる VR 開発への入り口として最適だと感じました。ご質問や不明点がありましたら、お気軽に [X: @mxcn3](https://x.com/mxcn3) までご連絡ください。

<hr class="wp-block-separator has-alpha-channel-opacity"/>

<h2 class="wp-block-heading" id="outline_1__7">参考リンク</h2>

<ul class="wp-block-list">
<li><a href="https://reactnative.dev/blog/2026/02/24/react-native-comes-to-meta-quest">React Native Comes to Meta Quest（公式ブログ）</a></li>
<li><a href="https://www.meta.com/ja-jp/experiences/expo-go/25322546364000780/">Expo Go – Meta Horizon Store</a></li>
<li><a href="https://github.com/software-mansion-labs/expo-horizon/blob/main/expo-horizon-core/README.md">expo-horizon-core GitHub</a></li>
</ul>
