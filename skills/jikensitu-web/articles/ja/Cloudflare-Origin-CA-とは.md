# Cloudflare Origin CA とは？設定から検証までの実践ガイド

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-origin-ca-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイトを Cloudflare に接続し、ブラウザのアドレス欄に鍵のマークが出ると、HTTPS の設定は終わったと思いがちです。しかし、そのマークが示すのは「利用者から Cloudflare」までの暗号化だけです。Cloudflare からサーバーへ戻る通信は、まだ平文の HTTP かもしれず、検証されていない自己署名証明書を使っているかもしれません。Cloudflare Origin CA が扱うのはこの区間です。ここでは用途と適した場面を説明し、証明書の作成、設置、オリジンが実際に守られているかの確認を順に進めます。

サイトを新しいサーバーへ移してから 526 エラーが出る、SSL モードを変えるとリダイレクトが繰り返される、サーバーの IP を直接入力すると Cloudflare を通らずにサイトが開く、といった問題がよくあります。多くはオリジンの証明書、暗号化モード、プロキシ設定が関係しています。順番に確認すれば原因を探せます。

## Cloudflare Origin CA がオリジン サーバーを守る仕組み

Cloudflare Origin CA は、Cloudflare が運営する認証局（CA、デジタル証明書を発行する組織）です。発行した証明書をオリジン サーバーに設置し、Cloudflare のエッジ（世界各地にあり、利用者のリクエストを直接受ける拠点）とオリジンの間の通信を暗号化します。

Cloudflare を経由するサイトの通信は、実際には 2 区間に分かれます。

| 通信の区間 | 使用する証明書 | 検証する側 |
| --- | --- | --- |
| 利用者のブラウザ → Cloudflare のエッジ | Universal SSL など Cloudflare のエッジ証明書 | ブラウザ |
| Cloudflare のエッジ → オリジン サーバー | オリジンに設置した証明書。Origin CA を使える | Cloudflare |

Origin CA の証明書が守るのは 2 番目の区間だけです。そのため DNS レコードで Proxy（オレンジの雲）を有効にし、通信を必ず Cloudflare に通す必要があります。ブラウザは Origin CA のルート証明書を信頼しません。Cloudflare を一時停止したり Proxy を切ったりして利用者がオリジンへ直接接続すると、信頼されないという警告が出ます。ブラウザが直接信頼する公開証明書の代わりにはできません。Cloudflare の公式文書も、Origin CA は Proxy が有効なレコードでだけ使え、Full (strict) モードを推奨すると明記しています。（出典：[Cloudflare origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)）

### Origin CA に向いている場面と向いていない場面

判断の要点は、サイトの通信が長期にわたってすべて Cloudflare Proxy を経由するかです。

**向いている場面：**

- **サイト全体を Cloudflare でプロキシしている**：企業サイト、WordPress ブログ、EC の画面など、公開するホスト名はすべてオレンジの雲を有効にし、近いうちに切る予定がない場合。
- **オリジン側の証明書更新を減らしたい**：ホスト事業者が Let's Encrypt の自動更新に対応しない、または手動更新を忘れてサイトでエラーが出がちな場合。長期間使える Origin CA で管理の負担を大きく減らせます。
- **オリジンに複数のサブドメインがある**：Origin CA 証明書 1 枚に最大 200 のホスト名（SAN）を載せられ、`*.example.com` のようなワイルドカードにも対応します。
- **Flexible から Full (strict) に上げたい**：オリジンに HTTPS がなく、Cloudflare との通信も少ない費用で暗号化・検証したい場合。

**向いていない、または公開証明書が必要な場合：**

- **利用者やシステムがオリジンに直接接続する**：提携先の API がサーバー IP やプロキシされていないサブドメインへ直接接続する場合など。
- **Proxy を停止する可能性がある**：調査時によく灰色の雲へ切り替える、Cloudflare からの移転を考えている、メールや FTP のため一部のレコードを DNS only にする必要がある場合。
- **同じサーバーの証明書を他の CDN やロード バランサーも検証する**：Cloudflare の非公開ルート証明書を信頼するとは限りません。
- **IP アドレスを証明書の名前にしたい**：Origin CA では IP を SAN に追加できません。

調査のため灰色の雲に切り替えることがあるなら、オリジンには Let's Encrypt などの公開信頼証明書も残すか、切り替え前に利用者へ警告が出ないかを評価してください。

### Origin CA と公開証明書の違い

Origin CA を最長 15 年有効にできるのは、検証するのが Cloudflare だけで、用途が限られるためです。すべてのブラウザに信頼される公開証明書には、より厳しい規則があります。

| 比較項目 | Cloudflare Origin CA 証明書 | 公開信頼証明書（Let's Encrypt、商用 CA など） |
| --- | --- | --- |
| 信頼する側 | Cloudflare のみ | 主なブラウザと OS |
| 保護する通信 | Cloudflare のエッジからオリジン | 証明書を設置したサーバーへのあらゆるクライアント通信 |
| 有効期間 | 作成時に選択し、最長 15 年 | CA/Browser Forum の規則で段階的に短縮。2026 年 3 月 15 日から最長 200 日、2027 年は 100 日、2029 年は 47 日 |
| 管理方法 | Cloudflare の管理画面、API、Kubernetes issuer で作成し、満了までの対応は少ない | 通常は ACME で自動更新するか、定期的に手動交換する |
| Proxy 停止後 | ブラウザが信頼しないと表示する | 引き続き正常に利用できる |
| 費用 | 無料 | Let's Encrypt は無料、商用証明書は種類ごとの料金 |

公開証明書の期間が短くなるなか、自動更新できないサイトには Origin CA の長期間の有効性が役立ちます。ただし期間が長いほど、秘密鍵が漏れた場合の影響も長く続きます。15 年が不要なら短めを選び、満了日を運用記録に入れることを勧めます。（出典：[CA/Browser Forum Ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)、[Cloudflare origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)）

## Cloudflare Origin CA の作成と設置の手順

各段階を「操作、必要な条件、完了の確認」に分けます。段階ごとに確認してから進むと、問題の場所を探しやすくなります。

> **操作前の注意：秘密鍵はオリジン サーバーに安全に保管してください。** チャット、Email、共有文書、Git リポジトリには貼らないでください。漏えいすると、他者がオリジンになりすまし、Cloudflare と暗号化通信を確立できてしまいます。

### ドメインとプロキシの設定を先に確認する

**操作：** Cloudflare にログインし、ドメインの状態と DNS レコードのプロキシ設定を確認します。

**必要な条件：**

1. Cloudflare アカウントがあり、ドメインの SSL/TLS 設定権限と API Access があること。現在 Cloudflare は Origin CA 証明書の作成・取り消しに API Access を求めます。
2. ドメインが Cloudflare に追加され、ステータスが Active（ネームサーバーが Cloudflare を指している）であること。
3. SSH、cPanel、Plesk、クラウド サーバーの管理画面など、オリジンを管理して証明書のアップロードと Web サービスの再読み込みを行えること。
4. DNS → Records で、サイトに使う A、AAAA、CNAME レコードがすべて Proxied（オレンジの雲）であること。

**完了の確認：** サイトの通信が Cloudflare を通ること。ブラウザの開発者ツールまたは `curl -I https://你的網域` で応答ヘッダーを見て、`server: cloudflare` と `cf-ray` があれば、リクエストはプロキシ経由です。灰色の雲のサブドメインがあるなら、そこに Origin CA が適しているか先に判断します。

### 管理画面で証明書と秘密鍵を生成する

**操作：** 対象ドメインの **SSL/TLS → Origin Server** に進み、**Create Certificate** を押します。

**必要な条件と設定項目：**

1. **秘密鍵と CSR の生成方法**
   - Cloudflare に秘密鍵と CSR（証明書署名要求。公開鍵とドメイン情報を含む申請データ）を作らせる：多くのサイト向けで、RSA (2048) または ECC を選べます。古いサーバーや管理画面には RSA の互換性が高く、ECC はファイルが小さくハンドシェイクの効率が高めです。
   - 自分の CSR を使う：秘密鍵を自社サーバーの外へ出せない規則がある、HSM などの鍵管理装置と組み合わせる場合に向きます。OpenSSL でサーバー上に秘密鍵と CSR を作り、CSR の内容を画面に貼ります。
2. **ホスト名**：既定では `example.com` と `.example.com` が入力されます。ワイルドカードの対象は一階層だけです。`api.shop.example.com` のような二階層のサブドメインには、`.shop.example.com` を別に加えます。
3. **有効期間**：その時点の画面にある選択肢から選び、最長 15 年に設定できます。Cloudflare は Origin CA の期限切れをメールで自動通知しないため、期限にかかわらず監視または証明書の一覧に満了日を記録します。
4. **鍵の形式**：一般的な Nginx や Apache は PEM を使います。Windows IIS などでは PKCS#7 が必要な場合や、自分で PFX へ変換する場合があります。

**完了の確認：** 画面に Origin Certificate と Private Key の二つが表示されます。`origin.pem` と `origin.key` のように別のファイルへ保存し、オリジンの保護されたディレクトリへ直接置きます。Cloudflare が作った秘密鍵は、この画面を離れると再表示できません。保存し忘れたら取り消して作り直す必要があります。（出典：[Cloudflare origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)）

### 証明書をオリジン サーバーに設置する

**操作：** サーバー環境に応じて秘密鍵、オリジン証明書、必要なチェーン情報を正しい場所に置き、Web サービスを再読み込みします。

**必要な条件：** オリジンで 443 port が開き、Web サーバーの SSL/TLS モジュールが有効であること。一部のサーバーや装置では Cloudflare のルート証明書が必要です。Cloudflare Origin RSA または Origin ECC root から鍵の種類に合うものを、Origin CA の文書ページからダウンロードできます。

環境ごとに項目名は異なります。代表例は次のとおりです。

| 環境 | 秘密鍵を置く場所 | 証明書を置く場所 | チェーン情報 |
| --- | --- | --- | --- |
| Nginx | `ssl_certificate_key` が `origin.key` を指す | `ssl_certificate` が `origin.pem` を指す | 通常は追加不要 |
| Apache | `SSLCertificateKeyFile` | `SSLCertificateFile` | 必要なら `SSLCertificateChainFile` を使うか、ファイルを結合する |
| cPanel | SSL/TLS → Manage SSL sites の Private Key 欄 | Certificate (CRT) 欄 | Certificate Authority Bundle 欄に Cloudflare ルート証明書を入れられる |
| Plesk | SSL/TLS Certificates に秘密鍵をアップロードまたは貼り付ける | 証明書を貼る | CA certificate 欄 |
| Windows IIS | OpenSSL で証明書と秘密鍵を PFX にまとめてから読み込む | 同左 | 必要ならルート証明書を中間証明書ストアへ入れる |

Nginx なら設定の概略は次のようになります。

“`nginx
server {
listen 443 ssl;
server\_name example.com www.example.com;

ssl\_certificate /etc/ssl/cloudflare/origin.pem;
ssl\_certificate\_key /etc/ssl/cloudflare/origin.key;
}
“`

保存後は次のように確認します。

1. `nginx -t`（Apache なら `apachectl configtest`）で構文を検証します。
2. `chmod 600` で秘密鍵を、必要なシステム アカウントだけが読める権限にします。
3. `systemctl reload nginx` または `systemctl reload apache2` でサービスを再読み込みします。
4. cPanel、Plesk の管理画面では、インストールや適用を押すと通常は自動で再読み込みされます。

**完了の確認：** 再読み込みでエラーがなく、Cloudflare 経由で `https://你的網域` を開くと正常に表示されること。この時点では SSL モードを変えていないため、サーバーが HTTPS を提供できることだけを確認します。

### Full strict を有効にして結果を確認する

**操作：** **SSL/TLS → Overview** で暗号化モードを **Full (strict)** にします。

**必要な条件：** 前段階の証明書が正しく設置され、プロキシ経由のすべてのドメインが証明書のホスト名に含まれること。

各モードの違いは次のとおりです。

| モード | Cloudflare からオリジン | オリジン証明書の検証 |
| --- | --- | --- |
| Flexible | HTTP | 行わない |
| Full | HTTPS | 有効性を検証せず、自己署名証明書も通る |
| Full (strict) | HTTPS | 検証する。Origin CA または公開信頼証明書が必要 |

Full (strict) はオリジン証明書の有効性とホスト名の一致を確認します。Cloudflare は Origin CA のルート証明書を信頼するため、Origin CA の証明書も通ります。切り替え後に **526 Invalid SSL Certificate** が出たら、証明書にホスト名が含まれるか、サーバーが新しい証明書を読み込んでいるか（古い自己署名証明書が設定に残っていないか）、仮想ホストの設定が正しいドメインを指すかを確認してください。

**リダイレクト ループへの注意：** HTTPS への強制転送は一か所で設定すれば十分です。Cloudflare の Always Use HTTPS または Redirect Rules、オリジンの `.htaccess` や Nginx の `return 301`、WordPress プラグイン、ホストの管理画面などで重複しがちです。Flexible ではオリジンへの接続は HTTP なので、オリジン側でも HTTPS に強制転送すると往復を繰り返し、ERR\_TOO\_MANY\_REDIRECTS が起きます。Full (strict) にすればこのループは解消できますが、転送規則が複数あると調査が難しく、不要な転送が増えてクローラーの効率も下がりかねません。Cloudflare またはオリジンの一方だけを HTTPS 強制の入口とし、重複を外しましょう。

**完了の確認：** シークレット ウィンドウでトップ、内部ページ、`http://` から始まる URL を開き、1 回の 301 転送だけで HTTPS に着き、526 や転送エラーがないことを確かめます。`curl -IL http://example.com` で転送経路全体も見られます。（出典：[Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)）

## 証明書の設置だけで確認を終えない

サイトが開き、アドレス欄に鍵が出るのは、利用者と Cloudflare の間が暗号化されたことを示すだけです。オリジンの保護には、さらに 3 点を確認します。

| 確認項目 | 確認方法 | 望ましい結果 |
| --- | --- | --- |
| プロキシの状態 | DNS → Records にあるサイト用の雲の色 | 公開するサイトのレコードがすべて Proxied |
| 暗号化モード | SSL/TLS → Overview | Full (strict) で、Configuration Rules による一部の経路の格下げもない |
| オリジンへ直接アクセスできるか | 外部ネットワークから `curl --resolve example.com:443:來源IP https://example.com/` を実行 | 接続拒否、タイムアウト、またはサイトとは別の内容を返す |

3 点目が最も見落とされがちです。旧 DNS の履歴、プロキシしていない `mail` や `ftp` のサブドメイン、サイトから送られるメールのヘッダーなどからオリジンの IP が知られると、攻撃者は Cloudflare の WAF（Web アプリケーション ファイアウォール）、レート制限、Bot 対策を迂回してサーバーへ直接接続できます。

まず次の 2 点に対応できます。

1. **ファイアウォールでは Cloudflare の IP 範囲からの 80/443 への接続だけを許可する。** Cloudflare が公開する IP 一覧を定期的に更新します。
2. **リクエストが本当に Cloudflare から来たか追加で検証する。** 次に説明する Authenticated Origin Pull を使います。

SEO の面でも、オリジンへ直接接続できると重複コンテンツの問題が生じ得ます。検索エンジンがサーバー IP や一時ドメインの版を取得すれば、同じ内容の別 URL が増えます。想定しない Host はオリジンで拒否するかエラーにし、サイトの内容を正常に表示しないようにします。（出典：[Cloudflare IP ranges](https://www.cloudflare.com/ips/)）

### オリジンへの直接接続を制限するなら Authenticated Origin Pull を有効にする

Authenticated Origin Pull（AOP）は相互 TLS（mTLS）認証です。Cloudflare がオリジンへ接続するときにクライアント証明書を提示し、オリジンはその有効性を確認してから接続を受け入れます。証明書を持たないリクエストは IP と Host が正しくても TLS ハンドシェイクで拒否されるため、WAF を迂回したオリジンへの直接接続のリスクが大きく下がります。

Origin CA と AOP は役割が違い、併用できます。

| 機能 | 証明書を提示する側 | 検証する側 | 解決する問題 |
| --- | --- | --- | --- |
| Origin CA | オリジン サーバー | Cloudflare | Cloudflare が正しいサーバーへ接続していることを確認し、通信を暗号化する |
| Authenticated Origin Pull | Cloudflare | オリジン サーバー | オリジンへ来るリクエストが Cloudflare からのものか確かめる |

AOP にはグローバル、Zone、Per-hostname の 3 種類があります。グローバル版は Cloudflare 共通の証明書を使い、Cloudflare ネットワークからのリクエストであることだけを証明します。理論上、ほかの Cloudflare 利用者の通信も同じ証明書を持ちます。安全性を高めたい場合は、アカウント専用の証明書をアップロードする Zone または Per-hostname を勧めます。

有効化の順番を誤るとサイトが停止する場合があるため、次の順に進めます。

1. SSL/TLS モードが少なくとも Full、できれば Full (strict) であることを確認します。
2. **SSL/TLS → Origin Server → Authenticated Origin Pulls** へ Zone 用のクライアント証明書をアップロードします（ルート CA ではなく末端の証明書だけ）。
3. 対応する CA 証明書をオリジンに置きます。
4. まず緩いモードで試します。Nginx は `ssl_verify_client optional;`、Apache は `SSLCACertificateFile` を設定します。
5. 管理画面で Zone の AOP を有効にします。
6. サイトが正常なことを確かめてから、Nginx を `ssl_verify_client on;`、Apache を `SSLVerifyClient require` にして検証を必須にします。

**完了の確認：** Cloudflare 経由ではサイトが正常に開き、オリジン IP への直接 HTTPS リクエストは拒否されること。Cloudflare Tunnel でオリジンへ接続する場合、AOP は適用されません。Tunnel はオリジン側から外へ接続するため、入ってくるポートを外部に開く必要がないからです。（出典：[Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)、[Zone-level AOP の設定](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/zone-level/)）

### Kubernetes で手動の証明書管理を減らす方法

サイトが Kubernetes で動き、Ingress やサービスが増えると、管理画面で証明書を作って Secret へ手動で貼る方法は間違えやすくなります。cert-manager（Kubernetes でよく使われる証明書の自動化ツール）と Cloudflare 公式の **origin-ca-issuer** を組み合わせ、クラスターから Origin CA 証明書を申請・更新できます。

概略は次のとおりです。

1. クラスターに cert-manager と origin-ca-issuer をインストールします。
2. **Zone / SSL and Certificates / Edit** 権限の Cloudflare API Token を作り、Kubernetes Secret に保存します。`v1.0-` で始まる古い Origin CA Service Key は 2026 年 3 月 19 日に対応が終了したため、新しい環境では API Token を使います。
3. `OriginIssuer` または `ClusterOriginIssuer` のリソースを作り、認証情報と OriginECC などの申請種類を指定します。
4. `Certificate` リソースを作り、ホスト名、有効期間、期限前に更新する時期を設定します。
5. cert-manager が CertificateRequest を作り、origin-ca-issuer が Cloudflare API から証明書を発行し、証明書と秘密鍵を指定の Secret へ書き込みます。Ingress はその Secret を参照します。

すでにクラスター内で cert-manager を利用し、サービスを頻繁に追加・変更するチームに適しています。証明書を GitOps の流れと一緒に管理でき、更新忘れも防げます。共有ホストや単一 VPS の一般的なサイトではこの構成は不要です。前述の管理画面から長期有効な証明書を 1 枚作れば足ります。（出典：[cloudflare/origin-ca-issuer](https://github.com/cloudflare/origin-ca-issuer)）

## よくある質問

### Cloudflare の origin とは？

Origin（オリジン）は、サイトの内容を実際に提供するサーバーです。共有ホスト、VPS、クラウド サーバー、ロード バランサー、Kubernetes Ingress などが該当します。ドメインの Proxy を有効にすると、利用者は先に Cloudflare へ接続し、Cloudflare が origin から内容を取得して、その間にキャッシュ、WAF、性能の改善を行います。Origin CA が守るのは「Cloudflare から origin」までです。自分の origin は、DNS でオレンジの雲が付く A または CNAME レコードの接続先で確認できます。

### Cloudflare Origin CA 証明書の取得方法は？

最も簡単なのは管理画面でドメインの **SSL/TLS → Origin Server → Create Certificate** に進む方法です。一括管理や自動化には、一覧、作成、照会、取り消しができる Cloudflare API の Origin CA エンドポイントを使うか、curl、Terraform などから API を呼び出せます。Kubernetes なら origin-ca-issuer も使えます。いずれの方法でも、作成後は証明書と秘密鍵をオリジンに設置してサービスを再読み込みし、暗号化モードを Full (strict) にして初めて保護が働きます。

### Origin CA のルート証明書をブラウザが信頼しない理由は？

意図的な設計です。Origin CA は Cloudflare の私有 CA で、証明書は Cloudflare とオリジンの間の検証専用です。そのルート証明書はブラウザや OS の信頼一覧にありません。このため、Origin CA の秘密鍵が漏れても、それを使ってブラウザ上でサイトになりすますことはできず、Cloudflare は最長 15 年の有効期間を提供できます。逆に、DNS を灰色の雲へ変える、Cloudflare を停止する、サーバー IP を直接入力するなど、ブラウザが Cloudflare を経由せずオリジンへ接続すると、必ず「この接続ではプライバシーが保護されません」などの警告が出ます。利用者が直接接続する必要のあるホスト名には、公開信頼証明書を設置してください。

サイトの SEO、AI Search、データ追跡の状況をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/) をご覧ください。

## 引用・参考リンク

- [Cloudflare Origin CA の文書](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)：作成、設置、Full (strict) の設定、秘密鍵の再表示の制限、SAN／ワイルドカード、Proxy の条件を確認。
- [Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：利用者、Cloudflare、オリジンの 2 区間と Full (strict) の利用を確認。
- [Cloudflare Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)：AOP の用途、Full／Full (strict) の前提条件、Tunnel に適用できない点、3 種類の設定レベルを確認。
- [Cloudflare zone-level AOP の設定](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/zone-level/)：Zone の AOP に独自の証明書を使う方法と前提条件を確認。
- [Cloudflare IP ranges](https://www.cloudflare.com/ips/)：オリジンのファイアウォールで許可する Cloudflare の IP 一覧を確認。
- [CA/Browser Forum Ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)：公開信頼 TLS 証明書の有効期間が短縮される日程を確認。
- [Cloudflare origin-ca-issuer](https://github.com/cloudflare/origin-ca-issuer)：Kubernetes cert-manager の Origin CA issuer、自動更新、API Token への移行を確認。
