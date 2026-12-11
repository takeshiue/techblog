---
title: Self Sovereign Identity (SSI)のユースケース その２
published: '2022-03-11'
updated: '2022-03-11'
categories:
- decentralized-identity
summary: こんにちは。CTO室長の浅野@masakz5です。以前本ブログでSelf Sovereign Identity (SSI)のユースケースをいくつか紹介しましたが、早くもそれから1年が経ちました。 この1年間で事例も増えてきていますので、改めていくつか
  […]
cover: images/identity-image-768x450.png
thumbnail: images/identity-image-375x220.png
legacy_images:
  identity-image-768x450.png: /wp-content/uploads/2022/03/identity-image-768x450.png
  identity-image-375x220.png: /wp-content/uploads/2022/03/identity-image-375x220.png
---

こんにちは。CTO室長の浅野[@masakz5](https://twitter.com/masakz5)です。以前本ブログでSelf Sovereign Identity (SSI)のユースケースを[いくつか紹介](/self-sovereign-identity-ssi-uc/ "いくつか紹介")しましたが、早くもそれから1年が経ちました。  
この1年間で事例も増えてきていますので、改めていくつかご紹介したいと思います。  
ありがたいことに、アメリカのTrinsic社が中心になってVerifiable Credential(VC)を採用し得ているプロジェクトをまとめた[ページ](https://trinsic.notion.site/Global-Verifiable-Credential-Adoption-78c7e4c5f2a34a228a55d03db54ab399 "ページ")を公開していますので、こちらからピックアップしてご紹介します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> ユースケース</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 日本のワクチン接種証明書</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> Farmer Connect</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_3"><span class="outline__number">1.3</span> MemberPass</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_4"><span class="outline__number">1.4</span> Yoma</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">ユースケース</h2>

<h3 id="outline_1__1_1">日本のワクチン接種証明書</h3>

2021年12月から電子版の[ワクチン接種証明書](https://www.digital.go.jp/policies/posts/vaccinecert "ワクチン接種証明書")の発行が始まりました。2022年3月6日時点で約450万枚の証明書が発行されています。(デジタル庁のオープンデータ[Excelファイル](https://cio.go.jp/sites/default/files/uploads/documents/digital/opendata_vaccinecert.xlsx "Excelファイル")より)

既に取得された方はご存知かと思いますが、ワクチン接種証明書には日本国内用と海外用の2種類が存在します。国内用に関してはVCIという団体が策定した[Smart Health Cards](https://spec.smarthealth.cards/ "Smart Health Cards")という規格に則った証明書が発行され、海外用に関しては、Smart Health Cards規格の証明書と[ICAOが策定したVDS-NC](https://www.icao.int/Security/FAL/TRIP/PublishingImages/Pages/Publications/Guidelines%20-%20VDS%20for%20Travel-Related%20Public%20Health%20Proofs.pdf "ICAOが策定したVDS-NC")という規格に則った証明書の2種類が発行されます。  
([https://www.digital.go.jp/policies/vaccinecert/faq\_06#q04](https://www.digital.go.jp/policies/vaccinecert/faq_06#q04 "https://www.digital.go.jp/policies/vaccinecert/faq_06#q04"))  
このうちSmart Health Cards規格の証明書については、W3Cが定めるVerifiable Credentialの仕様に則る形になっています。ただし、Smart Health Cardsは信頼モデル（署名者の鍵をどのように信頼するか）からは切り離して定義するという前提にたっており、x.509証明書を使った従来のPKIモデルも使用することが可能となっています。  
一方、VDS-NCは従来のx.509証明書を使用するPKIモデルをベースとした規格になっています。  
厳密にはSSIとは言えないかもしれないですが、VCモデルを使用した例として取りあげました。

<h3 id="outline_1__1_2">Farmer Connect</h3>

[Farmer Connect](https://www.farmerconnect.com/ "Farmer Connect")は、ブロックチェーンを使ってコーヒー豆の生産者から消費者までのサプライチェーンのトレーサビリティを実現するための取り組みです。  
消費者は購入したコーヒー豆の生産者の情報を見ることができ、さらにそこから生産者へ寄付を行うこともできるようになっています。  
Farmer Connectではさらに、生産者に対して[FarmerID](https://www.farmerconnect.com/products "FarmerID")という証明書を発行しています。これは、生産者の取引実績や希望があれば個人情報含んだVCを発行し、生産者が新しい取引先と取引を始める、あるいは教育、保険、金融サービスを受ける際に信用情報として提供することができるようにするサービスです。

<h3 id="outline_1__1_3">MemberPass</h3>

<div class="wp-video" style="width: 640px;"></div>

<a class="wp-editor-md-post-content-link" href="https://www.memberpass.com/" title="MemberPass">MemberPass</a>

は、アメリカの信用組合（Credit Union）の会員に対してVCを発行することで、対面/非対面双方での諸手続きをスムーズに行うことを目的としたプロジェクトです。

<br/>

各信用組合がこのサービスを使用することで、組合員のプライパシーを守りながら高いレベルの認証を行うことができるようになります。組合員に向けてサービスを提供する第三者がわざわざ確認のために信用組合へ問い合わせを行う必要がなくなるため、組合運用にかかる手間やコストを下げることができるとしています。

<h3 id="outline_1__1_4">Yoma</h3>

[Yomaは](https://www.yoma.foundation/ "Yomaは")、グローバルレベルで若者に就職や企業の機会を与えることを目的に立ち上げられた”デジタルマーケットプレイス”です。  
Yomaは若者に対してIT関連や企業、農業等に関するラーニングコンテンツを提供し、それらの履修状況等をVCとして発行します。また、環境保全に対するボランティア活動等をタスクとして定義し、それらのタスクの参加状況も併せてVCとして発行します  
有能な若者を探している企業や投資家がこのマーケットプレイスにアクセスし、若者がVCを彼らに提示することでマッチングを行います。  
VCの持ち主である若者自身がその提供をコントロールすることで、自身の情報が不用意に拡散してしまうことを防ぎながら、グローバルに就労機会や投資を受ける機会を提供する仕組みとなっています。

<h2 id="outline_1__2">まとめ</h2>

上記で見てきたように、SSI/DID/VCモデルを使用したサービスは続々と現れています。また、VCのデータモデルだけを採用し、署名鍵の担保については従来のトラストフレームワークを使うような形もあり、興味深いところです。  
SSI/DID/VCについてはまだ標準化も議論の途上にあるものが多いので、その辺りもユースケースと同様継続してウォッチしていきたいと考えています。
