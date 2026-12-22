# DNS の設定方法、サーバーの選択から反映確認まで

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/dns-setup-ja/) · 2026-12-06 UTC · [主題參考](../../references/dns.md)

インターネットにつながらない、メールを突然受信できない、サーバーを替えたのにサイトに古い内容が出る。こうした状況には DNS 設定が関わることが多くあります。DNS はインターネットの住所録です。設定が間違っていたり、別の場所を変更したりすると、利用者が目的のサイトに届かず、ウェブの流入やメールにも影響します。端末側とドメイン側の役割を先に区別し、それぞれ正しく設定・検証すれば、見当違いの場所を何度も調整せずに済みます。

## 端末側 DNS とドメイン側 DNS の設定目的を区別する

DNS（Domain Name System）は、`jikensitu.com` のような人が読めるドメイン名を、ブラウザーやメールサーバーが接続できる IP アドレスに変換します。端末側とドメイン側は混同されやすい二つの設定場所です。操作する前に役割を確認しましょう。

**端末側の DNS 設定**：パソコン、スマートフォン、タブレットが、どの DNS リゾルバーで名前を調べるかを変えます。名前解決の速さ、ISP の DNS 障害時の代替手段、暗号化された照会への対応など、その端末でのネット利用に影響します。OS のネットワーク設定や Wi-Fi の詳細にあります。

**ドメイン側の DNS レコード**：ドメインの問い合わせに対して返す答えを変えます。権威 DNS サーバーは、A レコード（IPv4）、AAAA レコード（IPv6）、MX レコード（メールサーバー）などを返します。通常はレジストラや DNS ホスティングの管理画面で変更し、訪問者がサイトを見つける方法に影響します。A と AAAA はそれぞれ IPv4 と IPv6、MX はメール配信に使います。[Cloudflare の DNS レコードの説明](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/)を項目の用途を調べる入口にできます。

訪問者からサイトが開かないと言われたとき、管理者が自分のパソコンの DNS だけを変えても、通常は自分の照会経路が変わるだけです。ドメインが外部へ返すレコードは直りません。問題がその端末の名前解決にあるか、ドメインの公開された結果にあるかを判断してから、変更する側を選びましょう。

### ドメインを設定する前に揃える情報

ドメイン側の A、MX、TXT、ネームサーバー（NS）を変更する前に、次を準備すると誤りを減らせます。

- **サーバーやサービスの提供者が指定する値**：サイトの IPv4 アドレス（A レコード用）、メール事業者が指定する MX のホスト名と優先順位、SPF/DKIM/DMARC の TXT 内容など。提供者の公式文書どおりに入力してください。一文字違うだけで、メールが返送されたりサイトへ接続できなかったりします。
- **現在のレコードの記録**：変更前に画面を保存するか、ゾーンファイル（Zone File）を書き出して旧い値を残し、元に戻せるようにします。サーバー移転時に旧 IP や MX を誤って消すと、復旧に時間がかかります。
- **影響範囲の評価**：A の変更はサイト、MX の変更はメールの送受信、TXT の変更はメール認証や外部サービスの所有権確認に影響します。NS は権威 DNS の接続先を変えるため、切り替え前に新しい DNS 事業者へゾーン全体を用意しなければ、サイトやメールを解決できなくなります。
- **現在の TTL**：TTL（Time To Live）は再帰リゾルバーが応答をキャッシュする時間を決めます。提供者が認めるなら、移転や大きな変更の前に 300 秒などへ下げ、安定後に戻します。働きは [DNS レコード項目の文書](https://developers.cloudflare.com/dns/manage-dns-records/)を参照できます。

レコードにはそれぞれ用途があります。公共 DNS の `8.8.8.8` は端末が使うリゾルバーの例であり、ドメインのレコード欄へ入れる値ではありません。A レコードには公共 DNS でなく、サイトの元サーバーの IPv4 アドレスを入れます。

## 公共 DNS は速度、プライバシー、安全性で選ぶ

公共 DNS の選択では、速度だけを見ません。所在地から最寄りの拠点までの経路、ISP との接続品質、サービスの信頼性、プライバシー方針、DNS over HTTPS（DoH）や DNS over TLS（DoT）への対応などが実感を左右します。

次の三つは台湾の利用者によく選ばれます。アドレス、対応方法、プライバシー方針は各社の最新の公式文書で確認してください。

| サービス | IPv4 アドレス | IPv6 アドレス | 特徴 |
| --- | --- | --- | --- |
| Google Public DNS | 8.8.8.8 / 8.8.4.4 | 2001:4860:4860::8888 / 2001:4860:4860::8844 | 世界的な公共リゾルバー。DoH／DoT と DNS64 に対応。[公式設定文書](https://developers.google.com/speed/public-dns/docs/using)にアドレスと用途を掲載 |
| Cloudflare | 1.1.1.1 / 1.0.0.1 | 2606:4700:4700::1111 / 2606:4700:4700::1001 | DoH／DoT に対応。個人情報を販売せず、その情報に基づく広告も行わず、限定的な取引・デバッグログは 25 時間以内に削除すると表明 |
| 中華電信 HiNet | 168.95.1.1 / 168.95.192.1 | 2001:b000:168::1 / 2001:b000:168::2 | 中華電信の文書に、固定回線のデュアルスタックサービスで手動設定する DNS として掲載。適用条件と契約プランは要確認 |

Cloudflare の Public Resolver に関するプライバシーの約束、暗号化方法、ログの保持範囲は[公式プライバシー文書](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)で確認します。Google Public DNS のアドレスと DoH／DoT 対応は [Google Public DNS の文書](https://developers.google.com/speed/public-dns/docs/using)、中華電信の IPv4・IPv6 アドレスは[公式 IPv6 利用者向け接続資料](https://www.cht.com.tw/home/campaign/Hinet/download/HiNet-IPv6_User_Guide.pdf)で照合できます。

遅延が最も気になるなら、実際に使うネットワークで候補を測ります。プライバシーと暗号化を重視するなら Cloudflare 1.1.1.1、世界的な公共リゾルバーを使いたいなら Google 8.8.8.8 を検討できます。同じ端末で複数のサービスの名前解決速度とページの読み込みを何度か比べ、ping 一回だけで決めないでください。

### 端末によって入力欄の形式が異なる

OS によって DNS の入力欄が異なり、形式を間違えると接続できません。

- **Windows と iOS**：手動 DNS 欄には `1.1.1.1`、`8.8.8.8` や対応する IPv6 など、IP アドレスを入力できます。
- **Android（Android 9 以降）**：組み込みのプライベート DNS は DNS over TLS を使います。提供者のホスト名を求める欄には IP でなくホスト名を入れ、Google は `dns.google`、Cloudflare は `one.one.one.one` を使えます。Android の画面や VPN 設定は版、メーカー、管理方針によって異なるため、端末と提供者の文書を確認します。

初めて設定するときは、OS の入力欄が IP とホスト名のどちらを求めるか先に確かめましょう。別の環境向けの手順をそのまま写して失敗せずに済みます。

## Windows、iPhone、Android で DNS を設定する

操作前に現在の DNS を画面保存するか書き留めてください。変更後にページが開かない、ログインできないなどの問題が出たら元へ戻し、DNS 以外の原因を切り分けられます。以下は主な版での手順です。古い OS やメーカー独自の画面では、近い名称のメニューを探してください。

### Windows 10 と Windows 11 の設定手順

両方とも DNS を手動指定できます。[Microsoft のネットワーク設定文書](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows)によると、OS レベルの DNS over HTTPS は Windows 11 で利用できます。

1. スタート → 設定 → ネットワークとインターネットを開く。
2. 利用中の Wi-Fi または Ethernet を選び、接続しているインターフェースの詳細へ進む。
3. DNS サーバーの割り当てで編集を押し、自動（DHCP）から手動へ切り替える。
4. IPv4 を有効にし、優先 DNS に確認済みの主要アドレス（例 `1.1.1.1`）、代替 DNS に予備のアドレス（例 `1.0.0.1`）を入力する。
5. Windows 11 で提供者が DoH に対応するなら、DNS over HTTPS でオン（自動テンプレート）かオン（手動テンプレート）を選び、暗号化できない場合に平文へ戻すかも決める。
6. 保存し、ネットワークの詳細に新しい DNS が表示されることを確かめる。
7. 接続し直す。端末のキャッシュを消す必要があれば、管理者として `ipconfig /flushdns` を実行する。

DNS だけを変更するなら、固定 IP、サブネットマスク、既定ゲートウェイを同時に設定しないでください。IP の割り当てを DHCP のままにすれば、ネットワークの設定不一致で LAN やルーターにつながらなくなることを防げます。

### iPhone と iPad は指定した Wi-Fi だけに適用する

iOS/iPadOS の手動 DNS は、選択した Wi-Fi にだけ適用されます。別の Wi-Fi やモバイル回線には引き継がれません。Cloudflare の[iOS 設定文書](https://developers.cloudflare.com/1.1.1.1/setup/ios/)と Google の[端末設定文書](https://developers.google.com/speed/public-dns/docs/using)もこの制限を説明しています。

1. 設定 → Wi-Fi を開き、現在の接続先の右にある ⓘ を押す。
2. 下へ進んで「DNS を構成」を開き、自動から手動に切り替える。
3. 「サーバを追加」で確認済みのアドレス（例 `1.1.1.1`）を入力し、必要なら予備の `1.0.0.1` も加える。
4. 既存の DNS があれば、自宅のルーター、会社の IT、構成プロファイルが指定したものか調べる。不要と確認してから消し、複数のリゾルバーを混在させない。
5. 右上の保存を押し、Wi-Fi 画面で接続が続いていることを確認する。
6. ブラウザーでページを試す。Cloudflare 1.1.1.1 なら `https://1.1.1.1/help` を開いて接続を確認できる。

Wi-Fi ごとに設定が必要です。iOS の手動設定でモバイル回線用の独自 DNS は指定できません。すべてのネットワークで同じ DNS が必要なら、DNS を指定できる VPN アプリや事業者のアプリを検討し、その VPN・プライバシー権限と管理方法を理解してください。iCloud Private Relay は独自の DNS リゾルバーを選ぶための設定ツールではありません。

### Android のプライベート DNS 欄で設定する

Android 9 以降はプライベート DNS（Private DNS）に対応し、提供者のホスト名を設定すると Wi-Fi とモバイル回線で利用できます。Google と Cloudflare の公式文書は、この方法を DNS over TLS の設定として説明しています。ただし VPN、端末管理、事業者のネットワーク方針が設定を上書きする場合があります。

1. 設定 → ネットワークとインターネットを開く。メーカーによっては「接続」や「無線とネットワーク」と表示される。
2. プライベート DNS を探す。「詳細設定」や「その他の接続設定」に入っている場合もある。
3. 「プライベート DNS プロバイダのホスト名」を選ぶ。
4. 提供者が公式に示すホスト名を入力する。例えば次のとおり。
   - Cloudflare：`one.one.one.one`
   - Google：`dns.google`
5. 保存する。無効と表示されたら、綴り、接続、VPN・端末管理設定を確かめる。
6. ブラウザーで接続を確認する。

保存後にネットワークへはつながるのにページが開かない場合は、プライベート DNS を自動またはオフに戻します。接続が回復してからホスト名と提供者の状態を調べましょう。会社や学校の強制的な DNS フィルター、VPN と衝突することもあります。

## テストで DNS 設定の反映を確かめる

変更後はページが開くだけでなく、端末が実際に使う DNS と、ドメインが返すレコードを調べます。再接続し、必要なら DNS キャッシュを消してから、繰り返し実行できる方法で確認します。

**端末側を確認する方法**：

- `https://1.1.1.1/help`：Cloudflare の[接続確認ページ](https://developers.cloudflare.com/1.1.1.1/check/)を開くと、DNS の照会が 1.1.1.1 を経由しているか、どのデータセンターが応答したかが表示される。
- Windows では `Get-DnsClientServerAddress` で各インターフェースに設定された DNS を見てから、`Resolve-DnsName jikensitu.com` で既定の DNS が答えるか試す。特定のサービスと比較するなら `Resolve-DnsName jikensitu.com -Server 1.1.1.1` を使う。[Microsoft の Resolve-DnsName 文書](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname)によれば、`-Server` を省くとインターフェースの DNS サーバーへ照会する。
- macOS/Linux は `dig jikensitu.com` または `nslookup jikensitu.com` を実行する。`dig` の `SERVER` 欄には利用したリゾルバーが表示され、`dig @1.1.1.1 jikensitu.com` ならサービスを指定して試せる。

**ドメイン側を確認する方法**：

- `dig` や `nslookup` で異なる DNS を指定し、`dig @1.1.1.1 jikensitu.com` と `dig @8.8.8.8 jikensitu.com` などの戻り値を比べ、新しい IP と一致するか調べる。
- [DNS Checker](https://dnschecker.org) などで各国の拠点の結果をまとめて見て、変更が広がったか判断する。
- MX と TXT は `dig MX yourdomain.com`、`dig TXT yourdomain.com` で調べ、管理画面の値と一致するか確かめる。リゾルバーを指定するなら `@1.1.1.1` などを加える。

端末とドメインの双方で期待した結果を確認できて初めて、対象範囲に新しい設定が反映されたと判断しやすくなります。

### ドメインのレコード変更後は伝播時間を見込む

ドメイン側の DNS レコードは、世界中で同時には変わりません。再帰リゾルバーが既存の応答を TTL 中にキャッシュするため、反映時期は元の TTL、旧い答えを取得したか、端末やアプリのキャッシュによって変わります。

- **レコード自体の TTL**：300 秒（5 分）や 86400 秒（24 時間）などが使われますが、利用可能な範囲は DNS 事業者とレコードの種類によります。長いほど旧い値を持つリゾルバーが再照会するまで時間がかかります。
- **再帰リゾルバーのキャッシュ状況**：変更前に旧いデータを取得した場合、通常はその応答の残り TTL が切れるまで待ってから再照会します。変更後に初めて尋ねたリゾルバーは新しい値を得ます。
- **端末とアプリのキャッシュ**：OS、ブラウザー、アプリも別にキャッシュを持ちます。再接続やアプリの再起動を試し、指定したリゾルバーでの照会と権威 DNS の値を比べます。

実務では、先に TTL を下げ、レコードを変更し、安定後に TTL を戻す順序が役立ちます。提供者が対応するなら、移転前に A レコードの TTL を 300 秒にし、切り替え日に新しい IP を設定し、サイトとメールが安定したら必要に応じて 3600 秒以上へ戻します。切り替え中は、ロールバックが不要と確認するまで旧いサーバーやメールサービスを動かしておき、MX、SPF、DKIM などを早く消しすぎないでください。

数分で必ず反映すると約束しないでください。元の TTL に沿って観察し、時間を過ぎても揃わなければ、指定リゾルバー、権威 DNS、管理画面のレコードを順に調べます。サービスが安定するまでは旧い値と元に戻す方法を残します。

## よくある質問

### 最も速い DNS はどれですか

誰にとっても最速の DNS はありません。所在地から拠点までの経路、ISP とリゾルバーの接続品質、対象サイトの CDN、その時点のネットワーク混雑で体感は変わります。同じ `8.8.8.8` でも、台北の固定回線と遠方のモバイル回線では結果が違うことがあります。Cloudflare 1.1.1.1、Google 8.8.8.8、HiNet 168.95.1.1 など、確認できるサービスから始め、自分が使う環境で名前解決と実際の利用を複数回比べてください。ping 一回や速度測定サイト一回だけでは決められません。

### 中華電信の DNS アドレスは何ですか

中華電信 HiNet の[公式 IPv6 利用者向け接続資料](https://www.cht.com.tw/home/campaign/Hinet/download/HiNet-IPv6_User_Guide.pdf)には、固定回線のデュアルスタックサービスで手動設定する IPv4 として `168.95.1.1`、`168.95.192.1`、IPv6 として `2001:b000:168::1`、`2001:b000:168::2` が記載されています。法人回線や別の契約では専用の設定もあり得るため、利用前に同社の最新情報やサポートで確かめましょう。これらは端末側のリゾルバー用で、ドメインのレジストラの A・MX 欄には入力しません。

### スマートフォンの DNS はどう設定しますか

iOS と Android では手順が異なるため、操作前に現在の値を控えましょう。

- **iPhone／iPad**：設定 → Wi-Fi → 接続中の Wi-Fi の ⓘ → DNS を構成 → 手動、と進み、DNS サーバーの IP を追加して保存する。この設定はその Wi-Fi にだけ適用される。
- **Android 9 以降**：設定 → ネットワークとインターネット → プライベート DNS → プロバイダのホスト名、と進み、Cloudflare の `one.one.one.one` や Google の `dns.google` など、公式のホスト名を入れて保存する。通常は Wi-Fi とモバイル回線に適用されるが、VPN や端末管理の方針が上書きする場合もある。

設定後にネットへつながらない、アプリへログインできない場合は、DNS を自動またはプライベート DNS をオフに戻してください。接続が回復してから、入力形式、VPN、サービスの状態を調べます。

### 1.1.1.1 の DNS は安全ですか

Cloudflare の[公式 Public Resolver プライバシー文書](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)によると、1.1.1.1 は暗号化された DNS に対応し、利用者の個人情報を販売したり、その情報で広告を配信したりしないと表明しています。限定的な取引・デバッグログは 25 時間以内に削除します。通信と保存のリスクは下げられますが、DNS だけで OS の更新、アプリの修正、多要素認証、フィッシング対策、ブラウザーの安全設定を置き換えることはできません。導入前に個人・組織の規制対応、プライバシーの好み、ネットワーク環境から判断しましょう。

サイトの SEO、AI Search、データ計測の現状をさらに確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/) をご覧ください。

## 引用・参考リンク

- [Cloudflare DNS record types](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/)：A、AAAA、MX、TXT、NS、TTL の用途を確認。
- [Google Public DNS：Get Started](https://developers.google.com/speed/public-dns/docs/using)：アドレス、iOS／Android の設定、DNS64 を確認。
- [Google Public DNS：DNS-over-TLS](https://developers.google.com/speed/public-dns/docs/dns-over-tls)：`dns.google` と厳格な DoT 設定条件を確認。
- [Cloudflare 1.1.1.1 Public DNS Resolver privacy](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)：プライバシーの約束と 25 時間以内のログ削除を確認。
- [Cloudflare：Android で 1.1.1.1 を設定する](https://developers.cloudflare.com/1.1.1.1/setup/android/)：Android 9 以降の Private DNS、ホスト名、適用範囲を確認。
- [Cloudflare：iOS で 1.1.1.1 を設定する](https://developers.cloudflare.com/1.1.1.1/setup/ios/)：手動 DNS は現在の Wi-Fi に限り、モバイル回線には適用されないことを確認。
- [Cloudflare：1.1.1.1 の接続確認](https://developers.cloudflare.com/1.1.1.1/check/)：`https://1.1.1.1/help` の用途を確認。
- [Microsoft：Windows の基本的なネットワーク設定](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows)：Windows 10／11 の手動 DNS と Windows 11 の DoH を確認。
- [Microsoft：Resolve-DnsName](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname)：PowerShell の DNS 照会と `-Server` 引数を確認。
- [中華電信 HiNet IPv6 利用者向け接続資料](https://www.cht.com.tw/home/campaign/Hinet/download/HiNet-IPv6_User_Guide.pdf)：固定回線のデュアルスタックサービスの DNS アドレスと条件を確認。
