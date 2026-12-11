---
title: EUと比較して見る日本のVC/EAAの現在地
published: '2026-12-04'
updated: '2026-12-08'
categories:
- decentralized-identity
summary: こんにちは。GMOグローバルサイン・ホールディングスCTO室でVerifiable Credentialsの研究開発をしている神沼@t_kanumaです。 これまで本ブログでは、EUDI Wallet ARF(Architecture
  and Ref […]
cover: images/EU-Japan-digital-identity-wallet-768x407.png
thumbnail: images/EU-Japan-digital-identity-wallet-375x199.png
legacy_images:
  eudiw-japan-1-1-1024x567.png: /wp-content/uploads/2026/11/eudiw-japan-1-1-1024x567.png
  eudiw-japan-2-1-fixed-2-1024x567.png: /wp-content/uploads/2026/12/eudiw-japan-2-1-fixed-2-1024x567.png
  EU-Japan-digital-identity-wallet-768x407.png: /wp-content/uploads/2026/11/EU-Japan-digital-identity-wallet-768x407.png
  EU-Japan-digital-identity-wallet-375x199.png: /wp-content/uploads/2026/11/EU-Japan-digital-identity-wallet-375x199.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-1"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> </a><ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> 1. グローバルのマクロトレンド</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2"><span class="outline__number">1.2</span> 2. 「3階建て」で見るEUと日本の比較</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_1"><span class="outline__number">1.2.1</span> 1階: 物理カード</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2"><span class="outline__number">1.2.2</span> 2階: VCとしてのNational Digital Identity</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2_1"><span class="outline__number">1.2.2.1</span> マイナンバーカードのmdoc化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2_2"><span class="outline__number">1.2.2.2</span> 対面での属性提示ユースケース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2_3"><span class="outline__number">1.2.2.3</span> オンラインでの属性提示ユースケース</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_2_4"><span class="outline__number">1.2.2.4</span> まとめ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_3"><span class="outline__number">1.2.3</span> 3階: 民間・行政のEAA</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_3_1"><span class="outline__number">1.2.3.1</span> 課題整理の現在地</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_3_2"><span class="outline__number">1.2.3.2</span> 具体的な実証例</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_2_4"><span class="outline__number">1.2.4</span> 1階〜3階のまとめ</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_3"><span class="outline__number">1.3</span> 3. 推進体制の違い</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_4"><span class="outline__number">1.4</span> 4. おわりに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_5"><span class="outline__number">1.5</span> 5. 出典</a></li></ul></li></ul>
</div>

<h1 class="wp-block-heading" id="outline_1__1"></h1>

こんにちは。GMOグローバルサイン・ホールディングスCTO室でVerifiable Credentialsの研究開発をしている神沼[@t\_kanuma](https://x.com/t_kanuma)です。

これまで本ブログでは、EUDI Wallet ARF(Architecture and Reference Framework)のアップデートを、以下のようにv2.8.0まで追いかけてきました。

<ol class="wp-block-list">
<li><a href="/domain-overall-keri/">2024年の分散型アイデンティティ領域の潮流の考察とKERIについて</a>(2024-10-28)</li>
<li><a href="/catchup-eic-arf-2025/">EUDIW ARF v2やEIC2025に関するキャッチアップ</a>(2025-07-01)</li>
<li><a href="/eudiw-arf-v2-wua/">EUDIW ARF v2におけるWallet Unit Attestationの整理</a>(2025-08-20)</li>
<li><a href="/eudiw-arf-update-24-26/">EUDIW ARFのアップデートを追ってみる(v2.4〜v2.6)</a>(2026-03-17)</li>
<li><a href="/eudiw-arf-update-26-27/">EUDIW ARFのアップデートを追ってみる(v2.6〜v2.7.3)</a>(2026-06-26)</li>
<li><a href="/eudiw-arf-update-27-28/">EUDIW ARFのアップデートを追ってみる(v2.7.3〜v2.8.0)</a>(2026-07-03)</li>
</ol>

現在はv2.9を経てv3.0まで進んでおり、引き続き追っていきたいところですが、その前に、日本の状況を整理して自分なりに理解しておきたいと思いました。そこで本稿では一度EUDIWから離れ、**EUと比較しながら日本のVerifiable Credential(VC)/Electronic Attestation of Attributes(EAA・電子属性証明書)の現在地を整理**してみたいと思います。

あくまで私個人の見解であり、所属組織を代表するものではない点をあらかじめお断りしておきます。また誤った理解や古い情報があれば、ぜひコメント等でご指摘いただければ幸いです。

<h2 class="wp-block-heading" id="outline_1__1_1">1. グローバルのマクロトレンド</h2>

この点は上記1の拙著でも触れましたが、日本の現在地を見る前の前提として、VC分野全体のマクロなトレンドを改めて簡単に振り返っておきます。私の理解では、おおよそ以下の3つのフェーズに整理できると思います。

<ol class="wp-block-list">
<li><strong>2017年頃〜: ブロックチェーン・DID/VCブームの時代</strong>
<ul class="wp-block-list">
<li>スマートフォンの普及とブロックチェーンへの期待を背景に、「クレデンシャルをスマートフォンに集約し、信頼の基盤にブロックチェーンを使う」というDID/VCのアプローチが登場しました。</li>
<li>ただ、既存のWebとのギャップが大きく、ボトムアップでの普及には至らなかったと認識しています。</li>
</ul>
</li>
<li><strong>〜2023年頃: 既存Web技術への回帰</strong>
<ul class="wp-block-list">
<li>ブロックチェーンとDID単体は主流の座を退き、代わってOAuth2/OIDCの延長線上にあるOID4VC、SD-JWTといった技術標準が台頭しました。</li>
<li>信頼の基盤も、ブロックチェーンからPKIやX.509証明書といった既存のモデルへと回帰しています。</li>
</ul>
</li>
<li><strong>2024年〜: 政府主導のTrust Framework期</strong>
<ul class="wp-block-list">
<li>EUのEUDI Wallet、米国のmDL、GLEIFのvLEIのように、公的機関やガバナンス団体がトップダウンで主導して普及を進めるフェーズに入りました。</li>
<li>技術思想は多様ですが(EUDIWはPKIベース、vLEIはKERIという自律分散的なモデル)、いずれもTrust Frameworkを軸に普及を図っている点は共通していると考えます。</li>
</ul>
</li>
</ol>

簡単に図示すると、以下のような流れです。

<figure class="wp-block-image size-large"><img alt="" class="wp-image-8315" decoding="async" fetchpriority="high" height="567" src="images/eudiw-japan-1-1-1024x567.png" width="1024"/></figure>

日本もこのグローバルなトレンドに沿う形で動いていると言えると思います。

<h2 class="wp-block-heading" id="outline_1__1_2">2. 「3階建て」で見るEUと日本の比較</h2>

日本の立ち位置を考える上で、VCのエコシステムを「3階建ての構造」のモデルで捉えてみます。簡単に図示すると、以下のようなイメージです。

<figure class="wp-block-image size-large"><img alt="" class="wp-image-8408" decoding="async" height="567" src="images/eudiw-japan-2-1-fixed-2-1024x567.png" width="1024"/></figure>

この階層ごとにEUと日本を比較しながら見ていきたいと思います。

<h3 class="wp-block-heading" id="outline_1__1_2_1">1階: 物理カード</h3>

1階に位置するのは、国民IDそのものとしての物理カードです。これが2階のVCとしての国民ID(いわゆるPID、Person Identification Data)を発行するための本人確認の基盤であり、**ある種Root of Trustとしての役割**を担っていると考えます。この1階がしっかりしているほど、2階で発行されるVCの信頼性も高まる、という構造だと理解しています。

具体的には、EUでは各加盟国が発行する国民IDカード(eIDカード)がこれに該当し、日本ではマイナンバーカードが該当します。

<p class="wp-block-paragraph">ここは日本にとって強みと言える部分だと思います。デジタル大臣記者会見(2026年10月)<a href="#ref-1">[1]</a>によれば、マイナンバーカードの保有率は2026年8月末時点で<strong>約84%</strong>に達しており、本人確認の起点となる強固なアンカーはほぼ完成していると考えられます。</p>

<h3 class="wp-block-heading" id="outline_1__1_2_2">2階: VCとしてのNational Digital Identity</h3>

<h4 class="wp-block-heading" id="outline_1__1_2_2_1">マイナンバーカードのmdoc化</h4>

2階は、1階の物理カードを元にしたスマートフォン上の国民ID相当のVCです。EUDIWではこれをPID(Person Identification Data)と定義しています。一方、日本では、マイナンバーカードの券面情報(氏名・住所・生年月日・性別・顔写真)を電子的に表現したmdocがこれに相当すると認識しています。

このmdocをiPhone・Androidへ搭載する(発行する)手続きは、1階の物理カードによる当人認証を経て行われます。具体的には、物理マイナンバーカードのICチップをNFCで読み取り(チップ内の鍵を用いたチャレンジレスポンスにより、カードの所持そのものを暗号学的に証明)、カードの暗証番号・署名用パスワードを入力し、さらに顔の動作による生体的な生存確認を組み合わせた手続きが必要です[[2]](#ref-2)。1階で既に完了している身元確認の結果に、こうした当人認証を通じて依拠する形で2階のVCが発行される、という構図の具体例だと言えると思います。

タイムラインで見ると、日本は2025年6月に「iPhoneのマイナンバーカード」の提供を開始[[3]](#ref-3)し、国際標準であるISO/IEC 18013-5のmdoc形式を採用しました。2026年10月にはAndroid版も提供開始[[4]](#ref-4)しており、格納先もiPhoneではApple Wallet、AndroidではGoogle Walletと、それぞれのOS標準のウォレットアプリが使われています。利用者数は2026年8月末時点で**約850万人**に達しており[[1]](#ref-1)、他国の状況と比べても早いタイミングでの立ち上がりと言えると思います。

<h4 class="wp-block-heading" id="outline_1__1_2_2_2">対面での属性提示ユースケース</h4>

日本のmdocは、現状ISO/IEC 18013-5のmdoc**データモデル**に準拠した構造を採用しており[[5]](#ref-5)、提示方式も**対面でのNFC/Bluetooth通信のみ**に対応している模様です(ただし、この提示フロー自体がISO/IEC 18013-5が定める”device retrieval”の手順に厳密に準拠しているかは、公開資料からは確認できませんでした)。

Verifier側のアプリ「対面確認アプリ」[[6]](#ref-6)自体は、2024年8月20日に1Fの物理カード(カメラでの券面読み取り+ICチップのNFC読み取り)向けに一般提供を開始しました[[7]](#ref-7)。mdoc(スマートフォン搭載カード)の提示検証への対応は、そこから約1年後の2025年8月5日に追加されています[[8]](#ref-8)。

ただし、この対面確認アプリは完全にオフラインで完結する仕組みではないようです。公式FAQ[[6]](#ref-6)によれば、物理カードはインターネットに接続できない場所でも確認できる一方、スマートフォン搭載カードは、インターネットに接続できない場所では確認できないとされています。また報道[[9]](#ref-9)によれば、検証する側・される側の双方の端末でインターネット接続が必要とのことです。これはやや意外でした。Appleの公式セキュリティ文書[[10]](#ref-10)では、「IDs in Apple WalletはISO/IEC 18013-5の”device retrieval”プロセスに準拠しており、これにより提示時にサーバー通信を行う必要がなくなる。これはユーザーがAppleや発行者に追跡されることを防ぐためだ」と明記されているからです。Apple側はこう説明している一方、日本の対面確認アプリでは、提示する側(Holder)も含めてインターネット接続が必須とされており、なぜHolder側の通信が必要なのか、その具体的な理由は公開資料からは断定できませんでした。

2026年10月時点でダウンロード数は約60万件に達している一方、具体的にどの事業者が導入しているかは公表されておらず、mdocの検証が実際に活用されている事例も、確認できる範囲では見当たりませんでした[[11]](#ref-11)。

<h4 class="wp-block-heading" id="outline_1__1_2_2_3">オンラインでの属性提示ユースケース</h4>

日本のmdocは現状、オンライン提示を可能にするISO/IEC TS 18013-7には対応していない模様であり、オンラインでの属性提示は実現していないと認識してます。ただし「今後も対応しない」と言い切れるわけではなく、デジタル庁の検討会(2026年8月20日開催の第8回)の資料4「Androidのマイナンバーカードの基本方針について」からは、Android版mdocの展開に合わせてISO/IEC 18013-7 Annex C(オンライン提示)やW3C Digital Credentials APIへの対応が、サービス開始後の今後の方針として挙げられていると読み取れます[[12]](#ref-12)。

この点、EUDI WalletのPIDは、最初から対面(ISO/IEC 18013-5のproximity提示)・オンライン(OpenID4VPによるremote提示)いずれにも対応する設計になっています[[14]](#ref-14)。**つまりは日本は現状対面限定、EUは対面・オンライン両対応という違いがあると理解できます。**

<h4 class="wp-block-heading" id="outline_1__1_2_2_4">まとめ</h4>

<p class="wp-block-paragraph">まとめると、2階における属性提示の現在地は、<strong>スマートフォンへの搭載と対面でのVerifier対応という片翼は実現したものの、オンラインVerifierへの広がりというもう片翼はこれから、</strong>という段階にあると考えます。</p>

<h3 class="wp-block-heading" id="outline_1__1_2_3">3階: 民間・行政のEAA</h3>

<h4 class="wp-block-heading" id="outline_1__1_2_3_1">課題整理の現在地</h4>

ここでは1階・2階で見た強固な本人確認基盤の上に、具体的にどのようなEAAのユースケースや実証が生まれているかを見ていきます。

EUでは、欧州委員会主導のもと、計6つのコンソーシアムによるLarge Scale Pilots[[15]](#ref-15)が数年にわたり行われてきました。重要なのは、**ここで得られた実証結果がARFや関連するRegulationの改訂に継続的にフィードバックされ、実証と制度が一体となって回っているサイクル**だと考えます。

一方、日本においてはまだリスク・課題の整理段階にあると考えられます。デジタル庁は2025年10月に、VC・DIW利活用において想定されるリスクや、その技術面・運用面の対策を議論する「属性証明の課題整理に関する有識者会議」[[16]](#ref-16)を発足させ、2026年4月には初年度(2025年度)の報告書[[17]](#ref-17)を公表しています。2026年9月には次年度(2026年度)の第1回の会合も開催されており[[18]](#ref-18)、議論が継続されています。

この中では、住民票の写しのように行政が発行するVCを民間に提示する「官から民」と、就労証明書のように民間が発行するVCを行政に提示する「民から官」という2方向で、取り組むべき事項が整理されています[[17]](#ref-17)。なお、住民票の写しVC・就労証明書VCはいずれも、事務局が議論の題材として提示した架空のユースケースであり、デジタル庁自身も「仕様・実装等は架空のものであり、実際のユースケースの仕様・実装等を決定するものではない」としています[[17]](#ref-17)。あくまで一般的な論点(VC発行・Walletに求める要件など)を洗い出すための例示であり、全体としてまだユースケースの整理・論点出しの段階である模様です。

なお、政府主導の検討対象としては、2026年7月に閣議決定された「デジタル社会の実現に向けた重点計画」[[19]](#ref-19)において、運転免許証の情報をスマートフォンに記録する「モバイル運転免許証」の実現にも取り組むとされています[[20]](#ref-20)。アメリカの各州で実運用されているmDLの日本版だと認識してますが、開始時期や具体的な仕様はまだ公表されておらず、あくまで検討・取り組みの段階の模様です。

<h4 class="wp-block-heading" id="outline_1__1_2_3_2">具体的な実証例</h4>

もっとも、制度整理が道半ばであることと、個別分野での実証が先行して進むことは矛盾するものではないと思います。むしろ日本では、公式なルール整備を待たずに個別分野で実証を先行させ、そこで得た知見を今後制度側に反映させていくことが期待される段階にあると言えると思います。**ここから、実際に進んでいる具体的な実証例を3つ取り上げて見ていきます。**

<p class="wp-block-paragraph"><strong>1つ目は教育分野です。</strong>2026年3月にデジタル庁による報告会が行われた「マイナンバーカードを活用した在学資格証明デジタル化実証実験」<a href="#ref-21">[21]</a>があります。大阪大学など複数の大学が参加し、大学が在学証明VCを発行してウォレットに格納し、鉄道やカラオケ店で使える学割クーポンをオンラインで取得する実証が行われています<a href="#ref-22">[22]</a>。この実証では、マイナンバーカード(デジタル認証アプリ経由の当人認証)と、大学が発行する在学証明書VC(属性証明)を組み合わせて本人確認を行う、という二層の構造が取られている模様です。</p>

<p class="wp-block-paragraph"><strong>2つ目は金融分野です。</strong>DID/VC共創コンソーシアムにより金融庁のFinTech実証実験ハブの支援を受けて2024年12月〜2025年3月に実施され、2026年3月に結果が公表された「犯収法に基づく本人確認にVCを用いる実証実験」です<a href="#ref-23">[23]</a><a href="#ref-24">[24]</a>。異なる基盤の組み合わせでもVCの授受・検証ができることが技術的に確認された一方、マイナンバーカードのICチップの読取結果をVCにして後から提示する当初案は、提示のたびにICチップを読み取るわけではないため提示時点での利用者の実在性が担保されないとして、旧ト方式の要件を満たさないとの回答が関係省庁からあったとのことです<a href="#ref-24">[24]</a>。一方、最終的に採用されたX.509証明書をVC形式で受け渡す案(ワ方式)は、適切なリスク評価を行うことを前提に、本人確認方法として認められるとの回答が示されています<a href="#ref-24">[24]</a>。</p>

<p class="wp-block-paragraph"><strong>3つ目は、国際的な相互運用性に関する実証です。</strong>2024年4月の日EUデジタルパートナーシップにおける協力覚書に基づき、EU・日本それぞれで発行されたクレデンシャルが互いの地域で信頼・検証・受理可能かどうかを技術的に確認する目的で、教育関連クレデンシャルを用いた相互運用性のパイロットが実施されています<a href="#ref-25">[25]</a>。2025年12月にクレデンシャルの越境提示、2026年2月に越境発行+提示(6パターン)という2段階で実施されています。IHVモデルで整理すると、Issuer・Verifierはパイロット用にEU・日本それぞれがテスト環境(サンドボックス)に構築したもので(Verifierは大学を想定)、学生がHolderとしてウォレットにクレデンシャルを格納し、双方向(日本の学生がEU側Verifierに提示する場合とその逆)でテストされています。VCの種別は「Learning Credential(LC)」で、IETFのSD-JWT VC形式により選択的開示に対応しています。信頼の確立方法も段階的に検証されており、フェーズ1では発行者・検証者の証明書を事前に設定する方式、フェーズ2ではETSI TS 119 602に基づくTrusted Listを用いる方式が試されています。VCの真正性は、発行者が付与するeシール(またはそれと同等の機能を持つデータ)によって担保されており、日本側は総務省のeシール認定制度に沿った形が取られている模様です。今後の課題としては、署名アルゴリズムや証明書チェーンの整合、複数のTrusted Listを相互参照する仕組みが挙げられています<a href="#ref-25">[25]</a>。</p>

もっとも、こうした実証が積み重なるほど、別の課題も見えてきます。多くの民間企業がEAAを発行し始めると、Verifier側は誰が正当な発行者なのかを簡単には判断できなくなる、という点だと考えます。EUではEUDI Walletのエコシステムにおいて、信頼できる主体を確認するための法的・制度的な枠組みが整備されています。一方、日本では発行者をどう登録・認定するのか、Verifierがその信頼性を共通の方法でどう確認するのか、**こうしたエコシステム全体のガバナンスは、前述の属性証明の課題整理に関する有識者会議を中心に、まだ検討段階にあると理解しています。**

<h3 class="wp-block-heading" id="outline_1__1_2_4">1階〜3階のまとめ</h3>

まとめると、「1階の物理カードと2階のスマホ上のデジタル身元確認基盤までは、少なくともEUと比べて遜色のないペースで整備が進んでいるが、**Verifier側の受け入れを含めた3階のオープンなEAA流通はこれから**」というのが、私の理解する日本の現在地です。

<h2 class="wp-block-heading" id="outline_1__1_3">3. 推進体制の違い</h2>

EUはEUDI WalletやARFという共通の法制度・技術仕様を整備し、トップダウンで加盟国全体への展開を進めている模様です。一方、日本は、上記してきたことをまとめると、官がルール整備を主導し、民が実装・普及を担いながら連携する、というツートラック・役割分担の並行した体制が結果として取られていると思います。

<ul class="wp-block-list">
<li><strong>官</strong>: デジタル庁<a href="#ref-16">[16]</a>がVC/ウォレット活用に向けたルールとガバナンスを検討(有識者会議・技術ワーキンググループ)。総務省はeシール<a href="#ref-26">[26]</a>やタイムスタンプなど一部のトラストサービスの認定制度を所管(eシールの認定制度は2026年3月に運用開始<a href="#ref-27">[27]</a>)。</li>
<li><strong>民</strong>: DID/VC共創コンソーシアムが発行・ウォレット・検証システムを組み合わせた実証を実施。他はユースケースに応じた個別の実証や調達ベースの取り組みが中心。</li>
</ul>

その中で、ルール作りは官、実装と普及は民が担い、その間をつなぐ場で実証結果を共有し制度に反映していくことが、今後の鍵の1つになると思います。前述の通り、EUではLarge Scale Pilotsの実証結果をARFやRegulationへ体系的に反映する仕組みが確立されていますが、日本でも今後、そうした場のますますの整備が期待されると考えます。

<h2 class="wp-block-heading" id="outline_1__1_4">4. おわりに</h2>

本稿では、EUDI Wallet ARFを追いかけてきた視点を一旦離れ、EUとの比較を通じて日本のVC/EAAの現在地を整理してみました。引き続きEUDIW ARFのアップデートと合わせて、日本側の議論の進展もウォッチしていきたいと思います。

どなたかの参考になれば幸いです。

<h2 class="wp-block-heading" id="outline_1__1_5">5. 出典</h2>

<p class="wp-block-paragraph"><a id="ref-1"></a>1. <a href="https://www.digital.go.jp/speech/minister-261002-01">デジタル大臣記者会見</a>(2026年10月)<br/><a id="ref-2"></a>2. <a href="https://services.digital.go.jp/mynumbercard-iphone/add/">iPhoneのマイナンバーカードを追加する</a><br/><a id="ref-3"></a>3. <a href="https://www.digital.go.jp/news/ed0adc91-4d86-4cf6-a551-4961a07b00a2">「iPhoneのマイナンバーカード」の提供を開始</a>(2025年6月)<br/><a id="ref-4"></a>4. <a href="https://www.digital.go.jp/news/11b81446-03fa-46b8-aa46-5a80468d29bb">マイナンバーカードのAndroid版の提供を開始</a>(2026年10月)<br/><a id="ref-5"></a>5. <a href="https://services.digital.go.jp/mynumbercard-check-app/privacy-policy/">マイナンバーカード対面確認アプリ プライバシーポリシー</a>(2024年8月制定)<br/><a id="ref-6"></a>6. <a href="https://services.digital.go.jp/mynumbercard-check-app/">マイナンバーカード対面確認アプリ</a><br/><a id="ref-7"></a>7. <a href="https://www.itmedia.co.jp/mobile/articles/2408/20/news134.html">「マイナンバーカード対面確認アプリ」配信開始 実際に使ってみた</a>(2024年8月)<br/><a id="ref-8"></a>8. <a href="https://services.digital.go.jp/mynumbercard-check-app/news/cbcc9a59601ae50e113bc/">「iPhoneのマイナンバーカード」を確認できるようになりました</a>(2025年8月)<br/><a id="ref-9"></a>9. <a href="https://www.itmedia.co.jp/mobile/articles/2508/05/news098.html">マイナンバーカード対面確認アプリが「iPhoneのマイナンバーカード」による本人確認に対応</a>(2025年8月)<br/><a id="ref-10"></a>10. <a href="https://support.apple.com/guide/security/security-of-ids-in-apple-wallet-secb569bf393/web">Security of IDs in Apple Wallet</a>(2024年5月公開)<br/><a id="ref-11"></a>11. <a href="https://www.watch.impress.co.jp/docs/news/2149394.html">「Androidのマイナンバーカード」ついにスタート　スマホだけで本人確認</a>(2026年10月)<br/><a id="ref-12"></a>12. <a href="https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/963f6b16-1056-4bcf-b22f-dbc11ceaf322/fe02fc65/20260820_meeting_smartphone_mynumbercard_outline_04.pdf">資料4 Androidのマイナンバーカードの基本方針について(マイナンバーカードの機能のスマートフォン搭載に関する検討会 第8回)</a>(2026年8月)<br/><a id="ref-13"></a>13. <a href="https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/963f6b16-1056-4bcf-b22f-dbc11ceaf322/e33b5685/20260820_meeting_smartphone_mynumbercard_summary.pdf">議事概要(マイナンバーカードの機能のスマートフォン搭載に関する検討会 第8回)</a>(2026年8月)<br/><a id="ref-14"></a>14. <a href="https://eudi.dev/3.0.0/annexes/annex-2/annex-2.02-high-level-requirements-by-topic/">EUDI Wallet ARF Annex 2.02 (High-Level Requirements by Topic)</a>(v3.0.0、2026年7月)<br/><a id="ref-15"></a>15. <a href="https://ec.europa.eu/digital-building-blocks/sites/pages/viewpage.action?navigatingVersions=true&amp;pageId=920064585">Large Scale Pilot Projects</a><br/><a id="ref-16"></a>16. <a href="https://www.digital.go.jp/councils/vc-diw-governance">属性証明の課題整理に関する有識者会議</a>(2025年10月発足)<br/><a id="ref-17"></a>17. <a href="https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/57957c69-60d3-4f0e-8a06-69f6f2ae58ea/a30cd98e/20260409_meeting_vc-diw-governance_outline_01.pdf">令和7年度 属性証明の課題整理に関する有識者会議 報告書</a>(2026年4月)<br/><a id="ref-18"></a>18. <a href="https://www.digital.go.jp/councils/vc-diw-governance/c164f224-cd22-4d66-9d50-1c1b42daca65">属性証明の課題整理に関する有識者会議(令和8年度第1回)</a>(2026年9月)<br/><a id="ref-19"></a>19. <a href="https://www.digital.go.jp/policies/priority-policy-program/">デジタル社会の実現に向けた重点計画</a><br/><a id="ref-20"></a>20. <a href="https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/5ecac8cc-50f1-4168-b989-2bcaabffe870/208168e8/20260721_policies_priority_outline_03.pdf">デジタル社会の実現に向けた重点計画</a>(2026年7月閣議決定)<br/><a id="ref-21"></a>21. <a href="https://www.digital.go.jp/assets/contents/node/information/field_ref_resources/70379386-90df-43f0-8a06-9b6597e011c0/833aaf6d/20260324_news_mynumbercard-usage_outline_01.pdf">マイナンバーカードを活用した在学資格証明デジタル化実証実験 メディア向け報告会</a>(2026年3月)<br/><a id="ref-22"></a>22. <a href="https://www.d3c.osaka-u.ac.jp/2026/03/digital_agency_poc/">デジタル庁の実証実験に参加しました(大阪大学 D3センター)</a>(2026年3月)<br/><a id="ref-23"></a>23. <a href="https://www.tr.mufg.jp/houjin/dvcc/pdf/houkokusho.pdf">DID/VC共創コンソーシアム 金融庁FinTech実証実験ハブ結果報告書(犯収法に基づく本人確認にVCを用いる実証実験)</a>(2026年3月)<br/><a id="ref-24"></a>24. <a href="https://www.fsa.go.jp/news/r7/sonota/20260313-01/20260313-01.html">「FinTech実証実験ハブ」支援決定案件の実験結果について(金融庁)</a>(2026年3月)<br/><a id="ref-25"></a>25. <a href="https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/a238993a-8e6a-455c-b3d3-bbebf6ef273e/8f6850a1/20260716_policies_trust_report_01.pdf">デジタル庁 教育クレデンシャルに関するデジタルID実証プロジェクト報告書</a>(2026年7月)<br/><a id="ref-26"></a>26. <a href="https://www.soumu.go.jp/main_content/000942601.pdf">eシールに係る検討会 最終取りまとめ</a>(2024年4月公表)<br/><a id="ref-27"></a>27. <a href="https://www.soumu.go.jp/main_sosiki/joho_tsusin/top/ninshou-law/electronic_seal.html">eシールについて(総務省)</a></p>
