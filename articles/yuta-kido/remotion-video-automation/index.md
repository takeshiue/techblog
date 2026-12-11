---
title: Remotionで動画編集を自動化できるのか試してみた
published: '2026-03-19'
updated: '2026-03-22'
categories:
- frontend
summary: こんにちは。GMOグローバルサイン・ホールディングスのCTO室所属、城戸(@sutobu000)です。 今回は、RemotionというReactベースの動画生成フレームワークを使って、社内動画の編集作業を自動化できるのか試してみた話を紹介します。
  R […]
cover: images/remotion-thumbnail-768x429.png
thumbnail: images/remotion-thumbnail-375x209.png
legacy_images:
  remotion-img-01-1-1024x559.png: /wp-content/uploads/2026/03/remotion-img-01-1-1024x559.png
  remotion-thumbnail-768x429.png: /wp-content/uploads/2026/03/remotion-thumbnail-768x429.png
  remotion-thumbnail-375x209.png: /wp-content/uploads/2026/03/remotion-thumbnail-375x209.png
---

こんにちは。GMOグローバルサイン・ホールディングスのCTO室所属、城戸([@sutobu000](https://x.com/sutobu000))です。

今回は、**Remotion**というReactベースの動画生成フレームワークを使って、社内動画の編集作業を自動化できるのか試してみた話を紹介します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> Remotionとは</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> レンダリングの仕組み</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> 開発サーバー</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_3"><span class="outline__number">1.3</span> Remotionの可能性</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_4"><span class="outline__number">1.4</span> ライセンスについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> きっかけ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> やってみたこと</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 全体の設計</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> コンポーネントの実装</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> バッチレンダリング</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> ハマったポイント</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> ディスク枯渇</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> OOM Kill</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 結果</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 終わりに</a></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1">Remotionとは</h2>

[Remotion](https://github.com/remotion-dev/remotion)は、Reactコンポーネントを使って動画を生成するオープンソースのフレームワークです。

通常の動画編集ソフトとの最大の違いは、**コードで動画を定義できる**点です。テキスト、画像、アニメーション、既存の動画素材まで、すべてReactコンポーネントとして組み合わせられます。

<pre class="wp-block-code"><code>// 動画コンポーネントのイメージ
const MyVideo = ({ videoFile, scoreLabel, subtitles }) =&gt; (
  &lt;AbsoluteFill&gt;
    &lt;Video src={staticFile(videoFile)} /&gt;
    &lt;ScoreOverlay label={scoreLabel} /&gt;
    &lt;SubtitleOverlay subtitles={subtitles} /&gt;
  &lt;/AbsoluteFill&gt;
);</code></pre>

CSSアニメーションやJavaScriptの計算がそのまま動画の1コマになるので、普段Webの画面を作っているエンジニアにとって非常に直感的です。

<h3 class="wp-block-heading" id="outline_1__1_1">レンダリングの仕組み</h3>

Remotionが動画を生成する流れは以下のとおりです。

<ol class="wp-block-list">
<li>Webpackでプロジェクトをバンドルし、静的なHTMLとして出力する</li>
<li>ヘッドレスChromiumでそのHTMLを開き、フレーム番号を1ずつ進めながらスクリーンショットを撮影する</li>
<li>撮影されたフレーム画像群をFFmpegに渡し、指定のコーデック（H.264等）で動画ファイルに結合する</li>
</ol>

つまり、Reactコンポーネントが描画する「Webページの見た目」が、そのまま動画の1コマになります。フレームごとに`useCurrentFrame()`の返す値が変わるので、その値に応じてUIを変化させれば、アニメーションや字幕の切り替えになるわけです。

CSSやJavaScriptでできることはすべて動画に反映できるため、表現の自由度はかなり高いです。一方で、1フレームごとにChromiumがページをレンダリングする仕組み上、処理は決して軽くはありません。

<figure class="wp-block-image size-large"><img alt="" class="wp-image-7899" decoding="async" fetchpriority="high" height="559" src="images/remotion-img-01-1-1024x559.png" width="1024"/></figure>

<h3 class="wp-block-heading" id="outline_1__1_2">開発サーバー</h3>

<pre class="wp-block-code"><code>npm run dev  # = remotion studio</code></pre>

ブラウザベースのプレビュー環境（Remotion Studio）が起動します。Reactのホットリロードが効くので、コードを変更すると即座にプレビューに反映されます。シークバーやフレーム単位の移動もできるので、動画編集ソフトのタイムラインに近い感覚で確認もできます。

字幕のデザインを試行錯誤しながら調整したい場合には、この開発体験は非常にありがたいです。

<h3 class="wp-block-heading" id="outline_1__1_3">Remotionの可能性</h3>

Remotionは字幕やオーバーレイのような編集だけでなく、より広い用途での活用が進んでいます。

<ul class="wp-block-list">
<li><strong>モーショングラフィックス</strong>: CSSアニメーションやReact Springを組み合わせて、コードだけでモーショングラフィックス動画を生成可能。</li>
<li><strong>AIとの連携</strong>: テキストや画像生成AIと組み合わせて、プロンプトから動画を自動生成するワークフローも構築可能。Remotionの公式ドキュメントでも<a href="https://www.remotion.dev/docs/ai/" rel="noreferrer noopener" target="_blank">AIを使ったモーショングラフィックス生成</a>について紹介されています。</li>
<li><strong>動的コンテンツ</strong>: APIからデータを取得して、データドリブンな動画（ダッシュボード動画やレポート動画など）を量産するといった使い方も。</li>
</ul>

コードベースで動画を定義できるからこそ、プログラマブルな動画制作の可能性が広がりますね。

サンプルも公開しているので、ぜひご参照ください。  
<https://www.remotion.dev/templates>

<h3 class="wp-block-heading" id="outline_1__1_4">ライセンスについて</h3>

RemotionはHonor System（自己申告制）を採用しています。ライセンス体系は以下のとおりです（2026/03/18現在）。

<ul class="wp-block-list">
<li><strong>Free</strong>: 個人または従業員数3人以下の企業は無料。商用利用も可能</li>
<li><strong>Remotion for Creators</strong>: 月額25ドル/シート。自分用に動画を制作するクリエイター向け</li>
<li><strong>Remotion for Automators</strong>: 1レンダリングあたり0.01ドル。動画生成ツールや自動化パイプラインの構築向け</li>
<li><strong>Enterprise</strong>: 月額500ドル〜。専用サポートチャンネルや月次コンサルティングが付属</li>
</ul>

従業員4人以上の営利組織が商用利用する場合は、CreatorsまたはAutomatorsのいずれかのCompany Licenseが必要になります。

<h2 class="wp-block-heading" id="outline_1__2">きっかけ</h2>

では、なぜRemotionを試してみようと思ったのか。

社内サーベイの一環で、インタビュー動画に「スコアのオーバーレイ表示」と「質問字幕の挿入」を行う作業が発生しました。対象は30本以上の動画編集というかなりのボリュームがありました。

1本あたりの作業自体は単純なのですが、手作業だとレンダリング待ちも含めてかなりの時間がかかります。社用PCのスペックもそこまで高くないので、レンダリング中は他の作業も滞ってしまいます。

動画編集の自動化にはいくつか選択肢があります。

<ul class="wp-block-list">
<li><strong>Adobe Premiereのスクリプティング（ExtendScript）</strong>: 高機能ですが、GUIアプリの起動が前提なのでヘッドレスなバッチ処理には向きません</li>
<li><strong>FFmpegのCLI</strong>: <code>drawtext</code>フィルタ等で字幕挿入は可能ですが、複雑なレイアウトやデザインの調整が大変です</li>
<li><strong>Remotion</strong>: ReactコンポーネントとCSSでデザインを定義できるので、フロントエンドの知識がそのまま活きます</li>
</ul>

今回は字幕のデザインを試行錯誤する必要があったので、CSSで柔軟にスタイリングでき、ホットリロードでプレビューしながら調整できるRemotionで解決できないかと検証してみることにしました。

<h2 class="wp-block-heading" id="outline_1__3">やってみたこと</h2>

今回やりたかったことは以下のとおりです。

<ul class="wp-block-list">
<li>複数本のインタビュー動画（MP4）に対して一括処理</li>
<li>各動画の冒頭・末尾をカット</li>
<li>スコアと前回比をオーバーレイ表示</li>
<li>インタビュー質問を字幕として表示（タイムコードで切り替え）</li>
<li>出力はMP4形式</li>
</ul>

<h3 class="wp-block-heading" id="outline_1__3_1">全体の設計</h3>

字幕ファイルから動画出力までのデータの流れは以下のようになっています。

<pre class="wp-block-code"><code>字幕Markdown (.md)
  │ parse
  ▼
ParsedSubtitle (秒単位)
  │ frame変換
  ▼
InterviewProps (フレーム単位)
  │ props
  ▼
Reactコンポーネント
  │ Chromiumでレンダリング
  ▼
フレーム画像群
  │ FFmpegで結合
  ▼
MP4</code></pre>

設計で意識したのは、**動画素材と台本さえあれば、エンジニアでなくても字幕動画を作れる**ようにすることです。Remotionの内部ではフレーム番号で管理しますが、字幕ファイルは「`00:40`」のような秒単位のタイムコードとMarkdownで記述するフォーマットにしました。フレーム番号やfpsを意識する必要がないので、動画編集の経験がない人でも台本を書くだけで字幕動画の入力データを用意できます。

字幕の内容やタイムコードはMarkdownファイルで管理し、1動画につき1ファイルを用意しました。

<pre class="wp-block-code"><code>00:06までカット

---
スコア：-25.0 前回比：+25.0

---
00:40
① チームの状態が改善した一番の要因は？

---
03:30
② メンバーが感じている課題はどこにあると思いますか？

---
05:45
③ さらに良くするために、次に取り組みたいことは？

---
08:04からカット</code></pre>

`---`（区切り線）でセクションを区切り、パーサーで秒数に変換した後、さらにフレーム番号に変換してReactコンポーネントに渡します。動画を観ながらタイムコードと質問テキストを書くだけなので、非エンジニアでも作成できるフォーマットになっています。

このMarkdownからフレーム番号への変換をコード側で自動化しているため、たとえばカット位置を1秒ずらしても全字幕のタイミングが自動的に整合します。手作業では全字幕を修正し直す必要がありますが、コードならその心配がありません。

<h3 class="wp-block-heading" id="outline_1__3_2">コンポーネントの実装</h3>

動画のメインコンポーネントはシンプルです。Remotion提供の`<AbsoluteFill>`に`<Video>`と字幕オーバーレイを重ねるだけで、動画の上に字幕レイヤーが乗ります。

<pre class="wp-block-code"><code>export const InterviewVideo: React.FC&lt;InterviewProps&gt; = ({
  videoFile, enpsLabel, subtitles, cutStartFrame,
}) =&gt; {
  return (
    &lt;AbsoluteFill&gt;
      &lt;Video src={staticFile(videoFile)} startFrom={cutStartFrame} /&gt;
      &lt;SubtitleOverlay enpsLabel={enpsLabel} subtitles={subtitles} /&gt;
    &lt;/AbsoluteFill&gt;
  );
};</code></pre>

字幕オーバーレイでは、`useCurrentFrame()`で現在のフレーム番号を取得し、該当する字幕を検索して表示しています。`interpolate()`で10フレーム（約0.3秒）かけてフェードインさせるアニメーションも、CSSの感覚で実装できました。

<pre class="wp-block-code"><code>const frame = useCurrentFrame();

const currentSubtitle = subtitles.findLast(
  (s) =&gt; frame &gt;= s.startFrame
);

const opacity = currentSubtitle
  ? interpolate(
      frame - currentSubtitle.startFrame,
      [0, 10], [0, 1],
      { extrapolateRight: "clamp" }
    )
  : 0;</code></pre>

Reactでフロントエンドを書いている感覚で動画が作れるのは、想像以上に快適でした。

<h3 class="wp-block-heading" id="outline_1__3_3">バッチレンダリング</h3>

Node.jsスクリプトから`@remotion/renderer`の`renderMedia()` APIを呼び出して、動画ごとにレンダリングを実行しています。バッチスクリプトにはスキップ機能（出力済みファイルがあればスキップ）や並列数制御も持たせました。

<h2 class="wp-block-heading" id="outline_1__4">ハマったポイント</h2>

スムーズにいったわけではなく、大きく2つのハマりポイントがありました。

<h3 class="wp-block-heading" id="outline_1__4_1">ディスク枯渇</h3>

Remotionは`bundle()`実行時に`public/`ディレクトリをまるごと一時ディレクトリにコピーする仕様があります。普段使用する動画のほとんどが4K動画なので、1本数GBになるためバンドルのたびにディスクが埋まりました。

ハードリンクやシンボリックリンクなど3回の試行錯誤を経て、最終的に「バンドル後にpublicディレクトリをシンボリックリンクに差し替える」方法で解決しました。

<h3 class="wp-block-heading" id="outline_1__4_2">OOM Kill</h3>

ヘッドレスChromiumの並列レンダリングでメモリが逼迫し、プロセスが無言で終了する問題にも遭遇しました。

並列数を下げることに加えて、「クラッシュしても続きから自動再開するシェルループ」で対処しています。先に実装しておいたスキップ機能がここで活きました。

<pre class="wp-block-code"><code>until npm run render:all -- --concurrency=1; do
  echo "Crashed, restarting in 10s..."
  rm -rf $(getconf DARWIN_USER_TEMP_DIR)remotion-*
  sleep 10
done</code></pre>

<h2 class="wp-block-heading" id="outline_1__5">結果</h2>

検証環境はMacBook Pro (2021) / Apple M1 Max / 32GB RAM / 1TB SSDです。  
1本あたり8分前後・4Kの動画を30本ほど処理してみました。

<ul class="wp-block-list">
<li>合計所要時間: 約14時間45分</li>
<li>1本あたり平均: 約30分</li>
<li>クラッシュ回数: 9回（すべて自動復旧）</li>
</ul>

スクリプトを実行して放置するだけで、翌朝には全件完了していました。途中で9回クラッシュしましたが、自動再起動とスキップ機能のおかげで手動での監視は不要でした。

<h2 class="wp-block-heading" id="outline_1__6">終わりに</h2>

Remotionは「Reactが書けるなら動画も作れる」という体験を提供してくれるフレームワークでした。

今回の検証を通じて、字幕の挿入やオーバーレイ表示のような定型的な動画編集であれば、コードで十分に対応できることがわかりました。CSSでデザインを調整し、ホットリロードでプレビューしながら開発できる体験は、GUIの動画編集ソフトにはない快適さがあります。  
実際の業務効率化に大きく貢献すると思いますので、この検証により導入の検討を前向きに進められそうです。

また、コードベースであるがゆえにAIとの相性も良く、今回の実装はほぼAIに任せることができました。Remotion自体もAIによるモーショングラフィックス生成に対応するなど、コードベースの動画制作の可能性はまだまだ広がりそうです。

最後までお読みいただきありがとうございました。

<p class="wp-block-paragraph"></p>
