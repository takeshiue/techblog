---
title: 3DアートデータをNFT化してOpenSeaで閲覧する
published: '2021-08-31'
updated: '2021-09-06'
categories:
- blockchain
- nft
summary: CTO室の井上です。 NFT（Non-Fungible Token：非代替性トークン）が話題です。このブログでは、3Dゲーム開発エンジンPlayCanvasで作成された3Dアートデータを、P2P分散型ファイルシステムIPFSにアップロードした後にNF
  […]
cover: images/greenman-768x768.png
thumbnail: images/greenman-375x375.png
legacy_images:
  greenman-150x150.png: /wp-content/uploads/2021/08/greenman-150x150.png
  remix.png: /wp-content/uploads/2021/08/remix.png
  pinata2.png: /wp-content/uploads/2021/08/pinata2.png
  animation_url.png: /wp-content/uploads/2021/08/animation_url.png
  compile-522x1024.png: /wp-content/uploads/2021/08/compile-522x1024.png
  deploy-385x1024.png: /wp-content/uploads/2021/08/deploy-385x1024.png
  mint-509x1024.png: /wp-content/uploads/2021/08/mint-509x1024.png
  greenman_opensea.gif.gif: /wp-content/uploads/2021/08/greenman_opensea.gif.gif
  greenman-768x768.png: /wp-content/uploads/2021/08/greenman-768x768.png
  greenman-375x375.png: /wp-content/uploads/2021/08/greenman-375x375.png
---

CTO室の井上です。

NFT（Non-Fungible Token：非代替性トークン）が話題です。このブログでは、3Dゲーム開発エンジンPlayCanvasで作成された3Dアートデータを、P2P分散型ファイルシステムIPFSにアップロードした後にNFT化してマーケットプレイスのOpenSeaで閲覧・取引ができる状態にしてみたいと思います。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> NFT</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> PlayCanvas</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> ERC-721</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> tokenURIとメタデータ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> Remix</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> OpenZeppelin</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> IPFS</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> Pinata</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> OpenSea</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__7_1"><span class="outline__number">7.1</span> Remixでの操作（コンパイル、デプロイ、NFT発行）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7_2"><span class="outline__number">7.2</span> OpenSeaでのNFT表示確認</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> 最後に</a></li></ul>
</div>

<h2 id="outline_1__1">NFT</h2>

NFT（Non-Fungible Token：非代替性トークン）とは、ブロックチェーン上で発行される代替可能性のないデジタルトークン（証票）です。画像等のデジタルアイテムと紐づけることで、ブロックチェーン上でのデジタルアイテムの取引が可能となります。

[NFTとは何かを基礎から徹底解説、なぜデジタルデータに数億円の価値が付くのか？（FinTech Journal）](https://www.sbbit.jp/article/fj/60992 "NFTとは何かを基礎から徹底解説、なぜデジタルデータに数億円の価値が付くのか？")  
[ブロックチェーン×「NFT」〜NFTの基礎と活用事例〜（Trade Log）](https://trade-log.io/blog/1207/ "ブロックチェーン×「NFT」〜NFTの基礎と活用事例")

[Twitter創業者ジャック・ドーシーの最初のTweetが約3億円で落札](https://www3.nhk.or.jp/news/html/20210323/k10012930771000.html)されたり、[デジタルアートが約75億円で落札](https://www.coindeskjapan.com/102139/)されたりと市場が賑わっており、新しいデジタルデータの流通プラットフォームとして注目を集めています。

OpenSea等のNFTマーケットプレイスを利用すれば、Webブラウザ上の操作のみでデジタルデータのNFT化が可能ですが、今回のブログでは自作のNFTスマートコントラクトの作成、実装、デプロイ及びNFT発行の方法を紹介します。

<h2 id="outline_1__2">PlayCanvas</h2>

[PlayCanvas](https://playcanvas.jp/)とは、デスクトップ・モバイルブラウザ向けに作られたHTML／WebGLゲームエンジンです。インタラクティブな2D/3D Webコンテンツを開発するための豊富な機能を備えています。今回は弊社PlayCanvas推進室に用意してもらった3Dアート（glTF形式）をNFT化したいと思います。

![](images/greenman-150x150.png)

<h2 id="outline_1__3">ERC-721</h2>

ERC-721はEthereumブロックチェーン上でNFTを実装するための規格であり、多くのNFTで使用されています。発行するトークンに一意となるトークンIDを付与することで非代替性を実現しています。画像や動画等のデジタルコンテンツを扱うためのメタデータという情報の実装方法も定義されています。このブログでもERC-721を使用してNFTを実装していきます。

最近のEthereumの価格上昇で、メインネットでの操作に高額の費用が必要になっています。今回はテストネットを使用して実装を行います。

[ERC-721公式ドキュメント](https://ethereum.org/ja/developers/docs/standards/tokens/erc-721/ "ERC-721")

<h3 id="outline_1__3_1">tokenURIとメタデータ</h3>

NFT化したいデジタルデータをブロックチェーン上に直接保存をするのは、コストやスケーラビリティの面で現実的ではありません。特に画像等のサイズの大きいデータを保存する場合はEthereumのGas代が増大する問題が発生します。  
ERC-721では各NFTのtokenURIという領域にメタデータをJSON形式で設定できます。メタデータの中にNFTの名前や詳細データ等と共にデジタルデータの保存先（外部サーバー等）を指定することができます。実際のデジタルデータは外部に保存して、それを指し示す情報をメタデータとしてブロックチェーン上に記録した情報をNFTとして取り扱います。

[ERC-721 tokenURI公式ドキュメント](https://eips.ethereum.org/EIPS/eip-721)

<h2 id="outline_1__4">Remix</h2>

[Remix](http://remix.ethereum.org)はスマートコントラクト開発用言語Solidityの統合開発環境で、スマートコントラクトの作成とコンパイルとEthereumブロックチェーンへのデプロイ及び実行をWebブラウザ上で全て実行でき、大変便利です。

![](images/remix.png)

[Contract開発環境（IDE）の活用](https://book.ethereum-jp.net/first_use/realtimecompiler "Contract開発環境（IDE）の活用")

Remixからスマートコントラクトをデプロイする際にEthereumウォレット[Metamask](https://metamask.io/)のインストールが必要になります。

[MetaMaskのインストール](https://book.ethereum-jp.net/appendix/using_metamask "MetaMaskのインストール")

<h2 id="outline_1__5">OpenZeppelin</h2>

OpenZeppelinは、スマートコントラクト開発のための堅牢なオープンソースライブラリであり、様々なタイプのライブラリが用意されています。今回はOpenZeppelinのERC721ライブラリを使用します。

[OpenZeppelin ERC-721公式ドキュメント](https://docs.openzeppelin.com/contracts/2.x/api/token/erc721)  
[OpenZeppelin ERC-721ソースコード](https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC721/ERC721.sol)

以下の通り、OpenZeppelinのライブラリを使用すると、NFT作成のスマートコントラクトを簡潔に実装することができます。

<pre><code class="language-solidity line-numbers">pragma solidity 0.6.6;

import "https://github.com/OpenZeppelin/openzeppelin-contracts/blob/solc-0.6/contracts/token/ERC721/ERC721.sol";

contract SimpleCollectible is ERC721 {
    uint256 public tokenCounter;
    constructor () public ERC721 ("Space", "SPC"){
        tokenCounter = 0;
    }

    function createCollectible(string memory tokenURI) public returns (uint256) {
        uint256 newItemId = tokenCounter;
        _safeMint(msg.sender, newItemId);
        _setTokenURI(newItemId, tokenURI);
        tokenCounter = tokenCounter + 1;
        return newItemId;
    }
}
</code></pre>

<p></p>

<h2 id="outline_1__6">IPFS</h2>

[IPFS（InterPlanetary File System）](https://ipfs.io/)は、P2P分散型ファイルシステムでブロックチェーンのストレージやスケーラビリティの問題を解決する技術として注目されています。ERC-721のメタデータに指定するデジタルデータの保管先をIPFSにすることで、分散型ストレージの非中央集権なNFTを作成することができます。

[IPFS入門](https://ipfs-book.decentralized-web.jp/what_is_ipfs/ "IPFS入門")  
[IPFS ～ハイパーメディアプロトコル～（三井情報株式会社）](https://www.mki.co.jp/knowledge/column90.html "IPFS ～ハイパーメディアプロトコル～（三井情報株式会社）")

<h3 id="outline_1__6_1">Pinata</h3>

[Pinata](https://www.pinata.cloud/)は、IPFSピンニングサービスの一つでWebブラウザ上からIPFSへのファイルのアップロードが可能です。このサービスを使用して3DデータのIPFSへのアップロードを行います。

<img alt="" decoding="async" src="images/pinata2.png"/>

PinataのIPFSアップロード画面

<h2 id="outline_1__7">OpenSea</h2>

[OpenSea](https://opensea.io/)は世界最大手のNFTマーケットプレイスでERC-721の規格で実装されたNFTの閲覧、売買が可能です。ERC-721の規格に準拠したNFTは自動的にOpenSeaにて閲覧・売買が可能となります。

OpenSeaにはテストネットである[Rinkebyのマーケットプレイス](https://testnets.opensea.io/)も用意されています。Gas代をかけずにメインネットと同一の操作やテストが可能です。

ここでOpenSea上で3Dアートモデルを表示する方法を考えたいと思います。[OepeSeaメタデータ公式ドキュメント](https://docs.opensea.io/docs/metadata-standards)を確認します。

![](images/animation_url.png)

`animation_url`に3Dアートモデルの保存先を指定してあげれば良いことが分かります。`animation_url`に3Dアートモデルを保存したIPFSのURIを指定します。

<pre><code class="language-json line-numbers">{
  "name": "Green man",
  "image": "https://ipfs.io/ipfs/QmVRhTsedPSDFAG5fub9pQdXxuroCqU4c1Ff2LgqCAwmyh",
  "animation_url": "https://ipfs.io/ipfs/QmVjARX3ZXTGTdUn1US4osSXtBieYZMNZDN83vNoXFpqro"
}
</code></pre>

<table>
<thead>
<tr>
<th>要素名</th>
<th>詳細</th>
</tr>
</thead>
<tbody>
<tr>
<td>name</td>
<td>NFTの名前</td>
</tr>
<tr>
<td>image</td>
<td>画像のパス</td>
</tr>
<tr>
<td>animation_url</td>
<td>3Dデータのパス</td>
</tr>
</tbody>
</table>

<p></p>

<h3 id="outline_1__7_1">Remixでの操作（コンパイル、デプロイ、NFT発行）</h3>

Remixでのコンパイル実行  
![](images/compile-522x1024.png)

Remixでのスマートコントラクトのデプロイ  
![](images/deploy-385x1024.png)

<p></p>

RemixでのNFT発行  
![](images/mint-509x1024.png)

<h3 id="outline_1__7_2">OpenSeaでのNFT表示確認</h3>

OpenSeaの[NFT画面で3Dアートモデルを表示](https://testnets.opensea.io/assets/0xcf56775ab6bfb3c05045e1de5a226d9d08f0a897/0)することができました。

![](images/greenman_opensea.gif.gif)

<p></p>

<h2 id="outline_1__8">最後に</h2>

このブログでは、主に以下の技術やサービスを利用して3DアートデータのNFT化の方法を紹介しました。皆さんの理解の一助になれば幸いです。

<ul>
<li>ERC-721: Ethereum上でNFTを実装するための規格</li>
<li>Remix: Solidity言語統合開発環境</li>
<li>OpenZeppelin: スマートコントラクト開発用ライブラリ</li>
<li>IPFS: P2P分散型ファイルシステム</li>
<li>Pinata: IPFSピンニングサービス</li>
<li>OpenSea: NFTマーケットプレイス</li>
<li>PlayCanvas: 3Dゲーム開発エンジン</li>
</ul>

最後になりますが、GMOインターネットグループのNFTマーケットプレイス[Adam byGMO](https://adam.jp/ "GMO Adam")のβ版が提供開始しています。こちらのご利用も是非検討をお願いします。
