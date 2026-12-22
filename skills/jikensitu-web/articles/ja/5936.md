# Cloudflare Full strict 設定ガイド オリジンサーバーまで証明書で保護する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-full-strict-ja/) · 2026-12-06 UTC · [主題參考](../../references/dns.md)

サイトを Cloudflare に接続した後、ブラウザーのアドレスバーに鍵マークが表示されても、それが示すのは訪問者から Cloudflare までの暗号化だけです。Cloudflare がホスト（オリジンサーバー）からデータを取得する区間は、暗号化されていないか、暗号化されていても相手の身元が確認されていない可能性があります。移転やホスト変更後も SSL/TLS モードが Flexible または Full のままで、ある日 Full strict に切り替えてサイト全体に 526 エラーが出て初めて、オリジン証明書の問題に気付くことがあります。

この記事ではモードの違い、事前確認、証明書の選択、Nginx／Apache の設定、設定後の検証まで説明します。オリジンを確認し、アクセスの少ない時間帯を選び、元に戻す手順を用意してから切り替えると、停止のリスクを抑えられます。

## Cloudflare Full strict とは何か、いつ使うか

Cloudflare Full strict（管理画面では Full (strict)）は SSL/TLS 暗号化モードです。訪問者から Cloudflare と、Cloudflare からオリジンの二つの区間を暗号化します。後者ではオリジンが示す証明書を厳格に検証し、有効期限内であること、信頼できる認証局による発行であること、証明書のドメイン名が要求先と一致することを確認します。

つまり Full strict は、Cloudflare がデータを渡す前に相手が本物のサーバーか確認します。この確認がなければ、攻撃者が Cloudflare とホストの間の通信を傍受できる場合、任意の自己署名証明書を示しても接続が成立してしまいます。

Full strict は次のサイトに適しています。

- オリジンに Let's Encrypt、商用 CA、Cloudflare Origin CA などの有効な HTTPS 証明書を導入済み、または導入できる
- 会員ログイン、フォーム、決済、管理画面など、機密情報を扱う
- VPS、クラウドホスト、自社サーバーを使い、Web Server の設定を管理できる

古い共有ホスティングなどでオリジンが HTTPS に対応できない場合は、まず証明書の問題を解決する必要があります。

出典：[Cloudflare Docs – Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

### Full strict、Flexible、Full の主な違い

三つのモードとも、訪問者から Cloudflare までは HTTPS を利用できます。違いは Cloudflare からオリジンまでの区間です。

| モード | Cloudflare からオリジンの暗号化 | オリジン証明書の検証 | オリジン側の要件 | 推奨する位置付け |
| --- | --- | --- | --- | --- |
| Flexible | HTTP で接続し、暗号化しない | 検証しない | 証明書は不要 | TLS に対応できない場合の応急措置。長期利用は勧めない |
| Full | 訪問者が HTTPS ならオリジンにも HTTPS で接続 | 検証せず、期限切れ、自己署名、名前の不一致も受け入れる | 443 ポートを開き、何らかの証明書を提示する | 証明書が整うまでの移行設定 |
| Full (strict) | Full と同様に暗号化 | 有効期間、発行者、CN／SAN を検証 | 有効でドメインと一致する証明書 | 長期的に推奨する設定 |

Flexible では訪問者に鍵マークが見えても、その先のデータは平文です。オリジンに HTTP から HTTPS への転送があると、リダイレクトループも起こりやすくなります。Full は通信を暗号化しますが証明書を検証しないため、公式文書は証明書のなりすましのリスクを指摘しています。

選び方は、オリジンの証明書が要件を満たすなら Full strict、準備中なら一時的に Full を使い、導入後に切り替える、というものです。

また、Cloudflare は現在 Automatic SSL/TLS を標準設定としており、オリジンを調べて利用可能なより安全なモードへ段階的に移行しますが、自動では下位モードに戻しません。Full strict に明示的に固定するにはカスタムモードへ変更します。Enterprise zone には Strict (SSL-Only Origin Pull) もあり、訪問者の接続が HTTP か HTTPS かに関係なく、オリジンには HTTPS で接続し証明書を検証します。

出典：[Cloudflare Docs – Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)、[Cloudflare Docs – Full](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full/)

## Cloudflare Full strict を有効にする前にオリジンを確認する

モードの変更はクリック一回ですが、オリジンの準備ができていなければ訪問者全員に 526 エラーが表示されます。切り替え前に、次の項目を確認してください。

| 確認項目 | 必要な条件 | 満たさない場合 |
| --- | --- | --- |
| 443 ポート | オリジンが 443 ポートの HTTPS 接続を受け付け、ファイアウォールとクラウドのセキュリティグループも開いている | Cloudflare が TLS 接続を確立できない |
| 証明書の有効期間 | 現在時刻が notBefore と notAfter の間にある | 526 エラー |
| 発行者 | 公的に信頼される CA または Cloudflare Origin CA が発行 | 自己署名証明書は無効と判定され、526 が出る |
| 名前の一致 | CN（Common Name）または SAN（Subject Alternative Name）に実際の要求先ホスト名が含まれる | 526 エラー |
| 証明書チェーン | 公開 CA の場合、サイトの証明書と中間証明書を含む完全なチェーンを送る | 一部の検証が失敗して 526 が出る |

名前の一致は特に間違えやすい点です。

- 証明書が `example.com` のみを対象とし、Cloudflare で `www.example.com` もプロキシ（オレンジの雲）にしている場合、`www` の検証は失敗する
- ワイルドカード証明書 `*.example.com` は `shop.example.com` を含むが、`example.com` 自体や `a.b.example.com` は含まない
- 移転後のホストに既定の証明書しかなく、その名前がホスト事業者のドメインになっている

複数のサブドメインを Cloudflare でプロキシする場合は、メインドメインだけでなく各ホスト名を照合します。

出典：[Cloudflare Docs – Full (strict) の要件](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)、[Cloudflare Docs – Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

### Cloudflare Origin CA と Public CA は直結する相手で選ぶ

証明書を選ぶ前に、どの相手がオリジンへ接続するかを整理します。

関連記事｜[Cloudflare Origin CAの設定手順](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-origin-ca-ja/)

**Cloudflare Origin CA** はオリジン専用に Cloudflare が無料発行する証明書です。Cloudflare は信頼しますが、一般のブラウザーは信頼しません。特徴は次のとおりです。

- 長い有効期間を選べ、更新頻度を減らせる
- 一枚で最大 200 個の SAN に対応し、`*.example.com` のような一階層のワイルドカードも含められる
- 秘密鍵に RSA または ECC を選べ、Nginx と Apache では PEM 形式を使う
- Cloudflare から期限切れの通知は届かないため、期限を自分で管理する

**Public CA 証明書**（Let's Encrypt や商用 CA など）は、ブラウザー、OS、多くの HTTP クライアントに信頼されます。

| 状況 | 推奨証明書 | 理由 |
| --- | --- | --- |
| 全ドメインを Cloudflare でプロキシし、オリジンがその通信だけを受ける | Cloudflare Origin CA | 設定が簡単で期間が長く、Cloudflare が検証できる |
| `mail`、`ftp`、API など、プロキシを無効（灰色の雲）にするサブドメインがある | Public CA | ブラウザーやプログラムが直接つながり、Origin CA は信頼されない |
| デバッグのため Cloudflare を一時停止する、または将来移行する可能性がある | Public CA | プロキシ停止後、訪問者はオリジンの証明書を見る |
| Webhook、決済のコールバック、監視ツールなどがオリジン IP や非プロキシのホスト名へ直接接続する | Public CA | これらのクライアントは Origin CA を信頼しない |

Cloudflare の文書も、Cloudflare を一時停止するかサブドメインのプロキシを無効にすると、Origin CA を使うサイトでは訪問者に信頼されない証明書のエラーが出ると注意しています。将来の直結が不明なら Public CA が無難です。Let's Encrypt と自動更新でも Full strict の条件を満たせます。

出典：[Cloudflare Docs – Origin CA certificates](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)

### Full strict はオリジンへの直接接続を遮断しない

Full strict が管理するのは Cloudflare からオリジンへの証明書検証であり、オリジンの IP 制限は設定しません。過去の DNS 記録、メールヘッダー、非プロキシのサブドメインなどから実 IP が分かれば、Cloudflare を迂回して直接接続できます。その通信には Cloudflare の WAF、キャッシュ、DDoS 対策が適用されません。

直結を防ぐ必要があれば、オリジンで別途設定します。

1. **ファイアウォールで送信元 IP を制限**：ホストのファイアウォールやクラウドのセキュリティグループで、80／443 ポートへの接続元を [Cloudflare が公開する IP 範囲](https://www.cloudflare.com/ips/) に限定する。リストは更新されることがあるので、定期的な同期が望ましい。
2. **Web Server のアクセス規則**：Nginx の `allow`／`deny`、Apache の `Require ip` で Cloudflare の IP だけを受け入れる。
3. **Authenticated Origin Pulls**：Cloudflare にクライアント証明書を提示させる（mTLS、相互 TLS 認証）。オリジンはその証明書を持つ要求だけを受け入れ、他の Cloudflare アカウントからの通信も遮断できる。
4. **Cloudflare Tunnel**：オリジン側から Cloudflare に接続するため、外部へポートを開く必要がない。

IP 制限前には、第三者サービス、監視ツール、非プロキシのサブドメインが直結に依存していないか確認し、正規の通信まで遮断しないようにします。

出典：[Cloudflare Docs – Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)、[Cloudflare IP Ranges](https://www.cloudflare.com/ips/)

## Cloudflare Full strict の設定とエンドツーエンドの検証

全体の流れは、オリジンに証明書を入れる、Cloudflare のモードを切り替える、結果を検証する、の三段階です。

| 手順 | 操作 | 必要な条件 | 完了の確認 |
| --- | --- | --- | --- |
| 1 | Origin CA または Public CA の証明書を取得 | 通信経路を把握し、プロキシするホスト名をすべて列挙 | 証明書ファイル（PEM）と秘密鍵を取得し、SAN が全ホスト名を含む |
| 2 | Nginx／Apache に証明書を導入し、443 を設定 | ホストの管理権限があり、443 ポートが開いている | 設定検査と再読み込みに成功 |
| 3 | 外部からオリジン証明書を検証 | オリジン IP が分かる | 検証を省略しないテストで TLS ハンドシェイクに成功 |
| 4 | Cloudflare 管理画面でドメインの **SSL/TLS → Overview** を開く | アカウントに zone の SSL 設定権限がある | 現在の暗号化モードが見える |
| 5 | Automatic SSL/TLS なら **Configure** でカスタムモードにし、**Full (strict)** を選んで保存 | 手順 1～3 が済んでいる | 画面に現在のモードが Full (strict) と表示される |
| 6 | HTTPS でトップページ、下層ページ、管理画面、フォームを開く | キャッシュの影響を避けるためシークレットウィンドウを使う | 526、525、リダイレクトループがなく、正常に表示される |

手順 5 はサイト全体にすぐ適用されます。アクセスの少ない時間帯を選び、526 が出たらまず Full に戻してサービスを復旧し、その後に証明書を調べると決めておきましょう。

API で管理する場合は、該当 zone の `ssl` 設定へ PATCH 要求を送り、`value` を `strict` にすると管理画面と同じ効果です。

出典：[Cloudflare Docs – Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

### Nginx または Apache にオリジン証明書を導入する

証明書ファイルをホストへアップロードしたら、秘密鍵の権限を `chmod 600` などで制限し、root または Web Server のユーザーだけが読めるようにします。秘密鍵が漏れると証明書は安全でなくなるため、サイトの公開ディレクトリやバージョン管理に置かないでください。

**Nginx の設定**

サイトの server ブロックで 443 を待ち受け、証明書と秘密鍵のパスを指定します。

“`nginx
server {
listen 443 ssl;
http2 on;
server\_name example.com www.example.com;

ssl\_certificate /etc/ssl/example.com/origin.pem;
ssl\_certificate\_key /etc/ssl/example.com/origin.key;

root /var/www/example.com;
}
“`

- Let's Encrypt を使う場合、`ssl_certificate` には中間証明書を含む `fullchain.pem` を指定し、`cert.pem` だけを使わない
- `http2 on;` は Nginx 1.25.1 以上で使える構文で、古い版では `listen 443 ssl http2;` とする
- `server_name` に、このホストへ届くすべてのホスト名を列挙する

設定後は、再読み込みの前に検査します。

“`bash
sudo nginx -t
sudo systemctl reload nginx`“

`nginx -t` で `syntax is ok` と `test is successful` が出てから reload します。検査に失敗したまま再読み込みすると、Nginx が正常にサービスできなくなる可能性があります。

**Apache の設定**

まず SSL モジュールが有効か確認し（Debian／Ubuntu では `sudo a2enmod ssl`）、443 の VirtualHost を作ります。

“`apache
<VirtualHost \\*:443>
ServerName example.com
ServerAlias www.example.com
DocumentRoot /var/www/example.com

SSLEngine on
SSLCertificateFile /etc/ssl/example.com/origin.pem
SSLCertificateKeyFile /etc/ssl/example.com/origin.key
</VirtualHost>
“`

- Apache 2.4.8 以降は中間証明書を `SSLCertificateFile` のファイルにまとめられる。それより古い版では `SSLCertificateChainFile` を別途設定する
- Debian／Ubuntu では設定後に `sudo a2ensite サイト設定ファイル名` を実行してサイトを有効にする

検査と再読み込みは次のとおりです。

“`bash
sudo apachectl configtest
sudo systemctl reload apache2 # RHEL／CentOS では httpd`“

`Syntax OK` を確認してから reload します。どちらの Web Server でも設定の検査と再読み込み、次の節の外部検証を済ませてから Cloudflare のモードを切り替えます。

出典：[nginx – Configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)、[Apache HTTP Server – mod\_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html)

### 証明書、ホスト名、外部からの要求で成功を確認する

検証は三層に分けます。証明書そのもの、オリジンへの TLS 接続、Cloudflare を経由する要求の順です。

**第一層：証明書の内容を確認する**

ホスト上で証明書ファイルを読みます。

“`bash
openssl x509 -in /etc/ssl/example.com/origin.pem -noout -dates -issuer -subject -ext subjectAltName`“

確認する項目は次のとおりです。

- `notBefore`／`notAfter`：現在時刻が範囲内にあり、期限切れまで十分な時間がある
- `issuer`：Public CA なら Let's Encrypt などの CA 名、Origin CA なら Cloudflare に関する発行者が表示される
- `subject` の CN と `subjectAltName`：プロキシするすべてのホスト名が含まれる

（`-ext` は OpenSSL 1.1.1 以降で使えます）

**第二層：検証を省略せずオリジンに直接接続する**

`--resolve` でドメインをオリジン IP に向け、正しいホスト名（SNI）を使って接続します。

“`bash
curl -sv -o /dev/null --resolve example.com:443:203.0.113.10 https://example.com/`“

Origin CA は OS の既定の信頼リストにないため、Cloudflare 提供の Origin CA ルート証明書を追加します。

“`bash
curl -sv -o /dev/null --cacert origin_ca_rsa_root.pem \
--resolve example.com:443:203.0.113.10 https://example.com/`“

OpenSSL でもハンドシェイクを確認できます。

“`bash
openssl s_client -connect 203.0.113.10:443 -servername example.com -verify_return_error </dev/null`“

テストに `curl -k` や `--insecure` は付けないでください。証明書の検証を飛ばしてしまい、問題があっても要求が進むため、Full strict での Cloudflare の動作を再現できません。オリジンを Cloudflare の IP だけに制限している場合は、許可されたネットワークで試すか、テスト用 IP を一時的に許可します。

**第三層：Cloudflare を経由する外部要求**

Full strict への切り替え後、外部ネットワークから試します。

“`bash
curl -sI https://example.com/
curl -sI https://www.example.com/`“

応答ヘッダーに `server: cloudflare` と `cf-ray` があれば、要求が Cloudflare を経由したと分かります。

**TLS の問題とアプリケーションの問題を区別する**

エラーが出たら、まず問題の層を判断します。

| 症状 | 問題の層 | 最初に確認すること |
| --- | --- | --- |
| Cloudflare の 526 エラーページ | TLS 証明書の検証失敗 | 有効期間、発行者、CN／SAN、証明書チェーン |
| Cloudflare の 525 エラーページ | TLS ハンドシェイク失敗 | 443 の TLS サービス、SNI に対応する VirtualHost、暗号スイート |
| Cloudflare 521／522 | 接続層、ホストが応答しないかタイムアウト | Web Server の稼働、ファイアウォールによる Cloudflare IP の遮断 |
| オリジンが返した 500、502、404 で、サイトまたは Web Server のデザインのページ | TLS は成功し、アプリケーションに問題がある | PHP-FPM、アプリケーションログ、リバースプロキシの上流、サイトのルーティング |
| ブラウザーにリダイレクト回数が多すぎると表示 | 転送設定 | 下記のよくある質問 |

第二層のテストで TLS ハンドシェイクが終わり HTTP ステータスコードが得られれば、証明書の検証は通っています。その後の 4xx や 5xx はサイトのプログラムや Web Server の設定を調べます。

出典：[Cloudflare Docs – Origin CA root certificate](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)、[Cloudflare Docs – Cloudflare 5xx errors](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

## よくある質問

### Full strict に切り替えると 526 エラーが出るのはなぜですか

526 は、Cloudflare が Full strict モードでオリジン証明書を検証できないことを示します。まず Full に戻してサービスを復旧し、次を順に調べます。

1. **期限切れではないか**：`openssl x509 -noout -dates` で確認する。Let's Encrypt の自動更新失敗はよくある原因。
2. **名前がドメインと一致するか**：エラーの出たホスト名（`www` や各サブドメインを含む）が CN または SAN にあるか確認する。
3. **発行者が要件を満たすか**：一般的な自己署名証明書は Full (strict) では受け入れられない。Public CA か Cloudflare Origin CA を使うか、管理者が Custom Origin Trust Store でその証明書を明示的に信頼するか検討する。
4. **証明書チェーンが完全か**：Public CA の証明書と中間証明書を一緒に送っているか確認する。
5. **443 ポートは正常か**：オリジンが 443 で HTTPS を提供しているか確認する。

出典：[Cloudflare Docs – Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

### Full strict でリダイレクトループは起こりますか

転送設定が衝突する場合に起こります。Full と Full strict では、訪問者が HTTPS で接続すると Cloudflare も HTTPS でオリジンへ接続します。オリジンが HTTPS を HTTP に戻すと、Cloudflare の Always Use HTTPS や HSTS と衝突してループになります。Flexible からの移行時にも、Cloudflare が HTTP でオリジンへ接続し、オリジンが HTTPS を強制すると繰り返し転送されます。

調査する項目は次のとおりです。

- Web Server の設定、`.htaccess`、CMS プラグイン（WordPress の SSL プラグインなど）、Cloudflare の Redirect Rules と Page Rules を含む、すべての転送元を洗い出す
- HTTPS から HTTP への転送規則を削除する
- HTTP から HTTPS への転送は一か所にまとめる。Cloudflare の Always Use HTTPS に任せ、オリジンは 443 でのみ提供するか、オリジンだけで転送して Cloudflare では重複させない
- WordPress では管理画面のサイト URL（siteurl、home）がどちらも `https://` になっているか確認する

出典：[Cloudflare Docs – ERR\_TOO\_MANY\_REDIRECTS](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)

### 先に Full を使い、後から Full strict に変更できますか

できます。オリジンに自己署名証明書しかない、または Let's Encrypt の設定が未完了の場合、一時的に Full を使えば Cloudflare からオリジンの通信は暗号化できます。Flexible のままより安全ですが、Full は証明書を検証しないため最終設定には向きません。

移行手順は次のとおりです。

1. Full に切り替え、サイトが正常でリダイレクトループもないことを確認する。
2. 通信経路に合わせて Origin CA または Public CA を選び、Nginx／Apache に導入する。
3. 本文の三層の検証で証明書の有効性、名前の一致、オリジンへの TLS 接続の成功を確認する。
4. SSL/TLS Overview で Full (strict) に切り替え、HTTPS でトップページ、下層ページ、管理画面、フォームを試す。
5. 証明書の有効期限を監視やカレンダーに登録する。Cloudflare から期限の通知が届かない Origin CA では特に重要。

Automatic SSL/TLS はオリジンを定期的に調べ、より安全なモードに対応できると自動で切り替えますが、下位モードには戻りません。使用モードを明示的に管理したい場合は手動で Full (strict) を指定し、ホストや証明書を変更するたびに検証を繰り返すことを勧めます。

出典：[Cloudflare Docs – Full](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full/)、[Cloudflare Docs – Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

サイトの SEO、AI Search、計測状況をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用・参考リンク

- [Cloudflare：Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)：証明書の条件、443 の要件、管理画面と API の設定方法の確認に使用。
- [Cloudflare：Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：Automatic SSL/TLS のアップグレード動作と Enterprise 専用の Strict (SSL-Only Origin Pull) の確認に使用。
- [Cloudflare：Origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)：Origin CA の用途、SAN とワイルドカードの制限、期限通知の制限の確認に使用。
- [Cloudflare：Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)：526 の原因、完全な証明書チェーン、Custom Origin Trust Store の確認に使用。
- [Cloudflare：Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)：オリジンへの直接接続のリスクと AOP の用途の確認に使用。
- [nginx：Configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)：Nginx の HTTPS 仮想ホストと証明書設定の確認に使用。
- [Apache HTTP Server：mod\_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html)：Apache の SSL VirtualHost 設定の確認に使用。
