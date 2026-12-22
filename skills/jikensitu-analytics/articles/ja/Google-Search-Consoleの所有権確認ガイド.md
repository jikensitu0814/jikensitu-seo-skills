# Google Search Consoleの所有権確認ガイド：4つの方法で認証を完了する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/gsc-verification-ja/) · 2026-07-31 UTC · [主題參考](../../references/analytics.md)

Google Domainでドメインを購入した場合、最近「Squarespace Domainsに移行した後、「（あなたのドメイン）」がSearch Consoleの認証ステータスを失う可能性があります」というメールを受け取ったことがあるでしょう。しかし、Googleの説明は少し簡潔すぎて、実際の操作には大きな困難があります。そこで、この記事では4つの認証方法を実際に操作して、あなたがこの問題をできるだけ早く解決できるようにします！

## Google Search Consoleのデータを理解する

操作を始める前に、自分のリソースタイプが何であるかを理解してください。

以下の画像のように、ドメインのみが表示され、下部に”ドメインリソース”のヒントが表示されている場合は、後ろの”ドメインリソース認証”の項目を読んでください。

httpで始まるURLがある場合、これは”URLリソース”を意味します。後ろの”URLリソース認証”の項目を読んでください。

## ドメインリソース認証

ドメインリソースを使用している読者のために、Googleは”ドメイン名プロバイダ”の認証方法のみを提供しています。以下の手順に従って認証を行ってください。

ドメイン名プロバイダの認証

### [ステップ1]認証コードをコピー

まず、Google Search consoleの「設定」->「所有者権限」画面に移動し、「ドメイン名プロバイダ」の認証方法をクリックします。すると、以下の画像の赤枠内に表示される認証コードが表示されます。これは後で使用します。

### [ステップ2]DNS設定を変更

次に、[Google domain](https://domains.google.com/)に移動し、購入したドメインのコントロールパネルを開きます。

左側の「DNS」ボタンをクリックし、上部の「デフォルトのネームサーバ」をクリックすると、「カスタムレコード」のセクションにデータを入力できます。

以下の例に従って、対応するフィールドにデータを入力します。

ホスト名:(記入不要)

タイプ:TXTを選択

TTL:3600

データ:先ほどコピーした認証コード(先頭はgoogle-site-verification=)を貼り付けます。

完了したら保存します。

もともと”カスタムネームサーバ”を使用していた場合、一時的にDNS設定をGoogle認証に切り替えるために、上部の「これらの設定に切り替える」をクリックしてください。

次に、Google Search Consoleの所有者権限画面に戻り、右下の”認証”をクリックします。

完了したら、元々”カスタムネームサーバ”を使用していた読者は、Google Domainに戻ってDNS設定を元に戻すことを忘れないでください。

## URLリソース認証

URLリソースの認証方法はより多く、上記のドメイン名プロバイダの他にもいくつかの方法があります。以下では、操作手順を簡単に説明します。

### HTMLタグ

あなたのウェブサイトのバックエンドでソースコードを制御できる場合、またはWordPressの[Header Footer Code Manager](https://tw.wordpress.org/plugins/header-footer-code-manager/)のように、headにコードを追加できる場合は、この方法を推奨します。

ホームページの<head>に以下の画像の赤枠内のコードを追加するだけで、認証が完了します。

### HTMLファイル

もう一つは、robots.txtやsitemapと同様に、赤枠内のファイルをダウンロードし、ウェブサイトのルートディレクトリにアップロードするだけで認証できます。

関連記事：

[robots.txtの作成ガイド、特定のリンクのクロールを禁止する](https://jikensitu.com/ja/seo-knowledge-ja/robotstxt-introduction-ja/)

[Sitemapとは何ですか？無料のオープンソースSitemapジェネレータでサイトマップを作成します！](https://jikensitu.com/ja/seo-knowledge-ja/how_to_generate_sitemap-ja/)

### Googleコード管理ツール

Googleコード管理ツールとは、Google Tag Managerのことで、ウェブサイトにGTMがインストールされていて、GTMとGoogle Search Consoleのアカウントが同じであれば、直接認証を行うことができます。

まだGoogle Tag Managerをインストールしていない読者は、[【Google Tag Manager基礎教育】追跡コードを見つける、GTMのインストールに悩むことはありません](https://jikensitu.com/ja/seo-knowledge-ja/install-gtm-ja/)を参照してインストールしてください。

この記事を読んで、Google Search Consoleの認証方法についてより深く理解できたことでしょう。もしこの記事が気に入ったら、または今後SEOに関する最新情報を知りたい場合は、私のウェブサイトをフォローしてください。私はあなたに様々な知識を共有するために努力します。
