# Wix SEO の進め方、4 段階で設定・インデックス登録・改善を確認

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/wix-seo-ja/) · 2026-12-07 UTC · [主題參考](../../references/web.md)

Wix でサイトを作った後、「Wix でも SEO はできるのか」と疑問に思う人は多いでしょう。テンプレートで作るサイトは検索に不利だと聞いた人や、管理画面のどこから設定を始めればよいか分からず、作業の効果も心配な人がいます。この記事では、作業を 4 段階に分けます。準備の確認、管理画面での基本的な最適化、Google のツールとの接続とサイトマップの確認、データを使った次の対応の判断です。各段階が何を解決するのか、行き詰まったときにどこを調べるのかが分かります。

## Wix SEO は役に立つ？現在使える最適化機能

結論から言えば、Wix には SEO 機能があり、サイト管理者が基本設定を行うためのツールもあります。SEO（Search Engine Optimization、検索エンジン最適化）は、検索エンジンがサイトを理解し、クロールし、インデックスしやすくする取り組みです。順位は保証しませんが、「検索エンジンから見えない、理解されない、誤った版が読まれる」といった基本的な問題を取り除けます。

Wix の現在の公式機能では、サイトを検索エンジンがクロール・インデックスでき、管理画面で次の重要な情報を扱えます。

- [Wix SEO Setup Checklist](https://support.wix.com/en/article/search-engine-optimization-seo) は、基本的な SEO 設定と Google との接続を助ける。
- 各ページの SEO Panel で title tag、meta description、URL slug を変更できる。Wix は既定の canonical URL も作る。同じ内容を示す URL が複数ある場合に、canonical の設定を改めて確認すればよい。[Wix SEO Panel の説明](https://support.wix.com/en/article/customizing-your-pages-seo-settings-in-the-seo-panel)
- Wix サイトには、内容とともに更新される sitemap がある。sitemap は URL の発見を助けるが、記載したページすべてのインデックス登録を保証しない。[Wix の sitemap の説明](https://support.wix.com/en/article/submitting-your-sitemap-and-urls-directly-to-search-engines) と [Google の sitemap ガイド](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)
- Wix ではページの SEO 設定で構造化データを扱える。特定のリッチリザルトに対応するかは、マークアップが Google の内容・技術要件を満たすかによる。
- Wix の管理画面から Search Console に接続でき、Analytics で流入を見られる。データが使えるかは、アカウント権限と計測設定が正しいかによる。

ブランドサイト、小企業のサイト、コンテンツサイトでは、通常、これらで基本的な作業の多くを行えます。ただし、サーバー側の特殊な調整、複雑な多言語構成、大規模な独自機能が必要なら、Wix の機能の範囲と将来の保守方法を先に検討してください。

## Wix SEO を設定する前のチェックリスト

管理画面に入る前に必要な情報を揃えると、後で何度も変更せずに済みます。SEO の設定項目は互いに関連するため、準備してから取りかかりましょう。

始める前に、次を確認してください。

- サイトを公開済みか：公開されたページだけが検索エンジンにクロールされる可能性を持つ。ただし公開しても Google は各 URL のインデックス登録を保証しない。[Wix の検索結果に表示されない場合の説明](https://support.wix.com/en/article/site-or-pages-not-appearing-in-search-engine-results)
- 独自ドメインを接続したか：Wix SEO Setup Checklist から直接 Google Search Console を確認・接続するには、現行の公式条件では Premium プランと接続済みドメインが必要。これはツール接続の条件であり、順位の保証ではない。[Wix の GSC 接続条件](https://support.wix.com/en/article/connecting-your-site-to-google-in-the-wix-seo-setup-checklist)
- トップページと主要ページの内容は完成しているか：サービス、会社概要、問い合わせなどに読める文章があり、空のテンプレートや画像だけになっていないか。
- 対象キーワードの一覧はあるか：各ページが答える検索ニーズを決める。たとえば「台中のウェディングフォト」のような語を複数ページで奪い合わないようにする。
- ブランドの Logo と画像素材はあるか：意味のあるファイル名と画像の説明を準備し、後で内容に合った Alt Text を入力できるようにする。
- Google アカウントと権限はあるか：使う Google アカウントへログインできるか。チームで管理するなら、サイトと Search Console の管理権限を持つ人も確認する。

一通り確認すれば、後の設定は準備した情報を対応する欄に入れる作業になります。公開状態、ドメイン、権限は特に最初に確認しましょう。GSC の接続時に不足が分かると、作業が止まってしまいます。

## Wix SEO を設定する方法、5 つの Step で基本最適化と Google のインデックス登録へ

基本設定は 5 ステップに分けられます。検索エンジンによるサイトの理解、検索結果でのページの伝わりやすさ、内容の構成、Google による重要 URL の発見、成果の追跡という、それぞれ異なる問題に対応します。

流れはサイト内から外へ向かいます。まずサイト内の情報を正しくし、次にサイトの情報を送信し、最後にデータを確認します。後の作業は前の設定に依存することが多いため、順番に進めましょう。たとえばページの title と内容が不十分なら、sitemap を送っても検索結果の表示が望ましいものにならない可能性があります。

最初から完璧を目指す必要はありません。SEO は継続して積み上げる仕事です。まず 5 ステップで正しくクロール・理解される条件を整え、その後にデータに応じて改善します。

### Step 1、Wix SEO Setup Checklist でサイトの基本情報を設定する

サイトの Dashboard の Marketing & SEO／SEO から SEO Setup Checklist を開きます。事業、所在地、キーワードに合わせ、サイトに近い提案が表示されます。完了後は SEO Dashboard で進行状況と Google 検索の成果の概要を見られます。[Wix SEO Dashboard の機能説明](https://support.wix.com/en/article/using-the-wix-seo-dashboard-to-improve-your-sites-seo)

サイト名、事業の種類、所在地、主要キーワードを入力し、リストの未完了項目を処理します。設定全体の進行表と考えてください。漏れを減らせますが、完了しただけで順位が得られるわけではありません。

### Step 2、重要ページごとに Meta タイトル、説明、URL を設定する

各ページの SEO Basics で title tag、meta description、URL slug を調整します。Wix には既定の設定がありますが、重要ページは実際の内容と照らして見直しましょう。[Wix のページ SEO 設定手順](https://support.wix.com/en/article/customizing-your-pages-seo-settings-in-the-seo-panel)でも、URL slug は短く読みやすく、title と説明は内容を直接まとめるよう示されています。

次の点を意識してください。

- タイトルはページの主題を明確に示し、主要キーワードを自然に前半へ置き、ブランド名も残す。Google は `<title>`、ページの主見出し、その他の内容を合わせて検索結果のタイトルを作るため、希望は示せても表示を指定はできない。[Google の title link ガイド](https://developers.google.com/search/docs/appearance/title-link)
- 説明は誘いの一文として、ページが利用者の何を解決するか明確に伝える。キーワードを繰り返し詰め込まない。
- URL の末尾は短く意味のある英語や既定の言葉にする。無意味な文字列を避け、既存 URL を変える前に旧 URL からのリダイレクトを計画する。

各ページを個別に扱い、複数ページで同じタイトルと説明を使わないことが重要です。計測パラメータなどで複数の URL がある場合は、Advanced SEO で canonical が残したい主要 URL を示すか確認します。

### Step 3、H1、画像の Alt Text、内部リンクで主題を明確にする

ここではページ内の情報を明確にします。H1 が最も重要な見出しで、ページの中心テーマと合っているか確認します。Wix も H1 を、訪問者と検索エンジンが要点を理解するための主見出しと扱っています。[Wix のコンテンツ SEO ガイド](https://support.wix.com/en/article/optimizing-your-sites-content-for-seo)は SEO のためにキーワードを繰り返すことを求めておらず、見出しと本文の一致、読みやすさが重要です。

次に、情報を持つ画像へ説明的な Alt Text を加えます。たとえば「屋外で白いドレスを着たウェディングフォトの横からの撮影」です。空欄、ファイル名だけ、全画像への同じキーワードの羅列は避けます。Alt Text はスクリーンリーダーを使う訪問者に役立ち、検索エンジンが画像、本文、ほかの情報を合わせて主題を理解する助けにもなります。Wix では画像設定から入力できます。[Wix の Alt Text 手順](https://support.wix.com/en/article/optimizing-your-images-and-galleries-for-seo-alt-text)と[Google の画像 SEO ガイド](https://developers.google.com/search/docs/appearance/google-images)を参照してください。

最後に、関連するサービスページ、記事、事例を内部リンクでつなぎます。目的は読者を次の行動に導くことです。サービス紹介から事例や予約ページへ、解説記事から関連テーマへ進めるようにします。重要ページをメニューやほかのページのリンクから見つけられるようにすることは、Google が示すサイトの見つけやすさの基本にも合います。

### Step 4、Google Search Console に接続し、サイトマップとインデックスを確認する

ページ設定の後、外部への送信と確認に進みます。Premium プランでドメインを接続したサイトは、Wix SEO Setup Checklist から Google Search Console へ接続できます。接続時に Wix が sitemap を Google へ自動送信し、以後もサイトの変更に合わせて更新するため、通常は毎回手動で送り直す必要はありません。[Wix の sitemap 送信手順](https://support.wix.com/en/article/submitting-your-sitemap-and-urls-directly-to-search-engines)

次に Search Console の URL 検査ツールで、トップページと重要ページを Google が取得できるか、インデックスの状態はどうか確認します。新しいページがまだ登録されていなくても、すぐに何度も作り直す必要はありません。公開済みか、誤った noindex がないか、正常に読み込めるか、内容をクロールできるかを先に確認します。Google がインデックスできるのは、正常に取得でき、登録可能な内容を持つページです。sitemap も登録を保証しません。[Google の技術要件](https://developers.google.com/search/docs/essentials/technical)

### Step 5、内容、ブログ、定期点検で Wix SEO を育てる

基本設定の後、差がつくのは内容と保守です。対象読者が実際に検索する問いに答える記事を継続して公開し、古いページも定期的に見直して新しい情報や適切なキーワードを加えます。

SEO を毎月のサイクルとして考えると実践しやすくなります。

1. データを見る：Search Console で表示回数、クリック、平均掲載順位、検索クエリの変化を確認し、どんなニーズでページが表示されるか知る。
2. 内容を補う：表示はあるのにクリックが少ないページでは、検索結果の title、概要、検索意図が一致するか確認する。テーマを十分に扱っていなければ、疑問に答える段落や記事を加える。
3. 調整する：古い内容を更新し、成果の弱い meta を直し、新しい内容を関連するサービスページや中心となるページへつなぐ。

この繰り返しで、サイトが扱うテーマの広さと内容の分かりやすさが少しずつ増えます。一度設定して終わりにしません。

## Wix SEO 設定後の確認方法、よくある間違いと FAQ

設定後に順位だけを見るのではなく、まず次の状態から実際に反映されたか確認します。

- Search Console の確認が完了し、表示回数や URL 検査のデータが出始めているか。
- トップページと重要ページが URL 検査でインデックス登録済みと示されるか。未登録なら理由が分かるか。
- ブランド名を検索したとき、結果のタイトルと説明は正しく、文字化けや明らかな誤字がないか。Google が title を書き換える場合もあるので、実際の検索結果を見る。
- Analytics が正しく導入されているなら、自然検索の流入がレポートに現れ、Search Console の表示・クリックと併せて読めるか。

数字が期待どおりでなければ、次のよくある問題を順に調べます。

- サイトや重要ページをまだ公開していない。
- ドメイン、Premium プラン、アカウント権限が、Wix から Search Console へ直接接続する条件を満たしていない。
- 複数ページの内容が似すぎ、同じ、または十分に説明的でない title と meta description を共有している。
- 画像に Alt Text がない、あるいは重要な情報が画像だけで、読める文字になっていない。
- 一ページの内容が薄く、利用者の問いに答えていない。
- 重要ページにメニューや内部リンクがなく、利用者にも検索エンジンにも見つけにくい。
- URL 検査で取得できない、noindex で除外される、または資源が誤って遮断されている。

順に調べれば、インデックスや成果を妨げる原因を絞りやすくなります。なお不明な場合、またはサイト移転、多言語、リダイレクト、高度な技術面が関わる場合は、専門的な診断に進む方が効率的です。

### Wix SEO はいつ効果が出る？

決まった日数はありません。インデックスと成果は、サイトの新しさ、内容の質、競争、内部リンク、外部からの情報に左右されます。Google 公式資料も、sitemap は URL の発見を助けるが、すべての URL のクロールやインデックス登録を保証しないと明記しています。観察は 3 段階に分けましょう。まずページを検査・登録できるか確認し、次に検索での表示回数の増加を見て、最後にクリックとコンバージョンが伴うか見ます。

一つのキーワードの順位だけを追うより、この 3 段階の傾向を一緒に見ると、技術面の可視性、検索結果での魅力、内容と事業ページとの適合のどこに問題があるか分かりやすくなります。

### Wix SEO は独学できる？

基本設定は独学できます。ページのタイトルと説明、画像の Alt Text、Search Console の接続、定期的な内容の更新には、管理画面上の場所と公式手順があり、小規模サイトが最初に取り組む価値のある部分です。

ただし、大規模なサイト改修、多言語構成、高度な技術的 SEO、競争の激しいキーワードでは、判断が難しくなります。その場合は [己見室 JiKenSitu](https://jikensitu.com/) にサイト診断を依頼し、インデックス、内容、計測の課題に優先順位を付けてから、プラットフォーム設定、内容の構成、技術面のどれを改善するか決められます。

### SEO を考えると Wix と WordPress のどちらを選ぶ？

どちらが常に優れているわけでもありません。要件と保守できる体制で判断します。

| 比較項目 | Wix | WordPress |
| --- | --- | --- |
| 向いている人 | 早くサイトを作りたい初心者、小規模サイト | 高い自由度が必要なブランドやチーム |
| 保守の負担 | 組み込みのツールがあり、保守作業は少ない | プラグイン、更新、サーバーを管理する必要がある |
| 技術的な自由度 | 基本から中程度の機能をプラットフォーム内で扱える | プラグインとコードによる独自開発の幅が広い |
| 習得の難しさ | 比較的低い | 比較的高く、一定の技術知識が必要 |

早く公開し、保守を少なくして組み込みのツールで基本的な最適化をしたいなら、Wix は扱いやすい選択肢です。技術チームがあり、プラグインや深い独自開発が必要なら、WordPress の調整範囲が広くなります。自社の状況を先に見極める方が、後から移転するより効率的です。

## 引用リンク・参考リンク

- [Wix：検索エンジン最適化（SEO）](https://support.wix.com/en/article/search-engine-optimization-seo)：Wix SEO ツール、Search Console、Analytics の機能を確認するため。
- [Wix：Google Search Console への接続](https://support.wix.com/en/article/connecting-your-site-to-google-in-the-wix-seo-setup-checklist)：Premium プラン、接続済みドメイン、権限などの前提条件を確認するため。
- [Wix：sitemap と URL の送信](https://support.wix.com/en/article/submitting-your-sitemap-and-urls-directly-to-search-engines)：Wix sitemap の自動更新と Checklist を通じた自動送信を確認するため。
- [Wix：ページの SEO Panel](https://support.wix.com/en/article/customizing-your-pages-seo-settings-in-the-seo-panel)：title、meta description、URL slug、canonical の設定場所を確認するため。
- [Wix：画像とギャラリーの Alt Text](https://support.wix.com/en/article/optimizing-your-images-and-galleries-for-seo-alt-text)：Wix で画像の代替テキストを設定する方法を確認するため。
- [Google Search Central：Sitemap の概要](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)：sitemap による URL の発見と、インデックス登録を保証しないことを確認するため。
- [Google Search Central：技術要件](https://developers.google.com/search/docs/essentials/technical)：インデックス可能なページの基本条件と URL Inspection の用途を確認するため。
- [Google Search Central：Google 画像 SEO](https://developers.google.com/search/docs/appearance/google-images)：Alt Text がアクセシビリティと画像の理解に役立つことを確認するため。
