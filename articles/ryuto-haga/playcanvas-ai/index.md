---
title: GPUインスタンスと生成系AIを組み合わせてPlayCanvasで3Dシーンを構築してみました。
published: '2023-07-21'
updated: '2024-06-27'
categories:
- 3dcg
- playcanvas
summary: はじめに GMOグローバルサイン・ホールディングスの羽賀(@mxcn3)です。ゲームエンジンPlayCanvasの日本コミュニティ運営や、テクニカルサポートを担当しております。GPUインスタンスと生成系AIを組み合わせて作成したデモプロジェクトの検証
  […]
cover: images/techblog-768x418.png
thumbnail: images/techblog-375x204.png
legacy_images:
  demo-top-1024x899.png: /wp-content/uploads/2023/07/demo-top-1024x899.png
  output.gif: /wp-content/uploads/2023/07/output.gif
  scene.png: /wp-content/uploads/2023/07/scene.png
  response-1.png: /wp-content/uploads/2023/07/response-1.png
  demo-2.gif: /wp-content/uploads/2023/07/demo-2.gif
  scene1.png: /wp-content/uploads/2023/07/scene1.png
  result1.png: /wp-content/uploads/2023/07/result1.png
  demo-3.gif: /wp-content/uploads/2023/07/demo-3.gif
  scene2.png: /wp-content/uploads/2023/07/scene2.png
  s1.png: /wp-content/uploads/2023/07/s1.png
  s8.png: /wp-content/uploads/2023/07/s8.png
  s16.png: /wp-content/uploads/2023/07/s16.png
  s32.png: /wp-content/uploads/2023/07/s32.png
  s64.png: /wp-content/uploads/2023/07/s64.png
  s128.png: /wp-content/uploads/2023/07/s128.png
  s200.png: /wp-content/uploads/2023/07/s200.png
  demo-4.gif: /wp-content/uploads/2023/07/demo-4.gif
  demo-5.gif: /wp-content/uploads/2023/07/demo-5.gif
  w1.png: /wp-content/uploads/2023/07/w1.png
  first-person.png: /wp-content/uploads/2023/07/first-person.png
  collider.png: /wp-content/uploads/2023/07/collider.png
  w2.png: /wp-content/uploads/2023/07/w2.png
  techblog-768x418.png: /wp-content/uploads/2023/07/techblog-768x418.png
  techblog-375x204.png: /wp-content/uploads/2023/07/techblog-375x204.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> 経緯</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> 作成したデモについて</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> PlayCanvasと生成系AIを組み合わせたデモの実装について</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__4_1"><span class="outline__number">4.1</span> 1. プロンプトから3Dシーンの生成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2"><span class="outline__number">4.2</span> 構成について</a><ul class="outline__list outline__list-4"><li class="outline__item"><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_0_1"><span class="outline__number">4.2.0.1</span> PlayCanvas</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_0_2"><span class="outline__number">4.2.0.2</span> ChatGPT API</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_2_0_3"><span class="outline__number">4.2.0.3</span> ChatGPT API Function calling</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_3"><span class="outline__number">4.3</span> Function callingを使用して3Dシーンの出力をする</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4"><span class="outline__number">4.4</span> 2. プロンプトから3Dモデルの生成</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_1"><span class="outline__number">4.4.1</span> 構成について</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_2"><span class="outline__number">4.4.2</span> サーバーのスペック</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_2_1"><span class="outline__number">4.4.2.1</span> Shap-Eについて</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_4_3"><span class="outline__number">4.4.3</span> GPUインスタンスでのShap-E の実行</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_5"><span class="outline__number">4.5</span> データ形式の説明</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_6"><span class="outline__number">4.6</span> .glb形式モデルデータのブラウザ上での描画</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_7"><span class="outline__number">4.7</span> 3.GPUインスタンス上でBlenderを用いたUV展開とモディファイアの適用</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_7_1"><span class="outline__number">4.7.1</span> 構成について</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__4_7_1_1"><span class="outline__number">4.7.1.1</span> Blender</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_7_2"><span class="outline__number">4.7.2</span> GPUインスタンスでBlenderの実行</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_8"><span class="outline__number">4.8</span> 4. Shap-E で生成されるモデルデータのクオリティについて</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_8_1"><span class="outline__number">4.8.1</span> 各パラメーターによる生成時間とクオリティの変化</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_9"><span class="outline__number">4.9</span> 5.生成した 3D モデルデータのダウンロード</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> 3Dモデルをゲームエンジン（PlayCanvas）で利用する方法</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> あとがき。</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスの羽賀([@mxcn3](https://twitter.com/mxcn3))です。ゲームエンジンPlayCanvasの日本コミュニティ運営や、テクニカルサポートを担当しております。GPUインスタンスと生成系AIを組み合わせて作成したデモプロジェクトの検証結果を紹介いたします。

<h2 id="outline_1__2">経緯</h2>

この記事を書くきっかけとなったのは、全社的な生成系AIの取り組み強化を目指し、2023年6月21日に始まった「[AI 活用 No.1 企業グループへの取組を加速全パートナー向け、NVIDIA 社最新 GPU 搭載サーバー／ノートパソコンの無償貸出を実施](https://www.gmo.jp/news/article/8454/)」プログラムにより、GPUインスタンスを借りたことです。

ノートパソコンの貸与やサーバーの貸与が受けられますが、サーバー利用の際に貸与されるGPUインスタンスは、「**NVIDIA H100 (VRAM 80GB)**」または「**NVIDIA L4 (VRAM 24GB)**」です。本記事での検証内容は、**NVIDIA L4**を利用したものです。

<p><span id="more-5156"></span></p>

<h2 id="outline_1__3">作成したデモについて</h2>

![](images/demo-top-1024x899.png)

デモの概要

WebGLベースのゲームエンジン、PlayCanvasと生成系 AI を組み合わせて3Dシーンを生成するデモを作成しました。

テキストを入力すると、仮の3Dシーンが配置されます。配置された3Dシーンのオブジェクトをクリックすると、その3Dモデルが生成されます。ボクセル化といった機能も提供しており、生成されたモデルデータは .glb形式のモデルデータ でダウンロード可能です。

ウェブブラウザからアクセスできるようになっていますので、ぜひお試しください。

<https://playcanv.as/e/p/xl9NWKYg/>

※ デモは2023年 7月31日まで公開予定です。

<h2 id="outline_1__4">PlayCanvasと生成系AIを組み合わせたデモの実装について</h2>

以下がこのデモで実行している内容です。この内容に沿ってそれぞれの実装と検証について説明します。

<ol>
<li>プロンプトから3Dシーンの生成</li>
<li>プロンプトから3Dモデルの生成</li>
<li>GPUインスタンス上で Blender を用いた UV 展開とモディファイアの適用</li>
<li>生成した 3D モデルデータのダウンロード</li>
</ol>

<h3 id="outline_1__4_1">1. プロンプトから3Dシーンの生成</h3>

![](images/output.gif)

（動画）プロンプトから3Dシーン生成中

[デモ](https://playcanv.as/p/xl9NWKYg/)にアクセスすると、最初に、3D モデルの生成画面が表示されます。この画面ではプロンプトで入力した内容を元に、3Dシーンを作成ができます。

<h3 id="outline_1__4_2">構成について</h3>

![](images/scene.png)

PlayCanvasとChatGPTを利用したデモの構成

この部分では、3Dの描画にPlayCanvas、シーンデータの作成にChatGPTのAPIを利用してシーン作成しました。実際にどのようにChatGPTを用いて3Dシーンが作成されるのかを解説します。

<h5 id="outline_1__4_2_0_1">PlayCanvas</h5>

[PlayCanvas](https://playcanvas.jp/)は、ウェブ上で3Dコンテンツを作成するためのプラットフォームです。ゲームエンジンのみを使用する場合は、Three.jsやBabylon.jsなどのWebGLライブラリと同様の方法で利用できます。PlayCanvasエディターを使用すると、共同編集機能やコードエディターなどを使用できます。プロジェクトの作成から公開まで、すべてをクラウド上で行うことができる便利なツールです。

<h5 id="outline_1__4_2_0_2">ChatGPT API</h5>

ChatGPT APIは、OpenAIが提供するAPIの一部で、ChatGPTをプログラムから利用するためのものです。ChatGPT APIを使用することで、開発者は自身のアプリケーションやサービスにChatGPTの機能を組み込むことができます。

<h5 id="outline_1__4_2_0_3">ChatGPT API Function calling</h5>

2023年 6月13日の[Function calling and other API updates](https://openai.com/blog/function-calling-and-other-api-updates)のアップデートにより、ChatGPTのAPIにFunction callingの機能が追加されました。これにより、ChatGPT APIの出力をテキストではなく、JSONオブジェクト形式で受け取ることができます。

<h3 id="outline_1__4_3">Function callingを使用して3Dシーンの出力をする</h3>

Function callingの設定と呼び出しは以下のように行います。ChatGPTのAPIモデルとして**gpt-3.5-turbo-16k**を利用します。例えば、今回のデモの実装では、**Node.js**を利用してPlayCanvasから「**公園**」という入力がされた場合には、以下のように呼び出します。

<pre><code class="language-jsx line-numbers">const configuration = new Configuration({ apiKey: `your-api-key` });
const openai = new OpenAIApi(configuration);

const systemMessage = { role: "system", content: `3Dモデルのシーンを作成してください` }; // システムメッセージ
const userMessage = { role: "user", content: `公園` }; // ユーザーから入力されたプロンプト

const createCompletionRequest = {
  model: "gpt-3.5-turbo-16k",
  messages: [systemMessage, userMessage],
  function_call: "auto",
  functions: [
    {
      name: "generateSceneObjects",
      description: "3Dのシーンのオブジェクト一覧を作成",
      parameters: {
        type: "object",
        properties: {
          SceneObjects: {
            type: "array",
            items: {
              name: {
                // 3Dオブジェクトの名前
                type: "string",
              },
              position: {
                // 3Dオブジェクトの座標
                type: "array",
                items: {
                  type: "number",
                },
              },
              rotation: {
                // 3Dオブジェクトの回転
                type: "array",
                items: {
                  type: "number",
                },
              },
              scale: {
                // 3Dオブジェクトのスケール
                type: "array",
                items: {
                  type: "number",
                },
              },
            },
          },
        },
        required: ["SceneObjects"],
      },
    },
  ],
};
const completion = await openai.createChatCompletion(createCompletionRequest);
</code></pre>

期待するレスポンスをfunctions内に定義し、ChatGPT の`createChatCompletion`を呼び出します。Function calling がChatGPTのAPI側で生成ができる場合には、`required`に指定された`SceneObjects`含むレスポンスが返ってきます。

<pre><code class="language-javascript line-numbers">const completion = await openai.createChatCompletion(createCompletionRequest);
const message = completion.data.choices[0].message; 

// Function calling が利用されたかの判定
if (message.function_call) {
    const response = JSON.parse(message?.function_call.arguments);
    const sceneObjects = response.SceneObjects;

    // 結果を出力
    console.log(sceneObjects);
    // [
    //     {
    //         name: "オブジェクト名", 
    //         position: [0, 0, 0], 
    //         rotation: [0, 0, 0], 
    //         scale: [1, 1, 1]
    //     }
    // ]
}
</code></pre>

Function callingが使用されなかった場合にも **message.function\_call** の値を元に判定ができます。今回のデモも同様に、Function callingが呼び出された場合にPlayCanvas側にレスポンスを返しています。

![](images/response-1.png)

上記のコードでオブジェクト名、座標、回転、スケールの情報を含んだJSONオブジェクトを取得

Function callingを利用せずに行う場合、受け取ったテキストデータをパースする必要がありますが、出力が安定しないことがあります。しかし、この機能を利用することで開発者が望むデータをある程度作成できます。

以上の手順により、複数のオブジェクトを含んだ3Dシーンを構築することができました。

<h3 id="outline_1__4_4">2. プロンプトから3Dモデルの生成</h3>

![](images/demo-2.gif)

（動画）プロンプトから3Dモデル生成中

先程生成された3Dシーンのモデルから、3Dモデルの生成を行います。3Dシーン上では自由にカメラの移動ができるため、好きなオブジェクトをクリックすることで3Dモデルを生成できます。

<h4 id="outline_1__4_4_1">構成について</h4>

![](images/scene1.png)

プロンプトから3Dモデルの生成のデモの構成

以下のような構成でウェブAPIとしてリクエストを受け取り、GPUインスタンス上で3Dモデルを生成して、PlayCanvasに対して“.glb形式の3Dモデルのデータ`を返却しています。

<h4 id="outline_1__4_4_2">サーバーのスペック</h4>

今回、サーバーのスペックは以下のとおりです。L4のGPUインスタンスを活用し、サーバー上で3Dモデルを生成しています。

<ul>
<li>Ubuntu 22.04.2 LTS</li>
<li>メモリ 128GB</li>
<li>VRAM 24GB (NVIDIA L4)</li>
<li>ディスク 1TB</li>
</ul>

<h5 id="outline_1__4_4_2_1">Shap-Eについて</h5>

<p></p>

[Shap-E](https://github.com/openai/shap-e)は、OpenAIが公開しているテキストや画像から3Dモデルを生成するためのツールです。このツールはMITライセンスで公開されており、公式のGitHubには[利用方法](https://github.com/openai/shap-e/blob/main/shap_e/examples/sample_text_to_3d.ipynb)が掲載されており、ローカル環境でも実行可能です。

<h4 id="outline_1__4_4_3">GPUインスタンスでのShap-E の実行</h4>

FastAPI を使ってShap-Eを利用して3Dモデルの生成と返却を行っています。  
HuggingFaceにて公開されている、「[hysts/Shap-E](https://huggingface.co/spaces/hysts/Shap-E/tree/main)」を参考に作成いたしました。

Shap-Eには、プロンプト（**prompt**）、シード（**seed**）、ガイダンススケール（**guidance\_scale**）、ステップ数（**num\_steps**）の入力があります。これらの情報を受け取り、モデルデータの生成を行い、.glb形式のモデルデータを返却しています。

以上がShap-Eの概要とGPUインスタンスでの実行に関する説明です。

<pre><code class="language-python line-numbers">from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.responses import JSONResponse
from pathlib import Path
from starlette.responses import FileResponse
from model import Model # Shap-Eのインポート

app = FastAPI()
model = Model()
@app.get("/model/generate/")
async def generate_model(
    prompt: str = Query("A chair that looks like an avocado"),
    seed: int = Query(0),
    guidance_scale: float = Query(15),
    num_steps: int = Query(64)
):
    try:
        glb_path = model.run_text(prompt, seed, guidance_scale, num_steps)
        path = Path(glb_path)
        if path.is_file():
            return FileResponse(path, media_type='model/gltf-binary', filename="model.glb")
    except Exception as e:
        raise HTTPException(status_code=500, detail=e)
</code></pre>

<h3 id="outline_1__4_5">データ形式の説明</h3>

今回生成されることになるモデルデータは、`.glb`形式です。`.glb`形式とは、ウェブ上で3Dコンテンツを効率的に表示するための規格であり、WebGL系のライブラリ、PlayCanvas等で広くサポートされています。

<h3 id="outline_1__4_6">.glb形式モデルデータのブラウザ上での描画</h3>

PlayCanvasでは、`.glb`形式のモデルデータをブラウザ上で描画するために`loadFromUrlAndFilename`メソッドが使用されます。コードは以下の通りです。

<pre><code class="language-javascript line-numbers">const url = `/model/generate/?prompt=プロンプト`;
pc.app.assets.loadFromUrlAndFilename(url, `model.glb`, "container", (err, asset) =&gt; {
  const object = asset.resource.instantiateRenderEntity(); // APIレスポンスから3Dモデルデータを読み込みます
  this.entity.addChild(object); // シーンに3Dモデルを追加します
  // ... すでに存在するモデルデータの削除処理
});
</code></pre>

![](images/result1.png)

PlayCanvasでモデルデータを描画する

この実装により、Shape-Eを利用して、GPUインスタンス上で生成された3DモデルをPlayCanvas上で表示することが可能となりました。

<h3 id="outline_1__4_7">3.GPUインスタンス上でBlenderを用いたUV展開とモディファイアの適用</h3>

![](images/demo-3.gif)

（動画）生成したモデルに対して、リメッシュとスマートUV展開を実行

モデルデータのダウンロード機能の実装が完了したので、次に、GPUインスタンス上でBlenderを用いることを試みました。Shap-Eにより生成されたモデルは、色の決定に頂点カラーを使用しています。また、モデルデータの整形も含めて、Blenderを用いてUV展開とモディファイアの適用を行いました。

<h4 id="outline_1__4_7_1">構成について</h4>

![](images/scene2.png)

Blenderを利用したエンドポイントの構成

こちらの実装ではShap-Eで生成されたモデルに対して3Dモデルの編集の処理として、Blenderを利用してUV展開とモディファイアの適用を行っています。

<h5 id="outline_1__4_7_1_1">Blender</h5>

Blender（ブレンダー）は、オープンソースの3Dコンピュータグラフィックスソフトウェアです。3Dモデリング、アニメーション、レンダリング、ビデオ編集など、多岐にわたる機能を提供しています。

<h4 id="outline_1__4_7_2">GPUインスタンスでBlenderの実行</h4>

今回の検証をして初めて知ったのですが、GPU インスタンス上で Blender を実行することができます。Blender は実行ファイルに`--background`の引数を渡すことでヘッドレスモードで起動ができます。

<pre><code class="language-bash line-numbers">blender --background
</code></pre>

バックグラウンドで起動した場合でも、 `.blend` ファイルというBlenderのプロジェクトファイルを与えて起動することができます。 `.blend` ファイルを渡すには `-b` オプションをつけます。

<pre><code class="language-bash line-numbers">blender --background -b xxxxxx.blend
</code></pre>

以下のコードで、GPUインスタンスで生成されたモデルに対してリメッシュとスマートUV展開が行っています。

<pre><code class="language-python line-numbers">import bpy
import sys

# Blender の引数を取得
argv = sys.argv
argv = argv[argv.index("--") + 1:]  # '--' 以降がスクリプトの引数
input_path, output_path = argv[0], argv[1]

# 入力となる 3D モデルを読み込みます。
bpy.ops.import_scene.gltf(filepath=input_path)

# インポートされた全てのメッシュに対し、リメッシュとスマートUV展開を適用します。
for obj in bpy.context.scene.objects:
    if obj.type == 'MESH':
        # アクティブなオブジェクトを設定します。
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)

        # Remesh モディファイアを追加します。
        modifier = obj.modifiers.new(name="Remesh", type='REMESH')

        modifier.mode = 'BLOCKS'
        modifier.octree_depth = 5  # Remesh の解像度を設定します。値が大きいほど詳細になりますが、その分、計算時間も増えます。

        # モディファイアを適用します。
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier="Remesh")

        # UV 展開のために Edit モードに切り替え、全ての頂点を選択します。
        bpy.ops.object.mode_set(mode='EDIT')  # Edit モードに切り替えます。
        bpy.ops.mesh.select_all(action='SELECT')  # 全ての頂点を選択します。

        bpy.ops.uv.smart_project() # スマートUV展開を実行します。

        bpy.ops.object.mode_set(mode='OBJECT')

# 結果を保存します。
bpy.ops.export_scene.gltf(filepath=output_path)
</code></pre>

この実装により、UVマップが生成され、生成された3Dモデルにテクスチャを適用可能です。

<h3 id="outline_1__4_8">4. Shap-E で生成されるモデルデータのクオリティについて</h3>

Shape-E では、プロンプトの他にモデルのクオリティを指定するパラメータを設定できます。このパラメーターは、生成されるモデルの質を調整するもので、数値が大きいほどモデルのクオリティが向上します。デフォルトのステップ数は`64`で、その値を変更してそれぞれのシーンを生成した際の、生成時間と生成モデルデータのクオリティを検証しました。

※ 生成時間は3Dモデル毎の生成にかかる時間の目安となります。

<h4 id="outline_1__4_8_1">各パラメーターによる生成時間とクオリティの変化</h4>

###### 1.

![](images/s1.png)

ステップ数:1 生成時間: 1秒未満

###### 2.

![](images/s8.png)

ステップ数: 8 生成時間 約3 秒

###### 3.

![](images/s16.png)

ステップ数: 16 生成時間 5 秒程度

###### 4.

![](images/s32.png)

ステップ数: 32 生成時間 10 秒程度

###### 5.

![](images/s64.png)

ステップ数: 64 生成時間 15 秒程度

###### 6.

![](images/s128.png)

ステップ数: 128 生成時間 30 秒程度

###### 7.

![](images/s200.png)

ステップ数: 200 生成時間 50 秒程度

生成時間と生成されるモデルデータの品質を考慮して、今回のデモプロジェクトではステップ数を`64`に固定して生成を行いました。

<h3 id="outline_1__4_9">5.生成した 3D モデルデータのダウンロード</h3>

![](images/demo-4.gif)

（動画）生成された3Dシーンを3Dモデリングソフトで利用する

デモプロジェクトでは、右上のダウンロードボタンを押すと、シーンのデータを`.glb形式`の3Dモデルデータとしてダウンロードできます。

生成された3Dモデルは`.glb形式`のモデルデータであるため、Blenderなどの3Dモデリングソフトで編集可能です。

シーンのエクスポートについては、PlayCanvasを用いて実装しています。

詳細はこちらの記事「[PlayCanvas エディターのシーンを動的に GLB / USDZ としてエクスポートをする](https://qiita.com/yushimatenjin/items/fa50e4fd02052b2aa431)」をご覧ください。

<h2 id="outline_1__5">3Dモデルをゲームエンジン（PlayCanvas）で利用する方法</h2>

![](images/demo-5.gif)

生成された3Dシーンをゲームエンジンで実行中

今回は最後に、作成したモデルデータを利用して、3Dウォークスルーシーンを作成してみましょう。  
生成された`.glb形式`のモデルデータはPlayCanvas等のゲームエンジンで読み込むことができます。

PlayCanvasにモデルデータをインポートすることにより、以下のようなシーンが作成できます。  
![](images/w1.png)

ゲームエンジンに読み込まれたモデルデータ

PlayCanvasはキャラクターコントロールのためのFirst Person Controllerアセットをアセットストアから利用可能です。このアセットをシーンに追加することで、WASDキーによる移動が可能なプロジェクトを作成できます。

![](images/first-person.png)

PlayCanvasのアセットストア

次に、地面に対してコライダーを設定します。PlayCanvasではエディタ上から直接、コライダーの設定ができます。

![](images/collider.png)

PlayCanvasで当たり判定の設定設定

以上の手順により、GPUインスタンスを使用して作成した3Dモデルをゲームエンジン（PlayCanvas）上で操作できるようになりました。

![](images/w2.png)

生成したモデルデータを使って作成されたウォークスルー

こちらもURLからアクセスができますのでぜひお試しください。

デモ URL: <https://playcanv.as/e/p/s5YwrvK0/>

<h2 id="outline_1__6">あとがき。</h2>

今回は、GPUインスタンスを活用し、生成系AIを用いた3Dシーンの生成について検証しました。GPUインスタンスの使用により、3Dモデルを生成した後にBlenderなどの3Dモデリングソフトを動かし、UV展開やモディファイアの適用などを行うことが可能であることを確認しました。

まだ改善の余地はいくつか存在しますが、モックデータの作成などについて今後利用可能になる可能性があると思われます。

質問や不明点がありましたら、Twitterの[@mxcn3](https://twitter.com/mxcn3)までお問い合わせください。
