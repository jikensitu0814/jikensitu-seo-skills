# DNS 與 HTTPS

[回到網站維運 Skill](../SKILL.md)

## 判斷方式

先確認是單一裝置、整個網域還是只有郵件異常。查權威名稱伺服器，再看 A、CNAME 或 MX 是否符合服務商提供的值。

只有收信異常時，核對 MX 目標主機與優先序，數字小者優先。網站可解析卻出現憑證警告時，另查憑證主機名、有效期與信任鏈。

## 優先閱讀

- [DNS 是什麼？看懂解析原理、設定差異與連線問題](../articles/zh/DNS-是什麼.md)

- [DNS MX 是什麼 網域信箱收信設定與查詢指南](../articles/zh/DNS-MX-信箱收信設定.md)

- [SSL憑證是什麼？HTTPS 加密、類型與選擇重點](../articles/zh/SSL憑證是什麼.md)

## 繁中正文

- [subdomain 是什麼？子網域用途、與子目錄的差異和設定重點](../articles/zh/subdomain-是什麼.md)
- [domain 中文怎麼翻？從領域、網域到網址的差異一次弄懂](../articles/zh/domain-中文怎麼翻.md)
- [DNS 是什麼？看懂解析原理、設定差異與連線問題](../articles/zh/DNS-是什麼.md)
- [Let’s Encrypt 是什麼？免費憑證怎麼申請、部署與自動續期](../articles/zh/Let’s-Encrypt-是什麼.md)
- [cPanel 入門教學，從登入到網站管理該先做哪些設定？](../articles/zh/cPanel-入門教學.md)
- [網域購買怎麼選？註冊商、費用與續約前必看清單](../articles/zh/網域購買怎麼選.md)
- [網域查詢怎麼做？查可註冊狀態、WHOIS 與 DNS 資訊](../articles/zh/網域查詢怎麼做.md)
- [免費SSL憑證怎麼申請？選擇、安裝與續期一次看懂](../articles/zh/免費SSL憑證怎麼申請.md)
- [TLS handshake 是什麼？HTTPS 連線建立流程與錯誤排查](../articles/zh/TLS-handshake-是什麼.md)
- [DNSparse 是什麼？看懂 DNS 解析流程與常見失敗原因](../articles/zh/DNSparse-是什麼.md)
- [Cloudways 是什麼？雲端主機代管平台的功能、費用與選擇方式](../articles/zh/Cloudways-是什麼.md)
- [Cloudflareerror 是什麼？常見錯誤代碼判讀與排除順序](../articles/zh/Cloudflareerror-是什麼.md)
- [CDN 是什麼？內容傳遞網路如何加速網站並影響 SEO](../articles/zh/CDN-是什麼.md)
- [SSL是什麼？從加密連線到憑證選擇一次了解](../articles/zh/SSL是什麼.md)
- [SSL憑證費用怎麼估才合理](../articles/zh/SSL憑證費用怎麼估才合理.md)
- [SSL憑證申請指南，從選擇類型到安裝驗證一次完成](../articles/zh/SSL憑證申請指南.md)
- [SSL憑證是什麼？HTTPS 加密、類型與選擇重點](../articles/zh/SSL憑證是什麼.md)
- [Nameserver 是什麼？搞懂網域解析、DNS 管理與變更方式](../articles/zh/Nameserver-是什麼.md)
- [Namecheap Cloudflare 串接教學，安全切換 DNS 與保留網域管理彈性](../articles/zh/Namecheap-Cloudflare-串接教學.md)
- [HTTPS憑證是什麼？從用途、選擇到啟用一次了解](../articles/zh/HTTPS憑證是什麼.md)
- [DNS解析是什麼？從網址找到網站的完整運作方式](../articles/zh/DNS解析是什麼.md)
- [DNSSEC 是什麼？認識網域名稱系統的驗證機制](../articles/zh/DNSSEC-是什麼.md)
- [DNS TXT 是什麼？用途、設定方式與查詢重點一次看懂](../articles/zh/DNS-TXT-是什麼.md)
- [DNS MX 是什麼 網域信箱收信設定與查詢指南](../articles/zh/DNS-MX-信箱收信設定.md)
- [DNS CNAME 是什麼？用途、設定方式與常見限制](../articles/zh/DNS-CNAME-是什麼.md)
- [DNS A Record 是什麼？了解用途、設定欄位與檢查方式](../articles/zh/DNS-A-Record-是什麼.md)
- [Cloudflare錯誤怎麼處理？先判斷原因再依序排除](../articles/zh/Cloudflare錯誤怎麼處理.md)
- [Cloudflare Origin CA 是什麼？從設定到驗證的實作指南](../articles/zh/Cloudflare-Origin-CA-是什麼.md)
- [Cloudflare Full strict 設定指南，讓網站到來源站全程受憑證驗證保護](../articles/zh/Cloudflare-Full-strict-設定指南.md)
- [Cloudflare CDN 是什麼？先理解快取、加速與網站適用條件](../articles/zh/Cloudflare-CDN-是什麼.md)
- [Cloudflare 522 是什麼？從來源站連線逾時找到修復方向](../articles/zh/Cloudflare-522-是什麼.md)
- [DNS設定怎麼做 從選擇伺服器到確認生效](../articles/zh/DNS設定怎麼做-從選擇伺服器到確認生效.md)
- [cPanel 是什麼？從登入到管理網站的實用入門](../articles/zh/cPanel-是什麼.md)
- [Cloudflare DNS 完整指南，分清 1.1.1.1 與網站代管並正確設定](../articles/zh/Cloudflare-DNS-完整指南.md)
- [Cloudflare 是什麼？從網站加速到安全防護一次看懂](../articles/zh/Cloudflare-是什麼.md)

## 日本語本文

- [ドメイン購入の選び方　レジストラ、費用、更新前の確認リスト](../articles/ja/ドメイン購入の選び方.md)
- [ドメインを調べる方法、登録可否・WHOIS・DNS 情報の確認](../articles/ja/ドメインを調べる方法-登録可否-WHOIS-DNS-情報の確認.md)
- [無料 SSL 証明書の取得方法、選び方・導入・更新をまとめて解説](../articles/ja/無料-SSL-証明書の取得方法-選び方-導入-更新をまとめて解説.md)
- [TLS handshakeとは？HTTPS接続の確立手順とエラーの調べ方](../articles/ja/TLS-handshakeとは.md)
- [DNSparseとは？DNSの名前解決の流れとよくある失敗原因を理解する](../articles/ja/DNSparseとは.md)
- [Cloudwaysとは？マネージドクラウドホスティングの機能、費用、選び方](../articles/ja/Cloudwaysとは.md)
- [Cloudflare のエラーとは？主なエラーコードの読み方と対処順序](../articles/ja/Cloudflare-のエラーとは.md)
- [CDNとは？コンテンツ配信ネットワークがサイトを速くし、SEOに与える影響](../articles/ja/CDNとは.md)
- [SSL とは何か、暗号化通信から証明書選びまで](../articles/ja/SSL-とは何か-暗号化通信から証明書選びまで.md)
- [SSL 証明書の費用を適切に見積もる方法](../articles/ja/SSL-証明書の費用を適切に見積もる方法.md)
- [SSL証明書の申請ガイド｜種類の選択から設置・検証まで](../articles/ja/SSL証明書の申請ガイド.md)
- [SSL証明書とは？HTTPSの暗号化、種類、選び方](../articles/ja/SSL証明書とは.md)
- [ネームサーバーとは？ドメインの名前解決、DNS管理、変更方法を理解する](../articles/ja/ネームサーバーとは.md)
- [Namecheap と Cloudflare の連携手順、DNS を安全に切り替えドメイン管理の柔軟性を保つ](../articles/ja/Namecheap-と-Cloudflare-の連携手順.md)
- [Let’s Encrypt とは？無料 SSL 証明書の取得、更新、選び方](../articles/ja/Let’s-Encrypt-とは.md)
- [HTTPS証明書とは？用途・選び方・有効化まで一度に解説](../articles/ja/HTTPS証明書とは.md)
- [DNS名前解決とは？URLからサイトを見つける仕組みを詳しく解説](../articles/ja/DNS名前解決とは.md)
- [DNSとは？URLの名前解決からWebサイトの設定までわかりやすく解説](../articles/ja/DNSとは.md)
- [DNSSEC とは？ドメイン ネーム システムの検証の仕組み](../articles/ja/DNSSEC-とは.md)
- [DNS TXTとは？用途、設定方法、確認のポイントをまとめて解説](../articles/ja/DNS-TXTとは.md)
- [DNSのMXレコードとは ドメインメールの受信設定と確認方法](../articles/ja/DNSのMXレコードとは-ドメインメールの受信設定と確認方法.md)
- [DNS の CNAME とは？用途、設定方法、主な制限](../articles/ja/DNS-の-CNAME-とは.md)
- [DNS A Recordとは？用途、設定項目、確認方法を解説](../articles/ja/DNS-A-Recordとは.md)
- [cPanel入門ガイド 初心者のためのレンタルサーバー管理](../articles/ja/cPanel入門ガイド-初心者のためのレンタルサーバー管理.md)
- [Cloudflareのエラーへの対処法　原因を見極めて順番に解決する](../articles/ja/Cloudflareのエラーへの対処法.md)
- [Cloudflare Origin CA とは？設定から検証までの実践ガイド](../articles/ja/Cloudflare-Origin-CA-とは.md)
- [Cloudflare Full strict 設定ガイド オリジンサーバーまで証明書で保護する](../articles/ja/Cloudflare-Full-strict設定.md)
- [Cloudflare CDNとは キャッシュ、表示速度、導入に向くサイトを理解する](../articles/ja/Cloudflare-CDNとは-キャッシュ.md)
- [Cloudflare 522 とは？オリジンサーバーの接続タイムアウトを調べて修復する](../articles/ja/Cloudflare-522-とは.md)
- [DNS の設定方法、サーバーの選択から反映確認まで](../articles/ja/DNS-の設定方法-サーバーの選択から反映確認まで.md)
- [cPanel とは？ログインからサイト管理までの実用入門](../articles/ja/cPanel-とは.md)
- [Cloudflare DNS ガイド、1.1.1.1 とサイトの DNS 管理を区別して正しく設定する](../articles/ja/Cloudflare-DNS-ガイド.md)
- [Cloudflareとは？サイトの高速化からセキュリティ対策まで理解する](../articles/ja/Cloudflareとは.md)
