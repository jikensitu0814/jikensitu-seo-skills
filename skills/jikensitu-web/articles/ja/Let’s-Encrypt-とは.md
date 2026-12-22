# Let’s Encrypt とは？無料 SSL 証明書の取得、更新、選び方

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/lets-encrypt-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイトが HTTPS に対応していないと、ブラウザーのアドレス欄に「安全ではない」と表示され、フォーム送信、会員ログイン、GA4 の計測データにも影響する場合があります。予算が限られる、またはサイトが多い場合、Let's Encrypt は最初に検討されることの多いサービスです。無料で設定も難しくありません。実務で起きやすいのは更新の問題です。最初の導入後は数か月何も起きず、ある日証明書が期限切れとなってサイトが開かず、Google Search Console のクロールエラーも増えます。

この記事では Let's Encrypt の仕組み、安全性と認証レベル、申請前の準備、ホスティング環境別のツール選び、期限切れを事前に見つける確認手順を説明します。

## Let's Encrypt で解決できること

Let's Encrypt は非営利団体 ISRG（Internet Security Research Group）が運営する認証局です。無料の SSL/TLS 証明書でサイトを HTTPS にできます。従来の認証局との大きな違いは、申請、確認、発行、更新を ACME（Automatic Certificate Management Environment）という仕組みで自動化できる点です。ACME クライアントを導入すれば、その後の多くの作業をプログラムに任せられます。

利用前に 3 つの特徴を知っておきましょう。

| 特徴 | 内容 | サイト管理への影響 |
| --- | --- | --- |
| 証明書の種類 | DV（Domain Validation、ドメイン認証）だけを提供 | ドメインを管理している証拠になるが、会社の情報は証明書に載らない |
| 認証方法 | 発行のたびにドメインの管理権限を示す | ドメインの向き先、DNS、サイト内のパスに誤りがあると取得・更新できない |
| 有効期間 | 現在の既定は 90 日の短期証明書で、段階的に短縮予定 | 自動更新が必要。年一回の作業とは考えられない |

Let's Encrypt は低い費用で通信を暗号化できます。その代わり、安定して動く自動化の仕組みを維持する必要があります。SEO の面では、Google は以前から HTTPS を順位決定のシグナルの一つとし、HTTP へのブラウザーの警告は離脱率やコンバージョンにも影響します。証明書の有効性を保てるかは、サイトの成果に関わります（出典：[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)、[Google Search Central：HTTPS as a ranking signal](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)）。

### Let's Encrypt は安全？無料だと機能が劣る？

安全性を考える際は、通信の暗号強度と認証レベルを分けてください。

**通信の暗号化とブラウザーの信頼**は、証明書が正しく導入され、信頼の連鎖が完全で、サーバーの TLS 設定が適切かによります。Let's Encrypt のルート証明書 ISRG Root X1 は主なブラウザーと OS で信頼されています。サイトと中間証明書を正しく導入すれば、暗号化された接続の強度は有料の DV 証明書と同じです。ブラウザーのエラーは、サーバーがサイト用の証明書だけを入れて中間証明書を欠く、TLS の版が古いなどの原因で起きることが多く、無料かどうかとは関係ありません。

**認証レベル**は、証明書がどの程度の身元情報を示すかを表します。

| 認証レベル | 確認する内容 | Let's Encrypt の提供 |
| --- | --- | --- |
| DV ドメイン認証 | 申請者がドメインを管理できる | あり |
| OV 組織認証 | ドメインに加え、組織の合法的な登録情報を確認する | なし |
| EV 拡張認証 | より厳格に組織の身元と事業を確認する | なし |

Let's Encrypt は OV や EV を発行する予定がないと明言しています。会社名を証明書に示したい、調達基準や監査要件を満たしたいなら、有料の証明書も検討します。通常の企業サイト、ブログ、コンテンツサイト、多くの EC の前面では、主に暗号化とブラウザーの信頼が必要なので DV で十分です。

無料と有料の比較では、組織認証、保証額、サポートなどの「認証範囲と追加サービス」を見ます。費用だけで安全性を判断しないでください（出典：[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)、[Chain of Trust](https://letsencrypt.org/certificates/)）。

## Let's Encrypt の申請前に、認証条件を確認する

申請失敗の多くはサイト側の設定が原因で、別のツールに変えても直りません。作業前に次を確認しましょう。

1. **ドメインが正しいサーバーへ向くか**：A レコード（IPv4）と AAAA レコード（IPv6）が現在のサーバーを指すか調べる。移転後に A だけを変え、古い AAAA が旧サーバーへ向いたままだと、IPv6 での認証に失敗する場合がある。
2. **サイトや DNS で認証できるか**：サイトのパスを使うなら外部から 80 port へ接続できる必要がある。DNS 認証には変更権限が必要で、提供者の API があるとよい。
3. **CDN とファイアウォール**：Cloudflare などの CDN や WAF、地域による遮断が認証要求を止めないか調べる。
4. **ホスティング環境**：cPanel、Plesk、DirectAdmin などの管理画面、Linux や Windows Server といった OS、Nginx、Apache、IIS などの Web サーバーを記録する。
5. **CAA レコード**：DNS に CAA があるなら `letsencrypt.org` を許可する。許可しないと認証局は発行を拒否する。

最初から、自動更新を維持できる導入方法を選びます。初回に少し時間がかかっても、数か月ごとに手動で対応するより安定します（出典：[Let's Encrypt：Getting Started](https://letsencrypt.org/getting-started/)、[CAA の説明](https://letsencrypt.org/docs/caa/)）。

### ドメイン認証の方法

申請者が本当にドメインを管理していることを示すのがドメイン認証です。Let's Encrypt が ACME クライアントにコードを渡し、クライアントが指定された場所へ置くと、Let's Encrypt は複数のネットワーク上の地点から読み取って確かめます。主な方法は 3 つです。

| 認証方法 | 動作 | 向いている場面 | 制限 |
| --- | --- | --- | --- |
| HTTP-01（サイトのパス） | `http://你的網域/.well-known/acme-challenge/` に認証用ファイルを置く | 単一サーバー、一般的なサイト | 80 port を開く。ワイルドカード証明書は申請できない |
| DNS-01（DNS） | `_acme-challenge.你的網域` の TXT を追加する | ワイルドカード、複数サーバー、内部サービス | 自動化には DNS API が望ましく、反映に時間がかかる場合がある |
| TLS-ALPN-01 | 443 port の TLS 層で認証する | 80 port を使えないリバースプロキシ | 対応クライアントが少なく、ワイルドカードは申請できない |

一般的なサイトでは HTTP-01 が最も分かりやすい方法です。80 port が遮断される、前面に複数のロードバランサーがある、外部公開しない内部システム、ワイルドカード証明書（例：`*.example.com`）が必要、といった場合は DNS-01 を使えます。

Let's Encrypt の公式資料では、ワイルドカードの認証は現在 DNS-01 だけです。自動更新には DNS 業者の API が必要ですが、API キーを Web サーバーに置くと侵入時に漏れる危険があります。`_acme-challenge` のレコードだけを変えられる最小権限にするか、CNAME で専用の DNS ゾーンへ認証レコードを委任する方法を検討してください。

失敗回数にも制限があります。同じアカウントによる同じドメインへの認証失敗は 1 時間に最大 5 回です。繰り返す場合は先に Let's Encrypt の Staging で試し、動作してから本番へ切り替えます（出典：[Challenge Types](https://letsencrypt.org/docs/challenge-types/)、[Rate Limits](https://letsencrypt.org/docs/rate-limits/)、[Staging Environment](https://letsencrypt.org/docs/staging-environment/)）。

### 環境別に導入方法を選ぶ

Let's Encrypt は特定のツールを義務づけていません。オンラインのコマンド例も、それぞれ特定の環境向けです。他人の Certbot コマンドをそのまま使うと、Nginx の設定を壊したり、自動更新のない証明書を導入したりしかねません。現在の環境から選びましょう。

| 環境 | 推奨方法 | 自動更新の担当 | 注意点 |
| --- | --- | --- | --- |
| 共有・仮想ホスティング（cPanel、Plesk、提供者の画面） | 組み込みの Let's Encrypt や AutoSSL | 提供者や管理画面の予定実行 | 先にドメインを画面へ追加し、そのサーバーへ向ける。外部 DNS なら向き先を調べる |
| Linux サーバー（VPS、クラウド） | Certbot、acme.sh、lego などの ACME クライアント、または組み込みの Caddy | systemd timer または cron | Web サーバー用の拡張や、更新後に再読み込みする設定を確認する |
| Windows Server + IIS | win-acme | Windows タスクスケジューラ | 管理者権限で実行し、タスクと実行アカウントの権限を確認する |

**ホスティング会社の管理画面による自動化**が最も簡単です。多くの場合、ドメインの追加後に証明書を自動取得・更新します。管理者はドメインの向き先と画面の状態を確かめます。共有ホスティングなら、まず SSL/TLS の項目を探し、別のツールを自分で入れる必要があるか確認してください。

**Linux の ACME クライアント**には選択肢が多くあります。EFF が保守する Certbot は Nginx と Apache によく統合されています。acme.sh は純粋な Shell スクリプトで多数の DNS 業者の API に対応し、DNS-01 に向きます。Caddy は Web サーバー自体に自動取得・更新機能があります。Linux の種類、Web サーバー、認証方法に合わせて既存の構成に合うものを選び、手順に合わせるためだけにサーバー全体を変えないでください。

**Windows IIS の win-acme**には対話式のメニューがあり、IIS のサイトへの紐付けを読み、取得した証明書を対象サイトに導入し、更新用のタスクも作ります。Cloudflare、Azure、Route53 などの DNS 認証拡張にも対応し、Windows のワイルドカード証明書にも使えます（出典：[ACME Client Implementations](https://letsencrypt.org/docs/client-options/)、[win-acme 公式サイト](https://www.win-acme.com/)、[Certbot](https://certbot.eff.org/)）。

## 手動の導入より、Let's Encrypt の更新を確実にする

Let's Encrypt の証明書は短期です。初回の取得は始まりにすぎません。自動更新、予定実行の安定性、期限前に実際の更新成功を確認することが、その後の管理の中心です。

有効期間の段階的な短縮にも注意します。Let's Encrypt が公表した日程は次のとおりです。

| 時期 | 変更 |
| --- | --- |
| 2026 年 5 月 13 日 | `tlsserver` プロファイルで 45 日の証明書の発行を開始（明示的に選ぶ必要がある） |
| 2027 年 2 月 10 日 | 既定の `classic` が 64 日となり、認可の再利用期間は 10 日へ短縮 |
| 2028 年 2 月 16 日 | `classic` が 45 日となり、認可の再利用期間は 7 時間へ短縮 |

Let's Encrypt は有効期間が約 6 日の短期証明書も提供し、高度な自動化に向いています。短いほど、予定実行の小さな失敗が早くサイト障害になります。更新を「60 日ごと」に固定していると、2027 年の短縮後には期限切れの危険があります。

対策は主に 2 つあります。

- **ARI に対応する ACME クライアントを使う**：ARI（ACME Renewal Information）は Let's Encrypt が示す更新時期の情報です。クライアントは更新すべき時点を判断でき、証明書の早期取り消しと交換が必要な場合にも対応できます。
- **ARI に未対応なら残存期間の割合に応じて更新する**：公式は有効期間の約 3 分の 2 が過ぎた時点を勧めます。90 日なら残り約 30 日、45 日なら残り約 15 日で更新し、固定日数に依存しません。

見落としがちな変更もあります。Let's Encrypt は 2025 年 6 月 4 日に期限切れ通知の Email を停止しました。それを最後の安全網にしていたサイトは、外部の証明書監視や既存の監視システムに残り日数を加える必要があります（出典：[Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45)、[Ending Support for Expiration Notification Emails](https://letsencrypt.org/2025/01/22/ending-expiration-emails)、[Expiration Notification Service Has Ended](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended)）。

### 期限切れより前に問題を見つける確認順

証明書の問題は期限切れの日に初めて見つかり、どこで失敗したかすぐ分からないことがあります。新サイト、移転、サーバー変更後に次の順で一通り確認しましょう。

1. **ドメイン認証を通せるか**：Certbot の `certbot renew --dry-run` など更新ツールの試験モードで再現する。win-acme は既存設定の試験更新をメニューで実行できる。失敗ならドメインの向き先、80 port、CDN の規則、DNS API の権限を調べる。
2. **証明書が正しいサイトに紐付くか**：Web サーバーの証明書へのパスや IIS のサイトへの紐付けが、更新ツールの実際に変える証明書か確認する。複数サイトを持つサーバーでは取り違えやすい。
3. **自動更新の予定実行を試す**：Linux では systemd timer や cron の有効化、前回の時刻と結果を見る。Windows では win-acme のタスクと実行アカウントの状態を確認する。更新後に Web サーバーを再読み込みしないと、新しい証明書は使われない。
4. **監視記録を残す**：更新ログを定期的に保存し、外部から証明書の残り期間を監視する。期限が近づいたときの通知の閾値を有効期間の約 3 分の 1 にし、対処の時間を確保する。

次の操作は正常な更新を壊しやすいものです。

| 操作 | 問題になる理由 | 推奨方法 |
| --- | --- | --- |
| 証明書をツールからエクスポートし、管理画面や別サーバーへ手動アップロード | 更新ツールは元のファイルだけを変え、手動で置いたものは変えない | ツールから直接導入するか、更新後の自動導入スクリプトを用意する |
| ACME クライアントや証明書の場所を移す | 予定実行と Web サーバーが古いパスを参照し続ける | 移動後に両方を更新し、すぐ試験更新する |
| サイト移転後も旧サーバーで更新が動く | 認証要求は新サーバーへ向かい、旧サーバーは失敗し、新サーバーには更新設定がない | 新サーバーに更新の仕組みを作り、旧サーバーの実行を止める |
| CDN や WAF の規則を加える | `/.well-known/acme-challenge/` が遮断・キャッシュされる | 認証用パスを例外にするか DNS-01 を使う |
| DNS 業者を変更する | DNS API キーが使えなくなり、DNS-01 の自動認証が止まる | API 設定を更新し、試験更新する |

サイト移転の SEO チェックリストには 301 リダイレクト、canonical、Sitemap がよくあります。「HTTPS 証明書の更新試験」も加えましょう。証明書が切れれば Googlebot も利用者も接続エラーになり、GSC にアクセスできない URL が急増する場合があります。直した後も Google の再クロールを待つ必要があります。

## よくある質問

### Let's Encrypt は商用サイトに向く？

認証レベル、チームの管理力、取引のリスクによります。「商用サイトかどうか」だけで決められません。

| 場面 | Let's Encrypt は向くか |
| --- | --- |
| 企業サイト、ブランドブログ、コンテンツマーケティング | 更新が安定していれば向く |
| EC（決済は外部の支払いページで処理） | 通常は向く。サイト全体の HTTPS と証明書の継続が重要 |
| 社内 IT や委託業者がサーバーを管理する | 向く。既存の監視に組み込める |
| 証明書に組織の身元を示し、調達・監査条件を満たす必要がある | 有料の OV/EV を検討する |
| 保証額、発行元の技術支援、特定サービスとの互換性が必要 | 有料プランを検討する |
| サーバー担当者がおらず、提供者も更新を管理しない | 先に運用責任を決めてから選ぶ |

商用サイトでは更新失敗時の責任と組織認証の必要性で選びます。無料という理由だけで Let's Encrypt を除外する必要はありません。

### 更新後もブラウザーに古い証明書が出るのはなぜ？

更新ツールの成功は、新しい証明書が発行されてサーバーに保存されたことだけを示し、サイトが使っている証拠ではありません。次の順に調べます。

1. **サイトへの紐付け**：Nginx、Apache のパス、IIS の紐付けが更新された証明書を指すか見る。Certbot では通常 `/etc/letsencrypt/live/網域/` のシンボリックリンクを使い、`archive` 内の番号付きファイルを直接使わない。
2. **完全な証明書チェーン**：中間証明書を含む全体を送っているか確かめる。Certbot の `fullchain.pem` が一例。`cert.pem` だけでは中間証明書がなく、一部の端末で信頼されない。
3. **外部に提供している設定**：Web サーバーを再読み込みしたか確認する。前面に CDN、ロードバランサー、リバースプロキシがあれば、利用者に届くのはそちらの証明書なので更新が必要。
4. **外部からの確認**：SSL Labs などの外部ツール、または `openssl s_client -connect 網域:443 -servername 網域` で実際に送る証明書の期限と信頼の連鎖を見る。ブラウザーのキャッシュを避け、シークレット画面や別端末でも試す。

よくあるのは「更新したがサービスを再読み込みしていない」ことで、次は「CDN に手動で載せた旧証明書が残る」ことです（出典：[Certbot User Guide](https://eff-certbot.readthedocs.io/en/stable/using.html)、[Qualys SSL Labs](https://www.ssllabs.com/ssltest/)）。

### 複数のサブドメインでも Let's Encrypt を使える？

使えます。主に 2 つの方法があります。

| 方法 | 例 | 認証方法 | 向く場面 |
| --- | --- | --- | --- |
| 一枚に複数名を入れる（SAN） | `example.com`、`www.example.com`、`blog.example.com` | HTTP-01 または DNS-01 | 数が固定で、各ドメインを認証できる |
| ワイルドカード証明書 | `*.example.com` | DNS-01 のみ | 数が多い、または頻繁に増える。SaaS 顧客用サブドメインなど |

利用時の制限も確認します。

- **ワイルドカードはサブドメインの 1 階層だけ**：`*.example.com` は `shop.example.com` に使えるが、`example.com` 自体と `a.shop.example.com` は含まない。ルートも必要なら同じ証明書に `example.com` を加える。
- **ワイルドカードには DNS-01 が必要**：自動更新には DNS 業者の API を使い、キーの権限を管理する。
- **一枚に入れられる名前の数には上限がある**：証明書のプロファイルによっては、最大 100 のドメイン名または IP アドレスを含められる。
- **発行頻度に制限がある**：登録ドメインごとに 7 日で新規証明書は最大 50 枚、同じ名前の組み合わせなら 7 日で最大 5 枚。サブドメインごとに個別取得すると上限に近づきやすく、複数名入りやワイルドカードを検討できる。

サブドメインの構成は SEO にも関わります。言語や商品別の正式なサイトなら、それぞれを GSC で監視し、新しいサブドメインが HTTPS なしで Google にクロールされないよう、証明書の対象と実際の公開先を揃えます（出典：[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)、[Challenge Types](https://letsencrypt.org/docs/challenge-types/)、[Rate Limits](https://letsencrypt.org/docs/rate-limits/)）。

サイトの SEO、AI Search、データ計測の状況を詳しく確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)：無料 DV、既定と短期の証明書、OV／EV、SAN とワイルドカードの規則を確認するため。
- [Let's Encrypt Challenge Types](https://letsencrypt.org/docs/challenge-types/)：HTTP-01、DNS-01、TLS-ALPN-01 の方法と制限を確認するため。
- [Let's Encrypt Rate Limits](https://letsencrypt.org/docs/rate-limits/)：認証失敗、登録ドメイン、同じ名前の組み合わせの現在の制限を確認するため。
- [Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45)：2026～2028 年の有効期間の変更と ARI の提案を確認するため。
- [Expiration Notification Service Has Ended](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended)：期限通知の Email が停止した日を確認するため。
- [Certificate Authority Authorization (CAA)](https://letsencrypt.org/docs/caa/)：CAA の用途と `letsencrypt.org` の識別値を確認するため。
- [Certbot User Guide](https://eff-certbot.readthedocs.io/en/stable/using.html)：`--dry-run`、証明書ファイル、完全な証明書チェーンの導入を確認するため。
