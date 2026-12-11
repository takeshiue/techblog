---
title: 【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(後編)
published: '2022-10-06'
updated: '2024-11-21'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼@t_kanumaです。 この記事は以下の記事の続編です。 【Hyperledger Indy/Aries】AFJでReact
  Native製Holder […]
cover: images/eyecatch-dec-id-3-768x432.jpg
thumbnail: images/eyecatch-dec-id-3-375x211.jpg
legacy_images:
  afj-2-2.png: /wp-content/uploads/2022/08/afj-2-2.png
  afj-connection-1.png: /wp-content/uploads/2022/10/afj-connection-1.png
  afj-connection-1-470x1024.png: /wp-content/uploads/2022/10/afj-connection-1-470x1024.png
  afj-credentials-issued.png: /wp-content/uploads/2022/10/afj-credentials-issued.png
  afj-credentials-issued-472x1024.png: /wp-content/uploads/2022/10/afj-credentials-issued-472x1024.png
  afj-proof-sent.png: /wp-content/uploads/2022/10/afj-proof-sent.png
  afj-proof-sent-472x1024.png: /wp-content/uploads/2022/10/afj-proof-sent-472x1024.png
  holder-rn-project-structure2.png: /wp-content/uploads/2022/10/holder-rn-project-structure2.png
  eyecatch-dec-id-3-768x432.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-768x432.jpg
  eyecatch-dec-id-3-375x211.jpg: /wp-content/uploads/2024/01/eyecatch-dec-id-3-375x211.jpg
---

こんにちは。GMOグローバルサイン・ホールディングスCTO室で分散型IDの研究開発をしている神沼[@t\_kanuma](https://twitter.com/t_kanuma)です。

この記事は以下の記事の続編です。

<ul>
<li><a class="wp-editor-md-post-content-link" href="/afj-rn-holder-1st/">【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(前編)</a></li>
<li><a class="wp-editor-md-post-content-link" href="/afj-rn-holder-2nd/">【Hyperledger Indy/Aries】AFJでReact Native製Holder Agentを作りVCモデルを回す(中編)</a></li>
</ul>

この記事では、AFJを利用しながら、React Native環境でAndroidアプリとして簡易なHolder Agentを作り、VCモデルを回す試みの様子をお届けします。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 環境</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 準備</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> Issuerに関するLedger上のTransaction</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> Von Networkのコードの微調整</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> AFJ ExtensionのReact Hooksパッケージの利用方法</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Holder Agentの開発</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 画面</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_1"><span class="outline__number">3.1.1</span> Connectio一覧ページ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_2"><span class="outline__number">3.1.2</span> 発行済みVC一覧ページ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_1_3"><span class="outline__number">3.1.3</span> Proof提示履歴一覧ページ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> プロジェクトの構築と構成</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_1"><span class="outline__number">3.2.1</span> 構築手順</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2_2"><span class="outline__number">3.2.2</span> プロジェクト構成</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> Holder Controllerの実装</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_1"><span class="outline__number">3.3.1</span> 1. App.tsx</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2"><span class="outline__number">3.3.2</span> 2. navigatorsディレクトリ</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2_1"><span class="outline__number">3.3.2.1</span> (1) index.tsx</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2_2"><span class="outline__number">3.3.2.2</span> (2) BottomTab.tsx</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_2_3"><span class="outline__number">3.3.2.3</span> (3) types.ts</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_3"><span class="outline__number">3.3.3</span> 3. screensディレクトリ</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_3_1"><span class="outline__number">3.3.3.1</span> (1) Connections.tsx</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_3_2"><span class="outline__number">3.3.3.2</span> (2) Credentials.tsx</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3_3_3"><span class="outline__number">3.3.3.3</span> (3) ProofPresentHistory.tsx</a></li></ul></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> 動作確認</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 確認事項</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 全体的な処理の流れ</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_1"><span class="outline__number">4.2.1</span> 備考: Transports Return Route</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 結果と課題</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_3_1"><span class="outline__number">4.3.1</span> 2022/10/17追記</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">環境</h2>

下図の通り環境を構築します。ポイントを列挙します。  
[![](images/afj-2-2.png)](images/afj-2-2.png)

<ul>
<li>Holder Agentについて
<ul>
<li>Holder AgentはAndroidアプリであり、筆者のスマートフォンにインストールして動作させます。</li>
<li>UIコンポーネントライブラリにReact Native Paperを、画面遷移ライブラリにReact Navigationを使います。</li>
<li>HolderのWalletのソフトウェアは、AFJが内包しているSQLiteです。</li>
</ul>
</li>
<li>Holder Agent以外について
<ul>
<li>Holder Agent以外の要素は前編と同様Dockerコンテナです。</li>
<li>AWS上にシンプルにEC2インスタンスを1つ建て、そこにDockerをインストールし、前編と同様に各コンテナを建てて繋ぎます。</li>
</ul>
</li>
<li>通信について
<ul>
<li>HolderからAWSへ、またAWSからHolderへの通信はインターネットを通ります。</li>
<li>MediatorからHolder方向の通信のみWebSocketになるよう設定します。</li>
</ul>
</li>
<li>以下、SSIに関するOSSのバージョンです。
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://tech.gmogshd.com/afj-rn-holder-final/(https:/github.com/hyperledger/aries-framework-javascript)">AFJ</a>
<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/core">@aries-framework/core</a>: 0.2.2</li>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/react-native">@aries-framework/react-native</a>: 0.2.2</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-framework-javascript-ext">Aries Framework JavaScript Extensions</a>
<ul>
<li>AFJ上で動作する各種ライブラリを持つHyperledger公式のリポジトリです。今回はその中のreact-hooksパッケージを利用します。（利用方法は後述します。）</li>
<li><a class="wp-editor-md-post-content-link" href="https://www.npmjs.com/package/@aries-framework/react-hooks">@aries-framework/react-hooks</a>: 0.3.1</li>
</ul>
</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-cloudagent-python">ACA-Py</a>: 0.7.4</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/bcgov/von-network">bcgov/von-network</a>: 1.7.2</li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/bcgov/indy-tails-server">bcgov/indy-tail-server</a>: 1.0.0</li>
</ul>
</li>
</ul>

<h2 id="outline_1__2">準備</h2>

<h3 id="outline_1__2_1">Issuerに関するLedger上のTransaction</h3>

前編同様、以下のIssuerに関するTransactionについては、あらかじめLedgerに作成しておきます。詳細は前編をご参照ください。

<h3 id="outline_1__2_2">Von Networkのコードの微調整</h3>

HolderはDID Exchange ProtocolでのConnection生成、もしくはProof提示に失効状態の検証を含む要求をVerifierから受けた場合、Indy Ledgerにアクセスすると考えます。今回は後者のためにAWS上のVon Networkにアクセスします。

アクセスに必要なGenesis Transactionsデータ内の各Indy NodeのIPアドレスが、EC2インスタンスのPublic IPアドレスになるよう、以下のようにVon Networkのシェルスクリプト（von-network/manage）を微修正しました。

<pre><code class="language-bash line-numbers"># export DOCKERHOST=${APPLICATION_URL-$(docker run --rm --net=host eclipse/che-ip)}
export DOCKERHOST=&lt;EC2インスタンスのPublic IPアドレス&gt;
</code></pre>

<h3 id="outline_1__2_3">AFJ ExtensionのReact Hooksパッケージの利用方法</h3>

[GitHubリポジトリに簡易な開発ガイドがあり](https://github.com/hyperledger/aries-framework-javascript-ext/tree/main/packages/react-hooks)、それを参考に実装に利用しました。

ガイドの通りですが、このパッケージは関数コンポーネント内から使える以下の便利なカスタムフック群を提供しています。（内部でアプリケーションスコープのコンテキストに紐付けたAgentインスタンスをラップする形で機能を提供しています。）

<pre><code class="language-ts line-numbers">import AgentProvider, {
  useAgent,
  useConnections,
  useConnectionById,
  useConnectionByState,
  useCredentials,
  useCredentialById,
  useCredentialByState,
  useProofs,
  useProofById,
  useProofByState,
} from '@aries-framework/react-hooks'
</code></pre>

またAries Mobile Agent React Nativeの以下のコードも利用方法として参考になります。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/app/App.tsx">app/App.tsx</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/blob/main/core/App/navigators/RootStack.tsx">core/App/navigators/RootStack.tsx</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://github.com/hyperledger/aries-mobile-agent-react-native/tree/main/core/App/screens">core/App/screens</a>配下の各画面に対応する関数コンポーネント群</li>
</ul>

<h2 id="outline_1__3">Holder Agentの開発</h2>

メインパートです。

<h3 id="outline_1__3_1">画面</h3>

簡易な参照系の画面を3つ作りました。（コードは後述します。）

<h4 id="outline_1__3_1_1">Connectio一覧ページ</h4>

Connectionを張った相手のラベル、Peer DID、Connection ID、状態、Connection生成日時を表示しています。

[![](images/afj-connection-1-470x1024.png)](images/afj-connection-1.png)

<h4 id="outline_1__3_1_2">発行済みVC一覧ページ</h4>

どのConnection上での発行なのかを示すConnection ID、状態、おおよその発行した時間を表示しています。画像は適当なモノです。

[![](images/afj-credentials-issued-472x1024.png)](images/afj-credentials-issued.png)

<h4 id="outline_1__3_1_3">Proof提示履歴一覧ページ</h4>

Proofのラベル、どのConnection上での提示なのかを示すConnection ID、状態、おおよそのProofを提示した時間を表示しています。（Proofの検証結果はありません。HolderがProofの検証結果を知ることはProof Present Protocol 1.0のスコープ外であるためです。）

[![](images/afj-proof-sent-472x1024.png)](images/afj-proof-sent.png)

<h3 id="outline_1__3_2">プロジェクトの構築と構成</h3>

<h4 id="outline_1__3_2_1">構築手順</h4>

詳細は各リンク先をご参照ください。

<ol>
<li>React Nativeの<a class="wp-editor-md-post-content-link" href="https://reactnative.dev/docs/environment-setup">開発環境のセットアップ</a></li>
<li>新規プロジェクトの作成　</li>
</ol>

<pre><code class="language-bash line-numbers">npx react-native init &lt;プロジェクト名&gt; --template react-native-template-typescript
</code></pre>

<ol start="3">
<li>プロジェクト内への<a class="wp-editor-md-post-content-link" href="https://aries.js.org/guides/getting-started/installation/react-native/android">indy-sdkの配備</a></li>
<li>AFJの<a class="wp-editor-md-post-content-link" href="https://aries.js.org/guides/getting-started/set-up">インストール</a></li>
<li>AFJ ExtensionからReact Hooksパッケージのインストール</li>
</ol>

<pre><code class="language-bash line-numbers">npm install @aries-framework/react-hooks
</code></pre>

<ol start="6">
<li>React Native Paperの<a class="wp-editor-md-post-content-link" href="https://callstack.github.io/react-native-paper/4.0/getting-started.html">インストール</a></li>
<li>React Navigationの<a class="wp-editor-md-post-content-link" href="https://reactnavigation.org/docs/getting-started">インストール</a></li>
</ol>

<h4 id="outline_1__3_2_2">プロジェクト構成</h4>

以下、簡略化した構成図です。

[![](images/holder-rn-project-structure2.png)](images/holder-rn-project-structure2.png)

<ul>
<li><strong>App.tsx</strong>: エントリポイントです。ここでAgentの初期化とEvent Listener群の登録をしています。</li>
<li><strong>src/navigators</strong>ディレクトリ
<ul>
<li>React Navigationを使った画面遷移に関するコードを置いています。</li>
<li><strong>index.ts</strong>: App.tsxでimportするRootNavigatorコンポーネントを定義しています。</li>
<li><strong>BottomTab.tsx</strong>: RootNavigatorの中で展開されるコンポーネントです。画面下部に前述した3つの画面をタブで持ちます。</li>
</ul>
</li>
<li><strong>src/screensディレクトリ</strong>
<ul>
<li>前述した各画面ごとにファイルを作成し、コンポーネントを実装しています。</li>
<li>AFJ ExtensionのHooksからAgentの各種情報を取得し、React Native Paperのコンポーネントを使って画面を組み立てています。</li>
</ul>
</li>
<li><strong>src/EventListeners.ts</strong>: 前編で登場したEvent Listener群を持ちます。</li>
</ul>

<h3 id="outline_1__3_3">Holder Controllerの実装</h3>

以下の順でコードを記載します。細かい点はコード上にコメントで記述しています。  
なおEventListeners.tsのコードは前編と全く同じであるため、記載は割愛します。

<ol>
<li>App.tsx</li>
<li>navigatorsディレクトリ
<ol>
<li>index.tsx</li>
<li>BottomTab.tsx</li>
<li>types.ts</li>
</ol>
</li>
<li>screensディレクトリ
<ol>
<li>Connection.tsx</li>
<li>Credentials.tsx</li>
<li>ProofPresentHistory.tsx</li>
</ol>
</li>
</ol>

<h4 id="outline_1__3_3_1">1. App.tsx</h4>

<pre><code class="language-tsx line-numbers">import React, {useState, useEffect} from 'react';
import {Provider as PaperProvider} from 'react-native-paper';
import {
  InitConfig,
  Agent,
  WsOutboundTransport,
  HttpOutboundTransport,
  ConsoleLogger,
  LogLevel,
} from '@aries-framework/core';
import {agentDependencies} from '@aries-framework/react-native';
import AgentProvider from '@aries-framework/react-hooks';
import RootNavigator from './src/navigators';
import {
  registerConnectionListener,
  registerMediationListener,
  registerVCIssuingListener,
  registerProofPresentListener,
  registerRevocNotificationListener,
} from './src/EventListeners';

const App = () =&gt; {
  const [agent, setAgent] = useState&lt;Agent | undefined&gt;(undefined);

  const initializeAgent = async (): Promise&lt;Agent&gt; =&gt; {
    const genesisTransactionsResponse = await fetch(
      'http://&lt;EC2インスタンスのPublic IPアドレス&gt;:9000/genesis',
    );
    const genesisTransactionsOfVon = await genesisTransactionsResponse.text();
    console.log(genesisTransactionsOfVon);

    const config: InitConfig = {
      label: 'rn-holder-agent',
      walletConfig: {
        id: 'rn-holder-wallet',
        // 中編で述べたWalletマスターキーのパラメーターになるパスフレーズ。
        // 今回も前編と同じようにハードコードした。
        key: 'testkey0000000000000000000000000',
      },
      connectToIndyLedgersOnStartup: true,
      indyLedgers: [
        {
          id: 'aws-von-net',
          isProduction: false,
          genesisTransactions: genesisTransactionsOfVon,
        },
      ],
      autoAcceptConnections: true,
      useLegacyDidSovPrefix: true,
      logger: new ConsoleLogger(LogLevel.test),
    };

    const holder = new Agent(config, agentDependencies);
    holder.registerOutboundTransport(new HttpOutboundTransport());
    holder.registerOutboundTransport(new WsOutboundTransport());
    await holder.initialize();

    // did:sov:Vtw2qgmuMVy3rk2ipw7VxtはLedgerに登録したIssuerのPublic DID
    console.log('Ledgerへのアクセス疎通確認');
    const issuerDID = await holder.ledger.getPublicDid(
      'did:sov:Vtw2qgmuMVy3rk2ipw7Vxt',
    );
    console.log(JSON.stringify(issuerDID));

    console.log('registering event listeners...');
    registerConnectionListener(holder);
    registerMediationListener(holder);
    registerVCIssuingListener(holder);
    registerProofPresentListener(holder);
    registerRevocNotificationListener(holder);

    setAgent(holder);
    return holder;
  };

  useEffect(() =&gt; {
    // 初期処理
    (async () =&gt; {
      const holder = await initializeAgent();

      // 事前にMediator ACA-PyのAdmin APIから取得したInvitationのハードコード。
      const invitationURLFromMediator =
        'http://&lt;EC2インスタンスのPublic IPアドレス&gt;:8040?c_i=eyJAdHlwZSI...omit';
      await holder.oob.receiveInvitationFromUrl(invitationURLFromMediator);
    })();
  }, []);

  return (
    &lt;AgentProvider agent={agent}&gt;
      &lt;PaperProvider&gt;
        &lt;RootNavigator /&gt;
      &lt;/PaperProvider&gt;
    &lt;/AgentProvider&gt;
  );
};

export default App;
</code></pre>

<h4 id="outline_1__3_3_2">2. navigatorsディレクトリ</h4>

<h5 id="outline_1__3_3_2_1">(1) index.tsx</h5>

<pre><code class="language-tsx line-numbers">import React from 'react';
import {NavigationContainer} from '@react-navigation/native';
import BottomTabNavigator from './BottomTab';

const RootNavigator = () =&gt; {
  return (
    &lt;NavigationContainer&gt;
      &lt;BottomTabNavigator /&gt;
    &lt;/NavigationContainer&gt;
  );
};

export default RootNavigator;
</code></pre>

<h5 id="outline_1__3_3_2_2">(2) BottomTab.tsx</h5>

<pre><code class="language-tsx line-numbers">import React from 'react';
import {createBottomTabNavigator} from '@react-navigation/bottom-tabs';
import {List} from 'react-native-paper';

import {ConnectionsScreen} from '../screens/Connections';
import {CredentialsScreen} from '../screens/Credentials';
import {ProofPresentHistoryScreen} from '../screens/ProofPresentHistory';
import {NavigatorParamList} from './types';

const BottomTabNavigator = () =&gt; {
  const BottomTab = createBottomTabNavigator&lt;NavigatorParamList&gt;();

  return (
    &lt;BottomTab.Navigator
      screenOptions={route =&gt; ({
        tabBarIcon: () =&gt; {
          let iconName = null;

          if (route.route.name === 'Connections') {
            iconName = 'connection';
          } else if (route.route.name === 'Credentials') {
            iconName = 'id-card';
          } else if (route.route.name === 'ProofPresentHistory') {
            iconName = 'history';
          } else {
            iconName = 'question';
          }

          return &lt;List.Icon icon={iconName} /&gt;;
        },
      })}&gt;
      &lt;BottomTab.Screen name="Connections" component={ConnectionsScreen} /&gt;
      &lt;BottomTab.Screen name="Credentials" component={CredentialsScreen} /&gt;
      &lt;BottomTab.Screen
        name="ProofPresentHistory"
        component={ProofPresentHistoryScreen}
      /&gt;
    &lt;/BottomTab.Navigator&gt;
  );
};

export default BottomTabNavigator;
</code></pre>

<h5 id="outline_1__3_3_2_3">(3) types.ts</h5>

<pre><code class="language-ts line-numbers">import type {BottomTabNavigationProp} from '@react-navigation/bottom-tabs';

export type NavigatorParamList = {
  Connections: undefined;
  Credentials: undefined;
  ProofPresentHistory: undefined;
};

export type TabNavigationProp = BottomTabNavigationProp&lt;NavigatorParamList&gt;;
</code></pre>

<h4 id="outline_1__3_3_3">3. screensディレクトリ</h4>

<h5 id="outline_1__3_3_3_1">(1) Connections.tsx</h5>

<pre><code class="language-tsx line-numbers">import React from 'react';
import {StyleSheet, FlatList, SafeAreaView} from 'react-native';
import {List} from 'react-native-paper';
import {ConnectionRecord} from '@aries-framework/core';
import {useConnections} from '@aries-framework/react-hooks';

export const ConnectionsScreen = () =&gt; {
  const connections = useConnections().records;

  return (
    &lt;SafeAreaView style={styles.container}&gt;
      &lt;FlatList&lt;ConnectionRecord&gt;
        data={connections}
        keyExtractor={item =&gt; `${item.createdAt}`}
        renderItem={({item}) =&gt; (
          &lt;List.Item
            title={`${item.theirLabel} / ${item.theirDid}`}
            description={`ConnID: ${item.id}, State: ${item.state}, CreatedAt: ${item.createdAt}`}
            titleNumberOfLines={3}
            descriptionNumberOfLines={4}
            left={props =&gt; &lt;List.Icon {...props} icon="connection" /&gt;}
          /&gt;
        )}
      /&gt;
    &lt;/SafeAreaView&gt;
  );
};

const styles = StyleSheet.create({
  container: {
    marginLeft: 10,
    marginRight: 10,
  },
});
</code></pre>

<h5 id="outline_1__3_3_3_2">(2) Credentials.tsx</h5>

<pre><code class="language-tsx line-numbers">import React from 'react';
import {StyleSheet, FlatList, SafeAreaView} from 'react-native';
import {Card, Paragraph} from 'react-native-paper';
import {CredentialExchangeRecord, CredentialState} from '@aries-framework/core';
import {useCredentialByState} from '@aries-framework/react-hooks';

export const CredentialsScreen = () =&gt; {
  const credentialsIssued = useCredentialByState(CredentialState.Done);

  return (
    &lt;SafeAreaView style={styles.container}&gt;
      &lt;FlatList&lt;CredentialExchangeRecord&gt;
        data={credentialsIssued}
        keyExtractor={item =&gt; `${item.createdAt}`}
        renderItem={({item}) =&gt; (
          &lt;Card&gt;
            &lt;Card.Cover
              // 画像は適当
              source={{
                uri: 'https://tech.gmogshd.com/wp-content/uploads/2022/10/afj-id-card.jpg',
              }}
            /&gt;
            &lt;Card.Content&gt;
              &lt;Paragraph&gt;{`State: ${item.state} / ConnectionID: ${item.connectionId} / CreatedAt: ${item.createdAt}`}&lt;/Paragraph&gt;
            &lt;/Card.Content&gt;
          &lt;/Card&gt;
        )}
      /&gt;
    &lt;/SafeAreaView&gt;
  );
};

const styles = StyleSheet.create({
  container: {
    marginLeft: 10,
    marginRight: 10,
  },
});
</code></pre>

備考として、credentialsIssued: CredentialExchangeRecord[]の中身を例示します。  
画面上には出していませんが、発行されたClaimの名前と値やCred Def IDなどIndy上のTransactionの情報も取得可能です。

<pre><code class="language-json line-numbers">[
   {
      "_tags":{
         "credentialIds":[
            "e80b8646-f982-4cce-bf80-47b37bb571d4"
         ],
         "state":"done",
         "connectionId":"e89b4ac6-2413-4da9-a3d5-1ed44ec02d82",
         "indyCredentialRevocationId":"1",
         "threadId":"aa7a2f3d-fbcc-4c27-8a0d-400729e89b78",
         "indyRevocationRegistryId":"Vtw2qgmuMVy3rk2ipw7Vxt:4:Vtw2qgmuMVy3rk2ipw7Vxt:3:CL:9:1:CL_ACCUM:324bb785-e361-40ea-9a56-0c70ce0105b6"
      },
      "metadata":{
         "_internal/indyRequest":{
            "master_secret_blinding_data":{
               "v_prime":"27291210913640622679169652571822589802608170345529185155031194540557017446279362753614344612801014427446042251292018179065525947314823815805924788661586483461579977787995855949626038496580052965560900147297605120995819998496711744011553280038677609434174635563738205447586736248570894629258337688401702085280171927519207419744586025190589767433311988739250553731153088527485305947084391141851810896665267124681649708668684138606782073860803790146575708592404867345432828781287564225851931975402632513507205887969594828452157522876110543887480083568706584076741850632630821089115015478604703739875381057658198512792393570017901164366540892566",
               "vr_prime":"0C25978C19E41BA7F2AC9F73737F125F25CD34297623A70A35ECA74D940765DA"
            },
            "nonce":"727919968077444645934384",
            "master_secret_name":"rn-holder-wallet"
         },
         "_internal/indyCredential":{
            "credentialDefinitionId":"Vtw2qgmuMVy3rk2ipw7Vxt:3:CL:9:1",
            "schemaId":"Vtw2qgmuMVy3rk2ipw7Vxt:2:employee:1.0",
            "indyCredentialRevocationId":"1",
            "indyRevocationRegistryId":"Vtw2qgmuMVy3rk2ipw7Vxt:4:Vtw2qgmuMVy3rk2ipw7Vxt:3:CL:9:1:CL_ACCUM:324bb785-e361-40ea-9a56-0c70ce0105b6"
         }
      },
      "credentials":[
         {
            "credentialRecordType":"indy",
            "credentialRecordId":"e80b8646-f982-4cce-bf80-47b37bb571d4"
         }
      ],
      "id":"3e6d65f5-a664-415d-9037-5d354b8d860d",
      "createdAt":"2022-10-03T02:27:15.415Z",
      "state":"done",
      "connectionId":"e89b4ac6-2413-4da9-a3d5-1ed44ec02d82",
      "threadId":"aa7a2f3d-fbcc-4c27-8a0d-400729e89b78",
      "protocolVersion":"v1",
      "credentialAttributes":[
         {
            "mime-type":"text/plain",
            "name":"name",
            "value":"Alice"
         },
         {
            "mime-type":"text/plain",
            "name":"department",
            "value":"R&amp;D"
         },
         {
            "mime-type":"text/plain",
            "name":"employee_id",
            "value":"12345"
         }
      ]
   }
]
</code></pre>

<h5 id="outline_1__3_3_3_3">(3) ProofPresentHistory.tsx</h5>

<pre><code class="language-tsx line-numbers">import React from 'react';
import {StyleSheet, FlatList, SafeAreaView} from 'react-native';
import {List} from 'react-native-paper';
import {ProofRecord} from '@aries-framework/core';
import {useProofs} from '@aries-framework/react-hooks';

export const ProofPresentHistoryScreen = () =&gt; {
  const proofRecords = useProofs().records;

  return (
    &lt;SafeAreaView style={styles.container}&gt;
      &lt;FlatList&lt;ProofRecord&gt;
        data={proofRecords}
        keyExtractor={item =&gt; `${item.createdAt}`}
        renderItem={({item}) =&gt; (
          &lt;List.Item
            title={`${item.requestMessage?.comment}`}
            description={`ConnectionID: ${item.connectionId}, State: ${item.state}, ProofPresentedAt: ${item.createdAt}`}
            titleNumberOfLines={3}
            descriptionNumberOfLines={4}
            left={props =&gt; &lt;List.Icon {...props} icon="check" /&gt;}
          /&gt;
        )}
      /&gt;
    &lt;/SafeAreaView&gt;
  );
};

const styles = StyleSheet.create({
  container: {
    marginLeft: 10,
    marginRight: 10,
  },
});
</code></pre>

<h2 id="outline_1__4">動作確認</h2>

<h3 id="outline_1__4_1">確認事項</h3>

以下、大まかな確認事項です。No.1と2は前編と同様です。  
No.3は前編にて上手くいかず課題になっていた点です。

<ol>
<li>未失効のVCから成るProofの有効性の検証に成功すること（有効なProofであることの確認）</li>
<li>失効済みのVCから成るProofの有効性の検証に失敗すること（無効なProofであることの確認）</li>
<li>MediatorからHolderへのDIDCommメッセージ送信はWebSocketで行われること。</li>
</ol>

<h3 id="outline_1__4_2">全体的な処理の流れ</h3>

コロンの左部分は右部分の処理のトリガーとなる主体を表しています。

<ol>
<li>筆者: AWS上のコンテナ群を起動する。
<ul>
<li>Von Networkについては前述しましたが、ACA-PyとIndy Tail ServerについてもスマートフォンであるHolderからアクセスできるよう、構成設定においてEndpointにEC2 InstanceのPublic IPアドレスを設定します。</li>
</ul>
</li>
<li>筆者: スマートフォン上でHolder Agent(スマホアプリ)を起動する。</li>
<li>Holder Agent: 初期処理の中で、ハードコードしたMediatorからのInvitationを読み込み、Mediatorに対しConnectionとMediationを確立する。またIssuer、Verifierそれぞれに対するInvitaitonをロギングする。
<ul>
<li>前編で述べた通りMediator ACA-Pyの起動パラメーターのEndpointはHTTPとWebSocketの2種類を設定して起動しています。<strong>ACA-Py Admin APIでのInvitation作成では、その中のEndpointをHTTPのそれにします。</strong>まずHTTPでのConnectionを作ります。Connection生成完了後、Event Listener（前編参照）からWebSocketによるMediationを開始する流れにしています。</li>
<li>以下、上記App.tsx内にハードコードしたInvitationです。（Invitation URLのクエリパラメーター部分のデコードです。）</li>
</ul>
</li>
</ol>

<pre><code class="language-json line-numbers">{
   "@type":"did:sov:BzCbsNYhMrjHiqZDTUASHg;spec/connections/1.0/invitation",
   "@id":"ad8158fb-d80d-4c3e-bf13-6c2e2bae6408",
   "recipientKeys":[
      "2YfdA2fLVtEGhqw9cBjXZM4dRxmFPZyv4PTSTEk395a6"
   ],
   "serviceEndpoint":"http://&lt;EC2のPublic IPアドレス&gt;:8040",
   "label":"mediator"
}
</code></pre>

ここからのVC発行、Proof検証、VC失効とProof再検証の流れは前編に記載した内容と同じであるため割愛します。

<h4 id="outline_1__4_2_1">備考: Transports Return Route</h4>

**ここでは、Connectionの生成部分、及びMediation要求/許可の部分(つまりWebSocket開始までの間)において、Endpointを持たないMobile AgentであるHolderがどうそれを処理するのか？、つまりどうMediatorからHolder方向へDIDCommメッセージを送信するのか？について述べます。**

結論としては、Holder側で[Aries RFC 0092: Transports Return Route](https://github.com/hyperledger/aries-rfcs/blob/main/features/0092-transport-return-route/README.md)仕様の”all”を設定し、MediatorにHTTPリクエストを送信します。P2Pで非同期でメッセージを送り合うアーキテクチャの中、通常のDIDCommではHTTPレスポンスのボディには何も情報が入っていませんが、この設定により、MediatorはHTTPレスポンスにDIDCommメッセージを詰めて返却します。

Holder側はConnection Requestに対するConnection Response、またMediation Requestに対するMediation Grant(またはDeny)をHTTPレスポンスとして受け取れるため、シーケンスを進められるわけです。

また、これが可能なのはConnection生成とMediation開始処理において、Mediatorの構成設定において、Connectionプロトコルを自動で進めるautoパラメータと、誰にでもMediationを許可するopen-mediationパラメータを付与しているためだと推測します。

AFJの具体的にコードで示すと、[v0.2.2/packages/core/src/agent/MessageSender.ts#L231](https://github.com/openwallet-foundation/agent-framework-javascript/blob/v0.2.2/packages/core/src/agent/MessageSender.ts#L231)でInbound Endpointが無い場合にReturn Route:allを設定していることがわかります。

<h3 id="outline_1__4_3">結果と課題</h3>

上記の3つの事項全てについて、エミュレーターでアプリ(Holder Agent)を起動した際は上手くいくことを確認できました。しかし、筆者のスマートフォン(Pixel 4/Android OS 13)では起動直後にクラッシュしてしまう現象が起きました。ここは課題が残りました。

現在原因調査中であり、解決次第この記事を更新したいと思います。

<h4 id="outline_1__4_3_1">2022/10/17追記</h4>

調査の結果、原因は環境構築でプロジェクトにAndroid用のIndy SDKを[配備する際に](https://aries.js.org/guides/getting-started/installation/react-native/android#adding-the-android-indy-sdk-libaries "配備する際に")、筆者のスマートフォンのCPUアーキテクチャ(arm64-v8a)に対応するShared Library file(.soファイル)を置いていなかったことでした。（エミューレーター用のx86\_64のファイルしか置いていなかった。）

対応後、問題が解決されたことを確認できました。

<h2 id="outline_1__5">おわりに</h2>

後編であるこの記事では、Edge型の簡易なHolder Agentを作りVCモデルを一通り回すことを試しました。

AFJを基盤にしたHolder Agentのプロダクトの事例として、世界では少しずつ動きが出てきています。

（著者の記事でも度々登場するvon-networkやindy-tail-serverの開発元で、Indy/Ariesをリードしてきた）カナダ・ブリティッシュコロンビア州政府が開発したBC Walletが既にApp Store/Google Playにリリースされています。ただし、2022年9月現在、ほぼ全てのユーザーに対しまだ使用用途が用意されていないようです。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://www2.gov.bc.ca/gov/content/governments/government-id/bc-wallet">BC Walletの概要</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://bcdigitaltrust.info/projects-and-initiatives/bc-wallet-technology-overview/">技術的な説明</a></li>
</ul>

また同じくカナダでSSIプラットフォームを提供するスタートアップ、[Nothern Block](https://northernblock.io/)も近々AFJ基盤のHolder Agentをリリースする予定だという[情報](https://twitter.com/northern_block/status/1569425992522899463)があります。

どなたかのお役に立てたならば幸いです。
