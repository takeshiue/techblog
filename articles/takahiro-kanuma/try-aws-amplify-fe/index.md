---
title: 素早くアイデアを実験できるAWS Amplifyを試す(フロントエンド編)
published: '2022-01-11'
updated: '2024-11-20'
categories:
- frontend
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。GMOグローバルサイン・ホールディングスCTO室の神沼(@t_kanuma)です。 この記事ではAWS Amplifyを利用したサーバレスアプリ開発の一例として、サンプルアプリ(SP
  […]
cover: images/amplify-eye-catch-4-768x576.jpg
thumbnail: images/amplify-eye-catch-4-375x281.jpg
legacy_images:
  amplify-fe-arch.png: /wp-content/uploads/2022/01/amplify-fe-arch.png
  amplify-fe-arch-1024x618.png: /wp-content/uploads/2022/01/amplify-fe-arch-1024x618.png
  what-is-amplify-1.png: /wp-content/uploads/2022/01/what-is-amplify-1.png
  what-is-amplify-1-1024x573.png: /wp-content/uploads/2022/01/what-is-amplify-1-1024x573.png
  jwt-memo-app1.png: /wp-content/uploads/2021/12/jwt-memo-app1.png
  jwt-memo-app1-1024x510.png: /wp-content/uploads/2021/12/jwt-memo-app1-1024x510.png
  amplify-fe-0-3.png: /wp-content/uploads/2022/01/amplify-fe-0-3.png
  amplify-fe-0-3-1024x485.png: /wp-content/uploads/2022/01/amplify-fe-0-3-1024x485.png
  amplify-fe-0-4.png: /wp-content/uploads/2022/01/amplify-fe-0-4.png
  amplify-fe-0-4-1024x531.png: /wp-content/uploads/2022/01/amplify-fe-0-4-1024x531.png
  amplify-fe-init.png: /wp-content/uploads/2022/01/amplify-fe-init.png
  amplify-fe-init-1024x445.png: /wp-content/uploads/2022/01/amplify-fe-init-1024x445.png
  amplify-fe-init-done.png: /wp-content/uploads/2022/01/amplify-fe-init-done.png
  amplify-fe-init-done-1024x262.png: /wp-content/uploads/2022/01/amplify-fe-init-done-1024x262.png
  amplify-fe-0-1.png: /wp-content/uploads/2022/01/amplify-fe-0-1.png
  amplify-fe-0-1-250x300.png: /wp-content/uploads/2022/01/amplify-fe-0-1-250x300.png
  amplify-fe-0-8.png: /wp-content/uploads/2022/01/amplify-fe-0-8.png
  amplify-fe-0-8-1024x426.png: /wp-content/uploads/2022/01/amplify-fe-0-8-1024x426.png
  amplify-fe-2-1.png: /wp-content/uploads/2022/01/amplify-fe-2-1.png
  amplify-fe-2-1-1024x88.png: /wp-content/uploads/2022/01/amplify-fe-2-1-1024x88.png
  amplify-fe-2-2.png: /wp-content/uploads/2022/01/amplify-fe-2-2.png
  amplify-fe-2-2-1024x99.png: /wp-content/uploads/2022/01/amplify-fe-2-2-1024x99.png
  amplify-fe-2-3-1.png: /wp-content/uploads/2022/01/amplify-fe-2-3-1.png
  amplify-fe-2-3-1-1024x733.png: /wp-content/uploads/2022/01/amplify-fe-2-3-1-1024x733.png
  amplify-fe-2-9.png: /wp-content/uploads/2022/01/amplify-fe-2-9.png
  amplify-fe-2-9-1024x598.png: /wp-content/uploads/2022/01/amplify-fe-2-9-1024x598.png
  amplify-fe-2-5.png: /wp-content/uploads/2022/01/amplify-fe-2-5.png
  amplify-fe-2-5-1024x711.png: /wp-content/uploads/2022/01/amplify-fe-2-5-1024x711.png
  amplify-fe-2-8.png: /wp-content/uploads/2022/01/amplify-fe-2-8.png
  amplify-fe-2-8-1024x417.png: /wp-content/uploads/2022/01/amplify-fe-2-8-1024x417.png
  amplify-fe-2-6.png: /wp-content/uploads/2022/01/amplify-fe-2-6.png
  amplify-fe-2-6-1024x545.png: /wp-content/uploads/2022/01/amplify-fe-2-6-1024x545.png
  amplify-fe-2-7.png: /wp-content/uploads/2022/01/amplify-fe-2-7.png
  amplify-fe-2-7-1024x607.png: /wp-content/uploads/2022/01/amplify-fe-2-7-1024x607.png
  amplify-fe-3-3.png: /wp-content/uploads/2022/01/amplify-fe-3-3.png
  amplify-fe-3-3-1024x172.png: /wp-content/uploads/2022/01/amplify-fe-3-3-1024x172.png
  amplify-eye-catch-4-768x576.jpg: /wp-content/uploads/2022/01/amplify-eye-catch-4-768x576.jpg
  amplify-eye-catch-4-375x281.jpg: /wp-content/uploads/2022/01/amplify-eye-catch-4-375x281.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。GMOグローバルサイン・ホールディングスCTO室の神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。

この記事では[AWS Amplify](https://aws.amazon.com/jp/amplify/ "AWS Amplify")を利用したサーバレスアプリ開発の一例として、サンプルアプリ(SPA)を題材にその様子を記載します。前編となるこの記事では、Amplifyでアプリのフロントエンド側をホストします。またフロントエンドのCI/CDパイプラインを調整します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> AWS Amplifyとは？ その特徴について</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 用途</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 題材</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> フロントエンド側の構築の流れ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 0. アプリ（フロントエンド側）の開発</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 1. amplify-cliのインストールと初期化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 2. ホスティング</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> Git連携</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> ビルド構成設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> CI/CDパイプライン実行とホスト完了</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 3. CI/CDパイプライン調整(リント/単体テストの追加)</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> その他の機能</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> 終わりに</a></li></ul>
</div>

<h2 id="outline_1__1">AWS Amplifyとは？ その特徴について</h2>

Amplifyとは、モダンでクラウドネイティブなWeb/モバイルアプリの構築を高速に推進してくれるコンシェルジュのようなサービスと言えると思います。

[![](images/amplify-fe-arch-1024x618.png)](images/amplify-fe-arch.png)

上図の一般的なAWSサーバレス構成を考えたときに、サーバレスな時点で既にインフラの**差別化に繋がらない重労働(Undifferentiated Heavy Lifting)** をAWSにオフロードしていると言えますが、**Amplifyを使うことでこのオフロードにさらに拍車をかけることができます**。Amplifyは以下の図のように開発者と各AWSサービスの間に入り、環境の構築を肩代わりしてくれます。ユーザは各サービスを直接触らなくて良いわけです。  
[![](images/what-is-amplify-1-1024x573.png)](images/what-is-amplify-1.png)

具体的には開発者はAmpilfyが用意するCLI上のガイド（モード）に従い、提示される選択肢をチョイスしていきます。（サービスによりますが）最終的にはAmplifyはその選択内容に沿ったCloudFormationテンプレートを生成してくれます。（対象によりますが開発者が各サービスに対しガイドの範囲外の構成設定をしたい際は、テンプレートを直接修正することも可能です。）  
これをアプリのフロントエンド側プロジェクトを起点にして行います。そのプロジェクトの中でバックエンドAPIなどの機能（CloudFormationテンプレートやプログラムファイル）を随時追加していく形をとるわけです。

<h3 id="outline_1__1_1">用途</h3>

<p><strong>新規サービスのアイデアを素早く試行錯誤する、言い換えればプロトタイプやMVPを高速に作り、実験（仮説検証）のフィードバックループを回す用途に向いていると思います。</strong>開発プロセスで言えば、1人もしくはごく少人数の開発者で、まずフロントエンド側のモックアップを作り、アーリーアダプターのフィードバックを得た後にフロントエンドプロジェクトにバックエンドを追加する形で開発していくイメージです。</p>

一方、フロントエンドチーム/バックエンドチームに分かれて疎結合に並列で開発を進めるには向いていないと考えます。その場合、AWSサーバレスのバックエンド開発ツールにはAmplifyではなく、[AWS SAM](https://aws.amazon.com/jp/serverless/sam/)を使うのがデファクトな手法でしょう。

<h2 id="outline_1__2">題材</h2>

以下の記事でも使ったシンプルなメモアプリを題材にします。以下の記事ではバックエンドにFlaskを使いましたが、この記事ではそこをLambdaを中心とするAWSのサーバレス構成に変えます。フロントエンド部分はそのまま流用します。  
[Flask-JWT-ExtendedでSPA(Vue.js+Flask)のAPI認可を実装する](/use-flask-jwt-extended/ "Flask-JWT-ExtendedでSPA(Vue.js+Flask)のAPI認可を実装する")

[![](images/jwt-memo-app1-1024x510.png)](images/jwt-memo-app1.png)

<h2 id="outline_1__3">フロントエンド側の構築の流れ</h2>

ここからは具体的に以下の流れでアプリのフロントエンド側を構築していきます。

<ol>
<li>アプリ（フロントエンド側）の開発</li>
<li>amplify-cliのインストールと初期化</li>
<li>ホスティング</li>
<li>CI/CDパイプライン調整</li>
</ol>

<h2 id="outline_1__4">0. アプリ（フロントエンド側）の開発</h2>

前述の通りアプリのフロントエンド側を起点にするため、まずそこを開発しておく必要があります。今回のアプリではフレームワークにVue.jsを使っています。（Amplifyは他のメジャーなWebフロントエンドFWとモバイルアプリFWもサポートしています。詳細は公式Docをご確認ください。）

<p>これはただの備考ですが、この時点でのバックエンド(REST API)はAWSのAPI Gatewayを利用してモックにしました。<strong>これは昨今のAPI Driven Design/Devにおいてプロジェクトをスタートさせる常套手段だと考えます。</strong>API Gatewayのこの機能を利用することで、フロントエンドとバックエンドの開発を分離して並列で進めることができます。</p>

[![](images/amplify-fe-0-3-1024x485.png)](images/amplify-fe-0-3.png)

[![](images/amplify-fe-0-4-1024x531.png)](images/amplify-fe-0-4.png)

<h2 id="outline_1__5">1. amplify-cliのインストールと初期化</h2>

npmでamplify-cliをインストールします。

<pre><code class="language-bash line-numbers">npm install -g @aws-amplify/cli
</code></pre>

アプリプロジェクトのルートディレクトリにて以下のコマンドでamplifyを初期化します。

<pre><code class="language-bash line-numbers">amplify init
</code></pre>

amplify-cliはプロジェクト構成を検知して、それ自体のConfigを設定してくれます。（自分で変更することも可能です。）

[![](images/amplify-fe-init-1024x445.png)](images/amplify-fe-init.png)

AWS Profileの設定などをして、amplify-cliからCloudFormationを介して初期化が完了すると以下のメッセージが表示されます。

[![](images/amplify-fe-init-done-1024x262.png)](images/amplify-fe-init-done.png)

以下の通り、ローカルのプロジェクトディレクトリにamplifyディレクトリが追加されていることを確認できます。

[![](images/amplify-fe-0-1-250x300.png)](images/amplify-fe-0-1.png)

またAWSコンソールを見ると、プロジェクトが作成されていることを確認できます。

[![](images/amplify-fe-0-8-1024x426.png)](images/amplify-fe-0-8.png)

<p>ここからは、上記のメッセージの通りamplify add {category}で機能を追加していきます。(<strong>categoryには、hosting, api, auth, analytics,notificationなどが入ります。</strong>詳細は公式Docをご確認ください。)</p>

<h2 id="outline_1__6">2. ホスティング</h2>

以下のコマンドでAWS上にアプリをホストします。  
(開発者からは見えませんが、S3+CloudFrontの環境にホストされます。)

<pre><code class="language-bash line-numbers">amplify add hosting
</code></pre>

<h3 id="outline_1__6_1">Git連携</h3>

初期化と同様、amplify-cliが用意するガイドに従い進めていきます。今回はCI/CDパイプラインを構築するため以下の通り選択します。

[![](images/amplify-fe-2-1-1024x88.png)](images/amplify-fe-2-1.png)

[![](images/amplify-fe-2-2-1024x99.png)](images/amplify-fe-2-2.png)

ここで前述のAWSコンソールに飛ばされます。GitHubなどのGitサービスプロバイダーを選択後、OAuth2の認証を経て、対象のリポジトリとブランチを選択します。（フロントエンドはブランチごとに環境を作成することができます。）

[![](images/amplify-fe-2-3-1-1024x733.png)](images/amplify-fe-2-3-1.png)

<h3 id="outline_1__6_2">ビルド構成設定</h3>

バックエンドの環境名に、上記でAmplifyを初期化したときに指定した環境名を選択します。またバックエンドに対してもCI/CDパイプラインを有効化しています。

[![](images/amplify-fe-2-9-1024x598.png)](images/amplify-fe-2-9.png)

buildspecファイルが自動で作成されます。（後から変更可能です。）

[![](images/amplify-fe-2-5-1024x711.png)](images/amplify-fe-2-5.png)

<h3 id="outline_1__6_3">CI/CDパイプライン実行とホスト完了</h3>

設定完了直後から、buildspecに従ったパイプラインが実行されます。

[![](images/amplify-fe-2-8-1024x417.png)](images/amplify-fe-2-8.png)

プロビジョンでコンテナによる一時的なビルド環境が生成され、ビルド、そしてデプロイと続いていきます。（各工程のリンクから実行ログを確認できます。）

また、Amplifyからドメインとサーバー証明書が振られます。パイプラインが正常に完了すれば、ホスト完了でWebサイトにアクセスできます。（今後パイプラインはGitリポジトリへのコードのpushごとに実行されます。）

[![](images/amplify-fe-2-6-1024x545.png)](images/amplify-fe-2-6.png)

<h2 id="outline_1__7">3. CI/CDパイプライン調整(リント/単体テストの追加)</h2>

前述のbuildspecファイルを修正して、パイプラインにリントと単体テストを組み込んでみます。まずpackage.jsonにこれを実行するnpm scriptを追加します。

<pre><code class="language-json line-numbers">// omit..
  "scripts": {
    "local-serve": "vue-cli-service serve --mode local",
    "serve": "vue-cli-service serve",
    "lint": "vue-cli-service lint",
    "test:unit": "vue-cli-service test:unit",
     // 追加
    "test": "vue-cli-service lint &amp;&amp; vue-cli-service test:unit",
    "build": "vue-cli-service build"
  },
// omit...
</code></pre>

次いで、Amplifyコンソールからbuildspecファイルを修正します。（赤枠の中を追記します。）  
[![](images/amplify-fe-2-7-1024x607.png)](images/amplify-fe-2-7.png)

もう一度パイプラインを実行して、ビルドの実行ログからリントと単体テストが実行されていることを確かめます。

[![](images/amplify-fe-3-3-1024x172.png)](images/amplify-fe-3-3.png)

CI/CDパイプラインの調整ができました。

<h2 id="outline_1__8">その他の機能</h2>

上記で述べた以外にAmplifyはカスタムドメインの設定やパイプライン実行時のメール通知、Basic認証付加などの機能を持ちます。詳細は公式Docをご確認ください。

<h2 id="outline_1__9">終わりに</h2>

<p><strong>Amplifyを使いフロントエンド側のホストとCI/CDパイプラインを高速に構築することができました。</strong>次回、バックエンド側の開発の様子をポストしたいと思います。<br/>
どなたかのお役に立てたならば幸いです。</p>
