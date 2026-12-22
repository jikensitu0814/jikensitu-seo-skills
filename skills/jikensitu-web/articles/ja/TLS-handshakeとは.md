# TLS handshakeとは？HTTPS接続の確立手順とエラーの調べ方

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/tls-handshake-ja/) · 2026-12-06 UTC · [主題參考](../../references/dns.md)

サイトに突然「接続はプライベートではありません」と表示されたり、Chromeに`ERR_SSL_VERSION_OR_CIPHER_MISMATCH`が出たり、サーバーログに「TLS handshake failed」と記録されたりすると、まず証明書の期限切れを疑いがちです。しかし、有効期限内でも不具合はよく起こります。証明書チェーンの不足、利用可能なTLSのバージョンや暗号の組み合わせの不一致、CDNとオリジンサーバーの間の暗号化設定の違いなどが例です。

ブラウザーがHTTPSサイトにつながる際のネゴシエーションを理解すると、エラーメッセージから調査範囲を絞れます。TLS接続を確立できなければGooglebotは正常なHTTP応答を取得できず、サイトへのアクセスやインデックス登録に影響する可能性があります。Search ConsoleのCrawl Stats、ページのインデックス登録、URL検査ツールで実際の状況を照合しましょう。

## TLS handshakeは安全な接続をどう確立する？

TLS handshakeは、ブラウザーとサーバーがウェブページの内容を送る前に行う交渉です。双方がプロトコルのバージョン、利用可能な暗号パラメータ、サーバーの身元、この接続のデータを保護する鍵を決めます。完了後、HTTPヘッダーと内容がTLSで保護されて送られます。

バージョンの交渉では、互換性と安全性のある規則を選びます。TLS 1.3は現在の標準で広く使われ、TLS 1.2も多くのサイトで利用されています。TLS 1.0と1.1は、もはや有効にすべきではありません。[MDNのTLSの説明](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)にも、この推奨方針が示されています。暗号パラメータの交渉では、双方が対応する安全な組み合わせを選びます。TLS 1.2以前のcipher suiteには鍵交換、認証、共通鍵暗号、メッセージ認証のアルゴリズムが含まれます。一方、TLS 1.3のcipher suiteが指定するのは共通鍵暗号とハッシュだけで、認証と鍵交換は別のハンドシェイク項目で決まります。[RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html)に詳しい定義があります。

証明書の検証は身元の確認です。サーバーは認証局が署名した証明書を提示し、ブラウザーは発行元までのチェーンが信頼できるか、有効期間内か、証明書のドメイン名が接続先のホストを含むかを確認します。失効状態の確認方法はブラウザーやプラットフォームの方針によって異なります。信頼できる身元確認がなければ、暗号化の相手を確かめられず、中間者攻撃のリスクが高まります。

鍵交換によって、双方は公開ネットワーク上で今回の接続専用の共通鍵を導きます。(EC)DHEを使う現代のハンドシェイクは前方秘匿性を提供します。将来サーバーの長期秘密鍵が漏れても、以前に記録された完了済みの接続は、通常それだけでは復号できません。実際の効果は交渉した方式と設定によります。

TLS 1.3の完全なハンドシェイクは1往復（1-RTT）で完了できます。以前の接続で得たPSKを使って接続を再開する場合、クライアントは0-RTT early dataを送れます。ただし、このデータには完全な前方秘匿性とリプレイ攻撃防止の保証がないため、処理が重複するおそれのある要求には使うべきではありません。[RFC 8446に示された0-RTTの安全上の制約](https://www.rfc-editor.org/rfc/rfc8446.html#section-2.3)に明記されています。TLS 1.3、session resumption、OCSP staplingは、接続や検証の待ち時間の一部を減らせます。ただし、サイトの実際のLCPは、現場のデータと読み込み経路全体で評価する必要があります。

### TLS handshakeの主な手順

各段階は特定の安全条件や互換性の問題を扱います。段階とエラーを対応させると、原因を探しやすくなります。

1. **ClientHello**：ブラウザーは対応するTLSのバージョン、cipher suite、乱数、SNI（Server Name Indication、接続したいドメイン名）を送ります。現在、多くのブラウザーはTLS 1.0／1.1を提供せず、サーバーもこれら古いプロトコルを有効にしないほうがよいでしょう。SNIによって、同じIP上の複数のサイトがそれぞれ正しい証明書を提示できます。
2. **ServerHello**：サーバーはクライアントが示した選択肢からプロトコルのバージョンと暗号パラメータを選んで応答します。共通して使える選択肢がなければ、暗号化された通信路をつくる前に交渉が失敗し、ブラウザーにはバージョンやcipherの不一致を示すエラーが出ることが多いです。
3. **証明書と証明書チェーンの検証**：サーバーは自身の証明書と必要な中間証明書を送り、ブラウザーは署名の経路、有効期間、ドメイン名を確認します。中間証明書を入れ忘れた場合、以前にキャッシュした端末では正常に見えても、キャッシュのないクライアントでは検証に失敗する可能性があります。
4. **鍵の合意**：双方は鍵交換パラメータを交換または確認し、この接続専用の共通鍵を導きます。TLS 1.3ではClientHelloにkey shareを含めて1往復を省けますが、サーバーが別のグループを必要とする場合はHelloRetryRequestを返すことがあります。
5. **暗号化された通信路の確立**：双方はFinishedメッセージを送り、先行するハンドシェイクメッセージのtranscriptを検証します。いずれかのメッセージが改ざんされていれば検証に失敗します。完了してからHTTP要求が送られます。

Encrypted Client Hello（ECH）を有効にしていなければ、SNIは通常ClientHelloに平文で現れます。仮想ホストの既定サイトと目的のドメインの対応が誤っていると、サーバーは一致しない証明書を返すことがあります。表面上は証明書のドメインエラーでも、根本原因は仮想ホストの設定かもしれません。

## TLS handshake failedのとき、先に何を調べる？

公開されている証明書の状態から始め、プロトコルとサーバーの設定へ順に進みます。一層ずつ原因を除けば、どの変更が有効だったか判断しやすくなります。

**第1段階：証明書の有効期間と対象ドメイン。** [`openssl s_client`](https://docs.openssl.org/3.0/man1/openssl-s_client/)に`-connect example.com:443 -servername example.com`を指定し、サーバーが実際に返す証明書を見て、`notAfter`とSubject Alternative Nameを確認します。ワイルドカード証明書`*.example.com`は、ルートドメイン`example.com`を含みません。自動更新の環境ではサービスが再読み込みされたかも確認します。実行中のNginxなどTLSを終端するサービスは、再読み込み前の証明書を使い続けることがあります。

**第2段階：証明書チェーンの完全性。** 同じ`openssl s_client`の出力でCertificate chainと検証結果を確認し、対象のクライアントに近い信頼済みCA bundleでも試します。`verify error:num=20:unable to get local issuer certificate`が出た場合、信頼できるチェーンを構成する中間証明書が不足しているか、テスト側のCA bundleが不完全な可能性があります。両方を調べましょう。サーバーは必要な中間証明書を含むfullchainファイルを参照すべきです。

**第3段階：TLSのバージョンとcipher suite。** `openssl s_client -tls1_2`と`-tls1_3`で別々に試し、交渉結果とサーバーのTLSログを記録します。古い版だけ接続できるなら、新しい版が正しく有効化されていないか、中間機器が交渉を書き換えていることがよくあります。両方失敗した場合は、cipherの共通部分がない、SNI、ネットワーク、サーバー側の接続切断などもあり、結果だけで一つの原因には絞れません。

**第4段階：サーバーのシステム時刻。** 証明書の検証には時刻を使います。ホストの時刻が有効期間から外れていると、証明書は有効前または期限切れと判定されます。コンテナー、長く時刻を合わせていない仮想マシン、NTPの不調などが原因になりえます。`date -u`を信頼できるUTCの時刻と比較し、差が証明書の`notBefore`や`notAfter`をまたがないか確かめます。

**第5段階：リバースプロキシと中間機器。** Nginx、HAProxy、ロードバランサー、WAFはTLSを終端してからバックエンドに接続するため、二つの独立した接続になります。`ssl_certificate`が完全なチェーンを含むファイルを指すか確認します。NginxがHTTPSで上流へプロキシする場合、[`proxy_ssl_server_name on`](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ssl_server_name)によって正しいSNIが届くか、ヘルスチェックのプロトコルが合うかも確認します。企業のTLS検査機器は証明書を置き換えることがあるため、管理対象の端末と一般の外部ネットワークの両方で試しましょう。

### エラーメッセージごとに優先して調べること

ブラウザーのエラーは手がかりにはなりますが、それだけで根本原因を決められません。クライアントのエラーとサーバーのTLSログを照らし、同じ段階を指していると確かめてから設定を変えるほうが確実です。

| エラーメッセージ | 関係する可能性がある段階 | 優先して確認すること |
| --- | --- | --- |
| ERR\_CERT\_AUTHORITY\_INVALID、NET::ERR\_CERT\_AUTHORITY\_INVALID | 証明書の検証 | チェーンの完全性、信頼されない証明書の使用、企業のTLS検査の介入 |
| ERR\_CERT\_DATE\_INVALID | 証明書の検証 | 証明書の有効期間とクライアント／サーバーの時刻 |
| ERR\_CERT\_COMMON\_NAME\_INVALID | 証明書の検証 | SANが対象ドメインを含むか、仮想ホストとSNIが正しく対応するか |
| ERR\_SSL\_VERSION\_OR\_CIPHER\_MISMATCH | バージョンや暗号パラメータの交渉 | 有効なTLSのバージョン、cipherの設定、CDNや中間機器との互換性 |
| ERR\_CONNECTION\_CLOSED、handshake failure alert | 交渉または通信の中断 | TLSログ、ネットワーク機器の接続切断、サービスの再起動、リソース制限 |
| Cloudflare 525 | Cloudflareとオリジンサーバー間のTLS handshake | オリジンのTLS接続受け付け、443番ポート、SNI、証明書とcipherの互換性 |
| Cloudflare 526 | Cloudflareによるオリジンの証明書検証 | Full (strict)での有効期間、発行元、ホスト名の一致 |

証明書チェーンが不完全なら、TLS接続自体はできても身元の検証で失敗する可能性があります。バージョンやcipherの不一致なら、証明書検証の前に止まることがあります。`openssl s_client`の出力、同時刻のサーバーエラーログ、同じSNIを指定した再試験を合わせて、両者を区別できます。

失敗の割合も判断材料です。すべてのクライアントで失敗するなら、共通の証明書、TLS終端の設定、オリジンの稼働状態を優先して確認します。特定の端末、地域、時間帯だけなら、CDNの拠点、ロードバランサーのインスタンス、古いクライアント、接続元ネットワークを比較します。失敗した要求のUser-Agent、接続元、時刻を集計し、該当する機器のログを見るほうが、一台ずつ推測するより効率的です。

TLSの不具合はGooglebotのページ取得にも影響します。Googleの技術要件では、アクセス可能なページが正常なHTTP 200を返す必要があります。修復後はURL検査ツールで代表的なURLを試し、Crawl Statsとページのインデックス登録レポートでアクセスの問題が減ったか確かめます。Googleは再クロール、インデックス登録、順位回復までの時間を保証していないため、継続して観察しましょう。[Googleのアクセス可能性の要件](https://developers.google.com/search/docs/essentials/technical)と[クロールエラーの調査ガイド](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)に確認方法が示されています。

修復後は、Search ConsoleのURL検査ツールで少数の代表的なURLについて再インデックスをリクエストできます。広い範囲に影響したなら、sitemapの更新もURLの発見に役立ちます。再クロールには数日から数週間かかり、リクエストしてもすぐに検索結果に載る保証はありません。[Googleの再クロールの説明](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)に制限と確認方法があります。

## よくある質問

### TLS handshakeの失敗とSSLエラーはどう違う？

SSLはTLSの前身です。SSL 3.0以前は安全上の問題で廃止され、公開サイトはTLS 1.2またはTLS 1.3を使うべきです。ただし、「SSL証明書」、`ssl_certificate`という設定名、SSLを含むエラーコードは今も広く使われるため、日常的には「SSLエラー」と総称されます。

「SSLエラー」には証明書の期限切れ、証明書チェーンの欠落、混在コンテンツ、プロトコルの不一致、クライアントの時刻の異常などが含まれ、発生する段階と対応はそれぞれ違います。まずプロトコルの交渉、証明書の検証、その後のHTTP読み込みのどこで止まるかを確認し、ブラウザーの開発者ツール、`openssl s_client`、サーバーログで検証すれば、問題と対処をより正確に説明できます。

### CloudflareもTLS handshake failedの原因になる？

なります。CDNを利用すると、訪問者からCloudflareまでと、Cloudflareからオリジンサーバーまでの二つの接続に分かれ、それぞれTLS handshakeを行います。訪問者側の証明書が正常でもサイトが5xxを返すなら、Cloudflareからオリジンへの接続を別に調べましょう。

Cloudflareの暗号化モードによって、後半の接続の規則が決まります。FlexibleではCloudflareからオリジンへHTTPで接続します。FullはHTTPSを使いますがオリジンの証明書を検証しません。Full (strict)はオリジンの証明書も検証します。Cloudflareは可能ならFull (strict)を勧めています。FullまたはFull (strict)でCloudflareがオリジンとTLS handshakeを完了できない場合は525、Full (strict)でオリジンの証明書を検証できない場合は526を返します。[Cloudflareの525の説明](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/)、[526の説明](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)、[Full (strict)の設定要件](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)で条件を照合できます。

検証では二つの接続を別々に試します。訪問者側は`openssl s_client -connect yourdomain.com:443 -servername yourdomain.com`でCloudflareのエッジ証明書を確認します。明確なオリジンIPを取得済みで、ネットワークへのアクセス方針に合う場合に限り、`openssl s_client -connect <origin-ip>:443 -servername yourdomain.com`でオリジンを直接試します。サイトへのアクセスがCloudflare Proxyを通る場合、Cloudflare Origin CAの証明書はオリジンとCloudflare間の検証に使えますが、一般のブラウザーから直接信頼される公開証明書ではありません。

両方の接続を確認したら、証明書の期限、チェーンの検証、オリジンのTLS試験を監視とデプロイ時の確認に含められます。CDNの暗号化モードを変更したり、ホストを替えたりするたびに、同じSNIとプロトコルの条件で再試験すると、設定のずれを早く見つけられます。

サイトのSEO、AI Search、データ計測の現状をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用・参考リンク

- [RFC 8446：TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html)：TLS 1.3のhandshake、cipher suite、0-RTTの定義と制限を確認する資料。
- [MDN：Transport Layer Security](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)：TLSのバージョンとサーバーの認証についての基本的な説明を確認する資料。
- [OpenSSL s\_client 文書](https://docs.openssl.org/3.0/man1/openssl-s_client/)：証明書、SNI、TLSのバージョンの試験に使うコマンドを確認する資料。
- [Nginx proxy\_ssl\_server\_name 文書](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ssl_server_name)：HTTPS上流へのプロキシにおけるSNI設定を確認する資料。
- [Cloudflare 525](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/)と[526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)：Cloudflareとオリジン間のTLSエラーの条件を確認する資料。
- [Google Searchの技術要件](https://developers.google.com/search/docs/essentials/technical)と[クロールエラーの調査](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)：アクセス可能性、クロール、Search Consoleでの確認方法に関する資料。
