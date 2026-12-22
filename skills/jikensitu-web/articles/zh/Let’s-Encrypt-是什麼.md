# Let’s Encrypt 是什麼？免費憑證怎麼申請、部署與自動續期

[己見室原文](https://jikensitu.com/seo-knowledge/lets-encrypt/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站要換成 HTTPS 時，很多人第一次搜尋 Let's Encrypt 都會卡在同一個地方：要到官網下載憑證、去主機後台開某個開關，還是登入伺服器安裝工具？Let's Encrypt 官方的 [Getting Started](https://letsencrypt.org/getting-started/) 頁面其實只分兩條路。主機商已經幫你管理憑證，就用主機商提供的功能；你能在伺服器上執行指令，就自己安裝 ACME 用戶端。

先判斷自己走哪一條路，再確認三件事：憑證有沒有真的部署到訪客連線的那一層、外部看到的連線是否正常、下一次續期能不能自動完成。以下依這個順序說明。

## Let's Encrypt 提供什麼？先看懂憑證與管理工具的分工

Let's Encrypt 是免費的憑證頒發機構（Certificate Authority，簡稱 CA），負責核發 TLS 憑證，讓瀏覽器和網站之間的傳輸可以用 HTTPS 加密。它只核發網域驗證（Domain Validation，DV）憑證，只確認申請者能控制這個網域，不驗證公司或組織身分。同時不提供電子郵件加密或程式碼簽章憑證。憑證本身免費，但部分主機商可能會收取管理費用（[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)）。

Let's Encrypt 沒有讓你下載憑證的網頁，申請與續期要透過 ACME 用戶端完成，驗證可自動化，也可由人員依工具提示操作。以下幾個角色的分工可以這樣理解：

| 角色 | 簡單來說 | 你會在哪裡接觸到 |
| --- | --- | --- |
| Let's Encrypt | 驗證網域後核發憑證的 CA | 通常不會直接操作，只會在憑證資訊裡看到它的名稱 |
| ACME | CA 與申請工具之間溝通的標準協定（[RFC 8555](https://www.rfc-editor.org/rfc/rfc8555)） | 工具設定或錯誤訊息中提到的 challenge、order、authorization |
| Certbot 等 ACME 用戶端 | 在你的伺服器上負責申請、驗證、安裝與續期的程式 | 自行管理 VPS 或實體主機時 |
| 主機面板（如 cPanel） | 主機商把 ACME 流程包成後台功能 | 共享主機、代管主機的 SSL/TLS 頁面 |

所以實際申請憑證的，通常是主機商的系統或你安裝的 ACME 用戶端。另外要分清楚：憑證處理的是傳輸加密和網域身分確認，網站程式漏洞、帳號密碼外洩、外掛沒更新這些風險不會因為有了憑證就消失。

## 申請 Let's Encrypt 前，先確認誰負責管理 HTTPS

要先找出 HTTPS 在哪一層終止，也就是訪客瀏覽器實際連到的是哪台機器、哪個服務，再決定要開啟平台功能還是自己操作伺服器。網站前面如果還有 CDN、負載平衡器或反向代理，訪客看到的憑證通常來自這一層。來源伺服器那段連線可能另外用一張憑證，也可能完全沒有加密。

實務上常見的狀況是：網站已經接上 CDN，管理者卻在主機上另外裝了 Certbot。結果訪客看到的還是 CDN 的憑證，主機上的那張只用在 CDN 到來源站這一段，甚至因為驗證請求被 CDN 攔下而一直申請失敗。以 Cloudflare 為例，它的 SSL/TLS 加密模式會決定 Cloudflare 連到來源站時要不要加密、要不要驗證來源站憑證。選「Full (strict)」模式時，來源站必須有有效的憑證（[Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)）。

| 現有管理方式 | 應找的入口 | 需確認的責任 |
| --- | --- | --- |
| 共享主機、代管主機（cPanel、Plesk 或主機商自製後台） | 主機後台的 SSL/TLS 或免費憑證功能 | 主機商是否用 Let's Encrypt、涵蓋哪些網域、續期失敗時誰會收到通知 |
| 網站建置平台、SaaS 架站服務 | 平台的自訂網域設定 | 通常由平台自動處理，確認網域 DNS 指向符合平台要求即可 |
| 前方有 CDN 或反向代理 | CDN 後台的邊緣憑證設定，加上來源站的憑證設定 | 對外憑證和來源站憑證分別由誰管理，加密模式是否要求來源站憑證有效 |
| 雲端負載平衡器 | 雲端供應商的憑證管理服務 | 憑證掛在負載平衡器、後端主機或兩者；若兩段都使用 TLS，分別確認管理責任 |
| 自行管理的 VPS 或實體主機（有 root 或 sudo 權限） | ACME 用戶端，例如 Certbot | 申請、部署、續期、監控都由你或你的團隊負責 |

如果你的網站屬於前四種，大多不需要自己執行任何指令，看下一段主機面板的檢查方式就好。只有最後一種，或是 CDN 架構下來源站需要自行處理憑證時，才要選擇 ACME 用戶端。

### 使用主機面板時先確認內建憑證服務

使用主機面板時，可以先問主機商四件事：有沒有支援 Let's Encrypt、怎麼啟用、會涵蓋哪些網域與子網域、續期由誰負責。答案通常寫在主機商的說明文件裡，問客服也能得到明確回覆。

以 cPanel 為例，AutoSSL 是 cPanel 的憑證管理功能，負責替主機上的網域自動申請和更新憑證。實際核發憑證的 CA 由主機管理員在 WHM 的「Manage AutoSSL」管理；cPanel & WHM 118 及之後版本的官方文件列出預設供應者為 Let's Encrypt（[cPanel Manage AutoSSL](https://docs.cpanel.net/whm/ssl-tls/manage-autossl/)）。使用舊版本或另行安裝憑證的網站，仍要檢查實際簽發者。

一般網站管理者可以從 cPanel 的「SSL/TLS Status」頁面檢查：

- 每個網域的憑證狀態，以及 AutoSSL 最近一次執行的日期
- Certificate Status 欄位顯示的錯誤，這些錯誤來自 AutoSSL 的執行紀錄
- 「Run AutoSSL」按鈕，可以立即執行一次 AutoSSL
- 被勾選「Exclude during AutoSSL」而排除在外的網域

上述功能說明見 [cPanel SSL/TLS Status](https://docs.cpanel.net/cpanel/security/ssl-tls-status/92/)。這時可以先看錯誤訊息再按 Run AutoSSL，原因沒排除就重跑，通常只會得到同樣的失敗結果。

平台已經在管理憑證的話，就不要再自己安裝 Certbot。兩套機制同時改同一個網站的憑證設定，容易互相覆蓋，續期出問題時也很難判斷是哪一邊造成的。

### 自行管理伺服器時選擇可持續維護的 ACME 用戶端

自行管理伺服器時，選工具前先確認四個條件：

- **作業系統**：Ubuntu、Debian、RHEL 系列、FreeBSD 或 Windows，安裝方式都不一樣。
- **網站伺服器**：Nginx、Apache、HAProxy，或是應用程式自己處理 TLS。
- **管理權限**：能不能用 root 或 sudo 安裝套件、修改設定檔、重新載入服務。
- **DNS 存取方式**：DNS 代管商有沒有提供 API。需要萬用字元憑證，或 80 port 無法對外開放時，會影響能用哪種驗證方式。

Let's Encrypt 官方推薦大多數人使用 Certbot（[Getting Started](https://letsencrypt.org/getting-started/)）。到 [Certbot 官方安裝說明頁](https://certbot.eff.org/instructions)選擇網站伺服器軟體（Apache、Nginx、HAProxy 等）和作業系統，就會得到對應的安裝步驟。指令以這一頁產生的結果為準。網路上很多舊教學還在用 certbot-auto 安裝腳本，這個方式已經[停止支援](https://eff-certbot.readthedocs.io/en/stable/install.html#certbot-auto-deprecated)，不建議照做。不同系統的指令也不要混用，例如在 Ubuntu 上照抄 CentOS 教學的套件指令。

選工具時要把自動續期能力列入條件。現有環境已經在用其他 ACME 用戶端（例如 acme.sh，或 Windows 上的 win-acme），而且續期一直正常，可以繼續沿用。換工具反而可能讓舊排程和新排程同時存在。決定沿用時，要確認它還有持續更新、能配合你的 DNS 代管商自動驗證，而且團隊有人知道排程設在哪裡。

## Let's Encrypt 憑證怎麼取得並確認部署成功？

不管是主機面板還是 Certbot，取得憑證背後都是同樣三個步驟：證明你控制這個網域、CA 核發憑證後部署到服務上、從外部確認訪客收到的是正確的憑證。主機代管使用者看不到這些步驟，但申請失敗時錯誤訊息通常會落在其中一步。自行管理者則要在每一步確認結果。

### 驗證網域控制權前先確認 DNS 與連線條件

Let's Encrypt 核發憑證前，會用 ACME challenge 確認你能控制網域。最常用的有兩種，依你能管理哪個位置來選：

| 驗證方式 | 需要能管理 | 必要條件與限制 | 適合情境 |
| --- | --- | --- | --- |
| HTTP-01 | 網站伺服器 | 驗證檔案放在 `http://網域/.well-known/acme-challenge/` 底下，只能透過 80 port；不支援萬用字元憑證；有多台伺服器時每台都要能回應同一個檔案 | 單台主機、80 port 可對外開放 |
| DNS-01 | DNS 記錄 | 在 `_acme-challenge.網域` 新增 TXT 記錄；支援萬用字元憑證；要自動化時，DNS 代管商最好提供 API | 需要萬用字元憑證、80 port 無法使用、網站在多台伺服器後方 |

以上條件出自 [Let's Encrypt Challenge Types](https://letsencrypt.org/docs/challenge-types/)。另外還有一種 TLS-ALPN-01，走 443 port，支援的用戶端較少，主要給大型反向代理和主機商使用。一般網站從這兩種擇一就夠了，不需要兩種都設定。

使用 HTTP-01 前，先確認網域的 A 或 AAAA 記錄對應到能提供驗證檔案的環境。網域還指向舊主機，或 CDN 未轉送驗證路徑時，驗證請求就無法取得正確檔案；DNS-01 則不要求網站的 A 或 AAAA 指向申請工具所在主機。DNS-01 有一點要特別留意：用手動方式貼 TXT 記錄，每次續期都可能要再手動更新一次。Certbot 文件說明，用 `--manual` 申請的憑證沒有搭配驗證 hook 就無法自動續期（[Certbot User Guide](https://eff-certbot.readthedocs.io/en/stable/using.html)）。

申請失敗時，可以依驗證方式往這幾個方向檢查：

- **HTTP-01**：防火牆或主機商是否擋了 80 port、CDN 或反向代理是否攔截或改寫了 `/.well-known/acme-challenge/` 路徑、重新導向是否指到 80 或 443 以外的連接埠
- **DNS-01**：TXT 記錄是否已經生效（DNS 傳播有時要等上一段時間），舊的 TXT 記錄有沒有清掉，網域是否透過 CNAME 委派到另一個 DNS 區域

### 簽發憑證後要套用到實際提供 HTTPS 的服務

拿到憑證檔案，不代表網站已經在使用它。網站伺服器設定要指向這些檔案，重新載入服務之後，訪客連線時才會收到新憑證。

以 Certbot 為例，檔案會放在 `/etc/letsencrypt/live/憑證名稱/` 底下，每個檔案的用途不同（[Certbot User Guide](https://eff-certbot.readthedocs.io/en/stable/using.html)）：

| 檔案 | 用途 |
| --- | --- |
| `privkey.pem` | 私鑰，用來證明伺服器擁有這張憑證，必須保密 |
| `fullchain.pem` | 網站憑證加上中繼憑證，組成完整憑證鏈，讓瀏覽器能一路驗證到受信任的根憑證；Nginx 與 Apache 2.4.8 以上通常使用這個檔案 |
| `cert.pem`、`chain.pem` | 分開存放的網站憑證和中繼憑證，少數軟體才需要，而且要兩個一起提供 |

Certbot 建議伺服器設定直接指向 `live` 目錄裡的檔案，不要複製到其他地方，因為續期時 Certbot 會更新這個目錄。私鑰不要上傳到公開的程式碼庫，不要貼到線上檢測工具，也不要寄給與部署無關的人。Let's Encrypt 不會在它的伺服器上產生或保存你的私鑰（[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)），私鑰由你或代管服務所使用的用戶端產生與管理，需限制存取與部署範圍。

如果你用的是 Nginx，而且沒有讓 Certbot 的 Nginx 外掛自動修改設定，可以參考 Nginx 官方文件的寫法。`listen 443 ssl` 負責開啟 HTTPS，`ssl_certificate` 和 `ssl_certificate_key` 分別指向憑證鏈和私鑰。舊教學裡的 `ssl on;` 已經在 Nginx 1.25.1 移除，不要再使用（[Nginx：Configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)）：

“`nginx
server {
listen 443 ssl;
server_name www.example.com;
ssl_certificate /etc/letsencrypt/live/www.example.com/fullchain.pem;
ssl_certificate_key /etc/letsencrypt/live/www.example.com/privkey.pem;
}`“

範例裡的路徑要換成你實際的憑證名稱；不是用 Certbot 的話，路徑也會不同。修改後先用 `nginx -t` 檢查語法，確認沒問題再重新載入 Nginx。使用主機面板的話，安裝和重新載入通常都由面板自動處理，你只需要確認網域狀態顯示已啟用。

### 從訪客實際使用的網址檢查憑證

驗收要從訪客實際輸入的網址檢查，面板顯示成功或伺服器上已經有新檔案都不能代替這一步。有代理層的網站尤其如此：伺服器上的檔案可能已經更新，CDN 送出的卻還是另一張憑證。

用訪客實際使用的網址（包含有 www 和沒有 www 的版本）逐項檢查：

1. **涵蓋名稱**：在瀏覽器查看憑證詳細資訊，確認「主體別名」（SAN）包含你正在連線的網域。
2. **有效日期**：確認到期日符合剛申請的新憑證，不是舊的那張。
3. **憑證簽發者與信任鏈**：直接提供這張 Let's Encrypt 憑證的服務，簽發者應為 Let's Encrypt 的中繼憑證；若訪客先連到 CDN，應核對 CDN 設定的對外憑證，簽發者可能是其他 CA；用 SSL Labs 的 [SSL Server Test](https://www.ssllabs.com/ssltest/) 這類外部工具，可以看出伺服器有沒有送出完整的憑證鏈。只用自己電腦的瀏覽器測試時，快取過的中繼憑證有時會蓋掉[憑證鏈不完整的問題](https://nginx.org/en/docs/http/configuring_https_servers.html#chains)。
4. **HTTPS 連線結果**：頁面能正常載入，沒有憑證錯誤警告。

需要把 HTTP 導向 HTTPS 時，從 `http://` 開頭的網址測試，確認最後會到達對應的 HTTPS 頁面，而且沒有出現重新導向迴圈。CDN 用 HTTP 連到來源站、來源站又把它導回 HTTPS，就是[重新導向迴圈的可能原因](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)。接著檢查混合內容，也就是 HTTPS 頁面裡還有圖片、腳本或樣式表用 `http://` 載入。瀏覽器會將部分圖片、音訊與影片請求自動升級為 HTTPS，並封鎖腳本、樣式表等其他混合內容，打開開發者工具的 Console 就能看到相關訊息（[MDN：Mixed content](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Mixed_content)）。對 SEO 來說，換成 HTTPS 後也要確認 canonical、內部連結和 Sitemap 都已改用 HTTPS 網址，讓重新導向與標準網址訊號一致（[Google 網站網址遷移指南](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)）。

## 憑證申請成功後，如何確認下次能自動續期？

第一次申請成功，只代表這一張憑證已經生效。憑證會到期，續期失敗的話，到期那天訪客就會看到瀏覽器警告。要確認下一次續期也會成功，可以檢查以下四點：

| 確認點 | 要確認的內容 | 主機代管者 | 自行管理者 |
| --- | --- | --- | --- |
| 驗證方式可重用 | 下次續期不需要人工介入就能完成驗證 | 確認網域 DNS 沒有改指到主機商以外的地方 | HTTP-01 路徑持續可用；DNS-01 已透過 API 或 hook 自動化 |
| 排程確實執行 | 續期程式會定期執行 | 確認主機商負責自動續期 | 檢查 systemd timer 或 cron 裡有續期指令，並用測試指令確認 |
| 服務載入新憑證 | 續期後網站伺服器實際使用新憑證 | 通常由面板處理 | 設定續期後自動重新載入服務 |
| 外部監控 | 續期失敗時有人收到通知 | 確認主機商的失敗通知會寄給誰 | 自行設定憑證到期監控 |

以 Certbot 為例，續期設定可以這樣確認（[Certbot User Guide](https://eff-certbot.readthedocs.io/en/stable/using.html)）：

- 執行 `certbot renew --dry-run`，用測試環境跑一次完整續期流程，不會覆蓋現有憑證。
- 用 `systemctl list-timers` 或查看 `/etc/crontab`、`/etc/cron.*`，確認裡面有 `certbot renew` 的排程。
- 用 `--deploy-hook`，或在 `/etc/letsencrypt/renewal-hooks/deploy/` 放腳本，讓憑證成功續期後自動重新載入 Nginx 或 Apache。
- 查看 Certbot 日誌（通常在 `/var/log/letsencrypt/`），確認近期的續期紀錄沒有錯誤。

有兩項 Let's Encrypt 現行政策會影響維護方式。

**憑證效期正在縮短。** 目前沒有指定 profile 的申請會使用預設的 `classic` profile，效期 90 天。如果你的工具有選擇 profile，`tlsserver` 為 45 天，`shortlived` 為 160 小時，約 6.7 天（[Let's Encrypt Profiles](https://letsencrypt.org/docs/profiles/)）。依官方公告，`classic` 預計從 2027 年 2 月 10 日起改為 64 天，2028 年 2 月 16 日起改為 45 天。網域驗證結果能重複使用的時間也會跟著縮短，`classic` 從 2028 年 2 月 16 日起降到 7 小時，`tlsserver` 與 `shortlived` 則已採用 7 小時（[Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45/)）。所以「每 60 天續期一次」這種寫死的排程，在效期縮短後就會來不及。官方建議使用支援 ACME Renewal Information（ARI）的用戶端，讓 CA 告訴工具什麼時候該續期；工具不支援 ARI 時，一般憑證可在效期約過三分之二時續期；效期少於 10 天的憑證，官方建議在效期過半時續期（[Let's Encrypt Integration Guide](https://letsencrypt.org/docs/integration-guide/)）。Certbot 4.0.0 起，一般憑證在剩餘效期不到三分之一時開始續期；效期 10 天以下則採剩餘不到一半的門檻，不再固定提前 30 天（[Certbot 續期說明](https://eff-certbot.readthedocs.io/en/stable/using.html#renewing-certificates)）。

**Let's Encrypt 已經不寄到期通知信。** 這項服務在 2025 年 6 月 4 日停止（[Expiration Notification Service Has Ended](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended/)），以前靠到期提醒信發現續期失敗的人，現在需要自己設定監控。可以用網站監控服務的憑證到期檢查，或是第三方的憑證監控工具。

用手動 DNS 驗證的網站，處理順序要先想清楚。驗證結果可重用的時間愈來愈短，幾乎每次續期都要重新驗證，手動貼 TXT 記錄的負擔只會愈來愈重。可以優先把驗證自動化，例如換到有 API 的 DNS 代管商，或用 CNAME 把 `_acme-challenge` 委派到可自動更新的 DNS 區域。暫時做不到的話，至少指定明確的維護負責人，並設定比到期日更早的提醒。

## 常見問題

### Let's Encrypt 免費憑證和付費憑證怎麼選？

網站只需要 HTTPS 傳輸加密，而且能接受用網域控制權完成驗證，Let's Encrypt 就夠用。它的憑證受到主流瀏覽器與作業系統信任（[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)），加密強度也不會因為免費而比較差。

付費憑證的差異在其他地方。需要 OV 或 EV 這類驗證組織身分的憑證、合約或稽核要求必須由特定 CA 簽發，或是需要 CA 提供直接技術支援時，才要考慮付費方案。Let's Encrypt 不提供直接客服，主要靠社群論壇和文件。兩種憑證都只處理傳輸加密和身分確認，裝了付費憑證也不代表網站不會被入侵。在 SEO 方面，Google 把 HTTPS 列為頁面體驗的一部分（[Google 頁面體驗說明](https://developers.google.com/search/docs/appearance/page-experience)），但沒有說付費憑證能帶來更好的排名，不需要因為 SEO 考量去買付費憑證。

### 多個子網域可以共用一張萬用字元憑證嗎？

可以，但要先列出所有需要涵蓋的主機名稱，再判斷萬用字元能涵蓋哪些。`.example.com` 只涵蓋往下一層的名稱，例如 `shop.example.com`、`blog.example.com`。根網域 `example.com` 不在範圍內，下兩層的 `api.eu.example.com` 也不在。需要同一張憑證也涵蓋根網域時，要把 `example.com` 和 `.example.com` 一起加入（[Nginx 萬用字元憑證說明](https://nginx.org/en/docs/http/configuring_https_servers.html)）。

Let's Encrypt 的萬用字元憑證只能用 DNS-01 驗證（[Let's Encrypt FAQ](https://letsencrypt.org/docs/faq/)），根網域和萬用字元屬於不同的驗證項目；若同時需要 DNS-01 驗證，可能要在同一個 `_acme-challenge` 名稱保留兩筆 TXT 值，不要用第二筆覆蓋第一筆（[DNS-01 說明](https://letsencrypt.org/docs/challenge-types/)）。使用主機面板時，要確認它能自動更新 DNS 驗證記錄。cPanel 官方 Let's Encrypt 外掛無法在使用第三方 DNS 代管時申請萬用字元憑證（[cPanel Let's Encrypt Plugin](https://docs.cpanel.net/knowledge-base/third-party/the-lets-encrypt-plugin/)）。

另外，申請到萬用字元憑證後，每個子網域的服務都還要各自設定使用這張憑證。子網域放在不同主機或不同平台上時，憑證和私鑰要部署到每個地方，續期後也要同步更新。私鑰散布的地方愈多，管理風險就愈高；子網域分屬不同系統時，各自申請憑證通常比較好維護。

### 不再使用憑證時，刪掉檔案就夠了嗎？

要看你為什麼不再使用，因為停止續期、移除服務設定、刪除檔案和撤銷憑證的效果都不同：

| 動作 | 效果 |
| --- | --- |
| 停止續期 | 憑證到期後不再更新，但到期前仍然有效 |
| 移除服務設定 | 網站不再送出這張憑證；沒有替代設定的話，HTTPS 會無法連線 |
| 刪除本機檔案 | 只刪掉你的副本，憑證在到期前仍然有效 |
| 向 CA 撤銷 | 通知 CA 這張憑證不應再被信任 |

網站正常停用或改用其他憑證時，可以依這個順序處理：先確認新的憑證或替代設定已經上線，並從外部檢查過；再移除舊憑證的服務設定，停止舊憑證的續期排程；最後刪除舊檔案；Certbot 管理的憑證應在移除服務引用後使用 `certbot delete --cert-name 憑證名稱`，不要手動刪除 `/etc/letsencrypt/` 裡的檔案（[Certbot 刪除憑證說明](https://eff-certbot.readthedocs.io/en/stable/using.html#deleting-certificates)）。如果是網站結束營運、或你不再控制憑證裡的所有網域，可依官方說明使用 `cessationOfOperation` 原因[撤銷憑證](https://letsencrypt.org/docs/revoking/)。

私鑰可能外洩時，處理方式就不一樣了。Let's Encrypt 的訂閱者協議要求撤銷私鑰遭外洩的憑證，撤銷原因要選 `keyCompromise`（[Let's Encrypt Revoking Certificates](https://letsencrypt.org/docs/revoking/)）。應立即安排撤銷並更換私鑰與憑證。若能迅速完成，可先產生新私鑰、申請與部署新憑證，再撤銷舊憑證以減少中斷；若更換受阻，不應因此繼續保留已外洩憑證的有效性。Certbot 用 `certbot revoke --cert-path 憑證路徑` 撤銷，並可加上 `--reason` 指定原因。使用主機面板的話，請主機商協助撤銷並更換憑證。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Let’s Encrypt Getting Started](https://letsencrypt.org/getting-started/)
- [Let’s Encrypt FAQ](https://letsencrypt.org/docs/faq/)
- [RFC 8555 ACME](https://www.rfc-editor.org/rfc/rfc8555)
- [Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)
- [cPanel Manage AutoSSL](https://docs.cpanel.net/whm/ssl-tls/manage-autossl/)
- [cPanel SSL/TLS Status](https://docs.cpanel.net/cpanel/security/ssl-tls-status/92/)
- [Certbot Instructions](https://certbot.eff.org/instructions)
- [Certbot Installation](https://eff-certbot.readthedocs.io/en/stable/install.html)
- [Certbot User Guide](https://eff-certbot.readthedocs.io/en/stable/using.html)
- [Let’s Encrypt Challenge Types](https://letsencrypt.org/docs/challenge-types/)
- [Nginx HTTPS configuration](https://nginx.org/en/docs/http/configuring_https_servers.html)
- [SSL Labs SSL Server Test](https://www.ssllabs.com/ssltest/)
- [Cloudflare Redirect Loops](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)
- [MDN Mixed Content](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Mixed_content)
- [Google Site Moves](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Let’s Encrypt Profiles](https://letsencrypt.org/docs/profiles/)
- [Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45/)
- [Let’s Encrypt Integration Guide](https://letsencrypt.org/docs/integration-guide/)
- [Expiration Notification Service Has Ended](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended/)
- [Google Page Experience](https://developers.google.com/search/docs/appearance/page-experience)
- [cPanel Let’s Encrypt Plugin](https://docs.cpanel.net/knowledge-base/third-party/the-lets-encrypt-plugin/)
- [Let’s Encrypt Revoking Certificates](https://letsencrypt.org/docs/revoking/)
