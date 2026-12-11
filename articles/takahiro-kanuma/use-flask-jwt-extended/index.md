---
title: Flask-JWT-ExtendedでSPA(Vue.js+Flask)のAPI認可を実装する
published: '2021-12-07'
updated: '2023-05-01'
categories:
- backend
- frontend
summary: こんにちは。CTO室の神沼(@t_kanuma)です。 本稿はPythonのWebフレームワーク”Flask“のJWT周りのライブラリである “Flask-JWT-Extended“を使ったAPI認可の […]
cover: images/flask-jwt-extended-eye-catch-768x426.png
thumbnail: images/flask-jwt-extended-eye-catch-375x208.png
legacy_images:
  jwt-memo-app1.png: /wp-content/uploads/2021/12/jwt-memo-app1.png
  jwt-memo-app1-1024x510.png: /wp-content/uploads/2021/12/jwt-memo-app1-1024x510.png
  jwt-memo-app2.png: /wp-content/uploads/2021/12/jwt-memo-app2.png
  jwt-memo-app2-1024x510.png: /wp-content/uploads/2021/12/jwt-memo-app2-1024x510.png
  jwt-system-arch.png: /wp-content/uploads/2021/12/jwt-system-arch.png
  jwt-system-arch-1024x492.png: /wp-content/uploads/2021/12/jwt-system-arch-1024x492.png
  flask-jwt-extended-eye-catch-768x426.png: /wp-content/uploads/2021/12/flask-jwt-extended-eye-catch-768x426.png
  flask-jwt-extended-eye-catch-375x208.png: /wp-content/uploads/2021/12/flask-jwt-extended-eye-catch-375x208.png
---

こんにちは。CTO室の神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。  
本稿はPythonのWebフレームワーク”[Flask](https://flask.palletsprojects.com/en/2.0.x/ "Flask")“のJWT周りのライブラリである  
“[Flask-JWT-Extended](https://flask-jwt-extended.readthedocs.io/en/stable/ "Flask-JWT-Extended")“を使ったAPI認可の実装に関する記事です。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 題材</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> アプリケーションの構成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> バージョン</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> インストール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 初期化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> コンフィグ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> ログイン処理</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__7_1"><span class="outline__number">7.1</span> JWT生成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_2"><span class="outline__number">7.2</span> コールバック登録</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_3"><span class="outline__number">7.3</span> その他</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__7_3_1"><span class="outline__number">7.3.1</span> CORS対応</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4"><span class="outline__number">7.4</span> ログイン処理の検証</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_1"><span class="outline__number">7.4.1</span> JWT形式のアクセストークン</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_2"><span class="outline__number">7.4.2</span> CSRFトークン</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_2_1"><span class="outline__number">7.4.2.1</span> 1. クライアントとサーバのドメインが同じ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_4_2_2"><span class="outline__number">7.4.2.2</span> 2. クライアントとサーバのドメインが異なる</a></li></ul></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> リソースアクセス</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__8_1"><span class="outline__number">8.1</span> 認可処理</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_2"><span class="outline__number">8.2</span> カスタムデコレーター</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> ログアウト(JWTの破棄)</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__10"><span class="outline__number">10</span> 画面遷移などのイベントでの有効性チェック</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__11"><span class="outline__number">11</span> 公開鍵ペアによる署名と検証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__12"><span class="outline__number">12</span> リフレッシュトークン</a></li></ul>
</div>

<h2 id="outline_1__1">題材</h2>

過去に[Vuetify](https://vuetifyjs.com/ja/ "Vuetify")を試したときに作った簡単なメモアプリを流用しました。  
そのバックエンドをFlaskで実装します。

[![](images/jwt-memo-app1-1024x510.png)](images/jwt-memo-app1.png)

---

[![](images/jwt-memo-app2-1024x510.png)](images/jwt-memo-app2.png)

<h2 id="outline_1__2">アプリケーションの構成</h2>

[![](images/jwt-system-arch-1024x492.png)](images/jwt-system-arch.png)

<h2 id="outline_1__3">バージョン</h2>

・ Python : 3.9.8  
・ Flask : 2.0.2  
・ Flask-JWT-Extended : 4.3.1

<h2 id="outline_1__4">インストール</h2>

筆者、pipenvを使っています。

<pre><code class="language-bash line-numbers">pipenv install flask-jwt-extended
</code></pre>

<h2 id="outline_1__5">初期化</h2>

SQLAlchemyやMarshmallowと同様です。

<pre><code class="language-python line-numbers"># main/__init__.py (app.pyです)
from flask_jwt_extended import JWTManager

jwt = JWTManager()
def create_app():
    app = Flask(__name__)
    app.config.from_object('config')
    # omit...
    jwt.init_app(app)
    return app
</code></pre>

<h2 id="outline_1__6">コンフィグ</h2>

このアプリをデプロイして公開する気は全くないのですが、XSSとCSRF対策のためJWTをCookieに保管します。(保管場所のセキュリティについては、この[記事](https://qiita.com/Hiro-mi/items/18e00060a0f8654f49d6 "記事")がとてもためになりました。)

<pre><code class="language-python line-numbers"># config.py

# 署名鍵(対称鍵)
# デフォルトのアルゴリズムはHS256
JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')

# デフォルトは15分
JWT_ACCESS_TOKEN_EXPIRES = datetime.timedelta(minutes=10)

JWT_TOKEN_LOCATION = ['cookies']

# CSRF対策 - same siteにのみCookieを送信する。
JWT_COOKIE_SAMESITE = 'Strict'

# XSS対策 - デフォルトでhttponly=Trueのため、設定不要

# httpsでのみCookieを送信する。ローカル環境のためFalseの設定。
JWT_COOKIE_SECURE = os.getenv('JWT_COOKIE_SECURE')
</code></pre>

<h2 id="outline_1__7">ログイン処理</h2>

<h3 id="outline_1__7_1">JWT生成</h3>

<pre><code class="language-python line-numbers"># auth/controller.py
from flask_jwt_extended import (create_access_token, set_access_cookies,
                                unset_access_cookies, verify_jwt_in_request)
from main import jwt　  # 上で宣言済み

@auth.route('/login', methods=['POST'])
def authenticate() -&gt; Tuple[Response, int]:
    app.logger.info('login started')

    req_data: Any = request.get_json()

    user_name_to_auth: Optional[str] = req_data['user_name']
    password_to_auth: Optional[str] = req_data['password']

    user = User.query.filter(User.user_name == user_name_to_auth)\
        .filter(User.password == password_to_auth).one_or_none()

    if user is not None:
        app.logger.info('login succeeded')
        # アクセストークンの生成
        access_token = create_access_token(
            identity=user_schema.dump(user))
        response = make_response()
        # クッキーにアクセストークンを配置する。
        set_access_cookies(response, access_token)
        return response, 200
    else:
        app.logger.info('login failed')
        return jsonify({'msg': 'Wrong login id or password.'}), 401
</code></pre>

<h3 id="outline_1__7_2">コールバック登録</h3>

このライブラリではアクセストークン作成時やリソースアクセス時に起動するデコレーター群を用意しています。(詳細は[こちら](https://flask-jwt-extended.readthedocs.io/en/stable/api/#module-flask_jwt_extended "こちら")をご確認ください。)

<pre><code class="language-python line-numbers"># auth/controller.py

# JWTのsubject claimを決める。
# returnの内容がjwtの"sub"に入る。
# create_access_token(..)実行時に起動する。
@jwt.user_identity_loader
def identity_user(user):
    return user['id']

# claimを追加する。
# create_access_token(..)実行時に起動する。
@jwt.additional_claims_loader
def add_claims_to_access_token(identity):
    return {
        'department': 'CTO Office',
        'manager_role_attached': False
    }

# @jwt_requiredが付与されている関数の実行前に起動する。
# (つまりリソースにアクセスした時)
# @jwt_requiredを付与した関数の中で、current_user変数でここでreturnする値を参照できる。
@jwt.user_lookup_loader
def lookup_user(_jwt_header, jwt_data):
    identity = jwt_data["sub"]
    return User.query.filter_by(id=identity).one_or_none()
</code></pre>

<h3 id="outline_1__7_3">その他</h3>

<h4 id="outline_1__7_3_1">CORS対応</h4>

Flask-CORSをインストールして使います。

<pre><code class="language-python line-numbers"># python側
# main/__init__.py (app.pyです)
from flask_cors import CORS

def create_app():
    app = Flask(__name__)

    # omit...

    # origins　-&gt; レスポンスヘッダにAccess-Control-Allow-Originを付与する。
    # supports_credentials -&gt; レスポンスヘッダにAccess-Control-Allow-Credentialsを付与する。 フロントエンドがCookie(アクセストークン)をAPIに送信できるようになる。
    CORS(app, resources={
     '/*': {'origins': os.getenv('FRONTEND_ORIGIN'), 'supports_credentials': True}})

    # omit...
</code></pre>

<pre><code class="language-js line-numbers">// Vue側のログイン処理
// views/Login.vue

// omit...
methods: {
    async login() {
      if (this.$refs.form.validate()) {
          const response = await fetch(
            `${process.env.VUE_APP_API_BASE_URL}/auth/login`,
            {
              method: "POST",
             // Cookie(アクセストークン)をAPIに送るため
              credentials: "include",
              headers: {
                "Content-Type": "application/json",
              },
              body: JSON.stringify({
                user_name: this.loginName,
                password: this.password,
              }),
            }
          );

          if (response.ok) {
            this.$router.push("/");
          } else {
            // TODO 401でログイン画面にエラーメッセージを表示する。
            // その他はエラーページに遷移する。
          }
      }
    },
    // omit...
</code></pre>

<h3 id="outline_1__7_4">ログイン処理の検証</h3>

ログイン処理成功後、APIは以下の2つのCookie項目を返します。

access\_token\_cookie=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJmcmVzaCI6ZmFsc2UsImlhdCI6MTYzODg1MDU0NiwianRpIjoiYmZjZDdkZGItNGI0NC00MzI4LWJlZDAtZDdjN2I3ZGRmN2U1IiwidHlwZSI6ImFjY2VzcyIsInN1YiI6MSwibmJmIjoxNjM4ODUwNTQ2LCJjc3JmIjoiNmE2YWVkZDktNjgxMi00NzU0LTljOTQtNTYxMDBkMWI4YTFmIiwiZXhwIjoxNjM4ODUxMTQ2LCJkZXBhcnRtZW50IjoiQ1RPIE9mZmljZSIsIm1hbmFnZXJfcm9sZV9hdHRhY2hlZCI6ZmFsc2V9.awA\_wTX9mLnOBVHvVGCbVDmP0xBgOiKYVyUtwZVVrkQ; Secure; HttpOnly; Path=/; SameSite=Strict

csrf\_access\_token=6a6aedd9-6812-4754-9c94-56100d1b8a1f; Secure; Path=/; SameSite=Strict

<h4 id="outline_1__7_4_1">JWT形式のアクセストークン</h4>

1つ目はJWT形式のアクセストークンです。以下、この[サイト](https://jwt.io/ "サイト")でデコードした結果です。　　  
(ヘッダーとペイロード)

<pre><code class="language-json line-numbers">{
  "typ": "JWT",
  "alg": "HS256"
}
</code></pre>

<pre><code class="language-json line-numbers">{
  "fresh": false,
  "iat": 1638850546,
  "jti": "bfcd7ddb-4b44-4328-bed0-d7c7b7ddf7e5",
  "type": "access",
  "sub": 1,
  "nbf": 1638850546,
  "csrf": "6a6aedd9-6812-4754-9c94-56100d1b8a1f",
  "exp": 1638851146,
  "department": "CTO Office",
  "manager_role_attached": false
}
</code></pre>

subにユーザIDが入っていること、追加したclaimが下部に入っていることが確認できます。

<h4 id="outline_1__7_4_2">CSRFトークン</h4>

このライブラリはデフォルトでCSRFトークンを付与してくれます。  
またJWTの方にも同じCSRFトークンが入っていることが確認できます。

これを次のリクエストでヘッダーの”X-CSRF-TOKEN”に設定して送信する必要があります。 そうすることで、サーバ側でこのライブラリが、リクエストヘッダーとJWTの中のCSRFトークンが同じであることチェックすることができるわけです。これによりそのリクエストがクライアントにとって意図したものであると確証が取れます。

ここで2種類のクライアントを考えてみます。

<h5 id="outline_1__7_4_2_1">1. クライアントとサーバのドメインが同じ</h5>

このメモアプリサイトと同じ構成です。JWTはXSS対策でHttpOnlyがついていますが、CSRFトークンにはついていないため、このメモアプリサイトのJavaScriptから取得可能です。

ただ、今回のケースで言えば、CookieにSameSite=Strictを設定しており、かつクライアントがこのフロントエンドしか存在しないため、このCSRFトークンの仕組みがなくても、CSRF攻撃は起きません。下記No.2のようにSame Site以外のクライアントを持つ場合、このCSRFトークンが必要になると考えます。

<h5 id="outline_1__7_4_2_2">2. クライアントとサーバのドメインが異なる</h5>

OAuthでの3rd Party Clientがクライアントになる場合を考えます。この場合、CookieではSameSite=Noneにして、CSRFトークンの仕組みを導入する必要があると考えます。

注意点として、このライブラリのデフォルトの設定だとCSRFトークンがCookieとして返ってきてしまうため、異なるドメインの3rd Party ClientがCSRFトークンを参照することができません。そこでコンフィグにて[`JWT_CSRF_IN_COOKIES = False`](https://flask-jwt-extended.readthedocs.io/en/stable/options/#JWT_CSRF_IN_COOKIES)を設定する必要があると考えます。そうした上でサーバサイドでCSRFトークンをHTTPレスポンスボディもしくはカスタムレスポンスヘッダに設定して返すことで、正当な3rd Party Clientからは正常にリソースにアクセスすることができ、攻撃者からのアクセスを防げると考えます。

<h2 id="outline_1__8">リソースアクセス</h2>

<h3 id="outline_1__8_1">認可処理</h3>

jwt\_requiredアノテーションを付与することで、それを付与した関数の実行前に、 JWTが有効あるかを検証してくれます。

またcurrent\_userで上記のコールバック（jwt.user\_lookup\_loader）で返却する値を取得できます。以下ではJWTの中のユーザIDを元にDBアクセスをしています。

コメントアウトしていますが(e.g. authorizationの部分)、Claimを取得してその内容を元に権限チェックができます。

<pre><code class="language-python line-numbers"># Python側
# memo/controller.py
from flask_jwt_extended import current_user, jwt_required

# omit...

@memo.route('', methods=['GET'])
@jwt_required()
def get_memos() -&gt; Tuple[Response, int]:
    app.logger.info('get_memos started')

    # e.g. authorization
    # claims = get_jwt()
    # if claims['manager_role_attached'] is False:
    #     return jsonify({'msg': 'access to this resource is not allowed'}), 403

    memos: List[Memo] = Memo.query.filter(Memo.user_id == current_user.id).\
        filter(Memo.archived == false()).order_by(Memo.id.asc()).all()
    return jsonify(memo_schema.dump(memos)), 200
</code></pre>

<pre><code class="language-js line-numbers">// Vue側
// views/MemoList.vue

// omit...
  methods: {
    async showMemos() {
        const response = await fetch(
          `${process.env.VUE_APP_API_BASE_URL}/memos`,
          {
            cache: "no-store",
            method: "GET",
            credentials: "include",
            headers: {
              "X-CSRF-TOKEN": this.$cookies.get("csrf_access_token"),
            },
          }
        );

        if (response.ok) {
             this.memos = await reponse.json();
        } else {
            // TODO 不正なトークンにより401が発生する場合があり得る。
            // その場合ログイン画面に遷移、その他の場合はエラー投げる
        }
    },
</code></pre>

<h3 id="outline_1__8_2">カスタムデコレーター</h3>

各関数に同じ認可処理を実装するためにはカスタムデコレータが有用です。  
自作のアノテーションを付与することで認可処理をAOPできます。  
詳細は[ここ](https://flask-jwt-extended.readthedocs.io/en/stable/custom_decorators/ "ここ")をご確認ください。

<h2 id="outline_1__9">ログアウト(JWTの破棄)</h2>

ログアウトしたのにCookieにまだ有効なJWTを残すのはセキュリティ上よくないと考えます。  
ここでXSS対策によりJavaScriptからCookie(JWT)を読み取ることはできません。  
フロントエンドから要求して、API側で破棄します。

<pre><code class="language-python line-numbers"># auth/controller.py
from flask_jwt_extended import (create_access_token, set_access_cookies,
                                unset_access_cookies, verify_jwt_in_request)

# omit...

@auth.route('/logout', methods=['POST'])
def logout():
    app.logger.info('logout started.')
    response: Response = make_response()
    # cookieから取り除く。
    unset_access_cookies(response)
    return response, 200
</code></pre>

<h2 id="outline_1__10">画面遷移などのイベントでの有効性チェック</h2>

JWTが無効(有効期限切れ、未発行など)な状態での画面遷移、URL直打ちについてもログイン画面に遷移させています。（ここではそうではありませんが、良いUXのために有効期限切れの場合はリフレッシュトークンでアクセストークンをリフレッシュするのが通例だと思います。）

以下、Vueで画面遷移またはURL直打ちの際に、遷移先の処理を開始する前にインターセプトしてAPI側で有効性をチェックしています。無効の場合、ログイン画面にリダイレクトします。

<pre><code class="language-js line-numbers">// router/index.js
import auth from "@/modules/auth.js";

// omit...
router.beforeEach(async (to, from, next) =&gt; {
  if (to.matched.some((record) =&gt; record.meta.requiresAuth)) {
    if (await isLoggedIn()) {
      next();
    } else {
      next({
        path: "/login",
      });
    }
  } else {
    next();
  }
});
</code></pre>

<pre><code class="language-js line-numbers">// modules/auth.js
export default {
  _getCookie: (name) =&gt; {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(";").shift();
  },
  async isLoggedIn() {
      const response = await fetch(
        `${process.env.VUE_APP_API_BASE_URL}/auth/status`,
        {
          cache: "no-store",
          method: "GET",
          credentials: "include",
          headers: {
            "X-CSRF-TOKEN": this._getCookie("csrf_access_token"),
          },
        });
      return response.ok;
  },
// omit...
</code></pre>

<pre><code class="language-python line-numbers"># auth/controller.py
from flask_jwt_extended import (create_access_token, set_access_cookies,
                                unset_access_cookies, verify_jwt_in_request)

# omit...

@auth.route('/status', methods=['GET'])
def isLoggedIn():
    app.logger.info('isloggedIn started.')
    # アノテーションでなく、以下のメソッド呼び出しで検証する。
    verify_jwt_in_request()
    return make_response(), 200
</code></pre>

<h2 id="outline_1__11">公開鍵ペアによる署名と検証</h2>

OAuthのような認可サーバとリソースサーバが別れている場合は、対称鍵ではなく公開鍵ペアでの署名と検証をすると思います。そのような場合は、[コンフィグ](https://flask-jwt-extended.readthedocs.io/en/stable/options/#configuration-options "コンフィグ")のJWT\_PRIVATE\_KEY  
とJWT\_PUBLIC\_KEY項目で鍵を設定できます。

<h2 id="outline_1__12">リフレッシュトークン</h2>

本稿では[リフレッシュトークン](https://flask-jwt-extended.readthedocs.io/en/stable/refreshing_tokens/ "リフレッシュトークン")についてはスコープ外としました。

以上でこの記事を終わります。  
どなたかのお役に立てたならば幸いです。  
最後までお読みいただき、ありがとうございました。
