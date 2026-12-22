# Cloudflareとは？サイトの高速化からセキュリティ対策まで理解する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイト公開後、海外からの表示が国内より遅い、不審なアクセスが急増して負荷がかかる、DNSの切り替え後に設定漏れが見つかる、検索に出ているページが時々接続タイムアウトになる、といった悩みを抱える運営者は少なくありません。一見別々の問題も、サイトの前段にあるサービスでまとめて対処できる場合があります。Cloudflareはよく使われる選択肢の一つです。SEOの技術面を点検する視点から、その役割、できること、導入前後に見落としやすい点を説明します。

## Cloudflareはサイトとサーバーの間で何をする？

Cloudflareは訪問者のブラウザーとサイトのサーバーの間にあり、サイトへの通信が通る中間層です。利用者がURLを入力したり、検索エンジンやAIサービスがページにアクセスしたりすると、プロキシ対象のHTTP/HTTPSリクエストはまずCloudflareの拠点へ送られます。そこでは設定に応じてキャッシュを返し、セキュリティルールを適用し、あるいは元のサーバーにリクエストを転送します。[CloudflareのProxy Statusの文書](https://developers.cloudflare.com/dns/proxy-status/)によると、このプロキシ設定によってキャッシュ、WAF、リダイレクトルールをサイトの通信に適用できます。読者が感じる読み込み速度や接続の安定性、攻撃時の動作にこの層が関わります。

導入を検討するサイトには、次のような状況がよくあります。

1. 訪問者が複数の国に分布しているが、元のサーバーは1地域にしかなく、遠隔地での表示が明らかに遅い。
2. 異常なアクセスやボットの巡回を受け、サーバーの負荷が一時的に限界を超えた。
3. SEOの作業でリダイレクト、Header、SSL、キャッシュ、Core Web Vitalsなどを改善する必要があり、設定をまとめられる場所がほしい。
4. 予算が限られる小規模サイトで、まず無料プランにDNS、証明書、基本的な防御をまとめたい。

共通するのは、ページでの読者の体験と検索エンジンによるクロールの効率が、この層の設定に左右され得ることです。

Cloudflareはパフォーマンス、セキュリティ、ドメインの名前解決をまとめて扱えるため、技術診断ではサービスが有効かどうかだけでなく、各設定がサイトの要件に合っているか確認する必要があります。

## Cloudflareの3つの主要機能はサイト体験にどう影響する？

導入する価値や有効にすべき機能を判断するには、パフォーマンス、セキュリティ、ドメインの名前解決という3層で考えます。解決する問題はそれぞれ異なり、ページが速く開くか、攻撃で止まらないか、URLを入力した後に正しいサーバーへ接続できるかに対応します。

### CDNキャッシュはコンテンツの配信距離をどう短くする？

CDNはContent Delivery Networkの略で、簡単に言えばサイトの静的な資源を訪問者に近い拠点に置く仕組みです。Cloudflareのキャッシュは、よくアクセスされる画像、動画、ページ内容のコピーを分散したデータセンターに置き、元のサーバーの負荷を減らして性能を改善します。キャッシュルールでは、どの資源をどのくらい保存するかを指定できます（[Cloudflare Cacheの文書](https://developers.cloudflare.com/cache/)）。近くの訪問者が同じ資源を再び開けば、毎回元のサーバーに取りに行かずに拠点から返せます。サーバーの応答や実際の読み込みに影響し、[Core Web Vitals](https://web.dev/articles/vitals)のLCP改善につながる場合があります。TTFBも読み込み速度の診断でよく併せて確認する指標です。

SEOにおけるCDNの価値には、元のサーバーへの反復的な負荷を減らすこともあります。クローラーと人間が同じページへ大量にアクセスすると、中間層が応答しなければ、ピーク時にサーバーが遅くなり、タイムアウトする可能性があります。その兆候はGoogle Search Consoleのクロール統計やサーバーログに表れます。記事へのアクセスが増えてもサーバーの性能をすぐに上げられない場合、CDNキャッシュでハードウェアの増強を先延ばしにできることがあります。

キャッシュの効果は自動的に最大になるわけではありません。レスポンスのCache-Controlヘッダーがno-storeになっている、各ページが利用者ごとにパーソナライズされている、あるいは適した資源にCache RulesでTTLを設定していない場合、拠点に再利用できるコピーがなく、キャッシュヒット率は低くなります。Cloudflare管理画面の[Cache Analytics](https://developers.cloudflare.com/cache/performance-review/cache-analytics/)でヒット率を確認し、サイト内で本当にキャッシュすべき資源の種類に合わせてルールを調整しましょう。

### DDoS対策とWAFはそれぞれどんなリスクを防ぐ？

セキュリティに関してCloudflareでよく挙げられるのが、DDoS対策とWAFです。守る対象は異なります。

DDoS（分散型サービス妨害攻撃）は大量の通信でサイトの資源を使い尽くし、正規の訪問者を接続できなくします。Cloudflareによると、そのDDoSシステムはレイヤー3／4とレイヤー7の攻撃を自動検知・緩和し、標準のDDoS対策はすべてのプランで利用できます（[Cloudflare DDoS Protectionの文書](https://developers.cloudflare.com/ddos-protection/)）。データセンターが1か所だけの自社運営サイトでも、プロキシ対象の通信をCloudflareのネットワークで先に選別してから元のサーバーへ送れます。

WAF（Web Application Firewall）は、SQLインジェクション、XSS、パストラバーサル、既知の脆弱性の悪用、悪意あるボットによるログインページの試行など、アプリケーション層への攻撃を扱います。通信量が少なくても、1回の成功で情報漏えいや管理画面の乗っ取りにつながる場合があります。WAFはルールを使ってWebやAPIへのリクエストを検査し、マネージドルールセットで一般的な攻撃や既知の脆弱性に対応できます（[Cloudflare WAFの文書](https://developers.cloudflare.com/waf/)）。

DDoS対策とWAFは一般的な攻撃の影響を減らせますが、すべての攻撃を防ぐ保証はありません。元のサーバーの脆弱性修正、管理画面の強いパスワード、バックアップの代わりにもなりません。追加の防御層として考えるのが現実的です。

### 権威DNSの管理とパブリックDNSを混同してはいけない理由

CloudflareのDNSには、混同されやすい2つのサービスがあります。ドメイン所有者がレコードを管理する権威DNSのホスティングと、一般の端末がドメインを調べる際に使う1.1.1.1などのパブリックDNSです。利用者、設定する場所、影響する範囲が違います。

権威DNSの利用者はドメイン所有者です。Cloudflareの管理画面でA、AAAA、CNAME、MX、TXTなどのレコードを管理し、指定されたネームサーバーへドメインを委任します。権威ネームサーバーにはドメインの実際のレコードが保存され、再帰リゾルバーが回答を問い合わせます（[Cloudflareの権威ネームサーバーに関する説明](https://developers.cloudflare.com/1.1.1.1/upstream-resolution/)）。サイトやメールが正しく見つかるかに直結します。

一方、パブリックDNSを利用するのはパソコン、スマートフォン、ルーターなどのネットワーク端末で、設定するのはドメイン側ではなく端末側です。パソコンのDNSを1.1.1.1にすれば、自分がウェブを閲覧するときにCloudflareの再帰的な名前解決を使うことになります。自分のドメインの権威DNSを提供する事業者は変わりません（[Cloudflare 1.1.1.1の文書](https://developers.cloudflare.com/1.1.1.1/)）。

よくある誤解は、運営者がパソコンに1.1.1.1を設定し、サイトもCloudflareに接続したと思うことです。実際のネームサーバーはレジストラや元のホスティング事業者のままかもしれません。SEOの技術点検では、ドメインの権威DNSを誰が管理し、端末の名前解決にどのDNSを使うかを別々に確認します。

## Cloudflare導入前にDNS、プロキシ、サービスの範囲を確認する

Cloudflareを導入すると決めた後も、いきなりネームサーバーを変更するより、現状を調べて切り替え順序を決めるほうが安全です。まず、レジストラへのログイン権限、現在のDNSレコードの一覧、既存のネームサーバー設定、プロキシを通す必要があるWeb通信を確認します。

最初に、ドメインのすべてのDNSレコードをA、AAAA、CNAME、MX、TXT、SRVなども含めてエクスポートし、各レコードの用途を確かめます。サイト本体、管理画面、メール、SPF/DKIMの認証、第三者サービスの確認用TXTなどです。CloudflareではBIND形式でDNSレコードをエクスポートできます（[DNSのインポート・エクスポート文書](https://developers.cloudflare.com/dns/manage-dns-records/how-to/import-and-export/)）。レコードを見落としたままネームサーバーをCloudflareへ切り替えると、メールが届かない、認証に失敗する、サブドメインが開かないといった問題が起きやすくなります。

次に、どのレコードをCloudflareのプロキシに通すか（オレンジの雲）、どれをDNS onlyにするか（灰色の雲）決めます。CDNの有効性、SSL証明書の発行方法、WAFルールの適用に直接関わります。Cloudflareでプロキシを有効にできるのはA、AAAA、CNAMEのレコードだけで、Web通信を提供するものはProxiedを勧めています。MX、TXTなどはDNS onlyです（[Proxy Statusの文書](https://developers.cloudflare.com/dns/proxy-status/)）。メール、SSH、Cloudflareが対応しないHTTP/HTTPS以外のサービスには、用途に応じてDNS onlyまたは適切な製品を使います。

3つ目はサービスの範囲です。Cloudflareは拠点でのキャッシュ、防御、SSLの終端を担えますが、元のサーバーは引き続き正常に動く必要があります。サーバーでIP許可リストを使う場合は、[CloudflareのIPアドレス範囲](https://www.cloudflare.com/ips/)に従って許可します。レート制限やログ分析では、訪問者のIPを[CF-Connecting-IP](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-connecting-ip)など信頼できる転送ヘッダーから取得しなければ、Cloudflareの拠点のIPしか記録されない場合があります。

### プロキシを有効にすべきでないDNSレコードは？

CloudflareのプロキシはWeb通信のためのもので、すべてのレコードをオレンジの雲にするわけではありません。用途別に分け、次の表を目安にDNS onlyのままにすべきか判断します。

| レコードの種類 | 主な用途 | 推奨するプロキシ状態 | 説明 |
| --- | --- | --- | --- |
| A / AAAA（Webサーバー） | トップページ、ブログ、サブドメインのページ | Proxied | Web通信をプロキシに通してCDNやWAFを適用する |
| A / AAAA（mail、smtp、imap） | メールの送受信サーバー | DNS only | メールの通信は通常のHTTP/HTTPSプロキシを通らない |
| MX | メールサーバーへのルーティング | DNS only | MX自体はプロキシにできず、転送先のメールサーバーもDNS onlyにする |
| TXT（SPF、DKIM、DMARC、サイト確認） | メール認証、第三者サービスの所有権確認 | 対象外（テキストレコード） | プロキシの有無は適用されないが、内容をすべて保持する |
| CNAME（第三者サービス） | CDNや確認用サブドメインなど | サービスの規定による | Web通信を提供するならプロキシ可能。確認用なら通常DNS only |
| 特殊なポート番号のAレコード | SSH、ゲームサーバー、データベース接続 | DNS onlyまたは適切な製品を使用 | 通常のプロキシが対応するのは指定されたHTTP/HTTPSポートのみ（[対応ポート一覧](https://developers.cloudflare.com/fundamentals/reference/network-ports/)） |

MXは特に間違いやすいレコードです。MX自体はプロキシされません。MXが指すメールサーバー名がAまたはCNAMEレコードなら、そのサーバーをDNS onlyに保ち、送信元が実際のメールサーバーのアドレスを得られるようにします。CloudflareもMXやTXTなどはDNS onlyと明記しています（[Proxy Statusの文書](https://developers.cloudflare.com/dns/proxy-status/)）。

実際には、レジストラからのエクスポートとCloudflareの公式文書に一つずつ照らして、各レコードの状態がサービスの種類に合うか確認しましょう。ネームサーバーを変更する前には、元のレコードのスクリーンショットやエクスポートファイルを残し、問題時に素早く戻せるようにします。

### 無料プランでまず対応できること

Cloudflareには初心者向けサイトが使える無料プランがあり、多くの個人サイト、ブログ、中小企業のホームページはそこから始められます。現在の公式文書によると、無料プランでは権威DNS、Cache/CDN、自動DDoS対策を使えます。WAFにはFree Managed Rulesetがあり、Workersには独立した無料枠と利用制限があります（[プランページ](https://www.cloudflare.com/plans/)、[WAF Managed Rulesの文書](https://developers.cloudflare.com/waf/managed-rules/)）。小規模サイトがDNS、キャッシュ、基本的な防御を整えるには十分な出発点です。

有料プランへ上げる必要があるかは、次の実務上の問いで考えられます。

1. 特定のパスに合わせたCache Rules、Image Optimization、ログの長期保存など、細かなキャッシュやルールが必要か。
2. より充実したWAFルールセット、Bot Management、高度なRate Limitingルール、ECサイトへの危険な通信への対応など、セキュリティ要件が高まっているか。
3. SLAやより速い技術サポートが必要か。商業サイトや大規模メディアでは重要になる。

Cloudflareのプラン内容、料金、制限は随時変わります。有効にする機能を決める前に、[Cloudflareの公式プランページ](https://www.cloudflare.com/plans/)の最新版、特に無料プランのセキュリティ、Bot、キャッシュルールの枠を確認しましょう。SEOコンサルタントの視点では、まず無料プランでDNS、CDN、基本的な防御を整え、サイトの成長に応じて有料プランを検討するのが堅実です。

## よくある質問

### Cloudflareは無料？

Cloudflareには無料プランがあります。初心者向けサイト、個人ブログ、中小規模のサイトに適し、DNS管理、Cache/CDN、DDoS対策、無料のWAFマネージドルールセットなどに対応します。有料のPro、Business、Enterpriseプランでは、ルール、性能機能、Bot管理、サポートの選択肢が異なります。実際の機能、制限、利用枠、有料機能は更新されるため、Cloudflareの[公式プランページ](https://www.cloudflare.com/plans/)と[WAFのプラン別対応文書](https://developers.cloudflare.com/waf/managed-rules/)を確認してください。

### Cloudflareの使い方は？

基本的にはCloudflareでアカウントを作成し、管理するドメインを追加します。Cloudflareが既存のDNSレコードをスキャンするので、レジストラの元の一覧と比較し、A、CNAME、MX、TXTなどを正しく読み取れているか確かめます。続いて、レコードごとにプロキシを有効にするか決め、利用プランを選びます。最後にレジストラの管理画面で、Cloudflareが指定する2つのネームサーバーへ変更します。切り替え前には元のDNSレコードとネームサーバー設定をすべて保存し、漏れがあっても戻せるようにしましょう。

### Cloudflareに問題が起きると、なぜサイトも使えなくなる？

CDN、DNS、SSL、通信の入口をCloudflareに任せていると、そのサービスの障害がサイトへの接続、ログイン、資源の読み込みに同時に影響する可能性があります。Cloudflareは2025年11月の障害と復旧過程を公開しています（[公式の事後報告](https://blog.cloudflare.com/18-november-2025-outage/)）。一元管理で運用の手間は減るものの、上流サービスが止まるとサイト側でできることは限られます。

過度に心配する必要はありませんが、事業におけるサイトの重要性に応じて準備できます。

1. DNSレコードのバックアップを定期的にエクスポートして保管する。
2. Cloudflareがなくても元のサーバーへ直接アクセスできるか確認し、その場合のセキュリティへの影響を評価する。
3. 重要な業務には外部の稼働監視を追加する。
4. 許容できる停止時間を事前に決める。

非常に高い可用性が必要なら、複数のCDNや複数ドメインの戦略も検討できます。ただし運用と費用の負担が増えるため、流入規模や事業上のリスクが一定以上になってから導入するのが適しています。

サイトのSEO、AI Search、データ計測の現状をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [Cloudflare Proxy Status](https://developers.cloudflare.com/dns/proxy-status/)：プロキシを設定できるDNSレコード、オレンジの雲、DNS onlyの動作を確認する資料。
- [Cloudflare Cache](https://developers.cloudflare.com/cache/)：CDNキャッシュ、Cache Rules、各プランでの利用可否を確認する資料。
- [Cloudflare DDoS Protection](https://developers.cloudflare.com/ddos-protection/)：DDoS対策のレイヤーとプランでの利用可否を確認する資料。
- [Cloudflare WAF](https://developers.cloudflare.com/waf/)：WAFによるリクエストの検査とFree Managed Rulesetを確認する資料。
- [Cloudflare 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/)：パブリックな再帰DNSと権威DNSの違いを確認する資料。
- [Cloudflare Network Ports](https://developers.cloudflare.com/fundamentals/reference/network-ports/)：通常のプロキシが対応するHTTP/HTTPSポートを確認する資料。
- [Cloudflare Plans](https://www.cloudflare.com/plans/)：最新のプランと利用枠を確認する資料。
