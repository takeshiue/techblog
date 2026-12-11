---
title: 【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(中編)
published: '2022-09-07'
updated: '2024-11-21'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 この記事は以下の記事の続編です。 【Hyperledger Indy/Aries】AFJでReact
  Native製Holder […]
cover: images/eyecatch-dec-id-3-768x432.jpg
thumbnail: images/eyecatch-dec-id-3-375x211.jpg
legacy_images:
  ama-rn-5.png: /wp-content/uploads/2022/07/ama-rn-5.png
  ama-rn-5-1024x369.png: /wp-content/uploads/2022/07/ama-rn-5-1024x369.png
  wallet-structure.png: /wp-content/uploads/2022/08/wallet-structure.png
  aca-py-master-key-derivation-2.png: /wp-content/uploads/2022/08/aca-py-master-key-derivation-2.png
  aca-py-master-key-derivation-2-1024x195.png: /wp-content/uploads/2022/08/aca-py-master-key-derivation-2-1024x195.png
  manage-master-key-cloud-3.png: /wp-content/uploads/2022/08/manage-master-key-cloud-3.png
  manage-master-key-cloud-3-1024x547.png: /wp-content/uploads/2022/08/manage-master-key-cloud-3-1024x547.png
  AMA-RN-master-key.png: /wp-content/uploads/2022/08/AMA-RN-master-key.png
  AMA-RN-master-key-1024x599.png: /wp-content/uploads/2022/08/AMA-RN-master-key-1024x599.png
  afj-2-2.png: /wp-content/uploads/2022/08/afj-2-2.png
  afj-2-2-1024x921.png: /wp-content/uploads/2022/08/afj-2-2-1024x921.png
  eyecatch-dec-id-3-768x432.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-768x432.jpg
  eyecatch-dec-id-3-375x211.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事は以下の記事の続編です。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/afj-rn-holder-1st/">【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(前編)</a></li>
</ul>

前編では、Node.js環境でAFJを利用して疑似的なHolder Agentを作り、VCモデルを一通り回すことができました。後編では同じようにAFJを利用しながら、React Native環境でAndroidアプリとしてHolder Agentを作りVCモデルを回す試みの様子をお届けしたいと思います。ただそこに進む前に、この中編でWalletを暗号化するマスターキーについて述べたいと思います。なぜかというと、このマスターキーはWalletの外で開発者が運用するモノであり、Agentの開発と運用において重要になると考えるためです。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> Walletの概要</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 備考: Master Secret(Link Secret)</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> マスターキーとそれを導出するためのパスフレーズ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 開発者はどこでパスフレーズを指定するか</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> ACA-Py</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> AFJ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> パスフレーズ管理の設計</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> Cloud Agent(ACA-Py)における設計”案”</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> Edge Agent(AFJ)における設計”例”</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 後編で構築する環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">Walletの概要</h2>

概略するとWalletは暗号化されたDBであり、データとしてPublic/Pairwise DIDの秘密鍵、Verifiable Credential(VC)、他Agentとのやり取り(VC発行やProof検証）の状態、Master Secret(後述します)などを持つと考えます。暗号処理を行う[Indy SDK](https://github.com/hyperledger/indy-sdk)にラップされており、AriesのフレームワークはIndy SDKを通してWalletにアクセスします。Indy SDKはデフォルトでSQLiteをWalletのストレージとしますが、条件に合えば異なるストレージに差し替え可能で、ACA-PyとAFJではPostgreSQLをサポートしています。

詳細は以下のWalletに関するIndyとAriesのドキュメントをご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-rfcs/blob/main/concepts/0050-wallets/README.md">Aries RFC: concepts/0050 Wallets</a> (x)</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/indy-sdk/blob/main/docs/concepts/default-wallet.md">Indy SDK: concepts/Default Wallet Implementation</a> (y)</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/indy-sdk/tree/main/docs/design/003-wallet-storage">Indy SDK: design/003-wallet-storage</a> (z)</li>
</ul>

以下、AFJにおいて上記の文面を図化したイメージです。  
[![](images/ama-rn-5-1024x369.png)](images/ama-rn-5.png)

以下、上記ドキュメント(x)より抜粋したWalletの構造を表す図です。wallet coreの部分がIndy SDKに、pluggable storageの部分がPostgreSQLやSQLiteに該当すると考えます。  
[![](images/wallet-structure.png)](images/wallet-structure.png)

<h3 id="outline_1__1_1">備考: Master Secret(Link Secret)</h3>

備考になりますが、前述のMaster SecretはIndyがサポートするVCのフォーマットである[Indy AnonCreds](https://anoncreds-wg.github.io/anoncreds-spec/)の仕組みの中で、HolderがVCのオーナーであること（そのHolderに発行されたVCであること）の証明（Verifierによる検証）に使われます。Holderに対する相関付け、名寄せが起きないようプライバシーを保護する目的があり、Wallet内に1つ存在するシークレットな値です。以下、[Indy SDKの開発ガイド](https://hyperledger-indy.readthedocs.io/projects/sdk/en/latest/docs/getting-started/indy-walkthrough.html)からの抜粋です。

<blockquote><p>
  A Master Secret is an item of Private Data used by a Prover to guarantee that a credential uniquely applies to them. The Master Secret is an input that combines data from multiple Credentials to prove that the Credentials have a common subject (the Prover). A Master Secret should be known only to the Prover.
</p></blockquote>

以下のEvernymのブログ記事も参考になります。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/blog/how-does-a-verifier-know-the-credential-is-yours/">How Does a Verifier Know the Credential is Yours?</a></li>
</ul>

また各種VCにおけるプライバシー保護機能については、以下のEvernymのコンテンツが参考になります。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/blog/categorizing-verifiable-credentials/">ブログ記事: Categorizing Verifiable Credentials</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.evernym.com/blog/bbs-verifiable-credentials/">ブログ記事: Why the Verifiable Credentials Community Should Converge on BBS+</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://www.youtube.com/watch?v=dXlRIrrb9f4">YouTube動画: What BBS+ Means For Verifiable Credentials</a></li>
</ul>

<h2 id="outline_1__2">マスターキーとそれを導出するためのパスフレーズ</h2>

Indy SDKがWalletの操作で扱うキーについて平たくいうと、データ(VCやPeer DIDのキーペアなど)を暗号化するCEK(Content Encryption Key)と、それを暗号化する複数のKEK(Key Encryption Key)があり、さらにそれらをまとめて暗号化するKEKとしてマスターキーが存在するようです。（マスターキー以外はWallet内に格納される。）上記ドキュメント(x)からの以下の抜粋の通り、そうすることでマスターキーのローテーションに対し、全てのデータを再び暗号化させる必要がなくなります。

<blockquote><p>
  The 7 “column” keys are concatenated and encrypted with a wallet master key, then saved into the metadata of the wallet. This allows the master key to be rotated without re-encrypting all the items in the wallet.
</p></blockquote>

ACA-PyでWalletの構成設定について責務を持つ[wallet\_setup.py](https://github.com/hyperledger/aries-cloudagent-python/blob/0.7.4/aries_cloudagent/indy/sdk/wallet_setup.py)周辺のコードや、AFJのコード([type.ts](https://github.com/hyperledger/aries-framework-javascript/blob/main/packages/core/src/types.ts)、[IndyWallet.ts](https://github.com/hyperledger/aries-framework-javascript/blob/main/packages/core/src/wallet/IndyWallet.ts))また[AFJの開発ガイドのAgent構成設定に関するパート](https://aries.js.org/guides/tutorials/agent-config#walletconfigkeyderivationmethod)を読むと、ACA-PyおよびAFJの実装では、このマスターキーはIndy SDKの中でargo2により鍵導出(Key Derivation)されることがわかります。

ポイントとして、ドキュメント(y)からの以下の抜粋の通り、この鍵導出のパラメーターになるパスフレーズは、Wallet(Agent)の外で開発者が生成し管理します。

<blockquote><p>
  The passphrase to open the wallet is stored outside of indy-sdk and is left to the consumer’s security preference such as HSMs, TEEs, or offline methods.
</p></blockquote>

ここまでの文面をACA-Pyを例に取り図化してみます。  
[![](images/aca-py-master-key-derivation-2-1024x195.png)](images/aca-py-master-key-derivation-2.png)

<h2 id="outline_1__3">開発者はどこでパスフレーズを指定するか</h2>

<h3 id="outline_1__3_1">ACA-Py</h3>

ここから、「では実際Ariesフレームワークを基盤にAgentを作る開発者は、実装においてどこにどうマスターキーのパラメーターであるパスフレーズを指定すれば良いのか？」という問いに答えていきます。

ACA-Pyではその起動に際し、2つのコマンドラインパラメータ（もしくは環境変数）を用意しています。

<ul>
<li>パラメーター名: wallet-key  /  環境変数名: ACAPY_WALLET_KEY
<ul>
<li>aca-py helpコマンドで取得できるdescriptionは以下の通りです。</li>
</ul>
</li>
</ul>

<blockquote><p>
  Specifies the master key value to use to open the wallet.
</p></blockquote>

<ul>
<li>パラメーター名: wallet-rekey  /  環境変数名: ACAPY_WALLET_REKEY
<ul>
<li>（まだ検証はしていませんが）このパラメーターはマスターキーのローテーションに使えるようです。</li>
<li>aca-py helpコマンドで取得できるdescriptionは以下の通りです。</li>
</ul>
</li>
</ul>

<blockquote><p>
  Specifies a new master key value to which to rotate and to open the wallet next time.
</p></blockquote>

<h3 id="outline_1__3_2">AFJ</h3>

AFJでは、(前編の記事で登場したものの触れてなかったのですが)、Agentの初期化にてwalletConfig.keyプロパティで設定します。以下、前編の記事から抜粋したコードです。

<pre><code class="language-ts line-numbers">const config: InitConfig = {
    label: "nodejs-holder-agent",
    walletConfig: {
      id: "nodejs-holder-wallet",
      key: "testkey0000000000000000000000000",
    },

    // omit...
  };

const holder = new Agent(config, agentDependencies);
</code></pre>

またACA-Pyと同様に、AFJでもマスターキーをローテートするメソッドが用意されています。（検証はしていませんが）以下、サンプルコードです。

<pre><code class="language-ts line-numbers">const walletConfigRekey: WalletConfigRekey = {
    id: "&lt;agentが現在繋いでるwalletのid&gt;",
    key: "&lt;agentが現在繋いでるwalletのパスフレーズ&gt;",
    rekey: "&lt;置き換える新しいパスフレーズ&gt;",
  };

holder.wallet.rotateKey(walletConfigRekey);
</code></pre>

<h2 id="outline_1__4">パスフレーズ管理の設計</h2>

ここからCloud/EdgeそれぞれのAgentにおいて、どうパスフレーズを管理すればいいか、その手法について考えてみます。

<h3 id="outline_1__4_1">Cloud Agent(ACA-Py)における設計”案”</h3>

AWSでACA-Pyを使いIssuerおよびVerifier Agentを構築するケースを考えてみます。具体的には以下の拙著で行った、ECSでACA-Pyコンテナを建てるケースについて考えてみます。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/orchestrate-aca-py-on-fargate/">ECS on FargateでHyperledger Ariesをコンテナオーケストレートする</a></li>
</ul>

管理方式のイメージを以下に図化します。  
[![](images/manage-master-key-cloud-3-1024x547.png)](images/manage-master-key-cloud-3.png)

まずパスフレーズを2種類用意します。これらをパスフレーズ1（環境変数のACAPY\_WALLET\_KEYに設定する値)と、ローテーションで置き換えするパスフレーズ2（環境変数のACAPY\_WALLET\_REKEYに設定する値）とします。これらを、シークレットな値を保管するためのサービスであるSystems Manager Parameter StoreもしくはSecret Managerにデータとして保管します。

Parameter StoreおよびSecret Mangerは背後でAWS KMSと連携しています。AWS KMSは内部でHSMを保持しており、HSM内でCMK(Customer Master Key – AWS KMS固有の用語)を管理します。データとしてのパスフレーズ1および2は、データが変更されるたびに破棄と新規作成されるData Key（AWS KMS固有の用語）によって暗号化/復号されます。そしてData KeyはCMKによりHSM内部で暗号化/復号される仕組みです。

(CMKおよびData KeyはParameter Store/Secret Managerにより管理されます。詳細は以下をご参照ください。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://docs.aws.amazon.com/ja_jp/kms/latest/developerguide/services-parameter-store.html">AWS KMS開発ガイド: AWS Systems Manager Parameter StoreがAWS KMSを使用する方法</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://docs.aws.amazon.com/ja_jp/secretsmanager/latest/userguide/security-encryption.html">AWS Secret Managerユーザーガイド: シークレット暗号化と復号</a></li>
</ul>

)

ACA-Pyコンテナ起動/再起動の際は、ECSにてParameter StoreまたはSecret Manager内のパスフレーズ1と2のARNを参照させ、コンテナ環境変数に設定させる流れです。

ローテーションについては、Event BridgeでLambdaを定期実行させて、パスフレーズ1をパスフレーズ2の値で上書きます。そして新しいパスフレーズ2を生成し保管します。この処理の後にECSのタスクを再起動するように予めスケジューリングしておけば、ACA-Pyコンテナが再起動されてマスターキーがローテーションされます。

上記のような運用の自動化が、（まだ検証してはおりませんが）可能ではないかと考えます。

<h3 id="outline_1__4_2">Edge Agent(AFJ)における設計”例”</h3>

見当がつかなかったため、参考になる例として[Aries Mobile Agent React Native](https://github.com/hyperledger/aries-mobile-agent-react-native)のコードを探りました。

Aries Mobile Agent React Nativeは以下の拙著でも述べた通り、AFJを基盤にしたモバイルアプリで、Hyperledger公式のGitHubリポジトリです。開発者から見ると参照実装的な位置付けとして捉えることができると考えます。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/holder-agent-dev-option/">【Hyperledger Aries】モバイルアプリ型Holder Agentの開発における選択肢</a></li>
</ul>

コードを読んだ結果として、Androidの場合の処理方式を以下に図化します。  
[![](images/AMA-RN-master-key-1024x599.png)](images/AMA-RN-master-key.png)

ユーザー(Holder)がアプリの初期設定で入力するPINコードとversion4 UUIDを元にパスフレーズ(argon2で導出しているためパスフレーズというよりキー)を生成し、それをAndoroid Keystore Systemを使い暗号化した上でSharedPreferenesに保管する仕組みでした。(そしてアプリ起動時にパスフレーズをロードしてIndy SDKにて再度argon2でマスターキーを導出する流れです。)

以下に参考までに上図の処理を行うコード群を列挙します。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/core/App/navigators/RootStack.tsx">core/App/navigators/RootStack.tsx</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/core/App/contexts/auth.tsx">core/App/contexts/auths.tsx</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/core/App/services/keychain.ts">core/App/services/keychain.ts</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/core/App/utils/crypto.ts">core/App/utils/crypto.ts</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/oblador/react-native-keychain">ライブラリ: react-native-keychain</a></li>
</ul>

<h2 id="outline_1__5">後編で構築する環境</h2>

最後に、後編でHolder Agentを動作させる環境について簡単にご紹介して、この記事を終わりにします。

[![](images/afj-2-2-1024x921.png)](images/afj-2-2.png)

<ul>
<li>Holder Agent以外の要素は前編と同様Dockerコンテナです。これらをAWS上に構築します。AWS環境はシンプルにEC2インスタンスを1つ建て、そこにDockerをインストールし、前編と同様に各コンテナを繋ぎます。</li>
<li>Holder AgentはAndroidアプリであり、筆者のスマートフォンにインストールして動作させます。</li>
<li>HolderからAWSへ、またAWSからHolderへの通信はインターネットを通ります。</li>
</ul>

<h2 id="outline_1__6">おわりに</h2>

中編となる当記事では、AgentのWalletとそのマスターキーについて述べました。  
どなたかのお役に立てたならば幸いです。

後編は[こちら](/afj-rn-holder-final/)です。
