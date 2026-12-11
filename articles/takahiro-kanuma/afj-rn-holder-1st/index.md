---
title: 【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(前編)
published: '2022-08-04'
updated: '2024-11-21'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 これまでのHyperledger Indy/Ariesに関する拙著では、Holder
  AgentにCloud Agent専用のA […]
cover: images/eyecatch-dec-id-3-768x432.jpg
thumbnail: images/eyecatch-dec-id-3-375x211.jpg
legacy_images:
  afj-2.png: /wp-content/uploads/2022/07/afj-2.png
  afj-2-1024x970.png: /wp-content/uploads/2022/07/afj-2-1024x970.png
  eyecatch-dec-id-3-768x432.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-768x432.jpg
  eyecatch-dec-id-3-375x211.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

これまでの[Hyperledger Indy/Ariesに関する拙著](https://tech.gmogshd.com/?s=kanuma&cat=3)では、Holder AgentにCloud Agent専用の[ACA-Py](https://github.com/hyperledger/aries-cloudagent-python)(Aries Cloud Agent -Python)を使い疑似的に構築してきました。しかし物理世界で運転免許証や社員証、保険証を自分の財布やバッグの中に持つように、Holder Agentは本来、Edge AgentとしてVC(Verifiable Credential)を含むWalletをモバイルデバイス内に持ちます。

前編、中編、後編からなるこの記事では、Hyperledger Ariesの実装の1種でモバイルアプリを開発可能な[AFJ](https://github.com/hyperledger/aries-framework-javascript)(Aries Framework JavaScript)を基盤に使い、独自のReact Native製Holder Agentを作成する様子をお届けします。またそのHolderをMediator、Issuer、Verifierと繋げて、VC発行や失効、Proof検証といったVCモデルにおけるイベントを一通り実行した流れを記載します。

**今回の前編ではAFJの把握を目的として、まずNode.js環境で擬似的なHolder Agentを作り動かます。後編ではそれをベースにReact Nativeアプリを作り動かします。**

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 前提</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> AFJとACA-Py</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__2_0_1"><span class="outline__number">2.0.1</span> 処理方式における差異</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_0_2"><span class="outline__number">2.0.2</span> 相互運用性</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 動作環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 準備: Issuerに関するLedger上のTransaction</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> Holder Agentの開発</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> プロジェクト構造</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> Dockerコンテナ周りの実装</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> Holder Controllerの実装</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_1"><span class="outline__number">5.3.1</span> 1. Main Function</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_2"><span class="outline__number">5.3.2</span> 2. Agent初期化Function</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_3"><span class="outline__number">5.3.3</span> 3. Event Listener群</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_3_1"><span class="outline__number">5.3.3.1</span> (1) Connection</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_3_2"><span class="outline__number">5.3.3.2</span> (2) Mediation</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_3_3"><span class="outline__number">5.3.3.3</span> (3) VC発行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_3_4"><span class="outline__number">5.3.3.4</span> (4) Proof検証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3_3_5"><span class="outline__number">5.3.3.5</span> (5) VC失効</a></li></ul></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 動作確認</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> 確認事項</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> 結果と課題</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> 行った流れ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_1"><span class="outline__number">6.3.1</span> (1) Holder以外の各種コンテナの起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_2"><span class="outline__number">6.3.2</span> (2) Holderの起動とMediatorとの接続</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_3"><span class="outline__number">6.3.3</span> (3) Issuerとの接続とVC発行</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_4"><span class="outline__number">6.3.4</span> (4) Verifierとの接続とProof検証</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_5"><span class="outline__number">6.3.5</span> (5) VC失効とProof再検証</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">前提</h2>

Hyperledger Indy/Ariesとは何か、またAriesのアーキテクチャなどについては以下の拙著をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]</a> (a)</li>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify-latter/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]</a> (b)</li>
</ul>

また以下の拙著の内容を前提にしています。ご了承ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/dev-env-4-indy-aries-with-docker/" title="DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する">DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する</a>  (c)</li>
<li><a class="wp-editor-md-post-content-link" href="/aca-py-try-mediation-mode/">【Hyperledger Aries】Aries Cloud Agent – PythonにおけるMediation機能を試す</a> (d)</li>
<li><a class="wp-editor-md-post-content-link" href="/try-aca-py-new-modes/">【Hyperledger Aries】Aries Cloud Agent – PythonにおけるMultitenant/Endorse機能を試す</a> (e)</li>
<li><a class="wp-editor-md-post-content-link" href="/aca-py-vc-revocation/">【Hyperledger Indy/Aries】ACA-PyでVerifiable Credentialを失効させる</a> (f)</li>
<li><a class="wp-editor-md-post-content-link" href="/aca-py-connection/">【Hyperledger Aries】ACA-Pyと3つのコネクション生成プロトコル</a> (g)</li>
<li><a class="wp-editor-md-post-content-link" href="/holder-agent-dev-option/">【Hyperledger Aries】モバイルアプリ型Holder Agentの開発における選択肢</a> (h)</li>
</ul>

<h2 id="outline_1__2">AFJとACA-Py</h2>

<h4 id="outline_1__2_0_1">処理方式における差異</h4>

AFJとACA-Pyとの大きな違いは、開発者が実装するControllerの在り方です。

ACA-Pyでは機能をREST API形式で提供し、開発者はそれを呼び出すControllerを別プロセスで作ります。一方AFJでは、一般的なWebフレームワークのそれと同じで、Node.jsの1つのパッケージとして提供され、Controllerは同じプロセスで動作します。

<h4 id="outline_1__2_0_2">相互運用性</h4>

AFJもACA-PyもAries RFC群を実装するソフトウェアですが、お互いに同じRFCを実装していないと通信できません。

以下、両者がサポートするRFCの一覧を記載しているページです。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-javascript#features">AFJ</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python/blob/main/SupportedRFCs.md">ACA-Py</a></li>
</ul>

ここで上記のページから、2022/8/4時点において両者が後述の動作確認で利用する主なRFCを実装しているかどうかを確認します。以下、◯は両者サポート済みということで問題ない意味です。△はドキュメントの解釈によっては上手くいかない可能性が残る部分です。

<table>
<thead>
<tr>
<th align="center">RFC名　</th>
<th align="center">AFJ as Holder</th>
<th align="center">ACA-Py as Issuer, Verifier, Mediator</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0160-connection-protocol/README.md">Connection Protocol 1.0</a></td>
<td align="center">◯</td>
<td align="center">◯</td>
</tr>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/tree/main/features/0023-did-exchange">DID Exchange Protocol 1.0</a></td>
<td align="center">◯</td>
<td align="center">◯</td>
</tr>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/tree/main/features/0434-outofband">Out-Of-Band Protocol 1.1</a></td>
<td align="center">◯</td>
<td align="center">◯</td>
</tr>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0036-issue-credential/README.md">Issue Credential Protocol 1.0</a></td>
<td align="center">◯</td>
<td align="center">◯</td>
</tr>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/tree/main/features/0037-present-proof">Present Proof Protocol 1.0</a></td>
<td align="center">◯</td>
<td align="center">◯</td>
</tr>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/tree/main/features/0211-route-coordination">Mediator Coordination Protocol</a></td>
<td align="center">◯</td>
<td align="center">△</td>
</tr>
<tr>
<td align="center"><a class="wp-editor-md-post-content-link" href="https://hyperledger-indy.readthedocs.io/projects/hipe/en/latest/text/0011-cred-revocation/README.html">Indy: Credential Revocation</a></td>
<td align="center">△</td>
<td align="center">◯</td>
</tr>
</tbody>
</table>

以下、△とした部分について述べます。

MediationについてACA-Pyでは以下の注釈が付いています。

<blockquote><p>
  Only pre-AIP 2.0 version. Must be updated to use did:key for full AIP 2.0 support.
</p></blockquote>

[did:key](https://w3c-ccg.github.io/did-method-key/)はPairwise DIDの1種で、method specific identifierから公開鍵の種別と値をresolveできるDIDメソッドです。DIDのupdateとdeactivateはサポートされておらず、長期使用は非推奨で、Ariesでは後に置き換えられるConnection確立のためのrecipientKeyや、Mediation確立のためのroutingKeyなど、一時的な用途に使われています。

拙著(d)にて、routingKeyがdid:keyになっている形でMediationが機能することを確認済みであるため、問題ないと考えます。実際、動作させてみて機能することを確認済みです。（後述します。）

RevocationについてAFJでは以下の機能が実装中である記述がありますが、これはVerifierとしては使えないということだと考えます。実際、Holderとして動作させた時にVC失効の一連の流れが機能することを確認済みです。（後述します。）

<blockquote><p>
  Receiving and Verifying revocable Indy Credentials.
</p></blockquote>

以下、その他備考です。

<ul>
<li>Issue Credential ProtocolおよびPresent Proof Protocolの最新バージョンは2.0ですが、当記事では今までの記事の通り1.0を使います。(今後このバージョン間の特徴的な差を記事にできたらと思っています。）</li>
<li>Aries Framework GoやAries Framework .NETを含めてフレームワーク間でどれだけ相互運用性が担保されているかのテスト結果が<a class="wp-editor-md-post-content-link" href="https://aries-interop.info/">公開</a>されています。AFJとACA-Py間では相互運用性テストを78%パスしていると見て取れます。</li>
</ul>

<h2 id="outline_1__3">動作環境</h2>

ローカルのPC環境にて下図の通り環境を構築します。ポイントを列挙します。

<ul>
<li>各要素、すなわち4つのIndy Node、Issuer、Holder、Mediator、Verifier、そしてTail Serverは全てDockerコンテナです。</li>
<li>DIDComm通信のトランスポートプロトコルについて、MediatorからHolder方向での通信のみWebSocketを使います。他はHTTPです。</li>
<li>IssuerとVerifierについて、Controller/Webhookは設けず筆者がSwagger UIからAdmin APIを叩く形でやりとりを進めます。</li>
<li>HolderのWalletのソフトウェアは、AFJが内包しているSQLiteです。</li>
<li>各OSSのバージョンは以下の通りです。
<ul>
<li>AFJ
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/core">@aries-framework/core</a>: 0.3.3</li>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/node">@aries-framework/node</a>: 0.3.3</li>
</ul>
</li>
<li>ACA-Py: 0.7.3</li>
<li>von-network: 1.7.2</li>
<li>indy-tail-server: 1.0.0</li>
</ul>
</li>
</ul>

[![](images/afj-2-1024x970.png)](images/afj-2.png)

<h2 id="outline_1__4">準備: Issuerに関するLedger上のTransaction</h2>

以下のIssuerに関するTransactionについては、あらかじめLedgerに作成しておきます。

<ul>
<li>NYM – Public DID(<a class="wp-editor-md-post-content-link" href="https://sovrin-foundation.github.io/sovrin/spec/did-method-spec-template.html">did:sovメソッド</a>)とそれに紐づく公開鍵を持つ。DID Documentに対し、それを構成する情報の一部を持つ。</li>
<li>ATTRIB – Attribute。Public DIDを所有するAgentのEndpointを持つ。DID Documentに対し、それを構成する情報の一部を持つ。</li>
<li>SCHEMA – VCのClaim定義を持つ。</li>
<li>CRED_DEF – Credential Defiintion。Schemaの各Claimに対する公開鍵などを持つ。</li>
<li>REVOC_REG_DEF – Revocation Registry Definition。 Credential Definitionに紐づきVCの失効管理を行うレジストリを定義する。</li>
</ul>

作成方法などの詳細は前述の拙著(b)、(c)、(e)をご参照ください。

<h2 id="outline_1__5">Holder Agentの開発</h2>

メインパートです。

<h3 id="outline_1__5_1">プロジェクト構造</h3>

シンプルにnpmもしくはyarnで作ったNode.jsプロジェクトのルートディレクトリに、Controllerとして実装したindex.tsを配置しました。

以下、package.jsonです。

<pre><code class="language-json line-numbers">{
  "name": "afj-client",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "start": "tsc &amp;&amp; node dist/index.js",
    "lint": "eslint ."
  },
  "author": "Takahiro Kanuma",
  "license": "ISC",
  "dependencies": {
    "@aries-framework/core": "^0.3.3",
    "@aries-framework/node": "^0.3.3",
    "log4js": "^6.9.1"
  },
  "devDependencies": {
    "@tsconfig/node18": "^1.0.1",
    "@typescript-eslint/eslint-plugin": "^5.32.0",
    "@typescript-eslint/parser": "^5.32.0",
    "eslint": "^8.21.0",
    "eslint-config-prettier": "^8.5.0",
    "typescript": "^4.7.4"
  }
}

</code></pre>

<h3 id="outline_1__5_2">Dockerコンテナ周りの実装</h3>

Holder Agentはコンテナとして起動させます。ACA-Pyやvon-network、Tail Serverもコンテナであり、そうした方がやり易いからです。プロジェクトのルートディレクトリにDockerfileとdocker-compose.ymlを作ります。

以下、Dockerfileです。AFJが依存するindy-sdk、またindy-sdkが依存する各種ソフトウェアをインストールしています。この実装については、[AFJの開発ガイドにおけるLinux環境へのインストレーションページ](https://aries.js.org/guides/getting-started/installation/nodejs/linux)を参考にしました。

<pre><code class="language-docker line-numbers">FROM ubuntu:20.04

ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update -y &amp;&amp; apt-get install -y \
    software-properties-common \
    apt-transport-https \
    curl \
    # Only needed to build indy-sdk
    build-essential \
    git \
    libzmq3-dev libsodium-dev pkg-config libssl-dev

# libindy
RUN apt-key adv --keyserver keyserver.ubuntu.com --recv-keys CE7709D068DB5E88
RUN add-apt-repository "deb https://repo.sovrin.org/sdk/deb bionic stable"

# nodejs 16x LTS Debian
RUN curl -fsSL https://deb.nodesource.com/setup_16.x | bash -

# yarn
RUN curl -sS https://dl.yarnpkg.com/debian/pubkey.gpg | apt-key add - &amp;&amp; \
    echo "deb https://dl.yarnpkg.com/debian/ stable main" | tee /etc/apt/sources.list.d/yarn.list

# install depdencies
RUN apt-get update -y &amp;&amp; apt-get install -y --allow-unauthenticated \
    libindy \
    nodejs

# Install yarn seperately due to `no-install-recommends` to skip nodejs install 
RUN apt-get install -y --no-install-recommends yarn

# postgres plugin setup
# install rust and set up rustup
RUN curl https://sh.rustup.rs -sSf | bash -s -- -y
ENV PATH="/root/.cargo/bin:${PATH}"

# cargo build failing on latest release of rust due to socket2 dependency in the plugin https://users.rust-lang.org/t/build-broken-with-parse-quote-spanned-is-ambiguous/80280/2 so pointing rust version to 1.63.0
RUN rustup default 1.63.0

# clone indy-sdk and build postgres plugin
RUN git clone https://github.com/hyperledger/indy-sdk.git
WORKDIR indy-sdk/libindy
RUN cargo build --release &amp;&amp; mv target/release/libindy.so /usr/lib/libindy.so

# setup a user
RUN useradd --create-home holder
WORKDIR /home/holder

# install AFJ
COPY package.json yarn.lock tsconfig.json ./

RUN chown -R holder ./
USER holder

RUN yarn install &amp;&amp; yarn cache clean

# invoke an agent.
COPY index.ts .
ENTRYPOINT ["npm", "start"]
</code></pre>

以下、上記Dockerfileを参照するdocker-compose.ymlです。他Agent、Indy Ledger、Tail Serverと通信可能になるようネットワークの設定をしています。（既に作成済みのネットワークに含めるようにしています。）

<pre><code class="language-yaml line-numbers">version: "1.0"
services:
  holder:
    build:
      context: ./
      dockerfile: ./Dockerfile
    ports:
      - 8090:8090
    networks:
      agent_nw:
        ipv4_address: 172.19.0.9
      von_von:
networks:
  von_von:
    external: true
  agent_agent:
    external: true
</code></pre>

<h3 id="outline_1__5_3">Holder Controllerの実装</h3>

全てindex.ts内のコードですが、見やすくするため分けて記載します。以下の順で記載します。

<ol>
<li>メインとなるFunction（Main Functionとする）</li>
<li>Main Functionから切り出した、Agentの初期化のためのFunction</li>
<li>Main Functionから切り出した、各イベント(Connection、Mediation、VC発行、VC失効、Proof提示検証)におけるEvent Listener群</li>
</ol>

<h4 id="outline_1__5_3_1">1. Main Function</h4>

<pre><code class="language-ts line-numbers">import fetch from "node-fetch";
import { agentDependencies, HttpInboundTransport } from "@aries-framework/node";
import {
  Agent,
  WsOutboundTransport,
  HttpOutboundTransport,
  ConnectionEventTypes,
  RoutingEventTypes,
  MediationState,
  DidExchangeState,
  CredentialEventTypes,
  CredentialState,
  ProofEventTypes,
  ProofState,
  AriesFrameworkError,
  ConsoleLogger,
  LogLevel,
  type InitConfig,
  type ConnectionStateChangedEvent,
  type CredentialStateChangedEvent,
  type ProofStateChangedEvent,
  type AcceptProofPresentationOptions,
  type MediationStateChangedEvent,
} from "@aries-framework/core";
import * as log4js from "log4js";
import { LedgerModuleConfig } from "@aries-framework/core/build/modules/ledger/LedgerModuleConfig";

const logger = log4js.getLogger("controller");
logger.level = log4js.levels.INFO;

// omit.... 下記のNo2,3のコードがここに入ります。

(async () =&gt; {
  try {
    logger.info("initializing a holder agent...");
    const holder = await initializeHolder();

    // did:sov:Vtw2qgmuMVy3rk2ipw7VxtはLedgerに登録済みのIssuerのPublic DID
    logger.info("Ledgerへのアクセス疎通確認");
    console.log(
      `issuer's public did document: ${JSON.stringify(
        await holder.dids.resolve("did:sov:Vtw2qgmuMVy3rk2ipw7Vxt")
      )}`
    );

    // Event Listener群の登録
    logger.info("registering event listeners...");
    registerConnectionListener(holder);
    registerMediationListener(holder);
    registerVCIssuingListener(holder);
    registerProofPresentListener(holder);
    registerRevocNotificationListener(holder);

    // 対Mediator
    // [Aries RFC 0160: Connection Protocol]でのコネクション生成
    // Mediatorで複数Connectionを生成可能なInvitation(multi_use=true設定)を作り、Holderでreceiveする。
    const mediator = await holder.mediationRecipient.findDefaultMediator();
    if (mediator === null) {
      logger.info("crate connections with mediator.");
      holder.oob.receiveInvitationFromUrl(
        "http://172.19.0.4:8040?c_i=eyJAdHlwZSI6ICJkaWQ6c292OkJ6Q2JzTlloTXJqSGlxWkRUVUFTSGc7c3BlYy9jb25uZWN0aW9ucy8xLjAvaW52aXRhdGlvbiIsICJAaWQiOiAiZTdiYjZmOGItMjEzNi00MjAzLTljYTgtZGYxZTJlZjQyNjNmIiwgInNlcnZpY2VFbmRwb2ludCI6ICJodHRwOi8vMTcyLjE5LjAuNDo4MDQwIiwgImxhYmVsIjogIm1lZGlhdG9yIiwgInJlY2lwaWVudEtleXMiOiBbIkcxcHh4NlZVMW9nVk5RUWtxQjhiMkdYTHVtb0x3MVhGZFBWNmFoUjRMdDUyIl19"
      );
    } else {
      logger.info(
        `a mediator has already been setup: ${JSON.stringify(mediator)}`
      );
    }

  } catch (e) {
    logger.error(e);
  }
})();
</code></pre>

<h4 id="outline_1__5_3_2">2. Agent初期化Function</h4>

<pre><code class="language-ts line-numbers">const getGenesisTransaction = async (url: string): Promise&lt;string&gt; =&gt; {
  const response = await fetch(url);
  return await response.text();
};

const initializeHolder = async (): Promise&lt;Agent&gt; =&gt; {
  const genesisTransactionsOfVon = await getGenesisTransaction(
    "http://172.20.0.1:9000/genesis"
  );
  logger.info(genesisTransactionsOfVon);

  const config: InitConfig = {
    label: "nodejs-holder-agent",
    walletConfig: {
      id: "nodejs-holder-wallet",
      key: "testkey0000000000000000000000000",
    },
    // ここは意味がない。常駐化させる目的のため。
    endpoints: ["http://172.19.0.9:8090"],
    autoAcceptConnections: true,
    useLegacyDidSovPrefix: true,
    logger: new ConsoleLogger(LogLevel.info),
  };

  const agentOption = {
    config: config,
    dependencies: agentDependencies,
  };

  const holder = new Agent(agentOption);
  // Mediatorからのメッセージ受信のため。
  holder.registerOutboundTransport(new WsOutboundTransport());
  // Issuer, Verifierへのメッセージ送信のため。またMediatorとのWS接続の前のConnection生成のため。
  holder.registerOutboundTransport(new HttpOutboundTransport());
  // ここは意味がない。常駐化させる目的のため。
  holder.registerInboundTransport(new HttpInboundTransport({ port: 8090 }));

  holder.ledger.config = new LedgerModuleConfig({
    connectToIndyLedgersOnStartup: true,
    indyLedgers: [
      {
        id: "local-von-network",
        indyNamespace: "local",
        isProduction: false,
        genesisTransactions: genesisTransactionsOfVon,
      },
    ],
  });

  await holder.initialize();

  return holder;
};
</code></pre>

<h4 id="outline_1__5_3_3">3. Event Listener群</h4>

<h5 id="outline_1__5_3_3_1">(1) Connection</h5>

<pre><code class="language-ts line-numbers">const registerConnectionListener = (holder: Agent): void =&gt; {
  holder.events.on&lt;ConnectionStateChangedEvent&gt;(
    ConnectionEventTypes.ConnectionStateChanged,
    async ({ payload }) =&gt; {
      const connectionRecord = payload.connectionRecord;
      logger.info(connectionRecord);
      if (connectionRecord.state === DidExchangeState.Completed) {
        logger.info(`Making a connection has been completed.`);
        logger.info(`Their Label : ${connectionRecord.theirLabel}`);
        logger.info(
          `Connection ID: ${connectionRecord.id}, My DID: ${connectionRecord.did}, Their DID: ${connectionRecord.theirDid}`
        );

        if (connectionRecord.theirLabel === "mediator") {
          // 相手AgentがMediatorであった場合

          // MediatorにMediationしてもらう依頼と許可取得
          // 許可がGrantされるとMediationのEvent Listenerが起動する。
          const mediationRecordOnRequesting =
            await holder.mediationRecipient.requestAndAwaitGrant(
              connectionRecord
            );

          // Default Meditorとして設定
          const mediationRecordOnSettingAsDefault =
            await holder.mediationRecipient.setDefaultMediator(
              mediationRecordOnRequesting
            );
          logger.info(mediationRecordOnSettingAsDefault);

          // WebSocketでの接続の確立
          await holder.mediationRecipient.initialize();

          // Mediatorを介したIssuerとの接続のためのInvitatition生成
          // [Aries RFC 0160: Connection Protocol]でのコネクション生成
          // ログに出したInvitationをコピペでIssuer(ACA-Py)にreceiveさせる。
          logger.info("Invitation for an issuer.");
          logger.info(
            JSON.stringify(
              (await holder.oob.createLegacyInvitation()).invitation.toJSON()
            )
          );

          logger.info("Invitation for a verifier.");
          logger.info(
            JSON.stringify(
              (await holder.oob.createLegacyInvitation()).invitation.toJSON()
            )
          );

          // Mediatorを介したIssuerとの接続のためのInvitatition生成
          // [Aries RFC 0434: Out-of-Band Protocol 1.1 / Aries RFC 0023: DID Exchange 1.0]でのコネクション生成
          // ログに出したInvitationをコピペでIssuer(ACA-Py)にreceiveさせる。

          // **ACA-PyがAIP2.0でのdid:peerに対応していないため(現在実装中）、コネクションを張れない。**
          // logger.info(
          //   JSON.stringify(
          //     (await holder.oob.createInvitation()).outOfBandInvitation.toJSON()
          //   )
          // );
        }
      }
    }
  );
};
</code></pre>

<h5 id="outline_1__5_3_3_2">(2) Mediation</h5>

<pre><code class="language-ts line-numbers">const registerMediationListener = (holder: Agent): void =&gt; {
  holder.events.on&lt;MediationStateChangedEvent&gt;(
    RoutingEventTypes.MediationStateChanged,
    async ({ payload }) =&gt; {
      const mediationRecord = payload.mediationRecord;
      if (mediationRecord.state === MediationState.Granted) {
        logger.info("Permission for mediation has been granted.");
      }
    }
  );
};
</code></pre>

<h5 id="outline_1__5_3_3_3">(3) VC発行</h5>

<pre><code class="language-ts line-numbers">const registerVCIssuingListener = (holder: Agent): void =&gt; {
  holder.events.on&lt;CredentialStateChangedEvent&gt;(
    CredentialEventTypes.CredentialStateChanged,
    async ({ payload }) =&gt; {
      const credentialRecord = payload.credentialRecord;
      // VC発行のプロトコルにおける状態ごとの対応
      switch (credentialRecord.state) {
        case CredentialState.OfferReceived: {
          // 発行オファーを受理した際に動く。
          logger.info(`Received a credential offer.`);
          logger.info(
            `Credential Exchange ID: ${credentialRecord.id}, Connection ID: ${credentialRecord.connectionId}`
          );
          await holder.credentials.acceptOffer({
            credentialRecordId: credentialRecord.id,
          });
          break;
        }
        case CredentialState.RequestSent: {
          // 発行オファーを受理後、発行要求を投げた後に動く。
          logger.info(`Sent a credential request.`);
          break;
        }
        case CredentialState.CredentialReceived: {
          // IssuerがCredentialを発行したときに動く。
          logger.info(`Storing a credential...`);
          await holder.credentials.acceptCredential({
            credentialRecordId: credentialRecord.id,
          });
          break;
        }
        case CredentialState.Done: {
          // Credentialを受理した後に動く。
          logger.info(`a credential has been accepted.`);
          const storedCredentialRecord = await holder.credentials.findById(
            credentialRecord.id
          );
          logger.info(
            `stored credential: ${JSON.stringify(storedCredentialRecord)}`
          );
          break;
        }
      }
    }
  );
};
</code></pre>

<h5 id="outline_1__5_3_3_4">(4) Proof検証</h5>

<pre><code class="language-ts line-numbers">const registerProofPresentListener = (holder: Agent): void =&gt; {
  holder.events.on&lt;ProofStateChangedEvent&gt;(
    ProofEventTypes.ProofStateChanged,
    async ({ payload }) =&gt; {
      const proofRecord = payload.proofRecord;
      switch (proofRecord.state) {
        case ProofState.RequestReceived: {
          logger.info(
            `Received a proof request: ${JSON.stringify(proofRecord)}`
          );

          const presentationId = proofRecord.id;
          let requestedCreds = undefined;
          try {
            // Proofの各Attributeに当てはめるClaimを1つに絞る。その工程を自動でやってもらう。
            // 自動選択のロジックはメソッド先を参照。
            // 手動でRetrievedCredentialsからRequstedCredentialsを作ることももちろんできる。
            // 今回の場合は発行済みVCが1つのため絞られるということはない。
            const autoSelectOption = {
              proofRecordId: presentationId,
              config: {
                filterByPresentationPreview: false,
                filterByNonRevocationRequirements: false,
              },
            };

            requestedCreds =
              await holder.proofs.autoSelectCredentialsForProofRequest(
                autoSelectOption
              );
            logger.info(
              `Requested Credential: ${JSON.stringify(requestedCreds, null, 2)}`
            );
          } catch (e) {
            // TSだと例外処理までインターフェイスに含められないため、実質的に
            // IndyProofFormatService#autoSelectCredentialForProofRequestの処理内容を確認した上での前提にしている。
            // つまり上記メソッドで例外が発生するのはこのパターンのみ。今後のAFJのアップデートに際しては注意が必要。
            // 上記メソッドの処理をここで繰り返す手もあるが、こちらの方が良いと判断した。
            if (e instanceof AriesFrameworkError) {
              logger.info(
                `not having all claims which matches the proof request: ${presentationId}`
              );
              await holder.proofs.sendProblemReport(
                presentationId,
                "request declined."
              );
            } else {
              throw e;
            }
            break;
          }

          if (requestedCreds !== undefined) {
            // Proofの提示
            const acceptProofOption: AcceptProofPresentationOptions = {
              proofRecordId: presentationId,
              proofFormats: requestedCreds.proofFormats,
            };
            await holder.proofs.acceptRequest(acceptProofOption);
          }
          break;
        }
        case ProofState.PresentationSent: {
          // VerifierにProofを提示した後に動く。
          logger.info(`a proof was presented.`);
          break;
        }
        case ProofState.Done: {
          // VerifierがProofを検証してackを送信する。それを受信した際に動く。
          logger.info(
            `Proof presentation is done: ${JSON.stringify(proofRecord)}`
          );
          break;
        }
      }
    }
  );
};
</code></pre>

<h5 id="outline_1__5_3_3_5">(5) VC失効</h5>

<pre><code class="language-ts line-numbers">const registerRevocNotificationListener = (holder: Agent): void =&gt; {
  holder.events.on(
    CredentialEventTypes.RevocationNotificationReceived,
    async ({ payload }) =&gt; {
      logger.info(
        `Handling a revocation notification event.: ${JSON.stringify(payload)}`
      );
    }
  );
};
</code></pre>

細かいことはコード上にコメントで記述しました。  
ここからは、上記のコードを紐付けながら、VCモデルにおけるイベントを一通り行った流れを記載します。

<h2 id="outline_1__6">動作確認</h2>

<h3 id="outline_1__6_1">確認事項</h3>

大まかには、以下の2点を確認しました。

<ol>
<li>未失効のVCから成るProofの有効性の検証に成功すること（有効なProofであることの確認）</li>
<li>失効済みのVCから成るProofの有効性の検証に失敗すること（無効なProofであることの確認）</li>
</ol>

<h3 id="outline_1__6_2">結果と課題</h3>

上記の事項については上手くいくことを確認できました。ただ、細かい点で1つ課題が残りました。

現象として、MediatorからHolderへの通信はWebSocketにしたかったのですが、ここがHTTPになってしまいました。上記のConnectionに関するEvent ListenerのL32の処理において、確かにWebSocketでの通信を確立したという旨をHolderのログから確認したのですが、実際のMediatorのログではHTTPでメッセージをフォワードしていました。

原因として影響がありそうなのは、（その部分のACA-Pyのコードを深掘りできていませんが、）Holderの初期化部分でNode.jsプロセスを常駐化させるために、本来は不要なHTTPのEndpointを設け、それを利用してWebSocketの前にHTTPによるコネクションを確立したことです。それによりMediator側でWebSocketよりHTTPの通信の方が優先された可能性があると考えます。

React Nativeアプリにする際にはこの設定は不要になるため、課題は一旦後編に持ち越すことにします。

<h3 id="outline_1__6_3">行った流れ</h3>

コロンの左部分は右部分の処理のトリガーとなる主体を表しています。

<h4 id="outline_1__6_3_1">(1) Holder以外の各種コンテナの起動</h4>

<ol>
<li>筆者： von-networkを起動する。</li>
<li>筆者： Tail Serverを起動する。</li>
<li>筆者： ACA-Py(Issuer, Verifier, Mediator)を起動する。</li>
</ol>

詳細は前述の拙著(c)、(d)、(f)をご参照ください。

Mediator ACA-Pyについて補足すると、環境図のようにHolderとはWebSocketで通信させたく、ACA-PyのTransportに対する起動パラメーターの設定を以下のようにしています。

<pre><code class="language-bash line-numbers">--inbound-transport http '0.0.0.0' &lt;port&gt; \
--inbound-transport ws '0.0.0.0' &lt;port&gt; \
--endpoint http://&lt;ip&gt;:&lt;port&gt; ws://&lt;ip&gt;:&lt;port&gt; \
--outbound-transport http \
--outbound-transport ws \
</code></pre>

Issuer ACA-Pyについて補足すると、IssuerからVCを失効させた際にHolderにその旨のメッセージを通知させたいため、以下の起動パラメータを追加しています。

<pre><code class="language-bash line-numbers">--notify-revocation
</code></pre>

<h4 id="outline_1__6_3_2">(2) Holderの起動とMediatorとの接続</h4>

<ol>
<li>筆者: Holderを起動する。</li>
<li>Main Function: 初期化処理とEvent Listener群の登録処理後、Mediatorに対するInvitationを作成しロギングする。（このInvitationでは、Holder、Mediator双方ともEndpointはWebSocketではなくHTTPのモノを使う。）</li>
<li>筆者: ロギングされたInvitationをコピーして、MediatorのAdmin APIをコールする形でそれをMediatorに受容させる。HolderとMediator間でコネクションが確立される。</li>
<li>Event Listener(Connection) L20: Mediatorに自身のmediationを行ってくれるよう依頼し許可をもらう。（Mediatorは起動パラメータの設定のより依頼を自動許可する。）Event Listener(Mediation)が起動する。</li>
<li>Event Listener(Connection) L32: Mediatorとの間でmediationを開始する。つまりはIssuer/VerifierからのメッセージをフォワードするためのWebSocket通信を確立する。（ただし前述の課題の通り、実際のフォワーディングはHTTPで行われる。）</li>
<li>Event Listener(Connection) L40, L47: IssuerとVerifierとの接続のためのInvitationをロギングする。（このInvitationのHolderのEndpointはMediatorのそれが指定されており、以降、IssuerおよびVerifierからHolderへの通信はMediatorを経由する。）</li>
</ol>

Mediationの詳細については、 拙著(d)をご参照ください

<h4 id="outline_1__6_3_3">(3) Issuerとの接続とVC発行</h4>

<ol>
<li>筆者: ロギングされたInvitationをコピーして、IssuerのAdmin APIをコールする形でそれをIssuerに受容させる。HolderとIssuer間でコネクションが確立される。</li>
<li>筆者: IssuerのAdmin APIを叩き、HolderにVC発行オファーを送信する。（Schemaを含めてオファーの内容は拙著(f)のモノと同様です。）</li>
<li>Event Listener(VC発行) L14: オファーを受理して、VC発行リクエストをIssuerに送信する。</li>
<li>筆者: IssuerのAdmin APIを叩き、HolderにVCを発行する。</li>
<li>Event Listener(VC発行) L27: 発行されたVCを受理する。</li>
</ol>

Issuer(ACA-Py)のAdmin API操作の詳細は、拙著(f)をご参照ください。

<h4 id="outline_1__6_3_4">(4) Verifierとの接続とProof検証</h4>

<ol>
<li>筆者: ロギングされたInvitationをコピーして、VerifierのAdmin APIをコールする形でそれをVerifierに受容させる。HolderとVerifier間でコネクションが確立される。</li>
<li>筆者:  VerifierのAdmin APIを叩き、HolderにProofリクエストを送信する。（Proofリクエストの内容は拙著(f)のモノと同じです。non_revokedはVC発行後の時間にしています。）</li>
<li>Event Listener(Proof検証) L7~43: リクエストの条件に合致するVC群を抜き出し1つに絞り、VerifierにProofを提示する。</li>
<li>筆者: VerifierのAdmin APIを叩き、提示されたProofを検証する。（Proofが有効である結果を確認する。）</li>
<li>Event Listener(Proof検証) L49~55: 検証した旨のACKを受け取る。</li>
</ol>

Verifier(ACA-Py)のAdmin API操作の詳細は、拙著(f)をご参照ください。

<h4 id="outline_1__6_3_5">(5) VC失効とProof再検証</h4>

<ol>
<li>筆者: IssuerのAdmin APIを叩き、発行済みのVCを失効させる。Issuerは失効したことのメッセージをHolderに送信する。</li>
<li>Event Listener(VC失効): Issuerから特定のVCが失効したというメッセージを受信する。</li>
<li>筆者: von-network上で失効によりRevocation Registry Entryの新たなTransactionが生成されていることを確認する。</li>
<li>Proof再検証の流れは上記(4)と同様。ただ今回は失効したことによりProofが無効である検証結果が出る。</li>
</ol>

Issuer(ACA-Py)のAdmin API操作の詳細は、拙著(f)をご参照ください。

行った流れとその結果は以上です。

<h2 id="outline_1__7">おわりに</h2>

前編となる当記事では、（前述した課題が残ったものの）Node.js環境でAFJを利用して疑似的なHolder Agentを作り、VCモデルを一通り回すことができました。後編に向けたAFJの把握という目的を達成できたと思います。

Walletのマスターキー周りの話をする中編を挟み、後編では同じようにAFJを利用しながら、今度はReact NativeアプリとしてHolder Agentを作り動かす様子をお届けしたいと思います。

どなたかのお役に立てたならば幸いです。

中編は[こちら](/afj-rn-holder-2nd/)、後編は[こちら](/afj-rn-holder-final/)です。
