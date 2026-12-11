---
title: ECS on FargateでHyperledger Ariesをコンテナオーケストレートする
published: '2022-02-18'
updated: '2022-07-29'
categories:
- backend
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼(@t_kanuma)です。 この記事ではタイトルの通り、AWSのコンテナオーケストレーションサービスにおけるコントロールプレーンの1種であるECS(El
  […]
cover: images/fargate-acapy-eye-catch-768x468.png
thumbnail: images/fargate-acapy-eye-catch-375x229.png
legacy_images:
  acapy-fargate-13-1.png: /wp-content/uploads/2022/02/acapy-fargate-13-1.png
  acapy-fargate-13-1-1024x766.png: /wp-content/uploads/2022/02/acapy-fargate-13-1-1024x766.png
  acapy-fargate-1-3.png: /wp-content/uploads/2022/02/acapy-fargate-1-3.png
  acapy-fargate-1-3-1024x263.png: /wp-content/uploads/2022/02/acapy-fargate-1-3-1024x263.png
  acapy-fargate-2.png: /wp-content/uploads/2022/02/acapy-fargate-2.png
  acapy-fargate-2-1024x291.png: /wp-content/uploads/2022/02/acapy-fargate-2-1024x291.png
  acapy-fargate-9-1.png: /wp-content/uploads/2022/02/acapy-fargate-9-1.png
  acapy-fargate-9-1-1024x986.png: /wp-content/uploads/2022/02/acapy-fargate-9-1-1024x986.png
  acapy-fargate-10.png: /wp-content/uploads/2022/02/acapy-fargate-10.png
  acapy-fargate-10-1024x485.png: /wp-content/uploads/2022/02/acapy-fargate-10-1024x485.png
  acapy-fargate-14.png: /wp-content/uploads/2022/02/acapy-fargate-14.png
  acapy-fargate-14-1024x122.png: /wp-content/uploads/2022/02/acapy-fargate-14-1024x122.png
  acapy-farge-11-1.png: /wp-content/uploads/2022/02/acapy-farge-11-1.png
  acapy-farge-11-1-1024x27.png: /wp-content/uploads/2022/02/acapy-farge-11-1-1024x27.png
  acapy-fargate-11-2.png: /wp-content/uploads/2022/02/acapy-fargate-11-2.png
  acapy-fargate-11-2-1024x27.png: /wp-content/uploads/2022/02/acapy-fargate-11-2-1024x27.png
  fargate-acapy-eye-catch-768x468.png: /wp-content/uploads/2022/02/fargate-acapy-eye-catch-768x468.png
  fargate-acapy-eye-catch-375x229.png: /wp-content/uploads/2022/02/fargate-acapy-eye-catch-375x229.png
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼([@t\_kanuma](https://twitter.com/t_kanuma))です。

この記事ではタイトルの通り、AWSのコンテナオーケストレーションサービスにおけるコントロールプレーンの1種であるECS(Elastic Container Serivce)、そしてデータプレーンの1種でサーバレス型のFargateに対し、Hyperledger Ariesフレームワークの1種であるACA-Py（Aries Cloud Agent – Python）を冗長構成で構築してみます。

Hyperledger AriesおよびACA-Pyについての詳細は省きますが、端的にいうとACA-PyはDockerコンテナ上のPythonプロセスです。詳細は拙著ではありますが、以下の記事をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]</a></li>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify-latter/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]</a></li>
</ul>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 環境</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> AWS環境図</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> 概要</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 動作検証内容</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 流れ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 1. ネットワーク構築（VPC周り）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 2. Holder役のACA-PyとIndy Ledgerの構築</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> Indy Ledgerの構築</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> Holder役ACA-Pyの構築</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 3. Wallet DB（RDS/PostgreSQL周り）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 4. コンテナリポジトリ構築（ECR周り）</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__7_1"><span class="outline__number">7.1</span> ECRでリポジトリの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_2"><span class="outline__number">7.2</span> ローカルでACA-Pyイメージのビルド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_3"><span class="outline__number">7.3</span> ローカルからECRへのイメージのプッシュ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> 5. オーケストレータの構築（ECS on Fargate周り）</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__8_1"><span class="outline__number">8.1</span> ロードバランサーの構築</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_2"><span class="outline__number">8.2</span> Clusterの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_3"><span class="outline__number">8.3</span> Task Definitionの登録</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_4"><span class="outline__number">8.4</span> Serviceの作成とコンテナの起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_5"><span class="outline__number">8.5</span> クラスタ、サービス、タスクの確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8_6"><span class="outline__number">8.6</span> ACA-Py Admin API呼び出し用EC2インスタンス構築</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> 6. 動作検証</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__9_1"><span class="outline__number">9.1</span> Walletの存在確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9_2"><span class="outline__number">9.2</span> コネクションの生成</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__9_2_1"><span class="outline__number">9.2.1</span> HolderでInvitationを生成する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9_2_2"><span class="outline__number">9.2.2</span> IssuerでInvitationを受け取る</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__9_3"><span class="outline__number">9.3</span> メッセージの送信</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__9_3_1"><span class="outline__number">9.3.1</span> IssuerからHolderへ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9_3_2"><span class="outline__number">9.3.2</span> HolderからIssuerへ</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__10"><span class="outline__number">10</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">環境</h2>

<h3 id="outline_1__1_1">AWS環境図</h3>

[![](images/acapy-fargate-13-1-1024x766.png)](images/acapy-fargate-13-1.png)

<h3 id="outline_1__1_2">概要</h3>

上から二つのAZがIssuer用です。一番下のAZがHolderとLedger用です。AZを分けた理由は分かりやすくするためで他に理由はありません。

AZに跨ったACA-Pyコンテナの前方にALB（アプリケーションロードバランサー）を、後方にWalletとしてRDS（PostgresSQL）を配置する構成です。

<h2 id="outline_1__2">動作検証内容</h2>

ECS on FargateでコンテナオーケストレートしたACA-Pyクラスタ（Issuer役）と、同じVPCに建てたEC2インスタンス上のACA-Py（Holder役）間において、インターネット越しに、コネクションの作成とそこからのメッセージの交換が機能するかどうかを検証します。

<h2 id="outline_1__3">流れ</h2>

大まかな流れです。

<ol>
<li>ネットワーク構築（VPC周り）</li>
<li>Holder役のACA-PyとIndy Ledgerの構築</li>
<li>Wallet DB構築（RDS/PostgreSQL）</li>
<li>コンテナリポジトリ構築（ECR）</li>
<li>オーケストレータ構築（ECS on Fargate）</li>
<li>動作検証</li>
</ol>

では、構築を始めます。

<h2 id="outline_1__4">1. ネットワーク構築（VPC周り）</h2>

詳細は省きますが、上記環境図のように、VPC、Subnet、Security Group、Route Table、Internet GatewayおよびNAT Gatewayを整備します。

<h2 id="outline_1__5">2. Holder役のACA-PyとIndy Ledgerの構築</h2>

上記環境図の一番下のAZの中を構築していきます。

<h3 id="outline_1__5_1">Indy Ledgerの構築</h3>

Indy Ledger用のEC2インスタンスを用意して、そこにdockerおよびdocker composeをインストールします。そこから開発用のIndy Ledgerであるvon-networkをインストールします。インストールと起動方法については、以下の拙著をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/dev-env-4-indy-aries-with-docker/" title="DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する">DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する</a></li>
</ul>

ポイントは、Security Groupで9000,9702,9704,9706,9708のポートを開けておくことです。9000はGenesis Fileという特別なデータを取得するためのポート、その他は4つのIndy Nodeそれぞれのクライアント用ポートです。

<h3 id="outline_1__5_2">Holder役ACA-Pyの構築</h3>

Indy Ledgerと同様に、Holder役ACA-Py用のEC2インスタンスを用意して、そこにdockerおよびdocker composeをインストールします。そこからACA-Pyコンテナをgit cloneして起動します。起動方法などは前述の拙著をご参照ください。

ご参考までに今回は以下のdocker-compose.ymlと.envファイルを用意しました。

<pre><code class="language-yml line-numbers"># docker-compose.yml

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
    entrypoint: /bin/bash
    command: [
      "-c",
      "aca-py  
      start 
      --label ${LABEL} 
      --inbound-transport http '0.0.0.0' ${DIDCOMM_PORT} 
      --endpoint ${DIDCOMM_ENDPOINT} 
      --outbound-transport http 
      --admin '0.0.0.0' ${ADMIN_API_PORT} 
      --admin-insecure-mode 
      --auto-ping-connection 
      --auto-respond-messages 
      --auto-accept-invites 
      --auto-accept-requests 
      --preserve-exchange-records 
      --wallet-type indy 
      --wallet-name ${WALLET_NAME} 
      --wallet-key ${WALLET_KEY} 
      --wallet-storage-type postgres_storage 
      --wallet-storage-config '{"url":"db:${DB_PORT}","wallet_scheme":"DatabasePerWallet"}' 
      --wallet-storage-creds '{"account":"${DB_ACCOUNT_NAME}","password":"${DB_ACCOUNT_PASSWORD}","admin_account":"${DB_ACCOUNT_NAME}","admin_password":"${DB_ACCOUNT_PASSWORD}"}' 
      --wallet-local-did 
      --auto-provision 
      --genesis-url ${LEDGER_URL}/genesis 
      --log-file /home/indy/logs/acapy.log 
      --log-level ${LOG_LEVEL}",
    ]
  db:
    image: postgres:latest
    environment:
      POSTGRES_USER: ${DB_ACCOUNT_NAME}
      POSTGRES_PASSWORD: ${DB_ACCOUNT_PASSWORD}
    ports:
      - "${DB_PORT}:${DB_PORT}"
</code></pre>

<pre><code class="language-bash line-numbers"># .env

COMPOSE_PROJECT_NAME=holder-dev

LABEL=holder-dev
DIDCOMM_ENDPOINT=http://&lt;Holder用EC2インスタンスのPublic IP&gt;:8030
DIDCOMM_PORT=8030
ADMIN_API_PORT=8031
WALLET_NAME=holder-wallet-dev
WALLET_KEY=thisissecret
LEDGER_URL=http://&lt;Indy Ledger用EC2インスタンスのPrivate IP&gt;:9000
LOG_LEVEL=debug

DB_ACCOUNT_NAME=postgres
DB_ACCOUNT_PASSWORD=foobarbaz
DB_PORT=5432
</code></pre>

<h2 id="outline_1__6">3. Wallet DB（RDS/PostgreSQL周り）</h2>

AWSコンソールから開発/テスト用テンプレートでPostgreSQLを構築します。  
特別な設定はしていません。上記環境図のWallet用のプライベートサブネットに配置します。

<h2 id="outline_1__7">4. コンテナリポジトリ構築（ECR周り）</h2>

ECR(Elastic Container Registry)にプライベートリポジトリを作成し、ACA-Pyのイメージを登録します。後でECSがACA-Pyのイメージをプルできるようにするためです。

<h3 id="outline_1__7_1">ECRでリポジトリの作成</h3>

コンソールから作成しました。

[![](images/acapy-fargate-1-3-1024x263.png)](images/acapy-fargate-1-3.png)

<h3 id="outline_1__7_2">ローカルでACA-Pyイメージのビルド</h3>

(2022/2/17時点での)最新バージョンをクローンします。

<pre><code class="language-bash line-numbers">git clone https://github.com/hyperledger/aries-cloudagent-python.git -b 0.7.3 --depth 1 
cd aries-cloudagent-python
</code></pre>

イメージをビルドします。イメージ名はECRのリポジトリ名と合わせます。

<pre><code class="language-bash line-numbers">docker build -f docker/Dockerfile.run -t aca-py .
</code></pre>

ビルドしたイメージに対し、ECRで登録可能な形式になるようタグを切ります。

<pre><code class="language-bash line-numbers">AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query 'Account' --output text)

docker image tag aca-py ${AWS_ACCOUNT_ID}.dkr.ecr.ap-northeast-1.amazonaws.com/aca-py:v1
</code></pre>

<h3 id="outline_1__7_3">ローカルからECRへのイメージのプッシュ</h3>

以下のコマンドでプライベートレジストリに対する認証を通します。  
（1つ目のコマンドで12時間有効なトークンを取得しています。）

<pre><code class="language-bash line-numbers">aws ecr get-login-password --region ap-northeast-1 | docker login --username AWS --password-stdin https://${AWS_ACCOUNT_ID}.dkr.ecr.ap-northeast-1.amazonaws.com/aca-py
</code></pre>

イメージをプッシュします。

<pre><code class="language-bash line-numbers">docker image push ${AWS_ACCOUNT_ID}.dkr.ecr.ap-northeast-1.amazonaws.com/aca-py:v1
</code></pre>

コンソールからプッシュが成功したことを確認できました。  
[![](images/acapy-fargate-2-1024x291.png)](images/acapy-fargate-2.png)

<h2 id="outline_1__8">5. オーケストレータの構築（ECS on Fargate周り）</h2>

メインパートです。簡単にECSが取り扱う対象を説明します。

<ul>
<li>Cluster（クラスター） – Clusterは、Fargateがプロビジョンするコンテナ群を包含する論理単位です。Clusterは1つから複数のServiceを持ちます。</li>
<li>Service（サービス） – Serviceは、Task Definitionに従った１つから複数のTaskをClusterに配備します。いくつのTaskをネットワーク上にどのように配備するか、またTaskの前段にロードバランサーを配備するかどうかなどを指定します。</li>
<li>Task（タスク） – Taskは、1つから複数のコンテナの実体を持ちます。今回は1Task=1コンテナのため、実質的にコンテナです。</li>
<li>Task Definition（タスク定義） – Taskとして、どのコンテナイメージをどう起動するかや、Taskに割り当てるリソース量を定義します。</li>
</ul>

各用語間の包含関係のイメージです。  
[![](images/acapy-fargate-9-1-1024x986.png)](images/acapy-fargate-9-1.png)

<h3 id="outline_1__8_1">ロードバランサーの構築</h3>

まずは、後にECSのServiceで指定するALB(Application Load Balancer)を構築しておきます。これをECS Taskの前段に構えて負荷分散と冗長化を実現します。（上記環境図での、上2つのAZのPublic Subnetの中にいるモノです。）

以下、ALB、ターゲットグループおよびリスナーの作成コマンドです。

<pre><code class="language-bash line-numbers">aws elbv2 create-load-balancer --name acapy-didcomm-lb 
--subnets &lt;alb-1のsubnet id&gt; &lt;alb-2のsubnet id&gt; 
--security-groups &lt;alb-1,2のsecurity group id&gt; 
--scheme internet-facing 
--type application
--ip-address-type ipv4
</code></pre>

<pre><code class="language-bash line-numbers">aws elbv2 create-target-group --name acapy-didcomm-tg 
--protocol HTTP --port 8020 --vpc-id &lt;vpc-id&gt; --target-type ip
</code></pre>

<pre><code class="language-bash line-numbers">aws elbv2 create-listener --load-balancer-arn &lt;上記LBのarn&gt; 
--protocol HTTP --port 80  
--default-actions Type=forward,TargetGroupArn=&lt;上記TargetGroupのarn&gt;
</code></pre>

ここからCluster、Task DefinitionおよびServiceを作成していきます。

<h3 id="outline_1__8_2">Clusterの作成</h3>

<pre><code class="language-bash line-numbers">aws ecs create-cluster --cluster-name issuer-cluster
</code></pre>

<h3 id="outline_1__8_3">Task Definitionの登録</h3>

<pre><code class="language-bash line-numbers">aws ecs register-task-definition --family issuer-task-def  
--task-role-arn arn:aws:iam::${ACCOUNT_ID}:role/issuerTaskRole  
--execution-role-arn arn:aws:iam::${ACCOUNT_ID}:role/ecsTaskExecutionRole   
--network-mode awsvpc 
--requires-compatibilities FARGATE 
--cpu .5vcpu --memory 1GB 
--container-definitions file://acapy-container.json
</code></pre>

以下、acapy-container.jsonです。

<pre><code class="language-json line-numbers">[
    {
        "name": "aca-py",
        "image" : "&lt;aws account id&gt;.dkr.ecr.ap-northeast-1.amazonaws.com/aca-py:v1",
        "portMappings": [
            {
                "protocol": "tcp",
                "containerPort": 8020,
                "hostPort": 8020
            },
           {
                "protocol": "tcp",
                "containerPort": 8021,
                "hostPort": 8021
           }
        ],
        "entryPoint": ["/bin/bash"],
        "command": [
            "-c",
            "aca-py start --label issuer-fargate  
            --inbound-transport http '0.0.0.0' 8020 
            --endpoint http://&lt;ALBのDomain Name&gt; 
            --outbound-transport http --admin '0.0.0.0' 8021 
            --admin-insecure-mode --auto-ping-connection 
            --auto-respond-messages --auto-accept-invites 
            --auto-accept-requests --preserve-exchange-records 
            --wallet-type indy --wallet-name issuer-wallet-fargate 
            --wallet-key thisissecret --wallet-storage-type postgres_storage 
            --wallet-storage-config '{"url":"&lt;RDSのURL&gt;:5432","wallet_scheme":"DatabasePerWallet"}' 
            --wallet-storage-creds '{"account":"postgres","password":"foobarbaz","admin_account":"postgres","admin_password":"foobarbaz"}' 
            --seed &lt;事前にLedgerにEndorser登録した際のseed&gt; 
            --auto-provision 
            --genesis-url http://&lt;Indy LedgerのPrivate IP&gt;:9000/genesis  
            --log-level debug"
        ],
        "logConfiguration": {
            "logDriver": "awslogs",
            "options": {
                "awslogs-region": "ap-northeast-1",
                "awslogs-stream-prefix":"issuer",
                "awslogs-group": "/acapy"
            }
        }
    }
]
</code></pre>

ポイントは以下の通りです。

<ul>
<li><code>task-role-arn</code>はコンテナつまりACA-Pyに付与するロールです。ACA-PyがWalletであるRDSを利用できるよう、ロール”issuerTaskRole”を作成して付与します。(ポリシーは手取り早くIAMで用意されているAmazonRDSDataFullAccessを使いました。)</li>
<li><code>execution-role-arn</code>は、ホストつまりFargateに付与するロールです。前述のECRに作成したイメージを取得したり、CloudWatch Logsにログを保存できるよう、IAMで用意されているロール”ecsTaskExecutionRole”を付与します。</li>
<li>acapy-container.jsonは、docker runコマンドのパラメータ、またはdocker-compose.ymlと同等のファイルです。
<ul>
<li>cmdの中のaca-pyの起動パラメータはenvironmentに定義することもでき、本来であればそうした上で値をSystems Manager Parameter Storeなどに登録すると思いますが、手取り早く直書きしています。</li>
<li>logConfigurationを記述することで、ACA-Pyが出力するログをCloudWatch Logsに転送します。</li>
</ul>
</li>
</ul>

<h3 id="outline_1__8_4">Serviceの作成とコンテナの起動</h3>

<pre><code class="language-bash line-numbers">aws ecs create-service  
--service-name issuer-service  
--desired-count 2  
--scheduling-strategy REPLICA 
--deployment-controller type=ECS  
--launch-type FARGATE  
--cluster arn:aws:ecs:ap-northeast-1:${ACCOUNT_ID}:cluster/issuer-cluster  
--task-definition arn:aws:ecs:ap-northeast-1:${ACCOUNT_ID}:task-definition/issuer-task-def:1 
--network-configuration file://task-network.json
--load-balancers file://load-balancer.json --health-check-grace-period-second 3600
</code></pre>

以下、task-network.jsonです。

<pre><code class="language-json line-numbers">{
    "awsvpcConfiguration": {
        "subnets": ["&lt;agent-1のsubnet id&gt;","&lt;agent-2のsubnet id&gt;"],
        "securityGroups": ["&lt;task用に用意したsecurity group id&gt;"]
    }
}
</code></pre>

以下、load-balancer.jsonです。

<pre><code class="language-json line-numbers">[
    {
        "targetGroupArn": "&lt;前述のTarget Groupのarn&gt;",
        "containerName": "aca-py",
        "containerPort": 8020
    }
]
</code></pre>

ポイントは以下の通りです。

<ul>
<li>タスク（ここでは、＝コンテナ）を2つ起動します。</li>
<li><code>scheduling-strategy</code>を<code>REPLICA</code>にすることで、コンテナはAvailability Zone間に分散されて起動されます。</li>
<li>ここまでに構築したロードバランサー、クラスター、タスク定義、およびタスクを起動するサブネットを指定しています。</li>
</ul>

<h3 id="outline_1__8_5">クラスタ、サービス、タスクの確認</h3>

AWSコンソールとCloudWatch Logs上のACA-Pyのログから、クラスタ、サービスおよびタスクが正常に起動したことを確認できました。

[![](images/acapy-fargate-10-1024x485.png)](images/acapy-fargate-10.png)

<h3 id="outline_1__8_6">ACA-Py Admin API呼び出し用EC2インスタンス構築</h3>

最後に、Fargateが建てたACA-Pyと同じサブネットに、Admin APIを呼ぶための作業用EC2インスタンスを構築します。System Managerからこのインスタンスにログインして、ここからcurlでAdmin APIをコールします。

（今回は手動でAdmin APIを呼び出していますが、プロダクトという観点であれば、アプリから呼び出すことが想定されます。そのような場合は、ACA-Pyの前段にもう1つの内部用ロードバランサーを構える構成になると考えます。）

ここまでで上記のAWS環境図の構築を完了できました。（以下に再掲します。）

[![](images/acapy-fargate-13-1-1024x766.png)](images/acapy-fargate-13-1.png)

<h2 id="outline_1__9">6. 動作検証</h2>

<h3 id="outline_1__9_1">Walletの存在確認</h3>

作業用EC2インスタンスにSystem Managerからログインして、Fargate上の片方のACA-Py(Issuer-1とします）のAdmin APIを呼び出します。

<pre><code class="language-bash line-numbers">curl -X GET -H 'accept: application/json' 
http://&lt;Issuer-1コンテナに自動で振られたPrivate IP&gt;:8021/wallet/did
</code></pre>

以下のレスポンスのようにWalletを確認できました。またIssuerのもう片方のACA-Py（Issuer-2とします）でも同様のデータを確認できました。

<pre><code class="language-json line-numbers">{
   "results":[
      {
         "did":"RkDyww6BQ8fuVdwfgtshUx",
         "verkey":"EVFFm6Zf6dr32GgPTDHwtJFRKA6zp81oUr7QzSMtrvan",
         "posture":"wallet_only",
         "key_type":"ed25519",
         "method":"sov"
      }
   ]
}
</code></pre>

<h3 id="outline_1__9_2">コネクションの生成</h3>

<h4 id="outline_1__9_2_1">HolderでInvitationを生成する</h4>

HolderにはPublic IPを持たせたため、ローカルからAdmin APIを呼び出します。

<pre><code class="language-bash line-numbers">curl -X POST  -H "Content-Type: application/json" -d '{
  "my_label": "Holder",
  "service_endpoint": "http://&lt;HolderのPublic IP&gt;:8030"
}' http://&lt;HolderのPublic IP&gt;:8031/connections/create-invitation
</code></pre>

Invitationを取得できました。

<pre><code class="language-json line-numbers">{
    "connection_id": "1bf96b65-b76f-403a-9d34-662d56ca2919",
    "invitation": {
        "@type": "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/connections/1.0/invitation",
        "@id": "bd8398f7-5167-4180-94b7-bd86771dc705",
        "label": "Holder",
        "serviceEndpoint": "http://&lt;HolderのPublic IP&gt;:8030",
        "recipientKeys": [
            "2PANDUWrXh9AFM3qr4xYjca5MhvKSzzPhfdJNeu4BfsH"
        ],
    },
    "invitation_url": "http://&lt;HolderのPublic IP&gt;:8030?c_i=eyJAdHlwZSI6ICJkaWQ6c292OkJ6Q2JzTlloTXJqSGlxWkRUVUFTSGc7c3BlYy9jb25uZWN0aW9ucy8xLjAvaW52aXRhdGlvbiIsICJAaWQiOiAiYmQ4Mzk4ZjctNTE2Ny00MTgwLTk0YjctYmQ4Njc3MWRjNzA1IiwgImxhYmVsIjogIkhvbGRlciIsICJzZXJ2aWNlRW5kcG9pbnQiOiAiaHR0cDovLzE4LjE3OS42MC4yMjc6ODAzMCIsICJyZWNpcGllbnRLZXlzIjogWyIyUEFORFVXclhoOUFGTTNxcjR4WWpjYTVNaHZLU3p6UGhmZEpOZXU0QmZzSCJdfQ=="
}
</code></pre>

<h4 id="outline_1__9_2_2">IssuerでInvitationを受け取る</h4>

Walletの確認と同様に、作業用EC2インスタンスにSystem Managerからログインして、Fargate上の片方のACA-Py(Issuer-1)のAdmin APIを呼び出します。POSTするデータは先ほど取得したInvitationの中身です。

<pre><code class="language-bash line-numbers">curl -X POST -H "Content-Type: application/json" -d '
{
    "@type": "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/connections/1.0/invitation", 
    "@id": "bd8398f7-5167-4180-94b7-bd86771dc705", 
    "label": "Holder",
    "serviceEndpoint": "http://&lt;HolderのPublic IP&gt;:8030", 
    "recipientKeys": ["2PANDUWrXh9AFM3qr4xYjca5MhvKSzzPhfdJNeu4BfsH"]
    }' 
    http://&lt;Issuer-1コンテナに自動で振られたPrivate IP&gt;:8021/connections/receive-invitation
</code></pre>

Issuerのもう片方のACA-Py(Issuer-2)から、コネクションを確認してみます。

<pre><code class="language-bash line-numbers">curl -X 'GET' -H 'accept: application/json'
  http://&lt;Issuer-2コンテナに自動で振られたPrivate IP&gt;:8021/connections'
</code></pre>

<pre><code class="language-json line-numbers">{
   "results":[
      {
         "routing_state":"none",
         "state":"active",
         "connection_id":"3067d0b6-477e-4b0c-8333-773ee9ac74b5",
         "accept":"auto",
         "updated_at":"2022-02-17T04:29:20.895944Z",
         "rfc23_state":"completed",
         "my_did":"RkDyww6BQ8fuVdwfgtshUx",
         "invitation_msg_id":"bd8398f7-5167-4180-94b7-bd86771dc705",
         "their_did":"YS6pTwX85RcW7n6VnjGptC",
         "their_label":"Holder",
         "created_at":"2022-02-17T04:29:20.379276Z",
         "connection_protocol":"connections/1.0",
         "their_role":"inviter",
         "invitation_key":"2PANDUWrXh9AFM3qr4xYjca5MhvKSzzPhfdJNeu4BfsH",
         "request_id":"f6ad1870-d3f2-458e-9725-2c4470419b65",
         "invitation_mode":"once"
      }
   ]
}
</code></pre>

コネクションを張ることができました。

<h3 id="outline_1__9_3">メッセージの送信</h3>

<h4 id="outline_1__9_3_1">IssuerからHolderへ</h4>

先ほどはコネクションの確立をIssuer-1コンテナから行いました。今回はもう片方のIssuer-2コンテナからメッセージの送信を試みます。

<pre><code class="language-bash line-numbers">curl -X POST -H "Content-Type: application/json" 
-d '{ "content": "Hi, Holder. I am one of the orchestrated issuers." }' 
http://&lt;Issuer-2コンテナに自動で振られたPrivate IP&gt;:8021/connections/&lt;connection id&gt;/send-message
</code></pre>

System ManagerからHolder役のACA-Pyのコンテナにログインして、メッセージの受信をログから確認できました。

[![](images/acapy-fargate-14-1024x122.png)](images/acapy-fargate-14.png)

<h4 id="outline_1__9_3_2">HolderからIssuerへ</h4>

ALBによる負荷分散の確認も兼ねて、HolderからIssuerへ複数回、メッセージを送信してみます。（ALBの負荷分散アルゴリズムの設定はRound Robinです。）

<pre><code class="language-bash line-numbers">curl -X 'POST' 
  'http://&lt;HolderのPublic IP&gt;:8031/connections/&lt;connection id&gt;/send-message' 
  -H 'Content-Type: application/json' 
  -d '{
  "content": "Hi, Issuer. Im a holder! (part X)"
}'
</code></pre>

CloudWatch Logsから、受信メッセージがIssuerの両ACA-Pyコンテナ間で負荷分散されていることを確認できました。

[![](images/acapy-farge-11-1-1024x27.png)](images/acapy-farge-11-1.png)

[![](images/acapy-fargate-11-2-1024x27.png)](images/acapy-fargate-11-2.png)

<h2 id="outline_1__10">おわりに</h2>

プロダクションレディという観点では、拡張/性能面、運用面、セキュリティ面でまだまだ検討事項がありますが、ECS on FargateでACA-Pyをコンテナオーケストレートすることができました。

どなたかのお役に立てたならば幸いです。
