# Screaming Frog 入門、初心者が5ステップで SEO 診断を終える方法

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/screaming-frog-tutorial-ja/) · 2026-12-07 UTC · [主題參考](../../references/technical.md)

初めて Screaming Frog を開くと、画面いっぱいに並ぶタブや Response Codes、Issues に何百件もの赤い表示が出て、どこから手を付ければよいかわからなくなるものです。見るべき項目がわからない人、Issues の一覧に圧倒される人、すべて直さないと順位は戻らないのかと心配する人もいます。この記事では、インストール、基本設定、クロール、レポートの読み方を通じ、少ない手順で実行できるサイトの SEO 診断を一度行います。

## Screaming Frog とは？SEO 診断で使われる理由は？

[Screaming Frog SEO Spider](https://www.screamingfrog.co.uk/seo-spider/) は、検索エンジンのクローラーのようにサイト内のリンクをたどってページを取得するデスクトップツールです。各ページの HTTP ステータスコード、Title、Meta Description、H1、Canonical、画像の Alt、noindex タグ、内部リンク構造を、絞り込みや書き出しができる表にまとめます。

SEO 診断では、サイト全体を一度に見て、問題が一つのページだけかサイト全体に及ぶかを判断できるツールが必要です。Screaming Frog は「クロール」と「集計」を同時に行い、次のような点を調べられます。

- 404、301、500 のステータスコードを返すページを一覧にする
- Title の重複、Meta Description の欠落、複数の H1 があるページを見つける
- canonical、hreflang、noindex の設定を確認する
- Alt がない画像やファイルサイズが大きい画像を書き出す
- 内部リンクの深さとサイト構造を確認する

初心者には、SEO 診断の「基本的な健康診断結果」と考えるとわかりやすいでしょう。[Google Search Console](https://support.google.com/webmasters/answer/9128668?hl=zh-Hant) は Google がサイトのデータをどう見て、クロールし、表示しているかを示します。Screaming Frog はサイト側から、クローラーがどの内容を取得できるかを調べる道具です。両方を使うと、診断対象をより正確に把握できます。

## Screaming Frog を使い始める前に必要な設定

クロールを始める前に次の準備を確認すると、やり直しの手間を減らせます。

- **ダウンロード先** 公式サイト screamingfrog.co.uk から必ず入手し、マルウェアが含まれる可能性のある非公式のミラーサイトを避ける。
- **OS** 公式には Windows、macOS、Linux に対応。大規模サイトを調べるなら SSD と十分なメモリを用意し、規模に合わせて保存モードとメモリ割り当てを調整する。
- **無料版と有料版** 公式の [SEO Spider Pricing](https://www.screamingfrog.co.uk/seo-spider/pricing/) によると、無料版は1回で最大 500 URL をクロールできる。有料ライセンスは1ユーザーあたり年 £199 からで、500 URL の制限がなくなり、高度な機能を使える。ただし実際にクロールできる URL 数はメモリとストレージにも左右される。
- **対象 URL** サイトのトップページから全体を調べるのか、/blog/ など特定のディレクトリを調べるのか決める。最初は範囲を絞ると判断しやすい。
- **JavaScript を使うサイトか** React、Vue、Next.js などで JS のレンダリング後に内容が表示されるなら、Rendering を JavaScript に設定する。この種の高度な機能には通常、有料ライセンスが必要。
- **クロール速度** 初めて調べるサイトでは、Max Threads と Max URI/s をそれぞれ 2～3 程度から始め、サーバーの反応を見る。403、429、WAF のルールに引っかからないようにする。

準備は細かく見えても、後の原因調査にかかる時間を減らせます。

## Screaming Frog の使い方、5ステップで初めての SEO 診断を行う

初回にありがちな失敗は、すべてのタブを一度に見ようとすることです。Screaming Frog の機能は多く、全部を見るのは非効率で、細部に迷いやすくなります。まず SEO に本当に影響する問題を見つけ、ほかは余裕ができてから確認しましょう。

初心者には次の5ステップを勧めます。それぞれを終えると、次に何をすればよいか明確になります。

1. ダウンロードしてインストールし、クロールを始めてから上限に気付かないよう、使える版と機能を確認する
2. URL を入力し、クロールの範囲と速度を設定して最後まで実行する
3. Response Codes を確認し、404、301、500 などを見つける
4. Page Titles、Meta Description、H1、画像の Alt を調べ、ページ内 SEO の基本を整える
5. Issues タブを開いてレポートを書き出し、本当に修正すべき問題を決める

この5ステップを終えると、自分や開発担当者が実行できる診断のタスクリストができます。

### Screaming Frog をダウンロードしてインストールし、版の制限を確認する

公式サイトの SEO Spider ページから OS に合うインストーラーを入手し、画面の案内に従ってインストールして起動します。初回は Licence を開き、無料版かライセンス認証済みかを確認しましょう。ブランドの公式サイト、ランディングページ、500 URL 以下のブログなど、小規模サイトなら無料版で操作を練習できます。500 URL を超えるサイト、JavaScript Rendering、GA4・GSC・PageSpeed Insights API との連携、定期的なクロールの予約が必要になったら、有料版を検討します。

### サイトの URL を入力し、クロール範囲と速度を設定する

画面上部の入力欄に https を含む完全な URL を貼り付け、右側の Start を押すとクロールが始まります。特定のディレクトリだけを調べるなら、先に Configuration -> Include で regex（例えば `.\/blog/.\`）を追加します。公式資料にも、Include のルールはクロールできる URL の経路を制限するとあります。開始ページからルールに合う URL へリンクがなければ、取得できるページはごく少数になる場合があります。

大規模サイトでは、Configuration -> Speed で Max Threads と Max URI/s を低く設定し、サーバーの反応を見てから速度を上げましょう。速すぎると 403 Forbidden や 429 Too Many Requests が起きたり、WAF が異常なアクセスと判断したりします。

### Response Codes で 404、301 と異常なページを見つける

ある程度クロールが進んだら、Response Codes タブに切り替えます。ステータスコードの問題はクロール、インデックス、ユーザー体験に直接影響し、優先順位も付けやすいものです。右側の Filter で Client Error (4xx)、Redirection (3xx)、Server Error (5xx) を順に見ます。内部リンクが向いている 404、まだ流入があるのに壊れている重要ページ、本来1回で到達すべきところを2、3回の 301 で転送するチェーンを優先しましょう。

赤い表示を見たら、まず「サイト管理者が直せること」と「エンジニアの修正が必要なこと」に分けます。すべてを一括で渡すと、開発担当者は作業を分解しにくくなります。Google 側への影響を確認するなら、Search Console の[ページのインデックス登録レポート](https://support.google.com/webmasters/answer/7440203?hl=zh-Hant)で、その URL が未登録、リダイレクト、noindex、アクセス不可などの状態になっていないか調べます。

### Page Titles、Meta Description、H1、画像の Alt を確認する

次に Page Titles、Meta Descriptions、H1、Images の4つのタブで、右側の Filter を使ってよくある問題を絞り込みます。

- Page Titles Missing、Duplicate、Over 60 Characters
- Meta Description Missing、Duplicate、Below 70 Characters
- H1 Missing、Multiple、Duplicate
- Images Missing Alt Text、Over 100 KB

最初の診断ですべてのページを直す必要はありません。Bulk Export で CSV に書き出し、トップページ、主要商品ページ、重要記事などの優先度で並べ、流入やコンバージョンへの影響が大きいものから修正します。Google の [SEO スターターガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=zh-tw)でも、タイトルリンク、スニペット、画像、構造化データは検索結果での見え方と内容の理解に関わる基本事項です。この作業は単なる空欄の補充ではなく、検索エンジンとユーザーがページの内容を素早く判断できるようにするものです。

### Issues とレポートの書き出しで、修正すべき問題を決める

右側の Issues パネルには、各タブの問題が一つの一覧にまとめられ、High / Medium / Low の重大度が付きます。タスクリストとして使えますが、ページの重要性、問題の種類、影響範囲によって優先順位を付け直してください。例えばサイト全体で canonical の指定先が間違っている問題は、あまり読まれない記事の Meta Description が一つ欠けていることより重大です。

修正後は Bulk Export -> Issues で CSV を書き出し、もう一度クロールしてエラー数が減ったかを比較します。これが最も直接的な完了確認です。Search Console や GA4 と連携しているなら、クロール結果を流入、表示回数、クリック数のデータと併せて見られます。ツールが赤く表示しただけで、実際の検索への影響が小さい問題に労力をかけすぎずに済みます。

### よくある問題の対処、クロールできない・データがおかしいときに調べる4点

初めてのクロールでは「トップページしか取得されない」「空欄が多い」といったことがあります。次の順で確認すると原因を絞り込みやすくなります。

1. URL が正しいか。https や www の有無、末尾スラッシュの扱いがサイトと一致しているか
2. robots.txt または meta robots がクローラーを遮断していないか。Configuration -> robots.txt などの設定を確認する
3. JavaScript Rendering が必要なサイトか。Configuration -> Spider -> Rendering で JavaScript に切り替える
4. 速度が速すぎてサーバーに拒否されていないか。Response Codes に 403 や 429 が多数あれば速度を下げる

4点を調べても解決しなければ、ネットワーク環境を変える、User-Agent を調整する、少数の URL で List Mode を試すといった方法があります。ログインが必要なサイトでは、クローラーがログイン後にログアウト、作成、変更、削除などの操作を引き起こす可能性に注意してください。本番サイトではテスト用アカウントと管理された環境を使うことを勧めます。

### Screaming Frog についてよくある質問 FAQ

**Screaming Frog と Google Search Console の違いは？**
GSC は Google が提供するデータで、Google によるサイトのクロール、インデックス、検索成果の記録を確認できます。Screaming Frog は自分でクロールを模擬し、Google がまだ反映していない点や、GSC では一か所にまとめられていない技術的な詳細を調べられます。両者は補い合うもので、どちらかが代わりになるわけではありません。

**ログインが必要なページもクロールできる？**
できます。Screaming Frog は Basic Auth や Forms Based のログインなどに対応します。会員向けサイトではテスト用アカウントを使い、データを変更するリンクやボタンをクローラーが操作しないことを確認してください。本番の会員記録に不要な変更を残さないためです。

**大規模サイトを分けて調べるには？**
例えば最初に /product/、次に /blog/ というようにディレクトリごとにクロールするか、Database Storage Mode を使い、すべてをメモリに載せずディスクへ保存すると安定しやすくなります。公式資料では Database Storage Mode が既定のモードであり、SSD と大規模クロールにも適していると説明されています。実際に取得できる量は、ハードウェア、メモリの設定、サイトの複雑さによって変わります。

---

この5ステップを終えると、具体的な診断リストが手元に残ります。まずステータスコードの異常とページ内 SEO の基本を直し、その後でコンテンツ戦略や AI Search での引用されやすさを考えましょう。Screaming Frog のデータを検索意図、SERP の掲載位置、AI Overviews で引用される機会につなげたい場合、己見室 JiKenSitu はその後の技術診断とコンテンツ戦略づくりを支援できます。

## 引用・参考リンク

- [Screaming Frog SEO Spider 公式ページ](https://www.screamingfrog.co.uk/seo-spider/)：ツールの位置付け、対応 OS、主なクロール機能と SEO 診断機能を確認するために参照。
- [Screaming Frog SEO Spider Pricing](https://www.screamingfrog.co.uk/seo-spider/pricing/)：無料版の 500 URL 制限、有料ライセンスの年 £199 からの価格、ライセンスと大量購入の情報を確認するために参照。
- [Screaming Frog SEO Spider Configuration User Guide](https://www.screamingfrog.co.uk/seo-spider/user-guide/configuration/)：Include、Authentication、Storage Mode、メモリ、大規模クロールの設定を確認するために参照。
- [Google Search Console の紹介](https://support.google.com/webmasters/answer/9128668?hl=zh-Hant)：GSC でクロール、インデックス、検索流入、サイトの問題を監視できることを確認するために参照。
- [Google Search Console のページのインデックス登録レポート](https://support.google.com/webmasters/answer/7440203?hl=zh-Hant)：インデックス状況、noindex、リダイレクト、Google がアクセスできないページの判断を確認するために参照。
- [Google の SEO スターターガイド](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=zh-tw)：タイトルリンク、スニペット、画像、構造化データなど、SEO の基本事項を確認するために参照。
