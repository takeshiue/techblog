---
title: 'Few-shot Learning : 少ない画像データで学習する【前編】'
published: '2020-12-09'
updated: '2026-07-08'
categories:
- ai
summary: GMOグローバルサイン・ホールディングスCTO室の@zulfazlihussinです。 私はhakaru.aiの開発チームのAI開発を担当しております。この記事では、機械学習を使って少ない画像データでも効率的に学習することができるFew-shot
  L […]
cover: images/thumnail_z1-768x432.png
thumbnail: images/thumnail_z1-375x211.png
legacy_images:
  図4.png: /wp-content/uploads/2021/12/%E5%9B%B34.png
  27c6f8e8-3702-bab9-ce00-e6c9a0f07224.png: /wp-content/uploads/2021/12/27c6f8e8-3702-bab9-ce00-e6c9a0f07224.png
  thumnail_z1-768x432.png: /wp-content/uploads/2021/08/thumnail_z1-768x432.png
  thumnail_z1-375x211.png: /wp-content/uploads/2021/08/thumnail_z1-375x211.png
---

<figure class="wp-block-audio"></figure>

GMOグローバルサイン・ホールディングスCTO室の

<a class="wp-editor-md-post-content-link" href="https://twitter.com/zulfazlihussin">@zulfazlihussin</a>

です。
私はhakaru.aiの開発チームのAI開発を担当しております。この記事では、機械学習を使って少ない画像データでも効率的に学習することができるFew-shot Learning手法について述べます。また、

<a class="wp-editor-md-post-content-link" href="/clip/">複数の情報源（画像⇆テキスト）からZero-shot学習について</a>

、興味がある方は、こちらの記事をお読みいただければと思います。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 背景</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 機械学習はどうやって画像を認識するのか？</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> 十分な画像数とは一体どれぐらいなのか？</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Few-shot Learningとは</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> なぜFew-shot learningは少ないデータでの学習が可能なのか？</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> MAML（Model-Agnostic Meta-Learning）</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 終わり</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span>  参考 </a></li></ul>
</div>

<h2 id="outline_1__1">背景</h2>

画像解析の分野で一番有名な出来事として、画像認識の精度を争う競技大会、ImageNet Larger Scale Visual Recognition Challenge（ILSVRC）の2012年の大会があります。この大会では、
初めて深層学習を使った機械学習モデルが、他のチームが採用したモデルに10%以上の差をつけて優勝しました。このイベント以来、深層学習を使った画像認識が注目を浴びています。

今は、多くの深層学習を使った画像認識手法が研究されており、ライブラリやツールなどで一般のユーザも簡単に応用できるようになりました。

深層学習ではたくさんのデータを使って、高い精度で画像を認識することができますが、データが少ない場合は画像を認識することが困難と言われています。人間ならば、過去少数回見たことがある物体が、目の前に同じような物体が現れたとき、それを思い出して認識することが可能でしょう。下記のOmniglotデータセットからの例を見てみましょう（Omniglotデータセットは50種類の言語で書いた手書き文字のデータセットです）。例えば、写真（a）と写真（b）はそれぞれのキャラクタ番号が51と29になっており、次の写真（c）のキャラクタ番号を当てようとします。ほとんどの人は、正しく51と答えるでしょう。

<br/>

<br/>

![](images/%E5%9B%B34.png)

<br/>

<br/>

これはなぜでしょうか？
人間はこれまでの学習経験を活かして、考えることができるからです。機械学習の分野でも人間らしく考えることができるように多くの手法が提案されています。その一つは、過去の経験を活かして、少ないデータで新しい学習ができるFew-shot learningの学習手法です。

<h3 id="outline_1__1_1">機械学習はどうやって画像を認識するのか？</h3>

例えば、猫と電車の２種類の画像が複数枚あるとします。猫の画像は “猫” でラベルを付け、電車の画像は “電車” でラベルを付けます。機械学習は “猫はどんな画像？ 電車はどんな画像？” を知るために、全ラベル付画像データを学習し、経験を蓄積します。学習するとき、まず、“猫”の重みと”電車”の重みを同じ値で初期化します。次はラベル付画像、

<em>X</em>

を入力します（

<em>X</em>

の画像は ”猫” でラベルを付けています）。

<em>X</em>

のラベルが “猫” なので、

<em>X</em>

に対して”猫”の重みを大きくし、“電車”の重みを小さくします。これは、次回

<em>X</em>

と似ているような画像があるとき、“猫” と判定するようにしたいからです。入力画像を十分な画像数で繰り返し学習することで、各画像の “猫” の重みと “電車” 重みがだんだん分かるようになります。そして、未知の画像を推理するとき、“猫” の重みの方が大きければ猫と判定し、“電車” 重みが大きければ電車と判定します。

<h3 id="outline_1__1_2">十分な画像数とは一体どれぐらいなのか？</h3>

画像数がどれぐらい必要かは画像の種類、または学習手法によって異なります。以下は機械学習を用いた画像認識プロジェクトで使った画像数を示しています。これを見て分かるかと思いますが、ほとんどのプロジェクトは良い精度を得るために膨大な画像数を学習しなければなりません。

<table>
<thead>
<tr>
<th>プロジェクト名</th>
<th>タスク</th>
<th>データ数</th>
</tr>
</thead>
<tbody>
<tr>
<td>MNIST</td>
<td>手書き文字認識</td>
<td>70,000</td>
</tr>
<tr>
<td>CIFAR-10</td>
<td>物体認識</td>
<td>60,000</td>
</tr>
<tr>
<td>MegaFace</td>
<td>顔認識</td>
<td>5,700,000</td>
</tr>
<tr>
<td>FaceNet</td>
<td>顔認識</td>
<td>450,000</td>
</tr>
<tr>
<td>MITCSAIL</td>
<td>画像アノテーション</td>
<td>897,000</td>
</tr>
</tbody>
</table>

学習する画像数が少ないと、過学習が起こります。
過学習とは、教師データのみを学習し過ぎてしまった状態です。これにより、少しでも教師データと異なる新しい画像（明るさ等）を推理するとき、その画像が判定できなくなります。過学習を起こらないようにするために、大量のデータを学習しなければなりません。

また、深層学習では新しいクラス（画像のラベル）の画像を適応するとき、既存のモデルパラメータの全体を更新しなければなりません。そのため、新しいクラスを追加するのに、全体のモデルパラメータを再学習をする必要があります。モデルパラメータはラベルと画像の関係を表す値です（重みなど）。

<h2 id="outline_1__2">Few-shot Learningとは</h2>

Few-shot Learningとは少ないデータ（画像等）で効率的に学習することができる学習手法です。
Few-shot learningの場合、過去に学習した経験値を応用して、新しいクラスの学習を追加することができるようになります。また、全体の再学習が不要のため、少ない画像数で学習することが可能になります。また、Few-shot Learningは、最近話題になっているGPT-3にも採用され、タスクに特化したパラメータの更新を行わずにさまざまなタスクを解決できるよう組み込まれています。GPTのベース技術でもあるTransformerについての記事

<a class="wp-editor-md-post-content-link" href="/transformer/"> 「Transformerをゼロから実装する」 </a>

も書きましたので、参考していただければと思います。

<h3 id="outline_1__2_1">なぜFew-shot learningは少ないデータでの学習が可能なのか？</h3>

Few-shot Learningではtransfer learning（もしくはmeta-transfer learning ）手法を使って、過去に学習したモデルのパラメータを新しく学習したいモデルのパラメータへ移転し、初期値として使うことができます

<a href="#r" rel="noopener" target="_self">［3］</a>

。そのため、少ないデータ数での学習が可能になります。

Few-shot Learningについては、複数のアプローチが研究されています。その一つは、メタ学習のアプローチ（meta-learning）です。メタ学習では一般の深層学習と異なり、モデルのパラメータそのもの学習するではなく、モデルパラメータがどうやって変化しているかのことを学習します。つまり、モデルパラメータの学習方法を学習します（learning to learn）

<a href="#r" rel="noopener" target="_self">［2］</a>

。メタ学習の中にも複数の手法が提案されています。その中の有力な手法の１つに、MAML（Model-Agnostic Meta-Learning）があります。

<h3 id="outline_1__2_2">MAML（Model-Agnostic Meta-Learning）</h3>

MAML

<a href="#r" rel="noopener" target="_self">［1］</a>

では画像分類タスクを課題設定として考えます。画像分類タスクとは画像の中に写っている物体が「猫」、「犬」、「車」、「電車」など事前に定義されたラベルの中でどれが一番適切かと識別する課題です。複数分類タスクの学習を行った後、新しい分類タスクを学習したいときだけ、少ないデータで新しいクラスの分類を学習することが可能にするのです。

例えば、３文字の手書き文字

<em>A, B, C</em>

を３つの分類タスクの学習済のモデルがあるとします。手書き文字Dを新しい分類タスクとして学習したいとき、A,B,Cのモデルのパラメータを初期値として使います。初期値から少量のD文字のデータを学習することで、未知の手書き文字

<em>X</em>

を入力するとき、

<em>A, B, C, D</em>

の中でがどれかという分類が可能になります。

以下はMAMLを考案した論文

<a href="#r" rel="noopener" target="_self">［1］</a>

で紹介したイメージ図を示しています。MAMLではメタ学習で学習したパラメータを最適化します。最適解を導き出すためには、勾配落下ステップを経て損失関数,

<em>L</em>

を最小化するように初期

<em>θ</em>

を探索しています。

<br/>

<br/>

![](images/27c6f8e8-3702-bab9-ce00-e6c9a0f07224.png)

<br/>

<br/>

<h2 id="outline_1__3">終わり</h2>

以上で前編を終わります。

<a class="wp-editor-md-post-content-link" href="/few-shot-learning-2/" title="後編">後編</a>

では、MAMLについて説明し、論文

<a href="#r" rel="noopener" target="_self">［1］</a>

で紹介した実験結果について述べたいと思います。

<h2 id="outline_1__4"><a name="r"> 参考 </a></h2>

[1]

<a class="wp-editor-md-post-content-link" href="https://arxiv.org/pdf/1703.03400.pdf" title=" C. Finn, P. Abbeel, S. Levine; Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks; Proceedings of the 34 th International Conference on Machine Learning, Sydney, Australia; 2017"> C. Finn, P. Abbeel, S. Levine; Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks; <em>Proceedings of the 34 th International Conference on Machine Learning</em>, Sydney, Australia; 2017</a>

[2]

<a class="wp-editor-md-post-content-link" href="https://arxiv.org/pdf/1606.04474.pdf" title="M. Andrychowicz, M. Denil, S. Gomez, M. W. Hoffman, D. Pfau, T. Schaul, and N. de Freitas; Learning to learn by gradient descent by gradient descent; In Advances in Neural Information Processing Systems; 3981–3989;  2016">M. Andrychowicz, M. Denil, S. Gomez, M. W. Hoffman, D. Pfau, T. Schaul, and N. de Freitas; Learning to learn by gradient descent by gradient descent; In Advances in Neural Information Processing Systems; 3981–3989;  2016</a>

[3]

<a class="wp-editor-md-post-content-link" href="https://arxiv.org/pdf/1812.02391.pdf" title="Q. Sun, Y. Liu, T. Chua, B. Schiele; Meta-Transfer Learning for Few-Shot Learning; Computer Vision and Pattern Recognition; 2019">Q. Sun, Y. Liu, T. Chua, B. Schiele; Meta-Transfer Learning for Few-Shot Learning; <em>Computer Vision and Pattern Recognition</em>; 2019</a>
