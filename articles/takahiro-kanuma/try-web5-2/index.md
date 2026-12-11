---
title: TBDのWeb5 JS SDKとSSI SDKを試す(中編)
published: '2024-03-13'
updated: '2024-11-20'
categories:
- decentralized-identity
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型アイデンティティの研究をしている開発者の神沼@t_kanumaです。 この記事は以下の前編の続編です。
  TBDのWeb5 JS […]
cover: images/web5-2.jpg
thumbnail: images/web5-2-375x375.jpg
legacy_images:
  jwt-memo-app1.png: /wp-content/uploads/2021/12/jwt-memo-app1.png
  jwt-memo-app1-1024x510.png: /wp-content/uploads/2021/12/jwt-memo-app1-1024x510.png
  web5-2-env-1.png: /wp-content/uploads/2024/03/web5-2-env-1.png
  web5-2-env-1-1024x346.png: /wp-content/uploads/2024/03/web5-2-env-1-1024x346.png
  wp_editor_md_d47f3ab512e4880b2a4eeadcf820eb45.jpg: /wp-content/uploads/2024/03/wp_editor_md_d47f3ab512e4880b2a4eeadcf820eb45.jpg
  wp_editor_md_3be2061f46a2ac4910e1991edaa4027f.jpg: /wp-content/uploads/2024/03/wp_editor_md_3be2061f46a2ac4910e1991edaa4027f.jpg
  web5-2.jpg: /wp-content/uploads/2023/07/web5-2.jpg
  web5-2-375x375.jpg: /wp-content/uploads/2023/07/web5-2-375x375.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型アイデンティティの研究をしている開発者の神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事は以下の前編の続編です。

[TBDのWeb5 JS SDKとSSI SDKを試す(前編)](/try-web5-1/)

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 参考資料</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 概要</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> アプリ仕様</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> ユースケース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 機能</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 構築 / 実装</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> Remote Nodeの構築</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1_1"><span class="outline__number">5.1.1</span> 備考: DIDのDWN Serverへの登録</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> DWA/Local Nodeの実装</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_1"><span class="outline__number">5.2.1</span> @web5のパッケージ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_2"><span class="outline__number">5.2.2</span> プログラム構造</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_3"><span class="outline__number">5.2.3</span> Web5インスタンス生成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2_4"><span class="outline__number">5.2.4</span> Protocol Definition</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> 各機能に対するWeb5インターフェイスの利用するメソッド</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 試行 / デモ</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> 1. アプリ起動と相手のDID登録</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> 2. Alice(Bob)によるメモの作成と読取</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> 3. Alice(Bob)によるメモの更新、削除と読取</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 別の方式: 相手のRemote Nodeへのメッセージ送信</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> 今後の深掘り</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">参考資料</h2>

DIF JapanのMonthly Call(2023/12)にて発表した際のスライドです。  
前編の内容を深掘りする内容になっています。

[Speaker Deck: Web5の全体像](https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang)

<h2 id="outline_1__2">概要</h2>

前編で述べた通り、Web5 JS SDKを使い簡易なDecentralized Web Appを作る試みをします。

筆者自作の何かと色々試すときに使っている以下のメモアプリがあります。  
このアプリはフロントエンドにVueを利用し、バックエンドはAWSサーバレス環境でのGraphQL APIという典型的なSPAです。これを後述の環境図に示すブラウザ上で動作するDWAに変更し、2つのDWN間でデータを共有することを試します。

[![](images/jwt-memo-app1-1024x510.png)](images/jwt-memo-app1.png)

<h2 id="outline_1__3">アプリ仕様</h2>

<h3 id="outline_1__3_1">ユースケース</h3>

仕事上のパートナーであるAliceとBobは、アプリを通し互いにメモを共有します。

<h3 id="outline_1__3_2">機能</h3>

アプリはメモに対し基本的なCRUD機能を持ちます。  
基本的には、Alice(Bob)が自分のデータを自分のRemote Nodeに置き、許可を与えられたBob(Alice)がそれを読み取るという形です。

<ul>
<li>作成
<ul>
<li>アプリはまず自Local Nodeにメモを作成し、その後に自Remote Nodeに同期します。</li>
</ul>
</li>
<li>読取
<ul>
<li>アプリは自Local Node上の自分で作ったメモを読み取ります。</li>
<li>アプリは相手Remote Node上にアクセスし、許可されたメモを読み取ります。</li>
</ul>
</li>
<li>更新
<ul>
<li>アプリは自Local Node上の既存メモを更新し、自Remote Nodeに同期します。これを行えるのは自分だけです。</li>
</ul>
</li>
<li>削除
<ul>
<li>更新機能と同様です。</li>
</ul>
</li>
</ul>

<h2 id="outline_1__4">環境</h2>

[![](images/web5-2-env-1-1024x346.png)](images/web5-2-env-1.png)

以下、ポイントです。

<ul>
<li>ユーザーはブラウザ上で同じアプリを利用します。</li>
<li>Local NodeのストレージはChrome内のIndexed DB(Level DB)であり、オリジンごとに管理されます。</li>
<li>Alice
<ul>
<li>Local Nodeのホスト先: localhost(PC上のコンテナ)</li>
<li>Remote Nodeの場所: EC2インスタンス上のコンテナ</li>
</ul>
</li>
<li>Bob
<ul>
<li>Local Nodeのホスト先: localhost(PC上のコンテナ)</li>
<li>Remote Nodeの場所: EC2インスタンス上のコンテナ</li>
</ul>
</li>
</ul>

<h2 id="outline_1__5">構築 / 実装</h2>

<h3 id="outline_1__5_1">Remote Nodeの構築</h3>

上記環境図の通り、EC2インスタンス内にTBDの[DWN Server](https://github.com/TBD54566975/dwn-server)のコンテナを1つ建てます。その中にAliceとBobそれぞれのRemote Nodeが作られる形です。(試行であるためローカルのコンテナ上に建てても問題ないと思いますが、実際の運用に近づけた方がわかりやすいと考え、クラウドに建てています。)

以下、docker-compose.ymlです。

<pre><code class="language-yaml line-numbers">services:
  dwn-server:
    image: ghcr.io/tbd54566975/dwn-server:dwn-sdk-0.2.12
    ports:
      - 3000:3000
    volumes:
      - data:/dwn-server/data
    environment:
      - DS_PORT=3000
volumes:
  data:
</code></pre>

<h4 id="outline_1__5_1_1">備考: DIDのDWN Serverへの登録</h4>

DWN Serverのデフォルト設定では、全てのDIDに対しRemote Nodeとしての利用を許可します。[参考資料 P.29](https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=29)で述べていた”Remote NodeとしてDWN Serverの利用を登録、許可する”の方法についてですが、[開発ドキュメントのRegistration Requirements](https://github.com/TBD54566975/dwn-server?tab=readme-ov-file#registration-requirements)に、DWN Serverが提供する2つの手法が書かれています。

<h3 id="outline_1__5_2">DWA/Local Nodeの実装</h3>

Vue/VuetifyとWeb5 SDKを用いてDWA/Local Nodeを実装します。  
細かい点は[コードリポジトリ](https://bitbucket.org/gmogshd-cto-office-ssi/dw-memo-app/src/1.0/)をご参照ください。

ポイントを列挙します。

<h4 id="outline_1__5_2_1">@web5のパッケージ</h4>

package.jsonを見てもらえるとわかりますが、[参考資料P.14](https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=14)の通り、[@web5/apiパッケージ](https://www.npmjs.com/package/@web5/api)をインストールして使います。

ポイントとして、今回はブラウザ上のDWAであるため、このパッケージのブラウザ環境に対応したJSファイルをCDNからインポートして使っています。(2024/3/15追記: @web5/apiのpackage.jsonをよく確認した所、下記に追記したようにyarnインストールしたモジュール内のブラウザ対応JSファイルをimportして動かせました。)

<pre><code class="language-ts line-numbers">// src/modues/Web5s.ts
import { Web5 } from "https://cdn.jsdelivr.net/npm/@web5/api@0.8.4/dist/browser.mjs";

// 2024/3/15追記: もしくは
// import { Web5 } from "@web5/api/browser";
</code></pre>

また、型定義ファイルを含むこのパッケージをdevDependenciesにyarnインストールした上で、CDN経由のJSと型定義ファイルを繋ぐために、以下のモジュール定義を用意しています。

<pre><code class="language-ts line-numbers">// src/types/cdn.d.ts
declare module "https://cdn.jsdelivr.net/npm/@web5/api@*" {
  export * from "@web5/api";
}

// 2024/3/15追記: もしくは
// declare module "@web5/api/browser" {
//   export * from "@web5/api";
// }
</code></pre>

バージョンと依存するパッケージは以下の通りです。

<pre><code class="language-yarn line-numbers">"@web5/api@^0.8.4":
  version "0.8.4"
  resolved "https://registry.yarnpkg.com/@web5/api/-/api-0.8.4.tgz#b78ea5b54b44345764db87b64a8f552e68514468"
  integrity sha512-3kqh7KQeeffsOBi+K5Vhpa59+ZgdI1em16drrRd7h59Jj4m8a09Enhw7WjWNLre7rTG84hQqB9+rpS1VHnOaKQ==
  dependencies:
    "@tbd54566975/dwn-sdk-js" "0.2.10"
    "@web5/agent" "0.2.5"
    "@web5/common" "0.2.2"
    "@web5/crypto" "0.2.2"
    "@web5/dids" "0.2.4"
    "@web5/user-agent" "0.2.5"
    level "8.0.0"
    ms "2.1.3"
    readable-stream "4.4.2"
    readable-web-to-node-stream "3.0.2"
</code></pre>

<h4 id="outline_1__5_2_2">プログラム構造</h4>

[![](images/wp_editor_md_d47f3ab512e4880b2a4eeadcf820eb45.jpg)](images/wp_editor_md_d47f3ab512e4880b2a4eeadcf820eb45.jpg)

上図の通りアプリの中でメインとなるのは[src/modules/memo.ts](https://bitbucket.org/gmogshd-cto-office-ssi/dw-memo-app/src/1.0/src/modules/memo.ts)と[src/modules/web5.ts](https://bitbucket.org/gmogshd-cto-office-ssi/dw-memo-app/src/1.0/src/modules/web5.ts)です。  
以下、補足です。

<ul>
<li>アプリ起動時に生成したWeb5インスタンスをシングルトンとしてアプリケーションスコープで保持し使い回していますが、Web5インターフェイスを使う際に、毎度Web5.connect(options)を呼び出しても(等値ではないが)等価のインスタンスを取得する模様です。
<ul>
<li>そのため、ブラウザを閉じて再度アプリを開始しても、既存のデータにアクセスできます。 ここの処理については、<a class="wp-editor-md-post-content-link" href="https://github.com/TBD54566975/web5-js/blob/main/packages/user-agent/src/user-agent.ts#L134">@web5/user-agent</a>をご参照いただくと理解が深まると思います。</li>
</ul>
</li>
<li>Protocol Definitionは、Web5インスタンス生成時に合わせて作っています。</li>
</ul>

<h4 id="outline_1__5_2_3">Web5インスタンス生成</h4>

以下、Web5インスタンス生成のパラメーターになるOptionの内容です。  
DWN EndpointsにEC2上のRemote Nodeの情報を設定しています。

<pre><code class="language-ts line-numbers">// src/modues/Web5s.ts
const options: Web5ConnectOptions = {
  // LocalからRemoteに同期する間隔(デフォルト: 2分)
  sync: "20s",
  techPreview: {
    // EC2上のDWN Serverのエンドポイントを設定する
    dwnEndpoints: [`${import.meta.env.VITE_REMOTE_DWN_ENDPOINT}`],
  },
};

const { web5, did } = await Web5.connect(options);
</code></pre>

<h4 id="outline_1__5_2_4">Protocol Definition</h4>

[参考資料P.41](https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=41)でも述べたProtocol Definitionです。

<pre><code class="language-ts line-numbers">// src/modules/web5.ts
import type { ProtocolDefinition } from "@tbd54566975/dwn-sdk-js";

const protocolDef: ProtocolDefinition = {
  protocol: Web5s.#protocol,
  // 他者がweb5.protocol.query(..)でこのDefinitionをとることが可能になるか否か
  published: false,
  types: {
    memo: {
      schema: "https://gmogshd-cto-office/schema/memo",
    },
  },
  structure: {
    memo: {
      $actions: [
        { who: "author", of: "memo", can: "write" },
        { who: "recipient", of: "memo", can: "read" },
        { who: "author", of: "memo", can: "update" },
        { who: "author", of: "memo", can: "delete" },
      ],
    },
  },
};
</code></pre>

ポイントを列挙します。

<ul>
<li>以下を参考に作りました。
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://developer.tbd.website/docs/web5/learn/protocols/">開発ドキュメント</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/TBD54566975/dwn-sdk-js/tree/v0.2.18/tests/vectors/protocol-definitions">DWN SDK内のサンプル</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/TBD54566975/dwn-sdk-js/blob/v0.2.18/src/types/protocols-types.ts">DWN SDK内の型定義コード</a></li>
</ul>
</li>
<li>前述した通り、作成、更新、削除できるのは自分だけで、許可された他者が読み取れる、という内容になっています。</li>
<li>protocolプロパティ値のURIについては、<a class="wp-editor-md-post-content-link" href="https://developer.tbd.website/docs/web5/learn/protocols">開発ドキュメント</a>によれば理想的にはこのProtocol DefinitionのJSON Schemaに解決され、バリデートされるべきだが、それはWeb5 JS SDKは対応しないとあります。</li>
<li>typesプロパティ内のschemaのURI値も同様で、理想的にはそのTypeのJSON Schemaを返すべきだが、必須ではないとあります。今回も仮のURIを用意しただけです。</li>
<li>実際のmemo typeは以下をプロパティとして持ちます。
<ul>
<li>title: string</li>
<li>text: string</li>
<li>favorite: boolean</li>
</ul>
</li>
<li>レコードID、作成日、更新日などは、各レコード(メッセージ)のメタデータとしてWeb JS SDKが作るため、typeには含めていません。</li>
</ul>

<h3 id="outline_1__5_3">各機能に対するWeb5インターフェイスの利用するメソッド</h3>

詳細はリンク先のAPI仕様書を、また具体的な利用例として前述の[src/modules/memo.ts](https://bitbucket.org/gmogshd-cto-office-ssi/dw-memo-app/src/1.0/src/modules/memo.ts)をご参照ください。

<ul>
<li>読取: <a class="wp-editor-md-post-content-link" href="https://tbd54566975.github.io/web5-js/classes/_web5_api.DwnApi.html#records">DwnApi.records#query(options)</a></li>
<li>作成: <a class="wp-editor-md-post-content-link" href="https://tbd54566975.github.io/web5-js/classes/_web5_api.DwnApi.html#records">DwApi.records#create(options)</a>
<ul>
<li>このoptions内のrecipientプロパティに相手のDIDを設定することで、Protocol Definitionと合わさって、相手が自分のデータを読み取れる様になります。</li>
</ul>
</li>
<li>更新: <a class="wp-editor-md-post-content-link" href="https://tbd54566975.github.io/web5-js/classes/_web5_api.Record.html#update">Record#update(options)</a></li>
<li>削除: <a class="wp-editor-md-post-content-link" href="https://tbd54566975.github.io/web5-js/classes/_web5_api.DwnApi.html#records">DwnApi.records#delete(options)</a></li>
</ul>

<h2 id="outline_1__6">試行 / デモ</h2>

<h3 id="outline_1__6_1">1. アプリ起動と相手のDID登録</h3>

<div class="wp-video" style="width: 1140px;"></div>

開始ボタン押下でDIDなどを持つWeb5インスタンスを生成しています。  
生成されたDID(did:ion Long-Form)をログからコピーし、それを相手のUIにて登録します。(相手のDIDはLocal Storageに保存しています)

<h3 id="outline_1__6_2">2. Alice(Bob)によるメモの作成と読取</h3>

<div class="wp-video" style="width: 1140px;"></div>

右下のリフレッシュボタン押下で、自分のLocal Nodeと相手のRemote Nodeからデータを取得しています。相手のLocal-Remote間でデータが同期されると、自分のUIにもそれが反映されます。

<h3 id="outline_1__6_3">3. Alice(Bob)によるメモの更新、削除と読取</h3>

<div class="wp-video" style="width: 1140px;"></div>

<h2 id="outline_1__7">別の方式: 相手のRemote Nodeへのメッセージ送信</h2>

今回は自身のRemote Nodeにメッセージを載せ、他者に読み取り権限を与えて、他者にそれをPullしてもらう方式で組み立てました。別の方式として、相手のRemote Nodeに自身からメッセージをPushすることも可能な模様です。詳細は以下の開発ドキュメントをご参照ください。

[Send DWN Records: Send to Recipient’s DWNs](https://developer.tbd.website/docs/web5/decentralized-web-nodes/send-to-dwn#send-to-recipients-dwns)

<h2 id="outline_1__8">今後の深掘り</h2>

今回は簡易的なDWAを作り動かすことを試すという趣旨から、出来上がったものは基本的な内容にとどまっています。以下は今後、より深掘りしていきたい内容です。

<ol>
<li>Web5クラスのインスタンス化における構成周り(<a class="wp-editor-md-post-content-link" href="https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=17">参考資料P.17参照</a>)
<ul>
<li>ユーザーから入力されたパスコードで認証し、それを基にしたLocal NodeのApp Data Vault暗号化 (<a class="wp-editor-md-post-content-link" href="https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=24">参考資料 P.24参照</a>)</li>
<li>AppDataStoreインターフェースのデフォルト実装を継承した、未実装部分(パスフレーズ変更やバックアップ、リストア)に対応するクラスの実装</li>
<li>1つのアプリで複数のWeb5インスタンスの作成と切り替え(プロファイルの作成と切り替えのイメージ)
<ul>
<li>DID、App Data Vaultの構成、Remote NodeのEndpoint構成、Local-Remote間の同期設定、Protocol Definition、App Dataが紐づく。</li>
</ul>
</li>
</ul>
</li>
<li>Protocol周り
<ul>
<li>階層化された複雑なstructureを要するモデルでの試行</li>
<li>Actionの設定にて、Actor(Anyone, Author, Recipient)ではなく<a class="wp-editor-md-post-content-link" href="https://www.youtube.com/watch?v=KE1s8NfomKk">Role</a>に基づくやり方</li>
<li>dwn-sdk-jsの最新バージョン(v0.2.18)で実装されていると考える、Roleに対するActionであるqueryとsubscribeの試行</li>
<li>schemaに対するJSON Schemaバリデーションの実装</li>
</ul>
</li>
<li>Messaging周り
<ul>
<li>Remote Nodeを提供するプラットフォーマーからのデータ秘匿対応 = プライベートなデータを暗号化したメッセージング
<ul>
<li>自分だけが見れるパターン
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=20">参考資料P.20参照</a></li>
</ul>
</li>
<li>送信者と受信者だけが見れるパターン
<ul>
<li>DIDCommのように、自DIDと他DIDの鍵交換でKEKを生成し、それでEphemeralなCEKを暗号化してメッセージに含めて送る。</li>
<li>Remote Nodeを運用するプラットフォーマーからもデータを保護できると考える。</li>
<li>現状では上記処理をアプリ側の責務で対応しなければならないと考える。</li>
</ul>
</li>
</ul>
</li>
</ul>
</li>
<li>その他
<ul>
<li>Web5 JS SDKとReactNativeを使った、もしくは<a class="wp-editor-md-post-content-link" href="https://github.com/TBD54566975/web5-kt">web5-sdk-kotlin</a>を使ったモバイルアプリ作り</li>
<li>同じProtocolを使う異なるアプリ間でのやり取り</li>
<li>今後リリース予定とされるIdentity Walletの試行</li>
<li><a class="wp-editor-md-post-content-link" href="https://did-dht.com/">did:dht</a>について</li>
</ul>
</li>
</ol>

<h2 id="outline_1__9">おわりに</h2>

Web5は現在Technical Preview状態で、直近ではデフォルトのDID Methodをdid:ionからdid:dhtに変える決定が成される(つまりデフォルトはブロックチェーンレスになる)などの動きがあり、今後も注目していきたいと思います。

後編では、TBDのSSI Serviceを導入してTrust Triangle形成の試みを記事にしたいと思います。  
(今の所、下図の形を取れると考えています)。

[![](images/wp_editor_md_3be2061f46a2ac4910e1991edaa4027f.jpg)](images/wp_editor_md_3be2061f46a2ac4910e1991edaa4027f.jpg)

どなたかのお役に立てたならば幸いです。
