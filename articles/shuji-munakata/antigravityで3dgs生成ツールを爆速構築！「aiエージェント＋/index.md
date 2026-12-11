---
title: Antigravityで3DGS生成ツールを爆速構築！「AIエージェント＋メンバー」の新時代開発体験
published: '2026-02-25'
updated: '2026-02-25'
categories:
- 3dcg
- ai
summary: GMOグローバルサイン・ホールディングス CTO室 所属の宗形（@S_muna112）です。 Web UIから写真やビデオ（mp4）をアップロードし、ワンクリックで「画像分解・分析」「トレーニング」「.ply形式でのエクスポート」までを完結させる――
  […]
cover: images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-205344-768x387.png
thumbnail: images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-205344-375x189.png
legacy_images:
  スクリーンショット-2026-02-24-191309-1024x564.png: /wp-content/uploads/2026/02/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-191309-1024x564.png
  スクリーンショット-2026-02-24-185814-1024x750.png: /wp-content/uploads/2026/02/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-185814-1024x750.png
  スクリーンショット-2026-02-24-205344-768x387.png: /wp-content/uploads/2026/02/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-205344-768x387.png
  スクリーンショット-2026-02-24-205344-375x189.png: /wp-content/uploads/2026/02/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-205344-375x189.png
---

GMOグローバルサイン・ホールディングス CTO室 所属の宗形（[@S\_muna112](https://x.com/S_muna112)）です。

Web UIから写真やビデオ（mp4）をアップロードし、ワンクリックで「画像分解・分析」「トレーニング」「.ply形式でのエクスポート」までを完結させる――。

今回は、次世代開発環境（IDE）である**Antigravity**（モデル：opus4.5）を活用し、この一連の3DGS（3D Gaussian Splatting）ワークフローを構築する「バイブコーディング」の実践レポートをお届けします。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 開発の経緯：手作業から「AI主導」への転換</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 主要AIサービスとのアプローチの違い</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 開発ログ：わずか9時間でプロトタイプが完成</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 1. 要件定義と準備（約30分）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 2. Antigravityの起動と初期指示</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 3. Docker ＆ GitHubへの移行（約1時間）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 4. Web UIの実装（約3時間）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> Antigravityの真骨頂：エラーの自己修復プロセス</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_6"><span class="outline__number">2.6</span> 完成した3DGSコンテンツの紹介</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> まとめ：2026年の開発スタンダード</a></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1">開発の経緯：手作業から「AI主導」への転換</h2>

当初は **Gemini 3** に実装方法を相談しながら、チャットベースで手動構築を進めていました。しかし、開始から1時間ほどで大きな壁にぶつかります。

<ul class="wp-block-list">
<li><strong>CUDAやPyTorchのバージョン不整合</strong></li>
<li><strong>Visual Studio Build Toolsの環境構築エラー</strong></li>
</ul>

環境構築の複雑さに時間を溶かすよりも、「やりたいことだけを伝えて、あとは全てAIに任せる」方が効率的だと判断し、方向を転換。AIエージェントが主体となってコーディング、テスト、デプロイを自動で行う**Antigravity**へ移行しました。

<h3 class="wp-block-heading" id="outline_1__1_1">主要AIサービスとのアプローチの違い</h3>

開発を通じて感じた、既存ツールとの明確な差は以下の通りです。

<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><td><strong>サービス名</strong></td><td><strong>開発スタイル</strong></td></tr></thead><tbody><tr><td><strong>Cursor / Copilot</strong></td><td>「メンバー ＋ AIの補助」：メンバーがコードを書き、AIが補完する</td></tr><tr><td><strong>Antigravity</strong></td><td>「AIエージェント ＋ メンバーの監視」：AIが主導し、メンバーは承認する</td></tr></tbody></table></figure>

<h2 class="wp-block-heading" id="outline_1__2">開発ログ：わずか9時間でプロトタイプが完成</h2>

全行程、約9時間で実用的なツールが完成しました。そのステップを振り返ります。

<h3 class="wp-block-heading" id="outline_1__2_1">1. 要件定義と準備（約30分）</h3>

まず **Gemini 3 Pro** の「Deep Research」機能を使用し、3DGSをローカル環境で構築するための工程を調査・レポート化しました。この内容をスプレッドシートに保存し、プロジェクト用の新規フォルダに格納します。

<h3 class="wp-block-heading" id="outline_1__2_2">2. Antigravityの起動と初期指示</h3>

Antigravityで当該フォルダを開き、最初のプロンプトを入力します。

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"><strong>プロンプト：</strong> 「スプレッドシートの内容を精査し、作成を開始してください。」</p>
</blockquote>

これだけの指示で、AI（opus4.5）がCドライブ上に仮想環境を構築。必要なドライバ、COLMAP、**nerfstudio** のインストールを自律的に進め、最終的に `USER_MANUAL.md` を作成して初期構築が完了しました（所要：約3時間）。

<h3 class="wp-block-heading" id="outline_1__2_3">3. Docker ＆ GitHubへの移行（約1時間）</h3>

ローカル環境での動作確認後、管理体制を強化するために以下の指示を出しました。

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"><strong>プロンプト：</strong> 「現在のプロジェクトをDockerとGitHubで管理する体制へ移行してください。」</p>
</blockquote>

フォルダ階層の改修、ソースのダウンロード、接続テストが自動で実行され、GitHub上にリポジトリ（`nerfstudio_projects`）が自動生成されました。

<h3 class="wp-block-heading" id="outline_1__2_4">4. Web UIの実装（約3時間）</h3>

利便性を高めるため、コマンド操作を排除したWeb UIを構築しました。

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"><strong>プロンプト：</strong> 「Web UIを作成し、写真や動画をアップロードしたらワンクリックで変換処理、トレーニング、.plyエクスポートができるようにしてください。」</p>
</blockquote>

UI/UXの細かな指定はしませんでしたが、デフォルトで十分に直感的なデザインが生成されました。動作確認中に発生したエラーも、エラーログをAntigravityに貼り付けるだけで、検証から修正案の提示までを完結。私は提示された内容を確認し、「実行」をクリックするだけでした。

<h3 class="wp-block-heading" id="outline_1__2_5">Antigravityの真骨頂：エラーの自己修復プロセス</h3>

開発中、最も驚かされたのは「メンバーがコードを一行も書かずにエラーを解決した」瞬間です。

動作確認中に、`nerfstudio` のトレーニング開始時に **CUDAライブラリのミスマッチ** による致命的なエラーが発生しました。本来ならここから数時間、Stack Overflowを彷徨うフェーズですが、今回は以下のステップで解決しました。

<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="wp-block-paragraph"><strong>エラー発生時の流れ：</strong></p>
<ol class="wp-block-list" start="1">
<li>コマンドプロンプトに表示された真っ赤なエラーログをコピー。</li>
<li>Antigravityのチャット欄に「このエラーが出て動かないので直して」とペースト。</li>
<li><strong>AIの挙動：</strong> 「CUDA 12.x環境に対して、PyTorchのバージョンが古いことが原因です。仮想環境内のライブラリを再構成し、パスを再通しします」と即答。</li>
<li><strong>手動作業：</strong> 提示された修正プランに対し、「実行」ボタンを一回クリック。</li>
<li><strong>結果：</strong> わずか3分で環境がクリーンアップされ、正常にトレーニングが開始。</li>
</ol>
</blockquote>

「エラーを読み解く苦労」から解放され、純粋に「何を作るか」というクリエイティブな判断に集中できる。これが2026年の開発体験なのだと実感しました。

<h3 class="wp-block-heading" id="outline_1__2_6">完成した3DGSコンテンツの紹介</h3>

構築したツールを用いて生成したプロトタイプの様子です。

<figure class="wp-block-image size-large"><img alt="" class="wp-image-7821" decoding="async" fetchpriority="high" height="564" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-191309-1024x564.png" width="1024"/></figure>

左側のアップロードエリアにmp4をドロップするだけで、バックグラウンドでCOLMAP処理が走り出す設計です。

<p class="wp-block-paragraph"></p>

<figure class="wp-block-image size-large"><img alt="" class="wp-image-7822" decoding="async" height="750" src="images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2026-02-24-185814-1024x750.png" width="1024"/></figure>

トレーニングが完了すると.PLYデータをダウンロードできるようになります。

<p class="wp-block-paragraph"></p>

<figure class="wp-block-video"></figure>

<p class="wp-block-paragraph">SuperSplat Editorにダウンロードした.PLYデータをインポート。データの破損などは無く、3D化出来ていることが確認できます。<a href="https://superspl.at/editor"></a><a href="https://superspl.at/editor"></a><a href="https://superspl.at/editor"></a></p>

<h2 class="wp-block-heading" id="outline_1__3">まとめ：2026年の開発スタンダード</h2>

最終的に、**構築工程の策定からWeb UIの動作確認完了まで、わずか9時間**でサービスが完成しました。

2025年までは、開発職以外の仲間が一人でゼロから構築するのは極めて困難だったものが、2026年現在では「調査・レポート化」して「Antigravityへ投げる」だけで、モックアップレベルなら即座に形にできる時代になりました。

「環境構築で躓く」という開発初期の最大の障壁が、AIエージェントによって過去のものになろうとしています。皆さんもぜひ、この新しい開発体験を取り入れてみてください

<p class="wp-block-paragraph"></p>
