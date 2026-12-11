---
title: 【Hyperledger Aries】Aries Cloud Agent – PythonにおけるMediation機能を試す
published: '2022-05-17'
updated: '2024-11-20'
categories:
- decentralized-identity
summary: (上のアイキャッチ画像の無断転載・流用を禁止します。) こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 この記事ではHyperledger
  Ariesの実装の1種であるACA- […]
cover: images/aries-2-eye-catch.jpg
thumbnail: images/aries-2-eye-catch-375x250.jpg
legacy_images:
  mediation-13.png: /wp-content/uploads/2022/05/mediation-13.png
  mediation-13-1024x748.png: /wp-content/uploads/2022/05/mediation-13-1024x748.png
  mediation-14.png: /wp-content/uploads/2022/05/mediation-14.png
  mediation-14-1024x266.png: /wp-content/uploads/2022/05/mediation-14-1024x266.png
  mediation-5.png: /wp-content/uploads/2022/05/mediation-5.png
  mediation-5-1024x543.png: /wp-content/uploads/2022/05/mediation-5-1024x543.png
  mediation-12.png: /wp-content/uploads/2022/05/mediation-12.png
  mediation-12-1024x150.png: /wp-content/uploads/2022/05/mediation-12-1024x150.png
  mediation-15.png: /wp-content/uploads/2022/05/mediation-15.png
  mediation-15-1024x86.png: /wp-content/uploads/2022/05/mediation-15-1024x86.png
  mediation-16.png: /wp-content/uploads/2022/05/mediation-16.png
  mediation-16-1024x328.png: /wp-content/uploads/2022/05/mediation-16-1024x328.png
  mediation-17.png: /wp-content/uploads/2022/05/mediation-17.png
  mediation-17-1024x71.png: /wp-content/uploads/2022/05/mediation-17-1024x71.png
  mediation-18.png: /wp-content/uploads/2022/05/mediation-18.png
  mediation-18-1024x46.png: /wp-content/uploads/2022/05/mediation-18-1024x46.png
  aries-2-eye-catch.jpg: /wp-content/uploads/2022/05/aries-2-eye-catch.jpg
  aries-2-eye-catch-375x250.jpg: /wp-content/uploads/2022/05/aries-2-eye-catch-375x250.jpg
---

(上のアイキャッチ画像の無断転載・流用を禁止します。)

---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma "@t_kanuma")です。

この記事ではHyperledger Ariesの実装の1種である[ACA-Py(Aries Cloud Agent – Python)](https://github.com/hyperledger/aries-cloudagent-python)が持つ[Mediation機能](https://github.com/hyperledger/aries-cloudagent-python/blob/main/Mediation.md)を試します。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 前提</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Mediation</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> なぜMediatorは必要なのか？ その1</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> なぜMediatorは必要なのか？ その2</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 備考: Pull型でのメッセージ取得</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 参考情報1</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> 参考情報2</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 検証</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 検証事項</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 1. メッセージフロー図の”Arrange for Mediation with the Mediator”部分</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> (1) Mediator(ACA-Py)の起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> (2) Alice(ACA-Py)の起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_3"><span class="outline__number">3.2.3</span> (3) Alice – Mediator間でのConnectionの生成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_4"><span class="outline__number">3.2.4</span> (4) AliceからMediatorへMediationの依頼</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 2. メッセージフロー図の”Create a Mediated Connection – Invitation”部分</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> (1) Alice側でBob向けの”Out-Of-Band” Invitationの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2"><span class="outline__number">3.3.2</span> (2) AliceからMediatorへのKeyListの更新</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> 3. メッセージフロー図の”Create a Mediated Connection – Connection Request / Connection Response”部分</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_1"><span class="outline__number">3.4.1</span> (1) Bob(ACA-Py)の起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_2"><span class="outline__number">3.4.2</span> (2) Bob側で上記Invitationの受容</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_3"><span class="outline__number">3.4.3</span> (3) AliceからMediatorへのKeyListの更新</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4_4"><span class="outline__number">3.4.4</span> (4) BobからAliceへのメッセージの送信</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> 4. Aliceがオフラインの際にMediatorがメッセージをキューイングすること</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_1"><span class="outline__number">3.5.1</span> (1) Aliceのコンテナの停止</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_2"><span class="outline__number">3.5.2</span> (2) BobからAliceへのメッセージ送信</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_3"><span class="outline__number">3.5.3</span> (3) Mediatorがキューイングすることの確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_4"><span class="outline__number">3.5.4</span> (3) Aliceのコンテナの再起動</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_5"><span class="outline__number">3.5.5</span> (4) キューイングされていたメッセージの送受信確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5_6"><span class="outline__number">3.5.6</span> 備考: Mediatorコンテナの再起動とメッセージの消失</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">前提</h2>

Hyperledger AriesおよびACA-Pyについての詳細は省きますが、端的にいうとACA-PyはDockerコンテナ上のPythonプロセスです。詳細は拙著ではありますが、以下の記事をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[前編]</a> (a)</li>
<li><a class="wp-editor-md-post-content-link" href="/ssi-poc-agify-latter/" title="SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]">SSI/VCモデルとHyperledger Indy/Ariesを使ったシステム構築実証[後編]</a> (b)</li>
</ul>

また当記事ではローカルに環境を構築します。  
以下の拙著の内容を前提にしていますので軽く目を通した上でお進みください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/dev-env-4-indy-aries-with-docker/" title="DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する">DockerとHyperledger Indy/AriesでSSIシステムのローカル開発環境を構築する</a> (c)</li>
</ul>

利用するOSSのバージョンはこの拙著と同様です。

<ul>
<li>ACA-Py: 0.7.3</li>
<li>von-network: 1.7.2</li>
</ul>

<h2 id="outline_1__2">Mediation</h2>

<h3 id="outline_1__2_1">なぜMediatorは必要なのか？ その1</h3>

Indy/Ariesの世界では、Issuer、HolderおよびVerifierはP2Pで通信をします。IssuerとVerifierが企業の場合、クラウドにエージェントを配備するのが一般的な形だと考えますが、この場合インターネット上でアクセス可能なIP（言い換えればエンドポイント）を持てます。しかし、一般的に個人であるHolderが使うモバイルアプリ型のエージェントはエンドポイントを持てません。これではIssuer/Verifier -> Holder方向へのDIDCommメッセージ送信ができません。双方向で通信するにはWebSocketを使えますが、その状態に持っていくためにHolderエージェントはオンライン復帰時にDIDCommのConnectionを持つ全てのIssuer/VerifierとWebSocketを張る事態なってしまいます。しかし実際、全てのIssuer/Veriferと常時でメッセージを送受信するケースは考えにくく、その状態に持っていくのはかなりの無駄が生まれ非効率です。そこで**Mediator**の出番です。

<p>Mediatorはクラウド側に配備されエンドポイントを持ち、Issuer/VerifierからHolderへの通信の中継を行えるエージェントです。ポイントとして、<strong>Holderがオフライン状態で通信不可の際はフォワードするメッセージをキューイングし、定期的にHolderに再送信を試みる仕組みを持ちます。</strong>Mediatorを介すことでIssuer/VerifierはHolderのオンライン状態に依存せずに自分の仕事に集中することができるわけです。Holderもオンライン復帰時に関係する全てのIssuer/Verifierではなく、MediatorのみWebSocketを張れば良いわけです。</p>

ACA-PyはMediatorとして起動することができます。ACA-Pyによる1Mediatorは複数のコネクションを持つことが可能で、つまりは複数のHolderに対応することができます。

（なおHolderからIssuer/Verifierへの通信についてですが、Issuer/Verifierは通常エンドポイントを持つため、Holderからは直接アクセスするのが基本系です。）

[![](images/mediation-13-1024x748.png)](images/mediation-13.png)

<h3 id="outline_1__2_2">なぜMediatorは必要なのか？ その2</h3>

[W3CのDecentralized Identifiers (DIDs) v1.0の10.6 Service Privacy](https://www.w3.org/TR/did-core/#service-privacy "W3CのDecentralized Identifiers (DIDs) v1.0の10.6 Service Privacy")に、Mediatorが登場します。  
それによれば、複数のVerifierが結託して起こるHolderの名寄せ(correlation)を防ぐ、つまりはHolderのプライバシー保護の手段の1つとして、Mediatorが有効だとあります。具体的には、HolderのDID Document内のService Endpointがいつも固定だと、それがHolderを特定するキーになり得るが、多数が利用するMediatorのEndpointを通すことで、それを防げるという理屈です。(ただしこれはHolderがEndpointを持てるCloud Agentの場合の話だと考えます。)

<h3 id="outline_1__2_3">備考: Pull型でのメッセージ取得</h3>

<p>ACA-PyはDIDComm配下のトランスポートとしてHTTPとWebSocketを実装しており、Mediationのおいてはどちらかを使い、Holderに対し<strong>Push型(Implicit Pickup)</strong>でメッセージをフォワードするのがデフォルト実装です。これに加えて、以下のプラグインを使うことでHolderからPull型(Explicit Pickup)でメッセージを取得する手法も取れる模様です。</p>

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/tree/main/features/0685-pickup-v2">Aries RFC Pickup v2</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/Indicio-tech/acapy-plugin-pickup">acapy-plugin-pickup</a></li>
</ul>

<h3 id="outline_1__2_4">参考情報1</h3>

Mediationやそれに付随する、より深い情報については以下をご参照ください。

<ol>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python/blob/main/Mediation.md#mediator-message-flow-overview">[ACA-Py公式Doc] Mediatorが介在する場合のコネクション生成からメッセージングまでのシーケンス図</a>
<ul>
<li>下記No.3のプロトコルに則っています。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/concepts/0046-mediators-and-relays/README.md">[Aries RFC] 0046: Mediators and Relays</a>
<ul>
<li>Mediationのコンセプトの説明です。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0211-route-coordination/README.md">[Aries RFC] 0211: Mediator Coordination Protocol</a>
<ul>
<li>コンセプトを具体化したMediationのプロトコル仕様です。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/features/0160-connection-protocol/README.md">[Aries RFC]  0160: Connection Protocol</a>
<ul>
<li>コネクション生成のプロトコル仕様です。</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/tree/main/features/0019-encryption-envelope">[Aries RFC]0019: Encryption Envelope</a>
<ul>
<li>DIDComm v1メッセージの具体的な構造について述べています。</li>
</ul>
</li>
</ol>

<h3 id="outline_1__2_5">参考情報2</h3>

筆者がDIF Japan Monthly Syncで登壇した際にMediatorについて述べています。以下、資料です。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://speakerdeck.com/tkanuma/hyperledger-ariesnoquan-ti-xiang-xian-kuang-apurikai-fa-shou-fa-nituite?slide=37">Hyperledger Ariesの全体像、現況、アプリ開発手法について(Slide No.37~46)</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://speakerdeck.com/tkanuma/web5no-qian-i-quan-ti-xiang?slide=35">Web5の(浅い)全体像(Slide No.35)</a></li>
</ul>

<h2 id="outline_1__3">検証</h2>

<h3 id="outline_1__3_1">検証事項</h3>

<ol>
<li><strong>任意の役割を持つACA-Pyを2つ(Alice、Bobとします）と、Alice専用のMediator(ACA-Py)を1つ建てます。中間にMediatorを配置して、AliceとBobの間でメッセージの送受信ができることを確認します。</strong></li>
<li><strong>Aliceがオフラインになった時に、MediatorがBobからのメッセージをキューイングし、定期的に再送信を試みることを確認します。またAliceがオンラインに復帰した際にキューイングされていたメッセージが送信されることを確認します。</strong></li>
</ol>

[![](images/mediation-14-1024x266.png)](images/mediation-14.png)

自身のMediatorが存在するAliceはいわばHolder的な位置付けであり、一方BobはIssuer/Verifier的な位置付けと言えると思います。

ここから前述の参考情報No.1[メッセージフロー図](https://github.com/hyperledger/aries-cloudagent-python/blob/main/Mediation.md#mediator-message-flow-overview)に従って進めます。

それでは、検証を始めます。

<h3 id="outline_1__3_2">1. メッセージフロー図の”Arrange for Mediation with the Mediator”部分</h3>

<h4 id="outline_1__3_2_1">(1) Mediator(ACA-Py)の起動</h4>

起動の実装方式については、前述の拙著(c)に倣います。  
docker-compose.ymlにおける起動パラメータの差異は以下の通りです。

<ul>
<li>“seed”を外し、代わりに”wallet-local-did”を追加します。MediatorはIssuerと違いIndy Ledger上にPublic DIDを持たないことが理由です。</li>
<li>“open-mediation”を追加します。</li>
</ul>

<h4 id="outline_1__3_2_2">(2) Alice(ACA-Py)の起動</h4>

割愛します。詳細は前述の拙著(c)をご参照ください。  
上記(1)のdocker-compose.yml上に、新しいServiceとしてこのACA-Pyを追加するか、もしくは別のdocker-compose.ymlを作るなどで対応できます。上記(1)のコンテナと同じネットワークを指定します。

<h4 id="outline_1__3_2_3">(3) Alice – Mediator間でのConnectionの生成</h4>

AliceとMediatorの間に通常通りにコネクションを張ります。  
Mediator側でInvitationを作成するためのAdmin API Endpointを叩きます。

（備考として、何かしらのサービス/システムのプロダクション環境におけるInvitationの使い回しについて述べます。各HolderはAgentとしてスマホアプリを使うことを考えると、開発側で事前にアプリ内にMediatorのInvitationを埋め込んでおき、Holderがインストール後の起動時にそれを読み込むことで、Mediatorとのコネクションを自動で張れるようにするのが定石になると思います。その前提ではHolderごとにInvitationを新たに作るのは困難になるわけですが、 **ACA-Pyでは1つのInvitationを基に複数のHolderに対するコネクションを作ることが可能です。具体的なやり方としては、/connections/create-invitationを呼び出しInvitationを作成する際、クエリパラメータにてmulti\_use=trueを設定します。**）

<pre><code class="language-bash line-numbers"># Request
curl -X 'POST' \
  'http://localhost:8031/connections/create-invitation' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "my_label": "Mediator",
  "service_endpoint": "http://172.19.0.3:8030"
}'

# Response
{
  "connection_id": "97f23d8a-2377-43b4-8d88-a660459e7792",
  "invitation": {
    "@type": "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/connections/1.0/invitation",
    "@id": "b9ac7d52-6a0b-4b95-ba94-2099886e7d0f",
    "serviceEndpoint": "http://172.19.0.3:8030",
    "label": "Mediator",
    "recipientKeys": [
      "6HHTAmfp2LaXcUB4zKDgF7QjTjDZa2fCMKz1ZBTkNU5d"
    ]
  },
  "invitation_url": "http://172.19.0.3:8030?c_i=eyJAdHlwZSI6ICJkaWQ6c292OkJ6Q2JzTlloTXJqSGlxWkRUVUFTSGc7c3BlYy9jb25uZWN0aW9ucy8xLjAvaW52aXRhdGlvbiIsICJAaWQiOiAiYjlhYzdkNTItNmEwYi00Yjk1LWJhOTQtMjA5OTg4NmU3ZDBmIiwgInNlcnZpY2VFbmRwb2ludCI6ICJodHRwOi8vMTcyLjE5LjAuMzo4MDMwIiwgImxhYmVsIjogIk1lZGlhdG9yIiwgInJlY2lwaWVudEtleXMiOiBbIjZISFRBbWZwMkxhWGNVQjR6S0RnRjdRalRqRFphMmZDTUt6MVpCVGtOVTVkIl19"
}
</code></pre>

Alice側でInvitationを受容します。

<pre><code class="language-bash line-numbers"># Request
curl -X 'POST' \
  'http://localhost:8041/connections/receive-invitation' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
    "@type": "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/connections/1.0/invitation",
    "@id": "b9ac7d52-6a0b-4b95-ba94-2099886e7d0f",
    "serviceEndpoint": "http://172.19.0.3:8030",
    "label": "Mediator",
    "recipientKeys": [
      "6HHTAmfp2LaXcUB4zKDgF7QjTjDZa2fCMKz1ZBTkNU5d"
    ]
  }

# Response
{
  "request_id": "66991a9d-b3e4-4e87-955f-dc8b7f56119f",
  "invitation_msg_id": "b9ac7d52-6a0b-4b95-ba94-2099886e7d0f",
  "created_at": "2022-05-13T04:51:10.283873Z",
  "invitation_key": "6HHTAmfp2LaXcUB4zKDgF7QjTjDZa2fCMKz1ZBTkNU5d",
  "accept": "auto",
  "invitation_mode": "once",
  "rfc23_state": "request-sent",
  "their_label": "Mediator",
  "their_role": "inviter",
  "my_did": "Y1s1EMLV6LThNDBAWoxGeZ",
  "updated_at": "2022-05-13T04:51:10.368495Z",
  "connection_id": "db812765-c678-4cbe-92ba-af27266c8056",
  "routing_state": "none",
  "state": "request",
  "connection_protocol": "connections/1.0"
}
</code></pre>

（docker-compose.ymlにて、Connectionを張るプロトコルを自動で進める設定にしているため、微小な時間経過で接続状態がActiveに変わり、Connectionが確立されます。）

<h4 id="outline_1__3_2_4">(4) AliceからMediatorへMediationの依頼</h4>

ACA-PyのAdmin APIには以下のMediationのための(Endpoint + HTTPメソッド)の組み合わせが用意されています。  
[![](images/mediation-5-1024x543.png)](images/mediation-5.png)

まず、この中の”POST /mediation/request/{connection\_id}”を使い、AliceからMediatorへ、Mediationを行ってくれることの（つまり、自身のMediatorになってくれることの）依頼をします。

<pre><code class="language-bash line-numbers"># Reques
curl -X 'POST' \
  'http://localhost:8041/mediation/request/db812765-c678-4cbe-92ba-af27266c8056' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
}'

# Response
{
  "created_at": "2022-05-13T04:52:14.845578Z",
  "routing_keys": [],
  "role": "client",
  "updated_at": "2022-05-13T04:52:14.845578Z",
  "connection_id": "db812765-c678-4cbe-92ba-af27266c8056",
  "mediation_id": "5bd4d650-55ff-4844-8a92-3f103de25490",
  "state": "request"
}
</code></pre>

リクエストが成功して、新たにMedition IDを取得できました。

上記でMediatorの起動パラメーターには”open-mediation”を含めていました。  
[公式Doc](https://github.com/hyperledger/aries-cloudagent-python/blob/main/Mediation.md#command-line-arguments)に記載の通り、このパラメータを付与すると”open”というだけあってMediationリクエストに対し、ACA-Pyはそれを自動的に許可します。このパラメータを付与しないで起動した場合は、Mediationリクエストに対し、Endpoint”/mediation/requests/{mediation\_id}/grant”を明示的に叩くことで、自身が相手にとってのMediatorになることを許可します。

Alice側のMediationの内容を改めて確認してみます。

<pre><code class="language-bash line-numbers"># Request
curl -X 'GET' \
  'http://localhost:8041/mediation/requests' \
  -H 'accept: application/json'

# Response
{
  "results": [
    {
      # MediatorのEndpoint情報
      "endpoint": "http://172.19.0.3:8030",
      "created_at": "2022-05-13T04:52:14.845578Z",
      "routing_keys": [
        # BobとMediator間でのDIDCommメッセージ作成のためのMediatorの公開鍵
        "DvDuNdzA7fW92rxvSvrPEPM7YwPYpzLxTVeiznMPWNoR"
      ],
      "role": "client",
      "updated_at": "2022-05-13T04:52:15.253387Z",
      "connection_id": "db812765-c678-4cbe-92ba-af27266c8056",
      "mediation_id": "5bd4d650-55ff-4844-8a92-3f103de25490",
      "state": "granted"
    }
  ]
}
</code></pre>

状態がgrantedに変わっていることがわかります。またroleがclientに設定されています。

Mediator側のMediationの内容を確認します。

<pre><code class="language-bash line-numbers"># Request
curl -X 'GET' \
  'http://localhost:8031/mediation/requests' \
  -H 'accept: application/json'

# Response
{
  "results": [
    {
      "role": "server",
      "updated_at": "2022-05-13T04:52:15.109426Z",
      "routing_keys": [],
      "mediation_id": "b2792ca4-3b03-43ce-b624-654721850fa4",
      "connection_id": "97f23d8a-2377-43b4-8d88-a660459e7792",
      "state": "granted",
      "created_at": "2022-05-13T04:52:14.996515Z"
    }
  ]
}
</code></pre>

状態がgrantedに、roleがserverになっていることがわかります。

<h3 id="outline_1__3_3">2. メッセージフロー図の”Create a Mediated Connection – Invitation”部分</h3>

<h4 id="outline_1__3_3_1">(1) Alice側でBob向けの”Out-Of-Band” Invitationの作成</h4>

ポイントとして、メッセージフロー図の通りAdmin APIのOut-of-Bandパス配下のEndpointを使います。Out-of-Bandについては、このAries RFCをご参照ください。[Aries RFC 0434: Out-of-Band Protocols](https://github.com/hyperledger/aries-rfcs/tree/2da7fc4ee043effa3a9960150e7ba8c9a4628b68/features/0434-outofband)  
またOut-of-Bandにインクルードされている実際のDID交換の仕様はDID Exchange Protocol 1.0に則っています。

<pre><code class="language-bash line-numbers"># Request
curl -X 'POST' \
  'http://localhost:8041/out-of-band/create-invitation' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "alias": "Alice",
  "handshake_protocols": [
    "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/didexchange/1.0"
  ],
  "mediation_id": "5bd4d650-55ff-4844-8a92-3f103de25490",
  "my_label": "Invitation to Bob",
  "use_public_did": false
}'

# Response
{
  "invi_msg_id": "58b7977f-fac1-4272-adee-80ed67f1904e",
  "trace": false,
  "invitation": {
    "@type": "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/out-of-band/1.0/invitation",
    "@id": "58b7977f-fac1-4272-adee-80ed67f1904e",
    "services": [
      {
        "id": "#inline",
        "type": "did-communication",
        "recipientKeys": [
          # Bobに送る
          # BobとAlice間でのDIDCommメッセージ作成のためのAliceのDID
          "did:key:z6Mkk6jEk9usvfcavtxYvCdS7KDbnEnzCaYYWfTphNrk5Vtf"
        ],
        "routingKeys": [
         # Bobに送る
         # BobとMediator間でのDIDCommメッセージ作成のためのMediatorのDID
         # おそらく前述の"DvDuNdzA7fW92rxvSvrPEPM7YwPYpzLxTVeiznMPWNoR"をdid:keyに変換したもの
          "did:key:z6MksNUwxtEbTCzc9Mod8VpE5Uu7NWfQEsbK9WZeq4KQRbao"
        ],
        #  MediatorのEndpoint 
        "serviceEndpoint": "http://172.19.0.3:8030"
      }
    ],
    "label": "Invitation to Bob",
    "handshake_protocols": [
      "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/didexchange/1.0"
    ]
  },
  "invitation_url": "http://172.19.0.3:8030?oob=eyJAdHlwZSI6ICJkaWQ6c292OkJ6Q2JzTlloTXJqSGlxWkRUVUFTSGc7c3BlYy9vdXQtb2YtYmFuZC8xLjAvaW52aXRhdGlvbiIsICJAaWQiOiAiNThiNzk3N2YtZmFjMS00MjcyLWFkZWUtODBlZDY3ZjE5MDRlIiwgInNlcnZpY2VzIjogW3siaWQiOiAiI2lubGluZSIsICJ0eXBlIjogImRpZC1jb21tdW5pY2F0aW9uIiwgInJlY2lwaWVudEtleXMiOiBbImRpZDprZXk6ejZNa2s2akVrOXVzdmZjYXZ0eFl2Q2RTN0tEYm5FbnpDYVlZV2ZUcGhOcms1VnRmIl0sICJyb3V0aW5nS2V5cyI6IFsiZGlkOmtleTp6Nk1rc05Vd3h0RWJUQ3pjOU1vZDhWcEU1VXU3TldmUUVzYks5V1plcTRLUVJiYW8iXSwgInNlcnZpY2VFbmRwb2ludCI6ICJodHRwOi8vMTcyLjE5LjAuMzo4MDMwIn1dLCAibGFiZWwiOiAiSW52aXRhdGlvbiB0byBCb2IiLCAiaGFuZHNoYWtlX3Byb3RvY29scyI6IFsiZGlkOnNvdjpCekNic05ZaE1yakhpcVpEVFVBU0hnO3NwZWMvZGlkZXhjaGFuZ2UvMS4wIl19",
  "state": "initial"
}
</code></pre>

Invitationの内容を確認すると、serviceEndpointにはAliceではなく、MediatorのEndpointが指定されています。これはBobが直接に接続するのはAliceではなくMediatorのためです。

<h4 id="outline_1__3_3_2">(2) AliceからMediatorへのKeyListの更新</h4>

メッセージフロー図でのNo.6の部分です。  
上記”(1) Alice側でBob向けの”Out-Of-Band” Invitationの作成”におけるrecipientKeysの内容をMediatorに通知し、Mediator上のKeyList(どの鍵がどのコネクションに対応するかのリスト)にそれを追加します。これにより、BobからのDIDCommメッセージのtoプロパティからそれをAliceにフォワードすることがわかるようになります。

この部分はInvitationを作成した際にACA-Py内部で自動で処理される様です。  
Alice側でKeylistを取得すると、生成されたRecipient Keyが登録されていることがわかります。

<pre><code class="language-bash line-numbers"># Request
curl -X 'GET' \
  'http://localhost:8041/mediation/keylists?role=client' \
  -H 'accept: application/json'

# Response
{
  "results": [
    {
      "created_at": "2022-05-13T04:55:17.607946Z",
      "role": "client",
      "updated_at": "2022-05-13T04:55:17.607946Z",
      "connection_id": "db812765-c678-4cbe-92ba-af27266c8056",
      # おそらく前述の"did:key:z6Mkk6jEk9usvfcavtxYvCdS7KDbnEnzCaYYWfTphNrk5Vtf"のIndyにおける鍵のエンコード表現
      "recipient_key": "6eUC9ufSb887pQ7rEdfbGDfbxfX8nhJBpeYts6tjAH7H",
      "record_id": "42261e9c-a538-40c1-824e-1350a13b812e"
    }
  ]
}
</code></pre>

Mediation側でも取得しても同様です。

<pre><code class="language-bash line-numbers"># Request
curl -X 'GET' \
  'http://localhost:8031/mediation/keylists?role=server' \
  -H 'accept: application/json'

# Response
{
  "results": [
    {
      "role": "server",
      "updated_at": "2022-05-13T04:55:17.516816Z",
      "connection_id": "97f23d8a-2377-43b4-8d88-a660459e7792",
      "recipient_key": "6eUC9ufSb887pQ7rEdfbGDfbxfX8nhJBpeYts6tjAH7H",
      "record_id": "adeb93cd-ff2f-48b4-afcd-adfe611a0ef9",
      "created_at": "2022-05-13T04:55:17.516816Z"
    }
  ]
}
</code></pre>

<h3 id="outline_1__3_4">3. メッセージフロー図の”Create a Mediated Connection – Connection Request / Connection Response”部分</h3>

<h4 id="outline_1__3_4_1">(1) Bob(ACA-Py)の起動</h4>

詳細は割愛します。

<h4 id="outline_1__3_4_2">(2) Bob側で上記Invitationの受容</h4>

ここでもout-of-bandパスのEndpointを叩きます。

<pre><code class="language-bash line-numbers"># リクエスト
curl -X 'POST' \
  'http://localhost:8051/out-of-band/receive-invitation' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
    "@type": "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/out-of-band/1.0/invitation",
    "@id": "58b7977f-fac1-4272-adee-80ed67f1904e",
    "services": [
      {
        "id": "#inline",
        "type": "did-communication",
        "recipientKeys": [
          "did:key:z6Mkk6jEk9usvfcavtxYvCdS7KDbnEnzCaYYWfTphNrk5Vtf"
        ],
        "routingKeys": [
          "did:key:z6MksNUwxtEbTCzc9Mod8VpE5Uu7NWfQEsbK9WZeq4KQRbao"
        ],
        "serviceEndpoint": "http://172.19.0.3:8030"
      }
    ],
    "label": "Invitation to Bob",
    "handshake_protocols": [
      "did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/didexchange/1.0"
    ]
  }'


# レスポンス
{
  "request_id": "9bc1f542-2b69-4c82-b2b5-233f3919b9f9",
  "invitation_msg_id": "58b7977f-fac1-4272-adee-80ed67f1904e",
  "accept": "auto",
  "their_label": "Invitation to Bob",
  "state": "request",
  "rfc23_state": "request-sent",
  "connection_protocol": "didexchange/1.0",
   # おそらく前述の"did:key:z6Mkk6jEk9usvfcavtxYvCdS7KDbnEnzCaYYWfTphNrk5Vtf"のIndyにおける鍵のエンコード表現
  "invitation_key": "6eUC9ufSb887pQ7rEdfbGDfbxfX8nhJBpeYts6tjAH7H",
  "invitation_mode": "once",
  "connection_id": "4fee31b2-0391-4d53-af9f-d5a0fda3376d",
  "routing_state": "none",
  "my_did": "XVYpbtfYku7eDhMf9CuJCE",
  "their_role": "inviter",
  "created_at": "2022-05-13T04:58:36.455887Z",
  "updated_at": "2022-05-13T04:58:36.658594Z"
}
</code></pre>

2-(2)でMediatorに更新通知した鍵が”Invitation\_key”に入っていることが確認できます。

（docker-compose.ymlにて、Connectionを張るプロトコルを自動で進める設定にしているため、微小な時間経過で接続状態がActiveに変わり、Connectionが確立されます。）

<h4 id="outline_1__3_4_3">(3) AliceからMediatorへのKeyListの更新</h4>

メッセージフロー図でのNo.14の部分です。上記(2)でメッセージフロー図の通りAliceとBobは今後のDIDComm通信に使う互いのPairwise DIDを交換済みです。この今後の通信のためのAliceのPairwise DIDは、前述のDID Exchangeために使ったPairwise DID(did: key:z6Mkk6jEk9usvfcavtxYvCdS7KDbnEnzCaYYWfTphNrk5Vtf/6eUC9ufSb887pQ7rEdfbGDfbxfX8nhJBpeYts6tjAH7H)とは別物です。そこでAliceは再度、Mediatorが正しくルーティングできるよう、今後の通信のための新しいPairwise DIDをMediatorのKey Listに追加します。

<pre><code class="language-bash line-numbers"># Alice側 KeyLists
{
  "results": [
    {
      "created_at": "2022-05-13T04:58:37.651408Z",
      "role": "client",
      "updated_at": "2022-05-13T04:58:37.651408Z",
      "connection_id": "db812765-c678-4cbe-92ba-af27266c8056",
      "recipient_key": "9SH2WtjGFGX9NtfWhx9nVBuztKBwTxXStJPZJvTEJTUs",
      "record_id": "fe652345-5e34-4dd2-854e-9403122728b5"
    }
  ]
}
</code></pre>

<pre><code class="language-bash line-numbers"># Mediator側 Keylists
{
  "results": [
    {
      "role": "server",
      "updated_at": "2022-05-13T04:58:37.560015Z",
      "connection_id": "97f23d8a-2377-43b4-8d88-a660459e7792",
      "recipient_key": "9SH2WtjGFGX9NtfWhx9nVBuztKBwTxXStJPZJvTEJTUs",
      "record_id": "b7be5d29-a1fb-4a09-a0b8-c73ea9adec14",
      "created_at": "2022-05-13T04:58:37.560015Z"
    }
  ]
}
</code></pre>

Alice、Mediator両方のRecipient Keyが更新されていることがわかります。

<h4 id="outline_1__3_4_4">(4) BobからAliceへのメッセージの送信</h4>

<pre><code class="language-bash line-numbers"># Request
curl -X 'POST' \
  'http://localhost:8051/connections/4fee31b2-0391-4d53-af9f-d5a0fda3376d/send-message' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "content": "Hello,  Alice"
}'
</code></pre>

以下に示すように、AliceのACA-Pyのログからメッセージを受信したことを確認できました。  
[![](images/mediation-12-1024x150.png)](images/mediation-12.png)

**重要なポイントとして、メッセージがMediatorを介して送信されたことを、Mediatorのログから確認します。以下はBobからMediatorへ送信されたメッセージです。**（base64URLエンコードされている部分はわかりやすいよう、デコードした形で記述しています。）

<pre><code class="language-json line-numbers">{
   "message":{
      "@type":"did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/routing/1.0/forward",
      "@id":"6de70199-a7ca-4b92-812e-9b63671e56f4",
      // AliceのPairwise DID
      "to":"9SH2WtjGFGX9NtfWhx9nVBuztKBwTxXStJPZJvTEJTUs",
      "msg":{
         "protected":{
            "enc":"xchacha20poly1305_ietf",
            "typ":"JWM/1.0",
            "alg":"Authcrypt",
            "recipients":[
               {
                  "encrypted_key":"uxYWJHButIW_K5c-XxyM86BHFzxuqyDU4lKP8LQ42DGVZjDH1x_He7hhmXOVSREL",
                  "header":{
                     // AliceのPairwise DID
                     "kid":"9SH2WtjGFGX9NtfWhx9nVBuztKBwTxXStJPZJvTEJTUs",
                     "iv":"d6bxxufXuX_ohS2BR1W2RPlUdbbLZaXy",
                     "sender":"cGS3VLTWjZgERdSS8J0xM5gpqYpmj6kkpbRKCEM4lhXt5NE_-pe1BGEq4arLZcuBevsyS05inP79abgWNIs5WZMkKhR_SsRnSLqn8Ug-iQXakm60uu8GEhuxsQY="
                  }
               }
            ]
         },
         "iv":"1XImsGVoDfMJHDBO",
         "ciphertext":"nz5NOHR9FsNIuRsSPt7eKuWz2VUTwdqaJ7i8AHKUjKPrOa7l2uEr6KG-cgQV1RqMnbARe0L6jpeV3sN4WRx2e9EjdzTiCxbR_mk0vbTmm2iK6WTp9v96YClU3p3I2mD4BSGseT_zE1WUwsN3MwQOOyVs7jz07XU_g9UcBrAIkzI9qp1oo9BbpJhBtLHSYyb5zssCnmgLJVBx4_yCRbzDHRJt1Q8YLtzCWoOQDrwmGuFwK4kBkpa41bTyVrW0guN",
         "tag":"x7kJBPhHGSYkQDb4Cb0Z_g=="
      }
   },
    // MediatorのPairwise DID
   "recipient_verkey":"DvDuNdzA7fW92rxvSvrPEPM7YwPYpzLxTVeiznMPWNoR"
}
</code></pre>

上記の[参考資料No.5](https://github.com/hyperledger/aries-rfcs/tree/main/features/0019-encryption-envelope#pack-output-format-authcrypt-mode)からmessageオブジェクト内部のmsgオブジェクトのフォーマットは、以下の通りです。

<pre><code class="language-json line-numbers"> "msg": {
        "protected": "b64URLencoded({
            "enc": "xchachapoly1305_ietf",
            "typ": "JWM/1.0",
            "alg": "Authcrypt",
            "recipients": [
                {
                  "encrypted_key": base64URLencode(libsodium.crypto_box(my_key, their_vk, cek, cek_iv))
                    "header": {
                        "kid": base58encode(recipient_verkey),
                        "sender": base64URLencode(libsodium.crypto_box_seal(their_vk, base58encode(sender_vk)),
                        "iv" : base64URLencode(cek_iv)
                    }
                },
            ],
          })",
        "iv": &lt;b64URLencode(iv)&gt;,
        "ciphertext": b64URLencode(encrypt_detached({'@type'...}, protected_value_encoded, iv, cek),
        "tag": &lt;b64URLencode(tag)&gt;
    }
}
</code></pre>

簡単に読んでみます。（メッセージのPack/Unpackのアルゴリズムなどの詳細は[参考資料No.5 (DIDComm v1)](https://github.com/hyperledger/aries-rfcs/tree/main/features/0019-encryption-envelope#pack-output-format-authcrypt-mode)をご参照ください。またDIDComm v2については[別に記事](/ssi-jose/ "別に記事")も書いています。ご興味ございましたらご参照ください。）

<ul>
<li>全体
<ul>
<li>外側にMediatorに向けた”message”オブジェクトがあり、内側にAliceに向けた”msg”オブジェクトがある構造になっています。（messageがmsgをラップしている。）</li>
<li>“message”オブジェクトは、BobからMediatorに向けたDIDComm Plaintext Message(JWM)です。ログには出ていませんが、実際にはJWEでラップされて通信されていると考えます。</li>
<li>“msg”オブジェクトは、JWEに則ったDIDComm Encrypted Messageです。</li>
<li>最下部の”recipient_verkey”は、上記1-(4)でAliceがMediatorにMediation依頼をしたときに取得したMediatorのPairwise DID(公開鍵)であり、BobがMediatorに対するJWE作成に使われます。</li>
</ul>
</li>
<li>message直下
<ul>
<li>“to”の値は、上記(3)にてAliceからMediatorに通知した、AliceのPairwise DID(公開鍵)です。Mediatorは、Aliceからの通知によりこの鍵が対応するEndpointを知っているため、Aliceにフォワードすることができるわけです。</li>
</ul>
</li>
<li>msg配下
<ul>
<li>共有鍵(CEK)でDIDComm Plaintextを暗号化し通信します。
<ul>
<li>encrypted_keyは、AliceとBobの互いのPairwise DIDに紐づく公開鍵ペアを使った鍵交換(X25519)で生成されたKEKにより、暗号化された使い捨てのCEKです。</li>
<li>CEKによる暗号化のアルゴリズムにはChaCha20-Poly1305です。(DIDComm v1固有の仕様)</li>
</ul>
</li>
<li>暗号化されていてMediatorであっても読むことができないプロパティは以下です。(Aliceしか読むことができない。)
<ul>
<li>“encrypted_key” – AliceとBobの公開鍵ペアによる鍵交換で生まれるKEKで暗号化されたCEK。</li>
<li>“cipher_text” – CEKで暗号化されたAliceへのメッセージ本文(JWM形式のDIDComm Plaintext Message)</li>
</ul>
</li>
<li>JWEの仕様通り、protectedとbody(DIDComm Plain Text)から得られるAuthentication Tagによりメッセージが改竄されていないことをチェックできます。</li>
</ul>
</li>
</ul>

MediatorからAliceへメッセージをポストしていることのログも出力されます。  
Alice宛のJWEである”msg”部分だけ抜き出して送信していることがわかります。

<pre><code class="language-bash line-numbers">Posting to http://172.19.0.4:8040; 
Data: b'{"protected": "eyJlbmMiOiJ4Y2hhY2hhMjBwb2x5M...(省略)"}'; 
Headers: {'Content-Type': 'application/ssi-agent-wire'}
</code></pre>

ここまでで検証事項No.1の”Mediatorを介したメッセージの送受信”を確認できました。ここからは**検証事項No.2の”Aliceがオフラインの際にMediatorがメッセージをキューイングすること”を確認します。**

<h3 id="outline_1__3_5">4. Aliceがオフラインの際にMediatorがメッセージをキューイングすること</h3>

<h4 id="outline_1__3_5_1">(1) Aliceのコンテナの停止</h4>

docker compose stopで停止させます。

<h4 id="outline_1__3_5_2">(2) BobからAliceへのメッセージ送信</h4>

BobからAliceへメッセージを送信します。

<pre><code class="language-bash line-numbers">curl -X 'POST' \
  'http://localhost:8051/connections/ad94a4dd-cbb6-4b4d-a31b-04a231f3b0c1/send-message' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "content": "Hello,Alice 2"
}'
</code></pre>

<h4 id="outline_1__3_5_3">(3) Mediatorがキューイングすることの確認</h4>

Mediatorのログからキューイングすることを確認します。まず通常通りメッセージのフォワードを試みます。

[![](images/mediation-15-1024x86.png)](images/mediation-15.png)

すると当然ながらAliceはオフラインのためエラーが発生します。以下のログから、エラー発生後にMediatorがメッセージを再度キューに入れ戻し、再送信してまたエラーになりまたキューに入れ戻しを繰り返していることがわかります。（ログにタイムスタンプを出せばよかったのですが、体感で5秒間隔ほどで再送信していたと思います。）

[![](images/mediation-16-1024x328.png)](images/mediation-16.png)

<h4 id="outline_1__3_5_4">(3) Aliceのコンテナの再起動</h4>

docker compose startで再起動します。

<h4 id="outline_1__3_5_5">(4) キューイングされていたメッセージの送受信確認</h4>

Mediatorのログから、メッセージ再送信後にエラーが発生しないことを確認できました。  
[![](images/mediation-17-1024x71.png)](images/mediation-17.png)

最後にAliceのログからメッセージを受信したことを確認しました。  
[![](images/mediation-18-1024x46.png)](images/mediation-18.png)

(ACA-Pyのパラメータ”–max-outbound-retry”(デフォルト値は4)によりリトライ回数を調整できるようです。また上限に達するとメッセージを破棄する模様です。)

<h4 id="outline_1__3_5_6">備考: Mediatorコンテナの再起動とメッセージの消失</h4>

Mediatorはメッセージをメモリ上で持ちます。  
キューイングされたメッセージを持つ状態で、Mediatorコンテナを再起動すると、そのメッセージは消失し、Holderに送られないことを確認しています。

<h2 id="outline_1__4">おわりに</h2>

2つのACA-Pyを仲介する形で、ACA-PyがMediatorとして動作することを検証できました。  
どなたかのお役に立てたならば幸いです。
