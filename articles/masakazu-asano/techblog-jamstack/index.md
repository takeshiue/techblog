---
title: 会社のテックブログを勝手に爆速にしてみた
published: '2021-02-03'
updated: '2021-02-16'
categories:
- frontend
summary: こんにちは GMOグローバルサイン・ホールディングス株式会社　GSP事業部 PlayCanvas推進室室長の津田@utautattaroです。 普段はPlayCanvasの事業責任者として普及促進活動をしたりWebGLのサンプルを作ったりしています。
  […]
cover: images/%E7%84%A1%E9%A1%8C%E3%81%AE%E5%9B%B3%E5%BD%A2%E6%8F%8F%E7%94%BB-768x576.jpg
thumbnail: images/%E7%84%A1%E9%A1%8C%E3%81%AE%E5%9B%B3%E5%BD%A2%E6%8F%8F%E7%94%BB-375x281.jpg
legacy_images:
  wp_editor_md_5a90524da6e443e38ccd0fca59229403.jpg: /wp-content/uploads/2021/01/wp_editor_md_5a90524da6e443e38ccd0fca59229403.jpg
  af6ce9ba-c966-f3d7-6748-7314c85ccb24.png: /wp-content/uploads/2021/01/af6ce9ba-c966-f3d7-6748-7314c85ccb24.png
  41184f14-0962-045f-860b-589e9bf4d006.png: /wp-content/uploads/2021/01/41184f14-0962-045f-860b-589e9bf4d006.png
  f1336b77-ac9e-b74c-1ffb-05f824899bd6.png: /wp-content/uploads/2021/01/f1336b77-ac9e-b74c-1ffb-05f824899bd6.png
  c2161697-5594-e9c4-a3c8-adff81d7348e.png: /wp-content/uploads/2021/01/c2161697-5594-e9c4-a3c8-adff81d7348e.png
  48f13fb1-b314-32ae-e735-858a222a5c30.png: /wp-content/uploads/2021/01/48f13fb1-b314-32ae-e735-858a222a5c30.png
  無題の図形描画-768x576.jpg: /wp-content/uploads/2021/01/%E7%84%A1%E9%A1%8C%E3%81%AE%E5%9B%B3%E5%BD%A2%E6%8F%8F%E7%94%BB-768x576.jpg
  無題の図形描画-375x281.jpg: /wp-content/uploads/2021/01/%E7%84%A1%E9%A1%8C%E3%81%AE%E5%9B%B3%E5%BD%A2%E6%8F%8F%E7%94%BB-375x281.jpg
---

こんにちは GMOグローバルサイン・ホールディングス株式会社　GSP事業部 PlayCanvas推進室室長の津田[@utautattaro](https://twitter.com/utautattaro)です。  
普段はPlayCanvasの事業責任者として普及促進活動をしたりWebGLのサンプルを作ったりしています。  
会社では珍しく(?)フロント系のエンジニアなので、今回はフロントエンドな話題を取り上げてみました。

```preserved-html
<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> このテックブログは遅すぎる</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 現在の実装とパフォーマンス</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> JAMStackとは</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> JAMStackを構成するうえで必要な要素</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 今回の成果物</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 機能</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> JAMStack版の実装とパフォーマンス</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> 選定基準</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1_1"><span class="outline__number">3.2.1.1</span> Static Site Generator</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1_2"><span class="outline__number">3.2.1.2</span> 静的ホスティング</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1_3"><span class="outline__number">3.2.1.3</span> CI/CD</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> パフォーマンス</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 実装</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> リポジトリの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> create-nuxt-app</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> ルーティング</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> 表示部分</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_1"><span class="outline__number">4.4.1</span> トップページ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_2"><span class="outline__number">4.4.2</span> 検索機能</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_3"><span class="outline__number">4.4.3</span> 目次機能</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5"><span class="outline__number">4.5</span> CI/CD</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_6"><span class="outline__number">4.6</span> PWA</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> まとめ</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__5_6_1"><span class="outline__number">5.6.1</span> 謝辞</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_6_2"><span class="outline__number">5.6.2</span> 参考文献・引用</a></li></ul></li></ul></li></ul>
</div>
```

```preserved-html
<h2 id="outline_1__1">このテックブログは遅すぎる</h2>
```

ついに会社のテックブログができたという話を聞いて見に行ったところ、いろいろ気になってしまったので、勝手に爆速にしたエントリです。今回はWordPress製のこのテックブログをゲリラ的にJAMStack実装して爆速にしたのでその結果と過程を残したいと思います。

```preserved-html
<h3 id="outline_1__1_1">現在の実装とパフォーマンス</h3>
```

Wappalyzerで確認したらこのような実装になっていました。  
[![](images/wp_editor_md_5a90524da6e443e38ccd0fca59229403.jpg)](images/wp_editor_md_5a90524da6e443e38ccd0fca59229403.jpg)  
ふむふむ、まあ会社としてPleskを結構押し出しているし、WordPressなら拡張性も高いしいいと思います。  
でもこれじゃパフォーマンスどうなんだろうと思ってLighthouseをかけてみました。  
![](images/af6ce9ba-c966-f3d7-6748-7314c85ccb24.png)  
ふむ、微妙です。これは会社の技術をアピールするブログとしていかがな数値でしょう。  
テックブログたるもの、Webパフォーマンスも完璧を目指すべき！ということで最近フロントエンド界隈で流行ってきているJAMStackアーキテクチャで勝手に作り直して計測比較してみたいと思います。

```preserved-html
<h2 id="outline_1__2">JAMStackとは</h2>
```

```preserved-html
<blockquote><p>
  JAMstackとは2016年ごろにNetrifyの創設者Matt Biilmann氏が提唱した新しいフロントエンドスタックです。 リクエストを受けてからサーバー上で処理を行いレスポンスを返す従来のWebサイトの配信方法とは異なり、JAMstackでは事前にビルドされたHTMLをCDN上で配信します。[1]
</p></blockquote>
```

旧来のWebアプリはこのようにWebページにアクセス後DBへデータを取得しに行っていました。  
![](images/41184f14-0962-045f-860b-589e9bf4d006.png)

それがJAMStackだと以下のようになります。  
![](images/f1336b77-ac9e-b74c-1ffb-05f824899bd6.png)  
エンドユーザー(※下列)はデプロイされた静的データを返却するWebサーバーにアクセスするだけなので爆速です。またDBとエンドユーザーの経路がつながっていないため、セキュリティも強固です。

```preserved-html
<p>ただこれだとDBが更新されてもWebサイトが古いままなのでエンドユーザーは古いデータにアクセスしてしまう恐れがあります。<br/>
ですがJAMStackアーキテクチャでは、<strong>DBが更新されるタイミングで都度デプロイ</strong>をするため、Webサーバーには最新の状態を保持し続けることができるのです。[2]
<p>つまるところユーザーが見るコンテンツは従来のようにクライアントサーバー間でアクセス時にやり取りするのではなく、事前にCI/CDでビルドして静的にホストしておこうぜという感じです。静的サイトとしてホストされるのでパフォーマンス的にもSEO的にもセキュリティ的にもばっちりとのこと。CI/CDが当たり前になってきたからこそ実現可能なアーキテクチャです。</p>
<h3 id="outline_1__2_1">JAMStackを構成するうえで必要な要素</h3>
<p>JAMStackでは、レガシーなWebサイトと違い、継続的にCI/CDを行いデプロイを繰り返すため、以下の要素がそれぞれ必要となります。</p>
<table>
<thead>
<tr>
<th align="center">名称</th>
<th align="center">サービス例</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">Static Site Generator</td>
<td align="center">next.js, nuxt.js, Gatsby, Gridsomeなどが有名</td>
</tr>
<tr>
<td align="center">CI/CD</td>
<td align="center">CircleCI, Github Actionsなど</td>
</tr>
<tr>
<td align="center">静的ホスティング</td>
<td align="center">共用サーバー、無料ではGithub pages, Netlifyなど</td>
</tr>
<tr>
<td align="center">APIs</td>
<td align="center">headless CMSではContentful, microCMSなど。WordPress REST APIでもOK</td>
</tr>
</tbody>
</table>
<h2 id="outline_1__3">今回の成果物</h2>
<p>ということで、まず結論から、今回はこのテックブログのJAMStack版コピーブログを作成しました。<br/>
<a class="wp-editor-md-post-content-link" href="https://gmocloud-adp.github.io/tech.gmogshd.com/">https://gmocloud-adp.github.io/tech.gmogshd.com/</a></p>
<h3 id="outline_1__3_1">機能</h3>
<p>今回はJAMStackで移行可能な範囲のみを再構築してコピーを作成しました。</p>
<table>
<thead>
<tr>
<th align="center">名称</th>
<th align="center">パス</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">トップページ</td>
<td align="center">/</td>
</tr>
<tr>
<td align="center">トップページ　ページネーション</td>
<td align="center">/page/:pagenumber</td>
</tr>
<tr>
<td align="center">検索</td>
<td align="center">/?s=[search word]</td>
</tr>
<tr>
<td align="center">記事ページ</td>
<td align="center">/:id</td>
</tr>
<tr>
<td align="center">カテゴリーページ</td>
<td align="center">/category/:id</td>
</tr>
</tbody>
</table>
<p>また、以下の機能は再現していません</p>
<table>
<thead>
<tr>
<th align="center">名称</th>
<th align="center">理由</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">コメント</td>
<td align="center">本家ブログにまだコメントが登録されていなかったため</td>
</tr>
<tr>
<td align="center">閲覧数表示</td>
<td align="center">WP REST APIで取得できなかったため</td>
</tr>
<tr>
<td align="center">タグ　/tag/:id</td>
<td align="center">本家ではタグ機能は動いていたが検索機能と混同されていたため</td>
</tr>
<tr>
<td align="center">アーカイブ　/:year/:month</td>
<td align="center">実装されているがブログ内に導線が存在しないため</td>
</tr>
</tbody>
</table>
<h3 id="outline_1__3_2">JAMStack版の実装とパフォーマンス</h3>
<p>今回は先ほど挙げた必要な要素としてそれぞれ</p>
<table>
<thead>
<tr>
<th align="center">名称</th>
<th align="center">選定サービス</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">Static Site Generator</td>
<td align="center">nuxt.js</td>
</tr>
<tr>
<td align="center">CI/CD</td>
<td align="center">Github Actions</td>
</tr>
<tr>
<td align="center">静的ホスティング</td>
<td align="center">Github pages</td>
</tr>
<tr>
<td align="center">APIs</td>
<td align="center">WordPress Rest API v2</td>
</tr>
</tbody>
</table>
<p>を選定しました。</p>
<h4 id="outline_1__3_2_1">選定基準</h4>
<p>WordPressからのJAMStack化を実現するために、まずWordPress側でWP REST APIに対応してくれていないと話になりません。<br/>
試しにWP REST APIのエンドポイントである(https://tech.gmogshd.com/wp-json/wp/v2/posts)[https://tech.gmogshd.com/wp-json/wp/v2/posts]　へアクセスしたところjsonが返ってきたので、実装を開始しました。</p>
<h5 id="outline_1__3_2_1_1">Static Site Generator</h5>
<p>今回はパフォーマンスチューニングが目的だったので使い慣れたnuxt.jsを選びました。GatsbyやGridsomeを利用するとdata-sourceとしてWordPressが選べるため、ただWordPress -&gt; JAMStack化だけしたい方はそちらの方が手軽です。</p>
<h5 id="outline_1__3_2_1_2">静的ホスティング</h5>
<p>手軽さ重視で今回はGithub Pagesを選定しました。またPerformanceの項目ではキャッシュ周りやサーバー周りの数値が割と細かくチェックされるため、一度素の状態でGithub Pagesをlighthouseで計測した際にサーバー周りの項目が指摘されていなかったのも決め手です。</p>
<h5 id="outline_1__3_2_1_3">CI/CD</h5>
<p>今回はGithub pagesにデプロイすることが決まっているためCI/CDは自ずとGithub Actionsになりました。</p>
<h4 id="outline_1__3_2_2">パフォーマンス</h4>
<p>lighthouseはこのようになりました。圧倒的です。<br/>
<img alt="" decoding="async" src="images/c2161697-5594-e9c4-a3c8-adff81d7348e.png"/></p>
<p>記事ページはこんな感じです。<br/>
<img alt="" decoding="async" src="images/48f13fb1-b314-32ae-e735-858a222a5c30.png"/><br/>
Performanceのスコアは環境によって左右されるのですが、これだけは満点行きませんでした。確認したところWordPress側で画像をWebp対応してくれれば行けそうです。<br/>
記事ページのAccessibilityはaタグの色が背景色の白とコントラスト比が少ないようで怒られました。</p>
<h2 id="outline_1__4">実装</h2>
<p>JAMStackサイトの作り方は、基本的に通常のStatic Site Generatorを利用した開発手法と大きく変わりません。</p>
<h3 id="outline_1__4_1">リポジトリの作成</h3>
<p>今回はGithubにべったり依存した形で構築するので、まずリポジトリを作ります。<br/>
リポジトリは <code>gmocloud-adp/tech.gmogshd.com</code>　としました。</p>
<h3 id="outline_1__4_2">create-nuxt-app</h3>
<p>できたらcreate-nuxt-appしていきます。このような設定でnuxt.jsアプリを作成しました。</p>
<pre><code class="line-numbers"># npx create-nuxt-app tech.gmogshd.com
create-nuxt-app v3.4.0
✨  Generating Nuxt.js project in tech.gmogshd.com
? Project name: tech.gmogshd.com
? Programming language: JavaScript
? Package manager: Npm
? UI framework: Bootstrap Vue
? Nuxt.js modules: Axios
? Linting tools: (Press &lt;space&gt; to select, &lt;a&gt; to toggle all, &lt;i&gt; to invert selection)
? Testing framework: None
? Rendering mode: Universal (SSR / SSG)
? Deployment target: Static (Static/JAMStack hosting)
? Development tools: jsconfig.json (Recommended for VS Code if you're not using typescript)
? What is your GitHub username? utautattaro
? Version control system: Git
</code></pre>
<p>個人的にBootStrapが好きなのでBootStrapを選択しています。<br/>
WP REST APIを参照する際にaxiosが必要なのでこの場でインストールします。Rendering mode, Deploy targetはそれぞれSSR、Staticを選択します。</p>
<p>アプリケーションができたらgit initしておきましょう。</p>
<pre><code class="line-numbers">git init
git add .
git commit -m "first commit"
git remote add origin https://github.com/gmocloud-adp/tech.gmogshd.com.git
git push -u origin master
</code></pre>
<h3 id="outline_1__4_3">ルーティング</h3>
<p>今回JAMStackで実装するページのルーティングは以下の通りとなります。</p>
<table>
<thead>
<tr>
<th align="center">名称</th>
<th align="center">パス</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">トップページ</td>
<td align="center">/</td>
</tr>
<tr>
<td align="center">記事ページ</td>
<td align="center">/:id</td>
</tr>
<tr>
<td align="center">トップページ　ページネーション</td>
<td align="center">/page/:pagenumber</td>
</tr>
<tr>
<td align="center">カテゴリーページ</td>
<td align="center">/category/:id</td>
</tr>
</tbody>
</table>
<p>これをnuxt.jsのpagesディレクトリで以下のように再現しました。</p>
<pre><code class="line-numbers">&gt; tree /f
pages
│  index.vue
│  _article.vue
│
├─category
│      _page.vue
│
└─page
        _page.vue
</code></pre>
<p>nuxt.config.jsではこのように動的ルーティングを生成しています。</p>
<p><code>nuxt.config.js</code></p>
<pre><code class="language-javascript line-numbers">generate: {
    async routes() {
        const generates = [];
        let categoryarray = [];

        /*/postsではカテゴリーはIDで入ってくるため先にカテゴリー一覧を取得する*/
        await axios.get("https://tech.gmogshd.com/wp-json/wp/v2/categories")
        .then((res)=&gt;
        {
            res.data.map(c =&gt; 
            {
                let category = {
                    "name" : c.name,
                    "slug" : c.slug,
                    "id" : c.id,
                    "articles" : []
                }

                categoryarray.push(category);
            })
        })

        /*全ページ取得*/
        await axios.get('https://tech.gmogshd.com/wp-json/wp/v2/posts?_embed&amp;per_page=100')
        .then((res) =&gt; 
        {
            res.data.map((post,index) =&gt; 
            {
                /*ひとつ前、一つ後の記事を取得*/
                let nextArticle = "";
                if(res.data[index - 1]) nextArticle = res.data[index - 1]; 
                let previousArticle = "";
                if(res.data[index + 1]) previousArticle = res.data[index + 1];

                for(let i = 0;i&lt;categoryarray.length;i++){
                    for(let l = 0;l&lt;post.categories.length;l++){
                        if(post.categories[l] == categoryarray[i].id){
                            if(post["categoryobj"]){
                                post["categoryobj"].push(categoryarray[i]);
                            }else{
                                post["categoryobj"] = [categoryarray[i]];
                            }
                        }
                    }
                }

                for(let i = 0;i&lt;categoryarray.length;i++){
                    for(let l = 0;l&lt;post.categories.length;l++){
                        if(post.categories[l] == categoryarray[i].id){
                            let eyecatchimgurl = "https://tech.gmogshd.com/wp-content/uploads/2020/10/eyecatch-2.png";
                            if(post._embedded["wp:featuredmedia"]){
                                eyecatchimgurl = post._embedded["wp:featuredmedia"][0].media_details.sizes.full.source_url;
                            }
                            categoryarray[i].articles.push({
                                "date" : post.date.slice(0,10),
                                "modified" : post.modified.slice(0,10),
                                "slug" : post.slug.replace(/%.*/g,""),//日本語カノニカルURLは除外する
                                "title" : post.title.rendered,
                                "eyecatchimgurl" : eyecatchimgurl,
                                "content" : post.content,
                                "description":post.excerpt.rendered,
                                "categoryobj":post.categoryobj
                            });
                        }
                    }
                }

                let obj = {
                    route: '/' + post.slug.replace(/%.*/g,""),
                    payload:{post : post ,next:nextArticle,previous:previousArticle}
                }
                /*10記事ごとに2ページ以降を入れていく*/
                if(index%10==0){
                    let pagenumber = parseInt(index/10 + 1,10);

                    let pagepath = "/page/"+pagenumber;
                    let pages = {
                        route:pagepath,
                        payload : {posts : res.data.slice(index,index+9),mine : pagenumber, numofpage : parseInt(res.data.length / 10 + 1,10)}
                    }
                    generates.push(pages);
                }

                generates.push(obj);
            })
        })

        /*カテゴリページ作成*/
        for(let i = 0;i&lt;categoryarray.length;i++){
            let obj = {
                route : '/category/' + categoryarray[i].slug,
                payload : categoryarray[i]
            }
            generates.push(obj);
        }
        return generates;
    }
},
</code></pre>
<h3 id="outline_1__4_4">表示部分</h3>
<h4 id="outline_1__4_4_1">トップページ</h4>
<p><code>async asyncData({ $axios }) {}</code>でビルド時にすべての記事を取得して表示するように実装しました。<br/>
本家が10記事ごとにページネーションをかましていたので、同じように表示していますが、実際には全記事検索用に事前に取得しています。</p>
<h4 id="outline_1__4_4_2">検索機能</h4>
<p>検索は本家と合わせて<code>s</code>クエリに検索結果を入れたら検索画面が出るようにしました。<br/>
WordPressでは<code>search=</code>クエリを記事取得のエンドポイントに追加すれば検索となるのでシンプルにそのまま実装しています。</p>
<p><code>index.vue</code></p>
<pre><code class="language-javascript line-numbers">mounted : function(){
  let self = this;
  if(this.$router.currentRoute.query.s){
    this.isSearch = true;
    self.posts = [];
    let endpoint = "https://tech.gmogshd.com/wp-json/wp/v2/posts?_embed&amp;per_page=100&amp;search=" + this.$router.currentRoute.query.s;
    axios.get(endpoint).then((res)=&gt;{
      self.articleCount = res.data.length;
      console.log(res.data);
      if(res.data.length == 0){
        return 0;
      }
      res.data.map((post,index) =&gt; {
        let obj;
        for(let i = 0;i&lt;self.allposts.length;i++){
          if(post.title.rendered == self.allposts[i].title){
            obj = {
              "title": self.allposts[i].title,
              "description" : self.allposts[i].description,
              "date":self.allposts[i].date,
              "modified":self.allposts[i].modified,
              "category":"hoge",
              "eyecatchimgurl":self.allposts[i].eyecatchimgurl,
              "slug":self.allposts[i].slug,
              "categoryobj":self.allposts[i].categoryobj
            }
          }
        }
        self.posts.push(obj);
      });
    });
  }
},
</code></pre>
<h4 id="outline_1__4_4_3">目次機能</h4>
<p>本家にもあったので実装しました。<br/>
WP REST APIで得られる本文はHTMLで書かれていたのですが<code>&lt;h1&gt;</code>から<code>&lt;h5&gt;</code>のタグはすべてidが振られていなかったため、idを振ってリスト化し、<code>vue-scrollto</code>でスムーススクロールするような処理を追加しました。</p>
<p><code>_article.vue</code></p>
<pre><code class="language-javascript line-numbers">async asyncData ({params, error, payload }) {
    // payloadでデータを受け取った場合
    if(payload){
        let content  = payload.post.content.rendered;
        let reg = /&lt;h[1-5].*?&lt;\/h[1-5]&gt;/g; /*ヘッダータグの正規表現*/
        let tables = payload.post.content.rendered.match(reg);
        let t = [];
        if(tables){
            for(let i=0;i&lt;tables.length;i++){
                let id = Math.random().toString(32).substring(2); //ランダム文字列を生成
                let obj = {
                    "tag" : tables[i].slice(1,3),
                    "id" : id,
                    "text" : tables[i].match(/&gt;.*&lt;/)[0].slice(1).slice(0,-1),
                }
                let replace = "&lt;"+obj.tag+" id='"+obj.id+"'&gt;"+obj.text+"&lt;/"+obj.tag+"&gt;";//ヘッダーを全て入れ替え
                content = content.replace(tables[i],replace);
                t.push(obj);
            }
        }

        /*目次データを返却*/
        return {
            tableofcontent : t
        }
    }
}
</code></pre>
<p><code>vue-scrollto</code>は<code>npm install</code>でインストールした後pluginに記述します</p>
<p><code>/plugins/vue-scrollto.js</code></p>
<pre><code class="language-javascript line-numbers">import Vue from 'vue'
import VueScrollTo from 'vue-scrollto'

Vue.use(VueScrollTo, {
 duration: 700,
 easing: [0, 0, 0.1, 1],
 offset: -100,
})
</code></pre>
<p><code>nuxt.config.js</code>での読み込みも忘れずに。</p>
<pre><code class="language-javascript line-numbers">plugins: [
    '~plugins/vue-scrollto'
],
</code></pre>
<p>最後に目次を表示してあげれば完璧です。</p>
<p><code>_article.vue</code></p>
<pre data-language="HTML"><code class="language-markup line-numbers">&lt;strong&gt;目次&lt;/strong&gt;&lt;b-button variant="outline-dark" v-b-toggle="'collapse-2'" class="m-1 px-1 py-1" style="font-size:12px; font-weight: bold;"&gt;&lt;span v-if="!opentoc"&gt;開く&lt;/span&gt;&lt;span v-if="opentoc"&gt;閉じる&lt;/span&gt;&lt;/b-button&gt;

&lt;!-- Element to collapse --&gt;
&lt;b-collapse id="collapse-2"&gt;
    &lt;b-list-group-item class="py-1 tablelist" v-bind:class="'t'+table.tag" v-scroll-to="'#' + table.id" v-for="table in tableofcontent" to href="#" v-html="table.text"&gt;&lt;/b-list-group-item&gt;
&lt;/b-collapse&gt;
</code></pre>
<h3 id="outline_1__4_5">CI/CD</h3>
<p>Github Actionを利用するので<code>.github/workflows/main.yml</code>に以下のように記載します。</p>
<p><code>.github/workflows/main.yml</code></p>
<pre><code class="language-yaml line-numbers"># This is a basic workflow to help you get started with Actions

name: CI

# Controls when the action will run. Triggers the workflow on push or pull request
# events but only for the master branch
on:
  push:
    branches: [ master ]
  schedule:
    - cron:  '0 0 * * *'

# A workflow run is made up of one or more jobs that can run sequentially or in parallel
jobs:
  # This workflow contains a single job called "build"
  build:
    # The type of runner that the job will run on
    runs-on: ubuntu-latest

    # Steps represent a sequence of tasks that will be executed as part of the job
    steps:
      # Checks-out your repository under $GITHUB_WORKSPACE, so your job can access it
      - name: Checkout 🛎️
        uses: actions/checkout@v2

      - name: setup node
        uses: actions/setup-node@v1
        with:
          node-version: '10.x'

      - name: Cache dependencies
        uses: actions/cache@v1
        with:
          path: ~/.npm
          key: ${{ runner.os }}-node-${{ hashFiles('**/package-lock.json') }}
          restore-keys: |
            ${{ runner.os }}-node-

      - name: install
        run: npm ci

      - name: test
        run: npm test

      - name: generate
        run: npm run generate

      - name: Deploy 🚀
        uses: JamesIves/github-pages-deploy-action@3.6.2
        with:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          BRANCH: gh-pages # The branch the action should deploy to.
          FOLDER: dist # The folder the action should deploy.
          CLEAN: true # Automatically remove deleted files from the deploy branch
</code></pre>
<p>WordPressからの更新通知についていくつか考えたのですが、いったん手軽にcronでデプロイを回してみました。<br/>
これで毎日0時0分(UTC)に更新がかかるようになりました。現在のテックブログの更新頻度では十分だと思います。</p>
<h3 id="outline_1__4_6">PWA</h3>
<p>lighthouseのチェックの際にPWAのバッヂもあるのでPWA化もしておきました。<br/>
<code>@nuxtjs/pwa</code>を利用すれば一瞬でできます。アイコンとテーマカラーを設定しないとlighthouse満点にならないので注意してください。</p>
<p>以上でJAMStackテックブログが構築できました！</p>
<h2 id="outline_1__5">まとめ</h2>
<p>ということで今回は勝手にWordPress -&gt; JAMStack化できました。<br/>
0からの構築だとルーティングについてはいろいろ考慮すべき点が多く大変でした。GatsbyやGridsomeのdata-source WordPressを利用すればその辺だいぶ楽になるのかもしれません。</p>
<p>コメント機能や表示回数など、一部持ち込めなかった機能もありましたが、表示速度もだいぶ高速化できましたしPWA化もできたのでホームに追加もできるようになりました。</p>
<p>ただJAMStackも完璧ではないため、長期で運用していくには保守性やホスティング先、CI/CDの上限を考える必要がありますし、指定時間に投稿ができない、コメントの反映が即時ではないためリアルタイムのコミュニケーションには不向きといろいろ課題もあります。</p>
<p>それぞれの良いところ、悪いところを理解したうえで最適なアーキテクチャを選定していきたいですね。</p>
<p>以上！ここまで読んでいただきありがとうございました。</p>
<h4 id="outline_1__5_6_1">謝辞</h4>
<p>この企画を最初に話した際に、既存のテックブログのシステムを思いっきり否定しているのに掲載を快諾してくださったCTO室浅野さん，大西さん。大変ありがとうございました。</p>
<h4 id="outline_1__5_6_2">参考文献・引用</h4>
[1]<a class="wp-editor-md-post-content-link" href="https://www.mitsue.co.jp/knowledge/blog/frontend/201912/10_0000.html#:~:text=JAMstack%E3%81%A8%E3%81%AF2016%E5%B9%B4,%E4%B8%8A%E3%81%A7%E9%85%8D%E4%BF%A1%E3%81%97%E3%81%BE%E3%81%99%E3%80%82">AWSでJAMstackことはじめ（基礎知識編）</a><br/>
[2]<a class="wp-editor-md-post-content-link" href="https://qiita.com/ozaki25/items/4075d03278d1fb51cc37">Jamstackって何なの？何がいいの？</a></p>
```
