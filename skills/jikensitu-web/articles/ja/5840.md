# Cloudflare DNS ガイド、1.1.1.1 とサイトの DNS 管理を区別して正しく設定する

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cloudflare-dns-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

Cloudflare の 1.1.1.1 を見て、サイトの DNS を Cloudflare に任せることと同じだと思う人は少なくありません。実際は役割、設定場所、影響範囲が異なります。一方は端末から指定できる公開 DNS リゾルバー、もう一方はドメイン全体の DNS レコードとネームサーバーを Cloudflare に管理させるサービスです。混同すると、メールの送信や証明書の問題で原因を見誤りがちです。以下では利用場面に合わせて 2 つの経路を説明し、切り替え前の点検と設定手順を紹介します。

## Cloudflare DNS の 2 つの用途、必要な設定方法を選ぶ

DNS はインターネットの電話帳にたとえられます。ブラウザーに `jikensitu.com` のようなドメイン名を入れると、DNS がサーバーの IP アドレスへ変換し、ブラウザーは接続先を知ります。このとき利用者の端末に代わって問い合わせる再帰リゾルバーと、ドメインについての正しい答えを管理する権威サーバーが関わります。Cloudflare は両方を提供しますが、設定場所と影響する人は異なります。

自分のパソコンやスマートフォンでの DNS 解決の速さやプライバシーを気にするなら、端末のネットワーク設定を変更します。サイトの可用性、サブドメイン、CDN、SSL を管理するなら、ドメイン登録業者と Cloudflare の管理画面を使います。両方を独立して、または同時に使えますが、互いの代わりにはなりません。

| 利用場面 | Cloudflare のサービス | 設定場所 | 影響範囲 |
| --- | --- | --- | --- |
| 個人の端末で DNS を解決する | 1.1.1.1 公開再帰 DNS | OS やルーターの DNS 欄 | その端末またはネットワーク内の利用者 |
| サイトのドメインを解決する | Cloudflare の権威 DNS 管理 | 登録業者のネームサーバーと Cloudflare Dashboard | 世界中からそのドメインへの問い合わせ |

### パソコンとスマートフォン向けの 1.1.1.1 公開 DNS

1.1.1.1 と予備の 1.0.0.1 は Cloudflare の公開再帰 DNS です。IPv6 の対応するアドレスは `2606:4700:4700::1111` と `2606:4700:4700::1001` で、各端末のネットワーク設定に直接指定できます。Cloudflare は個人情報を第三者に販売・共有せず、問い合わせ履歴を広告のターゲティングに使わないと約束しています。ただし DNS の問い合わせが暗号化されるのは、対応する端末、ブラウザー、ルーターで DNS over HTTPS（DoH）または DNS over TLS（DoT）を有効にした場合です。これにより通信途中の機器に問い合わせ先のドメインを知られる可能性を減らせます（[Cloudflare 1.1.1.1 Privacy 資料](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)と[暗号化 DNS の資料](https://developers.cloudflare.com/1.1.1.1/encryption/)）。

1.1.1.1 はプライバシーを重視した電話帳と考え、万能の高速化ツールとは考えないでください。インターネットの速さには、ルーターや ISP の品質、接続先サーバーの場所、Wi-Fi の電波、モバイル回線の混雑なども影響し、DNS 問い合わせの数十ミリ秒の差を上回ることがあります。企業や学校のネットワークでは内部ホストを社内 DNS で解決する場合があり、公開 DNS に変えると内部サービスに接続できなくなります。試す前に元の設定を記録し、問題時にすぐ戻せるようにしましょう。

### サイト管理者向けの権威 DNS 管理

ドメインのネームサーバー（NS）を Cloudflare に向けると、ドメイン全体の DNS の回答を Cloudflare の権威 DNS に任せることになります。Cloudflare Dashboard の A、AAAA、CNAME、MX、TXT、SRV などのレコード一覧を管理し、登録業者側の DNS 設定は使わなくなります。端末に 1.1.1.1 を入れることとは全く別です。前者は世界中の訪問者によるドメインの解決、後者は自分の端末からの問い合わせにだけ影響します。

サイトの A、AAAA、CNAME レコードを代理状態（オレンジ色の雲）にすると、HTTP/HTTPS の通信が先に Cloudflare を通り、キャッシュ、SSL/TLS、有効化した DDoS 対策や WAF などを使えます（[Cloudflare Proxy status 資料](https://developers.cloudflare.com/dns/proxy-status/)）。ただし順位、表示速度、防御の成功率を特定の数値で保証するものではありません。実際の成果はオリジンの構成、キャッシュ設定、事業の性質、流入の特徴によります。切り替える前に、オリジン IP を許可リストに入れる外部 API など、既存サービスへの影響を調べてください。

## 切り替え前に DNS レコードと依存するサービスを洗い出す

ネームサーバーを変えると、従来の DNS 業者ではなく Cloudflare が問い合わせに答えます。レコードの欠落や誤りがあれば、サイトが開かない、メールが届かない、SSO や外部サービスの確認に失敗するなど、直接的な問題が起きます。切り替え前の中心となる作業は一つです。現在使うすべての DNS レコードと依存サービスを洗い出し、Cloudflare 側にも正しく用意されているか一件ずつ確かめます。

次の順で整理するとよいでしょう。

1. 現在の DNS 業者から Zone File 全体をエクスポートする。できなければ全レコードの画面を保存する。
2. サイトのホスト、CDN、画像配信、決済、顧客サポートなど、そのドメインにつながるサービスを挙げる。
3. 従業員のメール、ニュースレター、注文通知を含め、ドメインをメールに使っているか調べる。
4. Google Search Console、Microsoft 365、SPF、DKIM、DMARC などの TXT 確認レコードを探す。
5. DNSSEC が有効か確かめる。有効なら、先に登録業者で DNSSEC を無効化するか DS レコードを削除し、ネームサーバー変更と Cloudflare での有効化後に再び有効にする。DNS の連鎖が途切れてドメインを解決できなくなるのを防ぐためです（[Cloudflare の Nameservers 変更に関する公式説明](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）。

洗い出した後、今回がドメイン全体の移転か、Cloudflare の一部機能だけを使う CNAME Setup のような部分的な管理かを判断できます。リストが明確なら、切り替え時の確認点も明確になります。

### 見落としやすいメールと確認用の設定

DNS レコードにはそれぞれ用途があり、メールと所有権の確認は切り替え時に見落としがちです。

| レコードの種類 | 主な用途 | Cloudflare の代理（オレンジ色の雲）を使えるか |
| --- | --- | --- |
| A / AAAA | サイトやサービスの IPv4 / IPv6 アドレス | サイトの HTTP/HTTPS 通信なら代理できる |
| CNAME | サブドメインを別のドメインへ向ける別名 | サイトの HTTP/HTTPS なら代理できる。確認やウェブ以外には DNS Only を使う |
| MX | メールサーバーの場所 | 代理できない。通常の SMTP は Cloudflare Proxy を通らない |
| TXT | SPF、DKIM、DMARC、サイトの所有権確認 | 代理と無関係で、正しい値を入れる |
| NS | サブドメインに別のネームサーバーを指定 | 代理できず、通常はサブドメインの委任に使う |

オレンジ色の雲を使えるのは、サイトの HTTP/HTTPS を扱う A、AAAA、CNAME です。MX や `mail.example.com` など SMTP 関連のホストは DNS Only のままにします。通常の Cloudflare Proxy は SMTP を転送しないためです（[Cloudflare のメールレコード設定資料](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/)）。サイトのホストを代理しても、メール用ホストは灰色の雲にするのが実務上の重要な点です。

TXT も欠かせません。SPF、DKIM、DMARC は受信側がメールの真正性を判断する材料です。欠落や値の誤りがあると、送信したメールが迷惑メールと判定される可能性があります。Google、Microsoft 365、Zoom、Slack などは TXT や CNAME でドメイン所有権を確認します。値がランダムな文字列に見えても、失うと連携が止まることがあります。自動インポートだけに任せず、現在のメール業者と外部サービスの公式資料を見て、Cloudflare 側の値を一件ずつ照合しましょう。

## サイトの DNS を Cloudflare に移す手順

点検後、ドメインを Cloudflare に接続する作業はおおむね 6 ステップです。画面は更新されるため、操作時は [Cloudflare のサイト追加に関する公式ガイド](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/)も確認してください。

1. Cloudflare アカウントに登録またはログインし、Dashboard で「Add a site」を選び、`example.com` など対象ドメインを入れる。`http://` やサブドメインは不要。
2. 必要なプランを選ぶ。個人サイトやテストなら Free から始められる。高度な機能と制限は現在のプラン説明を確認する。
3. Cloudflare が公開 DNS レコードを自動検出してインポートする。先ほどの一覧と比べ、欠けたものを手動で追加し、用途に合わせて雲の色を決める。
4. Cloudflare が専用ネームサーバーを 2 台割り当てる。`<name>.ns.cloudflare.com` の形式で画面に示される。
5. GoDaddy、Namecheap、Gandi、PChome、TWNIC の代理業者など、利用中の登録業者で DNS またはネームサーバーの設定を開き、以前の NS を Cloudflare の 2 台へ変更する。
6. Cloudflare Dashboard で確認を待つ。「Active」になれば切り替えが成功している。登録業者での変更が有効になるまで最大 24 時間かかることもある。

この段階へ進む前に DNSSEC をもう一度確認します。以前から有効なら、登録業者で DNSSEC を無効化するか DS レコードを削除してから NS を変更し、Cloudflare でドメインが有効になった後、公式手順に沿って再び有効にします。

### インポート後は用途別に各レコードを確かめる

自動インポートは便利ですが、その時点で公開されているレコードしか見つけられません。TTL が長い、以前一時的に停止した、別のサブドメインの DNS 業者に置いたレコードなどは漏れる可能性があります。洗い出した一覧を基準に用途ごとに確認します。

- **サイトのホスト**：ブラウザーでトップページと主なサブドメインを開く。CDN が必要なら代理を有効にできる。公開の HTTP/HTTPS 管理画面では、オリジンに合わせて代理とアクセス制御を設計する。灰色の雲はオリジン IP を直接公開するため、保護策と考えない。
- **メールの送受信**：MX、`mail`、`smtp`、`imap`、`pop` などは灰色の雲にする。試験メールを送り、受信も確認する。
- **API と Webhook**：外部サービスが自社ドメインを呼ぶ場合、送信元 IP の許可リストが必要か確認する。代理を使うと外から見える IP が Cloudflare になるため、状態に注意する。
- **確認用の TXT**：SPF、DKIM、DMARC、GSC、Microsoft 365 などの文字列を一つずつコピーして比較し、余計な空白や引用符がないか見る。

判断の原則は、サイトの HTTP/HTTPS を扱うレコードは CDN、WAF、SSL/TLS などを使うため代理を検討でき、メール、ドメイン確認、HTTP Proxy と互換性のないサービスは灰色の雲を使うことです。灰色の雲では DNS がオリジン IP を返すので、オリジンの保護にはなりません。

### 切り替え後に DNS と証明書を確認する

ネームサーバー変更後、Cloudflare から有効化の通知メールが届いても、それは NS が Cloudflare を指したことを示すだけで、全サービスの正常動作を保証しません。少なくとも次を確認します。

- `dig`、`nslookup`、公開の DNS 検索サイトなどで各レコードが期待する値を返すか調べ、複数地域から変更の反映を試す。
- メインドメインとよく使うサブドメインをブラウザーで開き、オリジンまたは代理へ正しく接続するかを見る。Always Use HTTPS を有効にした場合は HTTP が HTTPS へ転送されるかも確かめる。
- 試験メールを送受信し、MX、SPF、DKIM が保たれているか確認する。Google Workspace や Microsoft 365 を使う場合は、管理画面のドメイン状態も見る。
- 代理と HTTPS を使うなら、Cloudflare の SSL/TLS 設定で暗号化モードを見る。Off、Flexible、Full、Full (Strict) などがあり、Full (Strict) はオリジンの証明書を検証する。有効な公開 CA または Cloudflare Origin CA の証明書を使える（[Cloudflare SSL/TLS encryption modes 資料](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)）。原則として Full または Full (Strict) を目指す。
- Edge Certificates が発行済みか調べる。長時間発行されなければ、ドメインの有効化、DNS、CAA を確認してから公式の証明書に関するトラブルシューティングを行う。

通知メールだけで完了と判断せず、サービスごとに試すと、漏れたレコードや設定の衝突を早く見つけられます。

## 端末で 1.1.1.1 を使う前に速度とプライバシーを考える

個人の端末へ話を戻しましょう。Windows、macOS、iOS、Android はネットワーク設定から DNS を指定できます。操作は異なっても、接続中のネットワークの DNS 欄を公開 DNS のアドレスへ変える点は同じです。変更前に次を比較します。

- **プライバシー方針**：問い合わせ履歴を保管、販売、分析するか。1.1.1.1 は個人情報を販売せず、広告にも利用せず、定期的に第三者の監査を受けると説明している（[Cloudflare 1.1.1.1 プライバシーの概要](https://developers.cloudflare.com/1.1.1.1/privacy/)）。
- **暗号化への対応**：端末やブラウザーが DoH、DoT に対応し、有効にしているか。これらを使った場合に限り DNS の問い合わせが暗号化される。
- **地域での接続品質**：業者の拠点が近くにあるかは遅延に関わる。差は同じネットワークで測って判断する。
- **互換性**：社内ネットワーク、自宅の NAS、ルーターのサービス、セットトップボックス、家電では ISP の DNS を前提とすることがある。自動取得か手動指定か、現在のアドレスを事前に記録し、内部サービスや企業 VPN に入れない場合に戻せるようにする。

### パソコンとスマートフォンでの基本設定

どの端末も「ネットワーク / Wi-Fi」の現在の接続から DNS 欄へ進み、`1.1.1.1` と予備の `1.0.0.1` を入力します。IPv6 なら `2606:4700:4700::1111` と `2606:4700:4700::1001` です。

- **Windows 11 / 10**：設定 → ネットワークとインターネット → Wi-Fi または Ethernet → 接続 → DNS サーバーの割り当てを手動へ変え、アドレスを入力する。新しい版では暗号化方式も選べ、DoH を有効にできる。
- **macOS**：システム設定 → ネットワーク → 接続 → 詳細 → DNS で IPv4 と IPv6 を追加する。
- **iOS / iPadOS**：設定 → Wi-Fi → 現在の接続の「i」→ DNS を手動へ変更する。モバイル回線でも暗号化 DNS を使うなら Cloudflare の 1.1.1.1 + WARP App を使える。
- **Android**：設定 → ネットワークとインターネット → プライベート DNS → プロバイダーのホスト名に `one.one.one.one` を入れる。Wi-Fi とモバイル通信の両方に適用される。

IP を入力しただけでは暗号化 DNS を使っているとは限りません。対応する方法で端末、ブラウザー、ルーターの DoH または DoT を有効にしたか確かめます。OS の画面は頻繁に変わるため、[1.1.1.1 setup 公式資料](https://developers.cloudflare.com/1.1.1.1/setup/)で自分の端末の手順を確認するのが確実です。

### WARP や家族向け DNS が必要な場面

1.1.1.1 に変えるだけでは、DNS リゾルバーが変わるだけです。ドメイン名の解決に関するプライバシーと速さには関わりますが、通信全体は暗号化されません。Cloudflare には目的の異なるサービスもあります。

| サービス | アドレス / 名前 | 主な用途 | 保護の内容 |
| --- | --- | --- | --- |
| 標準の 1.1.1.1 | 1.1.1.1 / 1.0.0.1 | 公開再帰 DNS | 内容はフィルタリングしない。DoH または DoT を使えば DNS 問い合わせを暗号化 |
| 1.1.1.1 for Families の悪意あるサイトの遮断 | 1.1.1.2 / 1.0.0.2 | マルウェア、フィッシングのドメインを遮断 | DNS でのフィルタリング。成人向け内容は対象外 |
| 1.1.1.1 for Families の保護者向けモード | 1.1.1.3 / 1.0.0.3 | 悪意あるサイトと成人向け内容を遮断 | 家族や子どもの端末向け DNS フィルタリング |
| 1.1.1.1 + WARP | アプリ型のサービス | 端末から Cloudflare への通信と DNS を暗号化 | Cloudflare ネットワークを通る暗号化された経路 |

DNS のアドレスだけを変えても、ほかの通信はこれまでの ISP を通ります。DNS の問い合わせを守るには、対応する端末で DoH または DoT も有効にします。WARP は端末の通信と DNS を暗号化して Cloudflare へ送るため、一般的な VPN に近い体験ですが、商用 VPN のように出口の国を選ぶ機能はありません（[Cloudflare WARP modes 資料](https://developers.cloudflare.com/warp-client/warp-modes/)）。家族向け DNS フィルタリングは既知の悪意あるドメインを解決時に遮断しますが、すべての脅威を網羅しません。OS の更新、ブラウザーの安全設定、信頼できるウイルス対策も必要です。DNS は防御の一層であり、完全なセキュリティ対策ではありません。

## よくある質問

### Cloudflare DNS とは？

Cloudflare DNS は 2 種類のサービスを含みます。一つは個人の端末から使う 1.1.1.1 公開再帰 DNS、もう一つはドメインの DNS レコードとネームサーバーを管理する権威 DNS です。端末なら OS の DNS 欄、ドメインなら登録業者のネームサーバーと Cloudflare Dashboard を設定します。互いに代わるものではありません。

### 1.1.1.1 DNS の使い方は？

端末のネットワーク設定で DNS を `1.1.1.1` と `1.0.0.1` にします。IPv6 は `2606:4700:4700::1111` と `2606:4700:4700::1001` を使います。企業ネットワークなどで問題が起きたときに戻せるよう、元の値を記録してください。DNS 問い合わせの暗号化には、対応する端末で DoH または DoT も有効にします。OS の画面は版によって違うため、Cloudflare の最新の [1.1.1.1 setup 資料](https://developers.cloudflare.com/1.1.1.1/setup/)を見てください。

### 1.1.1.1 DNS は安全？

プライバシーの面で Cloudflare は、1.1.1.1 利用者の個人情報を販売せず、問い合わせ履歴を広告に使わないと約束し、DoH と DoT にも対応しています。対応する端末で有効にすれば、途中の機器に DNS の問い合わせを盗み見られるリスクを減らせます。ただし安全性は端末やアプリの更新、接続するネットワーク、パスワードの強さにも左右されます。1.1.1.1 は DNS の保護を強めますが、OS の更新、ウイルス対策、二要素認証などの代わりにはなりません。

サイトの SEO、AI Search、データ計測の状況を詳しく確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [Cloudflare 1.1.1.1 Public DNS Resolver Privacy](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)：公開リゾルバーのプライバシーの約束とデータ保持を確認するため。
- [Cloudflare Encrypt DNS traffic](https://developers.cloudflare.com/1.1.1.1/encryption/)：DoH、DoT、ODoH の暗号化条件を確認するため。
- [Cloudflare Full DNS setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)：ドメインの追加、DNSSEC の無効化、ネームサーバーの変更、有効化を確認するため。
- [Cloudflare Proxy status](https://developers.cloudflare.com/dns/proxy-status/)：代理できるレコード、HTTP/HTTPS の範囲、DNS Only の動作を確認するため。
- [Cloudflare Set up email records](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/)：メールレコードと SMTP の代理に関する制限を確認するため。
- [Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：Flexible、Full、Full (Strict) のオリジン側の暗号化の違いを確認するため。
- [Cloudflare WARP modes](https://developers.cloudflare.com/warp-client/warp-modes/)：DNS only と WARP の通信暗号化モードを確認するため。
