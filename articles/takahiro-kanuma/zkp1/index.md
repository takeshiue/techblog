---
title: ゼロ知識証明/アリババの洞窟
published: '2021-02-17'
updated: '2024-11-19'
categories:
- decentralized-identity
summary: はじめに GMOグローバルサイン・ホールディングスCTO室でデジタルアイデンティティの研究開発をしている神沼(@t_kanuma)です。この記事では、SSI/VCモデルで重要な要素の1つとなるゼロ知識証明(Zero
  Knowledge Proof、以 […]
cover: images/zkp-eyecatch-768x432.png
thumbnail: images/zkp-eyecatch-375x211.png
legacy_images:
  Alibaba-Cave-1024x922.png: /wp-content/uploads/2021/02/Alibaba-Cave-1024x922.png
  zkp-eyecatch-768x432.png: /wp-content/uploads/2021/02/zkp-eyecatch-768x432.png
  zkp-eyecatch-375x211.png: /wp-content/uploads/2021/02/zkp-eyecatch-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> ZKPとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> SSI/VCモデル内での立ち位置</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> アリババの洞窟(Alibaba’s Cave)</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 人物と場</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_1"><span class="outline__number">4.1.1</span> Peggy：証明者</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_2"><span class="outline__number">4.1.2</span> Victor：検証者</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1_3"><span class="outline__number">4.1.3</span> アリババの洞窟：場</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 手続き</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> ポイント</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> 経路を増やす～非対話証明～</a></li></ul></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスCTO室でデジタルアイデンティティの研究開発をしている神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。この記事では、SSI/VCモデルで重要な要素の1つとなるゼロ知識証明(Zero Knowledge Proof、以下ZKP)について簡潔に述べます。

<h2 id="outline_1__2">ZKPとは</h2>

ZKPとは、自身がある情報を知っていることを、相手にそれ自体を知らせずに証明する暗号技術です。

決定論的ではなく、確率論的に行なわれます。  
”このくらいの確率であれば充分証明になるでしょ”という考え方です。

方式には、対話方式と非対話方式があります。

<ul>
<li>対話方式：対話を重ねることで、証明の妥当性確率を上げます。</li>
<li>非対話方式：一度のやり取りで、対話方式と同等の確率を確保する効率的なやり方です。</li>
</ul>

対話方式をベースにして発展させることで非対話方式に変化します。

<h2 id="outline_1__3">SSI/VCモデル内での立ち位置</h2>

VCモデルでは、HolderがVerifierにProofを提示して検証する際に使われます。(参考:[SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]](/ssi-poc-agify/))

例えばリアルな世界で例えばお酒を買う際、年齢を確認するため運転免許証の提示を求めれることがあるかもしれません。その際、住所や生年月日など年齢以外の不要な情報まで提示してしまうことになります。ZKPは、それらの不要な情報、さらには年齢までも隠します。VerifierはHolderが特定の年齢以上であるかどうか、と言う情報しか得られません。

Hyperledger Indyを中心とするエコシステムでは[Hyperledger Ursa](https://github.com/hyperledger/ursa)がZKPの機能を提供します。

<h2 id="outline_1__4">アリババの洞窟(Alibaba’s Cave)</h2>

ZKPのイメージを掴むために、アリババの洞窟という数学を使わないモデルでその概念を説明します。以降、説明に下の図を用います。  
![](images/Alibaba-Cave-1024x922.png)

<h3 id="outline_1__4_1">人物と場</h3>

<h4 id="outline_1__4_1_1">Peggy：証明者</h4>

Peggyは、Magic Doorの鍵を持っていることを、Victorに鍵を直接見せずに証明したいと考えています。

<h4 id="outline_1__4_1_2">Victor：検証者</h4>

Victorは、Peggyが洞窟内のMagic Doorの鍵を持っていることを、Peggyに鍵を直接見せてもらわずに検証したいと考えています。

<h4 id="outline_1__4_1_3">アリババの洞窟：場</h4>

図の通り、洞窟は円状になっています。洞窟にはPath AとBの2つの道があリます。洞窟内にはMagic Doorがあり、鍵を持っていれば通れます。

<h3 id="outline_1__4_2">手続き</h3>

初期の状態としてPeggyはbranching pointにいます。Victorは洞窟のEntranceにいます。  
そこから下記1~5のラウンドを必要な回数、繰り返します。

<ol>
<li>Peggyはbranching pointからPath A,Bどちらかを選択して進む。（このときVictorにはPeggyがどちらを選択したかは見れない。）</li>
<li>Victorは「Aから戻ってきて」または「Bから戻ってきて」とPeggyに伝える。</li>
<li><strong>証明部分</strong>：Peggyは、Victorの指示通りのPathからbranching pointに戻る。
<ul>
<li>Peggyは、自身が選択したPathと、Victorの要求したPathが同じであれば、来た道をただ戻ればよい。</li>
<li>Peggyは、自身が選択したPathと、Victorの要求したPathが異なる場合、Magic Doorの鍵を使い要求したPathから戻る。</li>
</ul>
</li>
<li><strong>検証部分</strong>：Victorはbranching pointまで進み、Peggyが要求したPathから戻ってくるか確認する。
<ul>
<li>要求通りであれば検証OK</li>
<li>要求通りでなければ検証NGとなり、結論「Peggyは鍵を持っていない」で、この証明を終了する。</li>
</ul>
</li>
<li>VictorはEntranceに戻る。</li>
</ol>

<h3 id="outline_1__4_3">ポイント</h3>

Peggyが鍵を持っていないと仮定すると、

<ul>
<li>1ラウンド目で成功する確率は50%</li>
<li>2ラウンド目も成功する確率は25%</li>
<li>3ラウンド目も成功する確率は12.5%</li>
<li>nラウンド目も成功する確率は(1/(2^n)) * 100 %</li>
</ul>

となります。1ラウンド目ではVictorは証明として信じることができませんが、nが十分大きくなればPeggyが鍵を持っていると確率的に判断することができます。

**ポイントは、PeggyがVictorの指示より前にPathを選択することです。**  
なぜなら、Victorがどちらを指示するか事前にわかれば、Peggyは準備ができるからです。Victorの要求Pathに進めばよいわけです。  
PeggyのPath選択後にVictorが要求するのがミソです。要求と異なるPathを選んでしまったら最後、鍵を持たない限り要求Pathから戻ることはできません。逆に言うと、鍵を持っていなくてもVictorの要求を超能力で予見できれば、証明に成功する＝欺くことができます。

<h3 id="outline_1__4_4">経路を増やす～非対話証明～</h3>

上記の図では経路(Path)が2つでしたが、これを増やすことで対話（ラウンド）の回数を減らす効率化を図れます。例えばPathが3つで、Peggyが鍵を持っていないと仮定すると

<ul>
<li>1ラウンド目で成功する確率は33%</li>
<li>2ラウンド目も成功する確率は11%</li>
<li>3ラウンド目も成功する確率は3%</li>
</ul>

このように、より少ないラウンド数で目標の数値に到達できます。つまり、目標の数値に1度で到達できるだけのn個のPathを作れば、1度の対話（ラウンド）で決着がつくわけです。これが非対話証明です。
