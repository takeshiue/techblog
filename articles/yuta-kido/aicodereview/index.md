---
title: AIによるコードレビューでより良いコード品質を提供する方法を考える
published: '2025-05-01'
updated: '2025-05-01'
categories:
- ai
- programming
summary: こんにちは。GMOグローバルサイン・ホールディングスの城戸（@sutobu000）です。 普段はビジュアルシステムの研究開発やインハウスでの映像制作・配信を担当しています。 コードレビューは、ソフトウェア開発において品質を保証するための重要なプロセス
  […]
cover: images/codereview-ai-thumbnail-768x436.png
thumbnail: images/codereview-ai-thumbnail-375x213.png
legacy_images:
  img-01-212x300.jpg: /wp-content/uploads/2025/05/img-01-212x300.jpg
  img-02.png: /wp-content/uploads/2025/05/img-02.png
  img-03.png: /wp-content/uploads/2025/05/img-03.png
  codereview-ai-thumbnail-768x436.png: /wp-content/uploads/2025/05/codereview-ai-thumbnail-768x436.png
  codereview-ai-thumbnail-375x213.png: /wp-content/uploads/2025/05/codereview-ai-thumbnail-375x213.png
---

こんにちは。GMOグローバルサイン・ホールディングスの城戸（[@sutobu000](https://x.com/sutobu000)）です。  
普段はビジュアルシステムの研究開発やインハウスでの映像制作・配信を担当しています。

コードレビューは、ソフトウェア開発において品質を保証するための重要なプロセスです。しかし、多くの組織ではレビューに費やす時間や人的リソースの確保に課題を抱えています。  
本記事では、AIを活用したコードレビューの可能性について、オライリー出版の「リーダブルコード」の原則を踏まえながら探っていきます。具体的には、AIと人間それぞれの強みを活かしたハイブリッドアプローチを提案し、ClaudeとGeminiを使った実例も紹介します。これにより、コードレビューの効率化と品質向上を同時に実現する方法を解説していきます。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> コードレビューとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> コードレビューの価値</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> コードレビューの課題</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> リーダブルコードの観点</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> AIによるコードレビューの可能性</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> AIによるレビュアーが特に得意とするもの</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> 人間のレビュアーが得意とするもの</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> AIと人間の協働によるコードレビュー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 実際にAIによるコードレビューを試してみた</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__7_1"><span class="outline__number">7.1</span> Claude</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_2"><span class="outline__number">7.2</span> Gemini</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">コードレビューとは</h2>

コードレビューとは、開発者が書いたコードを他の開発者が検査し、フィードバックを提供するプロセスです。  
主なレビュー方法には以下のようなものがあります

<ul>
<li><strong>ペアプログラミング</strong>：リアルタイムでのレビュー</li>
<li><strong>フォーマルレビュー</strong>：計画的な会議形式のレビュー</li>
<li><strong>プルリクエストベース</strong>：GitHubなどで行う非同期レビュー</li>
<li><strong>ツール支援レビュー</strong>：静的解析ツールを活用したレビュー</li>
</ul>

これらのレビュー方法のフローとしては大きな差はありませんが、基本的なフローは以下の通りです

<ol>
<li>コード変更の提出</li>
<li>レビュアーによる確認</li>
<li>フィードバックの提供</li>
<li>修正と再レビュー</li>
<li>承認と取り込み</li>
</ol>

他レビュー方法と比較するとペアプログラミングに関してはこのようなフローを行っている実感はないと思いますが、指示するナビゲーターとコードを記述するドライバーで行うもので、上記のフローを基に紐どいていくと、指示によりコードを記述し、ナビゲーターが確認しフィードバックも同時に行い、修正と再度レビューして承認するというようなフローをリアルタイムで行っているものと考えられます。

このプロセスを通じて、コードの品質向上と知識共有が図られています。

<h2 id="outline_1__2">コードレビューの価値</h2>

複数メンバーによる開発においてコードレビューは必要不可欠なものになっています。  
一人が読みづらいコードを書いてしまうだけでも、全体に影響を及ぼしかねないものになる恐れがあります。  
そのような場合にコードレビューを行うことで、コード全体の品質が保たれ、コーディング知識の共有などによりチーム全体の向上にもつながっていきます。

良いコードレビューには次のような価値があります

<ul>
<li><strong>コード品質の向上</strong>：バグの早期発見、パフォーマンス改善</li>
<li><strong>知識の共有とチーム学習</strong>：暗黙知の共有、技術向上</li>
<li><strong>コーディング標準の維持</strong>：一貫性のあるコードベース</li>
<li><strong>チーム文化の醸成と帰属意識</strong>：協力的な開発環境</li>
<li><strong>技術的負債の蓄積防止</strong>：長期的なメンテナンス性の向上</li>
</ul>

<h2 id="outline_1__3">コードレビューの課題</h2>

コードレビューを行うことで様々なメリットがありましたが、メリットだけではありません。

実際にレビューを導入する際には、以下のような課題が生じることがあります

<ul>
<li><strong>レビューに費やす時間</strong>：貴重な開発リソースの消費</li>
<li><strong>レビュー品質のばらつき</strong>：レビュアーの経験や知識による差</li>
<li><strong>フィードバックの遅延</strong>：開発サイクルの長期化</li>
<li><strong>主観的な判断と感情的摩擦</strong>：チーム間の不和</li>
<li><strong>レビュアーの確保難</strong>：特に専門知識が必要な場合</li>
</ul>

特にレビュー時間は貴重な開発リソースを消費するため、効率化の余地が大きいといえます。大規模な開発になればなるほどコードレビューに費やされるリソースは比例して増大していくものと思います。

コードレビューを専門とする人がいれば話は変わりますが、多くの場合は開発を共にするチームメンバー間でレビューを分担しています。これにより、本来のコード開発時間が圧迫され、プロジェクトの進行速度に影響することも少なくありません。

<h2 id="outline_1__4">リーダブルコードの観点</h2>

今回はオライリーから出版されている「リーダブルコード」の観点を踏まえて今回のAIによるコードレビューに当てはめてみたいと思います。

リーダブルコードが提唱するコードの原則は以下の通りです。

*「コードは他の人が最短期間で理解できるように書かなければならない」 – リーダブルコード*

複数メンバーによる開発においてコードが最短期間で理解できるようなものであることは、本質的な目的を表している原則だと思います。

コードをレビューするためにはそのコードを理解することが必然になります。  
そのためリーダブルコードの原則のように、最短で理解できるようなコードを求めることはコードレビューにおいても大事な要素であると考えられます。

[![](images/img-01-212x300.jpg)](https://www.oreilly.co.jp/books/9784873115658/)

リーダブルコードの核は「理解するまでにかかる時間」を短くすることにあります。  
単にコードが短いことより理解しやすいことを優先し、「他の意味と間違えられることはないか」を常に考えることが重要です。

こうした基準を活用する価値として

<ul>
<li>共通言語としての活用（「これはリーダブルコードの〇〇だね」）</li>
<li>デザインパターンのカタログ的な考え方</li>
<li>チーム全体のコード品質向上</li>
</ul>

これらの原則は、AIによるコードレビューを考える上でも重要な指針となります。

<h2 id="outline_1__5">AIによるコードレビューの可能性</h2>

コードレビューの課題としてレビューに費やされるリソースの確保などが主になります。  
その課題をAIを使って解決し、コードレビューの効率化を計れる可能性を考えてみます。

<h3 id="outline_1__5_1">AIによるレビュアーが特に得意とするもの</h3>

AIは人間が処理するには時間がかかる単純作業などを短時間で処理することができるのがメリットと思います。  
現にデータをまとめる際などにはAIを通してデータの整理を行ったり、日常業務などでも活用されていると思います。

今回のコードレビューにおいても同じように活用はできるものと考えています。

AIは以下の点で特に効果を発揮します

<ul>
<li><strong>パターン認識と一貫性チェック</strong>：コーディング規約への準拠</li>
<li><strong>大量のコードの高速処理</strong>：人間よりも多くのコードを短時間で分析</li>
<li><strong>ベストプラクティスとの比較</strong>：既知のパターンとの照合</li>
<li><strong>24時間365日稼働可能</strong>：時間的制約のない対応</li>
</ul>

パターン認識と一貫性チェック、大量コードの高速処理は大きなメリットと思います。  
コードレビューの課題であった時間的リソースの確保の問題を大幅に解決できるものになり得ますね。

<h3 id="outline_1__5_2">人間のレビュアーが得意とするもの</h3>

一方で、人間のレビュアーは以下の点で優れていると考えられます

<ul>
<li><strong>コンテキストの理解</strong>：プロジェクト背景や開発経緯の理解</li>
<li><strong>意図の把握</strong>：コードの目的と実装の一致</li>
<li><strong>ビジネス要件との整合性</strong>：機能的要件の満足度</li>
<li><strong>創造的な代替案の提示</strong>：より良い設計の提案</li>
</ul>

コンテキストの理解などAIでは考慮ができづらい内容については、人間によるコードレビューが必要になってくるものと思います。  
もちろん進化し続けているAIが補ってくることも考えられますが、意図しないコードレビューが行われる可能性も考えられるため少なくとも人間によるレビューは必要になってくるのではないかと考えています。

<h2 id="outline_1__6">AIと人間の協働によるコードレビュー</h2>

AIと人間によるコードレビューについてそれぞれの強みについてまとめてみましたが、AIによる時間的リソースの確保ができたりとメリットはありました。一方で人間じゃないと確認できないようなコンテキストの理解などはまだまだ人間によるコードレビューが必要になるという印象です。

どちらか一方だけでコードレビューをすることはまだ難しいという点から、AIと人間それぞれの強みを活かした協働モデルとして、以下のようなフローが考えてみました

<ol>
<li><strong>AIによる自動レビュー</strong>：基本的なエラーや一貫性の問題を自動チェック</li>
<li><strong>開発者によるAIフィードバックへの対応</strong>：機械的な問題の修正</li>
<li><strong>人間によるフォーカスを絞ったレビュー</strong>：コンテキストや意図の理解など</li>
<li><strong>AIモデルへのフィードバック</strong>：より精度の高い自動レビューへつなげる</li>
</ol>

どちらの強みも踏まえたコードレビューの協働モデルは、AIによる大量のコード高速処理や一貫性チェックといった、人間が時間を費やしてしまうものを対応してもらい、以降のコンテキストや要件の整合性など人間が確認するべき内容についてレビューするようなフローになってくるものと思います。  
全体的なコード品質をAIでレビューし、整理されたコードを基に人間によるコードレビューを行うことでより品質の高いコードレビューを提供できるようになるのではないかと思います。

<h2 id="outline_1__7">実際にAIによるコードレビューを試してみた</h2>

先の協働モデルを行うために、AIに先述したリーダブルコードの要約をナレッジとして登録し、AIによるコードレビューを試してみます。

今回は以下を利用しました。

<ul>
<li>Claude 3.7 Sonnet</li>
<li>Gemini 2.0 Flash</li>
<li><a class="wp-editor-md-post-content-link" href="https://gist.github.com/AKB428/b8970cea987577ec93c2">リーダブルコードの要約 (AKB428さんによる要約)</a></li>
</ul>

<h3 id="outline_1__7_1">Claude</h3>

簡単なコードレビューを試す方法に、Claudeには [プロジェクト](https://support.anthropic.com/ja/articles/9517075-%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%A8%E3%81%AF%E4%BD%95%E3%81%A7%E3%81%99%E3%81%8B) という機能があります。

<blockquote><p>
  プロジェクトは、Claude ProまたはClaude for Workプランのユーザーが、独自のチャット履歴とナレッジベースを持つ自己完結型のワークスペースを作成できるようにします。各プロジェクト内で、ドキュメントをアップロードし、コンテキストを提供し、Claudeと集中的なチャットを行うことができます
</p></blockquote>

つまりは用意したドキュメントのコンテキストを提供して、それを基にチャットを行うことができるというものです。Claude Proプランが必要ではありますが、簡単な方法で行えるというところで今回はこちらを使用していきます。

Claudeのクライアントからプロジェクトを作成し、プロジェクトナレッジを設定します。

![](images/img-02.png)

先ほどのリーダブルコードの要約を読み込んでもらい、こちらから提示するコードに対してレビューをしてもらうような指示を与えています。

簡単なコードで試してみます。  
以下のコードは、HTMLドキュメント内の空の入力フィールドを検索するJavaScript関数です。具体的には「input1」、「input2」というように連番のIDを持つ入力要素を順番に調べ、最初に見つかった空の入力フィールドに新しい値を設定します。  
シンプルですが、今回AIによるコードレビューの効果を確認するために、変数の使い方や制御フローに改善の余地があるものにしています。

<pre><code class="language-js line-numbers">var setFirstEmptyInput = function (new_value) {
    var found = false;
    var i = 1;
    var elem = document.getElementById('input' + i);
    while (elem !== null) {
        if (elem.value === '') {
            found = true;
            break;
        }
        i++;
        elem = document.getElementById('input' + i);
    }
    if (found) elem.value = new_value;
    return elem;
};
</code></pre>

AIからは次のように返されます。

---

**リーダブルコードの観点からのコードレビュー**

提示されたコードをリーダブルコードの原則に沿ってレビューします。

**コードの分析**

このコードは空の入力欄を見つけて値を設定する関数です。ID が “input1”, “input2” などの命名パターンに従った要素を順番に検索しています。

**改善ポイント**

<ol>
<li>制御フロー変数の使用<br/>
<code>found</code> 変数はリーダブルコードでいう「<strong>制御フロー変数</strong>」の典型例です。このような変数はコードの流れを追いにくくします。</li>
<li>重複コード<br/>
<code>elem = document.getElementById('input' + i)</code> がループの外と中で2回出現しています。DRY（Don’t Repeat Yourself）原則に反しています。</li>
<li>ブロック構造の不明瞭さ<br/>
最後の <code>if (found)</code> が1行で書かれており、視覚的にブロック構造がわかりにくくなっています。</li>
<li>関数の目的と名前の不一致<br/>
関数名 <code>setFirstEmptyInput</code> は「最初の空入力欄を設定する」ことを示していますが、関数は設定した要素を返しています。名前と振る舞いが完全に一致していません。</li>
</ol>

**リファクタリング提案**

<pre><code class="language-javascript line-numbers">var setFirstEmptyInput = function (new_value) { 
   for (var i = 1; true; i++) {
      var elem = document.getElementById('input' + i); 

      // 要素が見つからなければ検索終了
      if (elem === null) {
         return null; // 空の入力欄が見つからなかった
      }

      // 空の入力欄が見つかったら値を設定して返す
      if (elem.value === '') { 
         elem.value = new_value; 
         return elem; 
      }
   } 
};
</code></pre>

**改善の説明**

<ol>
<li><strong>ガード節の適用</strong>: 早期リターンを使って制御フローをシンプルにしました</li>
<li><strong>制御フロー変数の除去</strong>: <code>found</code> 変数を完全に除去しました</li>
<li><strong>whileループからforループへ</strong>: 変数の初期化とインクリメントを1か所にまとめました</li>
<li><strong>コードの重複を排除</strong>: 要素の検索を一か所にまとめました</li>
<li><strong>適切なコメント</strong>: コードの意図を明確にするコメントを追加しました</li>
<li><strong>改行と空白</strong>: 視覚的に処理の区分を示す空白行を入れました</li>
</ol>

**追加の提案**

関数名と戻り値の一貫性を高めるためには、次のいずれかの対応も検討できます

<ol>
<li>関数名を <code>findAndSetFirstEmptyInput</code> に変更して、要素を検索して設定する目的を明確にする</li>
<li>または、設定が成功したかどうかのブール値を返す形に変更して、関数名との一致を高める</li>
</ol>

これらの改善により、「コードを理解するための時間」が短縮され、メンテナンス性が向上します。

---

上記のようにリーダブルコードの要約の観点に則ってレビューをしてくれました。  
簡単なコードではありましたが、大量なコードでも同様な結果を得られました。

<h3 id="outline_1__7_2">Gemini</h3>

GeminiにもClaudeのプロジェクトと同じような機能に [Gem](https://support.google.com/gemini/answer/15236405?hl=ja) があります。

<blockquote><p>
  目的と設定に関するすべての情報を含めて Gem を作成するか、特定のアクション用に作られたプリメイド Gem を使用すれば、同じような指示で特定のトピックについて調べる際の手間を減らすことができます。独自のニーズに合わせて個別の Gem を作成し、それを再利用して Gemini アプリでのプロンプトと質問を簡略化できます。
</p></blockquote>

ClaudeはProなど有料プランでないとプロジェクトという機能が使えないものでしたが、GeminiのGemは無償で利用することができますので、より簡単に試しやすいと思います。

Claudeのプロジェクトと同じようにGeminiのGemでも指示を設定します。

![](images/img-03.png)

先ほどと同じように簡単なコードで試してみます。

以下のコードをチャットします。

<pre><code class="language-js line-numbers">var setFirstEmptyInput = function (new_value) {
    var found = false;
    var i = 1;
    var elem = document.getElementById('input' + i);
    while (elem !== null) {
        if (elem.value === '') {
            found = true;
            break;
        }
        i++;
        elem = document.getElementById('input' + i);
    }
    if (found) elem.value = new_value;
    return elem;
};
</code></pre>

AIからは次のように返されます。

---

はい、承知いたしました。「リーダブルコード」の考え方に則って、提示されたJavaScriptのコードをレビューします。

このコードは、最初に値が空のinput要素を探し、そこに`new_value`を設定する関数のようですね。

**レビューポイント**

<ol>
<li><strong>制御フロー変数の削除 (9章)</strong>: <code>found</code> 変数は、ループ内で空のinput要素が見つかったかどうかを示す制御フロー変数として使われています。ループを途中で抜ける <code>break</code> 文と組み合わせることで、この変数を削除し、より直接的なコードにできます。
</li>
<li>
<p><strong>変数のスコープを縮める (9章)</strong>: <code>elem</code> 変数は <code>while</code> ループの外でも宣言されていますが、ループ内でのみ使用されます。変数のスコープをループ内に限定することで、コードの可読性と保守性を向上させることができます。</p>
</li>
<li>
<p><strong>早期リターンによるネストの削減 (7章)</strong>: 空のinput要素が見つかった場合、すぐに値を設定して関数からリターンすることで、<code>if (found)</code> のブロックをなくし、ネストを浅くできます。また、要素が見つからなかった場合の処理も明確にできます。</p>
</li>
<li>
<p><strong>マジックナンバーの排除 (該当する場合)</strong>: <code>'input' + i</code> のような文字列結合は、input要素のID生成規則がコード中に直接書かれているため、変更があった場合に複数の箇所を修正する必要があります。もしこの規則が複数箇所で使われている場合は、定数として定義することを検討しても良いでしょう。</p>
</li>
</ol>

**改善案**

上記の点を踏まえ、コードを以下のように改善できます。

<pre><code class="language-javascript line-numbers">var setFirstEmptyInput = function (new_value) {
    var i = 1;
    while (true) {
        var elem = document.getElementById('input' + i);
        if (elem === null) {
            return null; // 見つからなかった場合を明示的に返す
        }
        if (elem.value === '') {
            elem.value = new_value;
            return elem;
        }
        i++;
    }
};
</code></pre>

**改善点**

<ul>
<li><code>found</code> 変数を削除し、ループ内で条件が満たされたらすぐに <code>return</code> するように変更しました。</li>
<li><code>elem</code> 変数のスコープを <code>while</code> ループ内に限定しました。</li>
<li>無限ループ (<code>while (true)</code>) を使用し、要素が見つからなかった場合は <code>return null</code> で明示的に示すようにしました。これにより、ループの終了条件がより明確になります。</li>
</ul>

この改善案は、元のコードよりも制御フローがシンプルになり、変数の役割が明確になるため、より理解しやすいコードになったと考えられます。

もし、input要素のID生成規則が複雑である場合や、他の場所でも使用されている場合は、その規則を定数として定義することを検討してみてください。例えば以下のようになります。

<pre><code class="language-javascript line-numbers">const INPUT_ID_PREFIX = 'input';

var setFirstEmptyInput = function (new_value) {
    var i = 1;
    while (true) {
        var elem = document.getElementById(INPUT_ID_PREFIX + i);
        if (elem === null) {
            return null;
        }
        if (elem.value === '') {
            elem.value = new_value;
            return elem;
        }
        i++;
    }
};
</code></pre>

このようにすることで、ID生成規則の変更に強く、保守性の高いコードになります。

いかがでしょうか？このレビューが、よりリーダブルなコードを書くための一助となれば幸いです。他に気になる点や、さらにレビューしてほしいコードがあれば、遠慮なくお申し付けください。

---

GeminiでもClaudeと同じようにリーダブルコードの要約に則ってレビューしてくれていることがわかります。

ClaudeとGeminiの双方からアウトプットされたコードには、多少の違いはあるものの改善点はおおよそ同様に示されているものと思います。

このようにAIで一貫性やパターン認識を事前にチェックしてもらい、その後から人間によるコードレビューを行うというフローを実施することで、時間的リソースの確保ができるかつコードレビュー品質も上げられるものと思います。

<h2 id="outline_1__8">まとめ</h2>

AIによるコードレビューは、人間のレビュアーを完全に置き換えるものではなく、むしろ補完するものとして考えるべきだと思います。  
AIが機械的かつ一貫性のあるチェックを担当し、人間のレビュアーはより文脈に依存する部分に集中することで、コードレビューの効率と品質の両方を向上させることが期待できるものになっていくと思います。  
特に技術標準化を進める上では、AIによるコードレビューは大きな助けとなると思います。新規事業の立ち上げ時や既存プロジェクトの移行時などに、一貫したコード品質を維持することが容易になってくるのではないかと思います。

実際に導入するステップとしては以下のようなフローになると思います。

<ol>
<li><strong>AIレビューツールの選定</strong>: GitHub Copilot, Claude, Geminiなど目的に合ったツールを選ぶ</li>
<li><strong>レビュー基準の設定</strong>: リーダブルコードなどの原則をAIに理解させる</li>
<li><strong>ハイブリッドワークフローの確立</strong>: AI→人間の二段階レビュープロセスを構築する</li>
<li><strong>継続的な改善</strong>: AIのフィードバックを記録し、精度を向上させる</li>
</ol>

昨今では[GitHub Copilotによるコードレビュー](https://docs.github.com/ja/copilot/using-github-copilot/code-review/using-copilot-code-review)も提供されています。  
プルリクエストしたコードに対してレビューしフィードバックをくれるといった機能もあり、導入もしやすくハードルを下げてくれているものになっています。

AIによるコード生成自体はまだ発展途上の面もありますが、コードレビューという限定的な用途では、AIの強みを最大限に活かすことができます。今後もAIの進化とともに、より高度なコードレビューが可能になり、開発プロセス全体の効率化が進むことを期待しています！
