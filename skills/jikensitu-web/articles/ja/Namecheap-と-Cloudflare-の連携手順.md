# Namecheap と Cloudflare の連携手順、DNS を安全に切り替えドメイン管理の柔軟性を保つ

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/namecheap-cloudflare-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

Namecheap で登録したドメインに Cloudflare の CDN、キャッシュ、防御機能を使いたいとき、「ドメイン自体を Cloudflare へ移すべきか」と迷うことがあります。多くの場合、その必要はありません。登録と更新は Namecheap に残し、ネームサーバーだけを Cloudflare が示す二つへ替えれば、DNS の管理を Cloudflare へ移せます。失敗しやすいのは切り替え前の準備です。DNS レコードを一件でも漏らすと、サイトは開いても会社のメールが届かなくなることがあります。

必要性を判断し、レコードを棚卸ししてから設定し、影響の大きさに応じて問題を調べれば、停止のリスクを抑えられます。

## DNS の管理委託とドメイン移管、どちらが必要か決める

まず二つの役割を分けます。**ドメインレジストラ**（Registrar）は、ドメインの購入、更新、登録者情報の保存を扱います。**DNS ホスティング**は、「このドメインはどのサーバーへつながり、メールはどこへ届くか」への応答を管理します。別の会社に任せてもよく、Namecheap と Cloudflare の連携では、登録を Namecheap に、DNS を Cloudflare に置く方法が一般的です。

| 比較項目 | ネームサーバーだけを切り替える（DNS 管理） | レジストラを Cloudflare へ移す |
| --- | --- | --- |
| 更新と請求 | 引き続き Namecheap | Cloudflare が請求 |
| 認証コードとロック解除 | 不要 | 必要 |
| 60 日間の移管制限 | 影響なし | ICANN の規則による制限を受ける |
| 元へ戻す難しさ | ネームサーバーを旧設定へ戻す | レジストラ間の移管をやり直す |
| ネームサーバーの選択 | 後で別の DNS 事業者へ自由に変更できる | Cloudflare Registrar のドメインは Cloudflare のネームサーバーを使う必要がある |

三点を確認しましょう。

1. **今の目的は何か。** Cloudflare のプロキシ、キャッシュ、SSL、WAF だけが必要なら、DNS を委託すれば十分です。
2. **期限は近いか。** 期限が迫っているなら、先に Namecheap で更新し、移管と DNS の切り替えを同時にしないほうがよいでしょう。
3. **既存サービスは安定しているか。** サイト、メール、フォームが正常なら、一度に一つだけ変えると問題の原因を追いやすくなります。

Cloudflare の公式説明では、Cloudflare Registrar の全ドメインは同社のネームサーバーを使わなければなりません。後で別の DNS を使うにはドメインを移管する必要があります。まず DNS だけを委託すれば、将来の選択肢を残せます。（出典：[Cloudflare Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)）

### 登録は Namecheap に残し、DNS を Cloudflare へ移す場面

次の場合は DNS の切り替えから始められます。

- **CDN とキャッシュで速度を改善したい**：画像や海外からの訪問が多い、Core Web Vitals（読み込み、応答、画面の安定性を測る Google の指標）の LCP が悪い場合に、Cloudflare のプロキシで静的資源をキャッシュできます。
- **基本的な防御が必要**：悪意ある流入の遮断、元サーバーの IP の隠蔽、Cloudflare の無料 SSL 証明書を使いたい。
- **サイト移転やサーバー変更の途中**：Cloudflare 上で DNS を変更すると反映が比較的速く、複数人での管理もしやすい。
- **更新、登録情報、移管資格を今は扱いたくない**：登録から 60 日未満、登録者のメールが退職者のもの、社内の購買手続きが Namecheap の請求と結び付いているなど。

実務では、マーケティングや IT の責任者が Namecheap のアカウントを保管し、更新と登録情報を担当し、技術者や SEO 顧問が Cloudflare で DNS と性能を管理する分担があります。権限を分ければ、一方の誤操作が及ぶ範囲も小さくなります。

### ドメインを移管するなら、制限と認証情報を先に確認する

Cloudflare をレジストラにする場合にだけ、次を扱います。Cloudflare と Namecheap の公式説明に基づく内容です（2026 年 9 月に確認）。

1. **期間制限**：登録または前回の移管から 60 日を経過している必要があります。ICANN の規則です。
2. **Cloudflare 上で有効であること**：先に本記事の DNS 切り替えを終えてから移管を始めます。
3. **ドメインのロック解除**：Namecheap の Domain List で Manage を開き、「Sharing & Transfer」の Transfer Out で解除します。
4. **認証コード（EPP/Auth Code）の取得**：**登録者（Registrant）のメール**に届きます。Namecheap のログイン用とは異なる場合があるので、受信可能か先に確かめます。
5. **DNSSEC の無効化**：DNSSEC は電子署名で DNS 応答を検証します。DNS 事業者の変更前に無効にしないと名前解決できなくなることがあります。
6. **費用と日程**：Cloudflare は原価で請求し、多くの場合、移管で元の期限から一年延び、更新料がかかります。全体で最長約 10 日で、Namecheap は ICANN の移管方針に従い 5 日以内に承認できます。
7. **特別な TLD**：.uk、.ch、.es などは規則が異なり、Cloudflare が非対応のものもあります。国別ドメインは事前に対応一覧を調べます。

（出典：[Cloudflare：Transfer your domain to Cloudflare](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)、[Namecheap：How do I transfer a domain to another registrar](https://www.namecheap.com/support/knowledgebase/article.aspx/258/84/how-do-i-transfer-a-domain-to-another-registrar/)）

## 切り替え前に DNS を棚卸しし、サイトとメールの停止を防ぐ

ネームサーバーを替えると、その後のドメイン照会は Cloudflare へ向かいます。Namecheap BasicDNS、ホスティングの cPanel、ほかの DNS ゾーン（ドメインのレコードを置く領域）にある設定は効かなくなります。Namecheap も、独自のネームサーバーへ変更すると cPanel の DNS レコードは無効になり、Cloudflare 上で作り直す必要があると説明しています。（出典：[Namecheap：How to set up DNS records in a Cloudflare account](https://www.namecheap.com/support/knowledgebase/article.aspx/9607/2210/how-to-set-up-dns-records-for-your-domain-in-a-cloudflare-account/)）

切り替え前に次を終えましょう。

1. **現在の DNS の管理場所を見つける**：Namecheap の Manage の Nameservers を見ます。Namecheap BasicDNS なら Advanced DNS、ホスティングのネームサーバーなら cPanel やその管理画面に記録があります。
2. **全レコードを保存する**：種類、名前、値、TTL、優先順位を画面保存か書き出しで残し、スプレッドシートにまとめます。
3. **各レコードの用途を付ける**：サイト、www、送信・受信メール、Google Search Console の確認、広告・分析ツールの確認、外部 SaaS などに分類します。
4. **DNSSEC を確認する**：有効なら先に無効にしてから、ネームサーバーを替えます。
5. **流入が少ない時間を選ぶ**：広告のピーク、EC のキャンペーン、GSC で新しいプロパティを確認している時期は避けます。

Cloudflare はドメイン追加時に既存レコードを自動スキャンしますが、よくあるサブドメイン名を推測する方式です。`_dmarc` や `selector1._domainkey` のように名前が一定でないレコードは漏れやすくなります。必ずバックアップと一件ずつ比べ、特にルートドメイン、www、メールを確認してください。（出典：[Cloudflare：Full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）

### サイトの名前解決とプロキシの確認点

サイトの主なレコードは、IPv4 を示す A、IPv6 を示す AAAA、別のドメイン名を示す CNAME です。Cloudflare では、これらを**プロキシ（Proxied、オレンジ色の雲）**か**DNS のみ（DNS only、灰色の雲）**にできます。プロキシを有効にすると、訪問者の通信が Cloudflare を通ってからサーバーへ届き、キャッシュと防御を利用できます。

| レコードの用途 | 現在の値で確認すること | 切り替え後の確認方法 |
| --- | --- | --- |
| ルートドメイン `@`（A/AAAA） | ホスティングの IP とバックアップが一致するか。サーバー変更時は新 IP を使う | `https://你的網域` を開き、正しいサイトか見る |
| `www`（CNAME または A） | ルートドメインか、事業者指定のホスト名を指すか | `https://www.你的網域` を開き、正しい版へ転送されるか見る |
| サーバー管理画面、FTP、SSH のサブドメイン | 通常はサーバーの IP を直接指す | DNS と接続を試す |
| SaaS サイト（Shopify、Webflow など） | プラットフォーム指定の CNAME の行き先 | 管理画面でドメインの接続状態を見る |
| ドメイン確認用 CNAME | 確認サービスから渡された値 | サービスに戻って再確認する |

プロキシは次の原則で設定します。

- **通常のウェブ通信**（HTTP/HTTPS）はプロキシを使えます。
- **ウェブ以外のサービス**である FTP、SSH、メールのホスト名（`mail.你的網域` など）は DNS のみにします。プロキシはウェブ通信を扱うため、これらを有効にすると接続できません。
- **所有権確認の CNAME**と**SaaS がホストするサイト**は、Cloudflare が DNS のみを勧めています。事業者が証明書を発行するため、直接の DNS 応答を必要とする場合があります。
- 同じホスト名に複数の A/AAAA がある場合、一件でもプロキシにすると Cloudflare はすべてをプロキシとして扱います。

（出典：[Cloudflare：Proxy status](https://developers.cloudflare.com/dns/proxy-status/)）

### メールと確認用のレコードを忘れない

サイトが開かなければすぐ気付きますが、メールは顧客に指摘されるまで気付かないことがあります。次を一件ずつ調べます。

| レコードの種類 | よくある用途 | 漏れやすい理由 |
| --- | --- | --- |
| MX | Google Workspace、Microsoft 365、Zoho、ホスティングのメールなど、受信サーバーを指定 | 優先順位を移し忘れる、旧 cPanel のホスト名を指す |
| TXT（SPF） | 送信を許可するサーバーの宣言 | 複数サービスが一件にあり、コピー時に切れる |
| TXT／CNAME（DKIM） | メールの電子署名 | selector を含む名前を自動スキャンが見つけられない |
| TXT（DMARC） | 認証失敗時の方針 | `_dmarc` の名前が漏れやすい |
| TXT（ドメイン確認） | Google Search Console、Meta、Microsoft の所有権確認 | 確認後に忘れられ、切り替えで権限を失う場合がある |
| SRV | Microsoft 365 などの自動設定、通信サービス | サービス、規約、重み、ポートなど項目が多く、手入力を誤りやすい |

特に二点に注意します。

- **メールのレコードはプロキシにできない**：Cloudflare の MX と TXT は常に DNS のみです。MX が指す `mail.你的網域` などのホスト名が A レコードなら、それも DNS のみにしないと受信できません。
- **cPanel のレコードは自動で移らない**：Namecheap のホスティングに付くメールでは、元の MX と SPF が cPanel の DNS ゾーンにあり、切り替え後は Cloudflare に同じ設定を手動で作ります。

切り替え後は、外部のメール（個人の Gmail など）から会社へ送り、会社から返信します。メールの原文を開き、SPF、DKIM、DMARC が通ったか確認してください。Google Search Console のドメインプロパティも引き続き確認済みか調べます。

## Namecheap と Cloudflare の設定手順

各段階を作業、必要条件、完了の確認で示します。画面名は両社の公式文書に基づきます（2026 年 9 月に確認）。改版後は位置や名称が多少変わる可能性があります。

**段階 1：Cloudflare にドメインを追加する**

- **作業**：Cloudflare のダッシュボードで「Domains」から「Onboard a domain」を選び、ルートドメイン（例 `example.com`。www や https は付けない）を入力し、プランを選ぶ。一般のサイトは無料プランから始められる。
- **必要条件**：Cloudflare のアカウント、DNS のバックアップ、DNSSEC の無効化を終えている。
- **完了の確認**：既存 DNS のスキャンが始まり、レコードの確認画面に進む。

**段階 2：スキャンされた DNS レコードを確認する**

- **作業**：バックアップ表と一件ずつ照合し、足りないものを追加、誤った値を修正、不要なものは確認後に削除する。前述の原則でプロキシを設定する。
- **必要条件**：用途を記した完全なバックアップがある。
- **完了の確認**：ルート、www、MX、SPF、DKIM、DMARC、すべての確認用レコードが Cloudflare にあり、値が一致する。

**段階 3：Cloudflare 指定のネームサーバーを取得する**

- **作業**：レコード確認後、`xxx.ns.cloudflare.com` のような二つのネームサーバーが表示される。手入力せずコピーする。
- **必要条件**：アカウントごとに異なることがあるため、自分の画面のものを使い、記事や他人の画像から写さない。
- **完了の確認**：二つとも控え、綴りが正しい。

**段階 4：Namecheap の Custom DNS に設定して保存する**

- **作業**：Namecheap の「Domain List」で対象の「Manage」を押す。「Domain」の Nameservers で Custom DNS を選び、旧い設定を消して Cloudflare の二つを入力し、保存する。
- **必要条件**：欄には Cloudflare の二つだけを残し、Namecheap やホスティングのものと混ぜない。
- **完了の確認**：保存済みと表示され、Nameservers に Custom DNS と指定された二つが見える。

（出典：[Cloudflare：Full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)、[Namecheap：How to set up DNS records in a Cloudflare account](https://www.namecheap.com/support/knowledgebase/article.aspx/9607/2210/how-to-set-up-dns-records-for-your-domain-in-a-cloudflare-account/)、[Namecheap：Managing DNSSEC for domains pointed to Custom DNS](https://www.namecheap.com/support/knowledgebase/article.aspx/9722/2232/managing-dnssec-for-domains-pointed-to-custom-dns/)）

### Cloudflare でネームサーバーと DNS の状態を確認する

保存後すぐに世界中で変わるわけではなく、各地の DNS キャッシュが更新される**伝播期間**（Propagation）があります。Cloudflare は最長 24 時間、Namecheap は ISP のキャッシュによって 24～48 時間かかる場合もあるとしています。

伝播中には次の状態が見られます。

- **Cloudflare が「Pending Nameserver Update」と示す**：変更をまだ検出していない正常な待機状態。
- **自分には新サイト、同僚には旧サイトが見える**：各地のキャッシュ更新時期が違う。
- **モバイルの 4G では開き、会社の回線では開かない、または逆**：ISP のリゾルバーごとに更新が異なる。

次の方法で確認します。

1. [whatsmydns.net](https://www.whatsmydns.net/) で NS を調べ、各地で Cloudflare のネームサーバーが返るか見る。
2. パソコンで `nslookup -type=ns 你的網域` または `dig NS 你的網域` を実行する。
3. Cloudflare の状態が **Active** になり、有効化のメールが届くまで待つ。
4. **Active になった後で再確認する**：ルートと www のサイト、バックアップと DNS、送受信メールを試す。

完了は Cloudflare の状態と実際の応答で判断します。「24 時間たったはず」だけでは、漏れたレコードに顧客からの指摘で気付くことになります。48 時間を超えて Pending なら、ネームサーバーの綴り、旧いサーバーの混在、DNSSEC の設定を調べます。（出典：[Cloudflare：Full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）

## 切り替え後はサービスへの影響で問題に優先順位を付ける

己見室では DNS の切り替え後、「売上と利用者への影響」に沿って問題を調べます。伝播中に慌てて一件を変え、また戻すと、各地のキャッシュに複数の版が残り、正常だったものまで不安定になります。

次の順で確認します。

1. **サイトへの到達**
   - 確認：ルートと www が開き、正しいサイトの内容が出るか。
   - 原因の例：A の IP が誤り、www がない、サーバーのファイアウォールが Cloudflare の IP を止めた。
   - SEO への影響：長い停止で Googlebot にエラーが返り、GSC の「ページのインデックス登録」「クロールの統計情報」に異常が現れる。

1. **HTTPS とリダイレクト**
   - 確認：「ERR_TOO_MANY_REDIRECTS」、証明書のエラー、http→https と www の統一が一度の転送で済むか。
   - 原因の例：Cloudflare の SSL/TLS が Flexible で、元サーバーが HTTPS を強制すると無限ループになる。Cloudflare は Full または Full (strict) と、元サーバーの証明書を勧める。
   - SEO への影響：長い転送やループはクロール資源を使い、深刻なら登録されない。

1. **フォームや外部サービス**
   - 確認：問い合わせ、決済、ログイン、API、GA4 のイベントが送られるか。
   - 原因の例：確認用 CNAME がプロキシになった、外部サービスの IP 許可リストが旧設定、安全規則が Webhook を遮断した。
   - 計測への影響：GA4 のコンバージョンが突然ゼロになったら、まずフォームの送信そのものを試す。

1. **メールとほかのサブドメイン**
   - 確認：送受信、SPF/DKIM/DMARC、`mail`、`shop`、`blog` など。
   - 原因の例：MX や TXT の漏れ、メールのホスト名がプロキシになった。

各項目で同じ修正手順を守ります。

1. **バックアップと比べる**：サービスに使うレコードを探し、Cloudflare の値と照合する。
2. **誤設定か伝播中かを分ける**：whatsmydns.net で各地を見て、多くが正しければ待つ。Cloudflare の値自体が誤っている場合にだけ直す。
3. **一度に一件だけ変更し記録する**：時刻、対象、旧値、新値を書き、TTL の経過後に検証する。
4. **解決してから次へ進む**：複数を同時に変え、どれが効いたか分からなくなることを避ける。

（出典：[Cloudflare：ERR_TOO_MANY_REDIRECTS](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)）

## よくある質問

### Namecheap と Cloudflare を連携するとドメインも移管されますか

いいえ。ネームサーバーの変更は DNS の管理場所を Cloudflare に移すだけで、レジストラは Namecheap のままです。更新通知と請求も Namecheap から届きます。Domain List にドメインが残り、更新を設定できれば登録が続いていると分かります。WHOIS の「Registrar」でも現在の事業者を確認できます。期限前の更新は Namecheap で続けてください。期限が切れれば Cloudflare の設定も効かなくなります。

### サイトは正常なのにメールが使えないのはなぜですか

MX、SPF の TXT、DKIM、DMARC などを Cloudflare へ完全に移していないことが主な原因です。名前が不定の DKIM を自動スキャンが見つけられず、元の cPanel のメール記録も切り替え後には効きません。`mail.你的網域` のようなホスト名がプロキシになり、受信できない場合もあります。バックアップと一件ずつ照合して追加し、メールのホスト名を DNS のみにして、外部アカウントとの送受信と SPF、DKIM、DMARC の結果を試しましょう。

### Namecheap から Cloudflare へ移管する必要があるのはいつですか

更新、請求、DNS を一社で管理したく、移管資格も満たす場合です。登録または前回の移管から 60 日が経ち、Cloudflare 上で有効になり、ロックを解除し、登録者メールで認証コードを受け取り、DNSSEC を無効にする必要があります。移管で通常は期限が一年延び、TLD に応じた更新料がかかります。Cloudflare Registrar がすべての国別ドメインを扱うわけではなく、移管後は Cloudflare のネームサーバーを使わなければならないことも考慮します。CDN や防御だけが目的なら、Namecheap に登録を残して DNS だけ切り替えれば十分です。（出典：[Cloudflare：Transfer your domain to Cloudflare](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)、[Cloudflare Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)）

---

サイトの SEO、AI Search、データ計測の現状をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/) をご覧ください。

## 引用・参考リンク

- [Cloudflare Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)：Cloudflare Registrar のドメインに同社のネームサーバーが必要なこと、移管の待機期間、更新の規則を確認。
- [Cloudflare：Transfer your domain to Cloudflare](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)：移管の前提と full setup の要件を確認。
- [Cloudflare：Change your nameservers（Full setup）](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)：ドメイン追加、レコード確認、ネームサーバー変更を確認。
- [Cloudflare：Proxy status](https://developers.cloudflare.com/dns/proxy-status/)：DNS only と Proxied の適用範囲を確認。
- [Cloudflare：ERR_TOO_MANY_REDIRECTS](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)：Flexible SSL/TLS と元サーバーによる HTTPS 強制で起きるループを確認。
- [Namecheap：How to set up DNS records in a Cloudflare account](https://www.namecheap.com/support/knowledgebase/article.aspx/9607/2210/how-to-set-up-dns-records-for-your-domain-in-a-cloudflare-account/)：Custom DNS とレコードの再作成を確認。
