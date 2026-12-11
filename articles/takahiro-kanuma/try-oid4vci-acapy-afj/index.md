---
title: Hyperledger ACA-PyとOpen Wallet Foundation Credoを用いてOID4VCI上でJWT-VCの発行を試す
published: '2024-01-30'
updated: '2024-11-21'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究をしている開発者の神沼@t_kanumaです。 この記事では、次の2つのフレームワークを用いてOID4VCI(Draft11)のPre-Authorized
  Code Fl […]
cover: images/eyecatch-dec-id-3-768x432.jpg
thumbnail: images/eyecatch-dec-id-3-375x211.jpg
legacy_images:
  acapy-afj-oid4vci-ov-1.png: /wp-content/uploads/2024/01/acapy-afj-oid4vci-ov-1.png
  acapy-afj-oid4vci-ov-1-1024x804.png: /wp-content/uploads/2024/01/acapy-afj-oid4vci-ov-1-1024x804.png
  スクリーンショット-2024-01-17-14.37.49.png: /wp-content/uploads/2024/01/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.37.49.png
  スクリーンショット-2024-01-17-14.37.49-1024x630.png: /wp-content/uploads/2024/01/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.37.49-1024x630.png
  スクリーンショット-2024-01-17-14.36.55.png: /wp-content/uploads/2024/01/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.36.55.png
  スクリーンショット-2024-01-17-14.36.55-1024x340.png: /wp-content/uploads/2024/01/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.36.55-1024x340.png
  eyecatch-dec-id-3-768x432.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-768x432.jpg
  eyecatch-dec-id-3-375x211.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究をしている開発者の神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事では、次の2つのフレームワークを用いて[OID4VCI(Draft11)](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html)のPre-Authorized Code Flowに則りJWT-VCの発行を試します。

<ul>
<li>Hyperledger AriesのACA-Py
<ul>
<li>Issuerとして使います。</li>
<li>本体とは別の<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-acapy-plugins/tree/main/oid4vci">OID4VCI Plugin</a>を使います。</li>
<li>詳細は後述しますが、このPluginをFolkして修正を加えます。</li>
</ul>
</li>
<li>Open Wallet Foundation(OWF)の<a class="wp-editor-md-post-content-link" href="https://github.com/openwallet-foundation/credo-ts">Credo</a>
<ul>
<li>Holderとして使います。</li>
<li><strong>旧Aries Framework JavaScriptです。</strong></li>
<li>詳細は後述しますが、Folkして修正を加えます。</li>
</ul>
</li>
</ul>

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> Aries Frameworkの最近の動き</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> ACA-PyのOID4VCIプラグイン</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1_1"><span class="outline__number">1.1.1</span> 未実装 / 制限部分</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> CredoのOID4VCIパッケージ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_1"><span class="outline__number">1.2.1</span> 未実装 / 制限部分</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2"><span class="outline__number">1.2.2</span> 実装するOID4VCIのバージョンと調整</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2_1"><span class="outline__number">1.2.2.1</span> (2024/2/8追記)</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_3"><span class="outline__number">1.3</span> 備考: 旧AFJのOWFへの移管</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 全体像</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 大まかな流れ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> その他ポイント</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> バージョン</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 準備</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> ACA-Py周り</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> コンテナ周り</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_2"><span class="outline__number">3.1.2</span> OID4VCIプラグインの微調整</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_3"><span class="outline__number">3.1.3</span> ACA-Py起動後</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> Credo周り</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> プロジェクト / コンテナ周り</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> Credoのoid4vci-clientパッケージのカスタマイズ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_3"><span class="outline__number">3.2.3</span> アプリケーションコード</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4"><span class="outline__number">3.2.4</span> ポイント1: Offer URIの埋め込み</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_5"><span class="outline__number">3.2.5</span> ポイント2: Holder DIDとそのVerification Method(公開鍵)の選定</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 試行</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 1. ACA-Py: credentials_supportedの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 2. ACA-Py: VCに署名するDID(did:web)の作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 3. ACA-Py: Credential Offerの作成</a><ul class="outline__list outline__list-4"><li class="outline__item"><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_0_1"><span class="outline__number">4.3.0.1</span> 作成したCredential Offer</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> 4. Holder Agent: 起動とCredential Offerの読み込み</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5"><span class="outline__number">4.5</span> 5. Holder Agent: Credential Issuer Metadataの取得</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_6"><span class="outline__number">4.6</span> 6. Holder Agent: Access Tokenのリクエストとレスポンス</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_7"><span class="outline__number">4.7</span> 7. Verification Methodの決定とProof of Possessionの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_8"><span class="outline__number">4.8</span> 8. Holder Agent: JWT-VCのリクエストとレスポンス(発行)</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">Aries Frameworkの最近の動き</h2>

昨今の界隈の流れを汲んで、ACA-PyとCredoはOID4VCの実装を取り込んでいます。

<h3 id="outline_1__1_1">ACA-PyのOID4VCIプラグイン</h3>

ACA-Pyの主目的はAries RFCを実装することであり、本体にはOID4VCIの実装は含まれていません。ACA-Pyには公式に認定、テストされた[プラグイン群](https://github.com/hyperledger/aries-acapy-plugins/tree/main)があり、その中の1つが[OID4VCIプラグイン](https://github.com/hyperledger/aries-acapy-plugins/tree/main/oid4vci)です。

Initial Commitは2023年12月と最近できたものです。READMEにはアーキテクチャ図や、典型的な形式（HoldeがWalletでIssuer Webアプリ上のQRコードを読み取り、WalletにVCを発行してもらう）におけるシーケンス図、Usageの説明などがあり、ドキュメントは充実しているように見えます。

<h4 id="outline_1__1_1_1">未実装 / 制限部分</h4>

現状、OID4VCIの全てが実装されているわけではありません。フローはPre-Authorized Code Flowのみ実装されています(Authorized Code Flowは未実装)。Batch Credential Issueanceなどには未対応です。

他にも、Credential Formatの部分ではLDP-VCとSD-JWTに未対応です。またVC署名のDID Methodとアルゴリズム部分はACA-Py本体から特に拡張されてはいないため、これまで通りDID Methodはdid:sovまたはdid:key、アルゴリズムはEdDSA(Ed25519)のみです。  
(DID Methodに関して、この記事では筆者自作のdid:webプラグインを使います。)

詳細はREADMEの[Not Implemented](https://github.com/hyperledger/aries-acapy-plugins/tree/main/oid4vci#not-implemented)でリスト化されています。

<h3 id="outline_1__1_2">CredoのOID4VCIパッケージ</h3>

旧AFJは、ACA-Pyと同様、Aries RFCの実装を主目的としてスタートしていますが、ACA-Pyと異なり汎用的なAgentフレームワークを目指している模様です。その中でv0.4(2023年7月リリース)からHolderの役回りとしてOID4VCIを実装しています。これはリポジトリ本体内のNPMパッケージ群の1つとして提供されています。([@aries-framework/openid4vc-client](https://www.npmjs.com/package/@aries-framework/openid4vc-client))

<h4 id="outline_1__1_2_1">未実装 / 制限部分</h4>

このCredoの最新バージョンにおける上記パッケージのコードを読むと、AuthorizedとPre-Authorized両方のフローに対応しているように見えますが、これが依存するSphereon社のライブラリ[@sphereon/oid4vci-client](https://www.npmjs.com/package/@sphereon/oid4vci-client)には現状、Pre-Authorized Code Flowにのみ対応していると書かれており、そのように認識しています。

<h4 id="outline_1__1_2_2">実装するOID4VCIのバージョンと調整</h4>

Credoが実装するOID4VCIのバージョンは明記されてはいませんが、コードを読むとDraft 8だと理解しています。(正確に言うと依存するSphereonのライブラリのバージョン(0.4.0)がDraft 8の実装です。)ACA-PyはDraft 11でありこれに合わせる必要があるため、Credoをフォークし、Draft 11を実装するSphereライブラリのバージョン(0.8.1)に適合するようCredoのパッケージを調整し、NPMにパブリッシュします。

<h5 id="outline_1__1_2_2_1">(2024/2/8追記)</h5>

開発が進むmainブランチを見ると、2/1にこのパッケージに大幅なアップデートがあった模様です。そこではこれまでのHolderだけはなく、IssuerそしてVerifier(OID4VP、SIOPv2)の実装も追加されています。また依存するSphereonのライブラリも最新のモノを利用しています。

<h3 id="outline_1__1_3">備考: 旧AFJのOWFへの移管</h3>

2023年9月の記事”[Hyperledger Aries Framework Javascript Identity Wallets Standards Push](https://www.hyperledger.org/blog/hyperledger-aries-framework-javascript-identity-wallets-standards-push)“によれば、EUDI WalletのARFへの準拠を目指していることが見受けられます。今後はOID4VCIだけでなく、OID4VC内の他の標準(OID4VP、SIOPv2)やSD-JWT、mDLへの対応が成されるのではないかと思います。（SD-JWTの実装は、次期リリース(v0.5)に含まれる模様です。)

この流れの中で2023年12月に、AFJはCredoとして開発コミュニティによりOWFに移管されました。(GitHub Issue: [Moving to the Open Wallet Foundation](https://github.com/openwallet-foundation/agent-framework-javascript/discussions/1586))

<h2 id="outline_1__2">全体像</h2>

[![](images/acapy-afj-oid4vci-ov-1-1024x804.png)](images/acapy-afj-oid4vci-ov-1.png)

<h3 id="outline_1__2_1">大まかな流れ</h3>

<ol>
<li>筆者がACA-Pyの(プラグインにより追加された)Admin API Endpointを叩き、<a class="wp-editor-md-post-content-link" href="https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html#section-10.2.3">仕様10.2.3. Credential Issuer Metadata Parameters</a>の必須プロパティであるcredentials_supportedと、VCに署名するためのDIDを作成します。</li>
<li>筆者がACA-Pyの(プラグインにより追加された)Admin API Endpointを叩き、No.1のcredentials_supportedのIDやPre-Authorized Codeなどをプロパティとする<a class="wp-editor-md-post-content-link" href="https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html#name-credential-offer">仕様4.1 Credential Offer</a>を作成します。</li>
<li>ハードコードする形で、起動したCredoにCredential Offerを読み込ませます。
<ul>
<li>実際のユースケースでの典型的な形として、Holder Wallet(モバイルアプリ)でQRコードを読む部分に該当します。</li>
</ul>
</li>
<li>Holder Agentが”{Issuer Origin}/.well-known/openid-credential-issuer”にアクセスし、Credential Issuer Metadataを取得します。</li>
<li>Holder Agentが”{Issuer Origin}/token”に対しCredential Offer内のPre-Authorized Codeを渡し、Access Token(Issuerのdid:webで署名されたJWT)とProof of Posessionの内容になるnonceを取得します。</li>
<li>Holder AgentがCredential Issuer Metadataの内容から、Proof of Posession(JWT)に署名するDIDのVerification Methodを決定します。
<ul>
<li>今回はdid:key(EdDSA/Ed25519)を作成します。</li>
</ul>
</li>
<li>Holder Agentが”{Issuer Origin}/credential”にAccess TokenとProof of Possession(Holderのdid:keyで署名されたJWT)を渡し、JWT-VC(Issuerのdid:webで署名されたJWT)を取得します。</li>
</ol>

<h3 id="outline_1__2_2">その他ポイント</h3>

<ul>
<li>全体図の通り、IssuerはAuthorization Serverを兼ねます。</li>
<li>ACA-Py(Issuer)、Credo(Holder)はローカルのコンテナ上で、それぞれPython、Node.jsプロセスとして動かします。</li>
<li>ACA-Pyはプラグイン導入により、Admin APIとDIDComm以外の3つ目のOrigin(開発ドキュメント上の<a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-acapy-plugins/tree/main/oid4vci#public-routes">Public Route</a>)を持ちます。</li>
<li>IssuerによるVCへの署名にはdid:webを使います。
<ul>
<li>拙著:<a class="wp-editor-md-post-content-link" href="/try-did-web-ldp-vc/">【Hyperledger Aries】did:webでLDP-VCの発行と検証を試す</a>で作った自作プラグインを使います。</li>
<li>この拙著同様、DID DocumentはAWSにホストします。</li>
</ul>
</li>
</ul>

<h3 id="outline_1__2_3">バージョン</h3>

それぞれ執筆時点で最新のバージョンです。

<ul>
<li>ACA-Py: 0.11.0</li>
<li>Credo: 0.4.2</li>
</ul>

<h2 id="outline_1__3">準備</h2>

<h3 id="outline_1__3_1">ACA-Py周り</h3>

<h4 id="outline_1__3_1_1">コンテナ周り</h4>

以下、Dockerfileです。  
aries-cloudagent-python/docker/Dockerfile.runをコピーし修正を加えています。  
修正部分についてコメントしています。

<pre><code class="language-dockerfile line-numbers"># aries-cloudagent-python/docker/Dockerfile.run-oid4vci
FROM python:3.9-slim-bullseye

ENV ENABLE_PTVSD 0

# Gitインストール部分追加
RUN apt-get update &amp;&amp; apt-get install -y curl &amp;&amp; apt-get install -y git &amp;&amp; apt-get clean

RUN pip install --no-cache-dir poetry

RUN mkdir -p aries_cloudagent &amp;&amp; touch aries_cloudagent/__init__.py
ADD pyproject.toml poetry.lock README.md ./
RUN mkdir -p logs &amp;&amp; chmod -R ug+rw logs

RUN poetry install -E "askar bbs"

ADD . .

# 上記拙著の自作プラグインのインストール(ローカルでビルドファイル生成)
RUN poetry add ./did_web_plugin-0.1.0-py3-none-any.whl
# OID4VCIプラグインを微調整したモノのインストール(詳細は後述)
RUN poetry add git+https://bitbucket.org/gmogshd-cto-office-ssi/aries-acapy-plugins@master#subdirectory=oid4vci

ENTRYPOINT ["/bin/bash", "-c", "poetry run aca-py \"$@\"", "--"]
</code></pre>

以下、docker-compose.ymlとenvファイルです。  
ポイントはコメントで記述しています。

<pre><code class="language-yaml line-numbers"># aries-cloudagent-python/docker/issuer/docker-compose.yml
services:
  acapy:
    build:
      context: ../..
      dockerfile: ./docker/Dockerfile.run-oid4vci
    ports:
      - "${DIDCOMM_PORT}:${DIDCOMM_PORT}"
      - "${ADMIN_API_PORT}:${ADMIN_API_PORT}"
    entrypoint: /bin/bash
    command: [
      "-c",
      # v0.11より、pipからpoetryに移行している
      "poetry run aca-py \
      start \
      --label ${LABEL} \
      --inbound-transport http '0.0.0.0' ${DIDCOMM_PORT} \
      --endpoint ${DIDCOMM_ENDPOINT} \
      --outbound-transport http \
      --admin '0.0.0.0' ${ADMIN_API_PORT} \
      --admin-insecure-mode \
      --auto-ping-connection \
      --auto-respond-messages \
      --auto-accept-invites \
      --auto-accept-requests \
      --preserve-exchange-records \
      --wallet-type askar \
      --wallet-name ${WALLET_NAME} \
      --wallet-key ${WALLET_KEY} \
      --auto-provision \
      --no-ledger \
      # 上記拙著の自作プラグイン
      --plugin did_web_plugin \
      # OID4VCIプラグイン
      --plugin oid4vci \
      # OID4VCIプラグインの構成設定
      --plugin-config-value oid4vci.host=0.0.0.0 oid4vci.port=${OID4VCI_PORT} oid4vci.endpoint=${OID4VCI_ENDPOINT} \
      --trace \
      --trace-target log \
      --trace-label oid4vci-issuer \
      --timing \
      --log-level ${LOG_LEVEL} "
    ]
    networks:
      agent_nw:
        ipv4_address: ${IP}
networks:
  agent_nw:
    external: true
</code></pre>

<pre><code class="language-env line-numbers"># aries-cloudagent-python/docker/issuer/.env
COMPOSE_PROJECT_NAME=issuer
LABEL=issuer
IP=172.19.0.3
DIDCOMM_ENDPOINT=http://172.19.0.3:8030
DIDCOMM_PORT=8030
ADMIN_API_PORT=8031
WALLET_NAME=issuer-wallet
WALLET_KEY=thisissecret
LOG_LEVEL=debug
ACAPY_VERSION=0.11.0

# OID4VCI対応
OID4VCI_PORT=8032
OID4VCI_ENDPOINT=http://172.19.0.3:8032
</code></pre>

<h4 id="outline_1__3_1_2">OID4VCIプラグインの微調整</h4>

以下の通り、OID4VCIプラグインをフォークし微調整を入れました。

<ul>
<li>did:webへの対応
<ul>
<li>VC発行にてHolderから飛んできたAccess Token(JWT)に対する一連の妥当性チェックの中で、JWTに署名したDIDメソッドのチェックをしています。これがdid:keyに限定されているため、did:webを追加します。</li>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/aries-acapy-plugins/commits/587e26825ad4e86fa1122c5bd862109c736fa7a8">コミット内容</a></li>
</ul>
</li>
<li>User Pin周りのバグ？
<ul>
<li>Access Token取得でHolderから飛んでくるリクエストの中のPinをクエリパラメーターから取得しています。しかしCredoは(仕様通り)Pinをボディに入れて来ます。ボディから取るように修正しています。</li>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/aries-acapy-plugins/commits/a002d0200ae8b8d978b0c7b1120c3000d149b410">コミット内容</a></li>
</ul>
</li>
</ul>

<h4 id="outline_1__3_1_3">ACA-Py起動後</h4>

OID4VCIプラグインを読み込んでいることを確認できました。

[![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.37.49-1024x630.png)](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.37.49.png)

またAdmin APIにOID4VCIのためのエンドポイント群ができていることも確認できました。

[![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.36.55-1024x340.png)](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2024-01-17-14.36.55.png)

<h3 id="outline_1__3_2">Credo周り</h3>

<h4 id="outline_1__3_2_1">プロジェクト / コンテナ周り</h4>

以下、今回のHolder Appのpackage.jsonです。  
@gmogshd-cto-office/credo-openid4vci-clientは@aries-framework/openid4vci-clientをカスタマイズし一時的にパブリッシュしたパッケージです。

<pre><code class="language-json line-numbers">{
  "name": "afj-oid4vci-client",
  "version": "1.0.0",
  "main": "index.js",
  "type": "module",
  "license": "MIT",
  "scripts": {
    "start": "tsc &amp;&amp; node dist/index.js",
    "format": "prettier --write .",
    "lint": "eslint ."
  },
  "dependencies": {
    "@aries-framework/core": "^0.4.2",
    "@aries-framework/node": "^0.4.2",
    "@aries-framework/askar": "^0.4.2",
    "@hyperledger/aries-askar-nodejs": "^0.2.0-dev.5",
    "@gmogshd-cto-office/credo-oid4vci-client": "0.0.10",
    "log4js": "^6.9.1"
  },
  "devDependencies": {
    "typescript": "5.3.3",
    "@tsconfig/node18": "^18.2.2",
    "eslint": "^8.56.0",
    "@typescript-eslint/eslint-plugin": "^6.19.0",
    "@typescript-eslint/parser": "^6.19.0",
    "eslint-config-prettier": "^9.1.0",
    "prettier": "^3.2.5"
  }
}
</code></pre>

Dockerfileです。

<pre><code class="language-dockerfile line-numbers">FROM ubuntu:20.04

ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update -y &amp;&amp; apt-get install -y \
    software-properties-common \
    apt-transport-https \
    curl \
    build-essential \
    git

RUN curl -fsSL https://deb.nodesource.com/setup_18.x | bash -

RUN curl -sS https://dl.yarnpkg.com/debian/pubkey.gpg | apt-key add - &amp;&amp; \
    echo "deb https://dl.yarnpkg.com/debian/ stable main" | tee /etc/apt/sources.list.d/yarn.list

RUN apt-get update -y &amp;&amp; apt-get install -y --allow-unauthenticated nodejs

RUN apt-get install -y --no-install-recommends yarn

# setup a user
RUN useradd --create-home holder
WORKDIR /home/holder

# install credo-ts
COPY package.json yarn.lock tsconfig.json ./

RUN chown -R holder ./
USER holder

RUN yarn add node-gyp &amp;&amp; yarn install --ignore-engines &amp;&amp; yarn cache clean

# invoke an agent.
COPY index.ts .
ENTRYPOINT ["npm", "start"]
</code></pre>

docker-compose.ymlです。

<pre><code class="language-yaml line-numbers">version: "3.8"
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
networks:
  agent_nw:
    external: true
</code></pre>

<h4 id="outline_1__3_2_2">Credoのoid4vci-clientパッケージのカスタマイズ</h4>

以下の通り、Credoをフォークし調整しました。

<ul>
<li>Draft 11への適合
<ul>
<li>前述の通り、Draft11に適合するように修正しました。</li>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/credo-ts-oid4vci-draft11/commits/83d264b0dfbd00f59497361bbdc2855941fc0965">コミット内容</a></li>
</ul>
</li>
<li>User Pin周りのバグ?
<ul>
<li>Pre-Authorized Code Flowを担当する関数のパラメーターにPinが無く(実装し忘れ？)、これを追加しました。</li>
<li><a class="wp-editor-md-post-content-link" href="https://bitbucket.org/gmogshd-cto-office-ssi/credo-ts-oid4vci-draft11/commits/ede046a807b859ae0969ed4b8b400fe1855f919c">コミット内容</a></li>
</ul>
</li>
</ul>

<h4 id="outline_1__3_2_3">アプリケーションコード</h4>

<pre><code class="language-ts line-numbers">// index.ts
import {
  type InitConfig,
  type KeyDidCreateOptions,
  Agent,
  VerificationMethod,
  ConsoleLogger,
  LogLevel,
} from "@aries-framework/core";
import { agentDependencies } from "@aries-framework/node";
import { AskarModule } from "@aries-framework/askar";
import { ariesAskar } from "@hyperledger/aries-askar-nodejs";
import {
  type PreAuthCodeFlowOptions,
  type ProofOfPossessionVerificationMethodResolver,
  type ProofOfPossessionVerificationMethodResolverOptions,
  OpenId4VcClientModule,
} from "@gmogshd-cto-office/credo-oid4vci-client";
import log4js from "log4js";

const logger = log4js.getLogger("app");
logger.level = log4js.levels.INFO;

const initializeHolder = async (): Promise&lt;Agent&gt; =&gt; {
  const config: InitConfig = {
    label: "oid4vci-holder-agent",
    walletConfig: {
      id: "oid4vci-holder-wallet",
      key: "testkey0000000000000000000000000",
    },
    logger: new ConsoleLogger(LogLevel.debug),
  };

  const holder = new Agent({
    config: config,
    dependencies: agentDependencies,
    modules: {
      askar: new AskarModule({
        ariesAskar,
      }),
      openId4VcClient: new OpenId4VcClientModule(),
    },
  });

  await holder.initialize();
  return holder;
};

const main = async (): Promise&lt;void&gt; =&gt; {
  const holder = await initializeHolder();

  // コールバック関数
  // JWT-VC上のsubに当たるHolder DIDとそのVerification Methodを決定する。
  // Verification MethodはProof of Possession(JWT)の署名に使われる。
  const resolver: ProofOfPossessionVerificationMethodResolver = async (
    resolverOption: ProofOfPossessionVerificationMethodResolverOptions
  ): Promise&lt;VerificationMethod&gt; =&gt; {
    // optionの内容を確認しながら、新規のDIDを作るか、既存の中から選択するかなどロジックを組み立てられる。
    // 今回はシンプルにresloverOption.keyType(今回の場合はed25519)だけを用いて、did:keyを新規作成する。

    logger.info(
      `ProofOfPossessionVerificationMethodResolverOptions: ${JSON.stringify(
        resolverOption,
        null,
        2
      )}`
    );

    const did = await holder.dids.create&lt;KeyDidCreateOptions&gt;({
      method: "key",
      options: {
        keyType: resolverOption.keyType,
      },
    });

    const { didDocument } = did.didState;
    if (didDocument &amp;&amp; didDocument.verificationMethod) {
      // TODO 今回は実質的に関係ないが、本来はauthentication(verification relationship)を返すべき
      return didDocument.verificationMethod[0];
    } else {
      throw new Error("didDocument or verificationMethod is not found.");
    }
  };

  const preAuthCodeFlowOptions: PreAuthCodeFlowOptions = {
    // ACA-Py(Issuer)で作成したCredential OfferのURLエンコードの直書き
    issuerUri:
      "openid-credential-offer://?credential_offer=%7B%22credential_issuer%22%3A%22http%3A%2F%2F172.19.0.3%3A8032%22%2C%22credentials%22%3A%5B%22PermanentResidentCredential%22%5D%2C%22grants%22%3A%7B%22urn%3Aietf%3Aparams%3Aoauth%3Agrant-type%3Apre-authorized_code%22%3A%7B%22pre-authorized_code%22%3A%22Xp03frRKPfHjKYKFMn9juA%22%2C%22user_pin_required%22%3Atrue%7D%7D%7D",
    proofOfPossessionVerificationMethodResolver: resolver,
    pin: "12345",
    verifyCredentialStatus: true,
  };

  //  Metadata、Access Token、JWT-VCの取得までを一気に行うメソッドの呼び出し
  const jwtVc =
    await holder.modules.openId4VcClient.requestCredentialUsingPreAuthorizedCode(
      preAuthCodeFlowOptions
    );

  logger.info(`jwt-vc issued: ${JSON.stringify(jwtVc, null, 2)}}`);

  // Agentへの保管の確認
  const jwtVcRetrieved = await holder.w3cCredentials.getCredentialRecordById(
    jwtVc.id
  );
  logger.info(`jwt-vc retrieved: ${JSON.stringify(jwtVcRetrieved, null, 2)}}`);
};

logger.info("start oid4vci-holder-agent");
await main();
logger.info("end oid4vci-holder-agent");
</code></pre>

以下、アプリケーションコードのポイントです。

<h4 id="outline_1__3_2_4">ポイント1: Offer URIの埋め込み</h4>

preAuthCodeFlowOptions.issuerUriに、後述するACA-Pyで作成したCredential OfferをURLエンコードして直接埋め込んでいます。スキーム(openid-credential-offer://)は、仕様の[10.1. Client Metadata](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html#name-client-metadata)部分に則って記述しましたが、今回はモバイルアプリ型のHolder WalletでQRコード読込みやDeep Linkクリックをしないため、特に何も作用しません。

<h4 id="outline_1__3_2_5">ポイント2: Holder DIDとそのVerification Method(公開鍵)の選定</h4>

コールバック関数であるproofOfPossessionVerificationMethodResolverの実装についてです。この関数はその名の通り、Access Tokenを取得した後にProof of Posession作成のために呼び出されます。

Credoの実装として、Credential Offer内のcredentials(型はstring[][], e.g. [[foo,bar], [卒業証明書], [運転免許証]])の要素ごとに、つまり**Credentialの種別(string[])ごと**に繰り返しVCの発行を要求します。

関数のパラメーター[ProofOfPossessionVerificationMethodResolverOptions](https://github.com/openwallet-foundation/credo-ts/blob/v0.4.2/packages/openid4vc-client/src/OpenId4VcClientServiceOptions.ts#L80)には、IssuerのCredential Offer内の**上記Credential種別**をキーに、Credential Issuer Metadata内の(後述する)credentials\_supported配列の1要素を抽出した結果(DIDメソッド、署名アルゴリズム、VCフォーマット)と、Holder(Credo)で対応可能なそれらの情報を突き合わせて合致した内容が入っています。 これはProof of Posessonの作成、検証においてIssuer/Holder双方が対応できるように、またVC発行後にHolderがVP作成でそれを問題なく取り扱えるようにするためだと考えます。(詳しくは、[OpenId4VcClientService#getCredentialRequestOptions(..)](https://bitbucket.org/gmogshd-cto-office-ssi/credo-ts-oid4vci-draft11/src/7fac21b1cec5b618319b487dfbe1a4e87ccb89e7/packages/openid4vc-client/src/OpenId4VcClientService.ts#lines-238)、[OpenId4VcClientService#getProofOfPossessionRequirements(..)](https://bitbucket.org/gmogshd-cto-office-ssi/credo-ts-oid4vci-draft11/src/7fac21b1cec5b618319b487dfbe1a4e87ccb89e7/packages/openid4vc-client/src/OpenId4VcClientService.ts#lines-306)をご参照ください。)

アプリケーションにはProofOfPossessionVerificationMethodResolverOptionsパラメーターの情報から、VCのsubの値に成るHolder DIDと、Proof生成のための[Verification Method](https://www.w3.org/TR/did-core/#verification-methods)(id, type, controller, 公開鍵)を決定するロジックを実装をします。

例えば、名寄せを気にするならVC発行ごとに新しい鍵を作る、または特定のcredentialType(e.g.卒業証明書)に対し、Wallet内の既存の特定のDIDを使うなどの設計ができます。今回は、シンプルにACA-Py側で対応可能なdid:key(署名アルゴリズム: EdDSA)を新規作成しています。

ここから試行に入ります。

<h2 id="outline_1__4">試行</h2>

<h3 id="outline_1__4_1">1. ACA-Py: credentials_supportedの作成</h3>

Admin APIから、Credential Issuer Metadataの必須プロパティであるcredentials\_supportedを作ります。

以下のRequest Bodyの内容について述べます。

<ul>
<li>上から4つのプロパティ(format, id, cryptographic_binding_methods_supported, cryptographic_suites_supported)は、仕様の<a class="wp-editor-md-post-content-link" href="https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html#section-10.2.3">10.2.3. Credential Issuer Metadata Parameters</a>で定義されています。</li>
<li>cryptographic_binding_methods_supportedとcryptographic_suites_supportedについてです。前述の実装状況から、Holder DIDによるProof作成(nonce署名)にACA-Pyが対応できるモノは限られており、それぞれdid:keyとEdDSAに設定しています。(Credo側でもこれらに対応しているため機能します。前述のHolderアプリコードの説明”ポイント2: Holder DIDとそのVerification Method(公開鍵)の選定”をご参照ください。)</li>
<li>format_data内の2つのプロパティは、formatが”jwt_vc_json”の場合に追加されるものです。仕様の<a class="wp-editor-md-post-content-link" href="https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html#section-e.1.1">E.1.1. VC signed as a JWT, not using JSON-LD</a>で定義されています。</li>
<li>これらの中で必須なプロパティは、formatと(format_data配下の)typesのみです。</li>
<li>記述しなかったオプションのプロパティもあります。詳細は仕様をご確認ください。</li>
<li>vc_additional_dataはOID4VCIの仕様とは直接関係ないものです。ここには発行するVC上に追加したい情報を記載します。下記の通り、VCの必須プロパティである@contextとtypeを記載しています。vc_additional_data無しではこれらの情報がVCに記載されないためです。</li>
</ul>

<pre><code class="language-json line-numbers"># request
curl -X 'POST' \
  'http://localhost:8031/oid4vci/credential-supported/create' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "format":"jwt_vc_json",
  "id":"PermanentResidentCredential",
  "cryptographic_binding_methods_supported":[
    "did:key"
  ],
  "cryptographic_suites_supported":[
    "EdDSA"
  ],
  "format_data":{
    "credentialSubject":{
      "givenName":{
        "display":[
          {
            "name":"名前"
          }
        ]
      },
      "familyName":{
        "display":[
          {
            "name":"名字"
          }
        ]
      },
      "gender":{
        "display":[
          {
            "name":"性別"
          }
        ]
      },
      "birthCountry":{
        "display":[
          {
            "name":"出身国"
          }
        ]
      },
      "birthDate":{
        "display":[
          {
            "name":"生年月日"
          }
        ]
      }
    },
    "types":[
      "PermanentResidentCredential"
    ]
  },
  "vc_additional_data": {
    "@context": [
      "https://www.w3.org/2018/credentials/v1"
    ],
    "type": [
      "VerifiableCredential",
      "PermanentResidentCredential"
    ]
  }
}'
</code></pre>

ResponseとしてACA-Py内で扱うためのsupported\_cred\_idが振られます。

<pre><code class="language-json line-numbers"># response
{
  "created_at": "2024-01-29T07:10:36.592008Z",
  "updated_at": "2024-01-29T07:10:36.592008Z",
  "supported_cred_id": "8f2e422a-228b-4428-ad42-e1105182f5af",
  "format": "jwt_vc_json",
  "identifier": "PermanentResidentCredential",
  "cryptographic_binding_methods_supported": [
    "did:key"
  ],
  "cryptographic_suites_supported": [
    "EdDSA"
  ],
  "format_data": {
    "credentialSubject": {
      "givenName": {
        "display": [
          {
            "name": "名前"
          }
        ]
      },
      "familyName": {
        "display": [
          {
            "name": "名字"
          }
        ]
      },
      "gender": {
        "display": [
          {
            "name": "性別"
          }
        ]
      },
      "birthCountry": {
        "display": [
          {
            "name": "出身国"
          }
        ]
      },
      "birthDate": {
        "display": [
          {
            "name": "生年月日"
          }
        ]
      }
    },
    "types": [
      "PermanentResidentCredential"
    ]
  },
  "vc_additional_data": {
    "@context": [
      "https://www.w3.org/2018/credentials/v1"
    ],
    "type": [
      "VerifiableCredential",
      "PermanentResidentCredential"
    ]
  }
}
</code></pre>

<h3 id="outline_1__4_2">2. ACA-Py: VCに署名するDID(did:web)の作成</h3>

Admin APIからdid:webの鍵ペアを作成し、それを手作成したDID Documentに記載してAWSにホストします。以下のdid:webの拙著の内容と同様であるため、割愛します。

[【Hyperledger Aries】did:webでLDP-VCの発行と検証を試す](/try-did-web-ldp-vc/)

<h3 id="outline_1__4_3">3. ACA-Py: Credential Offerの作成</h3>

<ul>
<li>Admin APIから、No.1、2の内容を基にしてExchange Recordを作ります。
<ul>
<li>ACA-Py内で、このExchange RecordにCredential Offer、Access Token、JWT-VCが紐付いて管理される模様です。</li>
</ul>
</li>
<li>credential_subjectプロパティにて、Claim値を設定しています。</li>
<li>Holderにメールなどで送り、WalletでCredential Offerを読み込む際にUIで入力してもらう形式が典型であろうPINコード(オプション)をここで付与します。</li>
</ul>

<pre><code class="language-json line-numbers"># request
curl -X 'POST' \
  'http://localhost:8031/oid4vci/exchange/create' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "did": "did:web:dijx0shbtuy59.cloudfront.net",
  "supported_cred_id": "8f2e422a-228b-4428-ad42-e1105182f5af",
  "verification_method": "did:web:dijx0shbtuy59.cloudfront.net#key-1",
  "pin":"12345",
  "credential_subject": {
      "givenName": "Taro",
      "familyName": "Yamada",
      "gender": "Male",
      "birthCountry": "Japan",
      "birthDate": "2020-01-01"
    }
}'
</code></pre>

Responseとして ACA-Py内でExchange Recordに対するID(exchange\_id)が振られます。

<pre><code class="language-json line-numbers"># response
{
  "state": "created",
  "created_at": "2024-01-29T07:16:13.972733Z",
  "updated_at": "2024-01-29T07:16:13.972733Z",
  "exchange_id": "53dc7b1a-3560-4c87-b348-f0308092ac51",
  "supported_cred_id": "8f2e422a-228b-4428-ad42-e1105182f5af",
  "credential_subject": {
    "givenName": "Taro",
    "familyName": "Yamada",
    "gender": "Male",
    "birthCountry": "Japan",
    "birthDate": "2020-01-01"
  },
  "verification_method": "did:web:dijx0shbtuy59.cloudfront.net#key-1",
  "pin": "12345"
}
</code></pre>

Admin APIから、上記のExchange Record IDを基に出来上がったCredential Offerを取得します。

<pre><code class="language-bash line-numbers"># request
curl -X 'GET' \
  'http://localhost:8031/oid4vci/credential-offer?exchange_id=53dc7b1a-3560-4c87-b348-f0308092ac51' \
  -H 'accept: application/json'
</code></pre>

<h5 id="outline_1__4_3_0_1">作成したCredential Offer</h5>

以下、Credential Offerです。仕様の[4.1.1. Credential Offer Parameters](https://openid.net/specs/openid-4-verifiable-credential-issuance-1_0-11.html#name-credential-offer-parameters)の通りになっていることが見て取れます。

Holderはオファー読み取り後、credential\_issuerのURLに対しCredential Issuer Metdata取得のリクエストを投げ、上記でACA-Py側で作成したcredentials\_supportedやCredential Endpoint情報を取得します。

credentials[]のPermanentResidentCredentialは上記で作成したcredentials\_supportedのIDです。

grantsプロパティには、Access Token取得のためにToken Endpointへのリクエストに含めるPre-Authorized Codeがあり、またそこに事前にHolderに（例えばメールなどで）通知したPINコードを含める必要があることを示しています。

<pre><code class="language-json line-numbers"># response
{
  "credential_issuer": "http://172.19.0.3:8032",
  "credentials": [
    "PermanentResidentCredential"
  ],
  "grants": {
    "urn:ietf:params:oauth:grant-type:pre-authorized_code": {
      "pre-authorized_code": "Xp03frRKPfHjKYKFMn9juA",
      "user_pin_required": true
    }
  }
}
</code></pre>

<h3 id="outline_1__4_4">4. Holder Agent: 起動とCredential Offerの読み込み</h3>

Holder Agentを起動します。  
上記で示した通り、No.3で作成したCredential OfferをURLエンコードしてアプリコードに埋め込み読み込ませます。(またUser Pinもハードコードしています。)

(実際のユースケースの典型例としては、QRコード、もしくはDeep LinkにしたCredential OfferをHolderにモバイルデバイスでそれを読むかクリックしてもらい、Holder Walletを起動し、その際にHolderにUser Pinの入力を求める形になると思います。)

**ここからは筆者を介すことなく、ソフトウェア間でプロトコルが進められます。**

<h3 id="outline_1__4_5">5. Holder Agent: Credential Issuer Metadataの取得</h3>

以下、ログに出力されたMetadataです。  
Authorization Server Metadataと合わさっている模様です。  
コードを読む限り、ACA-Pyの方でAuthorization Server Metadataは提供していないと思います。おそらくCredoの方でIssuer Metadataの中にauthorization\_serverプロパティがないことからACA-PyがIssuer兼Authorization Serverであると認識し、Credo側で作ったデータだと思われます。

<pre><code class="language-json line-numbers">{
  "issuer": "http://172.19.0.3:8032",
  "token_endpoint": "http://172.19.0.3:8032/token",
  "credential_endpoint": "http://172.19.0.3:8032/credential",
  "authorization_server": "http://172.19.0.3:8032",
  "authorizationServerType": "OID4VCI",
  "credentialIssuerMetadata": {
    "credential_issuer": "http://172.19.0.3:8032/",
    "credential_endpoint": "http://172.19.0.3:8032/credential",
    "credentials_supported": [
      {
        "format": "jwt_vc_json",
        "cryptographic_binding_methods_supported": ["did:key"],
        "cryptographic_suites_supported": ["EdDSA"],
        "id": "PermanentResidentCredential",
        "credentialSubject": {
          "givenName": {
            "display": [
              {
                "name": "名前"
              }
            ]
          },
          "familyName": {
            "display": [
              {
                "name": "名字"
              }
            ]
          },
          "gender": {
            "display": [
              {
                "name": "性別"
              }
            ]
          },
          "birthCountry": {
            "display": [
              {
                "name": "出身国"
              }
            ]
          },
          "birthDate": {
            "display": [
              {
                "name": "生年月日"
              }
            ]
          }
        },
        "types": ["PermanentResidentCredential"]
      }
    ]
  }
}
</code></pre>

<h3 id="outline_1__4_6">6. Holder Agent: Access Tokenのリクエストとレスポンス</h3>

オファーのpre-authorized codeとPINコードを含めて、Issuer Metadata内のToken Endpointに対してAccess Tokenとnonce取得のHTTPリクエストを投げます。

<p>以下、ログに出力された<strong>Access Token(JWT)</strong>です。</p>

<ul>
<li>Issuerのdid:webで署名されています。</li>
<li>有効期間は１日です。(ACA-Py OID4VCI Plugin内にハードコードされています)</li>
<li>payloadのidは前述のACA-Py内で管理されるExchange RecordのIDになっています。</li>
</ul>

header

<pre><code class="language-json line-numbers">{
  "typ": "JWT",
  "alg": "EdDSA",
  "kid": "did:web:dijx0shbtuy59.cloudfront.net#key-1"
}
</code></pre>

payload

<pre><code class="language-json line-numbers">{
  "id": "53dc7b1a-3560-4c87-b348-f0308092ac51",
  "exp": 1706599409.892043
}
</code></pre>

<h3 id="outline_1__4_7">7. Verification Methodの決定とProof of Possessionの作成</h3>

上記コールバック関数が動き、Proof of Possesion作成のためにJWT-VC上のsubに成るHolder DIDのVerification Methodが決定されます。

コールバック関数のパラメーターProofOfPossessionVerificationMethodResolverOptionsの今回の内容はログ出力より以下の通りです。

<pre><code class="language-json line-numbers">{
  "credentialFormat":"jwt_vc_json",
  "proofOfPossessionSignatureAlgorithm":"EdDSA",
  "supportedVerificationMethods":[
    "Ed25519VerificationKey2018",
    "Ed25519VerificationKey2020",
    "JsonWebKey2020"
  ],
  "keyType":"ed25519",
  "credentialType":[
    "PermanentResidentCredential"
  ],
  "supportsAllDidMethods":false,
  "supportedDidMethods":[
    "did:key"
  ]
}
</code></pre>

<p>以下、ログに出力された<strong>Proof of Posession(JWT)</strong>です。</p>

<ul>
<li>Holder側で新規作成したdid:keyで署名されています。</li>
<li>有効期間は10分になっています。(Sphereonのライブラリ内でハードコードされていると思います)</li>
</ul>

header

<pre><code class="language-json line-numbers">{
  "typ": "openid4vci-proof+jwt",
  "alg": "EdDSA",
  "kid": "did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW#z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW"
}
</code></pre>

payload

<pre><code class="language-json line-numbers">{
  "aud": "http://172.19.0.3:8032",
  "iat": 1706512949.937,
  "exp": 1706513609.937,
  "nonce": "Bfe0fI0TBUX2fMQLrRz4vQ"
}
</code></pre>

また以下はHolderのdid:keyのDID Documentです。

<pre><code class="language-json line-numbers">{
  "@context": [
    "https://www.w3.org/ns/did/v1",
    {
      "Ed25519VerificationKey2018": "https://w3id.org/security#Ed25519VerificationKey2018",
      "publicKeyJwk": {
        "@id": "https://w3id.org/security#publicKeyJwk",
        "@type": "@json"
      }
    }
  ],
  "id": "did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW",
  "verificationMethod": [
    {
      "id": "did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW#z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW",
      "type": "Ed25519VerificationKey2018",
      "controller": "did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW",
      "publicKeyJwk": {
        "kty": "OKP",
        "crv": "Ed25519",
        "x": "ykkDE2MBfKGyDuz5Dvjt7KtoF58qL_apDFXBau9pkWM"
      }
    }
  ],
  "authentication": [
    "did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW#z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW"
  ],
  "assertionMethod": [
    "did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW#z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW"
  ]
}
</code></pre>

<h3 id="outline_1__4_8">8. Holder Agent: JWT-VCのリクエストとレスポンス(発行)</h3>

Credential Endpointに対してHTTPリクエストを投げJWT-VCを取得します。

以下、ログに出力された**JWT-VC**です。  
payloadのvc.idがURIでないこと、またvc.credentialSubject.id、sub、issがDIDではなくDID URLとしてVerification Methodを指しているところが気になりますが、とりあえずVCの発行までを完遂できました。

header

<pre><code class="language-json line-numbers">{
  "typ": "JWT",
  "alg": "EdDSA",
  "kid": "did:web:dijx0shbtuy59.cloudfront.net#key-1"
}
</code></pre>

payload

<pre><code class="language-json line-numbers">{
  "vc":{
    "@context":[
      "https://www.w3.org/2018/credentials/v1"
    ],
    "type":[
      "VerifiableCredential",
      "PermanentResidentCredential"
    ],
    "id":"05d03459-65ca-45c4-812e-02a221d308a1",
    "issuer":"did:web:dijx0shbtuy59.cloudfront.net#key-1",
    "issuanceDate":"2024-01-29T07:23:30Z",
    "credentialSubject":{
      "givenName":"Taro",
      "familyName":"Yamada",
      "gender":"Male",
      "birthCountry":"Japan",
      "birthDate":"2020-01-01",
      "id":"did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW#z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW"
    }
  },
  "iss":"did:web:dijx0shbtuy59.cloudfront.net#key-1",
  "nbf":1706513010,
  "jti":"05d03459-65ca-45c4-812e-02a221d308a1",
  "sub":"did:key:z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW#z6Mkt4tyNA65DrACnSk45byGTZYpXag2soZMBqD1mVKEMQJW"
}
</code></pre>

<h2 id="outline_1__5">おわりに</h2>

Hyperledger Ariesは目指す姿と現状のWebの姿の間にあるギャップが比較的大きく、その分ConnectionやMediationなど従来には無い面倒なことが必要になってくると考えます。今回(4VCIのPre-Authorized Code Flowのみで、また簡略的な試行ではありますが)OID4VCのシンプルさ、支持が高まっている理由を実感できたと思います。(AriesとOID4VCの考え方の違いについての私見は、[Speaker Deck: Hyperledger Ariesの全体像、現況、アプリ開発手法について(P.63~)](https://speakerdeck.com/tkanuma/hyperledger-ariesnoquan-ti-xiang-xian-kuang-apurikai-fa-shou-fa-nituite?slide=63)で述べています。)

OID4VCのオープンソース実装しては、現状[Sphereon社](https://github.com/Sphereon-Opensource/SSI-SDK)や[walt.id社](https://github.com/walt-id/waltid-ssikit)のモノが知られていると思いますが、ACA-PyとCredoにおけるOID4VCとEUDIW ARF関連の取り込みについても追っていきたいと思います。どなたかのお役に立てたならば幸いです。
