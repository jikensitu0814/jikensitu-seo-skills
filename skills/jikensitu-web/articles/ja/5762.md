# Yoast SEO入門、WordPressのインストールから設定・緑ランプでの改善までの5ステップ

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/yoast-seo-tutorial-ja/) · 2026-12-07 UTC · [主題參考](../../references/web.md)

WordPressを使い始めたばかりのサイト運営者は、Yoast SEOをインストールすればSEO対策が終わると思いがちです。しかし管理画面では、サイト全体の設定、記事ごとの設定、検索エンジンへの登録に関する設定が混ざり、どこから手を付けるか迷いやすいものです。プラグインはサイトの情報を整え、コンテンツを確認する助けになりますが、順位を自動で獲得してくれるわけではありません。この記事では操作する順に、インストール前の確認、初回設定、記事ごとの検索結果での表示、Sitemap、パンくずリスト、最後の検証までを説明し、維持できる基礎をつくります。

## Yoast SEOとは？WordPressのSEOの基礎でできること

Yoast SEOは、検索結果での表示、XML Sitemap、Schemaデータ、記事ごとのコンテンツ分析を管理できるWordPress用のSEOプラグインです。サイトの確認・設定ツールと考えられます。サイトの説明を一貫させ、よくある不足を知らせてくれますが、コンテンツが検索意図に応えているか、サイトを正常にクロールできるか、競争がどの程度かは別に判断する必要があります。

無料版で利用できる機能は版によって変わりますが、現行のYoast設定ガイドにはSEO analysis、readability analysis、Schema Framework、XML sitemaps、Open Graph、X card dataが挙げられています。記事のサイドバーではフォーカスキーフレーズと検索結果での表示も設定できます。実際の機能はインストール済みの版で確認してください。[Yoast SEO configuration guide](https://yoast.com/help/configuration-guide-for-yoast-seo/)で現在の設定場所を調べられます。

期待値を適切に持ちましょう。Yoastの緑ランプは、分析ルール上でいくつかの一般的な問題が見つからないことを示すだけで、Googleの順位を保証しません。SEOの土台となるツールとして使い、キーワード調査、コンテンツの質、クロール可能性、内部リンクの計画を組み合わせるのが実務的です。

## Yoast SEOのインストール前に確認すること、飛ばしたくない3項目

インストールはすぐ終わりますが、既存の設定を先に確認すると、後からの作業を減らせます。ボタンを押す前に次の三点を見ましょう。

| 確認項目 | なぜ重要か | 推奨する対応 |
| --- | --- | --- |
| 管理画面で管理者権限があるか | サイト全体の設定、プラグインの有効化・停止、一部の高度なインデックス制御には十分な権限が必要 | 管理者アカウントでログインし、「プラグイン」とYoast SEOのサイト全体の設定が見えるか確認する |
| 別のSEOプラグインが有効か | 複数が同じ種類のSEO情報を出力すると、設定の衝突と維持の負担が増える | サイトと既存データをバックアップし、移行を計画してから旧プラグインを停止する。二つの全体設定を長期に併用しない |
| カテゴリー、タグ、著者、添付ファイルのページのインデックス方針 | サイトによって適切な登録方針は異なる | 検索からの価値があるページの種類を洗い出し、YoastのContent types、Categories & tags、Archivesで調整する |

YoastにはほかのSEOプラグインからデータを取り込む機能があります。All in One SEOやRank Mathなどから移るなら、完全なバックアップを取り、インポート後に複数の記事のSEO title、meta description、フォーカスキーフレーズを抜き取って確認します。データが正しいと確かめてから旧プラグインを停止しましょう。Yoastの[インポート・エクスポートの説明](https://yoast.com/help/yoast-seo-tools-import-and-export/)と移行文書も、データの検証を手順に含めるよう勧めています。

サイト名、別名、個人か組織か、Logo、公開中のSNSアカウントも用意できます。Yoastが作るサイトの表記と構造化データに関わる情報で、後から何度も変更すると確認の手間が増えます。

## Yoast SEOの5ステップ、インストールから記事の緑ランプまで

手順は、インストールと有効化、初回設定、記事ごとの検索結果での表示、サイトの技術的な基礎、コンテンツ分析と検証の5段階です。Yoastの版によってメニュー名が少し変わるため、名前が違う場合は、古い画面写真だけを頼らず、WordPress管理画面の「Yoast SEO」→「Settings」または「General」からFirst-time configurationや関連設定を探してください。

まず二つの設定の階層を区別すると操作しやすくなります。

- **サイト全体の設定**：サイト情報、コンテンツの種類、XML Sitemap、Schema、インデックス方針、SNS情報に影響します。通常は一度設定し、定期的に確認します。
- **記事ごとの設定**：各記事やページでフォーカスキーフレーズ、SEOタイトル、slug、Meta Description、SNSでの表示、必要なインデックス制御を行います。

分けて考えれば、記事のタイトル設定をサイト全体のTitleテンプレートと取り違えず、変更すべき場所も見つけやすくなります。

### Step 1、WordPressの管理画面でYoast SEOを探して有効にする

WordPressにログインし、「プラグイン」の新規追加画面でYoast SEOを検索します。プラグイン名と公開元を確認してからインストールし、有効にします。左側にYoast SEOのメニューが現れます。ほかのSEOプラグインを使っているなら、移行計画に沿ってバックアップとデータの取り込みを済ませてから旧プラグインを停止し、二つのプラグインが同じサイト全体の出力を同時に管理する状態を避けましょう。

有効化後、プラグインの衝突が管理画面に出ていないか、サイトの表示が正常か、管理者がYoast SEOの設定を開けるかを確認します。こうした基本の確認を終えてから設定ウィザードに進むほうが、インストール中にサイト全体のインデックス方針も変更するより安全です。

### Step 2、初回設定でサイト名、サイトの代表対象、インデックス方針を確認する

Yoast SEOのFirst-time configurationで、表示される手順に沿って初期データの最適化、サイト情報、個人・組織の区分、SNS情報を設定します。現行のYoast文書によると、初回設定ではindexablesデータを作り、site representationとSNSのプロフィールも設定できます。完了後も設定画面から変更可能です。[Yoastの初回設定とSite representationの説明](https://yoast.com/help/configuration-guide-for-yoast-seo/)を操作の参考にしてください。

特に次の項目を確認します。

1. **サイト名と別名**：ブランドが公開している情報と一致する名前を使います。
2. **代表対象**：組織か個人かを選び、適切なLogoや画像を指定します。
3. **コンテンツの種類とカテゴリーページ**：検索結果に出すかは内容の価値で決め、ページ数を減らすためだけに一律でnoindexにしないでください。
4. **サイトの接続と管理ツールの認証**：YoastのSite connectionsで確認用の情報を置けます。Search Consoleの実際のデータはGoogle Search Consoleで確認します。
5. **データ最適化の完了**：コンテンツの多いサイトでは、データ最適化が終わってから記事の分析結果に沿って一括調整するほうが適しています。

### Step 3、SEO Title、Slug、Meta Descriptionを設定し、検索結果で伝わる表示にする

記事やページの編集画面でYoast SEO sidebarまたはmeta boxを開き、検索結果での表示を確認します。エディターと版によって場所は違っても、重要なのは、表示する情報がページの内容を正しく表し、読者が検索した問いに明確に応えることです。

- **SEOタイトル**：テーマと読者への価値を明確にし、必要ならブランド名を残します。固定の文字数に合わせるのではなく、Yoastのプレビュー、主な端末、実際のSERPでの切れ方を見て、読みやすさを確かめます。
- **Slug**：短く安定させ、ページのテーマが分かるものにします。すでにインデックスに登録されたURLを見た目のためだけに変えず、変更するなら適切なリダイレクトを計画します。
- **Meta Description**：内容で解決できる問いと特徴を1～2文で説明します。キーワードを詰め込まず、記事が果たせない結果を約束しないでください。

Yoastの記事サイドバーではフォーカスキーフレーズを使ってSEO analysisを行い、検索結果とSNSでの表示をプレビューできます。[Yoast SEO sidebarの文書](https://yoast.com/help/optimize-your-content-with-yoast-seo-sidebar/)も、分析は確認の補助であり、コンテンツの質や検索意図についての判断の代わりにすべきではないと注意しています。設定後はデスクトップとスマートフォンの表示を見て、タイトル、説明、本文で約束が食い違わないようにしましょう。

### Step 4、XML Sitemap、パンくずリスト、Schemaで技術的な基礎を整える

これら三つは検索エンジンがサイトを理解する助けになりますが、役割も設定場所も異なります。

- **XML Sitemap**：Yoastはsitemap indexを作れます。一般的なURLは`あなたのドメイン/sitemap_index.xml`です。正常に開くことを確かめ、Google Search ConsoleのSitemapsレポートに提出します。内容の追加、削除、変更に合わせてYoastがindexを更新します。[Yoastのsitemap提出ガイド](https://yoast.com/help/submit-sitemap-search-engines/)で手順を確認できます。
- **Breadcrumbs（パンくずリスト）**：まずテーマがYoast breadcrumbsに対応するか確認します。非対応なら、テーマ開発者がPHPコードを加える必要がある場合があります。Yoastのblockやshortcodeを使う方法もあります。設定を有効にしただけでサイトに表示されるとは限りません。[Yoast Breadcrumbsの設定説明](https://yoast.com/help/yoast-seo-settings-breadcrumbs/)に現在の場所とテーマ統合の条件があります。
- **Schema構造化データ**：Yoastはコンテンツの種類に応じて標準でSchema graphを作り、ページと記事では既定の種類が違います。実際の内容に合う種類を選び、別のプラグインが競合するSchemaを出さないようにします。必要なら[Google Rich Results Test](https://search.google.com/test/rich-results)で、Googleが対応するrich resultの項目とエラーを検証できます。

技術設定の目的は、マークアップを増やすことではなく、インデックス可能なページ、サイト構造、コンテンツの種類を整合させることです。Sitemapを読み込めても、インデックス登録や順位は保証されません。検索エンジンにURLや更新を発見・理解してもらう補助的な情報です。

### Step 5、Yoast SEO Analysisで記事を確認し、緑ランプだけを追わない

記事の編集画面に戻り、Yoast SEO欄でこの記事のフォーカスキーフレーズを設定します。YoastのSEO analysisとreadability analysisでは、タイトルと説明が明確か、冒頭が自然にテーマへ入るか、画像に適切なALT文字があるか、内部・外部リンクが読む人に役立つか、段落を読み取りやすいかを優先して確認しましょう。

緑ランプはチェックリストで、順位の保証ではありません。すべてを緑にするためにキーワードを繰り返し入れ、無関係なリンクを加え、中国語として自然な文章まで犠牲にしては、読者の需要から離れます。ページが問いに明確に答え、情報が信頼でき、構成も読みやすいなら、一部の提案がオレンジのままでも無理に直す必要はありません。

## Yoast SEOの設定後に確認すること、よくある間違いとFAQ

五つのステップを終えたら、次の順で検証します。

1. 代表的な記事の公開ページで、`<title>`とmeta descriptionが管理画面の設定と本文のテーマに合うか確認します。
2. `sitemap_index.xml`を開き、sitemap indexを読み取れ、登録すべきコンテンツの種類に予期せぬ欠落がないか調べます。
3. Google Search ConsoleのURL検査とSitemapsレポートで、Googleから見たインデックスの状態と送信結果を確認します。Yoastの管理画面のランプだけで判断しません。
4. 記事を数本抜き取ってYoast sidebarを確認し、フォーカスキーフレーズや検索結果での表示設定に漏れがないか調べます。
5. Content types、Categories & tags、Archivesに戻り、カテゴリー、タグ、著者、添付ファイルのページの登録方針がサイトの計画に合うか確認します。

sitemapに異常がある、公開ページの出力と管理画面が違う、検索結果がなかなか変わらない場合は、キャッシュ、ほかのSEOプラグイン、テーマの出力、robots、Search Consoleの実際の報告を優先して確認しましょう。「設定が出力されたか」「Googleがクロールできるか」「内容が検索意図に合うか」に分けると、分析スコアを繰り返し調整するより原因を見つけやすくなります。

### Yoast SEOは必ずPremiumにする必要がある？

サイトを作ったばかりなら、すぐにアップグレードする必要は通常ありません。まず無料版でサイト情報、記事の検索結果での表示、Sitemap、コンテンツの確認を整えれば、基本的な手順をつくれます。related keyphrases、内部リンクの提案、Redirect Managerなど、Premiumの機能が実際に必要になってから検討してください。利用できる機能はその時点のプランと公式ページで確認します。[Yoastのsidebar文書](https://yoast.com/help/optimize-your-content-with-yoast-seo-sidebar/)にはPremium専用のrelated keyphraseと内部リンクの提案、[Redirect Managerの文書](https://yoast.com/help/the-redirect-manager-in-yoast-seo-premium/)にはリダイレクト管理機能が示されています。

アップグレードは緑ランプの数ではなく、チームがその作業の仕組みを本当に必要とするかで決めます。基本的なSitemap、コンテンツ戦略、インデックスの確認もできていなければ、まず無料版の手順を確立するほうが役立ちます。

### Yoast SEOをほかのSEOプラグインと併用できる？

主要なSEOプラグインを二つ長期に同時使用することは勧めません。両方がtitle、meta description、XML Sitemap、Schemaを管理すると、どちらが出力したか追いにくくなります。切り替えるなら、バックアップを取り、YoastのImport and Exportツールで移せるデータを取り込み、記事と公開ページのソースを抜き取って確認してから旧プラグインを停止します。移行中は特にcanonical、meta robots、Sitemap、Schemaを見て、設定の引き継ぎによる表示上の問題を避けましょう。

### 緑ランプなのに順位がつかないのはなぜ？

Yoastの分析で扱うのは、ページ単位のシグナルの一部だけです。順位には、検索意図、内容の十分さ、サイトの技術的な品質、内部リンク、競合ページ、Googleのページ理解も影響します。基礎設定後も期待した成果がないなら、Search Consoleで表示回数、クリック、インデックス状態を見て、SERPとの比較から、テーマ、クリックを促す説明、技術的なクロール可能性のどこを先に改善するか判断しましょう。

Yoast SEOの基礎設定を終えたものの、コンテンツ、技術、データのどこから進めるか迷う場合は、[己見室 JiKenSitu](https://jikensitu.com/)にサイトの棚卸しを相談できます。ページの改善を、サイト全体のコンテンツ戦略、技術SEO、AI Searchでの引用可能性の計画につなげます。

## 引用・参考リンク

- [Yoast SEO Configuration guide](https://yoast.com/help/configuration-guide-for-yoast-seo/)：初回設定、サイト情報、コンテンツの種類、Schema、XML Sitemapの現在の設定場所を確認する資料。
- [Yoast SEO Sidebar guide](https://yoast.com/help/optimize-your-content-with-yoast-seo-sidebar/)：フォーカスキーフレーズ、分析、検索結果での表示、Schema、Premium機能の範囲を確認する資料。
- [Yoast XML Sitemap submission guide](https://yoast.com/help/submit-sitemap-search-engines/)：sitemap indexとGoogle Search Consoleへの送信手順を確認する資料。
- [Yoast Breadcrumbs settings](https://yoast.com/help/yoast-seo-settings-breadcrumbs/)：パンくずリストにテーマの対応や別の統合が必要になる条件を確認する資料。
- [Google Rich Results Test](https://search.google.com/test/rich-results)：Googleが対応する構造化データの結果とエラーを調べるツール。
