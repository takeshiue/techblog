---
title: FIDOの紹介及びYubiKeyを利用したU2F認証の設定
published: '2021-01-21'
updated: '2024-11-27'
categories:
- security
summary: はじめに GMOグローバルサイン・ホールディングスCTO室で研究開発をしている井上です。 今ブログでは認証技術仕様のFIDOと、FIDOを簡単に試すことができる外部セキュリティキーのYubiKeyに関して紹介します。
  　仕事でもプライベートでもアカウ […]
cover: images/iStock-600409626-768x432.png
thumbnail: images/iStock-600409626-375x211.png
legacy_images:
  Screen-Shot-2020-06-30-at-8.11.50-AM.png: /wp-content/uploads/2021/01/Screen-Shot-2020-06-30-at-8.11.50-AM.png
  FIDO2-Graphic-v2.png: /wp-content/uploads/2021/01/FIDO2-Graphic-v2.png
  51kq8MNKW1L._AC_SL1000_-300x262.jpg: /wp-content/uploads/2021/01/51kq8MNKW1L._AC_SL1000_-300x262.jpg
  1-scaled.gif: /wp-content/uploads/2021/01/1-scaled.gif
  2.gif: /wp-content/uploads/2021/01/2.gif
  3.gif: /wp-content/uploads/2021/01/3.gif
  4.png: /wp-content/uploads/2021/01/4.png
  iStock-600409626-768x432.png: /wp-content/uploads/2021/01/iStock-600409626-768x432.png
  iStock-600409626-375x211.png: /wp-content/uploads/2021/01/iStock-600409626-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> FIDOとは</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> FIDOアライアンスについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> FIDO仕様</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> UAF</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> U2F</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> FIDO2仕様</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_1"><span class="outline__number">2.3.1</span> WebAuthn</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3_2"><span class="outline__number">2.3.2</span> CTAP</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> YubiKeyを使用してFIDO U2F認証する</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> YubiKey</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> Googleアカウントの2要素認証設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_2"><span class="outline__number">3.1.2</span> Googleアカウントの2要素認証ログイン</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 今後のFIDOの展望</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 終わりに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 参考資料</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスCTO室で研究開発をしている井上です。  
今ブログでは認証技術仕様のFIDOと、FIDOを簡単に試すことができる外部セキュリティキーのYubiKeyに関して紹介します。  
　仕事でもプライベートでもアカウントのユーザー認証があるWebサービスを使用することが多いのでないでしょうか。現在、ユーザー認証はパスワードを使用するものが大半です。しかし、パスワード認証には様々なリスクや運用面での課題が指摘されています。フィッシング被害やパスワード忘れ等、トラブルが起こる可能性は常にあります。パスワード認証につきまとう様々な問題を解決すると期待されている認証技術仕様がFIDOです。

<h2 id="outline_1__2">FIDOとは</h2>

[FIDO(First IDentity Online)アライアンス](https://fidoalliance.org/what-is-fido/)は、ユーザー認証におけるパスワードへの依存を軽減するために、オープンで拡張性と相互運用性がある技術仕様を策定しています。日本でのFIDO普及の加速を目指す組織であるFIDO Japan Working Groupの説明は以下になります。

<blockquote>
<h3 id="outline_1__2_1">FIDOアライアンスについて</h3>
<p>  「高速なオンラインID認証」を意味する[FIDO（Fast IDentity Online）アライアンス]は、セキュリティと利便性の両立をめざすため、2012年7月に設立されたグローバルな非営利団体です。堅牢な認証に相互運用性が確保されていない状況を改善し、ユーザーが多くのIDとパスワードを覚えなければならないという煩わしさを解消することを目的としています。FIDOアライアンスは、認証におけるパスワード依存を軽減するために、オープンで拡張性と相互運用性のあるシンプルで堅牢な「FIDO認証」を標準化することで、オンラインサービスの本質に変革をもたらします。<a class="wp-editor-md-post-content-link" href="https://fidoalliance.org/fido%EF%BC%88%E3%83%95%E3%82%A1%E3%82%A4%E3%83%89%EF%BC%89%E3%82%A2%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%82%B9%E3%80%81%E6%97%A5%E6%9C%AC%E5%9B%BD%E5%86%85%E3%81%A7%E3%81%AE%E6%B4%BB%E5%8B%95/?lang=ja#:~:text=FIDO%E3%82%A2%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%82%B9%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6%E3%80%8C%E9%AB%98%E9%80%9F%E3%81%AA,%E3%81%AA%E9%9D%9E%E5%96%B6%E5%88%A9%E5%9B%A3%E4%BD%93%E3%81%A7%E3%81%99%E3%80%82">FIDO Japan WG<br/>
</a>
</p></blockquote>

<h3 id="outline_1__2_2">FIDO仕様</h3>

FIDO仕様について説明します。

<h4 id="outline_1__2_2_1">UAF</h4>

UAF(Universal Authentication Standard)は、FIDO対応デバイスを利用してパスワードを使用無し認証を行う規格です。ユーザーの指紋、声紋等の生体情報の使用を想定しています。生体情報はユーザーデバイス側のみで使用され、ネットワーク上を流れたりサーバーへ送信されることがないため外部漏洩の心配がありません。デメリットとして、UAFに対応したデバイスが必須となることが上げられます。

<h4 id="outline_1__2_2_2">U2F</h4>

U2F(Universal 2nd Factor)は、2要素認証の規格です。ID/パスワードを用いた認証の後に、セキュリティキーやセキュリティコード等で認証を行います。セキュリティキーとして、USBインターフェースに加えてNFCやBluetoothを使用することも可能です。生体情報に対応したFIDO規格のデバイスが不要である反面、ID/パスワードの認証が必要になります。

<h3 id="outline_1__2_3">FIDO2仕様</h3>

FIDO2とは、FIDOアライアンスの最新の仕様の総称です。一般的なデバイスの利用時の、モバイル環境とデスクトップ環境の両方でのオンラインサービスへの認証を容易にします。FIDO2の具体的な仕様は、World Wide Web Consortium (W3C)のWeb Authentication (WebAuthn)と、Client-to-Authenticator Protocol (CTAP)です。

<h4 id="outline_1__2_3_1">WebAuthn</h4>

Web Authentication (WebAuthn)は、Webブラウザへ組込みが容易な標準WebAPIを介して、FIDO認証を実現する仕様です。FIDOアライアンスの提案を基に、最終的にW3Cで標準化されています。Google Chrome、Mozilla Firefox、Microsoft Edge、Apple Safariの各主要Webブラウザと、Windows 10とAndroidプラットフォームでサポートされています。Webサービスやアプリケーションは、WebAuthnを有効にすることで、生体認証、モバイルデバイス、セキュリティキー等を介した認証を提供することができ、パスワードのみ認証よりも高いセキュリティを実現することができます。  
　オープン仕様のため[詳細](https://www.w3.org/TR/webauthn-1/)はドキュメントで確認することができます。[WebAuthn APIガイド](https://webauthn.guide/)も充実しているため実装時の参考になります。

以下の通り、主要ブラウザの対応が進んでいます。

![各ブラウザのWebAuthn対応状況](images/Screen-Shot-2020-06-30-at-8.11.50-AM.png)

<h4 id="outline_1__2_3_2">CTAP</h4>

Client-to-Authenticator Protocol (CTAP)は、多要素認証を実現するための仕様です。スマートフォンやセキュリティキー等の外部デバイスが、WebAuthnをサポートするブラウザ及びOS上で動作することを可能とし、Webサービスやアプリケーションの外部認証システムとして機能することを可能とします。[CTAPの技術仕様](https://fidoalliance.org/specifications/download/)も公開されています。

以下、FIDO2の概念図です。CTAPは外部デバイスとブラウザ間、WebAuthnがブラウザとウェブサービス間の仕様です。

![CTAP](images/FIDO2-Graphic-v2.png)

<h2 id="outline_1__3">YubiKeyを使用してFIDO U2F認証する</h2>

ここからは、簡単にFIDOを使用できる例として、FIDO認証セキュリティキーのYubiKeyを使用した、U2Fの2要素認証を試してみます。

<h3 id="outline_1__3_1">YubiKey</h3>

YubiKeyは、アメリカとスウェーデンに拠点を置くセキュリティ企業の[Yubico社](https://www.yubico.com/?lang=ja)が開発と販売をしている多要素認証デバイスシリーズです。対応するプロトコルとインターフェース別に数種類の製品が発売されています。今回は、U2F対応のYubiKey5を使用します。

![](images/51kq8MNKW1L._AC_SL1000_-300x262.jpg)  
[YubiKey 5 NFC](https://www.yubico.com/%E3%83%97%E3%83%AD%E3%83%80%E3%82%AF%E3%83%84/?lang=ja)

現在、GitHub、Dropbox、Twitter等、多くの主要WebサービスがU2Fの2要素認証に対応しています。今回は、Googleアカウントの認証を試します。ブラウザGoogle Chromeを使用します。

<h4 id="outline_1__3_1_1">Googleアカウントの2要素認証設定</h4>

Googleアカウントのセキュリティ設定画面で「2段階認証プロセス」を選択します。  
![](images/1-scaled.gif)

認証方法設定画面で他のオプションを表示後、「セキュリティキー」を選択して続行を選択します。  
![](images/2.gif)

セキュリティキーをPCに挿入すると、ブラウザから許可を求められるので、許可します。  
![](images/3.gif)

許可後すぐにセキュリティキーの登録が完了します。  
![](images/4.png)

<h4 id="outline_1__3_1_2">Googleアカウントの2要素認証ログイン</h4>

次回のログインから通常のパスワード入力後に、YubiKeyへのタッチが要求されるので、タッチすると2要素認証が完了します。

<p>ログイン時のキャプチャ動画になります。<br/>
<div class="wp-video" style="width: 1140px;"></div>
<p>FIDO対応のセキュリティキーを利用することで簡単にFIDO U2F認証の設定を行い2要素認証を設定することができました。2要素認証設定の他の選択肢として、SMSやスマホアプリの利用も可能ですが、FIDO対応セキュリティキーの利用で、はるかに簡単で信頼性の高い運用が可能になります。<a class="wp-editor-md-post-content-link" href="https://www.gizmodo.jp/2018/08/google-employees-secret-to-never-getting-phished-is-using-physical-security-keys.html">Google</a>が社内でYubiKeyを導入したところ、社員のアカウントの乗っ取りがゼロになったとの報告もあります。</p>
<h2 id="outline_1__4">今後のFIDOの展望</h2>
<p>YubiKeyの指紋認証バージョン<a class="wp-editor-md-post-content-link" href="https://gigazine.net/news/20191108-first-biometric-yubikey/">YubiKey Bio</a>が近日中に発売される予定です。生体情報を利用したユーザー認証がより身近になることが予想されます。また、<a class="wp-editor-md-post-content-link" href="https://fidoalliance.org/expanded-support-for-fido-authentication-in-ios-and-macos-jp/?lang=ja">Apple</a>が、FIDO2標準のWebAuthn APIを利用して、iOSとMacOS 14に搭載されるSafariで、WebログインにTouch IDとFace IDを利用できるようにすると発表しました。今後ますますFIDOを利用した認証が広まると考えられます。ユーザー視点では便利で堅牢になっていくので良いことですが、Webサービス提供者側からみるとはFIDO対応へ検討を始める時期がきていると言えるのではないでしょうか。</p>
<h2 id="outline_1__5">終わりに</h2>
<p>今回は、パスワードに依存しない新しい認証技術であるFIDOに関しての紹介と、セキュリティキーYubiKeyを使用して実際にFIDO U2Fの2段階認証を試してみました。次回は、WebAuthn APIを動かしつつサービス側からFIDOについて考察する予定です。</p>
<h2 id="outline_1__6">参考資料</h2>
<p><a class="wp-editor-md-post-content-link" href="https://fidoalliance.org/">FIDO Alliance</a><br/>
<a class="wp-editor-md-post-content-link" href="https://www.yubico.com/">Yubico Inc.</a><br/>
<a class="wp-editor-md-post-content-link" href="https://support.trustlogin.com/hc/ja/categories/115000527248/">トラスト・ログイン　ブログ</a></p>
</p>
