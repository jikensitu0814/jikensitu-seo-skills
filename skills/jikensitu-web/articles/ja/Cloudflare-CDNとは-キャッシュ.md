# Cloudflare CDNとは キャッシュ、表示速度、導入に向くサイトを理解する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-cdn-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイトの表示が遅い、キャンペーン時にアクセスが集中するとサイトが落ちる、ホスティング会社から毎月届く帯域使用量が気になる。そんなとき、CDNの導入を考えることがあります。台湾の中小規模のサイトやECサイトでも、Cloudflareはよく候補に挙がります。

Cloudflare CDN（Content Delivery Network、コンテンツ配信ネットワーク）は、サイトのサーバーの前に置く世界規模のキャッシュネットワークです。ドメインをCloudflareのプロキシ経由にすると、訪問者はまずCloudflareのAnycastネットワークへ接続します。エッジ拠点に応答可能なコンテンツがあれば、オリジンサーバーに再取得しに行く必要はありません。オリジンへのアクセスと重複する転送が減ることで、表示が速く感じられる可能性があります。

CDNが担当するのは配信とキャッシュの層です。プログラムの処理、データベースの照会、サーバーの性能は引き続きオリジン側の役割です。どの層が遅いかを先に見極めることで、導入後に記事の更新が反映されない、ログイン状態が不安定になるといった問題を避けられます。

## Cloudflare CDNがコンテンツを速く届ける仕組み

CDNの中心となる仕組みは、エッジキャッシュと近い拠点からの配信です。Cloudflareは現在、世界の [348都市](https://www.cloudflare.com/network/)にデータセンターを設けています。DNSレコードをプロキシ経由にすると訪問者にはCloudflareのIPアドレスが返り、Anycastの経路制御が近隣のデータセンターへリクエストを運びます。その後、Cloudflareがキャッシュ状態とルールに応じて、オリジンから取得するかを判断します。[CloudflareによるAnycastとプロキシIPの説明](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)によると、DNSが常に一台の最寄りサーバーを固定して指すわけではなく、実際の経路はネットワークのルーティングで決まります。

処理は大きく三段階です。

1. 訪問者がブラウザーにURLを入力すると、DNSで名前解決した後、Cloudflareのエッジネットワークに接続します。
2. エッジ拠点がそのリソースの有効なキャッシュを持っていれば、訪問者へ直接返します。このリクエストでオリジンへ取りに行く必要はありません。
3. キャッシュがない、期限切れ、またはルールでオリジンへのアクセスが必要な場合に限り、Cloudflareがオリジンから取得し、キャッシュルールに従ってコピーを残すか判断します。

たとえば最初の訪問者はオリジンへのアクセスを発生させますが、後続のリクエストが共有可能なキャッシュにヒットすれば、コピーを直接受け取れます。距離とオリジンへのアクセス回数を減らすことは、画像、CSS、JavaScriptなど、容量が大きく変更頻度の低いファイルで特に効果を発揮しやすくなります。

### CDNとWebサーバーの役割の違い

CDNとWebサーバーはそれぞれ異なる仕事を担います。

| 役割 | 担当する仕事 | ない場合の影響 |
| --- | --- | --- |
| オリジン（Webサーバー） | 元のファイルとデータベースの保存、PHP／Nodeなどの実行、動的ページの生成、会員ログインと注文の書き込み | 元のコンテンツや動的処理を提供できない |
| Cloudflare CDN | エッジにキャッシュ可能なコピーを保存し、近くから応答する。重複するアクセスを受け、TLS接続の代理や一部の防御も行う | サイトは動くが、オリジンへのアクセスが増え、遅延や負荷が高まる可能性がある |

オリジンはコンテンツの正本（source of truth）です。エッジが保存するのは有効期限付きのコピーで、TTL（Time To Live）が切れると、Cloudflareは応答ヘッダーとルールに従って再取得または検証します。元の記事を更新しても公開画面が旧版のままなのは、訪問者が期限内のキャッシュを受け取っているためかもしれません。

Cloudflareは初期設定で拡張子に基づき多くの静的ファイルをキャッシュしますが、**HTMLとJSONは初期設定ではキャッシュしません**。したがって、プロキシを有効にしただけでは記事ページのHTMLは通常オリジンへアクセスし、主な効果は静的ファイルと接続の層に現れます。[Default Cache Behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)には、初期設定でキャッシュ可能な拡張子、応答ヘッダーの優先順位、Edge TTLが示されています。

## Cloudflare CDNで改善できるサイトの問題

CDN導入で期待できる改善は、主に次の四つです。それぞれ限界もあるため、両方を理解して効果を判断しましょう。

### 表示速度

**期待できる改善**：静的ファイルの転送時間が短くなる可能性があります。特に訪問者がオリジンから遠い場合に有効です。Cloudflareは訪問者とオリジンの接続も代理するため、対応プロトコルやキャッシュ設定によって接続・転送の負担が一部減る場合があります。LCP（Largest Contentful Paint、最大コンテンツの描画）やTTFB（Time To First Byte、最初の1バイトまでの時間）に反映される可能性はありますが、実測データとテスト結果で判断する必要があります。

**限界**：HTMLの生成が遅いこと、たとえばインデックスのないSQL照会に1.8秒かかることが原因なら、HTMLをキャッシュしないCDNもオリジンの応答を待ちます。フロントエンドのJavaScriptが重く、INP（Interaction to Next Paint、操作後の次の描画までの時間）が悪い場合も、フロントエンドのコードや外部リソースを見直す必要があります。

### アクセスの急増

**期待できる改善**：報道、メールマガジン、広告などで短時間にアクセスが集まっても、多くのリクエストがキャッシュにヒットすれば、オリジンが処理するのは一部で済みます。性能が限られる共用サーバーや小規模VPSでは、重複する静的ファイルの要求が直接届く量を減らせます。

**限界**：アクセスが購入手続き、会員ログイン、検索など、共有キャッシュに向かない動的ページへ集中すると、実際の取引や照会はオリジンで処理しなければなりません。キャンペーン前にはCDNだけでなく、バックエンドの容量と重要な操作もテストしましょう。

### オリジンの帯域使用量

**期待できる改善**：キャッシュにヒットすれば、同じファイルを毎回オリジンから転送する必要がありません。画像や動画の割合が高いサイトではオリジンからの転送量が減り、転送量で課金されるサーバーなら費用差が出る可能性があります。

**限界**：帯域を節約できても、サーバーの資源が十分とは限りません。CPU、メモリ、データベース接続数は別のボトルネックになります。

### 基本的な防御

**期待できる改善**：DNSレコードをプロキシ経由にすると訪問者にはCloudflareのIPが返り、オリジンのIPが直接見える機会を減らせます。CloudflareはDDoS対策と無料のUniversal SSLも提供します。FreeプランではBot Fight Modeによるドメイン全体の基本的なボットチャレンジを利用できますが、制御の細かさは企業向けBot Managementと異なります。プランと要件に合わせて判断してください。[オリジン保護ガイド](https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/)、[Universal SSL](https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/)、[Bot Fight Mode](https://developers.cloudflare.com/bots/plans/free/)で機能の範囲を確認できます。

**限界**：過去のDNS、プロキシを使わないサブドメイン、メール設定などからオリジンのIPが漏れ、攻撃者が直接接続する可能性はあります。オリジンのファイアウォールではCloudflareのIP範囲と必要な信頼済みサービスだけを許可しましょう。更新されていないプラグインやSQL Injectionなど、アプリケーションの脆弱性はサイト側で修正する必要があります。

## Cloudflare CDNのキャッシュ設定前に確認すること

設定前には、コンテンツが静的か動的か、オリジンが返すヘッダー、初期動作を変えるルールの要否、HTTPSモードの正しさという四点を確認します。互いに関係しているため、一つだけ調整しても期待どおりにならないことがあります。

### 静的コンテンツと動的コンテンツの境界

静的コンテンツは誰が見ても同じ画像、CSS、JS、フォント、PDFなどです。長めのTTLを設定できます。`main.a3f9c2.css` のようなバージョンハッシュ付きのファイル名を使えば、更新時に新しい名前で古いキャッシュを回避できます。

動的コンテンツは利用者や時刻によって異なり、カート、会員ページ、管理画面、リアルタイム在庫、個人向けの推薦などが該当します。共有キャッシュへ入れると、ほかの利用者の情報が表示されるおそれがあります。

ブログ記事、商品ページ、カテゴリーページはその中間です。匿名の訪問者にはほぼ同じ情報を見せても、ログイン後には個別の表示が加わることがあります。キャッシュできるかは、個別部分をフロントエンドのJavaScriptや独立したAPIで扱える構成かによります。

### オリジンの応答ヘッダーが出発点

Cloudflareは初期設定でオリジンのキャッシュ指示を参照します。応答に `Cache-Control: private`、`no-store`、`no-cache`、`max-age=0` が含まれる、`Set-Cookie` が付く、またはリクエストがGET以外の場合、通常はキャッシュしません。`Cache-Control: public` かつ `max-age` が0より大きい場合や、`Expires` が未来を指す場合はキャッシュできます。ルールによる上書きがなければ、`max-age` と `Expires` が両方ある場合は `max-age` が優先されます。[Cloudflareの初期キャッシュ動作](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)で詳細な条件を確認できます。

オリジンがこれらの指示を返さない場合、Cloudflareは特定のステータスコードに既定のEdge Cache TTLを適用します。

| HTTPステータスコード | 既定のEdge Cache TTL |
| --- | --- |
| 200、206、301 | 120分 |
| 302、303 | 20分 |
| 404、410 | 3分 |

その他のステータスコードは初期設定ではキャッシュしません。製品の動作が変わる可能性があるため、設定前に[公式TTL表](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/#edge-ttl)を再確認しましょう。

WordPressサイトで効果が期待より小さい原因として、プラグインやホスティング環境が `Set-Cookie` を返し、共有キャッシュの条件から外れることがあります。ルールを変える前にブラウザーの開発者ツールでNetworkタブを開き、実際のResponse Headersを見るほうが効率的です。

### Cache Rulesで初期動作を変更する

Cloudflareの [Cache Rules](https://developers.cloudflare.com/cache/how-to/cache-rules/)では、URL、拡張子、Cookieなどの条件でキャッシュ対象、Edge TTL、Browser TTLを調整できます。一般的な設計は次のとおりです。

- `/wp-admin/`、`/my-account/`、`/cart/`、`/checkout/` は明確にBypass cacheとします。
- `wordpress_logged_in_*` などのログインCookieを持つリクエストはBypass cacheとします。
- `/wp-content/uploads/*` など静的ファイルのディレクトリには長めのEdge TTLを設定します。
- そのほかの匿名訪問者向けHTMLは、ページ内容、Cookie、更新手順を確認してから短いTTLのキャッシュを検討します。

**Edge TTLとBrowser TTLは分けて考えます**。前者はCloudflareのエッジでコンテンツを保持する時間で、キャッシュの削除によって再取得させられます。後者は訪問者のブラウザー内のキャッシュに影響し、取得済みのファイルは通常TTLが切れるまで使われます。HTMLのBrowser TTLを長くしすぎないようにしましょう。

### HTTPS設定が間違っていれば細かなキャッシュ設定も役立たない

SSL/TLSの暗号化モードはCloudflareとオリジンの接続方法を決めます。現在はOff、Flexible、Full、Full (strict)、Strict (SSL-Only Origin Pull)から選べます。Cloudflareは可能ならFullまたはFull (strict)を推奨し、Full (strict)ではオリジンの証明書も検証します。[SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)に各モードの条件と違いが説明されています。

Flexibleでは訪問者とCloudflareの間でHTTPSを使えても、Cloudflareとオリジンの間はHTTPです。オリジンがHTTPを自動的にHTTPSへ転送する設定なら、リダイレクトのループが発生する場合があります。オリジンに有効な証明書があるならFull (strict)が適し、Cloudflare Origin CA証明書も利用できます。[Cloudflareのリダイレクトループの調査資料](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)を参照し、オリジンの転送ルールと暗号化モードを照合してください。

### 実際のアクセスと更新頻度でキャッシュ方針を決める

最初から完璧な設定を目指す必要はありません。URLを更新頻度と個人向け表示の度合いで分けると、実行可能な方針を立てやすくなります。

| コンテンツの種類 | ページ例 | 更新頻度 | 推奨する方法 |
| --- | --- | --- | --- |
| 更新の多いページ | トップページ、カテゴリーページ、新着一覧 | 毎日から毎時 | 数分から1時間程度の短いEdge TTL。公開後に対象URLを削除 |
| 安定した内容のページ | ブログ記事、サービス紹介、会社概要 | 数週から数カ月 | 長めのEdge TTL。更新時に単一URLを削除 |
| 静的ファイル | 画像、CSS、JS、フォント | ほぼ変更なし、または改名して更新 | 1カ月以上など長いEdge TTL。ファイル名にバージョンを付ける |
| 個人向け／取引ページ | ログイン、カート、決済、会員ページ、管理画面 | リクエストごとに異なる | Bypass cacheとし、共有キャッシュを使わない |
| APIの応答 | リアルタイム在庫、検索候補 | 秒単位 | 初期設定ではキャッシュしない。安全性と整合性を確かめてから極短いTTLを検討 |

分類した後は、設定画面で保存できたかだけでなく、実際の動作を確かめます。

**キャッシュに本当にヒットしているか確認する方法**

ブラウザーの開発者ツールでNetworkタブを開き、リクエストを選んでResponse Headersの `cf-cache-status` を確認します。この値は、そのリクエストに対するCloudflareのキャッシュ判定を示します。

| 値 | 意味 | 読み取り方 |
| --- | --- | --- |
| `HIT` | Cloudflareのキャッシュから見つけて直接応答 | リソースはキャッシュから配信された |
| `MISS` | キャッシュ可能だが現在は存在せず、オリジンから応答 | 初回なら正常な場合もある。後続がHITになるかはキャッシュキー、拠点、ルール次第 |
| `EXPIRED` | 期限切れのキャッシュが見つかり、オリジンから応答 | TTLと更新頻度が適切か確認する |
| `REVALIDATED` | 条件付きリクエストで、オリジンが内容に変更なしと確認 | キャッシュの再検証が済んだ |
| `DYNAMIC` | キャッシュ照会前に対象外と判断された | キャッシュしたい場合、ファイルの種類とルールを調べる |
| `BYPASS` | 本来は対象だが、オリジンの応答または設定でキャッシュ不可になった | `Cache-Control`、`Set-Cookie` など応答ヘッダーを確認する |
| `STALE` | キャッシュは期限切れで、Cloudflareがオリジンに接続できず旧版を返した | オリジンの可用性を確認する |
| `UPDATING` | 期限切れのキャッシュをバックグラウンドで再検証中に旧版を返した | `stale-while-revalidate` による非同期更新で見られる |

[Cloudflare cache responses](https://developers.cloudflare.com/cache/concepts/cache-responses/)に各値の詳しい定義があります。テストではシークレットウィンドウを使うとログインCookieやブラウザー内キャッシュの影響を減らせます。同じURLへ複数回アクセスしても、拠点やキャッシュキーが異なれば結果は変わり得ます。コマンドでも `curl -sI https://你的網址 | grep -i cf-cache-status` と確認できます。

公開後はGoogle Search ConsoleのページエクスペリエンスとCore Web Vitalsのレポートを追い、実際の利用者データと併せて判断できます。GoogleはLCP、INP、CLSを表示速度、操作への応答、視覚的な安定性の指標としています。設定画面の変化だけでは、実際の体験が改善したとは言えません。[Google Search CentralのCore Web Vitals解説](https://developers.google.com/search/docs/appearance/core-web-vitals)を確認基準にできます。

## CDNだけに任せるべきではない状況

CDNは配信層の負担を一部減らせますが、オリジンやフロントエンドの問題は修正しません。次の三つの兆候があれば、サイトの構成を中心に調べましょう。

**兆候1：`cf-cache-status` がHITなのにページが遅い**

HITならそのリソースはCloudflareのキャッシュから返されています。それでもページが遅い場合、画像が圧縮され適切なサイズで配信されているか、外部の計測スクリプトを一度に大量に読み込んでいないか、フォントが描画を妨げていないか、CSSやJavaScriptが大きすぎないかを調べます。PageSpeed InsightsやChrome DevToolsのPerformanceパネルで読み込みを記録し、時間のかかる箇所を探せます。

**兆候2：MISSのリクエストだけTTFBが長い**

TTFBにはオリジンで応答を生成する待ち時間も含まれます。キャッシュにヒットしないリクエストのTTFBが、たとえば長期間1.5秒を超えるなら、サーバーやアプリケーションを調べるべきです。よくある原因は次のとおりです。

- インデックス不足や過剰な結合などによるデータベースの遅い照会。
- プラグインの入れすぎ、またはプラグイン間の干渉。
- 古いPHPのバージョン。
- サーバーのCPUが常時高負荷。
- メモリ不足による頻繁なswap。

オリジンのスロークエリログを調べるか、APMやQuery Monitorでページ単位の照会と実行時間を確認します。Edge TTLを伸ばすと一部のオリジンへのアクセスを減らせますが、オリジン自体の性能問題は解消できません。

**兆候3：速度よりも動作に異常がある**

ログイン直後にログアウトする、フォーム送信に失敗する、管理画面で編集内容を保存できない、A/Bテストの結果が乱れる、他人のカートが表示される。これらはキャッシュルールの誤適用で起こり得ます。まず誤ってキャッシュされた経路を特定してBypassルールへ加え、オリジンが `Cache-Control: private` とCookieを正しく返しているか調べます。

**調査の順序**

サイトに問題があるときは、次の順に確認できます。

1. 症状が表示の遅さか動作の誤りかを区別します。対処方法が異なります。
2. `cf-cache-status` を見て、エッジキャッシュとオリジンのどちらに問題があるか分けます。
3. HITでも遅ければ、フロントエンドのファイルと外部スクリプトを調べます。
4. MISSでTTFBが高ければ、サーバーの資源、プログラムの処理、データベースを調べます。
5. 動作に異常があれば、Cache RulesとオリジンのCookie／Cache-Control設定を確認します。
6. 以上を調べても改善しなければ、サーバーの性能やシステム構成の変更を検討します。

CDNはサイト全体の性能構成の外側にあります。オリジンが安定して応答し、プログラムとデータベースが正常に動いてこそ、キャッシュと近隣からの配信により予測しやすい効果を得られます。

## よくある質問

### Cloudflare CDNはWebサーバーの代わりになりますか

なりません。オリジンであるWebサーバーは元のファイルを保存し、コードを実行し、データベースにつなぎ、会員情報や注文などの書き込みを処理します。CDNはキャッシュ可能なコンテンツのコピーをエッジに保存し、有効な間だけ代理で応答します。期限が切れればオリジンから取得・検証する必要があります。オリジンが停止すると多くのリクエストはいずれ失敗します。Cloudflareが特定の状況で `STALE` と表示される旧版を返す場合はありますが、長期的な可用性の代替にはなりません。

従来のサーバー管理を減らしたいなら、Cloudflare Pages、Workers、R2などのホスティング・計算サービスを検討できます。これらはオリジンの機能自体をCloudflareのサービス上へ配置する製品で、この記事で扱うCDNのキャッシュ層とは種類が異なります。

### 小規模サイトにもCloudflare CDNは必要ですか

次の条件で判断できます。

- **訪問者の地域**：訪問者が一国に集中し、サーバーも同じ地域にあれば、高速化の幅は小さいかもしれません。地域をまたぐ訪問者や海外からのアクセスは恩恵を受けやすくなります。
- **コンテンツの種類**：画像、動画、ダウンロードファイルが多いサイトはオリジンからの転送量を減らしやすく、文字中心の小さな企業サイトでは体感差が小さい場合があります。
- **アクセス数と変動**：通常は少なくても共有などで突然アクセスが増えるサイトでは、CDNが静的コンテンツの緩衝役になります。低アクセスが続くサイトでは性能テストで優先順位を決められます。
- **運用する力**：CDNを導入するとキャッシュとルールの管理が増えます。`cf-cache-status` や公開後のキャッシュ削除に慣れていないなら、まず初期設定から始めるとよいでしょう。

キャッシュの効果が小さくても、Cloudflareの無料Universal SSL、DNS管理、基本的なDDoS対策は小規模サイトに役立ちます。最初はプロキシと初期設定のキャッシュを有効にし、独自ルールをすぐに追加せず、実際のヒット率と利用者データを見てからHTML向けのCache Rulesを検討できます。

### CDNを有効にした後、サイトの更新が表示されない場合は

現在の設定を保持したまま問題の範囲を絞り、次の順序で調べます。

1. **シークレットウィンドウで対象URLを開く**。ブラウザー内のキャッシュを除外します。そこで正常ならBrowser TTLや端末内のキャッシュが原因と考えられます。
2. **`cf-cache-status` を確認する**。`HIT` ならエッジがまだ応答可能なコピーを持っています。`MISS`、`DYNAMIC`、`BYPASS` でも古い内容なら、オリジンのページキャッシュプラグイン、Redis／Memcached、OPcacheも確認します。
3. **単一URLのキャッシュを削除する（Purge by URL）**。Cloudflareは単一ファイル／URLの削除を優先して勧めており、URL、cache-tag、ホスト名、接頭辞、Purge Everythingによる方法も提供します。[Purge cacheの資料](https://developers.cloudflare.com/cache/how-to/purge-cache/)でプランごとの対応とレート制限を確認できます。
4. **Cache RulesのEdge TTLを見直す**。頻繁に更新するページに長いTTLを設定しているなら、短くするか、公開処理に対象URLのキャッシュ削除を組み込みます。
5. **サイト全体を大きく変更した場合にDevelopment Modeで調べる**。Cloudflareのエッジキャッシュを一時的に迂回し、最大3時間後に自動終了します。既存のキャッシュは削除されません。[Development Modeの資料](https://developers.cloudflare.com/cache/reference/development-mode/)で動作を確認できます。

Purge Everythingを実行するとすべてのキャッシュを再生成するため、一時的にオリジンへのアクセスが増え、調査に使えるキャッシュ状態も失われます。更新したURLだけ削除し、静的ファイルにはバージョン付きファイル名を使い、大規模改修前にはテスト環境でルールを確認すると、内容の不一致を減らせます。

WebサイトのSEO、AI Search、計測の現状も確認したい方は、[己見室 JiKenSitu](https://jikensitu.com/) をご覧ください。

## 引用・参考リンク

- [Cloudflare Global Network](https://www.cloudflare.com/network/)：世界のデータセンター設置都市数を確認できます。
- [Cloudflare IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)：Anycast、DNSプロキシ、オリジンのIP保護方法を確認できます。
- [Default Cache Behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)：初期設定でキャッシュするリソース、応答ヘッダーの条件、Edge TTLを確認できます。
- [Cache Rules](https://developers.cloudflare.com/cache/how-to/cache-rules/)：キャッシュ対象とTTLのルール設定を確認できます。
- [Cloudflare cache responses](https://developers.cloudflare.com/cache/concepts/cache-responses/)：`cf-cache-status` の各値を確認できます。
- [SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：Cloudflareとオリジンの間の暗号化モードを確認できます。
- [Protect your origin server](https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/)：オリジンのファイアウォールとIPの許可リストに関する推奨事項を確認できます。
- [Purge cache](https://developers.cloudflare.com/cache/how-to/purge-cache/)：キャッシュの削除方法を確認できます。
- [Development Mode](https://developers.cloudflare.com/cache/reference/development-mode/)：最大3時間エッジキャッシュを迂回する動作を確認できます。
- [Google Search Central：Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals)：LCP、INP、CLSの測定方法を確認できます。
