---
title: Verifiable CredentialsによるAIエージェント間の相互認証 ― VESS Labsさんとの共同実証のご紹介
published: '2026-11-26'
updated: '2026-11-26'
categories:
- ai
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室でVerifiable Credentialsの研究開発をしている神沼@t_kanumaです。 当社は、株式会社VESS Labsさんと共同で、Verifiable
  Credentials( […]
cover: images/blog-ai-agent-vc-768x512.png
thumbnail: images/blog-ai-agent-vc-375x250.png
legacy_images:
  blog-ai-agent-vc-model-1024x478.png: /wp-content/uploads/2026/11/blog-ai-agent-vc-model-1024x478.png
  blog-ai-agent-vc-768x512.png: /wp-content/uploads/2026/11/blog-ai-agent-vc-768x512.png
  blog-ai-agent-vc-375x250.png: /wp-content/uploads/2026/11/blog-ai-agent-vc-375x250.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-1"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> </a><ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> コンセプト</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> 全体像</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_3"><span class="outline__number">1.3</span> デモ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_4"><span class="outline__number">1.4</span> 得られた学び</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_5"><span class="outline__number">1.5</span> 今後に向けて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_6"><span class="outline__number">1.6</span> おわりに</a></li></ul></li></ul>
</div>

<h1 class="wp-block-heading" id="outline_1__1"></h1>

こんにちは。GMOグローバルサイン・ホールディングスCTO室でVerifiable Credentialsの研究開発をしている神沼[@t\_kanuma](https://x.com/t_kanuma)です。

当社は、株式会社VESS Labsさんと共同で、**Verifiable Credentials(以下VC)を使ったAIエージェント間の相互認証**の実証を行いました。  
  
本稿ではこの共同実証について、コンセプト、構成、デモ、得られた学び、今後の展望を**紹介**したいと思います。  
詳細な設計や検証内容は共同実証レポートにまとまっていますので、そちらをご覧ください。

発信はいくつかの形で行いました。

<ul class="wp-block-list">
<li><a href="https://prtimes.jp/main/html/rd/p/000005536.000000136.html">プレスリリース</a></li>
<li><a href="https://www.gmogshd.com/wp-content/uploads/2026/09/ai-agent-identity-poc-report.pdf">共同実証レポート</a></li>
<li><a href="https://www.youtube.com/watch?v=mdgRbRkQS5c">YouTubeデモ動画</a></li>
<li><a href="https://peatix.com/event/5167709/">報告イベント</a>(2026年10月14日開催、すでに終了)
<ul class="wp-block-list">
<li>ITmediaエンタープライズさんに、イベントを<a href="https://www.itmedia.co.jp/enterprise/articles/2610/23/news017.html">記事</a>にしていただきました。</li>
<li>当日の<a href="https://speakerdeck.com/tkanuma/ai-agent-x-verifiable-credentials-kyoudou-jisshou-houkoku-sesshon-shiryou">スライド</a>は私のSpeaker Deckで公開しています。</li>
</ul>
</li>
</ul>

<h2 class="wp-block-heading" id="outline_1__1_1">コンセプト</h2>

一言で言うと、**A2AのAgent CardをVC化し、Agentの身元を「その場で確認できる」ものにする**という取り組みです。

A2A(Agent to Agent)のAgent Cardは、AgentがみずからのName、Skills、Provider情報などを宣言するものですが、あくまで**Agent自身による自己申告**です。本当にその組織のAgentなのか、申告どおりの能力を持つのかは、Agent Card単体では信頼しきれません。

そこで、Agent Cardの内容を審査機関(Issuer)が認定し、Verifiable Credential(以下、Agent Identity VC)として発行します。提示・検証の場面では、VCが属するTrust Chain上の共有Root of Trustまで辿るだけで、**接続したその場で、発行元に問い合わせることなく身元を確認**できます。

<h2 class="wp-block-heading" id="outline_1__1_2">全体像</h2>

B2Bの商品購買を仮想のユースケースとして、買い手企業のAgentが売り手企業のAgentに商品を発注するシナリオを組みました。両者はまず互いのAgent Identity VCを提示し合って相手を確認し、そのうえで商品検索、注文内容の確定、決済へと進みます。

実装は、買い手側のAgentをGMOグローバルサイン・ホールディングス、売り手側のAgentをVESS Labsさんが、それぞれ独立に担当しました。仕様のみを共有した状態で、両者の相互接続が成立するかを確かめた点が、本実証の特徴です。設計や検証の詳細は、[レポート](https://www.gmogshd.com/wp-content/uploads/2026/09/ai-agent-identity-poc-report.pdf)をご覧ください。

<figure class="wp-block-image size-large"><img alt="" class="wp-image-8328" decoding="async" fetchpriority="high" height="478" src="images/blog-ai-agent-vc-model-1024x478.png" width="1024"/></figure>

<p class="wp-block-paragraph"></p>

<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>やりとり</th><th>使っている仕様</th></tr></thead><tbody><tr><td>Agent間の通信</td><td>A2A</td></tr><tr><td>購買の委任(誰が何を承認したか)</td><td>AP2</td></tr><tr><td>購買フロー本体(商品検索・カート作成・チェックアウト)</td><td>独自仕様(UCPライク)</td></tr><tr><td>VC/VP(Verifiable Presentation)まわり</td><td>SD-JWT VCやToken Status ListなどのVC標準を利用しつつ、VPの検証内容などは独自仕様化</td></tr></tbody></table></figure>

なお、スコープについて補足しておきます。今回の実証が確かめたのは、**相互認証から取引成立までの信頼確立の仕組み**であり、実際の商流や決済ではありません。

<ul class="wp-block-list">
<li>Root CAとIssuerは仮想的に設定し、X.509証明書とVCは自己発行しています</li>
<li><strong>Issuerが、Agentの実在性や能力をどう審査するかは、今回のスコープ外</strong>としました</li>
<li>支払いネットワークへの接続はモックで、本番決済ではありません。商品カタログも試験用の固定データです</li>
</ul>

また、本稿で「身元確認」と呼んでいるのは、取引のたびに、初対面の相手が提示した証明書を共有Root of Trustを頼りにその場で検証し、提示者がその鍵の正当な保持者であることを確かめることを指します。技術寄りの用語ではなく、一般の方にもわかりやすい言葉として、あえて「身元確認」という表現を使っています。[NIST SP 800-63](https://pages.nist.gov/800-63-4/)の整理で言えば、組織が主体の実在性を審査するIdentity Proofingではなく、Federation(共有Root of Trust経由の信頼)とAuthentication(鍵の保持者の確認)にあたると理解しています。Issuerによる実在性の審査は、先ほど述べたとおり今回のスコープ外です。つまりIdentity Proofingは、今回の実証では扱っていません。

<h2 class="wp-block-heading" id="outline_1__1_3">デモ</h2>

デモの様子は、[YouTubeの動画](https://www.youtube.com/watch?v=mdgRbRkQS5c)をご覧ください。この動画は、レポートの内容に沿った、取引のたびに人が承認する**Human Present**フローのデモです。なお、動画の音声(ナレーション)は生成AIによるものです。

レポートの発表時点で実装していたのは、このHuman Presentフローでした。その後、事前に委任された範囲内でAgentが自律的に購入する**Human Not Present**フローまで実装を進め、報告イベントではこちらもデモしました。

<h2 class="wp-block-heading" id="outline_1__1_4">得られた学び</h2>

今回の実証は、発行ではなく**検証と取引**に重きを置いています。その部分は、独自仕様と既存の標準仕様(A2A・AP2・UCP)で実装でき、ビジネスロジックに応じてLLMに役割を持たせることもできました。この点は[イベントのスライド](https://speakerdeck.com/tkanuma/ai-agent-x-verifiable-credentials-kyoudou-jisshou-houkoku-sesshon-shiryou)で触れています。

むしろ本質的な難しさは、その手前にあると感じています。IssuerがAgentをどう審査するか、Issuerをどう認定するか、Trust Chainをどう設計するか、といった、発行までのプロセスを含む**Trust Framework**の部分です。

<h2 class="wp-block-heading" id="outline_1__1_5">今後に向けて</h2>

今後のフェーズでは、次のような取り組みに踏み込んでいきたいと考えています。

<ul class="wp-block-list">
<li><strong>UCP対応と、実決済を見据えた検討</strong>: 現在は独自仕様となっている購買フローをUCP準拠に置き換えていく</li>
<li><strong>Trust Frameworkの深掘り</strong>: 今回スコープ外とした、Agentの審査を含む信頼の設計(審査基準、Issuerの認定、Trust Chainの階層、運営のガバナンス)</li>
</ul>

<h2 class="wp-block-heading" id="outline_1__1_6">おわりに</h2>

本稿では、VESS Labsさんと共同実証した、VCによるAIエージェント間の相互認証を紹介しました。エージェント同士が取引する世界では、「相手を信頼してよいか」を自動で判断できることが前提になると考えており、その一歩を実装で確かめられたことは大きな収穫でした。

詳しい内容は、[共同実証レポート](https://www.gmogshd.com/wp-content/uploads/2026/09/ai-agent-identity-poc-report.pdf)と[デモ動画](https://www.youtube.com/watch?v=mdgRbRkQS5c)をご覧ください。最後までお読みいただきありがとうございました。
