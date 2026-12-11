---
title: SSI向きのユースケースを想定したプロトタイプ開発
published: '2023-02-15'
updated: '2024-11-20'
categories:
- decentralized-identity
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 この記事では、あるSSIのユースケースを想定し、私(Issuer&
  […]
cover: images/hc2-eyecatch-768x426.jpg
thumbnail: images/hc2-eyecatch-375x208.jpg
legacy_images:
  health_checkup_9.png: /wp-content/uploads/2023/02/health_checkup_9.png
  health_checkup_9-1024x533.png: /wp-content/uploads/2023/02/health_checkup_9-1024x533.png
  issuer-after1.png: /wp-content/uploads/2023/02/issuer-after1.png
  issuer-after1-1024x233.png: /wp-content/uploads/2023/02/issuer-after1-1024x233.png
  issue-after2.png: /wp-content/uploads/2023/02/issue-after2.png
  issue-after2-1024x321.png: /wp-content/uploads/2023/02/issue-after2-1024x321.png
  verifier-init-1.png: /wp-content/uploads/2023/02/verifier-init-1.png
  verifier-init-1-1024x509.png: /wp-content/uploads/2023/02/verifier-init-1-1024x509.png
  verifier-init-2.png: /wp-content/uploads/2023/02/verifier-init-2.png
  verifier-init-2-1024x512.png: /wp-content/uploads/2023/02/verifier-init-2-1024x512.png
  Holder-decliend-to-present-proof-2.png: /wp-content/uploads/2023/02/Holder-decliend-to-present-proof-2.png
  Holder-decliend-to-present-proof-2-169x300.png: /wp-content/uploads/2023/02/Holder-decliend-to-present-proof-2-169x300.png
  verifier-after-1.png: /wp-content/uploads/2023/02/verifier-after-1.png
  verifier-after-1-1024x187.png: /wp-content/uploads/2023/02/verifier-after-1-1024x187.png
  verifier-after-2.png: /wp-content/uploads/2023/02/verifier-after-2.png
  verifier-after-2-1024x511.png: /wp-content/uploads/2023/02/verifier-after-2-1024x511.png
  holder-declined-verfier-ui.png: /wp-content/uploads/2023/02/holder-declined-verfier-ui.png
  holder-declined-verfier-ui-1024x43.png: /wp-content/uploads/2023/02/holder-declined-verfier-ui-1024x43.png
  health-checkup-overall.png: /wp-content/uploads/2023/02/health-checkup-overall.png
  health-checkup-overall-1024x619.png: /wp-content/uploads/2023/02/health-checkup-overall-1024x619.png
  issuer-aws-arch.png: /wp-content/uploads/2023/02/issuer-aws-arch.png
  issuer-aws-arch-1024x858.png: /wp-content/uploads/2023/02/issuer-aws-arch-1024x858.png
  verifier-aws-arch.png: /wp-content/uploads/2023/02/verifier-aws-arch.png
  verifier-aws-arch-1024x866.png: /wp-content/uploads/2023/02/verifier-aws-arch-1024x866.png
  health_checkup_5.png: /wp-content/uploads/2023/02/health_checkup_5.png
  health_checkup_5-1024x583.png: /wp-content/uploads/2023/02/health_checkup_5-1024x583.png
  health_checkup_6.png: /wp-content/uploads/2023/02/health_checkup_6.png
  health_checkup_6-1024x583.png: /wp-content/uploads/2023/02/health_checkup_6-1024x583.png
  hc2-eyecatch-768x426.jpg: /wp-content/uploads/2023/02/hc2-eyecatch-768x426.jpg
  hc2-eyecatch-375x208.jpg: /wp-content/uploads/2023/02/hc2-eyecatch-375x208.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事では、あるSSIのユースケースを想定し、私(Issuer&Verifier担当)と[ringo](https://tech.gmogshd.com/?s=ringo)(Holder担当)で開発したプロトタイプについて発信します。開発基盤にはHyperledger Indy/Ariesを使用しており、以下の記事群の内容を前提にしています。ご了承ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://tech.gmogshd.com/tag/hyperledger/">これまでの私のHyperledger Indy/Ariesの記事群</a></li>
</ul>

なお、このプロトタイプはSSIについて理解してもらうためのデモとして作っており、実際にユーザーの利用を想定していません。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> ユースケース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> なぜこのユースケースを想定したのか？</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 一般的にSSIに向いているユースケース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> Issuer/Holder/Verifierが授受するメリット</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_1"><span class="outline__number">2.2.1</span> Issuer</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_2"><span class="outline__number">2.2.2</span> Holder</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2_3"><span class="outline__number">2.2.3</span> Verifier</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 成果物とシナリオ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> VCオファー、要求、および発行</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> 1. Issuerからのオファー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_2"><span class="outline__number">3.1.2</span> 2. Holderからの発行要求と発行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_3"><span class="outline__number">3.1.3</span> 3. 発行後のIssuer</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> Proof要求、提示および検証</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> 1. Holderからの保険加入の申請</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> 2. VerifierからのProof提示要求</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_3"><span class="outline__number">3.2.3</span> 3. Holderからの提示と検証</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_3_1"><span class="outline__number">3.2.3.1</span> 正常ケース（提示するケース）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_3_2"><span class="outline__number">3.2.3.2</span> 例外ケース(提示しないケース)</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4"><span class="outline__number">3.2.4</span> 4.検証後のVerifier</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4_1"><span class="outline__number">3.2.4.1</span> 正常ケース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4_2"><span class="outline__number">3.2.4.2</span> 例外ケース</a></li></ul></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 技術面</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> システム全体像</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_1"><span class="outline__number">4.1.1</span> ポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 技術的に新しいポイント</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> SSIに関するOSSのバージョン</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> ToIP Technology StackのLayerごとに、使っている仕様</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_1"><span class="outline__number">4.4.1</span> Layer 1</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_2"><span class="outline__number">4.4.2</span> Layer 2</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_3"><span class="outline__number">4.4.3</span> Layer 3</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5"><span class="outline__number">4.5</span> 各Entityの詳細</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_1"><span class="outline__number">4.5.1</span> Issuer</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_1_1"><span class="outline__number">4.5.1.1</span> 詳細な環境図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_1_2"><span class="outline__number">4.5.1.2</span> ポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_2"><span class="outline__number">4.5.2</span> Verifier</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_2_1"><span class="outline__number">4.5.2.1</span> 詳細な環境図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_2_2"><span class="outline__number">4.5.2.2</span> ポイント</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_3"><span class="outline__number">4.5.3</span> Holder</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_4"><span class="outline__number">4.5.4</span> Mediator</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5_5"><span class="outline__number">4.5.5</span> Ledger</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_6"><span class="outline__number">4.6</span> 処理シーケンス図</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_6_1"><span class="outline__number">4.6.1</span> VC発行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_6_2"><span class="outline__number">4.6.2</span> Proof検証（正常系）</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 学び</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> ソースコード</a></li></ul>
</div>

<h2 id="outline_1__1">ユースケース</h2>

保険会社に対し生命保険や医療保険に申し込みの際に、病院で受診した健康診断結果を提出するケースを想定します。

[![](images/health_checkup_9-1024x533.png)](images/health_checkup_9.png)

<ul>
<li>Issuer: ABC病院</li>
<li>Verifier: GMO保険会社</li>
<li>Holder: GMO保険会社の生命保険に加入希望で、ABC病院で健康診断を受診済みの人</li>
<li>発行するVC: 健康診断証明書</li>
<li>VC内の各Claim群: 血圧、視力、中性脂肪など</li>
<li>Proof検証条件: 各Claimに対し適当な基準値を用意し、それをZKPにおける閾値とする。</li>
</ul>

<h2 id="outline_1__2">なぜこのユースケースを想定したのか？</h2>

<h3 id="outline_1__2_1">一般的にSSIに向いているユースケース</h3>

Trinsicの記事[“What’s the Difference Between an NFT and a Verifiable Credential?”](https://trinsic.id/whats-the-difference-between-an-nft-and-a-verifiable-credential/)にてSSI(DID/VC)とNFTの対比が述べられています。それによると、NFTは個人の評判、名声を公開する形で証明することに向いているとあります。一方、SSIは個人の属性を非公開でプライバシーに配慮する形で証明することに向いているとあります。

<p><strong>健康診断結果の数値は、一般的に個人の属性として非公開にしたいものであり、</strong>このユースケースはまさにSSI向きであると考えます。</p>

<h3 id="outline_1__2_2">Issuer/Holder/Verifierが授受するメリット</h3>

<p>以下、紙モデル、もしくは従来の集中型のDX手法と比較して、Issuer/Holder/Verifierそれぞれが授受するとメリットです。中でも重要視したのが、<strong>“HolderがZKPにより、自身の健康診断数値を明かさずに、基準値を満たすかどうかを証明できることによるプライバシーの向上”</strong>です。これはHyperledger Indy/Ariesを使うことで発生する固有のメリットで、健康診断結果を紙で提出するモデルに対し勝る点です。<strong>このVCの各Claimが数値で構成されるという点</strong>が、このユースケースを想定した大きな理由です。</p>

<h4 id="outline_1__2_2_1">Issuer</h4>

<ul>
<li>（紙モデルと比較して）ペーパーレス、郵送不要になる。</li>
<li>（従来の集中型のDX手法と比較して）Issuerの過負荷を小さくできると考える。集中型の場合、VerifierはHolderの健康診断結果をIssuerに問い合わせることになる。Verifierが増えれば増えるほどIssuerに負荷がかかる。SSIでは、IssuerはHolderにVCを1度発行するだけでよく、後のことはHolderとVerifierの間で執り行われる。</li>
</ul>

<h4 id="outline_1__2_2_2">Holder</h4>

<ul>
<li>（紙モデルと比較して）ペーパーレス</li>
<li>プライバシーの向上
<ul>
<li>（従来の集中型のDX手法と比較して）HolderはVCの提示をIssuerにトレースされない。つまり、どの保険会社に入ろうとしているのかをIssuerに知られることがなくなる。</li>
<li>（紙モデルと比較して）ZKPにより、自身の健康診断数値を明かさずに、基準値を満たすかどうかを証明できる。</li>
<li>（紙モデルと比較して）Selective Disclosureにより、 Verifierへの提示内容がAll or Nothingではなくなる。Verifierが要求したClaimのみを提示できるようになる。（余計な情報まで提示しない。）</li>
</ul>
</li>
<li>（従来の集中型のDX手法と比較して）Issuerが廃業してもHolderは引き続き手元のVCを利用することができる。</li>
<li>（従来の集中型のDX手法と比較して）Holder中心のサービスが生まれる可能性を持つ。例えば、過去から現在のデータを分析して健康リスクを評価するなど。</li>
</ul>

<h4 id="outline_1__2_2_3">Verifier</h4>

<ul>
<li>（紙モデルと比較して）ペーパーレス</li>
<li>（紙モデルと比較して） Holderの個人情報管理の負荷を小さくできる。ZKPを用いた証明により、Holderから健康診断結果の数値を取得しなくなり、基準値より上か下かという結果しか取得しない。</li>
</ul>

<h2 id="outline_1__3">成果物とシナリオ</h2>

ここから、実際に作成したモノを動画で記載し、シナリオをなぞります。

<h3 id="outline_1__3_1">VCオファー、要求、および発行</h3>

<h4 id="outline_1__3_1_1">1. Issuerからのオファー</h4>

<p>以下、Issuerの管理画面です。この画面は健康診断を受診済みのHolderの一覧を表示します。Issuerの担当者が各Holderの診断結果のデータ入力を終えた時点からスタートします。Issuerの担当者がHolderにVC発行のオファーを出します。<br/>
<div class="wp-video" style="width: 1140px;"></div>
<h4 id="outline_1__3_1_2">2. Holderからの発行要求と発行</h4>
<p>Holderが端末にアプリをインストールした状態からスタートします。</p>
<p>HolderがIssuerから届いたオファーメールのリンクをクリックすることで、アプリが起動します。そこからバックグランドでIssuerアプリからVCが発行されます。（Issuer側でもHolder同様、人が介在することなくバックグランドでVCを発行します。このあたりの技術的な流れは後述します。）<br/>
<div class="wp-video" style="width: 1140px;"></div>
<h4 id="outline_1__3_1_3">3. 発行後のIssuer</h4>
<p>VC発行後に、Issuerアプリは発行状態と発行日を更新します。</p>
<p><a class="wp-editor-md-post-content-link" href="images/issuer-after1.png"><img alt="" decoding="async" src="images/issuer-after1-1024x233.png"/></a></p>
<p><a class="wp-editor-md-post-content-link" href="images/issue-after2.png"><img alt="" decoding="async" src="images/issue-after2-1024x321.png"/></a></p>
<h3 id="outline_1__3_2">Proof要求、提示および検証</h3>
<h4 id="outline_1__3_2_1">1. Holderからの保険加入の申請</h4>
<p>まずHolderが、Verifier側で用意したWebフォームから保険加入の申請をします。<br/>
<a class="wp-editor-md-post-content-link" href="images/verifier-init-1.png"><img alt="" decoding="async" src="images/verifier-init-1-1024x509.png"/></a></p>
<p><a class="wp-editor-md-post-content-link" href="images/verifier-init-2.png"><img alt="" decoding="async" src="images/verifier-init-2-1024x512.png"/></a></p>
<h4 id="outline_1__3_2_2">2. VerifierからのProof提示要求</h4>
<p>以下の画面はVerifierの管理画面です。この画面は上記の申請を完了したHolderの一覧を表示します。Verifierの担当者がHolderにProof提示の要求を出します。</p>
<div class="wp-video" style="width: 1140px;"></div>
<h4 id="outline_1__3_2_3">3. Holderからの提示と検証</h4>
<h5 id="outline_1__3_2_3_1">正常ケース（提示するケース）</h5>
<p>HolderがVerifierから届いた要求メールのリンクをクリックすることで、アプリが起動します。そこからバックグランドでVerifierに対しProofを提示します。（Verifier側でもHolder同様、人が介在することなくバックグランドでProofを検証します。このあたりの技術的な流れは後述します。）</p>
<div class="wp-video" style="width: 1140px;"></div>
<h5 id="outline_1__3_2_3_2">例外ケース(提示しないケース)</h5>
<p>提示しないケースが2通りあります。</p>
<ol>
<li>VerifierからのProof要求に対し、Holderが拒否する場合</li>
<li>VerifierからのProof要求に際し、Holderが要求条件に合致するVCを持たない場合</li>
</ol>
<p>どちらの場合でも、HolderはVerifierに、提示を辞退した旨のメッセージを付けてAries RFCにおける<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0035-report-problem/README.md">Problem Report</a>を送出する設計にしています。送出した後のHolderの画面は以下の通りです。</p>
<p><a class="wp-editor-md-post-content-link" href="images/Holder-decliend-to-present-proof-2.png"><img alt="" decoding="async" src="images/Holder-decliend-to-present-proof-2-169x300.png"/></a></p>
<h4 id="outline_1__3_2_4">4.検証後のVerifier</h4>
<h5 id="outline_1__3_2_4_1">正常ケース</h5>
<p>Proof検証後に、Verifierアプリは検証状態と検証日を更新します。</p>
<p><a class="wp-editor-md-post-content-link" href="images/verifier-after-1.png"><img alt="" decoding="async" src="images/verifier-after-1-1024x187.png"/></a></p>
<p><a class="wp-editor-md-post-content-link" href="images/verifier-after-2.png"><img alt="" decoding="async" src="images/verifier-after-2-1024x511.png"/></a></p>
<h5 id="outline_1__3_2_4_2">例外ケース</h5>
<p><a class="wp-editor-md-post-content-link" href="images/holder-declined-verfier-ui.png"><img alt="" decoding="async" src="images/holder-declined-verfier-ui-1024x43.png"/></a></p>
<p>シナリオは以上です。</p>
<h2 id="outline_1__4">技術面</h2>
<p>ここからは技術面について説明していきます。</p>
<h3 id="outline_1__4_1">システム全体像</h3>
<p><a class="wp-editor-md-post-content-link" href="images/health-checkup-overall.png"><img alt="" decoding="async" src="images/health-checkup-overall-1024x619.png"/></a></p>
<h4 id="outline_1__4_1_1">ポイント</h4>
<ul>
<li>Issuer、Verifier、MediatorおよびIndy Ledgerについては、AWSを使っています。
<ul>
<li>EC2 Instanceを1つ建てて、Dockerをインストールし、Issuer、Verifier、MediatorそれぞれのACA-Pyコンテナを建てました。またIndy Ledgerとしてvon-networkコンテナを建てました。</li>
<li>IssuerとVerifierのControllerについては、各々にSPAを用意しました。Vue.js+Vuetifyで作ったフロントエンドをホストし、バックエンドにはサーバレスなAPIを作りました。詳細は後述します。</li>
</ul>
</li>
<li>Holderについては、この<a class="wp-editor-md-post-content-link" href="/afj-rn-holder-final/">拙著</a>と同様にAFJを利用し、React Native環境でAndroidアプリを作りました。</li>
</ul>
<h3 id="outline_1__4_2">技術的に新しいポイント</h3>
<p>これまでの記事と比較した技術的に新しいポイントは、以下の3つです。</p>
<ol>
<li>InvitationをDeep Link方式により読み込む。<br/>
これまでは、手動でAgent同士を繋ぐInvitationをコピーして、Swagger UIや画面にペーストしてConnectionを生成していました。今回は、上記の動画の通り、メール内のDeep LinkをクリックするとHolderのアプリが自動で起動してInvitationを読み込む、という実運用を意識した作りにしました。</li></ol></p>
<li>
<p>Mediatorで1つのInvitationを使い回す。<br/>
各HolderがHolderアプリのインストール後の起動時に、Mediatorとのコネクションを自動で張れるよう、HolderアプリのコードにMediator側で作った固定のInvitationを埋め込んでいます。<br/>
ポイントは、MediatorのACA-Py Admin APIの<code>POST /connections/create-invitation</code>を呼んでInvitationを作成する際、クエリパラメータにて<code>multi_use=true</code>を設定することです。こうすることでMediatorは、1つのInvitationで、複数のHolderに対するコネクションを作ることが可能です。</p>
</li>
<li>
<p>AFJとACA-Py間にてZKPによるProof検証(証明)を行う。<br/>
Holder(AFJ)からVerifier(ACA-Py)にProof提示する際の提示方式には以下の2つがあります。これまでHolder(AFJ) – Verifier(ACA-Py)の組み合わせでは、前者の提示方式でしか技術検証していませんでしたが、今回は後者で取り行います。</p>
<ul>
<li>Claim値を隠さず提示する。</li>
<li>ZKPによりClaim値を隠し、閾値以上/以下の条件に合致しているかどうかを提示（証明）する。</li>
</ul>
</li>
<h3 id="outline_1__4_3">SSIに関するOSSのバージョン</h3>
<ul>
<li>Issuer/Verifier/Mediator
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python">ACA-Py</a>: 0.7.4</li>
</ul>
</li>
<li>Holder
<ul>
<li>AFJ
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/core">@aries-framework/core</a>: 0.3.3</li>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/react-native">@aries-framework/react-native</a>: 0.3.3</li>
</ul>
</li>
<li>AFJ Extensions
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/react-hooks">@aries-framework/react-hooks</a>: 0.4.0</li>
</ul>
</li>
</ul>
</li>
<li>Indy Ledger
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/bcgov/von-network">von-network</a>: 1.7.2</li>
</ul>
</li>
</ul>
<h3 id="outline_1__4_4">ToIP Technology StackのLayerごとに、使っている仕様</h3>
<h4 id="outline_1__4_4_1">Layer 1</h4>
<ul>
<li>did:sov</li>
</ul>
<h4 id="outline_1__4_4_2">Layer 2</h4>
<ul>
<li>Aries DIDComm v1</li>
<li>Aries Connection Protocol</li>
</ul>
<h4 id="outline_1__4_4_3">Layer 3</h4>
<ul>
<li>Aries Issue Credential Protocol 1.0</li>
<li>Aries Proof Present Protocol 1.0</li>
<li>Indy AnonCreds</li>
</ul>
<h3 id="outline_1__4_5">各Entityの詳細</h3>
<p>ここからは各Entityごとに環境や実装におけるポイントを示します。</p>
<h4 id="outline_1__4_5_1">Issuer</h4>
<h5 id="outline_1__4_5_1_1">詳細な環境図</h5>
<p><a class="wp-editor-md-post-content-link" href="images/issuer-aws-arch.png"><img alt="" decoding="async" src="images/issuer-aws-arch-1024x858.png"/></a></p>
<h5 id="outline_1__4_5_1_2">ポイント</h5>
<ul>
<li>図中の黒い線はIssuerのUI操作をトリガーにする動線です。青い線は、Mediator経由でHolderからのDIDCommメッセージ受信した際のWebhook起動の動線です。</li>
<li>アプリの実装方針として、Amplify CLIの守備範囲（フロントエンド環境、API Gateway、Lambda、DynamoDB）はAmplifyで、守備範囲の外（SQS、SES）はAWS CLI/Consoleで対応しています。</li>
<li>本格的な開発であれば、 いくつかのLambda（例えばSQSの背後にあるモノ）は別のSAMプロジェクトとして管理するところですが、今回はデモ用であるため、便宜的に全てのLambdaを1つのAmplifyプロジェクト内で管理しています。</li>
<li>ACA-Pyの起動パラメーターにて、auto_issue=trueにしています。これにより、HolderからのVC発行要求受信後に、ACA-Pyが自動でVCを発行します。（これまでの記事では、明示的にIssuerのACA-Py APIの発行エンドポイントを叩いていました。)</li>
</ul>
<h4 id="outline_1__4_5_2">Verifier</h4>
<h5 id="outline_1__4_5_2_1">詳細な環境図</h5>
<p><a class="wp-editor-md-post-content-link" href="images/verifier-aws-arch.png"><img alt="" decoding="async" src="images/verifier-aws-arch-1024x866.png"/></a></p>
<h5 id="outline_1__4_5_2_2">ポイント</h5>
<ul>
<li>Issuerの記載事項と同様です。</li>
<li>ACA-Pyの起動パラメーターにて、auto_verify=trueにしています。これにより、HolderからのProof提示直後に、ACA-Pyが自動でProofを検証します。（これまでの記事では、明示的にVerifierのACA-Py APIの検証エンドポイントを叩いていました。)</li>
</ul>
<h4 id="outline_1__4_5_3">Holder</h4>
<ul>
<li>Deep Link読み込み後はConnection状態、VC発行状態、Proof提出状態を監視することで画面の表示を変更しています。（詳細は後述のソースコードをご参照ください。）</li>
<li>IssuerへのVC発行要求はバックグラウンドで行いますが、VerifierへのProof提示では、Holder（ユーザー）に提示確認のUIを出し、Holderがボタンを押すことがトリガーになる実装にしています。（詳細は後述のソースコードをご参照ください。）</li>
<li>この<a class="wp-editor-md-post-content-link" href="/afj-rn-holder-2nd/">拙著</a>にある通り、Wallet Master KeyについてはPINコードからパスフレーズを生成する等の処理をするべきですが、今回の実装ではハードコードしています。</li>
</ul>
<h4 id="outline_1__4_5_4">Mediator</h4>
<p>“技術的に新しいポイント”にて前述した通りです。</p>
<h4 id="outline_1__4_5_5">Ledger</h4>
<p>これまでと同様、von-networkを利用しています。</p>
<h3 id="outline_1__4_6">処理シーケンス図</h3>
<p>上記の環境を踏まえて、VC発行とProof検証のおおよそのシーケンス図を示します。<br/>
（API GatewayやSQS、DynamoDBなど一部の要素は省略しています。）<br/>
図内の点線はDIDCommによる通信を意味します。</p>
<h4 id="outline_1__4_6_1">VC発行</h4>
<p><a class="wp-editor-md-post-content-link" href="images/health_checkup_5.png"><img alt="" decoding="async" src="images/health_checkup_5-1024x583.png"/></a></p>
<h4 id="outline_1__4_6_2">Proof検証（正常系）</h4>
<p><a class="wp-editor-md-post-content-link" href="images/health_checkup_6.png"><img alt="" decoding="async" src="images/health_checkup_6-1024x583.png"/></a></p>
<h2 id="outline_1__5">学び</h2>
<ol>
<li>学び: Issuerはある程度、共通化した方が良い。<br/>
今回のケースで言えば、健康診断を行う各病院がIssuerになるのではなく、健康診断結果を取りまとめてVCとして発行する組合があった方が良いと考えます。なぜかというと、Issuerが増えるたびに、つまりIndy Ledgerに検証対象となるPublic DIDが増えるたびに、Verifierが対応しないといけなくなるからです。</li></ol></p>

<li>
<p>学び: ZKPによるProof提示/検証は、整数のみに対応している。<br/>
AFJのこの<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-javascript/issues/532">GitHubイシュー</a>によれば、Indy SDKの仕様で、ZKPできるClaimは整数のみであるようです。実際、Claimを小数点を含む値にして発行してもProof提示時にHolderでエラーが出ること、またVerifier側で設定する閾値に小数点を含む値を設定すると、HolderへのProof要求でエラーが出ることを確認しました。</p>
</li>

<h2 id="outline_1__6">ソースコード</h2>

Issuer/Holder/Verifierの各コードは以下で公開しています。  
ご興味がありましたらご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/issuer/src/1.5/">Issuer</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/medical-checkup-holder/src/1.4/">Holder</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/verifier/src/1.5/">Verifier</a></li>
</ul>

どなたかのお役に立てたならば幸いです。
