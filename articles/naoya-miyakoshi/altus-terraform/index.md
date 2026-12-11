---
title: ALTUSのインフラリソースをTerraformで管理する
published: '2024-02-29'
updated: '2024-11-28'
categories:
- infra
summary: はじめに GMOグローバルサイン・ホールディングスの宮越です。パブリッククラウドサービス「ALTUS」の運用を担当しております。 ALTUSはCloudstackベースの国産パブリッククラウドで、6000件以上の導入実績と万全なカスタマーサポート体制
  […]
cover: images/thumnail_z3-768x432.png
thumbnail: images/thumnail_z3-375x211.png
legacy_images:
  wp_editor_md_ad0611225a27e081d6ebba310e0570bc.jpg: /wp-content/uploads/2024/02/wp_editor_md_ad0611225a27e081d6ebba310e0570bc.jpg
  thumnail_z3-768x432.png: /wp-content/uploads/2024/11/thumnail_z3-768x432.png
  thumnail_z3-375x211.png: /wp-content/uploads/2024/11/thumnail_z3-375x211.png
---

<div class="outline">
<span class="outline__title">目次</span>
<input class="outline__toggle" id="outline__toggle" type="checkbox"/>
<label class="outline__switch" for="outline__toggle"></label>
<ul class="outline__list outline__list-2"><li class="outline__item"><a class="outline__link" href="#outline_1__1"><span class="outline__number">1</span> はじめに</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__2"><span class="outline__number">2</span> Terraformとは</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__3"><span class="outline__number">3</span> Terraformインストール方法(Windows)</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4"><span class="outline__number">4</span> プロバイダ 設定</a><ul class="outline__list outline__list-3"><li class="outline__item"><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__4_0_1"><span class="outline__number">4.0.1</span> .tf ファイル</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__4_0_2"><span class="outline__number">4.0.2</span> .tfvarsファイル</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__5"><span class="outline__number">5</span> Terraformプロジェクト 初期セットアップ</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6"><span class="outline__number">6</span> ALTUS Terraform操作 実用例</a><ul class="outline__list outline__list-3"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1"><span class="outline__number">6.1</span> リソース作成</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_1"><span class="outline__number">6.1.1</span> 定義ファイル作成</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_1_1"><span class="outline__number">6.1.1.1</span> Basicシリーズ用 定義ファイル</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_1_2"><span class="outline__number">6.1.1.2</span> Isolateシリーズ用 定義ファイル</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_1_3"><span class="outline__number">6.1.1.3</span> パラメータ説明</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_2"><span class="outline__number">6.1.2</span> terraform plan</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_3"><span class="outline__number">6.1.3</span> terraform apply</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_1_4"><span class="outline__number">6.1.4</span> terraform show</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2"><span class="outline__number">6.2</span> リソース変更（service_offering）</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_1"><span class="outline__number">6.2.1</span> 定義ファイル修正</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_2"><span class="outline__number">6.2.2</span> terraform plan</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_3"><span class="outline__number">6.2.3</span> terraform apply / show</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_2_4"><span class="outline__number">6.2.4</span> 注意点</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3"><span class="outline__number">6.3</span> リソース変更（template）</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_1"><span class="outline__number">6.3.1</span> 定義ファイル修正</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_2"><span class="outline__number">6.3.2</span> terraform plan</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_3_3"><span class="outline__number">6.3.3</span> terraform apply / show</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4"><span class="outline__number">6.4</span> リソース追加</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_4_1"><span class="outline__number">6.4.1</span> 定義ファイル修正</a><ul class="outline__list outline__list-5"><li class="outline__item"><a class="outline__link" href="#outline_1__6_4_1_1"><span class="outline__number">6.4.1.1</span> virtual_machine_id</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4_1_2"><span class="outline__number">6.4.1.2</span> zone</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4_1_3"><span class="outline__number">6.4.1.3</span> disk_offering</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4_2"><span class="outline__number">6.4.2</span> terraform plan</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_4_3"><span class="outline__number">6.4.3</span> terraform apply / show</a></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_5"><span class="outline__number">6.5</span> リソース削除</a><ul class="outline__list outline__list-4"><li class="outline__item"><a class="outline__link" href="#outline_1__6_5_1"><span class="outline__number">6.5.1</span> 定義ファイル修正</a></li><li class="outline__item"><a class="outline__link" href="#outline_1__6_5_2"><span class="outline__number">6.5.2</span> terraform plan / apply</a></li></ul></li></ul></li><li class="outline__item"><a class="outline__link" href="#outline_1__7"><span class="outline__number">7</span> さいごに</a></li></ul>
</div>

<h2 id="outline_1__1">はじめに</h2>

GMOグローバルサイン・ホールディングスの宮越です。パブリッククラウドサービス「ALTUS」の運用を担当しております。

ALTUSはCloudstackベースの国産パブリッククラウドで、6000件以上の導入実績と万全なカスタマーサポート体制を備えたクラウドサービスとなります。

サーバー運用初心者に優しい設計となっており、Web上のコンソール画面での直感的な操作でクラウドインフラの構築、運用、管理を行うことができます。

しかし、仮想サーバーの作成や設定変更などを頻繁に行うお客様にとっては、逐一画面上で操作するのは手間となってしまう側面もあります。また、お客様の中にはリソースを厳密にエクセルなどで管理されているところもあるかと思います。

そこで今回、大規模にサーバー運用をされている方々や運用効率化を検討されている方々向けに、ALTUSのリソースをTerraformで管理する方法を紹介したいと思います。

<h2 id="outline_1__2">Terraformとは</h2>

TerraformはHashiCorp社が開発したオープンソースのIac(インフラストラクチャー・アズ・コード)ツールです。Iacとは言葉通り、インフラをコードで管理する考えとなります。サーバ、ネットワーク、ストレージなどのリソースをコードとして設定ファイルに記述することで、記述した通りの環境セットアップを自動で行うことが可能です。手動プロセスでの人為ミスを回避できたり、運用負担を減少できたりといった利点があります。

この仕組みのおかげで、設定ファイルの内容と実際のインフラ環境がピッタリ重なりあう状態をキープできるので、インフラリソースの状態をエクセルに書き込むといった管理の手間を減らせるのも強みです。

<h2 id="outline_1__3">Terraformインストール方法(Windows)</h2>

WindowsのPCやサーバーでTerraformを使えるようになるまでの方法を紹介します。インストールと題していますが、公式サイトからバイナリをダウンロードして解凍するだけで使えるようになります。

<ol>
<li><a class="wp-editor-md-post-content-link" href="https://developer.hashicorp.com/terraform/install" title="Terraformの公式サイト">Terraformの公式サイト</a>から使用しているWindowsのプロセッサに応じてバイナリをダウンロードします。</li>
</ol>

筆者のPCはx64 ベースのプロセッサだったので、AMD64のバージョンを選びました。  
[![](images/wp_editor_md_ad0611225a27e081d6ebba310e0570bc.jpg)](images/wp_editor_md_ad0611225a27e081d6ebba310e0570bc.jpg)

<ol start="2">
<li>zipファイルがダウンロードされます。解凍すると、「terraform.exe」というファイルが出力されます。
</li>
<li>
<p>terraform.exeを任意の作業フォルダに移動します。</p>
</li>
<li>
<p>環境変数を設定します。そうすることで、コマンドプロンプトからterraformコマンドを直接実行可能になります。</p>
</li>
</ol>

<pre><code class="line-numbers">・[コントロールパネル]-[システムとセキュリティ]-[システムの詳細設定]を選択

・システム環境変数の「Path」を選択して「編集」をクリック

・「新規」をクリックして、terraform.exeがあるパス（例：C:\terraform）を追加

・OKを押して環境変数を保存
</code></pre>

terraformコマンドが実行可能か確認します。

<pre><code class="language-bash line-numbers">c:\&gt;terraform --version
Terraform v1.7.4
on windows_amd64
</code></pre>

以上を以てWindowsでterraformが使用可能になります。  
LinuxやMacOS等の他OSも同じ方法でTerraformを導入可能ですので、是非お試しください。

以降もWindowsのPCからTerraformを実施していますので、その点ご留意ください。

<h2 id="outline_1__4">プロバイダ 設定</h2>

冒頭で述べたようにALTUSはCloudstackベースのクラウドサービスです。  
TerraformではCloudStack Provider(CloudStack環境を管理するためのプラグイン)が提供されているので、これを使用してALTUS環境に接続することができます。

任意のフォルダに新しく 「.tf ファイル」(Terraform設定ファイル)と「.tfvarsファイル」(変数定義ファイル)を作成します。

<h4 id="outline_1__4_0_1">.tf ファイル</h4>

`providers.tf`というファイル名でCloudStack Providerを使用するための設定を記述します。  
APIキー、シークレットキーもこのファイルに記述可能ですが、セキュリティ上の理由から固有の認証情報は.tfvarsファイルに記載して参照するようにします。

<pre><code class="language-tf line-numbers">variable "api_key" {}
variable "secret_key" {}

terraform {
  required_providers {
    cloudstack = {
      source = "cloudstack/cloudstack"
      version = "0.4.0"
    }
  }
}

provider "cloudstack" {
  api_url    = "https://tky001b.pf.gmocloud.com/client/api"
  api_key    = "${var.api_key}"
  secret_key = "${var.secret_key}"
  http_get_only = true
}
</code></pre>

providerで指定しているAPI URL(エンドポイント)、APIキー、シークレットキーは以下サイトの手順から確認することができます。

[[ALTUS Basic API] APIキー/アクセスキーの取得](https://helpcenter.gmocloud.com/altus/s/article/ch-3460)

[[ALTUS Isolate API] APIキー/アクセスキーの取得](https://helpcenter.gmocloud.com/altus/s/article/ch-3574 "[ALTUS Isolate API] APIキー/アクセスキーの取得")

<h4 id="outline_1__4_0_2">.tfvarsファイル</h4>

`terraform.tfvars`にAPIキー、シークレットキーの情報を記載します。

<pre><code class="language-tf line-numbers">api_key = "YOUR_API_KEY"
secret_key = "YOUR_SECRET_KEY"
</code></pre>

<h2 id="outline_1__5">Terraformプロジェクト 初期セットアップ</h2>

`terraform init`コマンドを実行してTerraformの初期セットアップを行います。  
これにより、providers.tfで指定したプロバイダ(CloudStack Provider)のダウンロード・インストールがなされ、ALTUS環境との通信が可能になります。

<pre><code class="language-bash line-numbers">C:\tf_project&gt; terraform init

Initializing the backend...

Initializing provider plugins...
- Finding cloudstack/cloudstack versions matching "0.4.0"...
- Installing cloudstack/cloudstack v0.4.0...
- Installed cloudstack/cloudstack v0.4.0 (self-signed, key ID AEA5313845ADC482)

＜＜＜中略＞＞＞
Terraform has been successfully initialized!
</code></pre>

`terraform init`はプロジェクトが新規である場合や、.tfファイルに変更を加えた後（特にプロバイダー関連の変更）などに必要な作業となります。Terraformでの作業を開始する際の最初のステップです。

これでTerraformでALTUSのリソースを管理する環境が整いました。次項以降では、リソースの作成、変更、追加、削除の操作についてそれぞれ基本的な実用例を紹介していきます。

<h2 id="outline_1__6">ALTUS Terraform操作 実用例</h2>

<h3 id="outline_1__6_1">リソース作成</h3>

.tfファイルでcloudstack\_instanceを定義することで仮想サーバー(VM)を作成することができます。

ALTUSでは、BasicとIsolateの二つのシリーズを提供しており、シリーズによってVMを作成するパラメータが異なるため、それぞれ実例を紹介する形を取ります。

[BasicシリーズとIsolateシリーズの違いと共通点](https://altus.gmocloud.com/compare/?navi=pubtop "BasicシリーズとIsolateシリーズの違いと共通点")

<h4 id="outline_1__6_1_1">定義ファイル作成</h4>

<h5 id="outline_1__6_1_1_1">Basicシリーズ用 定義ファイル</h5>

以下の内容で`basic-terraform.tf` ファイルを作成します。※ファイル名は任意

<pre><code class="language-tf line-numbers">resource "cloudstack_instance" "vm01" {
  name             = "tf-vm01"
  display_name     = "tf-vm01"
  zone             = "Basic_tky003"
  service_offering = "m1.small"
  security_group_names = ["Normal"]
  template         = "AlmaLinux 9.3 20240207"
  expunge          = true
}
</code></pre>

<h5 id="outline_1__6_1_1_2">Isolateシリーズ用 定義ファイル</h5>

以下の内容で`isolate-terraform.tf` ファイルを作成します。Basicとの違いは、security\_groupの代わりにnetworkを指定しています。

<pre><code class="language-tf line-numbers">resource "cloudstack_instance" "vm01" {
  name             = "tf-vm01"
  display_name     = "tf-vm01"
  zone             = "Isolate_tky001"
  service_offering = "SV2(1 vCPU / 2GB RAM)"
  network_id = "35d2acc8-654f-403d-840d-dd48de0f0dd8"
  template         = "AlmaLinux 9.3 20240207"
  expunge          = true
}
</code></pre>

<h5 id="outline_1__6_1_1_3">パラメータ説明</h5>

<blockquote><p>
  ・name: 仮想サーバー名（必須）<br/>
  ・display_name: 仮想サーバー表示名（任意）<br/>
  ・zone: 仮想サーバー作成先のゾーン名またはID（必須）<br/>
  ・service_offering：サービスオファリング(CPU/メモリのサイズ)名またはID（必須）<br/>
  ・security_group_names：セキュリティーグループ(ファイアーウォール)名。リスト形式で記載します。（任意）<br/>
  ・template：OSテンプレート名またはID（必須）<br/>
  ・expunge: インスタンスが破棄されたときに抹消されるかどうかを決定するフラグ（任意、default:false）
</p></blockquote>

<h4 id="outline_1__6_1_2">terraform plan</h4>

実際の作成を実行する前に、`teraform plan`コマンドでTerraformによるインフラストラクチャーの変更計画を表示させ、表示内容が意図した結果であるかを確認(レビュー)します。もし記述に問題があればエラーを出してくれます。

<pre><code class="language-bash line-numbers">PS C:\tf&gt; terraform plan

Terraform used the selected providers to generate the following execution plan. Resource actions are indicated with the following symbols:
  + create

Terraform will perform the following actions:

  # cloudstack_instance.vm01 will be created
  + resource "cloudstack_instance" "vm01" {
      + display_name         = "tf-vm01"
      + expunge              = true
      + group                = (known after apply)
      + id                   = (known after apply)
      + ip_address           = (known after apply)
      + name                 = "tf-vm01"
      + network_id           = (known after apply)
      + project              = (known after apply)
      + root_disk_size       = (known after apply)
      + security_group_names = [
          + "Normal",
        ]
      + service_offering     = "m1.small"
      + start_vm             = true
      + tags                 = (known after apply)
      + template             = "AlmaLinux 9.3 20240207"
      + zone                 = "Basic_tky003"
    }
</code></pre>

VMの作成計画が表示されました。左にある`+` はリソースが新規に作成されることを示しています。

<h4 id="outline_1__6_1_3">terraform apply</h4>

planで問題ないことが確認できたら、`terraform apply`コマンドで適用を実行します。

<pre><code class="language-bash line-numbers">PS C:\tf&gt; terraform apply
＜＜＜中略＞＞＞
cloudstack_instance.vm01: Still creating... [1m30s elapsed]
cloudstack_instance.vm01: Creation complete after 1m33s [id=517bf3ef-adfa-4bf9-8506-eb5e298e86d0]

Apply complete! Resources: 1 added, 0 changed, 0 destroyed.
</code></pre>

定義ファイルの記述通りに仮想サーバーが自動で構築されました。

<h4 id="outline_1__6_1_4">terraform show</h4>

applyコマンドの処理が完了したら、`terraform show`コマンドで作成された仮想サーバーの情報を見ることができます。

<p>planで<strong>(known after apply)</strong>と表示されていたパラメータの値も参照できるようになっています。</p>

<pre><code class="language-bash line-numbers">C:\tf&gt; terraform show
# cloudstack_instance.vm01:
resource "cloudstack_instance" "vm01" {
    display_name         = "tf-vm01"
    expunge              = true
    id                   = "517bf3ef-adfa-4bf9-8506-eb5e298e86d0"
    ip_address           = "172.31.231.103"
    name                 = "tf-vm01"
    network_id           = "8e555c76-8da9-45ee-9352-e6314ed6c890"
    root_disk_size       = 20
    security_group_names = [
        "Normal",
    ]
    service_offering     = "m1.small"
    start_vm             = true
    tags                 = {}
    template             = "AlmaLinux 9.3 20240207"
    zone                 = "Basic_tky003"
}
</code></pre>

<h3 id="outline_1__6_2">リソース変更（service_offering）</h3>

Terraformでは設定ファイルを書き換えることで、実際のリソースに変更を反映させることができます。

ここでは、service\_offering(CPU/メモリのサイズ)を変更してみます。

<h4 id="outline_1__6_2_1">定義ファイル修正</h4>

`basic-terraform.tf` のservice\_offering をm1.small から m1.large に変更します。

<pre><code class="language-tf line-numbers">resource "cloudstack_instance" "vm01" {
  name             = "tf-vm01"
  display_name     = "tf-vm01"
  zone             = "Basic_tky003"
  service_offering = "m1.large"
  security_group_names = ["Normal"]
  template         = "AlmaLinux 9.3 20240207"
  expunge          = true
}
</code></pre>

<h4 id="outline_1__6_2_2">terraform plan</h4>

planを実行すると次のように変更内容が表示されます。

<pre><code class="language-bash line-numbers">  # cloudstack_instance.vm01 will be updated in-place
  ~ resource "cloudstack_instance" "vm01" {
        id                   = "517bf3ef-adfa-4bf9-8506-eb5e298e86d0"
        name                 = "tf-vm01"
      ~ service_offering     = "m1.small" -&gt; "m1.large"
        tags                 = {}
        # (9 unchanged attributes hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.
</code></pre>

`~`マークはリソースに変更が加えられることを示します。

<h4 id="outline_1__6_2_3">terraform apply / show</h4>

`terraform apply`で変更を反映させ、`terraform show` コマンドでservice\_offering(CPU/メモリのサイズ)が変更されていることが確認できます。

<pre><code class="language-bash line-numbers">C:\tf&gt; terraform apply
＜＜＜中略＞＞＞
Apply complete! Resources: 0 added, 1 changed, 0 destroyed.

C:\tf&gt; terraform show
# cloudstack_instance.vm01:
resource "cloudstack_instance" "vm01" {
    display_name         = "tf-vm01"
    expunge              = true
    id                   = "517bf3ef-adfa-4bf9-8506-eb5e298e86d0"
    ip_address           = "172.31.231.103"
    name                 = "tf-vm01"
    network_id           = "8e555c76-8da9-45ee-9352-e6314ed6c890"
    root_disk_size       = 20
    security_group_names = [
        "Normal",
    ]
    service_offering     = "m1.large"
    start_vm             = true
    tags                 = {}
    template             = "AlmaLinux 9.3 20240207"
    zone                 = "Basic_tky003"
}
</code></pre>

<h4 id="outline_1__6_2_4">注意点</h4>

service\_offeringの変更は仮想サーバーの電源を停止しなければできない処理となります。apply実行時に特に警告などはなかったですが、変更の反映中にバックグラウンドで仮想サーバーの停止も行われていました。

変更内容によっては、サーバー停止が発生するので、その点は考慮の上実行する必要があります。

<h3 id="outline_1__6_3">リソース変更（template）</h3>

templateの値を変更する事例も紹介します。

<h4 id="outline_1__6_3_1">定義ファイル修正</h4>

`basic-terraform.tf` のtemplate をAlmaLinux 9.3 20240207 から AlmaLinux 8.9 20240207 に変更します。

<pre><code class="language-tf line-numbers">resource "cloudstack_instance" "vm01" {
  name             = "tf-vm01"
  display_name     = "tf-vm01"
  zone             = "Basic_tky003"
  service_offering = "m1.large"
  security_group_names = ["Normal"]
  template         = "AlmaLinux 8.9 20240207"
  expunge          = true
}
</code></pre>

<h4 id="outline_1__6_3_2">terraform plan</h4>

planを実行すると次のように変更内容が表示されます。

<pre><code class="language-bash line-numbers">  # cloudstack_instance.vm01 must be replaced
-/+ resource "cloudstack_instance" "vm01" {
      + group                = (known after apply)
      ~ id                   = "517bf3ef-adfa-4bf9-8506-eb5e298e86d0" -&gt; (known after apply)
      ~ ip_address           = "172.31.231.103" -&gt; (known after apply)
        name                 = "tf-vm01"
      ~ network_id           = "8e555c76-8da9-45ee-9352-e6314ed6c890" -&gt; (known after apply)
      + project              = (known after apply)
      ~ root_disk_size       = 20 -&gt; (known after apply)
      ~ tags                 = {} -&gt; (known after apply)
      ~ template             = "AlmaLinux 9.3 20240207" -&gt; "AlmaLinux 8.9 20240207" # forces replacement
        # (6 unchanged attributes hidden)
    }

Plan: 1 to add, 0 to change, 1 to destroy.
</code></pre>

service\_offeringを変更したときと異なり、既存の仮想サーバーが削除され再作成される内容が表示されました。仮想サーバーのテンプレートを変えるということは、中のOSを別物にすることと同じなので、サーバーを一度抹消し、再作成する動きになってしまいます。

<h4 id="outline_1__6_3_3">terraform apply / show</h4>

`terraform apply`で変更を反映させると、仮想サーバーに対してDestroyとCreateの処理が流れます。showで確認すると、idやtemplateが変わり、別のリソースとして作り直されたことが見て取れます。

<pre><code class="language-bash line-numbers">C:\tf&gt; terraform apply
＜＜＜中略＞＞＞
cloudstack_instance.vm01: Destroying... [id=517bf3ef-adfa-4bf9-8506-eb5e298e86d0]
＜＜＜中略＞＞＞
cloudstack_instance.vm01: Creating...

C:\tf&gt; terraform show
# cloudstack_instance.vm01:
resource "cloudstack_instance" "vm01" {
    display_name         = "tf-vm01"
    expunge              = true
    id                   = "ac087d1a-3047-424f-ae00-3b72b95b8254"
    ip_address           = "172.31.231.103"
    name                 = "tf-vm01"
    network_id           = "8e555c76-8da9-45ee-9352-e6314ed6c890"
    root_disk_size       = 20
    security_group_names = [
        "Normal",
    ]
    service_offering     = "m1.large"
    start_vm             = true
    tags                 = {}
    template             = "AlmaLinux 8.9 20240207"
    zone                 = "Basic_tky003"
}
</code></pre>

<h3 id="outline_1__6_4">リソース追加</h3>

仮想サーバーに一つデータディスクを追加してみます。

<h4 id="outline_1__6_4_1">定義ファイル修正</h4>

`basic-terraform.tf` にデータディスクの定義を追記します。  
tf-datadisk01 という名前で10Gのデータディスクを作成し、先ほど作成した仮想マシンへアタッチします。

<pre><code class="language-tf line-numbers">resource "cloudstack_disk" "datadisk01" {
  name             = "tf-datadisk01"
  disk_offering    = "51b2caac-cfda-44e2-8212-ff424ab112a7"
  size             = 10
  attach           = true
  virtual_machine_id  = "ac087d1a-3047-424f-ae00-3b72b95b8254"
  zone             = "${cloudstack_instance.vm01.zone}"
}
</code></pre>

各パラメータの参照方法は次の通りです。

<h5 id="outline_1__6_4_1_1">virtual_machine_id</h5>

`terraform show`コマンドで参照可能です。

<pre><code class="language-tf line-numbers">resource "cloudstack_instance" "vm01" {
    display_name         = "tf-vm01"
    expunge              = true
    id                   = "ac087d1a-3047-424f-ae00-3b72b95b8254"
</code></pre>

<h5 id="outline_1__6_4_1_2">zone</h5>

ゾーンは`${cloudstack_instance.vm01.zone}`という形で変数定義して参照します。

<h5 id="outline_1__6_4_1_3">disk_offering</h5>

ALTUSの仕様で、disk\_offering(ディスクのプリセット構成)はIDでの指定に限られます。提供しているdisk\_offeringは`Standard Disk 1GB~2000GB`のみなので、そのIDを調べる必要があります。

少し裏技な感じですが、次の方法でIDを参照可能です。

<ul>
<li>ALTUSの<a class="wp-editor-md-post-content-link" href="https://pf.gmocloud.com/login" title="ポータルサイト">ポータルサイト</a>にログイン</li>
<li>ポータルサイトから該当のシリーズ(Basic/Isolate)のWebコンソールに接続</li>
<li>Webコンソールへの接続に用いたWebブラウザで新しいタブを追加し、以下のURLにアクセス</li>
<li>idタグの値が指定するIDとなります。</li>
</ul>

<pre><code class="line-numbers">&lt;Basic&gt;
https://tky001b.pf.gmocloud.com/client/api?command=listDiskOfferings&amp;name=Standard%20Disk%201GB%7E2000GB

&lt;Isolate&gt;
https://tky001i.pf.gmocloud.com/client/api?command=listDiskOfferings&amp;name=Standard%20Disk%201GB%7E2000GB
</code></pre>

<h4 id="outline_1__6_4_2">terraform plan</h4>

planを実行すると次のようにデータディスクが作成される内容が表示されます。

<pre><code class="language-tf line-numbers">  # cloudstack_disk.datadisk01 will be created
  + resource "cloudstack_disk" "datadisk01" {
      + attach             = true
      + device_id          = (known after apply)
      + disk_offering      = "51b2caac-cfda-44e2-8212-ff424ab112a7"
      + id                 = (known after apply)
      + name               = "tf-datadisk01"
      + project            = (known after apply)
      + shrink_ok          = false
      + size               = 10
      + tags               = (known after apply)
      + virtual_machine_id = "ac087d1a-3047-424f-ae00-3b72b95b8254"
      + zone               = "Basic_tky003"
    }

Plan: 1 to add, 0 to change, 0 to destroy.
</code></pre>

<h4 id="outline_1__6_4_3">terraform apply / show</h4>

`terraform apply`, `terraform show` を実行すると実際にデータディスクが作成され仮想サーバーにアタッチされたことが確認できます。

<pre><code class="language-bash line-numbers">C:\tf&gt; terraform apply
</code></pre>

<pre><code class="language-bash line-numbers">C:\tf&gt; terraform show
# cloudstack_disk.datadisk01:
resource "cloudstack_disk" "datadisk01" {
    attach             = true
    device_id          = 1
    disk_offering      = "51b2caac-cfda-44e2-8212-ff424ab112a7"
    id                 = "28531041-899b-444a-8a8b-5abe19b1f6e7"
    name               = "tf-datadisk01"
    shrink_ok          = false
    size               = 10
    tags               = {}
    virtual_machine_id = "ac087d1a-3047-424f-ae00-3b72b95b8254"
    zone               = "Basic_tky003"
}

# cloudstack_instance.vm01:
resource "cloudstack_instance" "vm01" {
    display_name         = "tf-vm01"
    expunge              = true
    id                   = "ac087d1a-3047-424f-ae00-3b72b95b8254"
    ip_address           = "172.31.231.103"
    name                 = "tf-vm01"
    network_id           = "8e555c76-8da9-45ee-9352-e6314ed6c890"
    root_disk_size       = 20
    security_group_names = [
        "Normal",
    ]
    service_offering     = "m1.large"
    start_vm             = true
    tags                 = {}
    template             = "AlmaLinux 8.9 20240207"
    zone                 = "Basic_tky003"
}
</code></pre>

<h3 id="outline_1__6_5">リソース削除</h3>

設定ファイルからリソースの記述消して、`terraform apply`を実行することでリソースを削除することができます。

<h4 id="outline_1__6_5_1">定義ファイル修正</h4>

今回はデータディスクを削除してみます。  
`basic-terraform.tf`のデータディスクの部分をコメントアウト(/\*~\*/)します。

<pre><code class="language-tf line-numbers">resource "cloudstack_instance" "vm01" {
  name             = "tf-vm01"
  display_name     = "tf-vm01"
  zone             = "Basic_tky003"
  service_offering = "m1.large"
  security_group_names = ["Normal"]
  template         = "AlmaLinux 9.3 20240207"
  expunge          = true
}

/*
resource "cloudstack_disk" "datadisk01" {
  name             = "tf-datadisk01"
  disk_offering    = "51b2caac-cfda-44e2-8212-ff424ab112a7"
  size             = 10
  attach           = true
  virtual_machine_id  = "a6ebb351-4f86-4d60-9e21-4c3f1d61baaf"
  zone             = "${cloudstack_instance.vm01.zone}"
}
*/
</code></pre>

<h4 id="outline_1__6_5_2">terraform plan / apply</h4>

planで確認すると次の結果が表示されます。`-` はリソースが削除されること示すマークです。

<pre><code class="language-bash line-numbers">  # cloudstack_disk.datadisk01 will be destroyed
  # (because cloudstack_disk.datadisk01 is not in configuration)
  - resource "cloudstack_disk" "datadisk01" {
      - attach             = true -&gt; null
      - device_id          = 1 -&gt; null
      - disk_offering      = "51b2caac-cfda-44e2-8212-ff424ab112a7" -&gt; null
      - id                 = "28531041-899b-444a-8a8b-5abe19b1f6e7" -&gt; null
      - name               = "tf-datadisk01" -&gt; null
      - shrink_ok          = false -&gt; null
      - size               = 10 -&gt; null
      - tags               = {} -&gt; null
      - virtual_machine_id = "a6ebb351-4f86-4d60-9e21-4c3f1d61baaf" -&gt; null
      - zone               = "Basic_tky003" -&gt; null
    }

Plan: 0 to add, 0 to change, 1 to destroy.
</code></pre>

`terraform apply`を実行して削除を行います。  
もしデータディスクをもう一度作り直したいという場合はコメントアウトを外して再度applyすれば、すぐに復元できます。

<h2 id="outline_1__7">さいごに</h2>

この記事では、ALTUSのリソースをTerraformで管理する方法を紹介しました。Terraformを使うことで、仮想サーバーの作成・変更・追加・削除などの運用作業を効率化し、エラーを防ぐことができます。

もし興味を持って、より活用したいということがあれば、以下のTerraformの公式ドキュメントを参考にし、楽しみながらサーバー運用を行って頂ければ嬉しいです。

[Terraform公式ドキュメント](https://registry.terraform.io/providers/cloudstack/cloudstack/latest/docs "Terraform公式ドキュメント")

筆者がTerraformを使ってみて一番に思ったのは、使い方がすごくシンプルだということです。もちろん最初の学習コストは少しありますが、一度定義ファイルを整えてしまえば、あとは「plan」「apply」「show」コマンドだけで操作ができて、とても楽でした。たくさんWebで操作して管理している方には本当にオススメです。

ALTUSを利用されている方々の中には厳密に手順を管理してサーバー運用を行っている方もいらっしゃると思います。Web UIでの作業ですと、視覚的に分かりやすい反面、手順書として書き起こす際に説明の表現に困ることが、私の経験ではありました。

一方、Terraformならばコード/コマンドベースの運用になるので、手順書への書き起こしや資料として整理しやすい利点があります。また、定義ファイルがそのまま設計書としての役割も果たせるので、資料作成の工数を削減することもできます。

ALTUSの運用を効率化したい方や、IaCの導入を考えている方は、ぜひTerraformを活用してみてください。
