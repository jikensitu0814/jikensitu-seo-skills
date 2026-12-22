# Open Graphとは？OGタグからSNSシェアプレビューまで徹底解説

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/open-graph-meta-ja/) · 2026-12-07 UTC · [主題參考](../../references/frontend.md)

同じURLをFacebook、LINE、Threads、LinkedIn、Xで共有したとき、きれいなサムネイル、的確なタイトル、説明が表示されることもあれば、無関係な画像だけが取得されたり、タイトルがページ内容と一致しなかったりすることもあります。この差は、単に特定のプラットフォームが「壊れている」ためではなく、ページが完全なOpen Graph情報を提供していない、またはプラットフォームがCMS管理画面で見ているものとは異なる版を読み取っていることが原因です。

この記事では、opengraphの用途、必須タグ、OG画像の仕様、設定方法、よくあるデバッグ手順を整理します。コンテンツ、マーケティング、サイト運用のチームが、キャンペーンページ、記事ページ、商品ページを計画するときに、SNSシェアプレビューの土台を先に整えられるようにします。

## opengraphとは？SNSシェアカードを支えるOGタグを理解しよう

Open Graph Protocol（一般にOGPまたはOGと略されます）は、ウェブページがSNS、メッセージアプリ、その他の外部サービスで共有されたときの表示方法を記述するため、HTMLの`<head>`内に置くmetaタグのセットです。[Open Graph Protocol公式仕様](https://ogp.me/)によると、各ページの中核となる必須プロパティは`og:title`、`og:type`、`og:image`、`og:url`です。`og:description`はOGP公式が挙げる4つの必須項目ではありませんが、実務ではSNSプレビューの品質を左右する重要な項目です。

OGタグは「リンクごとに用意するSNS用の名刺」と考えると分かりやすいでしょう。URLを貼り付けると、プラットフォームのクローラーがページHTMLとmetadataを読み取り、シェアカードを生成します。OGタグがない場合も、プラットフォームは`<title>`、ページ本文、画像、その他のmetadataからプレビュー内容を推測することがありますが、ブランドのトーン、マーケティングの主題、見せたいビジュアルと一致するとは限りません。

実務では、完全なopengraph設定には少なくとも5つの代表的な項目が含まれます。`og:title`（タイトル）、`og:type`（コンテンツ種別）、`og:description`（説明）、`og:image`（サムネイル）、`og:url`（正式URL）です。SEOとコンテンツのチームにとって、OGはGoogleの順位を直接保証するための設定ではありません。より直接的に影響するのは、「URLが共有された後、明確で魅力的で、ブランドと一貫したクリックの入口を作れるか」です。

補足すると、Googleの自然検索におけるタイトルは`<title>`と完全に同じではなく、OGが参照されないわけでもありません。Google Search Centralは、検索結果のtitle linkが`<title>`、ページの主見出し、H1、`og:title`など複数の情報源を参考にする可能性を説明しています。しかし、これはOG自体が順位を直接操作できる主要項目という意味ではありません。設計時にはSEO title、meta description、ページ内容、OGプレビューを分けて管理し、そのうえで相互に整合させましょう。

## Open Graphを設定しないとどうなる？よくある3つのシェア失敗例

OGタグがないと、プラットフォームはシェアプレビューを自動で推測するため、読者にとって分かりやすい問題がいくつか起こりがちです。

- **マーケティングで見せたいタイトルにならない**：プラットフォームは`<title>`、H1、その他の目立つテキストを取得することがあります。SEOタイトルにキーワードを詰め込みすぎた、ブランド名の接尾辞が長すぎる、SNS投稿の文面と一致しないといった場合、シェアカードには冗長で不自然、または要点がぼやけたタイトルが表示される可能性があります。
- **プラットフォームが誤った画像を取得する**：`og:image`を指定していない場合、プラットフォームはロゴ、広告枠の画像、記事内画像、読み込み順の早い画像など、ページ上の別の画像を取得することがあります。画像が小さすぎる、比率が適切でない、公開アクセスできない場合も、プレビュー画像が消えたり切り抜きに失敗したりします。
- **説明が空白・短すぎる・途中で切れる**：`og:description`を設定していない場合、空白のままにするプラットフォームもあれば、meta descriptionやページ本文を取得するプラットフォームもあります。自動抽出された文が完全であるとは限らず、クリックする理由を示せるとも限りません。

これらの問題は、SNSでのクリック率、ブランドの専門性に対する印象、共有後のコンテンツの識別しやすさという3点に影響します。広告出稿、コンテンツマーケティング、ブランドの一貫性を重視するサイトでは、OG設定の誤りは流入の入口における第一印象をプラットフォームの一時的な推測に委ねることと同じです。

ただし、境界は明確にしておく必要があります。OGタグはGoogleの順位を直接保証するものではありません。Googleはページ内容、検索意図、利用可能なmetadataに基づいて検索結果のタイトルとスニペットを自動生成します。OGは表示に使われる情報源の一つになり得ますが、SEO title、meta description、構造化コンテンツ、ページ自体の品質の代わりにはなりません。

## Open Graphの設定方法：必須タグ、画像サイズ、確認手順をまとめて解説

基本的なopengraph設定は、まずOGPの必須項目とよく使う説明項目から始め、各ページの`<head>`内に配置します。

“`html <meta property="og:title" content="opengraphとは？OGタグからSNSシェアプレビューまで徹底解説"> <meta property="og:type" content="article"> <meta property="og:description" content="OGタグの用途、必須項目、画像サイズ、デバッグ手順をまとめて理解できます。"> <meta property="og:image" content="https://example.com/og/opengraph-cover.jpg"> <meta property="og:image:width" content="1200"> <meta property="og:image:height" content="630"> <meta property="og:image:alt" content="Open GraphのSNSシェアプレビューのイメージ"> <meta property="og:url" content="https://example.com/blog/opengraph">` “

| タグ | 用途 | 記述のポイント |
| --- | --- | --- |
| `og:title` | SNSカードのタイトル | OGP必須。明確で読みやすくし、通常はキーワードを詰め込みすぎない |
| `og:type` | コンテンツ種別 | OGP必須。記事では`article`、一般ページでは`website`をよく使う |
| `og:description` | SNSカードの説明 | 実務でよく使う。1～2文でクリックする理由を示し、meta descriptionを完全に複製する必要はない |
| `og:image` | プレビュー用サムネイル | OGP必須。公開アクセスできる絶対URLを使い、幅・高さ・代替テキストも併せて提供する |
| `og:url` | 正式URL | OGP必須。canonical URLを使い、トラッキングパラメータによるプラットフォーム間のキャッシュ分散を避ける |

OG画像のサイズに、すべてのプラットフォームでまったく切り抜かれないことを保証する単一の標準はありません。ただし、横長で**1200 x 630ピクセル、1.91:1**に近い画像を使い、ロゴ、主見出し、重要な人物や商品を中央の安全領域に置くのが、プラットフォーム横断でよく採られる方法です。LINE、Threadsなど、正方形・縦長・小さいプレビューを使用する可能性があるプラットフォームにも多く共有する場合、重要な文字を端に寄せないでください。

設定後はCMS管理画面の項目だけでなく、「実際に出力されるHTML」を直接確認してください。ページソースまたはブラウザのDevToolsを開き、`og:`を検索します。同じプロパティについて競合する複数の値を出力していないか、`og:image`が完全なHTTPSの絶対URLか、未ログインの外部クローラーから画像にアクセスできるかを確認します。

確認ツールはプラットフォームごとに使い分けられます。FacebookではMeta Sharing DebuggerでURLプレビューを確認できます。LinkedInでは[Post Inspector](https://www.linkedin.com/help/linkedin/answer/a6233775)で新しい投稿のURLプレビューを更新できます。Xでは、[X Cards markup](https://developer.x.com/cards/markup)におけるTwitter CardタグとOpen Graph fallbackの対応関係にも注意が必要です。

## Open Graphを設定しても誤って表示される場合、問題はたいていこの数か所にあります

OG設定を記述しても、共有すると古い画像や古いタイトルが表示されることはよくあります。多くの場合、単なるコードの不具合ではなく、プラットフォームのキャッシュ、取得ルール、サイトの出力結果の間に差があります。

第一層は**プラットフォームのキャッシュ**です。Facebook、LinkedIn、LINE、Xなどは取得コストを抑えるため、以前に読み取ったURLのプレビュー情報を使い続けることがあります。LinkedInの公式説明でも、同じURLが以前共有されているとプレビュー画像と情報がキャッシュされている可能性があり、Post Inspectorで新しい投稿のプレビューを更新する必要があると説明されています。FacebookではSharing Debuggerで再取得できます。プラットフォームごとに更新速度やキャッシュ戦略は公開されているとは限らないため、対外的な説明で「必ず何時間で更新される」と約束しないことをおすすめします。

第二層は**プラットフォームごとの対応差**です。同じ`og:image`でも、Facebookでは大きく表示され、LINE、Threads、Xではレイアウト、比率、プラットフォームの規則により切り抜かれることがあります。X公式ドキュメントにもTwitter Card tagsとOpen Graph fallbackの対応が示されているため、Xが主要な共有チャネルである場合は、OGに加えて`twitter:card`、`twitter:title`、`twitter:description`、`twitter:image`も設定してください。

第三層は**CMSプラグインまたはテーマによる上書き**です。WordPressを例にすると、Yoast SEO、Rank Math、All in One SEOを同時に有効化している、またはテーマ自体もOGテンプレートを出力している場合、`og:title`、`og:image`が複数組出力されて競合することがあります。最終的にプラットフォームが取得する内容が、管理画面で入力したと思っている組とは限りません。

調査はCMS管理画面の項目を見るだけでなく、「プラットフォームが実際に何を取得できるか」から始めることをおすすめします。ソースコード内で各OGプロパティに主要な値が一組だけあることを確認し、画像URLが公開アクセス可能でHTTPステータスが正常であり、robotsやホットリンク防止設定で外部クローラーを妨げていないことを確認したうえで、各プラットフォームの確認ツールから再取得します。

### opengraphを設定したのに、FacebookやLINEで古い画像が表示されるのはなぜ？

SNSプラットフォームやメッセージアプリは通常、シェアプレビューをキャッシュします。そのため、サイトを更新してもプラットフォームが最新のOGタグを直ちに再取得するとは限りません。次の順序で対処できます。

1. まずページソースを確認し、新しい`og:title`、`og:description`、`og:image`、`og:url`が実際に出力されていることを確かめます。
2. `og:image`の画像URLを直接開き、未ログインかつcookieなしの状態でも読み取れることを確認します。
3. Facebook Sharing DebuggerまたはLinkedIn Post InspectorでURLを再取得します。
4. 画像を差し替えてもプラットフォームが古い画像を表示する場合は、`/og/opengraph-cover-v2.jpg`のように新しい画像ファイル名またはバージョン付きパスを使えます。

LINE公式FAQでは、OGPを設定していなくても、LINEがURL内のテキストや画像を自動取得してプレビューを生成する場合があると説明されています。これは、OGを明確に設定していなければ、LINEの表示内容がプラットフォーム側の推測により左右されやすいことも意味します。LINEが重要なチャネルなら、公開前にスマートフォン版とデスクトップ版の両方で実際に確認してください。

### OG画像とは？切り抜かれにくいサイズの選び方

`og:image`は、SNSシェアカードに表示されるプレビュー用サムネイルであり、読者が最初に目にする視覚要素です。プラットフォーム横断の実務では、Facebook、LinkedIn、多くの大きなプレビュー表示に対応しやすいため、主な版として**1200 x 630ピクセル、1.91:1**の画像をよく使います。

デザインでは、メインビジュアル、ブランドロゴ、人物の顔、商品、重要な文字を中央の安全領域に置き、四辺に寄せないでください。画像内の文字が多いほど、スマートフォンのプレビューや小さい画像で切り抜かれたときに読みにくくなります。文字を入れる必要がある場合は、主見出しまたはブランド識別だけにとどめ、縮小後も判読できることを確認しましょう。

技術面では、`og:image:width`、`og:image:height`、`og:image:alt`も追加することをおすすめします。OGP公式仕様では、`og:image:alt`を`og:image`と併せて提供することが推奨される構造化プロパティと位置づけています。画像内容の説明に役立ち、将来の保守と確認もしやすくなります。

### WordPress、Next.jsなどのサイトシステムにOpen Graphを追加する方法

システムごとに追加方法は少し異なりますが、原則はすべての重要なページが、そのページ固有の内容に対応したOG metadataを出力することです。

WordPressでは、多くの場合Yoast SEO、Rank Math、All in One SEOなどのプラグインを使い、記事またはページの編集画面でOGタイトル、説明、画像を設定します。テーマにもSNSシェア画像の項目がある場合、最終的に主要なOGタグが一組だけ出力されることを確認し、プラットフォームが重複または競合した版を取得しないようにしてください。

Next.js App Routerでは、`metadata`または`generateMetadata`でmetadataを宣言できます。公式ドキュメントでは、Next.jsがこれらの設定から関連する`<head>`タグを生成すると説明されています。記事ごとに異なるOG画像が必要な場合は、`opengraph-image`または動的metadataの仕組みも利用できます。Pages Router、従来のフロントエンドフレームワーク、カスタムCMSを使う場合は、meta tagsがクローラーに初期HTMLで読み取れる状態にあり、ブラウザ側JavaScriptで後から挿入するだけになっていないことを確認してください。

どのシステムを使う場合も原則は同じです。各ホームページ、サービスページ、商品ページ、記事ページ、キャンペーンページには、そのページ内容に合った`og:title`、`og:type`、`og:description`、`og:image`、`og:url`を用意する必要があります。サイト全体で同じサムネイルを共用したり、すべてのページで同じSNSタイトルを出力したりしないでください。

OG設定を終えたら、既存のコンテンツページ、商品ページ、キャンペーンページをあらためて棚卸しし、シェアプレビューがマーケティングで見せたい版に合っているかを確認できます。その過程でSEO全体の構造、SNS露出、技術設定に改善の余地が見つかった場合は、己見室 JiKenSituがSEO診断、コンテンツ戦略、AI Searchに引用されやすい状態の整備まで一緒に整理し、検索結果ページとSNSシェアの場面でサイトをより安定させるお手伝いができます。

## 引用・参考リンク

- [Open Graph Protocol公式仕様](https://ogp.me/)：OGP必須プロパティ、`og:image`の構造化プロパティ、`og:image:alt`の推奨事項の確認に使用。
- [Google Search Central：Influencing your title links in search results](https://developers.google.com/search/docs/advanced/appearance/good-titles-snippets)：Googleが検索タイトルを生成する際に`<title>`、H1、`og:title`など複数の情報源を参照する可能性の確認に使用。
- [Google Search Central：Meta tags and attributes that Google supports](https://developers.google.com/search/docs/crawling-indexing/special-tags)：Googleが対応する主なmeta tagsと検索スニペットの制御ロジックの確認に使用。
- [Next.js：Metadata and OG images](https://nextjs.org/docs/app/getting-started/metadata-and-og-images)：App Routerが`metadata`、`generateMetadata`、OG imageのファイル規約でmetadataを生成できることの確認に使用。
- [X Developer Platform：Cards markup](https://developer.x.com/cards/markup)：Twitter/X CardsタグとOpen Graph fallbackの対応関係の確認に使用。
- [LinkedIn Help：Use Post Inspector to refresh URL](https://www.linkedin.com/help/linkedin/answer/a6233775)：LinkedInのURLプレビューがキャッシュを使用する可能性と、Post Inspectorで新しい投稿のプレビューを更新できることの確認に使用。
- [LINE Developers FAQ](https://developers.line.biz/en/faq/)：LINEにおけるOGP tagsとURL previewの公式説明の確認に使用。
- [Meta Sharing Debugger](https://developers.facebook.com/tools/debug/)：Facebookのシェアプレビューを確認し、再取得するために使用。
