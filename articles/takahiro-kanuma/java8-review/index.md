---
title: Java8 Gold ProgrammerがJava8を復習する
published: '2021-06-24'
updated: '2026-03-12'
categories:
- programming
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。CTO室の神沼(@t_kanuma)です。 私はJava(Spring、Java EE)でのWebシステム開発がキャリアの中で一番長く、以下のOracleの資格を有しているほどにはJ
  […]
cover: images/1418136-768x576.jpg
thumbnail: images/1418136-375x281.jpg
legacy_images:
  1418136-768x576.jpg: /wp-content/uploads/2021/06/1418136-768x576.jpg
  1418136-375x281.jpg: /wp-content/uploads/2021/06/1418136-375x281.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。CTO室の神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。  
私はJava(Spring、Java EE)でのWebシステム開発がキャリアの中で一番長く、以下のOracleの資格を有しているほどにはJavaが好きです。(Javaが持つ隙のない一貫性が好きです。)

<ul>
<li>Java SE6 Programmer</li>
<li>Java SE7 Gold Programmer</li>
<li>Java SE8 Gold Programmer</li>
<li>Java EE5 Web Component Developer</li>
<li>Java EE6 Enterprise Java Beans Expert</li>
<li>Java EE6 Java Persistence API Expert</li>
</ul>

しかしここ数年は、クラウドインフラの設計構築や、プログラミングにおいてもPythonやJSを使うことが多くJavaとは少し疎遠になっていました。そうこうしているうちに、Spring Bootは2に、Springは5にバージョンアップしてマイクロサービスアーキテクチャに対応しているし、Java EEはOracleを離れてJakarta EEになっているし、SEはライセンス体系に大きな変更があり、いつの間にかLTS対象は11に、最新は16までバージョンアップしていました。

ちょっとキャッチアップしなきゃあかーんと思い、まずはSE Gold Programmerの資格を11にアップデートすることを目標に定めました。しかしそこで思いました。  
いや待て、まずは謙虚に8の復習から始めた方が良さそうだと・・・

この記事は、自分のGitHubの学習用リポジトリを漁り、あーそうそうこうだった、あーだったと、かなりの今更感を伴いながらJava 8をゆるゆるふわふわっと復習して、Tips的にまとめた記事です。箸休め程度にお読みください。

なお、復習の対象はJava7からのアップデート事項のみに絞ります。  
Lambda関数とStream APIの話が中心です。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 始めに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 1. インターフェイス</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 1.1 defaultメソッド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 1.2 defaultメソッドの継承</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 1.3 staticメソッド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 1.4 @FunctionalInterface</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 2. Lambda式の変数</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 2.1 パラメータ変数のスコープ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 2.2 エンクロージングスコープへのアクセス</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 3. Stream APIでのCollection操作</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 3.1 Iterable#forEach(..)、Stream#forEach(..)での注意点</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 3.2 中間メソッドと終端メソッド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 3.3 フィルタリング</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> 3.4 マッピング</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5"><span class="outline__number">4.5</span> 3.5 groupingと集約</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_6"><span class="outline__number">4.6</span> 3.6 集約系をもっと</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_7"><span class="outline__number">4.7</span> 3.7 match系</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_8"><span class="outline__number">4.8</span> 3.8 Parallel Stream</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 4. その他</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> Concurrency UtilitiesにおけるFutureの進化</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 終わりに</a></li></ul>
</div>

<h2 id="outline_1__1">始めに</h2>

それまでのJavaの進化の流れとは毛色が異なるLambda関数の導入は衝撃が大きかった記憶があります。Java 8のリリースは2014年ですが、導入の大きな理由を推測すると、クラウドネイティブ/マイクロサービスアーキテクチャ時代の到来を告げるころであり、イベント駆動プログラミングの重要性が高まってきていたこと、そしてIoT/AI時代の到来を告げるころであり、Hadoop/Sparkの台頭と共にビッグデータ処理/分析の重要性が高まってきていたことがあげられます。

<p>後者においてデータ処理における基本は、以下の処理の流れと思っていますが、<br/>
1. 生データを構造化する。<br/>
2. 構造化したデータをグルーピングして集約する。<br/>
3. 集約したデータを可視化する。</p>

この流れにおいて、Lambda式/Stream APIを使うことで上記1と2のコードを素早く、そして柔軟に書けるようになりました。

Lambda式の表記法は無名関数のそれとして昔から関数型言語ではあるものだという認識です。Java8のリリースが2014年ですが、JSでもES6での大幅アップデートの中の1つとして、Arrow関数記法が導入されたのが2015年。これも時代の流れだったのかなと思うと興味深いところです。

私は以前、HDFS/Sparkを使ったIoTデータ分析系のR&D/PoCをやっていました。（その時はPythonを選択しました。）その際に思ったのは、アプリをJavaで書くとなると実際はHadoop/SparkのAPIを利用する訳で、Java 8のAPIは使わないのでは？ということです。では、Lamda関数/Stream APIをガッツリ使うところははどこになるのかと考えたところ・・・個人的な意見ですがそれはFaaSです。FaaSはマイクロサービスを構成する小さなREST APIや様々なイベントソースに対するハンドラー、スモールデータに対する分析処理に向いている思います。そしてFaaSといえばAWS Lambda…もしかしたらAWS Lambdaのサービス名の由来は、これまで話してきた無名関数の表記であるLambda式から来ているのかもしれないと思うと興味深いです。

最後に、一貫性を強く持つガチガチのオブジェクト指向言語であるJavaにどう関数を導入したのか？について述べて本編に入りたいと思います。  
Java設計者は関数を独立させて導入せず、馴染みのあるインターフェイスと関連付けることで既存の枠組みとのスムースさを保った印象です。具体的にはメソッドを1つだけ持つインターフェイスを実装する無名クラスのインスタンスを関数としました。そしてこのインターフェイスを関数型インターフェイス(Functional Interface)と名付けました。

<h2 id="outline_1__2">1. インターフェイス</h2>

<h3 id="outline_1__2_1">1.1 defaultメソッド</h3>

defaultメソッドが導入されたことで、インターフェイスが実装を持つことができるようなりました。しかしインターフェイスはこれまで通りインスタンスフィールドを持てるわけではありませんし、抽象クラス無しにprotectedメソッドを要するTemplate Methodパターンは実装できません。defaultメソッドで可能な実装が限られていることを考えれば抽象クラスはまだまだ健在だと思います。

<h3 id="outline_1__2_2">1.2 defaultメソッドの継承</h3>

普通のクラス間におけるインスタンスメソッドの継承と同様に、インターフェイス間でdefaultメソッドをオーバーライドすることが可能です。  
またJava8は多重継承を許可してはいません。例えば以下のようなクラスAがあるとして、同じメソッドシグネチャを持つdefaultメソッドがCとDに、インスタンスメソッドがBにあるとするとクラスA自身でオーバーライドしない限り、コンパイルエラーになります。

<pre><code class="language-java line-numbers">public class A extends B implements C,D {
  ...
}
</code></pre>

<h3 id="outline_1__2_3">1.3 staticメソッド</h3>

defaultメソッドはインスタンスメソッドですが、それだけでなくstaticメソッドもインターフェイスに持てるようになりました。これによりCollectionインターフェイスに対するCollectionsクラスのような、Util系のクラスを別に作成しなくてもよくなりました。（合体させた結果、あまりに多くのメソッドを持つ場合はクラス全体の見通しが悪くなるため、別にした方が良いと思いますが。）

<h3 id="outline_1__2_4">1.4 @FunctionalInterface</h3>

あるインターフェイスを関数型インターフェイスとしてプログラマに扱ってもらうためにこのアノテーションの付与は任意ですが、以下の理由でつけた方がいいと考えます。

<ul>
<li>そのインターフェイスが関数型の要件を満たしていない場合にコンパイルエラーになる。</li>
<li>プログラマが、そのインターフェイスが関数型、つまりラムダ式で実装する用のものだと認識できる。</li>
</ul>

また、複数のメソッドを持つ既存のインターフェース内の1つのメソッドをラムダ式で実装したい場合、つまり既存のインターフェイスを関数型にしたい場合、ラムダ式用のメソッド以外をdefaultメソッドとして実装することで、それが可能になります。（ただし、defaultメソッドに意味のある実装ができる場合に限った方がいいと思いますが。nullだけなど意味のないdefaultでは実装するクラスでオーバーライドし忘れた時が怖いです。）

<h2 id="outline_1__3">2. Lambda式の変数</h2>

<h3 id="outline_1__3_1">2.1 パラメータ変数のスコープ</h3>

ラムダ式のパラメータ変数のスコープはそのラムダ式が存在するスコープになります。変数名がかぶるとコンパイルエラーになるので気をつけましょうという単純な話です。

<h3 id="outline_1__3_2">2.2 エンクロージングスコープへのアクセス</h3>

Java8以前より、無名クラスからエンクロージングスコープのローカル変数（メソッド引数含む）にアクセスすることが可能でこれによりクロージャを生成できました。その際に、アクセスするローカル変数にはfinalをつけなくてはなりませんでした。Java8ではfinalをつけなくても、”実質的にfinal”であればアクセスすることができます。Lambda関数も無名クラスのインスタンスであるわけですから、同じようにエンクロージングのローカル変数にアクセスが可能です。ちなみにfinalにする理由は、外側内側双方からの変更できてしまうと複雑度が増すから。またRunnable、Callableを実装したマルチスレッド処理の場合、スレッドセーフではなく競合状態が起きてしまうリスクがあるからだと個人的に思っています。

<h2 id="outline_1__4">3. Stream APIでのCollection操作</h2>

<h3 id="outline_1__4_1">3.1 Iterable#forEach(..)、Stream#forEach(..)での注意点</h3>

Integerはイミュータブルオブジェクトであるため、forEachでの処理が、それを呼び出したオブジェクトに反映されません。（ミュータブルであれば反映される。）

<pre><code class="language-java line-numbers">List&lt;Integer&gt; nums = Arrays.asList(1,2,3); 
nums.forEach(x -&gt; x++);
// 1,2,3
nums.forEach(System.out::println);      
</code></pre>

<h3 id="outline_1__4_2">3.2 中間メソッドと終端メソッド</h3>

中間メソッド(filter, peek, map, distinct, sorted, skipなど)は終端メソッド(forEach, reduce, collect, count, min, max, allMatch, findAnyなど)が呼び出されるまで処理を遅延します（遅延実行、非同期実行）。以下のコードにおいてforEachをコメントアウトした場合、filterもpeekもmapも実行されません。

<pre><code class="language-java line-numbers">List&lt;Character&gt; grades = Arrays.asList('A', 'B', 'C');
grades.stream().
// これらは全て、中間メソッド
filter(x -&gt; x == 'A')
.peek(System.out::println)
.map(x -&gt; x == 'A' ? 'S' : x)
// 終端メソッド
.forEach(x -&gt; System.out.println("new grade : " + x));
</code></pre>

<h3 id="outline_1__4_3">3.3 フィルタリング</h3>

条件に合致する要素のみ取得するのであればStream#filter(..)がシンプルですが、合致しない要素も残したい場合はCollectors.partitioningBy(..)が使えます。

<pre><code class="language-java line-numbers">Stream&lt;Integer&gt; nums = Stream.of(2, 3, 5, 7, 11, 13, 17, 19);

// collectで返される型は、Map&lt;Boolean, List&lt;Integer&gt;&gt;
// このMapから、get(true)で合致するList、get(false)で合致しないListを取得できる。
Stream&lt;Integer&gt; filteredNums = nums.collect(Collectors.partitioningBy(num -&gt; {
    return num &gt; 5 &amp;&amp; num &lt; 15;
})).get(true).stream();

//7,11,13
filteredNums.forEach(System.out::println);
</code></pre>

<h3 id="outline_1__4_4">3.4 マッピング</h3>

シンプルなマッピングにはStream#map(..)が使えますが、

<pre><code class="language-java line-numbers">List&lt;String&gt; list = Arrays.asList("a", "ab", "abc");
Function&lt;String, Integer&gt; f = x -&gt; x.length();
list.stream().map(f).forEach(y -&gt; System.out.println("Length: " + y);
</code></pre>

例えばあるインスタンスからインスタンスフィールドをKey-ValueにしたMapを作りたいような場合は、Collectors.toMap(..)が使えます。

<pre><code class="language-java line-numbers">List&lt;Book&gt; books = Arrays.asList(
    new Book("Foo", 2000), 
    new Book("Bar", 3000),
    new Book("Baz", 4000)
);

Map&lt;String, Double&gt; bookMap = books.stream().
    collect(Collectors.toMap(book -&gt; book.getTitle(), book -&gt; book.getPrice()));

BiConsumer&lt;String, Double&gt; consumer = (title, price) -&gt; {
    if (title.startsWith("F")) {
        System.out.println(price);
    }
};

// 2000
bookMap.forEach(consumer);
</code></pre>

<h3 id="outline_1__4_5">3.5 groupingと集約</h3>

GroupingにはCollectors.groupingBy(..)を利用します。  
以下は要素の文字数をキーにグルーピングし、Collectors.countingでグループの個数をカウントしています。

<pre><code class="language-java line-numbers">List&lt;String&gt; languages = Arrays.asList("java", "python", "javascript", "c", "dart");
Map&lt;Integer, Long&gt; data = languages.stream().collect(Collectors.groupingBy(
        String::length,
        Collectors.counting()));

// 1=1, 4=2, 6=1, 10=1
data.entrySet().forEach(System.out::println);
</code></pre>

以下はカテゴリをキーにグルーピングをして、Collectors.averagingDouble(..)でカテゴリごとの値段の平均を算出しています。

<pre><code class="language-java line-numbers">// Itemオブジェクトはフィールドにアイテム名、カテゴリ、値段を持つ。
List&lt;Item&gt; items = Arrays.asList(new Item("Pen", "Stationery", 300), new Item("Pencil", "Stationery", 200),
        new Item("Eraser", "Stationery", 100), new Item("Milk", "Food", 200), new Item("Eggs", "Food", 300));

Map&lt;String, List&lt;Item&gt;&gt; categoryMap = items.stream().collect(Collectors.groupingBy(Item::getCategory));

ToDoubleFunction&lt;Item&gt; func = item -&gt; item.getPrice();
categoryMap.forEach((key, value) -&gt; {
    double avgPrice = value.stream().collect(Collectors.averagingDouble(func));
    // Stationary : 200
    // Food : 250
    System.out.println(key + " : " + avgPrice);
});
</code></pre>

<h3 id="outline_1__4_6">3.6 集約系をもっと</h3>

Streamインタフェースではなく、IntStreamやDoubleStreamインターフェイスに変換すると引数なしの集約メソッドを使えます。

以下はIntStream、Streamインターフェイスそれぞれを使って最大値を求めています。

<pre><code class="language-java line-numbers">// IntStreamに変換
List&lt;Integer&gt; ls = Arrays.asList(10, 47, 33, 23);
OptionalInt max1 = ls.stream().mapToInt(x -&gt; x).max();
// 47
System.out.println(max1.getAsInt()); 

//Streamのまま
Optional&lt;Integer&gt; max2 = ls.stream().max(Comparator.comparing(y -&gt; y));
System.out.println(max2.orElse(0)); 

// 最大値の算出はreduceメソッドでも可能
Optional&lt;Integer&gt; max3 = ls.stream().reduce((a, b) -&gt; a &gt; b ? a : b);
System.out.println(max3.orElse(0));
</code></pre>

以下は、合計値を算出しています。

<pre><code class="language-java line-numbers">// IntStreamに変換
double sum = ls.stream().mapToInt(x -&gt; x).sum();
System.out.println(sum);

// Stream#reduce(..)でも算出可能
System.out.println(ls.stream().reduce(0, (a, b) -&gt; a + b));
</code></pre>

<h3 id="outline_1__4_7">3.7 match系</h3>

match系のメソッドはbooleanを返します。

<pre><code class="language-java line-numbers">List&lt;Integer&gt; list = Arrays.asList(11, 22, 33, 44, 55, 66);
Stream&lt;Integer&gt; stream = list.Stream();

// 全ての要素が条件にマッチしなければ真
// True
System.out.println(stream.noneMatch(x -&gt; x % 11 &gt; 0));

// 全ての要素が条件にマッチすれば真
// True
System.out.println(stream.allMatch(x -&gt; x % 11 == 0));

// 要素のうちどれかが条件にマッチすれば真
// True
System.out.println(stream.anyMatch(x -&gt; x == 11));
</code></pre>

<h3 id="outline_1__4_8">3.8 Parallel Stream</h3>

ストリーム処理はマルチスレッドで並列化することができます。

<pre><code class="language-java line-numbers">List&lt;Integer&gt; list = Arrays.asList(1,2,3,4);
list.parallelStream().
//ストリームを並列化しているので、mapは複数スレッドで処理される。
map(x -&gt; x*x).
//forEachOrderedのため、ここでの処理は直列化される。
//コードの記述順に処理されるため、結果は必ず1,4,9,16になる。
forEachOrdered(System.out::println);
</code></pre>

<h2 id="outline_1__5">4. その他</h2>

<h3 id="outline_1__5_1">Concurrency UtilitiesにおけるFutureの進化</h3>

Java 8 から `CompletableFuture` が導入され、非同期処理をより柔軟に扱えるようになりました。  
従来の `Future` では `get()` で結果を待ち受ける使い方が中心でしたが、`CompletableFuture` ではタスク完了後に実行する処理をあらかじめ登録しておけるため、非同期処理の流れを連鎖的に記述できます。

このスタイルは JavaScript の `Promise` による非同期処理とよく似ており、複数の非同期処理の組み合わせや、全タスク完了後の後続処理などを、比較的わかりやすく表現できます。

<pre>CompletableFuture.supplyAsync(() -&gt; {
/** 別スレッドでの処理 **/
return doTask();
}).whenComplete((result, exception) -&gt; {
/** タスク完了後の処理
* 非 Async 系メソッドであるため、
* 多くの場合は前段の処理を完了させたスレッドで実行される
*/
});</pre>

<h2 id="outline_1__6">終わりに</h2>

記憶が蘇り感覚が戻ってきました！  
さらに復習を深めつつ、SE 11 Gold Programmerを目指し学習を始めたいと思います！そして学習したことをまた記事にできたらと思います。  
最後までお読みいただきありがとうございました。
