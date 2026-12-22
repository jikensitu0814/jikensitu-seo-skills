# Cloudflare 522 とは？オリジンサーバーの接続タイムアウトを調べて修復する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-522-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイトを Cloudflare に接続した後、流入、DNS、デプロイに目立つ変化がなくても、突然 `Error 522 Connection timed out` と表示されることがあります。エラーページは Cloudflare が生成しますが、主に調べるべきなのは Cloudflare とオリジンサーバーの間の接続です。対応が遅れれば Googlebot のクロール速度が下がる可能性があり、利用者もサイトを閲覧できません。まずエラーの意味を理解し、オリジンサーバー、遮断規則、ネットワーク設定の順に調べれば、無関係な設定を何度も試さずに済みます。

## Cloudflare 522 が示す状態

522 は、Cloudflare からオリジンサーバーへの接続がタイムアウトしたことを示します。Cloudflare 公式資料は 2 つの発生条件を挙げています。SYN を送信してから 19 秒以内にオリジンの SYN+ACK が届かない場合、または TCP 接続後、資源への要求に対するオリジンの ACK が 90 秒以内に届かない場合です（[Cloudflare Error 522 資料](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/)）。

つまり、訪問者は Cloudflare に接続でき、Cloudflare も要求を実際にサイトのプログラムとデータを動かすオリジンサーバー（origin server）へ送ろうとしたものの、期限内に応答がなかった状態です。Cloudflare のエッジからオリジンまでを対象に、サーバー資源、Web サービス、ファイアウォール、オリジン IP の設定、パケット損失を調べます。

Cloudflare のロゴがエラーページにあっても、Cloudflare 自体の障害とは断定できません。522 はオリジンへの接続の問題を示すものです。サーバーの CPU やメモリ不足、停止した PHP-FPM のワーカー、Cloudflare IP を遮断するファイアウォール、Cloudflare の DNS に残った古いオリジン IP、オリジン側のパケット損失などがよくある原因です。

似たエラーコードとの違いも知ると、調査の方向を絞れます。

| エラーコード | 意味 | 典型的な状況 |
| --- | --- | --- |
| 521 | オリジンが接続を拒否する | Web サービスの停止、ポートの閉鎖、ファイアウォールによる明示的な拒否 |
| 522 | Cloudflare とオリジンの接続がタイムアウトする | サーバーの過負荷、パケットの黙示的な破棄、Cloudflare IP の遮断 |
| 523 | オリジンに到達できない | オリジン IP の変更が DNS に反映されていない、またはネットワーク経路がない |
| 524 | TCP は接続されたが、Proxy Read Timeout までにオリジンから HTTP 応答がない | プログラムやデータベースの長いクエリ、同期処理の長いタスク |

Cloudflare の [52x ステータスコードの説明](https://developers.cloudflare.com/analytics/account-and-zone-analytics/status-codes/)では、521、522、523、524 をいずれもオリジン接続の問題として扱いますが、失敗する段階は異なります。違いを明確にして、長いクエリ、ファイアウォール、DNS の問題を適切な調査経路に分けましょう。

## エラーの発生箇所に合わせて調査順を決める

522 の調査は近いところから、オリジン、接続の遮断、ネットワークと名前解決の 3 層で進めます。まずオリジンが応答するか確認し、規則が接続を止めていないか見て、最後に DNS、ルート、KeepAlive の設定を調べます。観察ごとに範囲を絞れるため、Nginx、ファイアウォール、DNS を同時に変え、原因が分からなくなる事態を防げます。

開始前にエラー時刻とタイムゾーン、完全な URL、サイト全体か一部のパスだけかを記録します。Cloudflare Analytics では 5xx ステータスコード別の流入を見られ、[Origin Analytics](https://developers.cloudflare.com/analytics/account-and-zone-analytics/origin-analytics/)ではオリジン側の TCP 失敗率や失敗の多いエンドポイントも観察できます。後で照合する資料になり、ホスティング会社への連絡にも再現可能な手掛かりとなります。

### オリジンサーバーが過負荷でないか、接続を受けられるか確認する

最初の問いは簡単です。Cloudflare を経由しなくてもオリジンが正常に応答するでしょうか。

外部からオリジン IP を試せますが、試す端末がオリジンへ到達でき、ファイアウォールが Cloudflare IP 以外も許可している必要があります。環境が許せば次の順に確認します。

1. `curl -I --resolve yourdomain.com:443:來源IP https://yourdomain.com` でオリジン IP を指定して HTTPS を要求する。サイトの設計どおり、正常な 2xx や予定されたリダイレクトが返るか確かめる。
2. `nc -vz 來源IP 443` などのポート確認ツールで TCP 443 が接続を受けるか見る。
3. 外部から入れなければ、サーバー内で `curl -I http://127.0.0.1` を使って Web サービスを試す。HTTPS のみなら、実際のローカル upstream や仮想ホストの設定で試す。

外部からはつながらずローカルでは正常なら、Web サービスは動いています。ファイアウォール、ロードバランサー、ネットワーク経路を優先して調べます。ローカルでも応答しなければ、Web サービス、アプリ、サーバー資源から対処します。

原因がサーバー側にあると分かったら、資源とサービスの状態を見ます。

- **CPU とメモリ**：`top` または `htop` でプロセス、load average、空きメモリを調べ、通常時の基準と比べる。load average には I/O 待ちも含まれ、CPU コア数だけで判断できない。`dmesg -T | grep -i oom` で OOM Killer も確認する。
- **Web サービスの状態**：`systemctl status nginx`、`systemctl status apache2` または環境のサービス名で `active (running)` か確かめる。PHP サイトなら実際に使うバージョンの PHP-FPM も調べる。
- **接続数とワーカー**：`ss -s` で全体を見て、必要なら `ss -ant` で多数の `SYN-RECV` が残り続けていないか調べる。PHP-FPM の `pm.status_path` が有効なら、active processes が長時間 `pm.max_children` に近くないか見る。
- **ディスク領域**：`df -h` と `df -i` を実行する。ディスクや inode が満杯になると、一時ファイルやログを書けず応答に影響する。
- **保守と一括作業**：ホスティング会社の保守や機器移転を確認し、大規模なバックアップ、データベース最適化、一括インポートの直後でないか照合する。

`/var/log/nginx/error.log` の `worker_connections are not enough` や `upstream timed out`、PHP-FPM のログにある `server reached pm.max_children setting` は、エラー時刻と照合する価値があります。復旧の判断は、サイトが開けることだけで終えません。通常の流入を代表する期間に外部から安定して要求でき、資源が元の基準へ戻り、同じタイムアウトがログに増えないことを確認します。

### ファイアウォールが Cloudflare IP を遮断していないか確認する

ローカルでは応答するのに外部から入れない場合、2 層目はオリジンの前で Cloudflare の要求が止められていないかを調べます。

遮断する可能性があるのは、サーバーの iptables、nftables、firewalld、ufw、ホスティング会社のファイアウォールや DDoS 対策、fail2ban、CSF などです。HTTP Proxy を使うドメインでは、オリジンに見える送信元は訪問者ごとの IP ではなく Cloudflare IP です。多数の要求が少数の IP から来るため、厳しすぎる速度制限や自動遮断が誤判定する場合があります。Cloudflare はオリジンで全 Cloudflare IP 範囲を許可するよう明確に勧めています（[Cloudflare IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)）。

確認手順は次のとおりです。

1. 遮断と速度制限の規則を見る。iptables なら `iptables -L -n`、CSF なら `csf -g 該IP`、fail2ban なら `fail2ban-client status` と各 jail の状態で banned IP を確認する。
2. 対象の IP を [Cloudflare の公式 IP 一覧](https://www.cloudflare.com/ips/)と比べ、許可規則が IPv4 と IPv6 の両方を含むか確かめる。古い資料から静的な一覧をコピーして使わない。
3. Web サーバーとアプリで信頼するプロキシの送信元を設定した場合に限り、`CF-Connecting-IP` から元の訪問者 IP を復元する。Nginx では `ngx_http_realip_module` を使い、`set_real_ip_from` を Cloudflare IP 範囲に限り、`real_ip_header CF-Connecting-IP` を設定できる。詳しくは [Cloudflare の元の訪問者 IP の復元資料](https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/)を参照する。

公式の IP 一覧と現在の規則を一つずつ照合します。ある規則が原因か試すなら、その規則だけを短時間変更し、確認済みの戻し方を事前に用意します。ファイアウォール全体の停止はサーバーをインターネットへさらし、原因を示す証拠も残しにくくします。

オリジンが Cloudflare 経由の流入だけを扱うなら、Cloudflare IP と必要な信頼できる送信元だけを許可し、オリジン IP が漏れた場合に直接接続されるリスクを減らせます。Cloudflare のオリジン設定ガイドも、それ以外の HTTP/HTTPS 流入を遮断するよう勧めています。ただし監視、デプロイ、管理に必要な例外 IP を先に洗い出し、自分自身を締め出さないようにします。

### DNS、ネットワーク経路、KeepAlive の設定を確認する

3 層目は設定とネットワークです。前の 2 層で原因が見つからない場合に、DNS、経路、KeepAlive をそれぞれ必要な状況で調べます。

**DNS を調べる場面**：ホスティング先やオリジン IP の変更、サイト移転の直後、または Cloudflare 管理画面の DNS レコードと会社から示されたオリジン IP が違う場合です。オレンジの雲で代理するドメインの公開 DNS は通常 Cloudflare の Anycast IP を返します。`dig yourdomain.com @1.1.1.1` の結果をオリジン IP と比較してはいけません。Cloudflare DNS の画面でレコードの値を確認し、会社やサーバーのネットワーク設定にある現在の公開オリジン IP と照合します。Cloudflare 公式資料も、DNS App のオリジン IP と会社が現在割り当てた IP の不一致を、522 のよくある原因に挙げています。

**経路を調べる場面**：522 が全サイトで断続的に起き、資源は正常でファイアウォールの遮断もなく、特定の時間帯に集中する場合です。Cloudflare は、以前エラー発生前にオリジンへ接続した Cloudflare IP に向け、オリジンから MTR や traceroute を実行するよう勧めています。その IP を access log から取得し、たとえば `mtr -rwc 100 <Cloudflare_IP>` を実行します。終点まで継続してパケット損失があるなら、エラー時刻と報告を会社へ渡します。中継点だけで ICMP の損失があり終点が正常なら、その節点の ICMP 応答制限であることが多いものです。

**KeepAlive を調べる場面**：独自のロードバランサーやリバースプロキシがオリジンの前にある、または HTTP keep-alive を無効にしたことがある場合です。Cloudflare はオリジンへの TCP 接続を再利用し、オリジン側でも HTTP keep-alive を有効にするよう求めています（[Cloudflare connection limits](https://developers.cloudflare.com/fundamentals/reference/connection-limits/)）。Nginx の `keepalive_timeout`、Apache の `KeepAlive On` と `KeepAliveTimeout` を確認できます。値は現在のプロキシ、アプリ、資源制限に合わせて評価し、他のサーバーの例をそのまま使わないでください。

設定を変更するときは 3 原則を守ります。

1. 変更前に設定ファイルを保存し、元の値を記録する。例：`cp /etc/nginx/nginx.conf /etc/nginx/nginx.conf.bak-0913`。
2. 変更後は構文確認をしてからサービスを再読み込みする。Nginx なら `nginx -t` を実行してから `systemctl reload nginx` を行う。
3. 前面だけでなくログと直接接続で検証する。再読み込み後にエラーログを見て、`curl --resolve` でオリジンを試す。DNS を更新したなら TTL と実際の名前解決に応じて観察期間を延ばす。

一度に変える設定は一つにし、結果を観察してから次の層へ進みます。これなら復旧後も、どの修正が効いたか分かります。

## 522 の復旧後にも避けたい 3 つの誤判断

サイトが戻っても原因が消えたとは限りません。流入が減ると 522 の発生条件が一時的になくなり、直前に行った対処が効いたように見えることもあります。次のケースは再発につながります。

### サービスの再起動だけで対応を終える

`systemctl restart nginx` やサーバーの再起動は、止まった接続やワーカーを消し、522 を一時的に解消します。しかしメモリリーク、遅いクエリ、プラグインのループ、定期実行の衝突は残り得ます。再起動後に以前のログを調べます。たとえば `journalctl --since "2026-09-13 14:00" --until "2026-09-13 15:00"` と Nginx error log、データベースの slow query log を合わせ、最初の異常を探します。再起動時刻をサポート依頼や事案の記録に残せば、後に一定間隔の再発を比べられます。

ログに応じて次の対処を選びます。

- PHP-FPM ワーカーが尽きたら、各プロセスの実際のメモリ使用量を確認し、`pm.max_children` とサーバー容量を調整する。
- 遅いクエリがデータベースを詰まらせるなら、実行計画、インデックス、アプリのロジックを直す。
- 原因がまだ分からなければ、資源、Web サービス、外部接続の監視と通知を設け、次の事案で現場データを残す。

### 復旧を急いでファイアウォールを緩めすぎる

iptables の規則をすべて消したり、fail2ban を止めたりすればサイトが戻る可能性はありますが、長期のセキュリティリスクを残します。調査は範囲を狭くします。最も疑わしい一つの仕組みを短時間止めて観察し、必要なら Cloudflare IP 範囲に一時的な許可規則を入れます。変更前に規則を保存し、サーバーの既存スケジュールや運用手順で自動的に戻せるようにします。テスト後は [Cloudflare の公式 IP 一覧](https://www.cloudflare.com/ips/)に沿った正確な許可規則に変え、他の保護は続けます。

調整ごとに日付、規則、理由、戻し方を記録してください。「以前はファイアウォールを切ったら直った」という記憶より、次の障害の調査に役立ちます。

### 流入の急増との関係を見落とす

メールマガジンの送信、広告配信、毎日のバックアップ、内容の大量共有と同じ時間帯に 522 が起きるなら、オリジンの容量と同時要求数を調べます。Cloudflare Analytics の要求数、サーバーの CPU・メモリ監視、GA4 のリアルタイム利用者数を同じ時間軸で比べると、さらに調べるべき関係が見えてきます。ただし GA4 にはクローラーや JavaScript を使わない要求がすべて含まれるわけではないため、オリジンのログと Cloudflare のデータでも確認します。

急増によるオリジンの飽和が確認できたら、ボトルネックに応じて PHP-FPM ワーカーとサーバー容量を変え、キャッシュ向きのページでは Cloudflare のキャッシュ命中率を高め、異常なボット流入には速度制限を設けます。変更前には現在の負荷と応答時間を測り、容量の調整でかえってメモリ不足にならないようにします。

短い事案記録を維持し、522 ごとに次を残しましょう。

- 発生時刻と継続時間。
- サイト全体か特定パスかなどの影響範囲。
- その時の資源とオリジンのログの概要。
- 実施した対処と、観察された復旧の条件。

数回分が集まると、繰り返すパターンが見えやすくなります。ホスティング会社とプラン変更や経路調査を話し合う根拠にもなります。

SEO 面の後処理も必要です。Google はネットワークのタイムアウトや接続のリセットを 5xx と同様の可用性の問題と見なし、クロール速度を下げます。長引けば既存のインデックスページにも影響し得ます（[Google のネットワークと DNS エラーの説明](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)）。事案後は Search Console の「ページのインデックス登録」と「クロールの統計情報」で可用性、ホストの状態、クロール傾向を見ます。Google は重要 URL に URL 検査ツールを使うことも勧めています（[Google Search crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)）。修復した重要な新ページは必要に応じて再登録を求められますが、直ちに登録される保証はありません。

## よくある質問

### Cloudflare 522 は Cloudflare の障害？

通常は違います。522 は Cloudflare が期限内にオリジンと必要な通信を終えられないことを意味するため、まずオリジンの負荷、Web サービス、Cloudflare IP の遮断を調べます。

オリジンの指標が正常で、適切な外部の場所から直接接続もでき、同じ地域や複数サイトで同時に問題が起きるなら、[Cloudflare System Status](https://www.cloudflarestatus.com/)で関連する事案を確認します。Cloudflare とデータセンターの間の経路が疑わしい場合は、オリジンから以前接続した Cloudflare IP までの MTR 報告を準備し、エラー時刻とログを Cloudflare とホスティング会社の両方へ伝えます。

### サーバーを再起動して 522 が消えた後も、対応は必要？

必要です。再起動は異常な状態を消しますが、原因を自動的に直しません。次の 3 点を確認してください。

1. 再起動前の資源記録で CPU、メモリ、ディスク領域の異常を見て、OOM 事案も確認する。
2. 再起動前 1 時間の Web サービスのエラーログとデータベースの遅いクエリのログで、最初の異常を探す。
3. 同じ時間帯の流入、クローラーの取得、定期作業を比べ、共通のきっかけがないか判断する。

ログに PHP-FPM の枯渇があれば、プロセスのメモリ使用量と利用可能な RAM に応じて容量を調整します。遅いクエリがデータベースを圧迫するなら、そのクエリとインデックスを直します。原因が見つからない場合も、次の事案で分析できるよう監視と通知は残してください。

### ファイアウォールを一時的に切って試せる？

範囲と時間を限定した管理下の診断としては可能ですが、本番の解決策にはできません。

より安全な順序は次のとおりです。

1. 最も疑わしい一つの仕組み、たとえば fail2ban の特定の jail だけを一時停止し、短時間観察する。
2. 改善しなければ Cloudflare IP 範囲の許可規則を一時的に加える。規則全体を消さない。
3. 変更前に規則を保存し、確実な自動復元を設定する。テスト後は公式 IP 一覧に沿った正確な規則を作り、ほかの保護を維持する。

事案の対処後は調査順を運用文書にまとめ、サーバー資源、Web サービス、外部接続の基本的な監視を設けます。次に 522 が出たときは、最初から試行錯誤せず、事案の証拠に沿って層ごとに原因を探せます。

サイトの SEO、AI Search、データ計測の状況を詳しく確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [Cloudflare：Error 522](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/)：522 が発生する時間条件、主な原因、MTR による調査を確認するため。
- [Cloudflare：Connection limits](https://developers.cloudflare.com/fundamentals/reference/connection-limits/)：Cloudflare とオリジン間の TCP および HTTP keep-alive の制限を確認するため。
- [Cloudflare：IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)：オリジンで Cloudflare IP を許可し、信頼できない接続を制限する方法を確認するため。
- [Cloudflare：Restoring original visitor IPs](https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/)：Nginx の `CF-Connecting-IP` と信頼できるプロキシの設定を確認するため。
- [Google：Debug network and DNS errors for crawlers](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)：ネットワークのタイムアウトが Google のクロールに与える影響を確認するため。
- [Google：Troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)：クロールの統計情報と URL 検査による追加確認を調べるため。
