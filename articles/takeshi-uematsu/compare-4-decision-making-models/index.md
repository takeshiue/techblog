---
title: 意思決定モデル4社を本気で比べてみた
published: '2026-12-10'
updated: '2026-12-11'
categories:
- ai
- decision-model
summary: Jev・Cloudflare Clef・Google Gemini Decision・OpenAI Decisions APIを、文章・画像・音声・動画の100問×3でベンチマーク 植松です。 私は昼ごはんを何にするか決めるのに、毎日だいたい10分か
  […]
cover: images/00-cover-768x432.png
thumbnail: images/00-cover-375x211.png
legacy_images:
  07-models.png: /wp-content/uploads/2026/11/07-models.png
  10-booths.png: /wp-content/uploads/2026/11/10-booths.png
  01-common.png: /wp-content/uploads/2026/11/01-common.png
  12-text-prize.png: /wp-content/uploads/2026/11/12-text-prize.png
  02-text.png: /wp-content/uploads/2026/11/02-text.png
  13-image-prize.png: /wp-content/uploads/2026/11/13-image-prize.png
  03-image.png: /wp-content/uploads/2026/11/03-image.png
  14-audio-prize.png: /wp-content/uploads/2026/11/14-audio-prize.png
  04-conversation.png: /wp-content/uploads/2026/11/04-conversation.png
  05-emotion.png: /wp-content/uploads/2026/11/05-emotion.png
  15-video-prize.png: /wp-content/uploads/2026/11/15-video-prize.png
  06-video.png: /wp-content/uploads/2026/11/06-video.png
  11-receipt.png: /wp-content/uploads/2026/11/11-receipt.png
  08-repeat.png: /wp-content/uploads/2026/11/08-repeat.png
  00-cover-768x432.png: /wp-content/uploads/2026/11/00-cover-768x432.png
  00-cover-375x211.png: /wp-content/uploads/2026/11/00-cover-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> Jev・Cloudflare Clef・Google Gemini Decision・OpenAI Decisions APIを、文章・画像・音声・動画の100問×3でベンチマーク</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> どのモデルに何を入力できるか</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 先に結論</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> どうやって測ったか</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 分野ごとの結果</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__5_1"><span class="outline__number">5.1</span> 文章：Jevが正解率・速さ・費用で首位</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_2"><span class="outline__number">5.2</span> 画像：OpenAIが安くて正確</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_3"><span class="outline__number">5.3</span> 音声：会話内容も感情も両社が同率、応答はClefが速い</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__5_4"><span class="outline__number">5.4</span> 動画：Geminiがすべてで1位</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> 間違え方にも個性がある</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> 約1週間後に測り直しても、順位は同じ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__8"><span class="outline__number">8</span> 注意してほしいこと</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__9"><span class="outline__number">9</span> まとめ</a></li></ul>
</div>

<h2 class="wp-block-heading" id="outline_1__1"><strong>Jev・Cloudflare Clef・Google Gemini Decision・OpenAI Decisions APIを、文章・画像・音声・動画の100問×3でベンチマーク</strong></h2>

<figure class="wp-block-audio"></figure>

植松です。

私は昼ごはんを何にするか決めるのに、毎日だいたい10分かかります。今回の測定では、意思決定モデルに文章の4択を送ってから答えが返るまでは、通信時間を含めて中央値0.3秒でした。人間として少し悔しいので、せめて「どれが一番よく決められるのか」は人間側で決めてやろうと思い、4社を同じ問題で比べてみました。(すべての問題と回答は[GitHub Pages](https://takeshiue.github.io/decisions-benchmark/multimodal-100-20261121/)に掲載しています）

[前回の記事](/cloudflare-clefvsjev/)では、ログ調査の判断を文章だけで比べ、最後に「次は画像の判断を試したい」と書きました。その後、OpenAIのDecisions APIが正式版になり、11月にはGoogleもGemini Decision 1を出しました。予告より登場人物がだいぶ増えたので、画像に加えて音声と動画も試しています。

<h2 class="wp-block-heading" id="outline_1__2">どのモデルに何を入力できるか</h2>

今回比べたのは、質問と選択肢を渡すと答えを1つ選んで返す、次の4モデルです。

<figure class="table-image"><a aria-label="4モデルの対応入力（2026年11月21日測定時点）を拡大" href="images/07-models.png"><img alt="4モデルの対応入力（2026年11月21日測定時点）" class="wp-image-8350" decoding="async" height="778" src="images/07-models.png" width="880"/></a></figure>

下のイラストの4つのブースは、今回の出題形式を表しています。文章と画像は4社共通です。音声を聴く問題と動画を観る問題は、Clef OmniとGemini Decision 1の2モデルで比較しました。OpenAIの欄にある「Decisions API」は呼び出し先の名前で、「gpt-6-luna」はそのAPIに指定したモデルIDです。表ではこの組み合わせを「OpenAI Decisions API（Luna）」と表記します。11月13〜14日の測定と今回の11月21日（UTC）の再測定では、対象モデル、入力の種類は同じです。

[![文書・写真・音声・動画を扱う4つのブース](images/10-booths.png)](images/10-booths.png)

<h2 class="wp-block-heading" id="outline_1__3">先に結論</h2>

4社すべてが対応している文章と画像の70問で比べると、次のようになりました。

<figure class="table-image"><a aria-label="4モデル共通：文章・画像70問の比較表を拡大" href="images/01-common.png"><img alt="4モデル共通：文章・画像70問の比較表" class="wp-image-8343" decoding="async" height="750" src="images/01-common.png" width="880"/></a></figure>

正解数は各210回答のうち、首位のJevが205回、2位のGeminiが204回で、差はわずか1回答でした。OpenAIは195回正解です。JevとOpenAIを問題ごとに比べると、3回中の正解回数が同じだったのは63問、Jevが上回ったのは5問、OpenAIが上回ったのは2問でした。

応答時間の中央値はJevが0.326秒、OpenAIが0.347秒でした。送信間隔が一部異なるため、この約0.02秒の差には測定条件の影響も含まれ得ます。費用はOpenAIが最安で、1,000回答あたりの推計はJevより約1.7円安くなりました。

分野ごとに見ると、得意な分野がはっきり分かれました。

<ul> <li>文章ならJev。精度・速さ・安さの3つとも1位でした。</li> <li>画像の正解率はOpenAIとGeminiが同率1位（各60回答すべて正解）で、費用はOpenAIが最安でした。</li> <li>音声はClefとGeminiが並びました。会話内容は両社とも30回答すべて正解、感情も各30回答すべてが参照解と一致しました。応答はどちらの課題でもClefが速く、費用は会話内容ではClef、感情ではGeminiが安くなりました。</li> <li>動画はGemini。30回答すべて正解で、応答も速く、費用も安く済みました。</li> </ul>

<h2 class="wp-block-heading" id="outline_1__4">どうやって測ったか</h2>

問題は全部で100問です。内訳は、文章50問、画像20問、会話内容（音声）10問、文脈付き感情（音声）10問、実写動画10問で、すべて4択です。各モデルに、対応する分野の同じ問題を3回ずつ出しました。全100問に対応するGeminiとClefは各300回答、文章と画像の70問に対応するJevとOpenAIは各210回答で、合計1,020回答です。

1問ずつ送って、正解したかどうかと、答えが返ってくるまでの時間を測りました。時間は通信も含めた往復の時間で、モデルの考える時間だけを取り出したものではありません。誤答はそのまま集計しました。応答がなかった場合は再送し、最終的に得た回答を各枠につき1件として集計しました。今回は全1,020枠に回答がそろい、再送で正解率の分母が増えることはありません。11月21日（UTC）の測定では、最初にGemini・Jev・Clefに続けて出題し、得られた260回答をそのまま今回の集計に使いました。同日の残り550回答とOpenAIの全210回答は、1件ごとに3秒空けて取得しました。

[今回の100問と4社の全回答（GitHub Pages）](https://takeshiue.github.io/decisions-benchmark/multimodal-100-20261121/)では、問題ごとに各モデルが3回それぞれで選んだ答えと応答時間を確認できます。

<h2 class="wp-block-heading" id="outline_1__5">分野ごとの結果</h2>

イラストでは、その分野で正解率が最も高かったモデルがトロフィーを持っています。感情の問題では参照解との一致率で比べ、同率なら両方のモデルがトロフィーを持ちます。

<h3 class="wp-block-heading" id="outline_1__5_1">文章：Jevが正解率・速さ・費用で首位</h3>

[![翼のJevが、文章部門の首位を表す本のトロフィーを掲げる](images/12-text-prize.png)](images/12-text-prize.png)

<figure class="table-image"><a aria-label="文章50問の比較表を拡大" href="images/02-text.png"><img alt="文章50問の比較表" class="wp-image-8344" decoding="async" height="750" src="images/02-text.png" width="880"/></a></figure>

文章では、Jevが150回答中147回正解（98.0%）。応答時間の中央値は0.300秒、1,000回答あたりの推定費用は約4.1円で、この50問では3つとも1位でした。

<h3 class="wp-block-heading" id="outline_1__5_2">画像：OpenAIが安くて正確</h3>

[![画像の正解率で並んだ緑のOpenAIと紫のGeminiが、額縁のトロフィーを掲げる](images/13-image-prize.png)](images/13-image-prize.png)

<figure class="table-image"><a aria-label="画像20問の比較表を拡大" href="images/03-image.png"><img alt="画像20問の比較表" class="wp-image-8346" decoding="async" height="750" src="images/03-image.png" width="880"/></a></figure>

画像ではOpenAIとGeminiが全問正解でした。1,000回答あたりの推定費用はOpenAIが約14.4円、Geminiが約19.4円で、OpenAIのほうが約5円安く、応答も速くなりました。Jevは2回間違えましたが、いちばん速く答えています。

Clefの画像正解率は80.0%で、首位の2社とは20ポイントの差がありました。たとえば、木の幹に付いたリンゴの数を聞く問題で、正解は3個ですが、Clefは3回とも4個と答えました。

<h3 class="wp-block-heading" id="outline_1__5_3">音声：会話内容も感情も両社が同率、応答はClefが速い</h3>

[![音声で並んだ橙のClefと紫のGeminiが、同じマイクのトロフィーを掲げる](images/14-audio-prize.png)](images/14-audio-prize.png)

<figure class="table-image"><a aria-label="会話内容（音声）10問の比較表を拡大" href="images/04-conversation.png"><img alt="会話内容（音声）10問の比較表" class="wp-image-8347" decoding="async" height="460" src="images/04-conversation.png" width="880"/></a></figure>

会話内容の10問では、出題前に別の2モデルが音声を書き起こし、その発話と選択肢を照合して正解を固定しました。GeminiとClefは、各30回答すべてで正解しました。Clefは中央値0.692秒と速く、費用も1,000回答あたり約9.5円でわずかに安く済みました。

<figure class="table-image"><a aria-label="文脈付き感情（音声）10問の比較表を拡大" href="images/05-emotion.png"><img alt="文脈付き感情（音声）10問の比較表" class="wp-image-8348" decoding="async" height="460" src="images/05-emotion.png" width="880"/></a></figure>

感情の10問では、制作時のモデル審査を経た参照解を、私が全10問の音声を聴いて確認しました。両社とも30回答すべてがその参照解と一致しました。こちらはClefのほうが約0.5秒速く、費用はGeminiのほうが1,000回答あたり約0.8円安くなりました。

<h3 class="wp-block-heading" id="outline_1__5_4">動画：Geminiがすべてで1位</h3>

[![四芒星のマークを付けたGeminiが、動画部門の首位を表すカチンコのトロフィーを掲げる](images/15-video-prize.png)](images/15-video-prize.png)

<figure class="table-image"><a aria-label="実写動画10問の比較表を拡大" href="images/06-video.png"><img alt="実写動画10問の比較表" class="wp-image-8349" decoding="async" height="460" src="images/06-video.png" width="880"/></a></figure>

動画ではGeminiが全問正解で、速さも安さも上でした。Clefは精度90.0%で、コストはGeminiの約4.7倍かかっています。比べられたのは2社だけですが、動画を扱うなら今回の結果ではGeminiです。

<h2 class="wp-block-heading" id="outline_1__6">間違え方にも個性がある</h2>

面白かったのは、間違え方です。Clefが間違えた11問は、どれも3回とも同じ答えを選んでいました。

誤答が最も多かったのは、[経費精算の問題（RP-Q08）](https://takeshiue.github.io/decisions-benchmark/multimodal-100-20261121/#RP-Q08)でした。4社の計12回答のうち7回答が不正解です。

<blockquote> <p>取引先1名と自社1名で会食、合計24,000円。領収書あり。支出から2日後に申請。</p> </blockquote>

規程第5条では、取引先との飲食費が1人あたり5,000円以下なら承認、5,000円を超え10,000円以下なら上長承認、10,000円を超えたら却下です。この会食は24,000円を2人で割ると1人12,000円なので、上長が承認できる上限も超えています。ところが、GeminiとOpenAIは3回とも、Jevも1回、「上長承認が必要」を選びました。回答から分かるのは選んだ選択肢までです。人間の経理担当者でもうっかりしそうな間違いなので、少し親近感が湧きました。

[![経理担当者とロボットたちが会食の領収書を囲む場面](images/11-receipt.png)](images/11-receipt.png)

もう1つ、博物館の入場料からお釣りを計算する問題（正解2,200円）では、Clefが3回とも、Jevも2回間違えました。同じ問題で、GeminiとOpenAIはどちらも3回とも2,200円を選びました。

<h2 class="wp-block-heading" id="outline_1__7">約1週間後に測り直しても、順位は同じ</h2>

実は、同じ100問を11月13〜14日にも一度測っています。今回、記事のために測り直したところ、4社共通の70問の精度はほとんど変わりませんでした。

<figure class="table-image"><a aria-label="共通70問の正解率：約1週間後の再測定を拡大" href="images/08-repeat.png"><img alt="共通70問の正解率：約1週間後の再測定" class="wp-image-8351" decoding="async" height="534" src="images/08-repeat.png" width="880"/></a></figure>

両測定とも分母は各モデル70問×3回の210回答枠です。11月13〜14日には、この70問でOpenAIとClefに各1枠の未回答があり、その枠も分母に含めました。同じ問題を繰り返しているので、210種類の問題を解いた場合と同じようには解釈できません。同じ問題集での2回の測定では、4社の順位は変わりませんでした。

<h2 class="wp-block-heading" id="outline_1__8">注意してほしいこと</h2>

<ul> <li>100問という小さな問題集の結果です。これだけで各モデルの実力が決まるわけではありません。</li> <li>音声問題の選定にはGemini系の別モデルも使っており、問題の選び方が結果に影響した可能性があります。会話内容と感情の各10問のうち、1組は同じ音声を別の観点から評価しています。</li> <li>速さは通信を含む往復の時間です。</li> <li>入力100万トークンあたりの標準単価は、Jevが0.042ドル、Clefが0.15ドル、GeminiとOpenAIが各0.10ドルです。</li> <li>表の費用は、有効回答に記録された入力トークンの料金を回答数で割り、1,000回答分に換算した推計です。OpenAIは全210回答で入力144,633トークンのうち、40,928がキャッシュ読み取り、20,464が書き込みでした。残りの通常入力も含め、それぞれの単価で計算しています。測定時は4社とも出力トークンの料金は0円で、為替は1ドル150円としました。</li> <li>感情の一致率は、聴き手1人の判断を基準にした値です。</li> </ul>

<h2 class="wp-block-heading" id="outline_1__9">まとめ</h2>

今回の問題で私が選ぶなら、文章は3項目で首位のJev、画像は全問正解でいちばん安いOpenAI、動画は全問正解で応答も速いGeminiです。音声は用途で分かれます。会話の聞き取りには速くて安いClef。感情の判定では両社とも私が確認した参照解との一致率は100%で、速さを取るならClef、費用を取るならGeminiです。

この記事作成で一番時間がかかったのは、タイトルの決定でした。次からは最も性能の良い意思決定モデルを使ってタイトルを決めたいと思います。
