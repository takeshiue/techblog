---
title: 3DプリンターでMeta Quest 3コントローラーのガジェットを作ってみた
published: '2025-02-14'
updated: '2025-02-14'
categories:
- 3dcg
- ai
summary: こんにちは。GMOグローバルサイン・ホールディングスの宗形@shujimunaです。 ビジュアルシステムの研究開発、3Dモデル全般のデザイン/作成を担当しています。 この記事では、Bambu Lab P1Sという3Dプリンターを使用して、Meta
  Q […]
cover: images/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-768x517.png
thumbnail: images/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-375x252.png
legacy_images:
  wp_editor_md_a47d220e16d2b1ee2414bd06afd13eae.jpg: /wp-content/uploads/2025/02/wp_editor_md_a47d220e16d2b1ee2414bd06afd13eae.jpg
  wp_editor_md_a12c65a50d541f0a44984604ac5e0185.jpg: /wp-content/uploads/2025/02/wp_editor_md_a12c65a50d541f0a44984604ac5e0185.jpg
  wp_editor_md_69310fb6b6d69a367063c7de57311cc0.jpg: /wp-content/uploads/2025/02/wp_editor_md_69310fb6b6d69a367063c7de57311cc0.jpg
  wp_editor_md_c9438aed826fc7ff12afe6d3a9802f1c.jpg: /wp-content/uploads/2025/02/wp_editor_md_c9438aed826fc7ff12afe6d3a9802f1c.jpg
  wp_editor_md_052831863fd30289d6ff18510a9944d7.jpg: /wp-content/uploads/2025/02/wp_editor_md_052831863fd30289d6ff18510a9944d7.jpg
  wp_editor_md_aa8ddb13aaf24c98a1b0ab1db89f4715.jpg: /wp-content/uploads/2025/02/wp_editor_md_aa8ddb13aaf24c98a1b0ab1db89f4715.jpg
  wp_editor_md_f3259a99b012fc0ff8d224cfb0181fa1.jpg: /wp-content/uploads/2025/02/wp_editor_md_f3259a99b012fc0ff8d224cfb0181fa1.jpg
  wp_editor_md_f96299c44d8fa0450959df1923bfa1bb.jpg: /wp-content/uploads/2025/02/wp_editor_md_f96299c44d8fa0450959df1923bfa1bb.jpg
  wp_editor_md_ad41274e41e9d11786dcecf6f637cb55.jpg: /wp-content/uploads/2025/02/wp_editor_md_ad41274e41e9d11786dcecf6f637cb55.jpg
  wp_editor_md_70f234f7e15bf0701336bfa7aba13b81.jpg: /wp-content/uploads/2025/02/wp_editor_md_70f234f7e15bf0701336bfa7aba13b81.jpg
  wp_editor_md_973f9e2c42d95a7d4b98c7784b1d9620.jpg: /wp-content/uploads/2025/02/wp_editor_md_973f9e2c42d95a7d4b98c7784b1d9620.jpg
  wp_editor_md_b34d08b7dd98215845d8189a4fa66a28.jpg: /wp-content/uploads/2025/02/wp_editor_md_b34d08b7dd98215845d8189a4fa66a28.jpg
  wp_editor_md_c34debfc3a76eda8ab9df5e6a39a47d7.jpg: /wp-content/uploads/2025/02/wp_editor_md_c34debfc3a76eda8ab9df5e6a39a47d7.jpg
  wp_editor_md_e4312fe366249041501e67bf5696aa67.jpg: /wp-content/uploads/2025/02/wp_editor_md_e4312fe366249041501e67bf5696aa67.jpg
  wp_editor_md_d5d9d1f6ab0deca023dcd209177db8a1.jpg: /wp-content/uploads/2025/02/wp_editor_md_d5d9d1f6ab0deca023dcd209177db8a1.jpg
  サムネイル01-768x517.png: /wp-content/uploads/2025/02/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-768x517.png
  サムネイル01-375x252.png: /wp-content/uploads/2025/02/%E3%82%B5%E3%83%A0%E3%83%8D%E3%82%A4%E3%83%AB01-375x252.png
---

こんにちは。GMOグローバルサイン・ホールディングスの宗形[@shujimuna](https://x.com/shujimuna)です。  
ビジュアルシステムの研究開発、3Dモデル全般のデザイン/作成を担当しています。

この記事では、**Bambu Lab P1S**という3Dプリンターを使用して、Meta Quest 3コントローラーをドローンのプロポ（送信機）のように持てるガジェットをプリントするまでのフローをご紹介します。

<p>作成工程は以下となります。<br/>
1. Meta Quest 3コントローラーを3Dスキャンし、3Dモデル化<br/>
2. <strong>Blender</strong>でスキャンデータを基にガジェットパーツをモデリング<br/>
3. スライシングソフト<strong>Bambu Studio</strong>でガジェットパーツモデルをセットアップ<br/>
4. <strong>Bambu Lab P1S</strong>へデータを転送しフィラメントを設定し出力</p>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> Meta Quest 3コントローラーを3Dモデル化する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Blenderでガジェットパーツを作成する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Bambu Studioでの出力セットアップ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> Bambu Studioの主な特徴</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 3Dプリンターでの出力</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> Bambu Lab P1Sの主な特徴</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> まとめ</a></li></ul>
</div>

<h2 id="outline_1__1">Meta Quest 3コントローラーを3Dモデル化する</h2>

Meta Questコントローラーのスキャンに関しては、過去記事[3D Gaussian Splattingに対応したScaniverseから .ply ファイルをWebにインポートしビュワーとして共有してみた](/3d-gaussian-splatting-to-web/ "3D Gaussian Splattingに対応したScaniverseから **.ply** ファイルをWebにインポートしビュワーとして共有してみた")をご参考にして頂ければと思います。

Scaniverseのmesh出力形式は、**FBX,OBJ,GLB,USDZ,STL**があり、どの形式でもトライアングルポリゴン化されたモデルデータをエクスポートできます。  
[![](images/wp_editor_md_a47d220e16d2b1ee2414bd06afd13eae.jpg)](images/wp_editor_md_a47d220e16d2b1ee2414bd06afd13eae.jpg)

続いて、3Dモデル化したデータをBlenderにインポートします。

<h2 id="outline_1__2">Blenderでガジェットパーツを作成する</h2>

インポートしたコントローラーを複製し、任意の幅を取り配置します。  
どちらかのコントローラーにプリミティブなオブジェクト(立方体等)を重ね置き、ブーリアンモディファイアーを追加します。差分としてコントローラーを選択すると、コントローラーの形状に切り抜かれます。切り抜かれた状態を確認し、問題なければモディファイアーを適用します。

スカルプトモードへ移行し、形状を整えます。モディファイアーを適用処理していない状態でスカルプトモードへ移行すると、スカルプト処理が遅延する原因となりますので注意してください。

オブジェクトの原点を3Dカーソルに移動させ、ミラーモディファイアーを追加し、対象化させモディファイアーを適用します。  
[![](images/wp_editor_md_a12c65a50d541f0a44984604ac5e0185.jpg)](images/wp_editor_md_a12c65a50d541f0a44984604ac5e0185.jpg)

形状に問題がなければ、ここからリトポロジー加工を行っていきます。  
リトポロジーとは、トポロジー（ポリゴンの流れ）を貼り直すことです。  
スカルプトなどで作成したモデルはポリゴンが多く、そのまま使用することができない場合が存在します。そのためにリトポロジーでポリゴンを作成しなおします。  
Blenderの標準機能にあるポリビルドを使用し、メッシュを張りなおします。  
[ポリビルドの使用方法](https://docs.blender.org/manual/ja/4.1/modeling/meshes/tools/poly_build.html "ポリビルドの使用方法")は公式サイトをご参照ください。

有料、無料アドオンでも色々ありますので是非調べてみてください。

下記画像はトポロジーを整理したガジェットパーツです。  
[![](images/wp_editor_md_69310fb6b6d69a367063c7de57311cc0.jpg)](images/wp_editor_md_69310fb6b6d69a367063c7de57311cc0.jpg)

リトポロジー作業が完了したら回転とスケールの数値を確認し、回転0，スケール1になっていない場合は、上部タブのオブジェクト→適用→回転スケールをクリックし、リセットします。この作業を行わないとスライサーソフト上にデータをインポートした際に形状の変形やスケールの不整合が発生します。

回転スケールを確認後、**.stl** へエクスポートします。

<h2 id="outline_1__3">Bambu Studioでの出力セットアップ</h2>

[![](images/wp_editor_md_c9438aed826fc7ff12afe6d3a9802f1c.jpg)](images/wp_editor_md_c9438aed826fc7ff12afe6d3a9802f1c.jpg)  
3DプリントするためのG-Codeを作成するために、スライサーソフトBambu Studioでセットアップしていきます。Bambu Studioは、Bambu Labが開発したオープンソースの3Dプリンタースライサーソフトウェアです。主にBambu Lab製の3Dプリンター向けに最適化されていますが、他のMarlinベースのプリンターでも使用可能です。

<h3 id="outline_1__3_1">Bambu Studioの主な特徴</h3>

<ul>
<li>Arachneエンジンを採用し、より精密で滑らかなプリントパスを生成</li>
<li>Adaptive Layer Height（可変レイヤー高さ）に対応し、ディテールを保持しながらプリント時間を短縮</li>
<li>マルチカラー &amp; マルチマテリアル対応</li>
<li>AMS（Automatic Material System）と連携し、最大4色のフィラメントを自動切り替え</li>
<li>パージ最適化機能で材料の無駄を削減</li>
<li>クラウド &amp; リモート操作</li>
<li>Wi-Fi経由でのプリンター管理が可能</li>
<li>スライス後に直接クラウドへ送信し、リモートでプリント開始</li>
<li>高速スライシング &amp; プレビュー</li>
<li>高速なスライス処理で、大きなモデルでも素早くデータを生成</li>
<li>リアルタイムプレビュー機能により、出力前に詳細を確認可能</li>
<li>オープンソース &amp; 他社プリンター対応</li>
<li>PrusaSlicerをベースに開発されており、カスタマイズが可能</li>
<li>Bambu Lab製以外の3Dプリンター（Marlinファームウェア対応機種）でも利用可能</li>
</ul>

Bambu Lab製3Dプリンターを最大限活用するために最適化されている一方、他社製プリンターにも対応する柔軟性を持つスライサーです。

ソフトをダウンロードし、起動したら新規プロジェクトを作成します。  
[![](images/wp_editor_md_052831863fd30289d6ff18510a9944d7.jpg)](images/wp_editor_md_052831863fd30289d6ff18510a9944d7.jpg)

赤枠のインポートボタンをクリックし、先ほどエクスポートした.stlをインポートします。  
[![](images/wp_editor_md_aa8ddb13aaf24c98a1b0ab1db89f4715.jpg)](images/wp_editor_md_aa8ddb13aaf24c98a1b0ab1db89f4715.jpg)

中央プレートに3Dモデルが表示されます。角度、サイズ、プリント位置を調整します。  
[![](images/wp_editor_md_f3259a99b012fc0ff8d224cfb0181fa1.jpg)](images/wp_editor_md_f3259a99b012fc0ff8d224cfb0181fa1.jpg)

Bambu Studioにはいくつかのプリセットがあります。今回は標準的な設定のプリセットを使用します。より精密にプリントしたい場合は、積層ピッチの小さいものを選択しましょう。ただし、精密度を上げると、その分プリント時間は大幅に増大します。

プレートに対して浮いている部分(オーバーハング)にサポートを設定します。Bambu Studioではサポート必要とする部位を自動で判別し、セットしてくれる便利な機能がありますので、それを利用します。サポートしたい角度を入力し、デフォルト、もしくはツリー形状を選択、サポートの精密度、強度を選択します。  
[![](images/wp_editor_md_f96299c44d8fa0450959df1923bfa1bb.jpg)](images/wp_editor_md_f96299c44d8fa0450959df1923bfa1bb.jpg)

セットが完了したらスライスボタンをクリックすると、自動でG-Codeの生成が開始されます。  
[![](images/wp_editor_md_ad41274e41e9d11786dcecf6f637cb55.jpg)](images/wp_editor_md_ad41274e41e9d11786dcecf6f637cb55.jpg)

ポリゴン数、オブジェクト数、複雑さに比例してG-Codeの生成に時間がかかります。  
スライスされたデータは1層ごとにどのようにプリントされるのかが右端のスライダーを上下に移動することで確認できます。また、フィラメントタブをクリックすると生成に掛かる時間や、使用するフィラメント量が確認できます。  
[![](images/wp_editor_md_70f234f7e15bf0701336bfa7aba13b81.jpg)](images/wp_editor_md_70f234f7e15bf0701336bfa7aba13b81.jpg)

右上の造形開始ボタンをクリックすると、プリンターへG-Codeが転送されます。  
[![](images/wp_editor_md_973f9e2c42d95a7d4b98c7784b1d9620.jpg)](images/wp_editor_md_973f9e2c42d95a7d4b98c7784b1d9620.jpg)

<h2 id="outline_1__4">3Dプリンターでの出力</h2>

G-Codeの出力は**Bambu Lab P1S**を使用します。  
[![](images/wp_editor_md_b34d08b7dd98215845d8189a4fa66a28.jpg)](images/wp_editor_md_b34d08b7dd98215845d8189a4fa66a28.jpg)

<h3 id="outline_1__4_1">Bambu Lab P1Sの主な特徴</h3>

<ul>
<li>プリント方式：FFF（Fused Filament Fabrication）</li>
<li>最大造形サイズ：256 × 256 × 256 mm</li>
<li>デュアルギア・ダイレクトドライブエクストルーダー（精密な押出制御）</li>
<li>オートベッドレベリング（ABL）（手動調整不要）</li>
<li>フルエンクロージャー構造（温度管理が容易、ABSなどの高温フィラメント向き）</li>
<li>高速印刷（最大 500 mm/s）（加速度 20,000 mm/s² で素早く造形）</li>
<li>AI カメラ搭載（異常検知）</li>
<li>AMS（オートマチックマテリアルシステム）対応（最大4色のフィラメントを自動切替）</li>
<li>クラウド＆Wi-Fi対応（リモート操作＆監視が可能）</li>
</ul>

また、他の家庭用サイズの3Dプリンターと比較して優れている点としては以下の通りです。

<ul>
<li><strong>超高速＆高品質なプリント</strong><br/>
P1S は Bambu Lab の強みである 高速印刷技術 を継承しており、最大 500 mm/s のスピードで造形できます。また、入力シェーピングと呼ばれる技術により、高速でも品質を維持 できるのが特徴です。
</li>
<li>
<p><strong>エンクロージャー付きで高温フィラメントに対応</strong><br/>
P1S には フルエンクロージャー（密閉構造） が標準装備されており、ABS・ASA・PC などの高温フィラメントを安定してプリントできます。ドラフト防止や温度管理がしやすく、反りや剥がれを防げる のが利点です。</p>
</li>
<li>
<p><strong>AMS（自動フィラメント切り替え）対応で多色印刷</strong><br/>
Bambu Lab の AMS（Automatic Material System） に対応しており、最大4色のフィラメントを自動で切り替えてプリントできます。多色造形をしたい人には大きなメリット。</p>
</li>
<li>
<p><strong>AI カメラ＆異常検知機能</strong><br/>
AI カメラが標準搭載されており、プリント中に異常を検知した際は通知してくれます。例えば、フィラメントの絡まりや失敗を早期発見 できるため、ミスを減らせるのが便利。</p>
</li>
<li>
<p><strong>クラウド＆Wi-Fiでリモート操作</strong><br/>
スマホアプリやPCからWi-Fi経由で操作が可能。リモートでプリントの開始・停止ができるだけでなく、カメラで進行状況を確認できます。遠隔監視＆管理ができるのは便利 です。</p>
</li>
</ul>

今回フィラメントはPLAを使用します。

**PLAフィラメントの特徴**  
– PLA（ポリ乳酸） は、3Dプリントで最も広く使われているフィラメントの一つです。  
– 植物由来のバイオプラスチックであり、環境に優しく、扱いやすいため、初心者から上級者まで幅広く利用されています。  
– 低温でプリント可能（180〜220℃程度）  
– 反り（ウォーピング）が少ない（ベッド加熱なしでもOK）  
– 臭いが少ない（ほぼ無臭）  
– ノズル詰まりが少なく、安定した印刷が可能

フィラメントには多様な特徴を持った素材が存在します。その中でもメジャーに使用される幾つかのフィラメントの比較は下記の通りです。  
[![](images/wp_editor_md_c34debfc3a76eda8ab9df5e6a39a47d7.jpg)](images/wp_editor_md_c34debfc3a76eda8ab9df5e6a39a47d7.jpg)

プリントボタンをクリックします。データ構造やプリンター側に問題がなければ自動でベッドレベリングが開始されプリントがスタートします。  
[![](images/wp_editor_md_e4312fe366249041501e67bf5696aa67.jpg)](images/wp_editor_md_e4312fe366249041501e67bf5696aa67.jpg)

装着感はこんな感じです。  
[![](images/wp_editor_md_d5d9d1f6ab0deca023dcd209177db8a1.jpg)](images/wp_editor_md_d5d9d1f6ab0deca023dcd209177db8a1.jpg)

以上です。

<h2 id="outline_1__5">まとめ</h2>

昨今、デジタルとフィジカルを融合させたモノづくりが急速に進化しています。  
今回の Scaniverse を用いた 3D スキャン、Blender によるモデリング、Bambu Lab での 3D プリント の流れは、この潮流に即したプロセスを踏襲し実験的に行ってみました。実際に手を動かし作成してみた所感としては、手軽に個人が自由にプロダクトを設計・改良できるようになってきた。ということです。  
従来であれば、新しいデバイスを作るには専門的な機材や企業の開発リソースが必要でした。しかし、スマホでの 3D スキャン技術の向上や、オープンソースの 3D モデリングソフトの普及、手頃な価格の3Dプリンターの登場 により、個人でもハードウェアのカスタマイズが可能になって来ています。  
今後、3Dスキャンや3Dプリントを活用した個人製作・カスタマイズの文化 が発展していくことを期待しています！
