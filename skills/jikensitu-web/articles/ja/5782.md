# cPanel とは？ログインからサイト管理までの実用入門

[己見室原文](https://jikensitu.com/ja/seo-knowledge-ja/cpanel-ja/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

サイトを公開した後、初心者が迷いやすいのはサーバー側の設定場所です。cPanel は多くの共有サーバーや一部の VPS プランで提供される画面操作型の管理ツールで、アカウント内のサイト資源を扱います。メールアカウントの作成、ファイルのアップロード、SSL 証明書やバックアップの管理などを、通常は一つの画面で行えるため、サーバーのコマンドを直接操作する機会を減らせます。まず管理できる範囲、ログイン方法、公開後に優先する設定を知り、作業前にリスクを判断する基礎を作りましょう。

## cPanel でできるサイト管理の作業

cPanel は、対応する Linux サーバーにインストールされ、一つのホスティングアカウントを単位として使う画面操作型の管理ツールです。ホスティング会社がアカウントを開設すると、ブラウザーでサイトの内容、ドメイン、メール、SQL データベースなどを管理できます。利用できる機能は会社が有効にした項目と契約プランの権限によります。詳しくは [cPanel の公式入門資料](https://docs.cpanel.net/cpanel/the-cpanel-interface/getting-started-in-cpanel/)を確認してください。

実務でよく使う作業は主に 6 つあります。

- ファイル：File Manager やファイル転送用アカウントでサイトのファイルをアップロード、ダウンロード、編集し、展開や権限設定も行う。
- ドメイン：ドメイン、サブドメイン、エイリアス、リダイレクトを追加し、複数サイトで同じホスティングアカウントの資源を使う。
- メール：独自ドメインの Email アカウントを作り、転送とフィルターを設定する。
- データベース：MySQL または MariaDB のデータベースを作り、ユーザーを割り当て、phpMyAdmin でテーブルを操作する。
- セキュリティ：SSL 証明書の状態を確認し、ディレクトリにパスワードをかけ、会社が有効にしていれば 2 段階認証を設定する。
- バックアップ：全体または一部のバックアップを作成する。画面から復元できるかはバックアップの種類と会社が提供する機能による。

表示されるボタンはプラン、バージョン、再販業者の設定によって異なります。項目が見つからない場合、会社が権限を制限している可能性があります。まず [cPanel の画面と機能の説明](https://docs.cpanel.net/cpanel/the-cpanel-interface/the-cpanel-interface/)を確認し、会社に問い合わせましょう。

### cPanel、WordPress、WHM では管理範囲が違う

初心者は 3 つを混同し、違う場所を変更しがちです。WordPress は記事、テーマ、プラグインなどのサイト内容を扱う CMS です。cPanel はサイトを支えるホスティングアカウントの資源を管理します。WHM（Web Host Manager）は、サーバー管理者や権限を与えられた再販業者がサーバーと cPanel アカウントを管理するためのものです。

| ツール | 利用者 | できること | 使う場面 |
| --- | --- | --- | --- |
| WordPress | サイトの編集者、運営者 | 記事の公開、テーマ変更、プラグイン導入、メニュー調整 | 内容の更新、画面表示の調整 |
| cPanel | ホスティングアカウントの所有者 | メール、ファイル、データベース、SSL、バックアップの管理 | サイト移転、証明書変更、バックアップ、サイト追加 |
| WHM | サーバー管理者または権限を持つ再販業者 | cPanel アカウントの作成・管理、サーバー全体のサービスと資源制限の設定 | 自分で管理する VPS・専用サーバー、再販ホスティング |

管理する階層が異なります。共有サーバーの利用者は通常 WordPress と cPanel を使い、WHM はホスティング会社が扱います。自分で管理する VPS や再販権限のあるプランなら、WHM のログイン権限を得られる場合があります。WHM アカウントの権限は root ユーザーかホスティング会社が設定します。詳しくは [WHM の公式画面資料](https://docs.cpanel.net/whm/the-whm-interface/the-whm-interface/)を参照してください。

## まず自分に与えられた管理権限を確認する

ボタンを押す前に、今の自分の立場を確かめましょう。触るべきでないサーバー設定を変えたり、機能が見えないだけで障害だと思い込んだりするのを防げます。次の短いリストで判断できます。

1. 共有サーバーやビジネス向けホスティングプランを契約したか？—— 通常は cPanel だけを使う。PHP のバージョン、ファイアウォール、SSL 証明書の方針など、サーバー側の設定は会社に依頼することが多い。
2. 再販ホスティング（Reseller）を契約したか？—— 会社が権限を与えれば、制限付き WHM と複数の cPanel アカウントを使える場合がある。自分の子アカウントを作成・管理できるが、資源やサービスには制限がある。
3. VPS または専用サーバーを契約し、cPanel/WHM を自分で導入したか？—— root 権限があればサーバー全体を調整できる一方、セキュリティとバックアップの責任も負う。
4. サイトの管理画面しか受け取っていないか？—— WordPress など CMS の権限だけを持ち、サーバーは管理代行会社が扱っている可能性がある。まず操作できる範囲を確認する。

アカウントの種類が分からないときは、ログイン URL、アカウントの役割、ホスティング会社の権限説明を確認してから、WHM を開くかサーバー設定を変えるか判断します。

### ログイン前に URL、認証情報、接続方法を確認する

安全なのは、まずホスティング会社の会員画面から入る方法です。多くの会社が cPanel へのワンクリックログインを提供し、偽サイトへの誤ログインを減らせます。URL を自分で入力する場合は、会社が指定するドメインや IP と暗号化されたポートを使います。たとえば `https://yourdomain.com:2083` または `https://主機商指定網址:2083` です。cPanel 公式資料では 2083 は暗号化、2082 は暗号化されない接続とされます。ログイン時は [2083 の HTTPS 接続](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)を優先してください。

ログイン画面では、パスワードを入力する前に 3 点を確認します。

- URL は HTTPS で、証明書は正常か。ブラウザーが危険な接続や証明書エラーを示したら入力を止め、会社に確認する。
- アカウント名は管理対象のドメインと一致するか。他人のアカウントや古いアカウントへ入らないようにする。
- 会社が発行した cPanel の認証情報を使っているか。WordPress 管理画面や FTP のものは、同じ名前でも別のアカウントかもしれない。

会社が WHM で 2 段階認証（2FA）を有効にしていれば、cPanel の Two-Factor Authentication 画面で設定できます。有効化後は、パスワードに加え、認証アプリが生成する 6 桁のコードが必要です。[cPanel の 2FA 公式説明](https://docs.cpanel.net/cpanel/security/two-factor-authentication-for-cpanel/)を参照してください。

## cPanel へログインしたら優先するサイト管理の設定

### サイト用メールアカウントと適切な容量を設定する

- 作業：「メールアカウント（Email Accounts）」を開いて Create を押し、ユーザー名とドメイン、強いパスワード、メールボックスの容量を設定する。
- 前提条件：そのドメインの DNS とメール配送をどのサービスに任せるか、先に決める。Google Workspace を使うなら、[Google の MX 設定説明](https://support.google.com/a/answer/6156494?hl=zh-Hant)に従って MX レコードを Google に向け、cPanel のメールアカウントを主な受信先として扱わない。
- 完了確認：Webmail にログインするか、別のメールアカウントからテストメールを送り、送受信でき、迷惑メールに入らないことを確かめる。

メールの容量は実際にサーバー領域を使います。サイトの規模とバックアップ方針に応じ、たとえば 2GB や 5GB など管理しやすい値を設定し、実際の使用量に合わせて変えましょう。cPanel の Email Accounts 画面にはアカウント数と保存容量が表示されます。[公式のメールアカウント資料](https://docs.cpanel.net/cpanel/email/email-accounts/)を参照してください。

### ファイル、ドメイン、データベースは復元できる状態で管理する

この 3 つは一回の操作でサイト全体に影響し得るため、作業前に戻せる版を残します。

- ファイル：File Manager や FTP でアップロードする前に、対象のディレクトリを確認する。古いファイルを置き換える前に圧縮してダウンロードし、バックアップを取る。
- ドメイン：追加する際は、契約プランで許されるドメイン数、Domains 画面で表示される document root、既存ファイルへの影響を確認する。
- データベース：MySQL Databases で新規作成する前に、現在のサイトが使うデータベース名とユーザー権限を特定し、WordPress のデータベースを誤って削除しないようにする。phpMyAdmin では、バックアップ済みのテーブルだけを操作する。

作業後は 3 方向から結果を確認します。ブラウザーやファイル転送ツールでパスが読めるか、HTTPS でドメインを開いて正しいサイトに向くか、前面の機能を実際に使い、たとえば記事の公開やフォーム送信でデータベース接続エラーが出ないかを確かめます。

### SSL、バックアップ、リダイレクトで運用リスクを減らす

設定を変える前に保護策を整えます。

- SSL：SSL/TLS Status で、各ドメインの証明書が Active、Expiring Soon、Unsecured など、どの状態か調べる。AutoSSL の証明書提供元はサーバー管理者が選ぶ。cPanel の既定の提供元と、別途設定できる Let’s Encrypt にはそれぞれ制限がある。AutoSSL のエラーでは、ドメインが外部から名前解決できるか、CAA/DNS の設定を確認し、[SSL/TLS Status 資料](https://docs.cpanel.net/cpanel/security/ssl-tls-status/)と会社の案内に従って対処する。
- バックアップ：Backup または Backup Wizard で全体・部分バックアップを作り、手元や管理できる別の場所に保存する。アカウント全体のバックアップは cPanel から自動復元できない。全体の復元は WHM またはホスティング会社が扱い、部分バックアップのみ cPanel で戻せる。詳しくは [Backup for cPanel](https://docs.cpanel.net/cpanel/files/backup-for-cpanel/)を参照する。重要なサイトでは、ファイルとデータベースが戻せるかテスト環境でも確かめる。
- リダイレクト：記事の URL 変更、ページ統合、サイト全体のパス変更時には、Redirects で Permanent（301）を設定し、検索エンジンと既存リンクを新しい URL に向ける。有効な SSL 証明書があるドメインなら、Domains の Force HTTPS Redirect で HTTP の訪問者を HTTPS へ送れる。条件は公式の [Redirects](https://docs.cpanel.net/cpanel/domains/redirects/) と [Domains](https://docs.cpanel.net/cpanel/domains/domains/)を確認する。

証明書の認証、バックアップの保持日数、リダイレクト規則の衝突に関わる場合は、SNS のコメントだけを根拠に変更せず、ホスティング会社の公式資料を優先して確認します。

### WordPress の導入前にドメインとバックアップを確認する

会社が cPanel 内で WP Toolkit などのワンクリック導入ツールを提供している場合があります。WP Toolkit は WordPress サイトのインストール、設定、管理に使えますが、提供の有無はプランと設定によります。導入前に 3 点を確認しましょう。

- 対象ドメインと導入先：メインドメインのルート、サブドメイン、サブフォルダーのどこに入れるかを決める。ルートを選ぶなら既存のサイトファイルを確認し、導入してよいか判断する。
- 既存のファイルとデータベース：ディレクトリに `wp-config.php`、`index.php`、ほかの CMS のファイルがある場合は、先にファイルとデータベースをバックアップする。影響範囲が不明なまま上書きしない。
- 認証情報と Email：導入時には管理者名、パスワード、通知先メールを設定する。管理者名に `admin` を使わず、長期にアクセスできるメールアドレスを通知先にする。

導入後はサイトのトップページが読み込めるか確認し、`/wp-admin` にログインして管理権限を確かめ、導入直後のバックアップを取ります。後でプラグインの設定を誤った場合に戻すためです。導入ツールがない場合は、[WordPress の公式インストール資料](https://developer.wordpress.org/advanced-administration/before-install/howto-install/)に従い、データベースを作り、`wp-config.php` を設定して導入できます。

## よくある質問

### cPanel にログインできない場合、何から調べる？

認証情報、URL と HTTPS 証明書、DNS とネットワークの制限の順に確認します。まず会社から発行された cPanel 用のユーザー名とパスワードか確かめます。何度も推測して入力しないでください。会社が [cPHulk の総当たり攻撃防止](https://docs.cpanel.net/whm/security-center/cphulk-brute-force-protection/)とログイン失敗の上限を有効にしているかもしれません。次に URL が HTTPS か、証明書が期限切れでないかを調べます。ブラウザーが安全でない接続と表示したら、入力をやめて会社に確認します。最後にドメインの DNS が正しく解決され、今のネットワークで 2083 ポートが遮断されていないか見ます。なお入れない場合は、会社の管理画面からサポート依頼を送り、エラー画面と発生時刻を添えれば調査が進みやすくなります。

### cPanel は無料？

cPanel & WHM を動かすには有料ライセンスが必要です。一般の利用者はホスティングプランに含まれる形で使うことが多く、自分で管理する VPS や専用サーバーでは、ライセンスがプランに含まれるか、自分で購入する必要があるかを確認します。ライセンスの区分、管理可能なアカウント数、価格は変わるため、[cPanel 公式価格](https://www.cpanel.net/pricing/)と会社のプランを基準にしてください。

### ほかの管理パネルではなく cPanel を選ぶのはどんなとき？

次の条件から考えます。

- OS：cPanel & WHM は現在、AlmaLinux、CloudLinux、Rocky Linux、Ubuntu などに対応している。Windows Server なら、Windows に対応する別の管理パネルが必要。実際のバージョンと要件は [cPanel のシステム要件](https://docs.cpanel.net/installation-guide/system-requirements/)を確認する。
- 既存の環境：移転前のサイトが cPanel なら、同じ cPanel のサーバーへの移転はアカウントとバックアップの流れを利用しやすい。ただし先にテスト環境で検証する。
- 複数アカウントの管理：多くの顧客やサイトを扱い、プランに WHM 権限と必要な WordPress 管理ツールが含まれるなら、cPanel は一般的な選択肢。
- 予算とライセンス：月額だけでなく、ライセンスがホスティング料金に含まれるか、作成できるアカウント数、技術サポート、バックアップサービスを比較する。
- 移転：異なるパネル間でも移転は可能だが、バックアップ形式、Email の保存方法、データベースのバージョンが異なる場合がある。移転前に新環境のインポート対応を調べ、新サイトが安定するまで旧サーバーのバックアップを残す。

どの状況にも適したパネルはありません。OS、既存環境、アカウント管理、予算、移転の要件を順に比べれば、サイトの運用に合うプランを選びやすくなります。

サイトの SEO、AI Search、データ計測の状況を詳しく確認したい場合は、[己見室 JiKenSitu](https://jikensitu.com/)をご覧ください。

## 引用リンク・参考リンク

- [cPanel Getting Started](https://docs.cpanel.net/cpanel/the-cpanel-interface/getting-started-in-cpanel/)：cPanel アカウントで管理できるサービスと、2083 を使う HTTPS ログインを確認するため。
- [cPanel Interface](https://docs.cpanel.net/cpanel/the-cpanel-interface/the-cpanel-interface/)：会社がアカウントに表示する機能を制限できることを確認するため。
- [WHM Interface](https://docs.cpanel.net/whm/the-whm-interface/the-whm-interface/)：WHM によるサーバーとアカウントの管理を確認するため。
- [Two-Factor Authentication for cPanel](https://docs.cpanel.net/cpanel/security/two-factor-authentication-for-cpanel/)：2FA の有効化条件とログインコードの仕組みを確認するため。
- [Email Accounts](https://docs.cpanel.net/cpanel/email/email-accounts/)：メールアカウント、容量、Webmail の機能を確認するため。
- [Google Workspace MX の設定](https://support.google.com/a/answer/6156494?hl=zh-Hant)：Google Workspace の MX レコード設定を確認するため。
- [SSL/TLS Status](https://docs.cpanel.net/cpanel/security/ssl-tls-status/)：証明書の状態、AutoSSL、DNS/CAA に関する条件を確認するため。
- [Backup for cPanel](https://docs.cpanel.net/cpanel/files/backup-for-cpanel/)：全体・部分バックアップの作成、保存、復元の制限を確認するため。
- [Redirects](https://docs.cpanel.net/cpanel/domains/redirects/)：Permanent（301）リダイレクトの用途を確認するため。
- [Domains](https://docs.cpanel.net/cpanel/domains/domains/)：Force HTTPS Redirect の条件を確認するため。
- [cPHulk Brute Force Protection](https://docs.cpanel.net/whm/security-center/cphulk-brute-force-protection/)：ログイン失敗に対する防護を会社が設定できることを確認するため。
- [How to Install WordPress](https://developer.wordpress.org/advanced-administration/before-install/howto-install/)：WordPress のデータベース、`wp-config.php`、インストールの手順を確認するため。
- [cPanel System Requirements](https://docs.cpanel.net/installation-guide/system-requirements/)：対応 OS を確認するため。
- [cPanel Pricing](https://www.cpanel.net/pricing/)：cPanel & WHM のライセンスと費用を確認するため。
