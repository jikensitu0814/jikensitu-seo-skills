# DNSparseとは？DNSの名前解決の流れとよくある失敗原因を理解する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/dns-resolution-troubleshooting-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイトは稼働しているのに、ブラウザーにはサーバーが見つからないと表示される。ホスティング事業者の管理画面は正常なのに、同僚のパソコンでは開けて自分のパソコンでは開けない。このような状況は、ドメイン名をIPアドレスに変換するDNS照会やキャッシュの段階で起こることがよくあります。DNS_parseという語はDNS情報を読み取り、判断する処理を指します。通過する各段階と失敗の兆候を知っておくと、サイト移転、ホストの変更、CDNの切り替え、メール設定の変更時に、設定、キャッシュ、ドメイン名の入力のどこに問題があるか素早く判断できます。

## DNS_parseはサイトへの接続で何をするのか

DNS_parseは、システムがDNSにドメイン情報を問い合わせ、返された結果を読み取って利用可能なデータに解析する一連の動作と捉えられます。プログラミング言語の関数名、サーバーのエラーログ、ネットワークツールのメッセージなどに現れます。たとえばプログラムが `example.com` を解決しようとして有効な応答を得られなければ、parseやresolveという語を含むエラーが出ることがあります。

インターネット上の機器同士はIPアドレス（例：`203.0.113.10`）を使って通信しますが、人間にとって覚えやすいのはドメイン名です。ブラウザーに `jikensitu.com` を入力すると、コンピューターはまず名前に対応するIPアドレスを取得し、次にTCP接続を確立し、TLSハンドシェイクを終えてHTTPリクエストを送ります。[DNSリゾルバーとネームサーバーの役割分担](https://www.rfc-editor.org/rfc/rfc1034.html)が扱うのは、この前半の照会と応答の読み取りです。Webページの内容は、その後の接続とHTTP通信で取得します。

この違いは原因調査で重要です。サイトに500エラーや真っ白な画面が出る場合、通常はDNSの名前解決は成功しているため、まずホスト側のプログラムとサーバーログを調べます。エラーが `DNS_PROBE_FINISHED_NXDOMAIN`、`ERR_NAME_NOT_RESOLVED`、`getaddrinfo ENOTFOUND` なら、接続はまだホストに届いていません。Nginxの設定を先に変えるのではなく、DNSレコード、NSの委任、キャッシュを優先して確認します。

SEOにもDNSの異常は直接影響します。Googleによれば、DNSエラーが起きるとURLを正常にクロールできません。アクセス不能が続けば、既存のインデックス済みURLが数日以内に削除される可能性もあります。そのため移転中は[GoogleのDNS・ネットワークエラーの調査資料](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)とSearch Consoleで異常を追跡しましょう。

### 1回のDNS名前解決で通る段階

完全な名前解決では、複数の段階を経て応答が得られます。順番に理解すると、問題がどこで起きているか判断しやすくなります。

1. **ブラウザーとOSのキャッシュ**：ブラウザーとOSはDNSや接続の結果を保持する場合があり、WindowsのDNS Clientサービスも結果をキャッシュします。ローカルのhostsファイルは照会結果を直接上書きします。キャッシュに該当する情報があれば外部へ問い合わせないため、以前の応答が表示されることがあります。
2. **再帰リゾルバー（Recursive Resolver）**：通常はISPが提供するDNSか、手動で設定した8.8.8.8や1.1.1.1です。クライアントに代わって後続の照会を行い、TTLに従って結果をキャッシュし、その後の照会に利用します。
3. **ルートサーバーとTLDサーバー**：リゾルバーに利用可能なキャッシュがなければ、まずルートゾーンから `.com` の委任情報を取得し、次に `.com` のTLDサーバーから `example.com` のネームサーバー情報を得ます。この段階で返されるのは委任情報で、WebサイトのIPアドレスではありません。
4. **権威ネームサーバー（Authoritative Nameserver）**：DNSレコードを実際に保持するサービスで、ドメイン登録事業者、Cloudflare、ホスティング事業者などが提供します。ここが返すA、AAAA、CNAME、MX、TXTレコードが、そのドメインのゾーンの権威データです。
5. **レコードの応答とキャッシュへの保存**：応答は来た経路を戻ってリゾルバーとクライアントに届き、各キャッシュはレコードのTTLに従って保存期間を決めます。

混同しやすいのは、権威ネームサーバーとWebホストが別のサービスであることです。ネームサーバーは名前に対応するDNSレコードを返し、サイトのファイルは別の機器に置かれているかもしれません。たとえばDNSはCloudflare、サイトは自前のVPS、メールはGoogle Workspaceという構成もあります。違う管理画面で変更しても設定は反映されません。

## DNS_parseに失敗したときの確認方法

原因調査は、簡単なところから複雑なところへ、手元の機器から外部へ進めます。最初からレコードを大きく変更して新しい問題を作らないためです。多くの場合、次の順番が使えます。

**ステップ1：ドメイン名の入力と登録状態を確認する。** 文字の欠落、余分なハイフン、`.com.tw` と `.com` の取り違え、URLに混じった全角や半角の句読点を調べます。続いてWHOISと登録事業者の管理画面でドメインが有効か確認します。登録事業者やドメインの種類による期限切れの扱い次第では、DNSサービスが停止し、サイトとメールの両方が使えなくなる場合があります。[ICANNのERRPの説明](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)には、対象となるgTLDでのDNS停止規則が示されています。

**ステップ2：ネームサーバーの委任を確認する。** ターミナルで `dig NS example.com +short` を実行します。Windowsでは `nslookup -type=ns example.com` を使えます。返されたNSが、現在レコードを編集している事業者のものか確かめましょう。Cloudflareでレコードを変更しても、NSが以前のホスティング事業者を指したままなら反映されません。委任情報を変更する場所はDNSホスティング側ではなく、ドメイン登録事業者の管理画面です。

**ステップ3：AまたはCNAMEレコードを確認する。** `dig @ns1.yourdns.com example.com A` で権威サーバーに直接問い合わせ、再帰リゾルバーのキャッシュを避けます。ルートドメイン（`example.com`）は従来のDNSではゾーンの頂点にSOAやNSなどのデータがあるため、CNAMEを追加できません。A／AAAAレコード、または事業者が提供するCNAME flatteningやALIASなどの代替機能を使います。`www` とルートドメインの両方に、配備方法に合ったレコードが必要です。また、[同じ名前のCNAMEはほかのデータと共存できません](https://www.rfc-editor.org/rfc/rfc2181.html#section-10.1)。

**ステップ4：TTLの設定を確認する。** `dig example.com` の応答でレコードの前にある数字は、その応答の残りのTTL（秒）です。TTLが86400ならキャッシュは最長1日残ります。レコードの切り替えを予定しているなら、少なくとも既存のTTLの1周期前にTTLを下げ、古いキャッシュが失効してから切り替え、安定後に長い値へ戻しましょう。

**ステップ5：ローカルのキャッシュを消す。** Windowsでは [`ipconfig /flushdns`](https://learn.microsoft.com/en-gb/windows-server/administration/windows-commands/ipconfig) を実行すると、否定応答のキャッシュを含むDNS Client Resolver Cacheが削除されます。macOSでの消去方法はバージョンによって異なります。ブラウザーに古い結果が残るなら、いったん終了して再起動し、ターミナルの照会結果からDNS自体が更新されたか判断します。テスト中に手動で追加したhostsファイルの項目も確認してください。

| 確認項目 | 検証コマンド・方法 | よくある症状 | 修正する場所 |
| --- | --- | --- | --- |
| 入力と登録 | WHOIS照会、URLを1文字ずつ確認 | すべての機器でNXDOMAIN、またはドメインサービスが停止 | 登録事業者の管理画面で確認・更新 |
| NSの委任 | `dig NS example.com` | レコードを変えても全く反映されない | 登録事業者のネームサーバー設定 |
| A／CNAME | `dig @権威NS example.com` | `www` は開くがルートドメインは開かない | DNSホスティング側のレコード |
| TTL | `dig` の応答にある秒数 | 新しいサイトが見える人と古いサイトが見える人がいる | DNSレコードのTTL欄 |
| ローカルキャッシュ | `ipconfig /flushdns` | 自分だけ開けない | サーバーではなく手元の機器 |

見落としやすいのが、名前解決には成功しても答えが間違っている場合です。`dig` で返るIPが以前のホストのものだったり、停止済みのCDNノードを指したりすると、ブラウザーはNXDOMAINではなく接続タイムアウトを表示することがあります。エラー文にDNSが出ないため、ホストの障害と誤解しやすくなります。

### DNS設定を変えたのに反映されないときの見分け方

「DNSが世界中で反映されるには24～48時間かかる」とよく言われますが、これは大まかな目安で、決まった仕組みではありません。実際の待ち時間は元のTTL、リゾルバーのキャッシュ方針、ユーザーが最後に照会した時刻で変わります。TTLが300秒なら、多くのキャッシュは約5分後に再照会できます。一方、TTLが86400秒だった場合、今60秒に変更しても、古い値をすでに保持するリゾルバーは元の期限まで古い応答を返す可能性があります。

キャッシュの失効待ちか設定ミスかは、二段階で比較します。

1. **まず権威サーバーを照会する**：`dig @あなたの権威NS example.com A` で情報の元を直接調べます。新しいIPが返れば、現在のゾーン設定は更新済みで、次は各再帰リゾルバーのキャッシュ失効を待ちます。古い値や空の応答なら、保存漏れ、違うゾーンファイルの編集、別の事業者の管理画面での操作を疑いましょう。
2. **次に異なるリゾルバーを比べる**：`dig @8.8.8.8`、`dig @1.1.1.1`、ISPのDNSでそれぞれ照会します。結果が異なれば、多くの場合はキャッシュの移行期間です。すべてが同じ誤った結果なら、レコード自体を調べ直します。

判断に影響するもう一つの要素が否定応答のキャッシュです。NXDOMAINのような否定応答はSOAレコードの規則に従ってキャッシュされます。タイムアウトなど、有効な応答を得られなかった名前解決の失敗は、[RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html)でリゾルバーに少なくとも1秒、最大5分間のキャッシュが求められています。レコード作成前にテストすると、しばらく古い失敗結果が見えることがあります。まず `dig` で権威サーバーの応答を確認し、複数のリゾルバーと突き合わせると、設定とキャッシュのどちらが原因か早く見分けられます。

サイト移転中は次の順番で進めましょう。

1. 切り替え前に、少なくとも既存のTTLの1周期を見込んでTTLを下げる。
2. 切り替え当日は旧ホストを稼働させたままにし、キャッシュが旧IPを指している間にサービスが止まらないようにする。
3. 権威サーバーと主な公開リゾルバーが新IPを返すことを確認し、[Googleのホスト移転ガイド](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)に沿って旧・新ホストのログとSearch Consoleのクロール状況を観察する。
4. URL構造も変える場合は、[Googleのサイト移転ガイド](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)に沿って恒久的な301または308リダイレクトを設定する。DNSは通信を正しい機器へ導くだけで、古いURLと新しいURLの対応付けはできない。

## よくある質問

### DNS_parseとDNS名前解決は同じですか？

実務ではどちらもDNS情報を読み取って解決する意味で使われることが多いです。DNS_parseはコード、ライブラリー、システムログに現れやすく、プログラムが解析機能を呼び出す動作を指します。一方、DNS名前解決は照会全体を指す一般的な言い方です。

区別したいときは、エラーがどこに出ているかを見ます。ブラウザーの `DNS_PROBE_FINISHED_NXDOMAIN` やシステムの `getaddrinfo ENOTFOUND` なら、まずDNSレコード、委任、キャッシュを調べます。特定のアプリだけにエラーが出て、同じ機器のほかのアプリでは同じドメインを解決できる場合は、そのアプリ固有のDNS設定、接続タイムアウト、コンテナー内の `/etc/resolv.conf`、応答形式の処理を調べます。同じ機器で `dig` を使って同じドメインを照会すると、問題の範囲を切り分けられます。

### DNS_parseに失敗するとサイトは完全に開けなくなりますか？

必ずしもそうではありません。影響の範囲は失敗したレコードの種類と各所のキャッシュ状態によります。

AまたはAAAAレコードが無効ならサイトに接続できない場合があります。ただし、まだキャッシュを持つユーザーはTTLが切れるまで閲覧できるかもしれず、開ける人と開けない人が生じます。`www` のCNAMEが間違っていれば、ルートドメインは正常で `www` から始まるURLだけが失敗し、外部リンクや既存の検索順位があるページにも影響します。

メールとサブドメインは別のサービス経路です。MXレコードは受信先を指定し、SPF、DKIM、DMARCなどのTXTレコードは送信時の認証と到達率に関わります。DNS事業者を変える際は一緒に比較しましょう。`shop.` がECプラットフォーム、`blog.` がブログサービスを指す場合のように、別サービスへ向くサブドメインはそれぞれ独立して失敗することもあります。

調査時に `dig example.com ANY` をレコードの完全な一覧として使うのは勧められません。[RFC 8482](https://www.rfc-editor.org/rfc/rfc8482.html)により、DNSサーバーはANY照会に最小限の情報を返したり、従来の完全な応答を拒んだりできます。A、AAAA、CNAME、MX、TXT、NSを個別に照会すれば、全面的な障害か一部の問題かを判断し、サイトとメールのどちらを優先すべきか決められます。

名前解決が復旧した後は、Search ConsoleのCrawl Statsと主要URLのインデックス状況を引き続き確認します。Googleは再クロールや再登録に固定の日数を示していません。実際の速さはサイトの規模、サーバーへのアクセス可能性、クロールの需要によって変わります。

サイトのSEO、AI Search、データ計測の現状をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 出典・参考リンク

- [RFC 1034：Domain Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)：リゾルバー、ネームサーバー、権威ゾーン、キャッシュを含むDNSの流れを確認する資料。
- [RFC 2181：Clarifications to the DNS Specification](https://www.rfc-editor.org/rfc/rfc2181.html)：CNAMEが同じ名前のほかのDNSレコードと共存できない制約を確認する資料。
- [RFC 9520：Negative Caching of DNS Resolution Failures](https://www.rfc-editor.org/rfc/rfc9520.html)：名前解決失敗時のキャッシュ要件と時間の上限を確認する資料。
- [RFC 8482：Minimal-Sized Responses to QTYPE=ANY](https://www.rfc-editor.org/rfc/rfc8482.html)：ANY照会がDNSレコードをすべて返すとは限らないことを確認する資料。
- [Microsoft：ipconfig](https://learn.microsoft.com/en-gb/windows-server/administration/windows-commands/ipconfig)：Windowsの `ipconfig /flushdns` によるキャッシュ消去を確認する資料。
- [ICANN：Expired Registration Recovery Policy](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)：対象となるgTLDで、期限切れドメインのDNSサービスが停止する規則を確認する資料。
- [Google：Debug Network and DNS Errors for Google's Crawlers](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)：DNSエラーがGoogleのクロールとインデックスに与える影響を確認する資料。
- [Google：Changing Your Web Hosting and SEO](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)：ホスト移転時のDNSとクロールの監視方法を確認する資料。
- [Google：Site Moves and Migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)：URLを変える際の恒久的なリダイレクトの方法を確認する資料。
