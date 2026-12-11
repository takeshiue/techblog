---
title: NFT化された3DモデルをPlayCanvasで可視化をするデモを作ってみました。
published: '2021-09-10'
updated: '2024-06-27'
categories:
- 3dcg
- nft
- playcanvas
summary: はじめに GMOグローバルサイン・ホールディングス GSP事業部PlayCanvas推進室の羽賀(@mxcn3)です。 「前回の記事」では、VRの機材を買おうか考えておりましたが、機器を購入し、フルトラッキングをしながらVR上のジムに通っています。  […]
cover: images/ff-768x393.png
thumbnail: images/ff-375x192.png
legacy_images:
  space-1-1024x670.png: /wp-content/uploads/2021/09/space-1-1024x670.png
  walla-1024x243.png: /wp-content/uploads/2021/09/walla-1024x243.png
  1234-1024x644.png: /wp-content/uploads/2021/09/1234-1024x644.png
  green-man-1024x559.png: /wp-content/uploads/2021/09/green-man-1024x559.png
  takashi-1024x669.png: /wp-content/uploads/2021/09/takashi-1024x669.png
  スクリーンショット-2021-09-07-12.25.39.png: /wp-content/uploads/2021/09/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-09-07-12.25.39.png
  スクリーンショット-2021-09-07-11.58.21.png: /wp-content/uploads/2021/09/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-09-07-11.58.21.png
  スクリーンショット-2021-09-07-11.58.33.png: /wp-content/uploads/2021/09/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-09-07-11.58.33.png
  ff-768x393.png: /wp-content/uploads/2021/09/ff-768x393.png
  ff-375x192.png: /wp-content/uploads/2021/09/ff-375x192.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 経緯</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 作成したデモについて</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_1"><span class="outline__number">3.0.1</span> 生成される惑星について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_2"><span class="outline__number">3.0.2</span> 制作人数</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_3"><span class="outline__number">3.0.3</span> 使用ライブラリ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_4"><span class="outline__number">3.0.4</span> PlayCanvas</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_0_5"><span class="outline__number">3.0.5</span> web3.js</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> PlayCanvasとweb3.jsを組み合わせてNFTを可視化する方法について</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_0_5_1"><span class="outline__number">4.0.5.1</span> 1. web3.jsからMetamaskに接続 &amp; 残高の確認をする</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 2. スマートコントラクトへのアクセス</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 3. NFTのメタデータを取得</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> 4. 3DモデルをPlayCanvasで表示する</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> NFTの交換について</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_1"><span class="outline__number">4.4.1</span> 所有者の確認</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_2"><span class="outline__number">4.4.2</span> NFTの送信</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_3"><span class="outline__number">4.4.3</span> テストネット用のETHを貰う方法</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5"><span class="outline__number">4.5</span> あとがき</a></li></ul></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングス GSP事業部PlayCanvas推進室の羽賀([@mxcn3](https://twitter.com/mxcn3 "@mxcn3"))です。  
「[前回の記事](/playcanvas-web-expo/ "前回の記事")」では、VRの機材を買おうか考えておりましたが、機器を購入し、フルトラッキングをしながらVR上のジムに通っています。

私の所属する部署は、PlayCanvasというWebGLベースのゲームエンジンの販売・サポートを行っております。また他にPhotonというネットワークエンジンの販売を行っている部署に所属をしています。今年の5月頃に3D空間上でNFTをボクセルを交換 &可視化できるデモを作成してみました。

本テックブログで以前「[3DアートデータをNFT化してOpenSeaで閲覧する](/3d_nft/)」としてCTO室の井上さんが投稿されています。この記事はそのスマートコントラクトを使用して作成したデモです。NFTについてやスマートコントラクトついてはそちらの記事をご覧ください。この記事では作成したデモの内容、WebGLのライブラリを使用した3Dモデルの可視化方法について紹介をします。

<h2 id="outline_1__2">経緯</h2>

作成にあたった経緯としては、NFTが盛り上がっていたのと、ブロックチェーンゲームなどやOpenSeaなどで3Dモデルやアートでの利用がされているため、PlayCanvasと相性が良さそうだったことです。何ができるか分からないような状態からとりあえず、PlayCanvasを使用してモデルの交換が出来たらゴールという内容で社内向けのデモを作りはじめました。

<h2 id="outline_1__3">作成したデモについて</h2>

![](images/space-1-1024x670.png)  
![](images/walla-1024x243.png)

NFTの所有者・所有トークンの可視化を3Dの空間上で行う事ができるデモです。  
デモの実行には、ブラウザへ[Metamask](https://chrome.google.com/webstore/detail/metamask/nkbihfbeogaeaoehlefnkodbefgpgknn?hl=ja " Metamask")の拡張機能のインストールが必要です。また、今回はメインネットではなく、テストネット(Rinkeby)にデプロイされています。

Webブラウザから体験いただけます。  
[https://gmocloud-adp.github.io/space-nft-github-pages/](https://gmocloud-adp.github.io/space-nft-github-pages/ "https://gmocloud-adp.github.io/space-nft-github-pages/")

※送信の機能はありますがデモで表示されているNFTについては、すべて私が所有しているのでデモを利用される方は送信の機能は利用できません。(もし、テストで欲しい方などがいらっしゃいましたら別途ご連絡ください)

<h4 id="outline_1__3_0_1">生成される惑星について</h4>

![](images/1234-1024x644.png)

デモの中で表示されている惑星は、トークンを持っているウォレットアドレス毎に生成されます。  
（また色や種類についてはウォレットアドレスに応じて変化します）  
ジェネレーター: [https://playcanv.as/b/z9jRm9I5/](https://playcanv.as/b/z9jRm9I5/ "https://playcanv.as/b/z9jRm9I5/")

<h4 id="outline_1__3_0_2">制作人数</h4>

<ul>
<li>企画周り 1名</li>
<li>フロントエンドエンジニア (PlayCanvasを使用したシーンの作成 / HTML, CSS , JavaScript) 1名、</li>
<li>テクニカルアーティスト（各惑星の3Dモデリング / パーティクル周り) 1名</li>
<li>バックエンド（ブロックチェーン) １名</li>
</ul>

制作は上記の4名で作成しました。私はこの中のフロントエンド部分を担当しました。

<h4 id="outline_1__3_0_3">使用ライブラリ</h4>

開発環境として「[PlayCanvas](https://playcanvas.jp/ "PlayCanvas")」「[web3.js](https://github.com/ChainSafe/web3.js "web3.js")」を利用して実装を行いました。

<h4 id="outline_1__3_0_4">PlayCanvas</h4>

PlayCanvasはWebGLのゲームエンジンです。エンジンはOSSで公開をされており、WebGLのライブラリとしてはThree.jsやBabylon.jsと並んで紹介をされることが多いです。3DモデルをPlayCanvasを利用してどのように描画をしているのかをコードを交えて紹介をします。

<h4 id="outline_1__3_0_5">web3.js</h4>

Metamaskの情報の確認及び、JavaScriptでスマートコントラクトに接続をするためにweb3.jsを使用します。web3.jsの利用方法はnpmパッケージをインストールをするかCDN経由で利用できます。[GitHub](https://github.com/ChainSafe/web3.js/releaseshttp:// "GitHub")で公開されている`.js`ファイルをCDN経由で読み込みます。

<h2 id="outline_1__4">PlayCanvasとweb3.jsを組み合わせてNFTを可視化する方法について</h2>

![](images/green-man-1024x559.png)

PlayCanvasとweb3.jsを使用してトークンの中身の3Dモデルを表示するまでの方法を紹介します。  
今回はサンプルとしてもう一つ表示までを行う単純なプロジェクトを作成ました。使用するのは単純に`Camera`と`ライト`を設置だけをしているプロジェクトです。こちらに下記のスクリプトを追加してNFT、`Green Man`を描画します。  
[サンプルプロジェクト](https://playcanvas.com/project/828210 "PlayCanvasプロジェクト")(PlayCanvasのアカウントを作成後見ることができます。)

<pre><code class="language-javascript line-numbers">class PlayCanvasNft extends pc.ScriptType {

  async initialize(){

      // Metamaskのウォレットに接続
      const web3 = new Web3(window.ethereum);
      const accounts = await window.ethereum.request({ method: "eth_requestAccounts" });

      // 残高の確認
      const balance = await web3.eth.getBalance(accounts[0]);

      // スマートコントラクトをABIとコントラクトアドレスを使用してデプロイされたモデルを読み込み
      const contract = new web3.eth.Contract(
        JSON.parse(this.abi),
        this.contractAddress
      );

      // トークンのURLを取得
      const tokenId = "0"; // トークンID: 0, 1, 2, 3, 4, 5....
      const tokenUri = await contract.methods.tokenURI(tokenId).call();

      // メタデータの読み込み
      const metadata = await (await fetch(tokenUri)).json();

      // モデルの表示
      // animation_url: モデルデータ(glb) image:サムネイル name: デプロイ時に作成したトークンの名前
      const {animation_url, image, name} = metadata
      this.app.assets.loadFromUrlAndFilename(animation_url,`${name}.glb`, "container", (err, asset) =&gt; {
          const entity = asset.resource.instantiateRenderEntity({
              castShadows: false,
          });
          this.app.root.addChild(entity);
      });


        // 所有者の確認
        const owner = await contract.methods.ownerOf(tokenId).call();
    }
}

pc.registerScript(PlayCanvasNft);
PlayCanvasNft.attributes.add("abi", {type: "string"});
PlayCanvasNft.attributes.add("contractAddress", {type: "string"})
</code></pre>

<h5 id="outline_1__4_0_5_1">1. web3.jsからMetamaskに接続 &amp; 残高の確認をする</h5>

`web3.eth.getBalance`を実行して現在のウォレットの残高を確認できます。

<pre><code class="language-javascript line-numbers">const web3 = new Web3(window.ethereum);
accounts = await window.ethereum.request({ method: "eth_requestAccounts" })
await web3.eth.getBalance(accounts[0])
</code></pre>

<h3 id="outline_1__4_1">2. スマートコントラクトへのアクセス</h3>

[デプロイされたスマートコントラクト](/3d_nft/ "デプロイされたスマートコントラクト")にアクセスをするには、`abi`と`コントラクトアドレス`を使用して、スマートコントラクトへアクセスをします。

<pre><code class="language-javascript line-numbers">const contract = new web3.eth.Contract(
    [   {       "inputs": [],       "stateMutability": "nonpayable",        "type": "constructor"   },  {       "anonymous": false,         "inputs": [             {               "indexed": true,                "internalType": "address",              "name": "owner",                "type": "address"           },          {               "indexed": true,                "internalType": "address",              "name": "approved",                 "type": "address"           },          {               "indexed": true,                "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "Approval",         "type": "event"     },  {       "anonymous": false,         "inputs": [             {               "indexed": true,                "internalType": "address",              "name": "owner",                "type": "address"           },          {               "indexed": true,                "internalType": "address",              "name": "operator",                 "type": "address"           },          {               "indexed": false,               "internalType": "bool",                 "name": "approved",                 "type": "bool"          }       ],      "name": "ApprovalForAll",       "type": "event"     },  {       "inputs": [             {               "internalType": "address",              "name": "to",               "type": "address"           },          {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "approve",      "outputs": [],      "stateMutability": "nonpayable",        "type": "function"  },  {       "inputs": [             {               "internalType": "string",               "name": "tokenURI",                 "type": "string"            }       ],      "name": "createCollectible",        "outputs": [            {               "internalType": "uint256",              "name": "",                 "type": "uint256"           }       ],      "stateMutability": "nonpayable",        "type": "function"  },  {       "inputs": [             {               "internalType": "address",              "name": "from",                 "type": "address"           },          {               "internalType": "address",              "name": "to",               "type": "address"           },          {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "safeTransferFrom",         "outputs": [],      "stateMutability": "nonpayable",        "type": "function"  },  {       "inputs": [             {               "internalType": "address",              "name": "from",                 "type": "address"           },          {               "internalType": "address",              "name": "to",               "type": "address"           },          {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           },          {               "internalType": "bytes",                "name": "_data",                "type": "bytes"             }       ],      "name": "safeTransferFrom",         "outputs": [],      "stateMutability": "nonpayable",        "type": "function"  },  {       "inputs": [             {               "internalType": "address",              "name": "operator",                 "type": "address"           },          {               "internalType": "bool",                 "name": "approved",                 "type": "bool"          }       ],      "name": "setApprovalForAll",        "outputs": [],      "stateMutability": "nonpayable",        "type": "function"  },  {       "anonymous": false,         "inputs": [             {               "indexed": true,                "internalType": "address",              "name": "from",                 "type": "address"           },          {               "indexed": true,                "internalType": "address",              "name": "to",               "type": "address"           },          {               "indexed": true,                "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "Transfer",         "type": "event"     },  {       "inputs": [             {               "internalType": "address",              "name": "from",                 "type": "address"           },          {               "internalType": "address",              "name": "to",               "type": "address"           },          {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "transferFrom",         "outputs": [],      "stateMutability": "nonpayable",        "type": "function"  },  {       "inputs": [             {               "internalType": "address",              "name": "owner",                "type": "address"           }       ],      "name": "balanceOf",        "outputs": [            {               "internalType": "uint256",              "name": "",                 "type": "uint256"           }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [],       "name": "baseURI",      "outputs": [            {               "internalType": "string",               "name": "",                 "type": "string"            }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "getApproved",      "outputs": [            {               "internalType": "address",              "name": "",                 "type": "address"           }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "address",              "name": "owner",                "type": "address"           },          {               "internalType": "address",              "name": "operator",                 "type": "address"           }       ],      "name": "isApprovedForAll",         "outputs": [            {               "internalType": "bool",                 "name": "",                 "type": "bool"          }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [],       "name": "name",         "outputs": [            {               "internalType": "string",               "name": "",                 "type": "string"            }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "ownerOf",      "outputs": [            {               "internalType": "address",              "name": "",                 "type": "address"           }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "bytes4",               "name": "interfaceId",              "type": "bytes4"            }       ],      "name": "supportsInterface",        "outputs": [            {               "internalType": "bool",                 "name": "",                 "type": "bool"          }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [],       "name": "symbol",       "outputs": [            {               "internalType": "string",               "name": "",                 "type": "string"            }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "uint256",              "name": "index",                "type": "uint256"           }       ],      "name": "tokenByIndex",         "outputs": [            {               "internalType": "uint256",              "name": "",                 "type": "uint256"           }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [],       "name": "tokenCounter",         "outputs": [            {               "internalType": "uint256",              "name": "",                 "type": "uint256"           }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "address",              "name": "owner",                "type": "address"           },          {               "internalType": "uint256",              "name": "index",                "type": "uint256"           }       ],      "name": "tokenOfOwnerByIndex",      "outputs": [            {               "internalType": "uint256",              "name": "",                 "type": "uint256"           }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [             {               "internalType": "uint256",              "name": "tokenId",              "type": "uint256"           }       ],      "name": "tokenURI",         "outputs": [            {               "internalType": "string",               "name": "",                 "type": "string"            }       ],      "stateMutability": "view",      "type": "function"  },  {       "inputs": [],       "name": "totalSupply",      "outputs": [            {               "internalType": "uint256",              "name": "",                 "type": "uint256"           }       ],      "stateMutability": "view",      "type": "function"  } ],
    0xcf56775AB6BfB3c05045e1dE5A226d9d08F0A897
);
</code></pre>

ブロックチェーン側の担当をされている方にスマートコントラクトのデプロイを行っていただきました。  
abi(JSON形式)とコントラクトアドレスを使用してデプロイされたスマートコントラクトにアクセスをします。

<blockquote><p>
  abi: コントラクトにおけるアプリケーションバイナリインターフェース(Application Binary Interface, ABI)はイーサリアムエコシステム内でコントラクトに接続するスタンダードなインターフェースです。コントラクトもABIもブロックチェーン外で作成され、ABIはコントラクトとコントラクトを接続するために使用されます。 <a class="wp-editor-md-post-content-link" href="https://solidity-jp.readthedocs.io/ja/latest/abi-spec.html" title="https://solidity-jp.readthedocs.io/ja/latest/abi-spec.html">https://solidity-jp.readthedocs.io/ja/latest/abi-spec.html</a>
</p></blockquote>

<h3 id="outline_1__4_2">3. NFTのメタデータを取得</h3>

`トークンID`と`tokenURI`を使用してメタデータの情報を取得します。  
HTTPのリクエストを送ることでメタデータをで取得できます。

<pre><code class="language-javascript line-numbers">const tokenId = 0; // トークンID: 0, 1, 2, 3, 4, 5....
const tokenUri = await contract.methods.tokenURI(tokenId).call(); // https://ipfs.io/ipfs/QmPGTGVrspsnYm7JNobPSQ4pHnfmAXxh4CPMqbGz2TZFCA

// メタデータの読み込み
const metadata = await (await fetch(tokenUri)).json(); 
/*
{
  "name": "Green man",
  "image": "https://ipfs.io/ipfs/QmVRhTsedPSDFAG5fub9pQdXxuroCqU4c1Ff2LgqCAwmyh",
  "animation_url": "https://ipfs.io/ipfs/QmVjARX3ZXTGTdUn1US4osSXtBieYZMNZDN83vNoXFpqro"
}
*/
</code></pre>

3Dモデルのデータについては直接データを保存せず、参照先のURIを保存しています。トークンIDから利用してメタデータを取得します。今回は、JSON形式のレスポンスの`animation_url`に3Dモデルファイルが入っています。

<h3 id="outline_1__4_3">4. 3DモデルをPlayCanvasで表示する</h3>

PlayCanvasではglb形式については、URLから直接読み込みできます。`loadFromUrlAndFilename`関数を使用して、URLから3Dモデルを読み込みます。他のマーケットに準拠を`animation_url`に設定してあるURIからをPlayCanvasで3Dモデルを読み込むことで3D空間上に配置することができます。

<pre><code class="language-javascript line-numbers">const {animation_url, name} = metadata
this.app.assets.loadFromUrlAndFilename(animation_url,`${name}.glb`, "container", (err, asset) =&gt; {
    const entity = asset.resource.instantiateRenderEntity({
            castShadows: false,
    });
  this.app.root.addChild(entity);
});
</code></pre>

![](images/takashi-1024x669.png)

この流れでNFTをPlayCanvasで表示までを行うことができます。  
サンプルについては[こちら](https://playcanv.as/p/33z9UkpT/ "こちら")をご覧ください。

<h3 id="outline_1__4_4">NFTの交換について</h3>

<h4 id="outline_1__4_4_1">所有者の確認</h4>

`ownerOf`を実行することで`トークンID`から所有者のウォレットアドレスを確認ができます。

<pre><code class="language-javascript line-numbers">const tokenId = 0;
const owner = await contract.methods.ownerOf(tokenId).call(); // 0x0072Feb18fC0d04F6afD7981E9EA2A406d275504
</code></pre>

<h4 id="outline_1__4_4_2">NFTの送信</h4>

所有しているNFTを送信をするには、`トークンID`と、送り先の`ウォレットアドレス`を指定して`transferFrom`実行することでNFTの送信をできます。

<pre><code class="language-javascript line-numbers">const tokenId = 0;
// 送信元のアドレス
const from = "0x0072Feb18fC0d04F6afD7981E9EA2A406d275504"
// 送信先のアドレス
const to = "0x45ef54eF9CB1Bb1757156C242612AbF50435183f"
await contract.methods.transferFrom(from, to, tokenId).send({from})
</code></pre>

<h4 id="outline_1__4_4_3">テストネット用のETHを貰う方法</h4>

送信の際に必要なテストネット(Rinkeby)のGAS代(ETH)は下記の方法で貰うことができます。トークンの送信などをする場合には必要となります。下記の手順でテストネット用のETHを貰うことができるので下記の手順で取得します。

<ol>
<li><a class="wp-editor-md-post-content-link" href="https://faucet.rinkeby.io/" title="配布元">配布元</a>のウェブページにアクセス</li>
</ol>

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-09-07-12.25.39.png)

<ol start="2">
<li>SNSにウォレットアドレスを書き込み</li>
</ol>

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-09-07-11.58.21.png)

こちらのURLにアクセスをするとSNSのURLを入力するフォームが出ているページが表示されます。SNSでテストネットのウォレットアドレスを書き込みます。

<ol start="3">
<li>Give me Etherをクリック</li>
</ol>

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2021-09-07-11.58.33.png)

書き込んだSNSの投稿URLを入力して、Give Me Etherをクリックします。  
これで下記の量のETHを必要に応じて貰うことができます。

<pre><code class="line-numbers">3 Ethers / 8 hours
7.5 Ethers / 1day
18.75 Ethers / 3days
</code></pre>

今回は、3Ethers / 8hoursを選択します。  
これで、自分のウォレットにテストネット用のETHが送金されます。

<h3 id="outline_1__4_5">あとがき</h3>

このような形でNFTを可視化と交換のデモを作成してみました。  
なにかありましたら[@mxcn3](https://twitter.com/mxcn3 "@mxcn3")へお願いします。

今回初めてOpenSeaやスマートコントラクトを使用させていただきましたが、OpenSea等のマーケットを見ているとHTML5ゲームも出品されており、様々なプロジェクトがNFTで出品されていることを知ることができました。
