# DNS 與 HTTPS

[回到網站維運 Skill](../SKILL.md)

## 判斷方式

先確認是單一裝置、整個網域還是只有郵件異常。查權威名稱伺服器，再看 A、CNAME 或 MX 是否符合服務商提供的值。

只有收信異常時，核對 MX 目標主機與優先序，數字小者優先。網站可解析卻出現憑證警告時，另查憑證主機名、有效期與信任鏈。

## 優先閱讀

- [DNS 是什麼？看懂解析原理、設定差異與連線問題](../articles/zh/5569.md)

- [DNS MX 是什麼 網域信箱收信設定與查詢指南](../articles/zh/5558.md)

- [SSL憑證是什麼？HTTPS 加密、類型與選擇重點](../articles/zh/5598.md)

## 繁中正文

- [subdomain 是什麼？子網域用途、與子目錄的差異和設定重點](../articles/zh/6131.md)
- [domain 中文怎麼翻？從領域、網域到網址的差異一次弄懂](../articles/zh/6049.md)
- [DNS 是什麼？看懂解析原理、設定差異與連線問題](../articles/zh/5569.md)
- [Let’s Encrypt 是什麼？免費憑證怎麼申請、部署與自動續期](../articles/zh/5582.md)
- [cPanel 入門教學，從登入到網站管理該先做哪些設定？](../articles/zh/5544.md)
- [網域購買怎麼選？註冊商、費用與續約前必看清單](../articles/zh/5520.md)
- [網域查詢怎麼做？查可註冊狀態、WHOIS 與 DNS 資訊](../articles/zh/5516.md)
- [免費SSL憑證怎麼申請？選擇、安裝與續期一次看懂](../articles/zh/5512.md)
- [TLS handshake 是什麼？HTTPS 連線建立流程與錯誤排查](../articles/zh/5508.md)
- [DNSparse 是什麼？看懂 DNS 解析流程與常見失敗原因](../articles/zh/5491.md)
- [Cloudways 是什麼？雲端主機代管平台的功能、費用與選擇方式](../articles/zh/5489.md)
- [Cloudflareerror 是什麼？常見錯誤代碼判讀與排除順序](../articles/zh/5488.md)
- [CDN 是什麼？內容傳遞網路如何加速網站並影響 SEO](../articles/zh/5484.md)
- [SSL是什麼？從加密連線到憑證選擇一次了解](../articles/zh/5612.md)
- [SSL憑證費用怎麼估才合理](../articles/zh/5607.md)
- [SSL憑證申請指南，從選擇類型到安裝驗證一次完成](../articles/zh/5603.md)
- [SSL憑證是什麼？HTTPS 加密、類型與選擇重點](../articles/zh/5598.md)
- [Nameserver 是什麼？搞懂網域解析、DNS 管理與變更方式](../articles/zh/5592.md)
- [Namecheap Cloudflare 串接教學，安全切換 DNS 與保留網域管理彈性](../articles/zh/5587.md)
- [HTTPS憑證是什麼？從用途、選擇到啟用一次了解](../articles/zh/5578.md)
- [DNS解析是什麼？從網址找到網站的完整運作方式](../articles/zh/5574.md)
- [DNSSEC 是什麼？認識網域名稱系統的驗證機制](../articles/zh/5566.md)
- [DNS TXT 是什麼？用途、設定方式與查詢重點一次看懂](../articles/zh/5562.md)
- [DNS MX 是什麼 網域信箱收信設定與查詢指南](../articles/zh/5558.md)
- [DNS CNAME 是什麼？用途、設定方式與常見限制](../articles/zh/5554.md)
- [DNS A Record 是什麼？了解用途、設定欄位與檢查方式](../articles/zh/5549.md)
- [Cloudflare錯誤怎麼處理？先判斷原因再依序排除](../articles/zh/5540.md)
- [Cloudflare Origin CA 是什麼？從設定到驗證的實作指南](../articles/zh/5536.md)
- [Cloudflare Full strict 設定指南，讓網站到來源站全程受憑證驗證保護](../articles/zh/5531.md)
- [Cloudflare CDN 是什麼？先理解快取、加速與網站適用條件](../articles/zh/5526.md)
- [Cloudflare 522 是什麼？從來源站連線逾時找到修復方向](../articles/zh/5523.md)
- [DNS設定怎麼做 從選擇伺服器到確認生效](../articles/zh/5067.md)
- [cPanel 是什麼？從登入到管理網站的實用入門](../articles/zh/5062.md)
- [Cloudflare DNS 完整指南，分清 1.1.1.1 與網站代管並正確設定](../articles/zh/5056.md)
- [Cloudflare 是什麼？從網站加速到安全防護一次看懂](../articles/zh/5051.md)

## 日本語本文

- [ドメイン購入の選び方　レジストラ、費用、更新前の確認リスト](../articles/ja/5866.md)
- [ドメインを調べる方法、登録可否・WHOIS・DNS 情報の確認](../articles/ja/5786.md)
- [無料 SSL 証明書の取得方法、選び方・導入・更新をまとめて解説](../articles/ja/5844.md)
- [TLS handshakeとは？HTTPS接続の確立手順とエラーの調べ方](../articles/ja/5780.md)
- [DNSparseとは？DNSの名前解決の流れとよくある失敗原因を理解する](../articles/ja/5730.md)
- [Cloudwaysとは？マネージドクラウドホスティングの機能、費用、選び方](../articles/ja/5796.md)
- [Cloudflare のエラーとは？主なエラーコードの読み方と対処順序](../articles/ja/5822.md)
- [CDNとは？コンテンツ配信ネットワークがサイトを速くし、SEOに与える影響](../articles/ja/5810.md)
- [SSL とは何か、暗号化通信から証明書選びまで](../articles/ja/5878.md)
- [SSL 証明書の費用を適切に見積もる方法](../articles/ja/5832.md)
- [SSL証明書の申請ガイド｜種類の選択から設置・検証まで](../articles/ja/5924.md)
- [SSL証明書とは？HTTPSの暗号化、種類、選び方](../articles/ja/5828.md)
- [ネームサーバーとは？ドメインの名前解決、DNS管理、変更方法を理解する](../articles/ja/5814.md)
- [Namecheap と Cloudflare の連携手順、DNS を安全に切り替えドメイン管理の柔軟性を保つ](../articles/ja/5932.md)
- [Let’s Encrypt とは？無料 SSL 証明書の取得、更新、選び方](../articles/ja/5886.md)
- [HTTPS証明書とは？用途・選び方・有効化まで一度に解説](../articles/ja/5914.md)
- [DNS名前解決とは？URLからサイトを見つける仕組みを詳しく解説](../articles/ja/5860.md)
- [DNSとは？URLの名前解決からWebサイトの設定までわかりやすく解説](../articles/ja/5784.md)
- [DNSSEC とは？ドメイン ネーム システムの検証の仕組み](../articles/ja/5912.md)
- [DNS TXTとは？用途、設定方法、確認のポイントをまとめて解説](../articles/ja/5906.md)
- [DNSのMXレコードとは ドメインメールの受信設定と確認方法](../articles/ja/5894.md)
- [DNS の CNAME とは？用途、設定方法、主な制限](../articles/ja/5838.md)
- [DNS A Recordとは？用途、設定項目、確認方法を解説](../articles/ja/5852.md)
- [cPanel入門ガイド 初心者のためのレンタルサーバー管理](../articles/ja/5918.md)
- [Cloudflareのエラーへの対処法　原因を見極めて順番に解決する](../articles/ja/5830.md)
- [Cloudflare Origin CA とは？設定から検証までの実践ガイド](../articles/ja/5910.md)
- [Cloudflare Full strict 設定ガイド オリジンサーバーまで証明書で保護する](../articles/ja/5936.md)
- [Cloudflare CDNとは キャッシュ、表示速度、導入に向くサイトを理解する](../articles/ja/5896.md)
- [Cloudflare 522 とは？オリジンサーバーの接続タイムアウトを調べて修復する](../articles/ja/5804.md)
- [DNS の設定方法、サーバーの選択から反映確認まで](../articles/ja/5834.md)
- [cPanel とは？ログインからサイト管理までの実用入門](../articles/ja/5782.md)
- [Cloudflare DNS ガイド、1.1.1.1 とサイトの DNS 管理を区別して正しく設定する](../articles/ja/5840.md)
- [Cloudflareとは？サイトの高速化からセキュリティ対策まで理解する](../articles/ja/5764.md)
