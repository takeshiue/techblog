---
title: マルチモーダル対応の CLIP モデルを使った zero-shot の画像分類を実装する
published: '2023-10-11'
updated: '2024-11-27'
categories:
- ai
summary: GMOグローバルサイン・ホールディングスCTO室のZulfazli@zulfazlihussinです。 私はhakaru.aiの開発チームにてAI開発を担当しております。今回は、マルチモーダル対応のモデルを使って、事前学習が必要としない画像分類器の実
  […]
cover: images/thumnail_z2-768x432.png
thumbnail: images/thumnail_z2-375x211.png
legacy_images:
  スクリーンショット-2023-10-04-19.12.23.png: /wp-content/uploads/2023/10/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2023-10-04-19.12.23.png
  スクリーンショット-2023-10-04-17.22.25.png: /wp-content/uploads/2023/10/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2023-10-04-17.22.25.png
  aa.jpg: /wp-content/uploads/2023/10/aa.jpg
  a.jpg: /wp-content/uploads/2023/10/a.jpg
  a-1.jpg: /wp-content/uploads/2023/10/a-1.jpg
  thumnail_z2-768x432.png: /wp-content/uploads/2023/10/thumnail_z2-768x432.png
  thumnail_z2-375x211.png: /wp-content/uploads/2023/10/thumnail_z2-375x211.png
---

GMOグローバルサイン・ホールディングスCTO室のZulfazli[@zulfazlihussin](https://twitter.com/zulfazlihussin)です。  
私は[hakaru.ai](http://hakaru.ai)の開発チームにてAI開発を担当しております。今回は、マルチモーダル対応のモデルを使って、事前学習が必要としない画像分類器の実装について述べます。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> マルチモーダル学習</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_1"><span class="outline__number">1.0.1</span> Transformerでマルチモーダル</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_2"><span class="outline__number">1.0.2</span> CLIPについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_0_3"><span class="outline__number">1.0.3</span> CLIP モデルの学習環境</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__1_1"><span class="outline__number">1.1</span> Zero-shotの画像分類を実装する</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> まとめ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 終わり</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span>  参考 </a></li></ul>
</div>

<h2 id="outline_1__1">マルチモーダル学習</h2>

マルチモーダル学習（Multimodal Learning）は、異なる種類の情報を統合する機械学習のアプローチです。このアプローチは、テキスト、画像、音声など、異なるモーダルからの情報を結合することで、複数の情報源から複合的に判断することができるようになります。例えば、映画の感情分析を考えてみましょう。テキストレビューだけでなく、映画の画像や音声などからの情報を統合することで、より正確な分析や予測が可能になると思います。

<h4 id="outline_1__1_0_1">Transformerでマルチモーダル</h4>

Transfomerはもともと自然言語タスクの向けに設計されましたが、その柔軟性から、画像、音声、テキストなどの異なるモーダル情報を結合して学習することができます。TransformerはAttentionのメカニズムを採用しており、２つの入力情報に対して、各要素とどの程度関係しているのか計算するために使用されます。２つの入力情報源が同一の場合、Self-Attentionと呼び、異なる場合はCross-Attentionと呼びます。マルチモーダルの場合、２つの異なる情報源が入力することになりますので、Cross-Attentionのようなメカニズムを使います。Transformerについての記事[「Transformerをゼロから実装する」](/transformer/)も書きましたので、よければ読んでみてください。

<h4 id="outline_1__1_0_2">CLIPについて</h4>

[CLIP](https://openai.com/research/clip) (Contrastive Language-Image Pre-training)[［1］](#r)は2021年にOpenAIが開発した画像とテキストを組み合わせたマルチモーダル学習です。CLIPでは図1で表していますようにAttentionのようなメカニズムを使って、画像とテキストを入力することで、関連性の高い画像ーテキストのペアが特定できるようなマルチモーダル学習です。これにより、視覚的な特徴とセマンティックな特徴を関連付けることができるようになります。例えば、画像に対して単語や文章の意味、関連性、文脈などを表すテキストを関連付けることで、情報検索や文書分類、質問応答などの自然言語処理タスクにおいて、データの意味的な特徴を理解・解釈することができます。この幅広い応用と性能から注目を集めており、、今後のAIの発展に寄与することが期待されています。

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2023-10-04-19.12.23.png)  
図1: CLIPでのマルチモーダル学習[［1］](#r)

<h4 id="outline_1__1_0_3">CLIP モデルの学習環境</h4>

今回は、[OpenCLIP](https://github.com/mlfoundations/open_clip)を参考にして、メーターの画像とそのメーターを説明するテキスト（メーターの種類についてやメーターの登録方法についてなど）のセットの情報を使って学習しました。OpenCLIPはCLIPをベースに構築され、オープンソースバージョンプロジェクトとして提供しています。学習環境の詳細は下記通りです。

<table>
<thead>
<tr>
<th>項目</th>
<th>値</th>
</tr>
</thead>
<tbody>
<tr>
<td>GPU</td>
<td>NVIDIA H100</td>
</tr>
<tr>
<td>Pythonバージョン</td>
<td>3.10.6</td>
</tr>
<tr>
<td>Pretrainedモデル</td>
<td>RN50</td>
</tr>
<tr>
<td>データセット数</td>
<td>93万</td>
</tr>
</tbody>
</table>

図2 では今回のマルチモーダル学習での損失関数の値を表しています。

![](images/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%BC%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%83%E3%83%88-2023-10-04-17.22.25.png)  
図2: 学習のときの損失

<h3 id="outline_1__1_1">Zero-shotの画像分類を実装する</h3>

学習したCLIPのマルチモーダルを使って、zero-shotの画像分類を実装したいと思います。少ない画像で学習する方法、few-shot学習([前編](/few-shot-learning/)、[後編](/few-shot-learning-2/))についての記事も以前書いたことがありました。few-shot学習とzero-shot学習は両方とも、モデルが新たなタスクやドメインに対して、膨大なデータを再学習する負担を減らすことができる学習方法ですが、今回のzero-shot学習の概念は少し違います。

通常の画像分類では、新しいラベルに基づいて分類したいとき、そのラベルに基づいたラベリング作業が必要になり、再学習をしてからそのラベルに基づいた分類を行いましたが、zero-shotでは新しいラベルに対して事前学習が行われず、画像分類が可能になります。そのため、新たな分類タスクが必要な場合でも柔軟に対応できるAIモデルを実現することが可能になります。

今回は、学習したCLIP モデルを使って、メーターの画像を入力して、次の３つのメータータイプを分類したいと思います。分類するとき、下記のラベルを新しく設定し、再学習することなく、分類したいと思います。  
1.デジタルメーター（７セグ）  
2.回転式メーター  
3.アナログメーター丸型

まずは、ラベルの文字列を数値化します。CLIPモデルを学習したときに使っているpretrainモデルはRN50（ResNet-50）のモデルですので、文字列を数値化するときにも同じようにRN50のtokenizerを使っています。

<pre><code class="language-python line-numbers">tokenizer = open_clip.get_tokenizer('RN50')
input_text = ["デジタルメーター（７セグ）","回転式メーター","アナログメーター丸型"]
input_text_batch = tokenizer(input_text)
</code></pre>

次は、推論したい画像を学習したマルチモーダルのCLIPモデルを読み込みます。

<pre><code class="language-python line-numbers">device = "cuda" if torch.cuda.is_available() else "cpu"
im = preprocess_image(image_path,(224,224))
input_image_batch = preprocess_val(im).unsqueeze(0).to(device)
model, _ , preprocess = open_clip.create_model_and_transforms('RN50','folder/model.pt')
</code></pre>

データの前処理を行うpreprocessは以下のようになっています。

<pre><code class="language-python line-numbers">preprocess
</code></pre>

<pre><code class="language-python line-numbers">Compose(
    Resize(size=224, interpolation=bicubic, max_size=None, antialias=warn)
    CenterCrop(size=(224, 224))
    &lt;function _convert_to_rgb at 0x7fc2fde35940&gt;
    ToTensor()
    Normalize(mean=(0.48145466, 0.4578275, 0.40821073), std=(0.26862954, 0.26130258, 0.27577711))
)
</code></pre>

実際に画像データを使って、新しいラベルで画像を分類しましょう。今回は3枚のメーター画像で分類したいと思います。下記は、１枚のメーター画像を分類するときの処理になります。

<pre><code class="language-python line-numbers">image_path = "clip/inference/images/meter_1.jpg"
img = Image.open(image_path)
img = preprocess_val(img).unsqueeze(0).to(device)
with torch.no_grad(), torch.cuda.amp.autocast():
            image_features = model.encode_image(input_image_batch)
            text_features = model.encode_text(input_text_batch)
            image_features /= image_features.norm(dim=-1, keepdim=True)
            text_features /= text_features.norm(dim=-1, keepdim=True)
            text_probs = (100.0 * image_features @ text_features.T).softmax(dim=-1)
</code></pre>

text\_probsは３つのラベルのテキストそれぞれに対して、入力する画像との類似度はどれぐらいあるのかという確率になります。確率が高ければ、そのラベルのテキストとの類似度が高いということです。text\_probsはどんな出力になるか見てみましょう。

<pre><code class="language-python line-numbers">print("text_probs : {}"".format(text_probs))
text_probs : tensor([[0.6141, 0.3113, 0.0746]])
</code></pre>

入力した３枚のメーター画像の結果は以下の通りになります。

![](images/aa.jpg)

![](images/a.jpg)

![](images/a-1.jpg)

1.デジタルメーター（７セグ）: 0.6141   
2.回転式メーター : 0.3113  
3.アナログメーター丸型 : 0.0746

1.デジタルメーター（７セグ）: 0.0041  
2.回転式メーター : 0.9950  
3.アナログメーター丸型 : 0.0009

1.デジタルメーター（７セグ）: 0.0002  
2.回転式メーター : 0.0001  
3.アナログメーター丸型 : 0.9997

上記の結果を見ますと、入力したメーター画像に対して、メーターの種類が正しく分類されていることが分かるかと思います。

<h2 id="outline_1__2">まとめ</h2>

マルチモーダル学習（画像⇆テキスト）によって、新しいラベルに対する再学習をせず、メーター画像のメーター種類を分類することができました。画像からテキストを出力することができるため、LLMを使い、画像とチャットできるようなアプリもできると思います。今後、挑戦してみたいと思います。

<h2 id="outline_1__3">終わり</h2>

ここで、この記事は以上になります。  
最後までお読みいただきましてありがとうございました。

<h2 id="outline_1__4"><a name="r"> 参考 </a></h2>

[1]

<a class="wp-editor-md-post-content-link" href="https://arxiv.org/pdf/2103.00020.pdf" title=" Alec Radford and Jong Wook Kim and Chris Hallacy and Aditya Ramesh and Gabriel Goh and Sandhini Agarwal and Girish Sastry and Amanda Askell and Pamela Mishkin and Jack Clark and Gretchen Krueger and Ilya Sutskever; Learning Transferable Visual Models From Natural Language Supervision; 2021"> Alec Radford and Jong Wook Kim and Chris Hallacy and Aditya Ramesh and Gabriel Goh and Sandhini Agarwal and Girish Sastry and Amanda Askell and Pamela Mishkin and Jack Clark and Gretchen Krueger and Ilya Sutskever; Learning Transferable Visual Models From Natural Language Supervision; 2021</a>
