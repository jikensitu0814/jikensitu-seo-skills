# Cloudflare Full strict 設定指南，讓網站到來源站全程受憑證驗證保護

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-full-strict/) · 2026-12-06 UTC · [主題參考](../../references/dns.md)

網站接上 Cloudflare 以後，瀏覽器網址列出現鎖頭，只代表訪客到 Cloudflare 這一段有加密。Cloudflare 回頭向你的主機（來源站）取資料的那一段，可能完全沒加密，也可能有加密但沒有檢查對方身分。實務上常見的狀況是：網站搬家或換主機後，SSL/TLS 模式一直停在 Flexible 或 Full，直到某天改成 Full strict，整站跳出 526 錯誤，才知道來源站的憑證早就有問題。

以下從模式差異、啟用前檢查、憑證選擇、Nginx／Apache 設定，一路寫到怎麼驗證設定成功。完成來源站檢查、安排低流量時段並準備回復設定後，通常能降低切換 Full strict 的中斷風險。

## Cloudflare Full strict 是什麼，何時該使用

Cloudflare Full strict（控制台顯示為 Full (strict)）是一種 SSL/TLS 加密模式。它會加密兩段連線：訪客到 Cloudflare，以及 Cloudflare 到來源站。Cloudflare 連到來源站時還會嚴格驗證來源站出示的憑證，確認憑證未過期、由受信任的單位簽發，而且憑證上的網域名稱和實際請求的網域相符。

簡單來說，Full strict 讓 Cloudflare 在傳資料給來源站之前，先確認對方是真正的伺服器。少了這一步，攻擊者如果能在 Cloudflare 與主機之間攔截流量，只要出示任何一張自簽憑證，Cloudflare 也會照樣建立連線。

Full strict 適合以下網站：

- 來源站已經或可以安裝有效的 HTTPS 憑證，例如 Let's Encrypt、商業 CA 簽發的憑證，或 Cloudflare Origin CA 憑證
- 網站有會員登入、表單、金流、後台管理介面等敏感資料流
- 使用 VPS、雲端主機或自架伺服器，可以自己控制 Web Server 設定

如果來源站完全無法提供 HTTPS，例如某些老舊的共享主機，就要先解決憑證問題，暫時還不適合切換。

資料來源：[Cloudflare Docs – Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

### Full strict 與 Flexible、Full 的關鍵差異

三種模式在訪客到 Cloudflare 這一段都能使用 HTTPS，差別集中在 Cloudflare 到來源站的那一段：

| 模式 | Cloudflare 到來源站是否加密 | 是否驗證來源站憑證 | 來源站需要什麼 | 建議定位 |
| --- | --- | --- | --- | --- |
| Flexible | 不加密，走 HTTP | 不驗證 | 不需要憑證 | 來源站無法支援 TLS 時的應急方案，不建議長期使用 |
| Full | 依訪客使用的協定連線，訪客走 HTTPS 時就以 HTTPS 連來源站 | 不驗證，過期、自簽、名稱不符都會接受 | 443 port 開放，並出示任何一張憑證 | 憑證還沒達標時的過渡設定 |
| Full (strict) | 同 Full，但會驗證憑證 | 驗證有效期、簽發者、CN／SAN | 有效且符合網域的憑證 | 長期建議設定 |

Flexible 最大的風險在於訪客看到鎖頭，資料從 Cloudflare 出去後卻是明文傳輸，而且來源站若設有 HTTP 轉 HTTPS 的轉址，還容易造成重新導向迴圈。Full 至少讓流量加密，但因為不驗證憑證，官方文件直接指出這種模式有憑證被冒用的風險。

選擇原則很單純：來源站憑證已經合格，就用 Full strict；憑證還在準備中，先用 Full 撐住，完成部署後再升級。

另外，Cloudflare 現在預設採用 Automatic SSL/TLS，系統會掃描來源站並逐步套用最安全的可用模式，而且不會自動降級。如果你想明確鎖定 Full strict，需要改成自訂模式。Enterprise zone 另有 Strict (SSL-Only Origin Pull) 模式，不論訪客用 HTTP 或 HTTPS，Cloudflare 一律以 HTTPS 並驗證憑證的方式連到來源站。

資料來源：[Cloudflare Docs – Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)、[Cloudflare Docs – Full](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full/)

## 啟用 Cloudflare Full strict 前，先確認來源站是否真的準備好了

切換模式只要點一下，但來源站沒準備好的話，所有訪客會立刻看到 526 錯誤頁。建議切換前逐項確認下面這張清單：

| 檢查項目 | 必要條件 | 沒過會發生什麼 |
| --- | --- | --- |
| 443 port | 來源站接受 443 port 的 HTTPS 連線，防火牆、雲端安全群組都要開放 | Cloudflare 無法建立 TLS 連線 |
| 憑證有效期 | 目前時間落在憑證的生效日（notBefore）與到期日（notAfter）之間 | 526 錯誤 |
| 簽發者 | 由公開信任的 CA 或 Cloudflare Origin CA 簽發 | 自簽憑證會被判定無效，出現 526 |
| 名稱相符 | 憑證的 CN（Common Name，一般名稱）或 SAN（Subject Alternative Name，主體別名，可列出多個網域）要包含實際請求的主機名稱 | 526 錯誤 |
| 憑證鏈 | 使用公開 CA 時，要送出完整憑證鏈，也就是網站憑證加上中繼憑證 | 部分驗證失敗，出現 526 |

名稱相符這一項最容易出錯，舉三個例子：

- 憑證只簽了 `example.com`，但 Cloudflare 上 `www.example.com` 也開了代理（橘色雲朵），`www` 就會驗證失敗
- 萬用字元憑證 `*.example.com` 涵蓋 `shop.example.com`，但不涵蓋 `example.com` 本身，也不涵蓋 `a.b.example.com`
- 網站搬家後新主機只設了預設憑證，憑證名稱是主機商的網域，和你的網域完全無關

如果你的網站有多個子網域都走 Cloudflare 代理，要把每一個主機名稱都對一次，只檢查主網域是不夠的。

資料來源：[Cloudflare Docs – Full (strict) 需求](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)、[Cloudflare Docs – Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

### 選 Cloudflare Origin CA 還是 Public CA，要看誰會直連來源站

選憑證之前，先把實際的流量路徑畫出來：誰會連到這台主機？

延伸閱讀｜[Cloudflare Origin CA 的設定步驟](https://jikensitu.com/seo-knowledge/cloudflare-origin-ca/)

**Cloudflare Origin CA** 是 Cloudflare 免費簽發、專門給來源站用的憑證。它只被 Cloudflare 信任，一般瀏覽器不認得。它有幾個特性：

- 可選擇較長的有效期，減少續約頻率
- 單張憑證最多支援 200 個 SAN，可包含單層萬用字元，例如 `*.example.com`
- 私鑰可選 RSA 或 ECC，Nginx、Apache 使用 PEM 格式
- Cloudflare 不會寄到期通知，要自己記錄到期日

**Public CA 憑證**（例如 Let's Encrypt 或商業 CA）則被瀏覽器、作業系統與大多數 HTTP 用戶端信任。

判斷方式可以參考這張表：

| 情境 | 建議憑證 | 原因 |
| --- | --- | --- |
| 所有網域都開啟 Cloudflare 代理，來源站只接 Cloudflare 流量 | Cloudflare Origin CA | 設定簡單、效期長，Cloudflare 能驗證 |
| 有子網域會關閉代理（灰色雲朵），例如 `mail`、`ftp`、API 端點 | Public CA | 瀏覽器或程式會直連主機，Origin CA 會被判定不受信任 |
| 可能暫停 Cloudflare 做除錯，或未來打算搬離 Cloudflare | Public CA | 暫停代理後訪客直接看到來源站憑證 |
| 第三方服務（Webhook、金流回呼、監控工具）指定打來源站 IP 或未代理的主機名稱 | Public CA | 這些用戶端不信任 Origin CA |

Cloudflare 官方文件也提醒，暫停 Cloudflare 或關閉某個子網域的代理之後，使用 Origin CA 憑證的網站會讓訪客看到不受信任的憑證錯誤。所以如果不確定將來會不會直連，選 Public CA 比較保險。Let's Encrypt 搭配自動續約，一樣能達到 Full strict 的要求。

資料來源：[Cloudflare Docs – Origin CA certificates](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)

### 別把 Full strict 當成封鎖來源站直連的設定

Full strict 管的是 Cloudflare 連到來源站時的憑證驗證，它不會替來源站設定任何 IP 限制。只要有人知道你主機的真實 IP，例如從歷史 DNS 紀錄、郵件標頭或未代理的子網域查到，還是可以繞過 Cloudflare 直接連線，Cloudflare 的 WAF、快取與 DDoS 防護都不會作用在這些流量上。

如果需要阻擋繞過 Cloudflare 的直連流量，要在來源站另外處理：

1. **防火牆限制來源 IP**：在主機防火牆或雲端安全群組中，80／443 port 只允許 [Cloudflare 公布的 IP 範圍](https://www.cloudflare.com/ips/) 連入。這份清單偶爾會更新，最好用排程定期同步
2. **Web Server 存取規則**：在 Nginx 用 `allow`／`deny`，或在 Apache 用 `Require ip`，限制只接受 Cloudflare IP
3. **Authenticated Origin Pulls**：讓 Cloudflare 連線時出示用戶端憑證（mTLS，雙向 TLS 驗證），來源站只接受持有該憑證的請求，連其他 Cloudflare 帳號的流量也能擋掉
4. **Cloudflare Tunnel**：來源站主動向 Cloudflare 建立連線，不需要對外開放 port

設定 IP 限制之前，先確認前面提到的第三方服務、監控工具、未代理子網域有沒有依賴直連，避免把正常流量一起擋掉。

資料來源：[Cloudflare Docs – Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)、[Cloudflare IP Ranges](https://www.cloudflare.com/ips/)

## 如何設定 Cloudflare Full strict 並完成端對端驗證

整體流程分成三個階段：來源站安裝憑證、切換 Cloudflare 模式、驗證結果。每一步都寫清楚要做什麼、需要什麼條件、怎樣算完成：

| 步驟 | 動作 | 必要條件 | 完成確認 |
| --- | --- | --- | --- |
| 1 | 取得來源憑證（Origin CA 或 Public CA） | 已釐清流量路徑、列出所有代理中的主機名稱 | 取得憑證檔（PEM）與私鑰，SAN 涵蓋所有主機名稱 |
| 2 | 在 Nginx／Apache 安裝憑證並設定 443 | 有主機管理權限、443 port 已開放 | 設定檢查通過、重新載入成功 |
| 3 | 從外部驗證來源站憑證 | 知道來源站 IP | 不略過驗證的測試能成功完成 TLS 握手 |
| 4 | 進入 Cloudflare 控制台，打開網域的 **SSL/TLS → Overview** | 帳號具備該 zone 的 SSL 設定權限 | 看到目前的加密模式 |
| 5 | 若顯示 Automatic SSL/TLS，進入 **Configure** 改為自訂模式，選擇 **Full (strict)** 並儲存 | 步驟 1–3 全部完成 | 畫面顯示目前模式為 Full (strict) |
| 6 | 以 HTTPS 開啟網站首頁、內頁、後台、表單頁 | 使用無痕視窗，避免快取干擾 | 頁面正常顯示，沒有 526、525 或重新導向迴圈 |

提醒一下，步驟 5 會立刻對全站生效。建議選在流量低的時段操作，並事先約好：一旦出現 526，就先切回 Full 恢復服務，再回頭排查憑證。

如果你習慣用 API 管理設定，可以對該 zone 的 `ssl` 設定發送 PATCH 請求，把 `value` 設為 `strict`，效果和控制台操作相同。

資料來源：[Cloudflare Docs – Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

### 在 Nginx 或 Apache 安裝來源憑證

憑證檔上傳到主機後，要限制私鑰權限，例如 `chmod 600`，只讓 root 或 Web Server 使用者讀取。私鑰外洩等於憑證失效，不要放在網站根目錄或版本控制裡。

**Nginx 設定**

在網站的 server 區塊加入 443 listener，並指定憑證與私鑰路徑：

“`nginx
server {
listen 443 ssl;
http2 on;
server_name example.com www.example.com;

ssl_certificate /etc/ssl/example.com/origin.pem;
ssl_certificate_key /etc/ssl/example.com/origin.key;

root /var/www/example.com;
}
“`

- 使用 Let's Encrypt 時，`ssl_certificate` 要指向 `fullchain.pem`（含中繼憑證），不要只放 `cert.pem`
- `http2 on;` 語法需要 Nginx 1.25.1 以上，較舊版本改寫成 `listen 443 ssl http2;`
- `server_name` 要列出所有會進到這台主機的主機名稱

設定完成後，先檢查再重新載入：

“`bash
sudo nginx -t
sudo systemctl reload nginx`“

`nginx -t` 顯示 `syntax is ok` 和 `test is successful` 之後才執行 reload。檢查失敗時直接 reload，可能讓 Nginx 無法正常服務。

**Apache 設定**

先確認 SSL 模組已啟用（Debian／Ubuntu 可執行 `sudo a2enmod ssl`），再建立 443 的 VirtualHost：

“`apache
<VirtualHost \*:443>
ServerName example.com
ServerAlias www.example.com
DocumentRoot /var/www/example.com

SSLEngine on
SSLCertificateFile /etc/ssl/example.com/origin.pem
SSLCertificateKeyFile /etc/ssl/example.com/origin.key
</VirtualHost>
“`

- Apache 2.4.8 以上可以把中繼憑證直接併入 `SSLCertificateFile` 指定的檔案；更舊的版本才需要另外設定 `SSLCertificateChainFile`
- Debian／Ubuntu 設定完要執行 `sudo a2ensite 站台設定檔名` 啟用站台

檢查與重新載入：

“`bash
sudo apachectl configtest
sudo systemctl reload apache2 # RHEL／CentOS 系統為 httpd`“

看到 `Syntax OK` 再 reload。兩種 Web Server 都一樣：完成設定檢查、重新載入，並通過下一段的外部驗證之後，才回到 Cloudflare 切換模式。

資料來源：[nginx – Configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)、[Apache HTTP Server – mod_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html)

### 用憑證、主機名稱與外部請求確認設定成功

驗證分成三層：先看憑證本身，再測試來源站的 TLS 連線，最後測試經過 Cloudflare 的完整請求。

**第一層：檢查憑證內容**

在主機上直接讀取憑證檔：

“`bash
openssl x509 -in /etc/ssl/example.com/origin.pem -noout -dates -issuer -subject -ext subjectAltName`“

逐項對照：

- `notBefore`／`notAfter`：目前時間在區間內，而且離到期日還有足夠時間
- `issuer`：Public CA 會顯示 Let's Encrypt 等 CA 名稱；Origin CA 會顯示 Cloudflare 相關的簽發者
- `subject` 的 CN 與 `subjectAltName`：所有代理中的主機名稱都要列在裡面

（`-ext` 參數需要 OpenSSL 1.1.1 以上）

**第二層：不略過驗證，直接測試來源站**

用 `--resolve` 把網域指向來源站 IP，讓請求帶著正確的主機名稱（SNI）連到主機：

“`bash
curl -sv -o /dev/null --resolve example.com:443:203.0.113.10 https://example.com/`“

使用 Origin CA 時，因為系統預設不信任 Cloudflare Origin CA，要加上 Cloudflare 提供的 Origin CA 根憑證：

“`bash
curl -sv -o /dev/null --cacert origin_ca_rsa_root.pem \
--resolve example.com:443:203.0.113.10 https://example.com/`“

也可以用 OpenSSL 看完整握手結果：

“`bash
openssl s_client -connect 203.0.113.10:443 -servername example.com -verify_return_error </dev/null`“

測試時不要加 `curl -k` 或 `--insecure`。這些參數會略過憑證驗證；即使憑證有問題，請求仍可能繼續，無法反映 Cloudflare 在 Full strict 下看到的情況。如果你已經限制來源站只接受 Cloudflare IP，這一步要在允許的網路環境中執行，或暫時把測試用 IP 加入白名單。

**第三層：經過 Cloudflare 的外部請求**

切換 Full strict 之後，從外部網路測試：

“`bash
curl -sI https://example.com/
curl -sI https://www.example.com/`“

回應標頭出現 `server: cloudflare` 與 `cf-ray`，代表請求確實經過 Cloudflare。

**區分 TLS 問題與應用程式問題**

看到錯誤時，先判斷問題出在哪一層，才不會在錯的地方浪費時間：

| 現象 | 問題層級 | 優先檢查 |
| --- | --- | --- |
| Cloudflare 526 錯誤頁 | TLS 憑證驗證失敗 | 有效期、簽發者、CN／SAN、憑證鏈 |
| Cloudflare 525 錯誤頁 | TLS 握手失敗 | 443 是否有 TLS 服務、SNI 對應的 VirtualHost、加密套件 |
| Cloudflare 521／522 | 連線層，主機沒回應或逾時 | Web Server 是否在執行、防火牆是否擋掉 Cloudflare IP |
| 來源站回應的 500、502、404，頁面是網站或 Web Server 的樣式 | TLS 已成功，應用程式有問題 | PHP-FPM、應用程式日誌、反向代理上游、網站路由 |
| 瀏覽器顯示重新導向次數過多 | 轉址設定 | 見下方常見問題 |

判斷依據很直接：第二層測試能完成 TLS 握手並拿到 HTTP 狀態碼，就代表憑證驗證已經通過，後續的 4xx、5xx 要回到網站程式或 Web Server 設定裡找原因。

資料來源：[Cloudflare Docs – Origin CA root certificate](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)、[Cloudflare Docs – Cloudflare 5xx errors](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

## 常見問題

### 為什麼切換 Full strict 後出現 526 錯誤

526 代表 Cloudflare 在 Full strict 模式下無法驗證來源站的憑證。遇到時可以先切回 Full 恢復服務，再依序排查：

1. **憑證是否過期**：用 `openssl x509 -noout -dates` 查看，Let's Encrypt 自動續約失敗是很常見的原因
2. **名稱是否符合網域**：出錯的主機名稱（包含 `www` 與各子網域）是否列在 CN 或 SAN 中
3. **簽發者是否符合要求**：一般自簽憑證不會被 Full (strict) 接受；可改用 Public CA 或 Cloudflare Origin CA，或由管理者評估是否以 Custom Origin Trust Store 明確信任該憑證
4. **憑證鏈是否完整**：Public CA 憑證是否連同中繼憑證一起送出
5. **443 port 是否正常**：來源站是否在 443 提供 HTTPS

資料來源：[Cloudflare Docs – Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

### Full strict 會不會造成重新導向迴圈

只有和轉址設定互相衝突時才會。在 Full 與 Full strict 模式下，訪客用 HTTPS 進站，Cloudflare 也用 HTTPS 連到來源站。如果來源站又把 HTTPS 轉回 HTTP，就會和 Cloudflare 的 Always Use HTTPS 或 HSTS 來回拉扯，形成迴圈。另一種常見情境發生在從 Flexible 升級的過程：Flexible 下 Cloudflare 用 HTTP 連來源站，來源站再強制轉 HTTPS，就會一直轉址。

排查建議：

- 列出所有轉址來源：Web Server 設定、`.htaccess`、CMS 外掛（例如 WordPress 的 SSL 外掛）、Cloudflare 的 Redirect Rules 與 Page Rules
- 刪除任何 HTTPS 轉 HTTP 的規則
- 只保留一層 HTTP 轉 HTTPS。例如統一交給 Cloudflare 的 Always Use HTTPS 處理，來源站只在 443 提供服務；或者只在來源站處理，Cloudflare 端不再重複設定
- WordPress 網站要確認後台的網站網址（siteurl、home）都已經是 `https://`

資料來源：[Cloudflare Docs – ERR_TOO_MANY_REDIRECTS](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)

### 可以先用 Full，之後再改成 Full strict 嗎

可以。來源站暫時只有自簽憑證，或 Let's Encrypt 還沒設定好時，先用 Full 讓 Cloudflare 到來源站的流量維持加密，比停在 Flexible 安全得多。Full 不驗證憑證，所以不適合當作終點。

建議的升級順序：

1. 先切到 Full，確認網站正常、沒有轉址迴圈
2. 依流量路徑選擇 Origin CA 或 Public CA，安裝到 Nginx／Apache
3. 用本文的三層驗證確認憑證有效、名稱相符、來源站 TLS 握手成功
4. 在 SSL/TLS Overview 切換為 Full (strict)，以 HTTPS 測試首頁、內頁、後台與表單
5. 把憑證到期日加進監控或行事曆，Origin CA 尤其需要，因為 Cloudflare 不會寄到期通知

Cloudflare 的 Automatic SSL/TLS 會定期掃描來源站，發現來源站可以支援更安全的模式時自動升級，但不會降級。想明確掌握網站使用哪個模式的團隊，還是建議手動設定為 Full (strict)，並在每次換主機、換憑證後重跑一次驗證流程。

資料來源：[Cloudflare Docs – Full](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full/)、[Cloudflare Docs – Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare：Full (strict)](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)：驗證 Full (strict) 的憑證條件、443 前置條件與控制台／API 設定方式。
- [Cloudflare：Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：驗證 Automatic SSL/TLS 的升級行為，以及 Enterprise 專用的 Strict (SSL-Only Origin Pull) 模式。
- [Cloudflare：Origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)：驗證 Origin CA 的適用範圍、SAN／萬用字元限制與到期提醒限制。
- [Cloudflare：Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)：驗證 526 的原因、完整憑證鏈需求與 Custom Origin Trust Store 的處理選項。
- [Cloudflare：Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)：驗證來源站直連風險與 AOP 的適用範圍。
- [nginx：Configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)：驗證 Nginx HTTPS 虛擬主機與憑證設定。
- [Apache HTTP Server：mod_ssl](https://httpd.apache.org/docs/2.4/mod/mod_ssl.html)：驗證 Apache SSL VirtualHost 設定。
