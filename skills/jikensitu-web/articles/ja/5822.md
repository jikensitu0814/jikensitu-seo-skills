# Cloudflare のエラーとは？主なエラーコードの読み方と対処順序

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-error-codes-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

直前まで正常だったサイトで、突然 Cloudflare のロゴと3桁または4桁のエラーコードが表示されたら、リクエストを届ける途中のどこかで問題が起きている可能性があります。Cloudflare はプロキシを有効にした DNS レコードについて、リバースプロキシと CDN として、訪問者とオリジンサーバー（サイトのファイルやプログラムを置く実際のサーバー）の間の HTTP/HTTPS 通信を扱います。どこかで失敗すると、Cloudflare のエラーページが表示されることがあります。[Cloudflare によるリバースプロキシの説明](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/)

エラーが出たら、先にコードを読み、Cloudflare の設定、ホスティング会社、サイトの開発側のどこを調べるか決めましょう。いきなりキャッシュを消し、Proxy を無効にし、サービスを止めると、複数の条件が同時に変わり、原因を見つけにくくなります。

## Cloudflare\_error のコードと画面を先に確認する

Cloudflare の標準エラーページには通常、訪問者のブラウザー（You）、Cloudflare の拠点、ホスト（Host）の接続状態が示されます。独自のエラーページでは表示が異なります。問題を再現できるなら、ブラウザーの開発者ツールや `curl -v` で応答ヘッダーの `cf-error-type` を確認すると、DNS、オリジンへの接続、ほかの Cloudflare の機能のどこで起きたかを判断しやすくなります。[Cloudflare のエラー診断ヘッダー](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-error-headers/)

- **訪問者 → Cloudflare 間の失敗**：訪問者側のネットワーク、地域による制限、ファイアウォールのルール、セキュリティ設定などが考えられる。例はアクセス拒否の 1020。
- **Cloudflare → オリジン間の失敗**：多くの 5xx エラーが該当。Cloudflare はリクエストを受けたが、オリジンから正常な応答を得られない。
- **DNS 解決段階の失敗**：1000、1001、1016 などは、ドメインやオリジンの名前解決の設定を調べる必要がある。

対処する前に次の3点を記録します。

1. **完全なエラーコード**：最初の数字が 5 というだけでなく、520 と 522 を区別する。対処が異なる。
2. **Ray ID**：エラーページ下部や応答ヘッダーの `Cf-Ray` を、Cloudflare とオリジンの記録の照合に使える。Ray ID は Cloudflare を通る各リクエストの識別情報だが、すべての場合に絶対に一意とは限らない。[Cloudflare の Ray ID の説明](https://developers.cloudflare.com/fundamentals/reference/cloudflare-ray-id/)
3. **発生時刻とタイムゾーン**：分単位で記録し、現地時刻か UTC かを明記する。サーバーログや Cloudflare の分析データと照合するために必要。

さらに、**全員に起きるか、一部の地域・利用者だけか**、**サイト全体か、特定の経路だけか**も記録すると判断が速くなります。特定の URL だけならプログラムの処理、API、遅いクエリを先に調べる価値があります。サイト全体なら DNS、ホスト、ネットワークの接続を先に確認します。

例えば 522 が出て、オリジンの IP へ直接接続すると正常なのに Cloudflare 経由では失敗する場合、ホストのファイアウォールやセキュリティ機器が Cloudflare の IP 範囲を遮断している可能性があります。ただし、最終的にはホストのログと設定で確認してください。[Error 522 の公式確認項目](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/)

### Cloudflare\_error の主なコードを分類する

コードを分類すると、最初に調べる対象や連絡先を決めやすくなります。主な問題は次の3群に分けられます。

**第1群：5xx、オリジンへの接続・応答の問題**

Cloudflare はリクエストを受けたものの、オリジンとの接続や応答に問題があります。Cloudflare は、多くの 5xx エラーについて、まずホスティング会社やサイト管理者に確認を依頼し、コード、完全な URL、発生時刻とタイムゾーンを伝えるよう勧めています。[Cloudflare の 5xx 問題解決ガイド](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

| コード | 意味 | 主な原因 |
| --- | --- | --- |
| 520 | オリジンが空、異常、または Cloudflare が解釈できない応答を返した | プログラムやホストの異常、大きすぎる応答ヘッダー、不正な形式の応答 |
| 521 | オリジンが接続を拒否した | Web サービスの停止、オリジンのファイアウォールによる Cloudflare IP の遮断 |
| 522 | Cloudflare からオリジンへの接続がタイムアウトした | ホストの過負荷、Cloudflare IP の遮断、TCP ハンドシェイクまたはその後の ACK のタイムアウト |
| 523 | オリジンに到達できない | DNS レコードが誤った IP を指す、または Cloudflare とホストの間に経路の問題がある |
| 524 | TCP 接続はできたが、Proxy Read Timeout 内にオリジンが HTTP 応答を返さない | 長い処理、遅いクエリ、ホストのリソース不足 |

524 は TCP 接続の後、既定では 125 秒以内にオリジンから HTTP 応答がないことを示します。大量のレポートの書き出し、画像処理、適切な索引がないデータベースのクエリなどで起こり得ます。まずリクエストを短くする、バックグラウンド処理と状態確認に変える、または対象となる Enterprise プランでタイムアウトの変更を検討します。[Error 524 のタイムアウト条件と対応](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/)

**第2群：SSL の検証問題**

525 と 526 は、Cloudflare が HTTPS でオリジンへ接続しようとしたときに起きます。525 は SSL/TLS ハンドシェイクの失敗、526 は Full (strict) モードでオリジンの証明書を検証できない状態です。[Error 525](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/)／[Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

Cloudflare の SSL/TLS 暗号化モードには、Off、Flexible、Full、Full (strict)、Strict (SSL-Only Origin Pull) があります。Flexible では Cloudflare からオリジンへの通信が HTTP、Full では HTTPS ですが証明書を検証しません。Full (strict) では有効期限内でホスト名が一致し、公的な CA または Cloudflare Origin CA が発行した証明書が必要です。[SSL/TLS の暗号化モード](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

オリジンの証明書が失効、名前が不一致、証明書チェーンが不完全で、Cloudflare が Full (strict) に設定されていると、526 が出る可能性があります。証明書の設定を直すか、[Cloudflare Origin CA の証明書](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)を設置して Full (strict) を使います。Flexible に変えると Cloudflare とホストの間が暗号化されず、リダイレクトのループも起こり得るため、常用の解決策にはしないでください。

**第3群：DNS 設定の問題**

1000、1001、1016 は、DNS またはオリジン名の解決を先に調べるべきコードです。

- **[1000（DNS points to prohibited IP）](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1000/)**：A レコードが Cloudflare IP を指す、またはオリジン側のリバースプロキシが Cloudflare にリクエストを戻してループする場合がある。
- **[1001（DNS resolution error）](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1001/)**：存在しない Cloudflare のドメインへのリクエスト、外部ドメインの CNAME が Cloudflare のドメインを指す場合、CNAME の宛先を解決できない場合などに起きる。
- **[1016（Origin DNS error）](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1016/)**：Cloudflare がオリジンの IP を解決できない。A レコードの不足や、解決できない外部ドメインを指す CNAME が主な原因。

Cloudflare の DNS 管理画面とドメイン設定を先に確認しましょう。サイト移転でホストの IP や CNAME の宛先が変わった後、古い DNS レコードが残っていると 1016 が起こる場合があります。

## Cloudflare\_error の対処手順

問題を調べるときは、一度に複数の設定を変えないようにします。次の順で進め、各段階の判断を記録すれば、次回の発生時にも追跡できます。

**ステップ1：コードを確認し、影響範囲を絞る**

コード、Ray ID、時刻、タイムゾーン、完全な URL を記録します。別のネットワークと端末でも試し、サイト全体か特定の経路だけかを確かめます。`curl -I https://你的網域.com` で状態とヘッダーを見られます。応答に `cf-ray` があれば、そのリクエストは Cloudflare を通っています。[Cloudflare の `cf-ray` 確認方法](https://developers.cloudflare.com/speed/troubleshooting/slow-website/)

*完了の判断*：コード、問題が起きた区間、影響範囲を明確に説明できる。

**ステップ2：DNS とオリジンへの到達を確認する**

Cloudflare の DNS 画面で A レコードや CNAME が正しいホストを指しているか、プロキシの状態も確かめます。オレンジ色の雲なら HTTP/HTTPS 通信が Cloudflare を通り、灰色の雲なら DNS 解決のみです。

次に正しいドメイン名と SNI を保ったまま、オリジンをテストします。例えば次の方法です。

1. `curl --resolve 你的網域.com:443:主機IP https://你的網域.com/` を使う。ホスト IP へ直接接続しつつ、正しい Host と TLS SNI を送る。IP だけに HTTPS の `curl` を実行すると、証明書名やバーチャルホストの設定のため正確に判断できないことがある。
2. ローカルの hosts ファイルに一時的に「ホスト IP とドメイン」の対応を書き、ブラウザーや `curl` で調べてもよい。テスト後はすぐ hosts ファイルを元に戻す。
3. 直接接続は正常なのに Cloudflare 経由で失敗するなら、ホスティング会社にファイアウォール、WAF、レート制限が[Cloudflare の公式 IP 範囲](https://www.cloudflare.com/ips/)を許可しているか確認してもらう。

*完了の判断*：オリジンの正常な応答を確認できるか、応答できない理由を示すログや原因を得られる。

**ステップ3：SSL モードと証明書を確認する**

525、526、または HTTPS のリダイレクトループの場合に、この確認を優先します。オリジンの証明書の有効期間、CN/SAN に対象ホスト名が含まれるか、証明書チェーンが完全か、Cloudflare の暗号化モードがホストに合うかを調べます。Full (strict) ではオリジンの 443 番ポートで、検証条件を満たす証明書を出す必要があります。[Full (strict) の要件](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

`openssl s_client -connect ホストIP:443 -servername あなたのドメイン.com -showcerts` を使えば、オリジンが実際に出す証明書と SNI の動作を確認できます。Cloudflare Origin CA は Cloudflare とオリジンの間だけで使うもので、通常のブラウザーや公的な信頼チェーンで直接調べると信頼されないと表示される場合があります。それだけで Full (strict) に使えないとは言えません。

*完了の判断*：オリジンの 443 番ポート、SNI、証明書の有効期限、ホスト名、Cloudflare の SSL/TLS モードを照合し、テスト後に同じ 525 または 526 が出ない。

**ステップ4：サーバーログを見る**

ホストで Web サーバーのエラーログ（Nginx の `error.log`、Apache の `error_log` など）、PHP やアプリのエラーログ、システムリソースの記録を調べます。ステップ1で記録した時刻と照合し、OOM、プログラムの例外、データベース接続の枯渇、サービスの再起動を探します。Cloudflare とオリジンの間にあるロードバランサー、キャッシュ、ファイアウォールのログも見てください。Web サーバーのログにだけ出るとは限りません。[Cloudflare による 5xx のログ確認の助言](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

Cloudflare HTTP Traffic の Error analytics では、Edge status code または Origin status code で 5xx を絞れます。Log Explorer は、利用できるプランと権限なら Ray ID で検索できます。Error analytics はトラフィックのサンプルなので、ホストのログと突き合わせてください。[Cloudflare の 5xx 分析機能](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

*完了の判断*：発生時刻と一致する具体的なログを一つ示すか、調べたものの該当がなかったログの範囲を明記する。

**ステップ5：修正後に再検証する**

修正したらブラウザーのキャッシュを消してサイトを開き、別のネットワークでも試し、15～30 分間は断続的な再発がないか観察します。元々断続的なエラーなら外部の uptime 監視を加え、時刻と影響範囲を記録できます。

*完了の判断*：観察中に同じコードが再発せず、Cloudflare とホストのステータスコードの傾向が落ち着く。

### Cloudflare のキャッシュを消すだけで終わらせない

キャッシュの削除（Purge Cache）は、コンテンツを更新したのに、訪問者に古い記事、画像、CSS/JavaScript が表示される場合に役立ちます。古いコピーをすぐ更新するため、削除後はオリジンから再取得します。Cloudflare はまず、単一 URL を対象にする Purge by URL を勧めています。必要に応じて prefix、hostname などの範囲も選べます。[Cloudflare のキャッシュ削除方法](https://developers.cloudflare.com/cache/how-to/purge-cache/)

520、521、522、524 はオリジンとの接続や応答、525、526 は TLS 接続、1016 はオリジンの DNS 解決に問題があります。コードに応じた修正が必要で、キャッシュの削除では原因を直せません。サイト全体のキャッシュを削除すると、エッジで応答できていたリソースも次のリクエストで cache miss となり、オリジンへの負荷が増えます。ホストが過負荷なら、削除範囲を慎重に選んでください。

順序は**コードを読む → 担当箇所を判断する → ホストと中間層のログを調べる → 対応する修正をする**と決めます。コンテンツ更新のために一時的にキャッシュを使わない場合は Development Mode も選べます。エッジキャッシュを3時間停止しますが、既存のキャッシュは削除しません。[Development Mode の動作と期間](https://developers.cloudflare.com/cache/reference/development-mode/)

## よくある質問

### Cloudflare\_error は SEO に影響する？

短時間の 5xx エラーですぐに既存の URL が消えるとは限りませんが、Googlebot はクロール頻度を一時的に下げます。サーバーが安定して 2xx を返すようになると、Google は徐々にクロールを増やします。サーバーエラーが続く登録済み URL は、最終的にインデックスから外れる可能性があります。[Google：HTTP ステータスコードがクローラーに与える影響](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)

頻繁で継続する障害は、正常にクロールできるページを減らし、新しい内容の処理を遅らせます。訪問者の離脱やコンバージョンの中断にも直結します。次の3つのデータを照合して頻度を判断できます。

| データ源 | 見る点 | 判断方法 |
| --- | --- | --- |
| Google Search Console → 設定 → クロールの統計情報 | サーバーエラー（5xx）の応答数と傾向 | 5xx の割合が急増、または増え続けていないか |
| GSC → ページのインデックス登録レポート | 「サーバーエラー（5xx）」に分類された URL 数 | 数が増え続けるなら問題が残っている |
| Cloudflare HTTP Traffic／Analytics | ステータスコードごとのリクエスト数と時間分布 | 特定の時間帯や経路に集中していないか |

同じ期間に3か所で一致する急増が見られたら、まずホストの安定性と根本原因を直し、その後クロールとインデックスの回復を見ます。外部の uptime 監視で長期の記録を残すと、ホスティング会社との相談にも役立ちます。

### Cloudflare\_error が出たら先に誰へ相談する？

コードから担当箇所を判断すると、やり取りを減らせます。次の表を最初の目安にしてください。

| エラーの種類 | 最初に相談する相手 | 具体的に聞くこと |
| --- | --- | --- |
| 521、522、523 | ホスティング会社 | ホストは動いているか。ファイアウォールやレート制限が Cloudflare の IP 範囲を遮断していないか |
| 520、524 | サイトの開発担当者とホスティング会社 | プログラムの例外、異常な応答ヘッダー、遅いクエリはあるか。リソースは足りるか |
| 525、526 | ホスティング会社（証明書）と Cloudflare SSL/TLS モードの管理者 | 443 番ポート、SNI、有効期限、ホスト名、証明書チェーンは正しいか |
| 1000、1001、1016 | Cloudflare DNS 設定を確認し、必要ならドメイン・ホストの提供会社 | A/CNAME レコードは正しいか。古いホストや解決できない宛先を指していないか |
| 1020 とアクセス拒否 | Cloudflare のセキュリティ設定の管理者 | WAF、IP アクセスルール、Bot 管理が誤って遮断していないか |

Cloudflare は多くの 5xx で、まずホスティング会社かサイト管理者への連絡を勧めています。コード、Ray ID、発生時刻とタイムゾーン、影響を受けた完全な URL、実施したテストの結果をまとめて伝えます。例えば「`--resolve` で直接接続すると正常、Cloudflare 経由では失敗」という情報があれば、担当者はすぐログを照合できます。

**次にできること**：今回のコード、原因、修正を短い記録に残します。外部の uptime 監視を設け、GSC のクロール統計と Cloudflare の通知を定期的に確認します。記録を積み重ねると、訪問者からの報告前に、繰り返す障害に気付きやすくなります。

サイトの SEO、AI Search、データ計測の現状を詳しく確認したい方は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用・参考リンク

- [Cloudflare：5xx errors](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)：5xx の初期対応、報告に必要な情報、分析機能を確認するために参照。
- [Cloudflare：Error 524](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/)：524 の既定の 125 秒の Proxy Read Timeout と対応方法を確認するために参照。
- [Cloudflare：SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：Full、Full (strict)、Strict (SSL-Only Origin Pull) の違いを確認するために参照。
- [Cloudflare：Error 1000、Error 1001、Error 1016](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/)：DNS 関連のエラーの分類を確認するために参照。本文には各コードの公式ページへのリンクもある。
- [Cloudflare：Purge cache](https://developers.cloudflare.com/cache/how-to/purge-cache/)：まず単一 URL のキャッシュ削除が勧められることを確認するために参照。
- [Google：How HTTP Status Codes Affect Google's Crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)：5xx がクロールとインデックスに与える影響を確認するために参照。
