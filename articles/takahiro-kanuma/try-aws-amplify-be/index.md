---
title: 素早くアイデアを実験できるAWS Amplifyを試す(バックエンド編)
published: '2022-01-18'
updated: '2024-11-20'
categories:
- backend
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。GMOグローバルサイン・ホールディングスCTO室の神沼(@t_kanuma)です。 本稿は以下の記事の後編です。シンプルなメモアプリを題材に、AWS
  Amplifyでサーバレスアプリ […]
cover: images/amplify-eye-catch-5.jpg
thumbnail: images/amplify-eye-catch-5-375x375.jpg
legacy_images:
  amp-be-1-1.png: /wp-content/uploads/2022/01/amp-be-1-1.png
  amp-be-1-1-1024x551.png: /wp-content/uploads/2022/01/amp-be-1-1-1024x551.png
  amp-be-db-1.png: /wp-content/uploads/2022/01/amp-be-db-1.png
  amp-be-db-1-1024x670.png: /wp-content/uploads/2022/01/amp-be-db-1-1024x670.png
  amp-be-db-2.png: /wp-content/uploads/2022/01/amp-be-db-2.png
  amp-be-db-2-1024x305.png: /wp-content/uploads/2022/01/amp-be-db-2-1024x305.png
  amp-be-api-3.png: /wp-content/uploads/2022/01/amp-be-api-3.png
  amp-be-1-2.png: /wp-content/uploads/2022/01/amp-be-1-2.png
  amp-be-1-2-1024x512.png: /wp-content/uploads/2022/01/amp-be-1-2-1024x512.png
  amp-be-api-4.png: /wp-content/uploads/2022/01/amp-be-api-4.png
  amp-be-api-4-1024x822.png: /wp-content/uploads/2022/01/amp-be-api-4-1024x822.png
  amp-be-api-5.png: /wp-content/uploads/2022/01/amp-be-api-5.png
  amp-be-api-5-1024x397.png: /wp-content/uploads/2022/01/amp-be-api-5-1024x397.png
  amp-be-api-6.png: /wp-content/uploads/2022/01/amp-be-api-6.png
  amp-be-api-6-1024x649.png: /wp-content/uploads/2022/01/amp-be-api-6-1024x649.png
  amp-be-auth-1.png: /wp-content/uploads/2022/01/amp-be-auth-1.png
  amp-be-auth-1-1024x318.png: /wp-content/uploads/2022/01/amp-be-auth-1-1024x318.png
  amp-be-auth-5.png: /wp-content/uploads/2022/01/amp-be-auth-5.png
  amp-be-auth-5-1024x354.png: /wp-content/uploads/2022/01/amp-be-auth-5-1024x354.png
  amp-be-auth-6.png: /wp-content/uploads/2022/01/amp-be-auth-6.png
  amp-be-auth-6-1024x345.png: /wp-content/uploads/2022/01/amp-be-auth-6-1024x345.png
  amp-be-auth-7.png: /wp-content/uploads/2022/01/amp-be-auth-7.png
  amp-be-auth-7-1024x694.png: /wp-content/uploads/2022/01/amp-be-auth-7-1024x694.png
  amp-be-env-1.png: /wp-content/uploads/2022/01/amp-be-env-1.png
  amp-be-env-1-1024x270.png: /wp-content/uploads/2022/01/amp-be-env-1-1024x270.png
  amp-be-env-2.png: /wp-content/uploads/2022/01/amp-be-env-2.png
  amp-be-env-2-1024x639.png: /wp-content/uploads/2022/01/amp-be-env-2-1024x639.png
  amp-be-test-1.png: /wp-content/uploads/2022/01/amp-be-test-1.png
  amp-be-test-1-1024x552.png: /wp-content/uploads/2022/01/amp-be-test-1-1024x552.png
  amplify-eye-catch-5.jpg: /wp-content/uploads/2022/01/amplify-eye-catch-5.jpg
  amplify-eye-catch-5-375x375.jpg: /wp-content/uploads/2022/01/amplify-eye-catch-5-375x375.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。GMOグローバルサイン・ホールディングスCTO室の神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。

本稿は以下の記事の後編です。シンプルなメモアプリを題材に、[AWS Amplify](https://docs.amplify.aws/lib/q/platform/js/)でサーバレスアプリのバックエンドの構築/開発を試します。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/try-aws-amplify-fe/">素早くアイデアを実験できるAWS Amplifyを試す(フロントエンド編)</a></li>
</ul>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 環境概略図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 1. DynamoDBの構築</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> クラウドへプッシュ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> データロード</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 2. API Gatewayの構築 / Lambda Functionの実装</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> API GatewayとLambdaの関係</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> 備考：最初に目指した姿</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> API Gatewayの構築</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> Lambda Function(memosFunction)の実装</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> クラウドへプッシュ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> ここまでの検証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_6"><span class="outline__number">3.6</span> 備考: ローカル環境での動作</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 3. Cognitoで認証認可の構築</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> ユーザープールの構築</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> API Gatewayとの統合</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> フロントエンド側のコード修正</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_1"><span class="outline__number">4.3.1</span> Amplifyライブラリのインストールとmain.jsの修正</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_2"><span class="outline__number">4.3.2</span> サインアップ/サインイン/サインアウト処理</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_3"><span class="outline__number">4.3.3</span> リソースアクセス処理</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> 前述のLambda Functionコードの修正</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 4. 最終的な検証</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> フロントエンドの環境変数設定</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> フルスタックでのCI/CDパイプラインの実行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> ブラウザからの検証</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 終わりに</a></li></ul>
</div>

<h2 id="outline_1__1">環境概略図</h2>

[![](images/amp-be-1-1-1024x551.png)](images/amp-be-1-1.png)

それではバックエンドの構築/開発を始めます。フロントエンドと同様に、amplify-cliのガイドに従いながら進めます。順番としては、DynamoDB → API Gateway/Lambda → Cognitoの順です。

<h2 id="outline_1__2">1. DynamoDBの構築</h2>

以下のコマンドでDBを構築します。

<pre><code class="language-bash line-numbers">amplify add storage
</code></pre>

下のキャプチャの通り、DynamoDBのテーブル名、パーティションキー、ソートキー、GSI、Streamsの構成を設定します。

amplify-cliのガイド内容から、必要なカラムを全て定義しなくてはいけないと感じるかもしれませんがそうではありません。DynamoDBはスキーマレスですので、パーティションキー、ソートキー、GSI以外のカラムをここで入力する必要はありません。  
実際、これら以外のカラムを入力したとしても生成されるCloudFormationテンプレートには反映されません。（このちょっとした分かりにくさはGitHubに[Issue](https://github.com/aws-amplify/amplify-cli/issues/4840)として上がっています。）

[![](images/amp-be-db-1-1024x670.png)](images/amp-be-db-1.png)

ガイドが正常に完了すると、ローカルのプロジェクトにDynamoDBのCloudFormationテンプレートなどが生成されます。

<h3 id="outline_1__2_1">クラウドへプッシュ</h3>

以下のコマンドでAWS上にDynamoDBを構築します。

<pre><code class="language-bash line-numbers">amplify push storage
</code></pre>

[![](images/amp-be-db-2-1024x305.png)](images/amp-be-db-2.png)

完了後、以下のAWS CLIコマンドやDynamo DBのコンソールから構築できていることを確認できます。（ちなみに、デフォルトではCapacity ModeはProvisionedで、RCUs/WCUsはそれぞれ5で設定されます。）

<pre><code class="language-bash line-numbers">aws dynamodb list-tables
aws dynamodb describe-table --table-name memo-prod
</code></pre>

<h3 id="outline_1__2_2">データロード</h3>

Amplifyから外れてしまいますが、AWS CLIでデータをインサートします。

<pre><code class="language-bash line-numbers">aws dynamodb batch-write-item  \
    --request-items file://request-items.json
</code></pre>

<pre><code class="language-json line-numbers">{
    "memo-prod": [
        {
            "PutRequest": {
                "Item": {
                    "userId": {
                        "N": "1"
                    },
                    "title": {
                        "S": "今日やること"
                    },
                    "text": {
                        "S": "お風呂を掃除して掃除機をかけてゴミを出して部屋を片付けて郵便局に行く。"
                    },
                    "favorite": {
                        "BOOL": false
                    },
                    "done": {
                        "BOOL": false
                    },
                    "archived": {
                        "BOOL": false
                    }
                }
            }
        },
        {
            "PutRequest": {
                "Item": {
                    "userId": {
                        "N": "1"
                    },
                    "title": {
                        "S": "明日やること"
                    },
                    "text": {
                        "S": "自転車を点検に出して、ドラッグストアに行ってティッシュペーパーを買う。"
                    },
                    "favorite": {
                        "BOOL": false
                    },
                    "done": {
                        "BOOL": false
                    },
                    "archived": {
                        "BOOL": true
                    }
                }
            }
        },
        // omit (その他レコード)
    ]
}
</code></pre>

以下のコマンドやDynamoDBのコンソールからデータを確認できます。

<pre><code class="language-bash line-numbers">aws dynamodb scan --table-name memo-prod
</code></pre>

ここまででDynamoDBの構築ができました。

<h2 id="outline_1__3">2. API Gatewayの構築 / Lambda Functionの実装</h2>

<h3 id="outline_1__3_1">API GatewayとLambdaの関係</h3>

下図のようにリソースを2つ(memos, archives)用意して、リソースごとに1:1になるLambda Functionを用意します。amplify-cliのガイドに従うと、HTTPメソッドはANYで用意されます。Serverless Expressフレームワークを選択して、Function内部でPath+HTTPメソッドごとに関数を用意する形になります。（モノリス的アプローチでLambdaの実装方式としてどうなのか、アンチパターンではないかという気もしますが・・・）

[![](images/amp-be-api-3.png)](images/amp-be-api-3.png)

<h4 id="outline_1__3_1_1">備考：最初に目指した姿</h4>

当初はLambdaのGood Practiceに従い、HTTPメソッドをANYにするのを辞めて、下図のようにPath+HTTPメソッドごとにLambda Functionを用意しようと思いました。LambdaテンプレートにHello Worldを選択し、CloudFormationテンプレートを手修正してトライしてみましたが上手くいかず、しかも一度構築した後にamplify update apiで更新すると、手修正の部分が上書きされて元に戻ってしまうことも分かりました。ここは大人しくガイドに従うことにします。

[![](images/amp-be-1-2-1024x512.png)](images/amp-be-1-2.png)

<h3 id="outline_1__3_2">API Gatewayの構築</h3>

以下のコマンドでAPI Gatewayを1つと、その裏のLambda Functionの雛形を2つ作ります。

<pre><code class="language-bash line-numbers">amplify add api
</code></pre>

[![](images/amp-be-api-4-1024x822.png)](images/amp-be-api-4.png)

Advanced Settingsの部分で、上で構築したDynamoDBのCRUD権限を設定しています。Lambda Layerは今回は利用しません。また、Lambdaの環境変数およびシークレット値(AWS Systems Manager Parameter Store)の設定は(amplify update apiコマンドで)後でも出来ると考え何も設定していません。

最後の部分で、この時点ではAPI Key/Resource Policy/CORSなどによるアクセス制御、およびIAM/Lambda Authorizer/Cognitoによる認証認可についても何も設定していません。（CORSについてはデフォルトで有効化されます。プリフライトのOPTIONメソッドが任意のorigin、またAuthorizationなどいくつかのカスタムheaderを許容する形で生成されます。また後述するLambda Functionテンプレートで各種HTTPメソッドに対応するCORSの設定が生成されます。任意のoriginとカスタムheaderを許容するコードがテンプレートに組み込まれます。）

<h3 id="outline_1__3_3">Lambda Function(memosFunction)の実装</h3>

<pre><code class="language-js line-numbers">// app.js

/* Amplify Params - DO NOT EDIT
    ENV
    REGION
    STORAGE_DYNAMO001_ARN
    STORAGE_DYNAMO001_NAME
    STORAGE_DYNAMO001_STREAMARN
Amplify Params - DO NOT EDIT */

var express = require("express");
var bodyParser = require("body-parser");
var awsServerlessExpressMiddleware = require("aws-serverless-express/middleware");

// declare a new express app
var app = express();
app.use(bodyParser.json());
app.use(awsServerlessExpressMiddleware.eventContext());

// Enable CORS for all methods
app.use(function (req, res, next) {
  res.header("Access-Control-Allow-Origin", "*");
  res.header("Access-Control-Allow-Headers", "*");
  next();
});

const AWS = require("aws-sdk");
const docClient = new AWS.DynamoDB.DocumentClient();

app.get("/memos", async function (req, res) {
  const params = {
    ExpressionAttributeValues: {
      ":archived": false,
    },
    FilterExpression: "archived = :archived",
    TableName: process.env.STORAGE_DYNAMO001_NAME,
  };

  try {
    const memos = await docClient.scan(params).promise();
    return res.status(200).json({ memos: memos.Items });
  } catch (err) {
    res.status(500).json({ errMessage: err.message });
  }
});

app.post("/memos", async function (req, res) {
  // omit...
});

app.post("/memos/:id", async function (req, res) {
  // omit...
});

app.put("/memos/:id", async function (req, res) {
  // omit...
});

module.exports = app;
</code></pre>

<h3 id="outline_1__3_4">クラウドへプッシュ</h3>

API GatewayとLambda FunctionをAWSにデプロイします。

<pre><code class="language-bash line-numbers">amplify push api
</code></pre>

[![](images/amp-be-api-5-1024x397.png)](images/amp-be-api-5.png)

CLIやコンソールからリソースを確認できると思います。

<h3 id="outline_1__3_5">ここまでの検証</h3>

前述の通り、この時点ではアクセス制御/認証認可の設定はしておらず、APIはパブリックな状態です。ローカルPCからAPIクライアントツールでAPIを呼び出してみます。

[![](images/amp-be-api-6-1024x649.png)](images/amp-be-api-6.png)

正常に呼び出すことができました。  
ここまででAPI GatewayとLambda Functionの構築ができました。

<h3 id="outline_1__3_6">備考: ローカル環境での動作</h3>

現時点で（2022/1/13）Amplifyは、APIがGraphQL(AppSync)であれば背後のLambdaとDynamoDB含めて、丸ごとローカルで動作させることが可能のようです。（基盤としてJavaを必要とします。Dockerではないようです。）しかし、RESTは対応していないようです。Lambda Function単体をローカルで動作させることもできるようですが、その場合はAmplify外でDynamo DB Localを構築する必要があるようにも見えます。

また[公式Doc](https://docs.amplify.aws/cli/usage/mock/#function-mock-limitations)上に、以下の記載もあります。ここはスルーして、AWS上で動作させることにしました。

<blockquote><p>
  Testing with amplify mock function should be used to get quick feedback on the correctness of your function but should not be used as a substitute for testing in a cloud development environment.
</p></blockquote>

<h2 id="outline_1__4">3. Cognitoで認証認可の構築</h2>

CognitoにUser Poolを構築し、サインアップ/サインイン後にJWTを発行してもらい認可処理を行います。既にサインアップ/サインイン画面を用意しているため、Amplify提供のPre-Built UIではなく、マニュアルで[AmplifyライブラリのAuthクラス](https://aws-amplify.github.io/amplify-js/api/classes/authclass.html)をコールする実装にします。

<h3 id="outline_1__4_1">ユーザープールの構築</h3>

<pre><code class="language-bash line-numbers">amplify add auth
</code></pre>

デフォルト構成とサインインオプションにユーザー名を選択して、ガイドを完了しPushしました。（デフォルト構成によるサインアップ/サインインエクスペリエンスの内容は割愛します。）

[Cognitoの認証方法](https://docs.aws.amazon.com/ja_jp/cognito/latest/developerguide/user-pools-API-operations.html "Cognitoの認証方法")には大まかにUser Pool APIを使う方法と、Hosted UI and/or OIDC APIを使う方法の2種類があると思います。このデフォルト構成ではシンプルに、独自のカスタムフロントエンドでサインイン情報を収集する前者を使うように構成されるようです。（ちなみにですが、AmplifyライブラリはUser Pool APIの実装である[Amazon Cognito Identity SDK for JavaScript](https://www.npmjs.com/package/amazon-cognito-identity-js)をラップしているようです）

[![](images/amp-be-auth-1-1024x318.png)](images/amp-be-auth-1.png)

<h3 id="outline_1__4_2">API Gatewayとの統合</h3>

どうやら少なくとも[REST APIにおいてマニュアルでAuthクラスを呼び出す場合は](https://docs.amplify.aws/lib/restapi/authz/q/platform/js/)、amplify-cliでAPI GatewayとCognitoの連携はできないように見えます。API Gatewayのコンソールから連携させて、Cognitoが発行するアクセストークン(JWT)を検証するようにします。

[![](images/amp-be-auth-5-1024x354.png)](images/amp-be-auth-5.png)

[![](images/amp-be-auth-6-1024x345.png)](images/amp-be-auth-6.png)

先ほど成功したAPIアクセスが、アクセストークンなしでは401になることが確認できました。  
[![](images/amp-be-auth-7-1024x694.png)](images/amp-be-auth-7.png)

コンソールからマニュアルで変更しまいましたが、これは果たして大丈夫なのか・・・。試しにaws-cliでAPIに変更を加えてPushし、上記のCognitoの変更がどうなるかを確認して見たところ、やはり変更が上書きされて無くなってしまいました。ここは個人的に課題を残す結果になりました。（AppSyncだと話が変わるのかもしれません。）

<h3 id="outline_1__4_3">フロントエンド側のコード修正</h3>

<h4 id="outline_1__4_3_1">Amplifyライブラリのインストールとmain.jsの修正</h4>

[公式Doc](https://docs.amplify.aws/lib/auth/getting-started/q/platform/js/#configure-your-application)の通りのため、コードは割愛します。

<h4 id="outline_1__4_3_2">サインアップ/サインイン/サインアウト処理</h4>

ここも[公式Doc](https://docs.amplify.aws/lib/auth/emailpassword/q/platform/js/)の通りのため、コードは割愛します。注意点が3つあります。

<ul>
<li>Cognitoユーザプールのカスタム属性を使う場合は、<a class="wp-editor-md-post-content-link" href="https://docs.amplify.aws/lib/auth/emailpassword/q/platform/js/#custom-attributes">ここに記載の通り</a>サインアップ処理前にコンソールからカスタム属性を追加しておく必要があります。（今回はカスタム属性にuserIdを追加しています。）</li>
<li>デフォルト構成ではサインアップでは検証コードがメール通知されました。Auth.confirmSignUp(..)で、もしくはCognitoコンソールからユーザーをActivateする必要があります。</li>
<li><a class="wp-editor-md-post-content-link" href="https://docs.amplify.aws/lib/auth/mfa/q/platform/js/#advanced-use-cases">ここに記載の通り</a>、AuthクラスからではなくCognitoコンソールからユーザーを登録した場合は、Auth.sigIn(..)の呼び出しで認証が完了しません。レスポンスのchallengeNameはNEW_PASSWORD_REQUIREDで、sessionはnullで返ってきます。この場合、さらにAuth.completeNewPassword(..)をコールする必要があります。コンソールでユーザー登録した時点ではユーザ情報やトークンの取得ができません。</li>
</ul>

<h4 id="outline_1__4_3_3">リソースアクセス処理</h4>

Authクラスは、Auth.siginIn(..)時にLocalStorageにJWTを保管します。そしてAuth.siginOut(..)時に LocalStorageからJWTを削除します。LocalStorageから取り出してAPIコールしてもいいですが、ここでは試しに直前にCognitoから取得する形でリソースアクセスしてみます。

Amplifyにおけるリソースアクセスの実装方式の通例はAmplifyライブラリの[APIクラス](https://aws-amplify.github.io/amplify-js/api/classes/apiclass.html)を使うことだと思いますが、ここでは後述するフロントエンドの環境変数設定を試したく、あえてFetch APIでアクセスしてみます。

<pre><code class="language-js line-numbers">  methods: {
    async showMemos() {
        const jwt = (await Auth.currentSession()).getIdToken().getJwtToken();
        const response = await fetch(
          `${process.env.VUE_APP_API_BASE_URL}/memos`,
          {
            cache: "no-store",
            method: "GET",
            mode: "cors",
            headers: {
              "Content-Type": "application/json",
              Authorization: `Bearer ${jwt}`,
            },
          }
        );

        const body = await response.json();
        if (response.ok) {
          this.memos = body.memos;
        } else {
          // TODO 401でログイン、その他はエラーを投げる。
        }
        // omit...
    }
</code></pre>

<h3 id="outline_1__4_4">前述のLambda Functionコードの修正</h3>

DB検索条件に、JWTのClaimの1つであるuserIdを追加します。  
これはCognitoで追加したカスタム属性です。

またuserIdはDynamoDB構築時にパーティションキーに設定していました。  
DB読み取りメソッドをscan(..)からquery(..)に修正して（今のデータ内容だと変わりないですが）検索性能を向上させます。

<pre><code class="language-js line-numbers">// omit...
app.get("/memos", async function (req, res) {
  const params = {
    ExpressionAttributeValues: {
      ":archived": false,
      ":userId": parseInt(
        req.apiGateway.event.requestContext.authorizer.claims["custom:userId"],
        10
      ),
    },
    KeyConditionExpression: "userId = :userId",
    FilterExpression: "archived = :archived",
    TableName: process.env.STORAGE_DYNAMO001_NAME,
  };

  try {
    const memos = await docClient.query(params).promise();
    return res.status(200).json({ memos: memos.Items });
  } catch (err) {
    res.status(500).json({ errorMessage: err.message });
  }
});
// omit...
</code></pre>

ここまでで構築/開発作業が一通り完了しました。

<h2 id="outline_1__5">4. 最終的な検証</h2>

<h3 id="outline_1__5_1">フロントエンドの環境変数設定</h3>

Ampifyコンソールからフロントエンド環境変数にバックエンドのエンドポイントを設定します。

[![](images/amp-be-env-1-1024x270.png)](images/amp-be-env-1.png)

buildspecも修正します。（赤枠を追加します。）

[![](images/amp-be-env-2-1024x639.png)](images/amp-be-env-2.png)

<h3 id="outline_1__5_2">フルスタックでのCI/CDパイプラインの実行</h3>

ローカルGitにamplifyディレクトリと修正したフロントエンド側コードをコミット後、GitHubにPushしてフルスタックのパイプラインを実行します。バックエンドのビルドの実行ログを確認すると、クラウドの現環境とコミットしたCloudFormationテンプレートとの差分を見て、クラウド環境をアップデートしているように見えます。

<h3 id="outline_1__5_3">ブラウザからの検証</h3>

上記完了後にブラウザからホストされたドメインにアクセスします。サインアップ/サインイン/サインアウト/リソースアクセスに問題がないことを確認できました。

[![](images/amp-be-test-1-1024x552.png)](images/amp-be-test-1.png)

<h2 id="outline_1__6">終わりに</h2>

以上のように手数をかけずに素早くサーバレスな、すなわち定型的な運用作業を必要とせず、スケールに応じたコスト最適化が成された、スケーラブルでアベイラブルなバックエンド環境を構築することができました。

Cypressでの[E2Eテスト](https://amplify-sns.workshop.aws/ja/80_e2e_test.html)を追加してCI/CDパイプラインの質を高めて、さらにAnaliyticsカテゴリでAmazon Pinpointを構築しユーザー行動をコホート分析するなどして、市場からのフィードバックループを回していくことができるのではと考えます。

また今回は単純な環境でしたが、複数のGitブランチ/複数のバックエンド環境を用いて複数人で開発する際は[このドキュメント](https://amplify-sns.workshop.aws/ja/70_multi_env.html)が役立ちそうです。

どなたかのお役に立てたならば幸いです。
