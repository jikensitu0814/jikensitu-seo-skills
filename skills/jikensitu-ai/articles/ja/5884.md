# AIクローラーのrobots.txt設定ガイド

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/ai-crawler-robots-txt-ja/) · 2026-12-07 UTC · [主題參考](../../references/ai-search.md)

GPTBot、ClaudeBot、Google-Extendedといった名前がサーバーログでよく見られるようになり、サイト運営者には共通の疑問が生じています。ブロックすべきか。ブロックするとChatGPT検索やGoogle検索での露出まで失うのか。robots.txtでどこまで制御できるのか。ネット上の「すべてブロック」の設定をそのまま貼り付け、数週間後に通常の検索クローラーまで影響を受けていたと気づく例もあります。

以下では、robots.txtで制御できる範囲、コンテンツの価値に応じた方針の選び方、ルールを書いた後の検証を順に説明し、設定時に混同しやすい疑問にも答えます。

## まずAIクローラーをrobots.txtで制御できる範囲を知る

robots.txtはドメインのルートに置くプレーンテキストファイルで、URLは`https://你的網域/robots.txt` です。`User-agent`（クローラー名）、`Disallow`（クロールを避けてほしいパス）、`Allow`（クロールを許可するパス）などで、サイトのどこを取得できるか伝えます。この規則は2022年にインターネット標準のRFC 9309になりました。ただし各サービスのクローラーが従うか、どの名前を使うかは、現時点の各社公式文書で確認する必要があります。

robots.txtは「公開されたクロール上の希望」であり、従うクローラーにだけ効きます。ログインを求めたり、技術的にサーバーへのリクエストを止めたりはできません。設定前にこの範囲を理解すれば、効果を過大評価せず、設定ミスの影響も軽視せずに済みます。

出典：[RFC 9309 Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)、[Google Search Central：robots.txtの概要](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

### 学習用と検索用のクローラーを区別する

同じAI企業が、異なる目的のクローラーを複数運用することがあります。モデルの学習用に情報を集めるもの、AI検索の索引を作るもの、会話中に利用者が特定のページの読み取りを求めたときだけアクセスするものです。ひとまとめにブロックすると、残したかった露出の経路も止める可能性があります。

設定前に、次の2つを考えましょう。

1. **コンテンツをモデルの学習に使わせたいか。** 学習用クローラーをブロックするか決めます。
2. **AI検索やAIの回答で見つかり、引用されたいか。** 検索用や利用者が起動するクローラーを許可するか決めます。

主なサービスが公式文書で公開するクローラー名と用途は次のとおりです（2026年9月時点）。

| 事業者 | User-agent | 主な用途 | ブロックした場合の影響 |
| --- | --- | --- | --- |
| OpenAI | `GPTBot` | モデル学習に使う可能性のあるコンテンツを収集 | 学習データに含まれる可能性が下がる |
| OpenAI | `OAI-SearchBot` | ChatGPT検索結果への表示とリンクに使う | ChatGPT検索で表示される機会が減る可能性 |
| OpenAI | `ChatGPT-User` | ChatGPT利用者が指定したページを読み取る | OpenAIの説明は変更されており、robots.txtが適用されるとは限らない |
| Anthropic | `ClaudeBot` | 学習に使う可能性のある公開コンテンツを集める | 将来のコンテンツが学習データから除外される |
| Anthropic | `Claude-SearchBot` | Claude検索結果の品質と関連性を高める | Claudeの検索回答で見つかりにくくなる可能性 |
| Anthropic | `Claude-User` | 利用者の質問時にClaudeがページを読む | Claudeが利用者の依頼でページを読めなくなる |
| Google | `Google-Extended` | Geminiの学習とgroundingへの利用を制御 | Googleによると、通常のGoogle検索の登録と順位には影響しない |

注意したいのは、`Google-Extended`には独立したHTTPのUser-agent文字列がなく、robots.txt上の制御トークンであることです。実際の取得は既存のGoogleクローラーが行うため、サーバーログでこの名前は見つかりません。一方、`Googlebot`はGoogle検索の主要なクローラーで、ブロックすると通常の検索でのインデックス登録に直接影響します。両者を混同しないでください。

関連記事｜[robots.txtの基本設定](https://jikensitu.com/ja/seo-knowledge-ja/robotstxt-introduction-ja/)

クローラーの名前と用途は事業者の方針で変わります。OpenAIも以前、`ChatGPT-User`がrobots.txtに従うとする説明を変更しました。この表は設定の出発点とし、ルールを変えるたびに各サービスの公式文書を再確認しましょう。

出典：[OpenAIクローラーの概要](https://developers.openai.com/api/docs/bots)、[Anthropicクローラーの説明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)、[Googleの一般的なクローラー](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)

### robots.txtを機密情報の保護に使わない

robots.txtは誰でも開けます。規則に従わないプログラムは無視できます。`Disallow: /internal-reports/`と書けば、そのパスが存在すると公開するのと同じです。

実務では、2種類の目的を分けて扱います。

| 目的 | 内容の例 | 適した方法 |
| --- | --- | --- |
| クロールしてほしくない | サイト内検索結果、絞り込みパラメータのページ、テスト用ページ | robots.txtのルール |
| アクセスを制限する必要がある | 会員情報、顧客レポート、有料コンテンツ、管理画面 | ログイン認証、アカウント権限、IP制限、サーバー側のアクセス制御 |

後者には、権限のないリクエストへ401または403を返すようバックエンドで制限します。機密パスをrobots.txtに列挙する必要もありません。権限で保護されたページはもともと取得できず、列挙すれば手がかりを増やします。規則に従わないクローラーの大量アクセスには、WAFやCDNのボット管理機能でUser-agentや確認したIPを基にブロックできます。これはサーバー側の制御で、robots.txtより強く働きます。

出典：[Google Search Central：robots.txtの概要](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## コンテンツの価値に応じてAIクローラーへの方針を選ぶ

ルールを書く前に、4つの条件でサイトの位置づけを考えます。

| 判断条件 | 公開に向く場合 | 制限に向く場合 |
| --- | --- | --- |
| コンテンツの公開度 | ブログ、商品紹介、サービス説明 | 会員向け領域、限定公開資料 |
| 有料・機密性 | 無料で公開し、流入を得る目的 | 有料レポート、独自研究、ライセンス対象の内容 |
| サーバー負荷 | アクセスが安定し、資源に余裕がある | クローラーのリクエストでサイトが明らかに遅くなる |
| AI検索での露出の必要性 | ChatGPT、Claude、Geminiの回答で引用されたい | AIからの流入が不要、または権利許諾上の懸念がある |

B2Bサービスサイトなら、専門性を伝えて問い合わせを得るための公開情報が多く、検索での露出を維持する選択が考えられます。ニュースメディアや有料の研究機関ではコンテンツ自体が商品であり、学習用途を制限することが比較的多いでしょう。すべてのサイトに合う設定はありません。また検索用クローラーを許可しても、発見可能になるだけで、AIサービスが実際に引用するかは内容の品質、関連性、各社の仕組みによります。

### 方針1 公開コンテンツを検索から見つけられるようにする

主な対象：公開コンテンツが中心の企業サイト、ブログ、ECサイト。公開ページは引き続き許可し、管理画面、カート、サイト内検索など、処理の必要がないパスだけを制限します。

“`txt

## 一般的な検索エンジンでは公開内容を維持し、非公開パスを制限する

User-agent: Googlebot
Disallow: /wp-admin/
Disallow: /cart/
Disallow: /search/
Allow: /wp-admin/admin-ajax.php

## AI検索用クローラーも非公開パスだけを制限する

User-agent: OAI-SearchBot
Disallow: /cart/
Disallow: /search/

User-agent: Claude-SearchBot
Disallow: /cart/
Disallow: /search/

Sitemap: https://www.example.com/sitemap.xml

“`

要点は「クローラーごとに書き、パスを明示する」ことです。機能上のパスだけを制限し、記事、商品、サービスのページは取得できるようにします。例のクローラー名は説明用です。本番公開前にOpenAI、Anthropic、Googleなどの公式文書と照らして綴り、現在の利用状況、対応する命令（例：Anthropicは`Crawl-delay`に対応し、Googleは対応しない）を確認してください。

出典：[Google Search Central：robots.txtを作成する](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt)、[Search Engine Journal：Anthropicのクローラーの分類](https://www.searchenginejournal.com/anthropics-claude-bots-make-robots-txt-decisions-more-granular/568253/)

### 方針2 学習用途を制限し、検索用途を残す

主な対象：独自コンテンツのモデル学習への利用は気になるが、AI検索回答では見つけてもらいたいサイト。専門家による助言、独自のレビュー、研究記事などです。学習用クローラーだけをブロックし、検索用は許可します。`User-agent: *`ですべてを一斉に止めないでください。

“`txt

## 学習用クローラーはサイト全体の取得を禁止する

User-agent: [学習用クローラー名-A]
Disallow: /

User-agent: [学習用クローラー名-B]
Disallow: /

## 検索用クローラーには公開内容を許可し、非公開パスだけを制限する

User-agent: [検索用クローラー名-A]
User-agent: [検索用クローラー名-B]
Allow: /
Disallow: /cart/
Disallow: /search/

Sitemap: https://www.example.com/sitemap.xml

“`

2026年9月時点の公式文書では、学習用の名前に`GPTBot`、`ClaudeBot`、`Google-Extended`を、検索用には`OAI-SearchBot`、`Claude-SearchBot`を置けます。事業者はクローラーを追加・変更するので、この一覧は定期的に更新し、一度の設定で終わりにしないでください。

例の3つの要素には、次の役割があります。

- **ルールのグループ**：1行以上の`User-agent`とその下の命令が一組になります。クローラーは自分の名前に最も合うグループを探し、その規則だけを適用します。別の`User-agent:`グループの制限が、専用グループのあるクローラーへ自動的に重なるわけではないので、専用グループには必要な規則をすべて書きます。
- **Disallow**：取得してほしくないパスを列挙します。`Disallow: /`はサイト全体を表します。
- **Allow**：広い禁止範囲の中で特定のパスを開放します。RFC 9309では、規則が衝突した場合はパスに最も長く、正確に一致するものが優先されます。同じ長さならAllowが優先されます。

出典：[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)、[Google Search Central：robots.txtの解釈](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)、[OpenAIクローラーの概要](https://developers.openai.com/api/docs/bots)

### 方針3 全面ブロックの前に影響を確かめる

サイト全体をブロックするのは、コンテンツがすべて有料ライセンス対象である、サイトが内部テスト中である、運営者がどのAIサービスとも関わりたくないなど、限られた場合です。公開前に次を確認しましょう。

- **通常の検索エンジンまで誤って止めていないか。** `User-agent: *`と`Disallow: /`を組み合わせるとGooglebotやBingbotも止まり、自然検索の流入が大きく減る可能性がある。
- **公開コンテンツが見つかる経路へ影響しないか。** AI検索用クローラーをブロックすると、ChatGPTやClaudeの回答でブランドに言及・リンクされる機会が減る可能性がある。
- **本当は権限制御が必要ではないか。** 内容の流出を防ぎたいなら、従わないプログラムを止められないrobots.txtより、ログインと権限が適切。
- **サーバー負荷は別の方法で解決できないか。** クローラーのアクセスが多すぎるなら、対応する事業者の`Crawl-delay`、CDNキャッシュ、レート制限を先に検討できる。

全面ブロックの影響は数週間後に流入レポートに出ることが多く、元に戻しても再クロールを待つ必要があります。初期設定としてではなく、コンテンツの権利方針の中で判断しましょう。

## ルールを書いた後は3ステップで誤ったブロックを確認する

公開後は次の順で調べます。

1. **ファイルを読めるか確認する**
   - 行動：ブラウザーで`https://你的網域/robots.txt` を開く。
   - 条件：ドメインのルートにあり、応答コードは200、UTF-8のプレーンテキストである。`blog.example.com`などのサブドメインにはそれぞれファイルを置く。
   - 確認：新しいルールが表示され、古いキャッシュや404・5xxのエラーページではない。Googleによると、robots.txtが5xxを返すと、サイト全体のクロールが一時停止する可能性がある。

1. **User-agentとパスを一つずつ照らす**
   - 行動：グループのクローラー名を公式文書で確認し、綴り、大文字・小文字、パス先頭のスラッシュ、ワイルドカード`*`、末尾記号`$`を調べる。
   - 条件：保護したい重要URLと公開したい重要URLの一覧を持つ。
   - 確認：各URLに、どのグループのどのルールが適用されるか、その結果は意図どおりか説明できる。

1. **ツールとログで結果を観察する**
   - 行動：Google Search Consoleのrobots.txtレポートでGoogleが取得した版とエラーを確認し、URL検査ツールで重要ページを試す。サーバーログやCDNレポートでもAIクローラーのUser-agentを抽出する。
   - 条件：確認済みのGSCプロパティとアクセスログを利用できる。
   - 確認：GSCに解析エラーがなく、ブロック対象のリクエストが減るかrobots.txtの取得だけになり、許可したクローラーがページを取得できる。

出典：[Google Search Central：robots.txtレポート](https://support.google.com/webmasters/answer/6062598)、[Googleによるrobots.txtの解釈](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)

### 公開URLと必要な資源がブロックされていないか調べる

規則から推測するだけでなく、実際のURLを試しましょう。少なくとも次を一覧にします。

- 流入上位の5～10本の記事
- 主な商品、サービス、カテゴリーページ
- ホームページと問い合わせページ
- ページの表示に必要なCSS、JavaScript、画像

CSSとJavaScriptは特に見落としやすいものです。`Disallow: /assets/`や`Disallow: /wp-includes/`でGoogleがページを正しくレンダリングできなくなり、レイアウトやモバイルでの使いやすさの評価に影響する可能性があります。GSCのURL検査で「公開URLをテスト」を行い、レンダリングされた画面と「ページのリソース」にrobots.txtでブロックされた項目がないか見ます。

テストサイトからコピーした規則なら、`User-agent: *`と`Disallow: /`が残っていないかファイル全体を検索してください。サイト移転や改修の公開後に自然検索の流入が急落する原因の一つです。GSCの「ページのインデックス登録」レポートで、「robots.txtによりブロック」のURL数が公開日前後に急増したか確認できます。

出典：[Google Search Central：URL検査ツール](https://support.google.com/webmasters/answer/9012289)

### サイトマップとクロールの管理を一緒に確認する

robots.txtにサイトマップを記載すると、重要だと考えるURLをクローラーが見つけやすくなります。ただしこれは手がかりであり、取得の有無や頻度はサイトの品質、更新頻度、サーバーの応答にも左右されます。

確認点は次のとおりです。

- **完全なURLを使う**：プロトコルとドメインを含めて`Sitemap: https://www.example.com/sitemap.xml` と書き、相対パスだけにしない。
- **URLと規則を一致させる**：サイトマップ内のURLをDisallowの範囲に入れない。見に来てほしいと示しながら拒否することになる。
- **複数のサイトマップは別の行に書ける**：大規模サイトでインデックスファイルを使うなら、そのURLを示すだけでよい。

サイトが大きいほど、重要なページにクロールの資源を残す必要があります。ECの色、サイズ、価格順などの絞り込み、サイト内検索結果、追跡パラメータ付きの重複URLは、価値の低いURLを数万件作るかもしれません。`Disallow: /*?sort=`や`Disallow: /search`などで除外を検討できます。数百ページ程度の中小規模サイトでは過度に対処せず、まずサイトマップと内部リンクを整えるのがよいでしょう。

出典：[Google Search Central：サイトマップを作成・送信する](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)、[Google：大規模サイトのクロールバジェット管理](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget)

## よくある質問

### AIクローラーをrobots.txtで止めれば、コンテンツ利用を完全に防げる？

完全には防げません。robots.txtは規則に従うクローラーへ向けた公開の指示であり、従わないプログラムを強制的には止められません。第三者の転載や利用者による貼り付けを通じて、コンテンツが利用されることもあります。事業者の約束にも範囲があり、AnthropicはClaudeBotをブロックすればサイトの「将来」のコンテンツを学習データから除外すると説明しています。アクセス制限が必要なら、ログイン認証、アカウント権限、サーバー側の保護を使ってください。

出典：[Anthropicクローラーの説明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)

### User-agentのアスタリスクはどのクローラーに影響する？

`User-agent: *`は専用グループがないすべてのクローラーに適用される共通規則で、AIだけでなくGooglebotやBingbotなども対象になり得ます。アスタリスクのグループに`Disallow: /`と書けば、個別指定のないすべてのクローラーにサイト全体を取得しないよう求めることになります。細かく制御するなら、公式文書で確認したUser-agentごとに規則を書き、共通グループには管理画面やサイト内検索など全員に適用する制限だけを残しましょう。公開前に重要ページを実際に試してください。

### robots.txtとnoindexはどう使い分ける？

目的が違います。robots.txtは「クロールできるか」を制御し、noindexは検索エンジンに「このページを索引に入れないでほしい」と伝えます。robots.txtでブロックしたページでも、外部サイトからリンクされていれば、URLだけが検索結果に表示される場合があります。クロールのブロックは登録の防止と同じではありません。

検索結果に出したくないなら、クローラーがページを読めるようにしたうえで、HTMLに`<meta name="robots" content="noindex">`を入れます。PDFや画像などHTML以外のファイルには、HTTP応答ヘッダーの`X-Robots-Tag: noindex`を使います。同じページをrobots.txtで止めながらnoindexを加えてはいけません。クローラーがページを読めず、noindexを見られないためです。索引から削除されたことを確認してから、必要ならクロールの制限を検討します。

出典：[Google Search Central：noindexでインデックス登録を防ぐ](https://developers.google.com/search/docs/crawling-indexing/block-indexing)、[Google Search Central：robots.txtの概要](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

サイトのSEO、AI Search、データ計測の現状をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [RFC 9309：Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)：robots.txtの標準仕様と規則の意味を確認する資料。
- [OpenAI：Overview of OpenAI Crawlers](https://developers.openai.com/api/docs/bots)：GPTBot、OAI-SearchBot、ChatGPT-Userの用途とrobots.txtの適用範囲を確認する資料。
- [Anthropic：サイト所有者がクローラーを制御する方法](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)：ClaudeBot、Claude-SearchBot、Claude-User、Crawl-delayへの対応を確認する資料。
- [Google：Google's common crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)：Google-Extendedの制御範囲、HTTP User-agent、Google検索のインデックス登録との関係を確認する資料。
- [Google：Create and Submit a robots.txt File](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt)：robots.txtの公開後のテストとSearch Consoleでの確認方法を確認する資料。
