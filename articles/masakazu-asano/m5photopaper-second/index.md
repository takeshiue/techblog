---
title: M5Paperでデジタルモノクロフォトフレームを作る（後編）
published: '2022-02-01'
updated: '2022-02-01'
categories:
- iot
summary: こんにちは。CTO室のringoです。 前回の記事ではプロトタイプということで、画像の取得から表示までを行いました。 今回の記事ではGoogleDrive APIを使用して画像をダウンロードする部分を実装していきます。
  実装の流れ 前回の記事で立てた […]
cover: images/m5photopaper1.png
thumbnail: images/m5photopaper1-375x211.png
legacy_images:
  m5photopaper1.png: /wp-content/uploads/2021/12/m5photopaper1.png
  drive1.png: /wp-content/uploads/2022/01/drive1.png
  drive2-1024x738.png: /wp-content/uploads/2022/01/drive2-1024x738.png
  drive3-1024x967.png: /wp-content/uploads/2022/01/drive3-1024x967.png
  drive4-1024x558.png: /wp-content/uploads/2022/01/drive4-1024x558.png
  drive5.png: /wp-content/uploads/2022/01/drive5.png
  drive6.png: /wp-content/uploads/2022/01/drive6.png
  drive7.png: /wp-content/uploads/2022/01/drive7.png
  drive8.png: /wp-content/uploads/2022/01/drive8.png
  drive9.png: /wp-content/uploads/2022/01/drive9.png
  m5photopaper1-375x211.png: /wp-content/uploads/2021/12/m5photopaper1-375x211.png
---

こんにちは。CTO室のringoです。  
[前回の記事](/m5photopaper-first/)ではプロトタイプということで、画像の取得から表示までを行いました。  
今回の記事ではGoogleDrive APIを使用して画像をダウンロードする部分を実装していきます。

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> 実装の流れ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Google Drive API の利用準備</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__2_1"><span class="outline__number">2.1</span> 1. GCP上でプロジェクトの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_2"><span class="outline__number">2.2</span> 2. DriveAPIの有効化</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_3"><span class="outline__number">2.3</span> 3. OAuth同意画面の設定（スコープの設定）</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_4"><span class="outline__number">2.4</span> 4. クレデンシャルの作成</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2_5"><span class="outline__number">2.5</span> 5. リフレッシュトークンの取得</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> M5Paperへの実装について</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__3_1"><span class="outline__number">3.1</span> 1. アクセストークンの取得</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_2"><span class="outline__number">3.2</span> 2. 画像一覧の取得</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_3"><span class="outline__number">3.3</span> 3. 表示する画像を選択</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_4"><span class="outline__number">3.4</span> 4. 画像のダウンロード</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_5"><span class="outline__number">3.5</span> 5. 画像の表示</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3_6"><span class="outline__number">3.6</span> 6. DeepSleepのセット</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> おわりに</a></li></ul>
</div>

<h2 id="outline_1__1">実装の流れ</h2>

前回の記事で立てた目標は「実生活で使える」でした。実装するに当たって仕様を固めていきます。

![](images/m5photopaper1.png)

画像をダウンロードして表示するところまでは確認ができています。  
今回やらなければならないことは大きく分けてこの2つです。

<ul>
<li>Driveの画像をダウンロードするためにGoogleDriveAPIの設定をする</li>
<li>デバイスからGoogleDriveAPIを使用して画像をダウンロードする</li>
</ul>

GoogleDriveAPIの使い方について調べるとGoogleのドキュメントの他、ブログ記事なども出てきます。OAuth2.0の仕組みでアクセストークンを含むクレデンシャルがあればAPIを使うことができるようです。  
アクセストークンの取得から画像の表示までの大まかな流れとしては以下になります。

<ol>
<li>アクセストークンの取得</li>
<li>画像一覧の取得</li>
<li>画像一覧から画像を取得</li>
<li>タイマーをセットしてスリープ</li>
</ol>

取得から表示までのフローは、画像の更新のたびにGoogleDriveにアクセスして画像の一覧を取得し、そこからランダムで表示する画像を選択するようにしました。  
完全にランダムにすると同じ画像が表示されてしまう可能性があるため、前回の画像とは違う画像を表示するようにします。  
後々DeepSleepモードを使用することを考えて前回表示した画像のIDはメモリ上ではなくESP32のnvsに保存するようにします。nvsとはESP32内のフラッシュメモリのことです。  
画像の更新頻度は好みだと思うのですが今回は2時間ごとに設定しました。

ポイントとしては、実装を楽にするために、アップロードする画像をスマホアプリでM5Paperサイズにリサイズしています。こうすることでダウンロードした画像をそのまま表示できます。  
また、フローをシンプルにすることでDeepSleepの復帰時（再起動時）も同じ処理で動作するようになります。

将来的にはM5Paper側面のスイッチで画像を選択するだとか、更新時間をデバイス上で変更できる機能を追加したいと思います。

<h2 id="outline_1__2">Google Drive API の利用準備</h2>

Google Drive APIを使用するためにはGoogle Cloud PlatformのコンソールにアクセスしてAPIを使用するための設定をしなければなりません。

Googleのドキュメントを参考にしながら進めていきます。

<ul>
<li><a class="wp-editor-md-post-content-link" href="https://developers.google.com/workspace/guides/get-started">Develop on Google Workspac</a></li>
<li><a class="wp-editor-md-post-content-link" href="https://developers.google.com/drive/api/v3/quickstart/python">Python Quickstart</a></li>
</ul>

Google Drive APIを使用できるようにするまでの準備は次のステップになります。

<ol>
<li>GCP上でプロジェクトの作成</li>
<li>DriveAPIの有効化</li>
<li>OAuth同意画面の設定（スコープの設定）</li>
<li>クレデンシャルの作成</li>
<li>リフレッシュトークンの取得</li>
</ol>

<h3 id="outline_1__2_1">1. GCP上でプロジェクトの作成</h3>

GCPにログインし、左側のナビゲーションメニューからIAMと管理 > プロジェクトの作成を選択します。  
プロジェクト名は適当に入力してください。

![](images/drive1.png)

<h3 id="outline_1__2_2">2. DriveAPIの有効化</h3>

プロジェクトが作成され、コンソールの上部にプロジェクト名が表示されているのを確認すると、次は使用する機能を有効化します。  
ナビゲーションメニューからAPIとサービス > ライブラリを選択します。

![](images/drive2-1024x738.png)

APIの一覧が表示されるのでその中からDriveAPIを選択し、有効にするを選択します。

<h3 id="outline_1__2_3">3. OAuth同意画面の設定（スコープの設定）</h3>

OAuth同意画面の設定をします。  
ナビゲーションメニューからAPIとサービス > OAuth同意画面を選択します。

OAuth同意画面ではテストユーザーの追加から、使用するGoogleアカウントを追加します。ここでアカウントを追加しないと認証時にエラーが出ます。

![](images/drive3-1024x967.png)

次の画面でスコープを設定します。今回はDrive内のファイル一覧と、ファイルのダウンロードができたらよいので、https://www.googleapis.com/auth/drive.readonlyだけにチェックを入れます。

![](images/drive4-1024x558.png)

<h3 id="outline_1__2_4">4. クレデンシャルの作成</h3>

次にクレデンシャルを作成します。  
ナビゲーションメニューからAPIとサービス > 認証情報を選択します。  
認証情報の画面から認証情報を作成 > OAuthクライアントIDを選択します。

![](images/drive5.png)

アプリケーションの種類をウェブアプリケーションにします。  
承認済みのリクエストURIにhttp://localhost/を入力します。

![](images/drive6.png)

作成されたクレデンシャルがJSON形式でダウンロードできるので保存しておきます。

![](images/drive7.png)

一部伏せてますが、ファイルの中身はこのようになっています。

<pre><code class="language-json line-numbers">{
    "web": {
        "client_id": "00000000-xxxxxxxxxxxxxxxxx.apps.googleusercontent.com",
        "project_id": "test-project-339216",
        "auth_uri": "https://accounts.google.com/o/oauth2/auth",
        "token_uri": "https://oauth2.googleapis.com/token",
        "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
        "client_secret": "GOCSPX-xxxxxx-xxxxxxxxxxxx",
        "redirect_uris": [
            "http://localhost/"
        ]
    }
}
</code></pre>

<h3 id="outline_1__2_5">5. リフレッシュトークンの取得</h3>

DriveAPIを使用するのにアクセストークンが必要ですが、このアクセストークンには有効期限が設定されています。アクセストークンの有効期限が切れた場合、リフレッシュトークンを発行しているなら新たにアクセストークンを取得することができます。  
そこで、M5Paperにはリフレッシュトークンを書き込んでおき、画像の更新のたびにアクセストークンを再取得してAPIへアクセスします。

<p><!---
リフレッシュトークンの有効期限は長いのでこの過程は最初だけでOKです。
APIを使用していて認証エラーが出たらシークレットを再発行すれば大丈夫です。
---></p>

ここまででリフレッシュトークンを取得するのに必要な設定とクレデンシャルが揃いました。  
リフレッシュトークンの発行にはサンプルのスクリプトを使います。どの言語でもいいのですが今回はPythonを使いました。

[Python Quickstart](https://developers.google.com/drive/api/v3/quickstart/python)に記載されているquickstart.pyを使用します。  
ソースコードの中の変更点が一箇所あります。  
SCOPES = [‘https://www.googleapis.com/auth/drive.metadata.readonly’]となっているのを  
SCOPES = [‘https://www.googleapis.com/auth/drive.readonly’]と変更します。

このquickstart.pyは何してるかを簡単に説明すると、DriveAPIにリクエストを投げファイルの一覧を取得するプログラムです。OAuth2.0の認可コードフローをgoogle\_auth\_oauthlibライブラリが担当してくれています。  
（flow = InstalledAppFlow.from\_client\_secrets\_file(‘credentials.json’, SCOPES)の部分）

実行方法としてはまず、quickstart.py実行するために必要なライブラリをインストールします。  
pip install –upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib  
そして、先程ダウンロードしたcredentials.jsonを実行フォルダに配置して実行します。

ブラウザにリダイレクトされるので、画像のように進みます。

![](images/drive8.png)

公開ステータスがテストなため、以下の画像のような表示がされますが、そのままContinueを選択します。

![](images/drive9.png)

認証に成功すると設定しておいたlocalhostにリダイレクトされ、quickstart.pyを実行したディレクトリにtoken.jsonが生成さます。  
token.jsonの中身はこの様になります。

<pre><code class="language-json line-numbers">{
    "token": "ya29.xxxxxxxxxxxxxxxxxxxVG4zPks_k",
    "refresh_token": "1//0eLBrwxxxxxxxxxxxxxx-xxxxxxxxxxxxxxxxxxJZ6CMcq-xGY",
    "token_uri": "https://oauth2.googleapis.com/token",
    "client_id": "00000000-xxxxxxxxxxxxxxxxx.apps.googleusercontent.com.apps.googleusercontent.com",
    "client_secret": "GOCSPX-xxxxxx-xxxxxxxxxxxx",
    "scopes": [
        "https://www.googleapis.com/auth/drive.readonly"
    ],
    "expiry": "2022-01-25T05:31:25.195850Z"
}
</code></pre>

“token”: “ya29.xxxxxxxxxxxxxxxxxxxVG4zPks\_k”の部分がアクセストークンです。アクセストークンと共にリフレッシュトークンも発行されていることが確認できます。  
こうして取得したリフレッシュトークンをデバイスに書き込むことでM5PaperからGoogleDrive APIの使用を可能にしています。

ただ、テスト用のアプリケーションだとリフレッシュトークンの有効期限は1週間なため注意が必要です。  
参考：[OAuth2.0を使用してGoogleAPIにアクセスする](https://developers.google.com/identity/protocols/oauth2#expiration)

<p><!--
仕組みとしてはリフレッシュトークンを使用してアクセストークンを取得し、APIにアクセスします。アクセストークンは期限が3600秒(1時間)なので注意が必要です。
リフレッシュトークンとシークレットを使って有効期限の短いアクセストークンを取得することでアクセスする。
--></p>

<h2 id="outline_1__3">M5Paperへの実装について</h2>

ここまででGoogle Drive APIを使用する準備が整いました。  
実装していく内容は以下になります。

<ol>
<li>アクセストークンの取得</li>
<li>画像一覧の取得</li>
<li>表示する画像を選択</li>
<li>画像のダウンロード</li>
<li>画像の描画</li>
<li>DeepSleepのセット</li>
</ol>

<h3 id="outline_1__3_1">1. アクセストークンの取得</h3>

リフレッシュトークンを使用したM5Paperでのアクセストークンの取得について説明します。  
GoogleのチュートリアルではPythonやNode.jsのサンプルがありますが、今回はESP32で実装するためリクエストを作成しなければなりません。

ソースコードを見ながら説明します。

<pre><code class="language-cpp line-numbers">String get_access_token(void)
{
    WiFiClientSecure *client = new WiFiClientSecure;
    if (client)
    {
        client-&gt;setCACert(rootCA);
        {
            HTTPClient https;
            if (https.begin(*client, "https://" + host + "/oauth2/v4/token"))
            {
                String postData = "";
                postData += "refresh_token=" + refresh_token;
                postData += "&amp;client_id=" + client_id;
                postData += "&amp;client_secret=" + client_secret;
                postData += "&amp;grant_type=refresh_token";
                https.addHeader("Content-Type", "application/x-www-form-urlencoded");
                int httpResponseCode = https.POST(postData);
                Serial.println(httpResponseCode);
                String body = https.getString();
                deserializeJson(doc, body);
                delay(10);
                https.end();
            }
        }
    }
    client-&gt;stop();
    String access_token = doc["access_token"];
    return access_token;
}
</code></pre>

HTTPSでアクセスするためWiFiClientSecure.hとHTTPClient.hライブラリを使用しています。

処理の流れとしてはCA証明書をセットし、ホストに対して接続を開始します。接続に成功したら、POSTパラメータにリフレッシュトークンやクライアントIDを設定してPOSTします。

リクエストに成功すると以下のようなJSONが返ってきます。

<pre><code class="language-cpp line-numbers">{
  "access_token": "ya29.*****************************************Tm3hckN3AeMOT9FSGxLTPASwJeg",
  "expires_in": 3599,
  "scope": "https://www.googleapis.com/auth/drive.readonly",
  "token_type": "Bearer"
}
</code></pre>

JSONのパースには[ArduinoJson](https://arduinojson.org/)を使用しています。  
レスポンスはJSONの形で返却されるのでパースするために、一度Stringで受け取り、deserializeJsonでJSON型に格納します。最後にaccess\_tokenだけを抽出して返します。

<h3 id="outline_1__3_2">2. 画像一覧の取得</h3>

画像一覧の取得も流れとしてはアクセストークンの取得と同じでリクエストを組み立てて送信し、返ってきたJSONをパースします。ただ、リクエストをする際に先程取得したアクセストークンを付与します。

ファイル一覧が取得したいので使用するAPIはGET https://www.googleapis.com/drive/v3/filesです。  
このAPIはqパラメーターを付け加えることで検索することができます。

参考：[Search for files and folders](https://developers.google.com/drive/api/v3/search-files)

<p>この資料によると特定のフォルダのファイル一覧を取得するには<span style="background-color:#ededeb; color:#eb5757">`’appDataFolder’ in parents`</span>を付け加えます。<br/>
GoogleDrive側の用意として適当なディレクトリに表示したい画像を保存しておきます。</p>

ディレクトリのIDが必要になるのですが、これはブラウザでGoogleDriveを開いたときのURLのhttps://drive.google.com/drive/u/0/folders/appDataFolderのappDataFolderの部分のことです。

<pre><code class="language-cpp line-numbers">void drive_files(void)
{

    WiFiClientSecure *client = new WiFiClientSecure;
    if (client)
    {
        client-&gt;setCACert(rootCA);
        {
            HTTPClient https;

            String postData = "?q=" + dirId + "+in+parents";

            if (https.begin(*client, "https://" + host + "/drive/v3/files" + postData))
            {
                https.addHeader("Content-Type", "application/json");
                https.addHeader("Authorization", "Bearer " + access_token);
                int httpResponseCode = https.GET();
                Serial.println(httpResponseCode);
                String body = https.getString();

                StaticJsonDocument&lt;200&gt; filter;
                filter["files"][0]["id"] = true;
                filter["files"][0]["name"] = true;
                deserializeJson(filter_body, body, DeserializationOption::Filter(filter));
                serializeJsonPretty(filter_body, Serial);

                int i = 0;
                while (1)
                {
                    String temp_id = filter_body["files"][i]["id"];
                    String temp_name = filter_body["files"][i]["name"];
                    if (temp_id.equals("null"))
                    {
                        break;
                    }
                    images[Str2str(temp_id)] = Str2str(temp_name);
                    i++;
                }

                https.end();
            }
            else
            {
                Serial.println("Connection failed");
            }
        }
    }
    client-&gt;stop();
}
</code></pre>

アクセストークンの取得の時との違いは以下の通りです。

<ul>
<li>POSTからGETになったこと</li>
<li>クエリパラメータが追加されたこと</li>
<li>ヘッダーに<span style="background-color:#ededeb; color:#eb5757">Authorization: Bearer access_token</span>が追加されたこと</li>
</ul>

レスポンスは以下のようにJSON形式で返ってきます。

<pre><code class="language-json line-numbers">{
 "kind": "drive#fileList",
 "incompleteSearch": false,
 "files": [
  {
   "kind": "drive#file",
   "id": "15o9Xq3sTIp8HfcN7M3aLkubXAWxUXw0c",
   "name": "1636343198384.jpg",
   "mimeType": "image/jpeg"
  },
  {
   "kind": "drive#file",
   "id": "14kOpl1ci2FPfQrcEoLF6tRnOB-afAk1Z",
   "name": "IMG_19102021_192425.jpg",
   "mimeType": "image/jpeg"
  },
  {
    ......
  }
 ]
}
</code></pre>

このままだと使いづらいのでdeserializeJsonでフィルターをかけIDとファイル名だけの形に変換しています。その後、C++のstd::mapに格納しています。  
開発中にJSONを格納するメモリが足りずエラーになることがあったので多目にメモリを確保するか、動的にメモリを確保できるように工夫が必要です。

<h3 id="outline_1__3_3">3. 表示する画像を選択</h3>

取得した画像一覧からランダムで次に表示する画像を選択します。

<pre><code class="language-cpp line-numbers">void setup()
{
    ......
    randomSeed(analogRead(33));
    ......
}

String selectImageID()
{
    String oldID = prefs.getString("imageid");
    auto it = images.begin();
    do
    {
        advance(it, random(images.size()));
    } while (!oldID.compareTo(it-&gt;first.c_str()));

    return it-&gt;first.c_str();
}
</code></pre>

ランダムな選択にはArduinoに用意されているrandom()を使用します。シード値には未接続ピンのアナログ値を設定します。setup関数のrandomSeed(analogRead(33));でシード値を設定しています。  
こうすることでシード値を毎回変更して乱数を得ています。これは未接続ピンのノイズを使用する方法です。  
ただランダムに選択してしまうと前回と同じ画像が表示されてしまう可能性があるので、前回の画像と同じだったらもう一度選択し直すようにしています。

プログラム中のString oldID = prefs.getString(“imageid”);はnvsから前回表示した画像IDを取得しています。ESP32はリセットされるとメモリ上のデータは消えてしまうので、前回表示した画像IDはnvsに保存しています。

<h3 id="outline_1__3_4">4. 画像のダウンロード</h3>

ファイルの取得に使用するAPIは  
https://www.googleapis.com/drive/v3/files/fileIdです。画像のダウンロードのプログラムはM5Paperのサンプルプログラム<https://github.com/m5stack/M5EPD/blob/main/src/M5EPD_Canvas.cpp#L1117>を参考にしています。

<pre><code class="language-cpp line-numbers">int getPic_drive(String image_id, uint8_t *&amp;pic)
{
    WiFiClientSecure *client = new WiFiClientSecure;
    if (client)
    {
        client-&gt;setCACert(rootCA);
        {
            HTTPClient https;
            Serial.println("HTTPS GET");

            if (https.begin(*client, "https://" + host + "/drive/v3/files/" + image_id + "?alt=media"))
            {
                https.addHeader("Authorization", "Bearer " + access_token);
                int httpResponseCode = https.GET();
                Serial.println(httpResponseCode);
                size_t size = https.getSize();
                Serial.print("Pyload Size ");
                Serial.println(size);
                if (httpResponseCode == HTTP_CODE_OK || httpResponseCode == HTTP_CODE_MOVED_PERMANENTLY)
                {
                    WiFiClient *stream = https.getStreamPtr();
                    pic = (uint8_t *)ps_malloc(size);
                    size_t offset = 0;
                    while (https.connected())
                    {
                        size_t len = stream-&gt;available();
                        if (!len)
                        {
                            delay(1);
                            continue;
                        }
                        stream-&gt;readBytes(pic + offset, len);
                        offset += len;
                        if (offset == size)
                        {
                            break;
                        }
                    }
                }
                https.end();
                return size;
            }
            else
            {
                Serial.println("Connection failed");
            }
        }
    }
    client-&gt;stop();
}
</code></pre>

<h3 id="outline_1__3_5">5. 画像の表示</h3>

GoogleDriveからダウンロードした画像をcanvas.drawJpg()に渡してM5Paperに表示しています。

<pre><code class="language-cpp line-numbers">void drawPic_drive(void)
{
    String imageid = selectImageID();
    uint8_t *pic = nullptr;

    int size = getPic_drive(imageid, pic);

    Serial.print("Size : ");
    Serial.println(size);

    canvas.createCanvas(540, 960);
    canvas.setTextSize(3);
    canvas.drawJpg(pic, size);

    canvas.pushCanvas(0, 0, UPDATE_MODE_GC16);

    free(pic);
    pic = NULL;

    prefs.putString("imageid", imageid);
    delay(500);
}
</code></pre>

画像の表示後、画像のデータを開放しnvsに表示した画像のIDを保存します。  
書き換え処理を抜けてすぐにDeepSleepに入ると画像が更新されなかったのでDelayを挿入しています。

<h3 id="outline_1__3_6">6. DeepSleepのセット</h3>

ESP32にはDeepSleepと呼ばれる低消費電力でスリープするモードが搭載されています。  
使用するにはesp\_sleep\_enable\_timer\_wakeupでタイマーをセットし、esp\_deep\_sleep\_startでスリープに入ります。DeepSleepモードはメモリの状態が保存されないためnvsにデータを保存します。

<pre><code class="language-cpp line-numbers">uint64_t time = 7200000000;
esp_sleep_enable_timer_wakeup(time);
esp_deep_sleep_start();
</code></pre>

タイマーはマイクロ秒単位で設定できます。スリープからの復帰は再起動と同じなので、void setup()から処理が始まります。記事の最後にソースコード全体を載せているので細かいところまで気になる方はご覧ください。

<h2 id="outline_1__4">おわりに</h2>

エラー処理してなかったりと甘いところはあるのですが、ひとまず完成しました。  
実際に部屋において2,3日使用してみたのですが、気づいたら表示されている画像が変わっているのは面白いですね。

開発する中で、HTTPSの暗号処理がブラウザだと意識しないのに対しマイコンだと重かったり、メモリサイズについて考えなければならないと、制限や不便なところもありますがそこが組み込みというかIoTの面白いところでもあると思います。

実装してみて、色々と機能を追加できそうなので今後もっと遊びたいなと思います。  
お読みいただきありがとうございました。

最後になりますが、この記事で解説したソースコードの全体はこちらです。  
[M5PhotoPaper](https://github.com/ringo156/M5PhotoPaper)
