---
title: DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する
published: '2021-12-28'
updated: '2024-06-27'
categories:
- decentralized-identity
summary: こんにちは。 GMOグローバルサイン・ホールディングスCTO室で分散型IDのR&Dをしている神沼(@t_kanuma)です。 この記事では、1年前にポストした以下の記事のAWS環境に近いものをローカルPCに構築します。
  以下の記事では述べなか […]
cover: images/eyecatch-indy-aries-docker-768x397.png
thumbnail: images/eyecatch-indy-aries-docker-375x194.png
legacy_images:
  indy-aries-docker-0.png: /wp-content/uploads/2021/12/indy-aries-docker-0.png
  indy-aries-docker-0-1024x899.png: /wp-content/uploads/2021/12/indy-aries-docker-0-1024x899.png
  indy-aries-docker-1.png: /wp-content/uploads/2021/12/indy-aries-docker-1.png
  indy-aries-docker-1-1024x430.png: /wp-content/uploads/2021/12/indy-aries-docker-1-1024x430.png
  indy-aries-docker-1.5.png: /wp-content/uploads/2021/12/indy-aries-docker-1.5.png
  indy-aries-docker-1.5-1024x505.png: /wp-content/uploads/2021/12/indy-aries-docker-1.5-1024x505.png
  indy-aries-docker-2.png: /wp-content/uploads/2021/12/indy-aries-docker-2.png
  indy-aries-docker-2-1024x506.png: /wp-content/uploads/2021/12/indy-aries-docker-2-1024x506.png
  indy-aries-docker-3.png: /wp-content/uploads/2021/12/indy-aries-docker-3.png
  indy-aries-docker-3-1024x237.png: /wp-content/uploads/2021/12/indy-aries-docker-3-1024x237.png
  indy-aries-docker-4.png: /wp-content/uploads/2021/12/indy-aries-docker-4.png
  indy-aries-docker-4-1024x491.png: /wp-content/uploads/2021/12/indy-aries-docker-4-1024x491.png
  indy-aries-docker-5.png: /wp-content/uploads/2021/12/indy-aries-docker-5.png
  indy-aries-docker-5-1024x267.png: /wp-content/uploads/2021/12/indy-aries-docker-5-1024x267.png
  indy-aries-docker-6.png: /wp-content/uploads/2021/12/indy-aries-docker-6.png
  eyecatch-indy-aries-docker-768x397.png: /wp-content/uploads/2021/12/eyecatch-indy-aries-docker-768x397.png
  eyecatch-indy-aries-docker-375x194.png: /wp-content/uploads/2021/12/eyecatch-indy-aries-docker-375x194.png
---

こんにちは。 GMOグローバルサイン・ホールディングスCTO室で分散型IDのR&Dをしている神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。 この記事では、1年前にポストした以下の記事のAWS環境に近いものをローカルPCに構築します。 以下の記事では述べなかった開発環境の構築方法を詳細に述べます。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify-latter/">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]</a></li>
</ul>

IndyとAriesとは何か、またその関係やAriesのアーキテクチャなどについては上記の記事に加えてこちらも合わせてご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify/">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]</a></li>
</ul>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 環境概要図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 1. Docker Desktopのインストール</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 2. Indy Ledger(Blockchain)の構築</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> GitHubリポジトリのClone</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> Docker Imageのビルド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> Ledgerの起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> 備考: その他サブコマンド</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 3. IssuerのPublic DIDの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 4. Issuer Agentの構築</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> GitHubリポジトリのClone</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> 備考: ACA-Py側で用意している起動手順</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> 備考: provisionとstart</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_4"><span class="outline__number">5.4</span> docker-compose.ymlと.envファイルの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_5"><span class="outline__number">5.5</span> ACA-PyとPostgres、両コンテナの起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_6"><span class="outline__number">5.6</span> Swagger UI確認 / DB確認</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 5. ここから…</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> WebhookとなるEvent Handlerの開発</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> Issuerの残りのDID DocのLedgerへの登録</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> やりとりするHolder Agentの構築</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4"><span class="outline__number">6.4</span> ここまでくれば…</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 6. 終わりに</a></li></ul>
</div>

<h2 id="outline_1__1">環境概要図</h2>

[![](images/indy-aries-docker-0-1024x899.png)](images/indy-aries-docker-0.png)  
各要素はそれぞれコンテナを表します。

<h2 id="outline_1__2">1. Docker Desktopのインストール</h2>

[Docker Desktop](https://www.docker.com/products/docker-desktop)をインストールします。

<h2 id="outline_1__3">2. Indy Ledger(Blockchain)の構築</h2>

Hyperledger Indyノード4つで構成される開発用Ledgerを構築します。SSIをリードするカナダの自治体、ブリティッシュコロンビア州がGitHubで公開している[von-networkリポジトリ](https://github.com/bcgov/von-network)を利用します。

<h3 id="outline_1__3_1">GitHubリポジトリのClone</h3>

まずは(2021/12/23時点での)最新リリースをクローンします。

<pre><code class="language-bash line-numbers">git clone https://github.com/bcgov/von-network -b v1.7.2 --depth 1 
cd von-network
</code></pre>

von-networkディレクトリ直下に[manage](https://github.com/bcgov/von-network/blob/v1.7.2/manage)というDocker Imageをビルドしたり、そのイメージからコンテナを起動するシェルスクリプトが用意されています。

<h3 id="outline_1__3_2">Docker Imageのビルド</h3>

以下のコマンドでイメージをビルドします。

<pre><code class="language-bash line-numbers">./manage build
</code></pre>

スクリプトを覗くと、同ディレクトリの[Dockerfile](https://github.com/bcgov/von-network/blob/v1.7.2/Dockerfile)でビルドしていることが分かります。  
このDockerfileはベースイメージに[bcgovimages/von-image:node-1.12-4](https://hub.docker.com/layers/bcgovimages/von-image/node-1.12-4/images/sha256-c59cfc4611eead15c7298f8873206b0b156d0beed23db68b9f39cc831cb59a75?context=explore)を使用しています。

ビルドが完了したら、CLIまたはDocker DesktopのUIからvon-network-baseというイメージが出来ていることが確認できます。

<h3 id="outline_1__3_3">Ledgerの起動</h3>

次に以下のコマンドで5つのコンテナを起動します。

<pre><code class="language-bash line-numbers">./manage start --wait
</code></pre>

お手元のdocker-composeのバージョンと設定によっては、ここでエラーになってしまいコンテナが起動しないかもしれません。

<pre><code class="language-bash line-numbers">docker-compose version
</code></pre>

でバージョンがv2.0.0以上になっているとmanageスクリプト（↓に抜粋）はdocker-composeコマンド(L27)ではなく、最新のdocker composeコマンドを実行します(L32)。それはv2.0.0以上ではdocker-composeはdocker composeとして実行されますが、L27の通りではパラメータの指定の仕方でエラーのなるからです。しかしそのエラーを回避するためのL32のパラメータの指定が間違っているようで、これがコンテナを起動できない原因のようです。(スクリプトのバグ？)

<pre><code class="language-bash line-numbers"> 27 dockerCompose="docker-compose --log-level ERROR"
 28 dockerComposeVersion=$(docker-compose version --short | sed 's~v~~;s~-.*~~')
 29 dockerComposeVersion=${dockerComposeVersion%.*}
 30 if [[ $(awk "BEGIN {print (${dockerComposeVersion} &gt;= 2.0) ? "true" : "false" }") == "true" ]]; then
 31   # Use the new syntax when version 2.0.0 or greater is detected.
 32   dockerCompose="docker --log-level error compose"
 33 fi
</code></pre>

回避策としては、Docker Desktopの設定画面で以下の赤枠のチェックボックスをオフにします。これでdocker-composeがv1になり、スクリプトを変更しなくても実行できます。

[![](images/indy-aries-docker-1-1024x430.png)](images/indy-aries-docker-1.png)

startサブコマンドの–waitパラメータは、コンテナを起動後してLedger内のノードが同期して利用可能な状態になったらコマンドが返ってくるパラメータです。

manageスクリプトを覗くとstartコマンドでは同ディレクトリの[docker-compose.yml](https://github.com/bcgov/von-network/blob/v1.7.2/docker-compose.yml)を参照していることを確認できます。docker-compose.ymlでは、8つのサービス(コンテナ)が定義されています。8つのサービス全てがベースイメージに先程ビルドしたvon-network-baseを使用しています。startコマンドではこの8つから、web-server、node1、node2、node3、node4の5つのコンテナを起動しています。node1〜4はそれぞれがブロックチェーンを構成するIndyノードです。web-serverはこのブロックチェーンのトランザクションや状態を確認できるWeb画面です。

コンソールで正常にコマンドが完了したこと、またCLIまたはUIからで5つのコンテナが正常に起動したのを確認できたら、http://localhost:9000 からWeb画面にアクセスできます。

[![](images/indy-aries-docker-1.5-1024x505.png)](images/indy-aries-docker-1.5.png)

<h3 id="outline_1__3_4">備考: その他サブコマンド</h3>

<pre><code class="language-bash line-numbers"># 各コンテナで出力するlogをtailしたい場合は、以下のコマンドです。
./manage logs

# ネットワーク(各コンテナ)をストップしたい場合は、以下のコマンドです。
# このコマンドの実行では現在のLedgerのデータを削除することなく、ネットワークを停止できます。
./manage stop

# 各コンテナをストップして破棄までしたい場合は、以下のコマンドです。  
# 前述したdocker-compose.ymlを見ると各コンテナに対しNamed Volumeを作成し、
# ホストに永続化していることが確認できますが、ここのコマンドでは明示的に永続化したデータまでを削除しています。
./manage down
</code></pre>

ここまでで、開発用のIndy Ledgerを構築できました。

<h2 id="outline_1__4">3. IssuerのPublic DIDの作成</h2>

前述のWeb画面にてLedger上にIssuerのPublic DIDを登録します。赤枠の部分にDIDの公開鍵ペアの種となる任意のseed（と後で分別しやすいよう適当なalias)を入力します。

[![](images/indy-aries-docker-2-1024x506.png)](images/indy-aries-docker-2.png)

また画面経由でなく、curlやAPIクライアントツールでも可能です。

<pre><code class="language-bash line-numbers">curl -X POST "http://localhost:9000/register"
-d '{
  "seed": "gmogshd0000000000000000000000000",
  "role": "ENDORSER", 
  "alias": "GMOGSHD"
  }'
</code></pre>

登録すると、このようにPublic DIDがLedgerに登録されます。  
Web画面のLedger StateのDomain種別のTransaction画面から確認できます。

[![](images/indy-aries-docker-3-1024x237.png)](images/indy-aries-docker-3.png)

<h2 id="outline_1__5">4. Issuer Agentの構築</h2>

Ariesフレームワークの1種である[ACA-Py](https://github.com/hyperledger/aries-cloudagent-python)を使います。

<h3 id="outline_1__5_1">GitHubリポジトリのClone</h3>

まずは(2021/12/23時点での)最新バージョンをクローンします。

<pre><code class="language-bash line-numbers">git clone https://github.com/hyperledger/aries-cloudagent-python.git -b 0.7.2 --depth 1 
cd aries-cloudagent-python
</code></pre>

<h3 id="outline_1__5_2">備考: ACA-Py側で用意している起動手順</h3>

ACA-Pyリポジトリに手を加えずに起動するには、用意されているscriptsディレクトリ配下の[run\_dockerスクリプト](https://github.com/hyperledger/aries-cloudagent-python/blob/0.7.2/scripts/run_docker)を使います。

このスクリプトを覗いてみると、scriptsディレクトリと同階層のdockerディレクトリ内の[Dockerfile.run](https://github.com/hyperledger/aries-cloudagent-python/blob/0.7.2/docker/Dockerfile.run)でイメージをビルドしているのがわかります。

run\_dockerでのACA-Py起動の記述は以下の通りです。  
provisionとstartというモード(サブコマンド)があります。(違いは後述します。)

<pre><code class="language-bash line-numbers">./run_docker provision --foo=bar --baz=qux
./run_docker start  --foo=bar --baz=qux
</code></pre>

パラメータは以下で確認できます。  
startモードのパラメータは100個ほどあります。（多い…)  
パラメータの精査というのが少なからず重要になってくると思います。

<pre><code class="language-bash line-numbers">./run_docker provision --help
./run_docker start --help
</code></pre>

**本稿では、run\_dockerスクリプトを使用しません。  
いくつかやり方があると思いますが、今回は既存のコードを変更することなく、新しくファイル（docker-compose)を追加して起動する方法にしました。**

<h3 id="outline_1__5_3">備考: provisionとstart</h3>

結論から言えば、本番環境では初回起動はprovisionモードで、それ以降はstartモードで起動するのが望ましいです。

本番での運用を考えた場合、DIDの秘密鍵や他エージェントとの接続情報を保持する暗号化されたWalletを作るタイミングは初回起動の1度のみです。それ以降のACA-Pyコンテナの再起動や再配置、冗長化や負荷分散のためのスケールアウトのタイミングでは既に存在するWalletを参照することになるでしょう。

Walletの作成ではPublic DID公開鍵ペアの種となるseed（任意のランダム値）が必要になります。provisionモードではパラメータとしてこのシークレットな値を必要とします。何度も実行するかもしれないstartモードではこの値は必要ありません。代わりにWallet名とWalletキーにより繋ぐべきWalletを特定します。つまりseedを使うタイミングを1度に限定できるわけです。

ただ本稿はローカルの開発環境であるため、provisionモードを使用せずにstartモードだけでやります。startモードにはauto-provisionというパラメータがあり、これを指定することでWalletがなければ作る、あれば使うという振る舞いをします。(その代わり、seedは毎度パラメータに含まれます。)

またWalletを保管できるDBには2種類あります。ACA-Pyプロセスに組み込まれているSQLite、もしくは別プロセスとして存在させるPostgreSQLです。本稿ではPostgreSQLを使います。

<h3 id="outline_1__5_4">docker-compose.ymlと.envファイルの作成</h3>

aries-cloudagent-python/dockerディレクトリ配下にissuerディレクトリを作成して、その中にdocker-compose.ymlと.envファイルを作成します。設定内容は参考情報としてご参照ください。

<pre><code class="language-yaml line-numbers"># docker-compose.yml

version: '3.8'
services:
  acapy:
    build:
      context: ../..
      dockerfile: ./docker/Dockerfile.run
    depends_on:
      - db
    ports:
      - "${DIDCOMM_PORT}:${DIDCOMM_PORT}"
      - "${ADMIN_API_PORT}:${ADMIN_API_PORT}"
    # entrypointをオーバーライドする
    entrypoint: /bin/bash
    # commandを付与する
    command: [
      "-c",
      "aca-py \ 
      start \
      --label ${LABEL} \
      --endpoint http://${IP_ADDRESS}:${DIDCOMM_PORT} \
      --inbound-transport http '0.0.0.0' ${DIDCOMM_PORT} \
      --outbound-transport http \
      --admin '0.0.0.0' ${ADMIN_API_PORT} \
      --admin-insecure-mode \ 
      --auto-ping-connection \
      --auto-respond-messages \
      --auto-accept-invites \
      --auto-accept-requests \
      --preserve-exchange-records \
      --wallet-type indy \
      --wallet-name ${WALLET_NAME} \
      --wallet-key ${WALLET_KEY} \
      --wallet-storage-type postgres_storage \
      --wallet-storage-config '{\"url\":\"db:${DB_PORT}\",\"wallet_scheme\":\"DatabasePerWallet\"}' \
      --wallet-storage-creds '{\"account\":\"${DB_ACCOUNT_NAME}\",\"password\":\"${DB_ACCOUNT_PASSWORD}\",\"admin_account\":\"${DB_ACCOUNT_NAME}\",\"admin_password\":\"${DB_ACCOUNT_PASSWORD}\"}' \
      --seed ${WALLET_SEED} \
      --auto-provision \
      --genesis-url ${LEDGER_URL}/genesis \
      --log-file /home/indy/logs/acapy.log \
      --log-level ${LOG_LEVEL}",
    ]
    networks:
      dev-nw:
        ipv4_address: ${IP_ADDRESS}
      von_von:
  db:
    image: postgres:latest
    environment:
      POSTGRES_USER: ${DB_ACCOUNT_NAME}
      POSTGRES_PASSWORD: ${DB_ACCOUNT_PASSWORD}
    expose:
      - "${DB_PORT}:${DB_PORT}"
    networks:
      - dev-nw
networks:
  # Indy Ledgerのnetwork
  von_von:
    external: true
  # aca-pyとpostgres用のnetwork
  dev-nw:
    driver: bridge
    ipam:
      driver: default
      config:
        - subnet: ${AGENT_SUBNET}
</code></pre>

(各パラメータはenvironmentに(例えば–endpointであれば、ACAPY\_ENDPONTのように)記述することもできるようです。そうした方がキレイなのですが、–inbound-transportのように複数の値を受け付けるパラメータに対し、色々試したもののenvironmentでの定義ではエラーになってしまい、上記の記述になっています。)

<pre><code class="language-bash line-numbers"># .env

# Docker周り
COMPOSE_PROJECT_NAME=issuer-dev

# aca-py周り
LABEL=issuer-dev
# アドレスとポートの値は例です
AGENT_SUBNET=172.19.0.0/16
IP_ADDRESS=172.19.0.3
DIDCOMM_PORT=8030
ADMIN_API_PORT=8031
# aca-pyコンテナを再配置/再起動した際にwalletにつなぎに行くために必要になる。
WALLET_NAME=issuer-wallet-dev
WALLET_KEY=thisissecret
# Ledgerにpublic didを登録する際に使ったseed
WALLET_SEED=gmogshd0000000000000000000000000
# 172.18.0.1はLedgerのGateway IP
LEDGER_URL=http://172.18.0.1:9000
LOG_LEVEL=debug

# Postgres周り
DB_ACCOUNT_NAME=postgres
DB_ACCOUNT_PASSWORD=foobarbaz
DB_PORT=5432
</code></pre>

<h3 id="outline_1__5_5">ACA-PyとPostgres、両コンテナの起動</h3>

<pre><code class="language-bash line-numbers">docker compose up -d
</code></pre>

ACA-Pyのログレベルをdebugにしておくと、Indy Ledgerに繋ぎに行っていること、Walletを作成していることが確認できます。また一度起動したACA-Pyコンテナをstopし、再度起動するとWalletを取得し直していることも見て取れます。

<h3 id="outline_1__5_6">Swagger UI確認 / DB確認</h3>

ACA-Pyを正常に起動後、上記の設定では以下のURLにアクセスするとAdmin APIのSwagger UIを表示できます。  
http://0.0.0.0:8031/api/doc

Swagger UIからWalletの情報を見てみます。  
[![](images/indy-aries-docker-4-1024x491.png)](images/indy-aries-docker-4.png)

上記でIndy Ledgerに登録したDID、VerKey（公開鍵）と値が同じであることが確認できました。

またPostgresの中も確認してみます。  
[![](images/indy-aries-docker-5-1024x267.png)](images/indy-aries-docker-5.png)

パラメーターで指定したWallet NameでDBが出来ていることが確認できました。  
またそのDBの中にはACA-Pyが作ったテーブルが4つ存在することも確認できます。

[![](images/indy-aries-docker-6.png)](images/indy-aries-docker-6.png)

ここまでで、ACA-PyとそのWalletを保管するPostgreSQLの起動ができました。

<h2 id="outline_1__6">5. ここから…</h2>

詳細は割愛しますが、開発を進めるにはさらに以下のタスクがあります。

<h3 id="outline_1__6_1">WebhookとなるEvent Handlerの開発</h3>

ACA-Pyが他エージェントとやりとりを進める度にこのWebhookにイベントとしてHTTPリクエストが飛んできます。ここはいわばREST APIやイベントキューを用意してあげればいいわけで、設計と実装は自由な部分です。WebhookのURLが決まったら前述のstartコマンドのパラメータに、例えば以下のように追記します。（詳細は[ACA-Pyのこのドキュメント](https://github.com/hyperledger/aries-cloudagent-python/blob/main/AdminAPI.md)をご参照ください。）

<pre><code class="language-bash line-numbers">--webhook-url &lt;Webhook URL&gt;
</code></pre>

<h3 id="outline_1__6_2">Issuerの残りのDID DocのLedgerへの登録</h3>

IssuerがVerifiable Credentialを発行するには、上記で登録したPublic DID、ACA-Py起動時に作成されるATTRIBレコードに加えて、それらに紐づく2つのトランザクションレコード（SCHEMA、およびCRED\_DEF)の登録が必要です。Admin APIにこれらを登録するためのEndpointがそれぞれに用意されています。

<h3 id="outline_1__6_3">やりとりするHolder Agentの構築</h3>

Issuerの目的はVerifiable Credentialを発行することですから、相手となるHolderがいないと意味がありません。Holderエージェントは本来モバイルデバイス上に存在するもので、[Aries Mobile Agent React Native](https://github.com/hyperledger/aries-mobile-agent-react-native)や[Aries Mobile Agent Xamarin](https://github.com/hyperledger/aries-mobile-agent-xamarin)の開発が進められています（これらは開発者から見ると参照実装的な位置付けとして捉えることができると考えています）。ただし、とりあえずIssuerを動かすことを目的とするならば、ACA-Pyを使い擬似的なHolderを作ることで対応できます。（当記事の構築方式に倣った場合の具体的な手法としては、Issuerと同じ要領でHolderディレクトリを作成して、その中にHolder用のdocker-compose.yml、.envファイルを作成します。）

Issuerとの違いは、（Indyの世界では）HolderはPublic DIDを作らないという点です。そのため、startモードのパラメーターにseedは不要です。その代わりにwallet-local-didを追加します。この指定により、Holderはトランザクションを読み込むだけの主体としてLedgerにアクセスできるようになります。（Verifierにおいても同様です。）

<h3 id="outline_1__6_4">ここまでくれば…</h3>

あとはAgent間のやりとり(Credentialの発行やProofの検証）のフローに沿って、例えばEvent Handlerで拾ったイベントを処理してアプリ側DBを更新して、ユーザにメールなどで通知をする。そしてUIからユーザにAdmin APIの次のステップの呼び出しを促しことができます。もしくは、拾ったイベントをEvent Router(例えばAWSであればStep FunctionsやSQS、SNS)に渡して、別の処理機構でイベントを取り出し、Admin APIの次のステップを呼び出すこともできます。こうして、一連のフローを進めていくことができます。（フローの進め方の参考として、ACA-Pyの[Demo用のコード](https://github.com/hyperledger/aries-cloudagent-python/tree/main/demo/runners)がわかりやすいと思います。）

<h2 id="outline_1__7">6. 終わりに</h2>

ACA-Pyには1年前と比較して、クラウド上のIssuer/Verifierエージェントとモバイルデバイス上のHolderエージェントの中間に入り、IPを持たないHolderへ/からのDIDCommメッセージをルーティングするMediatorモード、IssuerとIndyノードの間に入ってIssuerの書き込みを代理するEndorserモード、1つのACA-Pyプロセスで複数のAgentを扱うMultitenantモード、これらの新しいモードで動作させるパラメータが追加されています。

今後、この辺りを発信できればと思っています。  
どなたかのお役に立てたならば幸いです。
