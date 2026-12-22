# DNS の CNAME とは？用途、設定方法、主な制限

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/dns-cname-ja/) · 2026-12-06 UTC · [主題參考](../../references/dns.md)

サイトに CDN を接続したり、EC プラットフォームと連携したり、ブログ用のサブドメインを追加したりするとき、サービス提供者から対象のドメイン名を示され、CNAME レコードを作るよう求められることがあります。ところが入力してもなかなか反映されない、CNAME の設定後にドメインの確認や会社のメールが使えなくなった、といった問題も起こります。仕組み、使う場面、守るべき規則を理解すれば、多くの問題は設定前に避けられます。

## DNS の CNAME はどう別名を本来のドメインへ向ける？

CNAME（Canonical Name、正規名レコード）は、あるドメイン名を別のドメイン名の別名にする記録です。指す先は別のドメイン名であり、IP アドレスは指定できません。

たとえば Shopify や Webflow で作ったサイトについて、`shop.example.com` を `stores.platform.com` に向けるよう求められたとします。設定後の DNS の解決は次のように進みます。

1. 利用者がブラウザーに `shop.example.com` を入力する。
2. DNS リゾルバーがその名前を調べ、CNAME を得て `stores.platform.com` を調べる。
3. `stores.platform.com` の A レコード（IPv4 アドレス）または AAAA レコード（IPv6 アドレス）を取得する。
4. ブラウザーが最終的な IP を使ってプラットフォームへ接続し、プラットフォームは Host ヘッダーから返す店舗サイトを判断する。

CNAME 自体は IP を保存せず、問い合わせを別の名前へ渡します。実際のアドレスは対象ドメインの A または AAAA レコードから得ます。プラットフォームがサーバーの IP を変えても、自社ドメインの A レコードを更新すれば、CNAME で接続する顧客のドメインにも反映され、顧客側の手動変更は不要です。DNS の仕様では、リゾルバーは CNAME に出会うと、指定された正規名を使い、求めるレコードの種類が得られるまで再び問い合わせます（[RFC 1034 §3.6.2](https://datatracker.ietf.org/doc/html/rfc1034#section-3.6.2)）。

### CNAME と A Record の違い

種類を選ぶときは、サービス提供者から何を渡されたかを見ます。IP アドレスなら A Record、ドメイン名なら CNAME です。主な違いを表にまとめます。

| 比較項目 | CNAME | A Record |
| --- | --- | --- |
| 指すもの | 別のドメイン名 | IPv4 アドレス（例：`203.0.113.10`） |
| 解決の手順 | 対象ドメインの A/AAAA をさらに調べる | IP を直接返す |
| IP の変更時 | 対象ドメイン側が更新し、利用者側の変更は不要 | 自分でレコードを変更する |
| ルートドメインに使えるか | DNS の仕様上は勧められず、一部の DNS 提供者がフラット化で対応する | 使える |
| 同名の別レコードと共存できるか | できない | TXT や MX などと共存できる |
| 向いている場面 | SaaS、CDN、外部のホスティングサービス | 自分のサーバー、VPS、固定 IP のサーバー |

IP を直接指定するのは、自分で管理するサーバーや VPS にサイトがあり、IP が安定している場合、または設定対象がルートドメイン（`example.com`）である場合が一般的です。別名が向くのは、CDN ノード、クラウドのロードバランサー、サイト制作プラットフォームなど、第三者がサービスを運用し、IP が変わり得る場合です。

GitHub Pages の公式説明も 2 種類に分けています。`www` サブドメインは CNAME で `<user>.github.io` へ向け、ルートドメインは GitHub が提供する 4 つの IP を A レコードに設定します（[GitHub Docs](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)）。同じサービスでも、ルートかサブドメインかで指定されるレコードは違います。

## DNS の CNAME が向くサイトの場面

CNAME が最も向くのは、サービスは他社が運営し、自分はドメイン名をつなぐだけの場合です。主な用途と設定前の確認点は次のとおりです。

| 場面 | 設定例 | 確認する対象ドメイン | サービス側の条件 |
| --- | --- | --- | --- |
| サブドメインを本体サイトへ向ける | `www.example.com` → `example.com` | 本体ドメインの A/AAAA が正しい | サーバーが `www` の Host を受け入れ、301 で URL を統一する |
| 外部プラットフォームと連携する | `shop.example.com` → 指定されたドメイン | 管理画面に表示された対象の値 | 多くは管理画面で独自ドメインを登録後、SSL 証明書が発行される |
| CDN 用ドメイン | `static.example.com` → CDN が割り当てたドメイン | CDN が資源用に作成した専用のホスト名 | CDN 側でオリジンと証明書を設定する |
| 複数サービスで設定を共有する | `blog`、`help`、`docs` を同じロードバランサーのドメインへ向ける | ロードバランサーまたはゲートウェイのホスト名 | Host に応じて各アプリへ振り分ける |
| メールマーケティングや計測用ドメイン | `click.example.com` → 配信サービスのドメイン | 配信サービスが提供するブランドリンク用ドメイン | 通常 TXT での確認と DKIM 設定も必要 |

SEO の面でも、それぞれ確認点があります。サブドメインを本体へ向ける際、`www` とそれ以外が両方開くのに 301 リダイレクトがなければ、Google Search Console（GSC）で重複ページや「適切な canonical タグが設定された代替ページ」が表示され、露出やリンクのシグナルが分かれる可能性があります。CDN ドメインを画像などの静的資源に使う場合は、キャッシュヘッダーが正しく、Googlebot が画像の URL を取得できるかを調べます。画像検索と Core Web Vitals の LCP に関わります。

複数サービスが同じ対象ドメインを使うと、CNAME の価値が特にはっきりします。基盤の移転時に対象ドメインの A レコードを一つ更新すれば、全サブドメインが切り替わり、サイト移転での更新漏れを減らせます。

### 設定前に、接続先がサイト、CDN、外部サービスのどれか判断する

レコードを作る前に、次の 3 問を確認します。

**1. 提供されたのは IP か対象ドメインか？**

- `192.0.2.1` のような数値なら A レコード、`2001:db8::1` のような IPv6 なら AAAA レコードを作る。
- `xxx.cdn-provider.net` のようなホスト名なら CNAME を作る。
- 両方示されている場合は、通常、ルートドメインに IP、サブドメインに CNAME を使う。提供者の区分に従う。

**2. ルートドメインかサブドメインか？**

- サブドメイン（`www`、`shop`、`blog`）には CNAME を直接使える。
- ルートドメイン（`example.com`）には通常 SOA、NS があり、MX、TXT もあることが多く、仕様上 CNAME を加えられない。対象ドメインだけが示された場合は、DNS 提供者の CNAME Flattening、ALIAS、ANAME などを使える。Cloudflare のフラット化では、ルートで CNAME の対象を先に解決し、問い合わせには IP を返す（[Cloudflare Docs](https://developers.cloudflare.com/dns/cname-flattening/)）。

**3. 確認用レコードも必要か？**

- 多くのプラットフォームは CNAME のほかに、ドメインの所有を証明する TXT や、SSL 証明書の確認に使う別名の CNAME（`_acme-challenge`、ランダムな文字列で始まるホスト名など）を求める。
- 確認用には通常別のホスト名を使うため、主要な CNAME と衝突しない。同じ名前に CNAME と TXT の両方を求められたら、入力欄を間違えていないか確かめる。

3 問を確認してから CNAME、A レコード、フラット化を選べば、設定途中での衝突を防げます。

## DNS の CNAME の設定方法と、反映の確認

Cloudflare、GoDaddy、Gandi、ホスティング会社の DNS 管理画面など、CNAME を追加する流れはほぼ共通です。

1. **DNS 管理画面に入る**：ドメインの DNS 設定、DNS Records、Zone の管理を開く。実際に有効な DNS サービスを編集しているか確かめる。NS が Cloudflare を指しているなら、レジストラで変更したレコードは反映されない。
2. **同名のレコードを調べる**：設定するホスト名に既存の A、AAAA、TXT、別の CNAME がないか確認する。衝突があれば用途を理解してから削除か改名を決める。
3. **種類を選ぶ**：Type で `CNAME` を選択する。
4. **Host または Name を入れる**：多くの画面ではサブドメインの部分だけを入れる。`shop.example.com` なら `shop`。完全なドメイン名を求めるサービスもあり、間違えると `shop.example.com.example.com` になる。
5. **Target、Value、Points to を入れる**：提供された `stores.platform.com` などのドメインを貼る。IP を入れず、`https://` やパスも付けない。
6. **TTL を決める**：TTL（Time To Live）は解決結果をキャッシュする秒数。公開直後や切り替え前は短めの 300 秒などにすると修正しやすい。安定後は 3600 秒や既定値へ戻せる。
7. **保存して確認する**：問い合わせツールで値を確認し、提供者の管理画面でドメインの確認や状態を調べる。

画面によって Host は Name、Hostname、ホストレコード、Target は Value、Content、Points to などと呼ばれます。提供者の設定画面の値を対応する欄に入れてください。Cloudflare ではオレンジ色の雲を示す代理（Proxy）スイッチにも注意します。第三者のサービスが CNAME の対象を直接確認しないとドメイン確認や証明書の発行ができない場合は、先に DNS only にします。

### 設定後に CNAME を調べる方法

DNS の問い合わせで返った対象が、提供者の指定した値と一致するかを見るのが最も直接的です。

| ツール | コマンドや使い方 | 環境 |
| --- | --- | --- |
| dig | `dig shop.example.com CNAME +short` | macOS、Linux |
| nslookup | `nslookup -type=CNAME shop.example.com` | Windows、macOS、Linux |
| PowerShell | `Resolve-DnsName shop.example.com -Type CNAME` | Windows |
| オンラインツール | Google Admin Toolbox Dig、DNSChecker など | ブラウザーがあれば利用可能 |

手元や ISP のキャッシュを避けるなら、`dig @8.8.8.8 shop.example.com CNAME` などで公開 DNS を指定するか、ドメインの権威 DNS サーバーを直接調べます。Google の [Admin Toolbox Dig](https://toolbox.googleapps.com/apps/dig/)はウェブでレコードの種類を選べ、コマンドに慣れていない人も使えます。

問い合わせの結果とサイトの表示が違う場合、次の表で問題の層を分けられます。

| 観察したこと | 考えられる原因 | 最初に確認すること |
| --- | --- | --- |
| 権威 DNS にはあるが公開 DNS にはない、または古い値 | 古いレコードの TTL がまだ切れていない | 旧レコードの TTL を見てキャッシュが切れるまで待つ |
| コマンドの結果は正しいがブラウザーは旧サイトを表示 | ブラウザーや OS の DNS キャッシュ | シークレット画面や別の回線を試す。Windows なら `ipconfig /flushdns` |
| DNS は正しいがプラットフォームの 404 や「ドメインがない」と表示 | サービス側で独自ドメインをまだ紐付けていない | 管理画面でドメインの登録と確認が済んだか |
| DNS は正しいが証明書エラーが出る | SSL 証明書が未発行か、CDN の代理が確認を妨げる | プラットフォームの証明書状態と、Cloudflare の代理を一時停止すべきか |
| CNAME がまったく返らない | 違う DNS サービスに登録したか Host 欄を誤った | 現在の NS と、Host にドメインを重複して付けていないか |

特に誤解されやすいのが 3 番目です。DNS はすでに反映され、サービス側の紐付けが終わっていないだけです。問い合わせで正しい値が返れば、DNS を何度も変えず、次にプラットフォームのドメイン状態を見ましょう。

## DNS の CNAME の制限とエラーの調べ方

CNAME は便利ですが、DNS の仕様には明確な制限があります。違反すると設定できないだけでなく、サイト、ドメイン確認、会社のメールが衝突することもあります。

**CNAME は IP を直接指せない**

CNAME の値はドメイン名でなければなりません。`203.0.113.10` を入れると多くの画面は保存を拒否し、保存できてもリゾルバーは存在しない名前として扱います。IP には A または AAAA を使います。

**同じ名前に別のレコードを置けない**

[RFC 2181 §10.1](https://datatracker.ietf.org/doc/html/rfc2181#section-10.1)では、名前に CNAME がある場合、A、AAAA、TXT、MX などの一般的なレコードを同じ名前に置けません（DNSSEC 関連を除く）。CNAME は、その名前のデータを別の場所で探す意味なので、同名の他レコードと矛盾するためです。よくある衝突は次のとおりです。

- `www` に A レコードがある状態で、さらに `www` の CNAME を作るとエラーになる。
- `shop` の CNAME をプラットフォームに向け、同じ `shop` に Google Search Console 確認用の TXT を置くことはできない。この場合、GSC のドメインプロパティ確認で TXT をルートドメインに置くか、HTML ファイルまたは HTML タグで確認する。
- ルートドメインの CNAME は必須の SOA、NS と衝突し、MX も機能しなくなって会社のメールが届かない可能性がある。

**MX、NS の対象は CNAME にしない**

[RFC 2181 §10.3](https://datatracker.ietf.org/doc/html/rfc2181#section-10.3)では、NS の値や MX に記すメールホスト名を別名にしてはならないと明確に定めています。DNS 応答の追加欄がアドレス情報を返すとき CNAME を処理しないため、メールサーバーはさらに問い合わせが必要となり、失敗するシステムもあります。MX は Google Workspace や Microsoft 365 が示す、A/AAAA を持つホスト名へ向けます。

サイト、確認手続き、メールの設定が突然おかしくなった場合は、問題の名前にどの種類のレコードがあるか、MX と NS の対象が別名でないか、ルートに誤って CNAME がないかの順に確認します。

### CNAME の連鎖と誤った対象を避ける理由

CNAME の連鎖とは、対象がさらに CNAME である状態です。たとえば `a.example.com` → `b.example.com` → `c.cdn.net` → 最後に A レコードという流れです。リゾルバーは順にたどれますが、層が増えるごとに問い合わせも増え、どこかの DNS が遅い、または停止すると全体に影響します。複数の提供者をまたげば調査も難しくなります。RFC 1034 は CNAME のループをエラーとすることも求めています（[RFC 1034 §3.6.2](https://datatracker.ietf.org/doc/html/rfc1034#section-3.6.2)）。A が B を指し、B が A を指す設定は解決に失敗します。

誤った対象の方がさらによくある問題です。

- **つづりの間違い**：ドメインの一文字が足りない、空白がある場合、NXDOMAIN（存在しないドメイン）が返り、サイトが開かなくなる。
- **末尾の点の扱い**：一部の Zone ファイル形式の画面では、末尾に `.` がないと自分のドメインを追加し、`stores.platform.com.example.com` になってしまう。
- **宙ぶらりんの CNAME（Dangling CNAME）**：サービスを停止したのに DNS の CNAME が残る。サイトが開かないだけでなく、第三者が同じプラットフォームで対象名を登録し、サブドメインを乗っ取る可能性がある（[Microsoft Learn](https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover)）。乗っ取られた先にスパムが現れれば、ブランドドメインの信頼性にも影響し得る。

解決が異常な場合は、まず 3 点を照合します。

1. **最終的な対象ドメイン**：`dig shop.example.com +trace` または `+short` を付けない `dig` で全経路を調べ、A/AAAA のあるホストで終わるか見る。提供者の画面の値と一文字ずつ比べる。
2. **同名の既存レコード**：A、TXT、重複した CNAME が残っていないか確認する。
3. **提供者の設定説明**：CNAME は一段だけ、または指定ドメインへ直接向ける必要があり、自分の中継ドメインを使えない場合もある。

定期的に DNS を点検し、停止済みのサービスの CNAME を削除します。移転やプラットフォーム変更の後にも旧レコードを片付ければ、解決失敗とサブドメイン乗っ取りのリスクをともに下げられます。

## よくある質問

### CNAME の設定方法は？

1. 現在そのドメインで有効な DNS の管理画面にログインする。
2. 設定するホスト名を探し、同名の A、AAAA、TXT、他の CNAME がないか確認する。
3. レコードを追加し、種類に CNAME を選ぶ。
4. Host または Name に `www`、`shop` などのサブドメインを入れ、Target または Value に提供者の対象ドメインを入れる。
5. TTL を設定し、公開直後なら 300 秒などにして保存する。
6. `dig` または `nslookup` で値を確かめ、提供者の管理画面でドメイン確認を終える。

同名レコードとの衝突は、設定失敗の主な原因です。作る前の確認で調査の時間を節約できます。

### CNAME を調べる方法は？

macOS や Linux は `dig www.example.com CNAME +short`、Windows は `nslookup -type=CNAME www.example.com` または PowerShell の `Resolve-DnsName www.example.com -Type CNAME` を使えます。コマンドを開きたくないなら Google Admin Toolbox Dig などのオンラインツールもあります。返ったドメインを提供者の Target と一文字ずつ比べ、つづりとサブドメインの階層が一致するか確認します。値が正しいのにサイトが開かない場合は、キャッシュやサービス側の紐付けが原因で、DNS 自体は正常なことが多いものです。

### DNS の A Record とは？

A Record（Address Record）は、ドメイン名を IPv4 アドレスへ直接対応させる DNS レコードです。たとえば `example.com` を `203.0.113.10` へ向けます。固定 IP を示された場合、自分で管理するサーバーにサイトがある場合、ルートドメインを設定する場合は A Record を使います。対象ドメインを示され、提供者が IP を管理する場合、サブドメインには CNAME を使います。IPv6 には AAAA レコードを使います。

サイトの SEO、AI Search、データ計測の状況を詳しく確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [RFC 1034 §3.6.2](https://datatracker.ietf.org/doc/html/rfc1034#section-3.6.2)：CNAME の対象への再問い合わせとループのエラー処理を確認するため。
- [RFC 2181 §10.1](https://datatracker.ietf.org/doc/html/rfc2181#section-10.1)：CNAME と同名の他レコードが共存できないことを確認するため。
- [RFC 2181 §10.3](https://datatracker.ietf.org/doc/html/rfc2181#section-10.3)：MX、NS の対象を CNAME にできない規則を確認するため。
- [Cloudflare CNAME flattening 資料](https://developers.cloudflare.com/dns/cname-flattening/)：ルートドメインの CNAME フラット化の仕組みを確認するため。
- [GitHub Pages の独自ドメイン資料](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)：GitHub Pages でのルートとサブドメインの設定方法を確認するため。
- [Microsoft Learn：サブドメインの乗っ取り](https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover)：残った DNS レコードが乗っ取られるリスクを確認するため。
