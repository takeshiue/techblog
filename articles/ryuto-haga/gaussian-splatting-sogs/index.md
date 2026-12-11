---
title: PlayCanvasとSOGSによる3D Gaussian Splattingの圧縮を使ってみました！
published: '2025-07-03'
updated: '2025-07-03'
categories:
- 3dcg
- playcanvas
- xr
summary: はじめに こんにちは。GMOグローバルサイン・ホールディングス CTO室 所属のはが（@mxcn3）です。 今回は、2025年5月にPlayCanvas Engine 2.7.5でサポートされた「SOGS（Self-Organizing
  Gaussi […]
cover: images/sogs-thumbnail-768x432.png
thumbnail: images/sogs-thumbnail-375x211.png
legacy_images:
  1-1.png: /wp-content/uploads/2025/06/1-1.png
  2.png: /wp-content/uploads/2025/06/2.png
  3.png: /wp-content/uploads/2025/06/3.png
  sogs-thumbnail-768x432.png: /wp-content/uploads/2025/06/sogs-thumbnail-768x432.png
  sogs-thumbnail-375x211.png: /wp-content/uploads/2025/06/sogs-thumbnail-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 3D Gaussian Splatting（3DGS）とは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> SOGSについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> SOGSを使用した検証</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_0_1"><span class="outline__number">4.0.1</span> 検証をするファイル</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_0_2"><span class="outline__number">4.0.2</span> 検証環境</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 実行環境のインストール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 圧縮の実行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 圧縮後に出力されるファイル</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_1"><span class="outline__number">4.3.1</span> 圧縮によるファイルサイズの変化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_2"><span class="outline__number">4.3.2</span> 元データとSOGSでの圧縮後の比較</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_3"><span class="outline__number">4.3.3</span> データの利用方法について</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> まとめ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 参考リンク</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

こんにちは。GMOグローバルサイン・ホールディングス CTO室 所属のはが（[@mxcn3](https://x.com/mxcn3)）です。

今回は、2025年5月に[PlayCanvas Engine 2.7.5でサポート](https://blog.playcanvas.com/playcanvas-adopts-sogs-for-20x-3dgs-compression/)された「**SOGS（Self-Organizing Gaussians）**」という3DGS圧縮技術を利用して手順やファイルサイズの比較を行いました。

<h2 id="outline_1__2">3D Gaussian Splatting（3DGS）とは</h2>

**3D Gaussian Splatting（3DGS）** は、写実的な3Dシーンを生成できる革新的な技術です。従来の3Dポイントクラウドデータを「点」として扱うのではなく、各点をガウシアン（ぼかし） として表現することで、滑らかで高品質な3Dレンダリングを実現します。3DGSについては、テックブログに以前投稿されている記事「[3DガウシアンスプラッティングをWebで実現する](/3d-gaussian-splatting-to-web/)」もご覧ください。

<h2 id="outline_1__3">SOGSについて</h2>

[SOGS Self-Organizing Gaussians](https://fraunhoferhhi.github.io/Self-Organizing-Gaussians/) は、ドイツのFraunhofer HHIのWieland Morgenstern氏が開発し、ECCV 2024で発表された圧縮技術です。PlayCanvasがこの技術を採用してWebページでの利用が容易になりました。この技術は、3DGSのデータを画像に変換し、画像の圧縮技術を利用してファイルサイズを削減します。これにより、高い圧縮率を実現しているようです。

<h2 id="outline_1__4">SOGSを使用した検証</h2>

検証は、以前私が撮影をした**岩のスキャンデータ**でファイル圧縮を行います。  
元のファイルは、[SuperSplat](https://superspl.at/editor)で不要なスプラット（点群）を削除をしています。

<h4 id="outline_1__4_0_1">検証をするファイル</h4>

<ul>
<li>3D Gaussian Splatting (.ply)</li>
<li>点群数 185,904</li>
<li>ファイル容量 46.1MB</li>
</ul>

![岩のスキャンデータ](images/1-1.png)  
検証ファイル – 岩のスキャンデータ

<h4 id="outline_1__4_0_2">検証環境</h4>

<ul>
<li><strong>GPU</strong>: NVIDIA GeForce RTX 3070</li>
<li><strong>OS</strong>: Windows 11</li>
</ul>

※お使いの環境でGPUやCUDAが利用できない場合は、[こちらのGoogle Colab](https://colab.research.google.com/drive/1envKD7TxRsQzmuc9VVNj8BDFo-qiJhdn?usp=sharing)に実行環境を用意しましたので、お試しください。

<h3 id="outline_1__4_1">実行環境のインストール</h3>

実行環境は、「[playcanvas/sogs](https://github.com/playcanvas/sogs.git)」のリポジトリに公開をされているので、手順に沿って実行環境の準備を行います。

<ol>
<li><strong>リポジトリのクローンと依存関係のインストール</strong>
<pre><code class="language-bash line-numbers">git clone https://github.com/playcanvas/sogs.git # SOGSのGitHubリポジトリをクローンします
cd sogs
</code></pre>
</li>
<li><strong>クローンをした後のリポジトリの構成は以下のようになっています。</strong>
<pre><code class="language-bash line-numbers">sogs/
├── LICENSE
├── README.md
├── pyproject.toml
└── src/
    └── sogs/
        ├── __init__.py
        ├── cli.py
        └── sogs_compression.py 
</code></pre>
</li>
<li><strong>依存関係のインストール</strong>
<pre><code class="language-bash line-numbers">pip install torch --index-url https://download.pytorch.org/whl/cu124
pip install cupy-cuda12x
pip install torchpq
pip install git+https://github.com/fraunhoferhhi/PLAS.git
pip install -e
</code></pre>
</li>
</ol>

<h3 id="outline_1__4_2">圧縮の実行</h3>

インストールが完了するとSOGSにはコマンドラインインターフェース（CLI）が用意されていますので、CLI上で圧縮を実行します。

<ol>
<li><strong>ファイルの圧縮の実行</strong>
<p>Gaussian Splattingのデータを、インストールをしたフォルダに、<strong>model.ply</strong> として配置をして、<strong>sogs-compress</strong>コマンドで圧縮を実行します。</p>
<pre><code class="language-bash line-numbers">sogs-compress --ply model.ply --output-dir compressed_data
</code></pre>
<p><strong>sogs-compressコマンドの引数</strong></p>
<ul>
<li><strong>–ply ファイル名を指定</strong></li>
<li><strong>–output-dir 出力先のフォルダを指定</strong></li>
</ul>
</li>
</ol>

![sogs-compressの実行結果](images/2.png)

sogs-compressの実行結果 – RTX 3070でも1分ほどで処理が完了

<h3 id="outline_1__4_3">圧縮後に出力されるファイル</h3>

<p>処理が完了をすると、出力先のフォルダに<strong>meta.json</strong>と<strong>画像データ(.webp)</strong>が出力されます。</p>

![出力されたファイル - メタデータと画像データが出力される](images/3.png)

出力されたファイル – メタデータと画像データが出力される

<h4 id="outline_1__4_3_1">圧縮によるファイルサイズの変化</h4>

今回のデータで出力をされた画像ファイルのサイズはこちらです。

<table>
<thead>
<tr>
<th>ファイル名</th>
<th>サイズ</th>
</tr>
</thead>
<tbody>
<tr>
<td>means_l.webp</td>
<td>557KB</td>
</tr>
<tr>
<td>means_u.webp</td>
<td>481KB</td>
</tr>
<tr>
<td>quats.webp</td>
<td>563KB</td>
</tr>
<tr>
<td>scales.webp</td>
<td>356KB</td>
</tr>
<tr>
<td>sh0.webp</td>
<td>512KB</td>
</tr>
<tr>
<td>shN_centroids.webp</td>
<td>1.7MB</td>
</tr>
<tr>
<td>shN_labels.webp</td>
<td>361KB</td>
</tr>
<tr>
<td>meta.json</td>
<td>1.5KB</td>
</tr>
<tr>
<td><strong>合計</strong></td>
<td><strong>約4.2MB</strong></td>
</tr>
</tbody>
</table>

<h4 id="outline_1__4_3_2">元データとSOGSでの圧縮後の比較</h4>

こちらが元のデータと生成したデータを並べたものとなります。

比較用のWebページ ( [全画面](https://yushimatenjin.github.io/playcanvas-sogs-viewer/) ) – 左 PLY 右 SOGS

元データと圧縮後の画像のファイルサイズの合計と比較はこちらです。

<table>
<thead>
<tr>
<th></th>
<th></th>
</tr>
</thead>
<tbody>
<tr>
<td>比較項目</td>
<td>サイズ</td>
</tr>
<tr>
<td>元データ (.ply形式)</td>
<td>46.1MB</td>
</tr>
<tr>
<td>圧縮後の合計ファイルサイズ</td>
<td>約4.2MB</td>
</tr>
<tr>
<td><strong>圧縮率</strong></td>
<td><strong>約11分の1</strong></td>
</tr>
</tbody>
</table>

<h4 id="outline_1__4_3_3">データの利用方法について</h4>

SOGSで圧縮した3DGSデータは、「[前回の記事](/playcanvas-react/)」で紹介しているPlayCanvas Reactのライブラリでは既に対応をしているため、Reactベースのフロントエンドのコードからでも利用をすることができます。

<pre><code class="language-typescript line-numbers">import { Viewer } from "@playcanvas/blocks"

export function SplatViewerSogs() {
  return (
    &lt;Viewer.Splat
      src={"https://example.com/meta.json"}
      className="h-screen w-full rounded-lg shadow-xl cursor-grab active:cursor-grabbing"
    &gt;
      &lt;Viewer.Controls className="bg-white/80 backdrop-blur-sm rounded-lg shadow-lg"&gt;
        &lt;div className="flex gap-1 pointer-events-auto flex-grow "&gt;
          &lt;Viewer.FullScreenButton /&gt;
          &lt;Viewer.DownloadButton /&gt;
        &lt;/div&gt;
        &lt;div className="flex gap-1 pointer-events-auto"&gt;
          &lt;Viewer.CameraModeToggle /&gt;
          &lt;Viewer.HelpButton /&gt;
          &lt;Viewer.MenuButton /&gt;
        &lt;/div&gt;
      &lt;/Viewer.Controls&gt;
    &lt;/Viewer.Splat&gt;
  )
}
</code></pre>

埋め込まれているウェブサイトのソースコードも含めて[こちらのリポジトリ](https://github.com/yushimatenjin/playcanvas-sogs-viewer/)にデータを公開しておりますのでこちらをご覧ください。

<h3 id="outline_1__4_4">まとめ</h3>

この圧縮技術は、個人的にかなり使いやすいと感じました。これまではデータ容量が大きいために扱いにくかったファイルサイズが劇的に小さくなることで、Webサイトなどでの共有が非常に手軽になったと思います。

また、PlayCanvasのSOGS対応には現時点がIssue立てられていて、[PlayCanvasのGitHub Issue #7789](https://github.com/playcanvas/engine/issues/7789)によると、球面調和関数（Spherical Harmonics）を含む場合、GPUのメモリキャッシュ効率が低下しパフォーマンスが従来の圧縮PLY形式よりも低下することが あるようですが、今後改善も予定をされているようです。

<h2 id="outline_1__5">参考リンク</h2>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/playcanvas/sogs">PlayCanvas SOGS – GitHub</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/fraunhoferhhi/Self-Organizing-Gaussians">Self-Organizing Gaussians</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://blog.playcanvas.com/playcanvas-adopts-sogs-for-20x-3dgs-compression/">PlayCanvas公式ブログ</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/playcanvas/engine/issues/7789">PlayCanvas GitHub Issue #7789 </a></li>
</ul>

質問や不明点がありましたら、X: はが [@mxcn3](https://x.com/mxcn3)までお気軽にお問い合わせください。
