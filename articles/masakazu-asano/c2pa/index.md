---
title: フェイク画像に対するC2PAの取り組み
published: '2025-01-08'
updated: '2025-10-17'
categories:
- security
summary: はじめに こんにちは。CTO室長の浅野[@masakz5]です。 近年、AIで生成したフェイク画像やフェイク動画を利用し、事実と異なる事象をあたかも事実であるかのようにSNSで拡散する事件が多発しています。
  その目的は、単にインプレッションを稼ぐこと […]
cover: images/fake-768x768.webp
thumbnail: images/fake-375x375.webp
legacy_images:
  c2pa11.jpg: /wp-content/uploads/2025/01/c2pa11.jpg
  c2pa11-300x196.jpg: /wp-content/uploads/2025/01/c2pa11-300x196.jpg
  c2pa12.jpg: /wp-content/uploads/2025/01/c2pa12.jpg
  c2pa12-300x286.jpg: /wp-content/uploads/2025/01/c2pa12-300x286.jpg
  DALL·E-2025-01-300x171.webp: /wp-content/uploads/2025/01/DALL%C2%B7E-2025-01-300x171.webp
  verify.jpg: /wp-content/uploads/2025/01/verify.jpg
  verify-300x228.jpg: /wp-content/uploads/2025/01/verify-300x228.jpg
  fake-768x768.webp: /wp-content/uploads/2025/01/fake-768x768.webp
  fake-375x375.webp: /wp-content/uploads/2025/01/fake-375x375.webp
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> C2PAとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> C2PAと関連団体</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> C2PAの技術仕様</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 来歴の記録方法</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> AIで生成した画像の検証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 電子署名におけるトラストアンカー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 最後に</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。CTO室長の浅野[[@masakz5]](https://twitter.com/masakz5 "@masakz5")です。  
近年、AIで生成したフェイク画像やフェイク動画を利用し、事実と異なる事象をあたかも事実であるかのようにSNSで拡散する事件が多発しています。  
その目的は、単にインプレッションを稼ぐことにとどまらず、選挙や紛争において政治的な意図を持って利用されることもあります。  
AIの性能が向上するにつれて、生成される画像の質も向上しており、フェイクか本物かを見分けることがますます難しくなっています。  
このような状況に鑑み、フェイク画像や動画を検出するためのさまざまな取り組みが進められていますが、その一つがこの記事で紹介するC2PAです。

<h2 id="outline_1__2">C2PAとは</h2>

C2PAは”Coalition for Content Provenance and Authenticity”（コンテンツの来歴と信頼性に関する連合）の略で、[Charter（憲章）](https://c2pa.org/about/charter/ "Charter（憲章）")の冒頭で以下のように宣言しています。  
「情報共有のデジタル化に伴い、メディアの来歴を追跡する能力が重要になってきています。  
パブリッシャー、クリエーター、消費者のスケールでこの問題に対処するために、当コンソーシアムはコンテンツの来歴と信頼性を確立するための技術仕様を策定します。」  
このように、コンテンツの来歴（どのように作られ、どのように編集されたか）を確実に記録し、誰もが検証できるようにすることを目的として作られた団体です。  
元々はAdobe、Microsoft、Intelなどが中心となって結成されましたが、現在のステアリングコミッティーには、Amazon、OpenAI、BBC、Google、Meta、SONYなども参加しています（[2024年12月現在](https://c2pa.org/membership/ "2024年12月現在")）。

<h2 id="outline_1__3">C2PAと関連団体</h2>

C2PAと連携している関連団体として、以下の2つがあります。

<ul>
<li><strong>Content Authenticity Initiative (CAI)</strong> <a href="https://contentauthenticity.org/" title="Content Authenticity Initiative (CAI)">[1]</a><br/>
Adobeが主導する団体で、C2PAが策定した技術仕様に基づいたシステム実装にフォーカスしています。オープンソースのツールやライブラリを公開しています。
</li>
<li>
<p><strong>Project Origin</strong> <a href="https://www.originproject.info/" title="Project Origin">[2]</a><br/>
MicrosoftとBBCが主導する団体で、主に報道におけるフェイク情報への対応を協議しています。</p>
</li>
</ul>

<h2 id="outline_1__4">C2PAの技術仕様</h2>

C2PAが策定する技術仕様には、主に2種類のものがあります：

<ul>
<li>メインの仕様である「<a class="wp-editor-md-post-content-link" href="https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html" title="Content Credentials">Content Credentials</a>」</li>
<li>対象ソフトウェア・ハードウェアの安全性に関する「<a class="wp-editor-md-post-content-link" href="https://c2pa.org/specifications/specifications/1.4/attestations/attestation.html" title="Attestations">Attestations</a>」</li>
</ul>

今回は「Content Credentials」の執筆時点での最新バージョンである2.1に基づいて解説します。

<h3 id="outline_1__4_1">来歴の記録方法</h3>

以下の図は、メディアファイル上でどのように来歴が記録されるかを示したものです。（クリックして拡大）  
[![](images/c2pa11-300x196.jpg)](images/c2pa11.jpg)  
【図1】[https://c2pa.org/specifications/specifications/2.1/specs/C2PA\_Specification.html](https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html "https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html")より

コンテンツそのものと、それに付随するメタデータに加え、複数の「Manifest」と呼ばれるデータが付加されます。これを総称してProvenance（来歴）データと呼びます。  
Manifestはコンテンツが生成・編集されるたびに追加され、これを辿ることで来歴を追跡できます。

個々のManifestデータの詳細について見ていきましょう。（クリックして拡大）

[![](images/c2pa12-300x286.jpg)](images/c2pa12.jpg)  
【図2】上記をもとに筆者が加工

Manifestは大きく「Assertion」と「Claim」、そして「Claim Signature」に分けられます。Claim SignatureはClaimに対する電子署名です。  
撮影や編集に関わる個々のメタデータや画像のサムネイルなどは「Assertion」と呼ばれます。このAssertionを構造体として示したものが「Claim」で、Claim Generatorと呼ばれるコンテンツを生成または編集するハードウェアやソフトウェアによって作成されます。  
このClaimに電子署名を行うことで、Claim中のデータの非改ざん性が保証されます。

<h2 id="outline_1__5">AIで生成した画像の検証</h2>

実際にAIで画像を生成し、その画像をCAIが提供する検証ツールで確認してみましょう。  
画像生成には、OpenAIがC2PA使用への対応を発表しているDALL·EをChatGPT経由で使用します。  
![](images/DALL%C2%B7E-2025-01-300x171.webp)  
【図3】生成した画像

この画像を、CAIが提供している[Verifyツール](https://contentcredentials.org/verify "Verifyツール")で検証してみましょう。（クリックして拡大）  
[![](images/verify-300x228.jpg)](images/verify.jpg)  
【図4】Verifyツールで検証した結果

ChatGPT経由でDALL·Eを使用した場合、DALL·Eで画像生成した際のオリジナルのManifestと、ChatGPTから最終的に出力する際の追加のManifestの2種類が付加されていることが確認できます。  
オリジナルのManifestの「コンテンツの概要」には、「このコンテンツはAIツールで生成されました」と記載されており、使用されたAIツールとして「DALL·E」が明確に示されています。このことから、DALL·Eによって生成された画像であることが判別可能です。

<h2 id="outline_1__6">電子署名におけるトラストアンカー</h2>

Claim Generatorは電子署名を施すために秘密鍵と公開鍵の鍵ペア、および公開鍵証明書を保持します。  
電子署名の検証者は、この公開鍵証明書を用いて署名を検証することで、署名者であるClaim Generatorの「身元」と署名の正当性を確認できます。

現在、その証明書自体の信頼性をどのように担保するのかという、「トラストアンカー」の概念については、検証者に一任されている状態です。  
例えば、CAIのVerifyツールでは、「信頼できる証明書のリスト」や「信頼できる認証局のリスト」を保持し、[公開しています](https://opensource.contentauthenticity.org/docs/verify-known-cert-list "公開しています")（これらのリストは適宜更新されています）。  
また、C2PAのContent Credentialsの技術仕様には、C2PAが管理するトラストアンカーのリストである「C2PA Trust List」の存在が明記されています。現在はその要件について議論中で、実現には時間がかかる見込みですが、将来的には「C2PA Trust List」と検証者独自のリストを組み合わせて運用されると考えられます。

<h2 id="outline_1__7">最後に</h2>

フェイク画像やフェイク動画、フェイクニュースが社会問題となる中で、これに対抗するためのさまざまな取り組みが世界中で行われています。  
今回紹介したC2PAの取り組みは、参加企業の顔ぶれを見ても、グローバルでのデファクトスタンダードになる可能性が非常に高いと考えられます。  
詳細な仕様についてはまだ議論が続いており、今後の動向から目が離せません。
