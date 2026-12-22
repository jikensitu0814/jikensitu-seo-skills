# 免費SSL憑證怎麼申請？選擇、安裝與續期一次看懂

[己見室原文](https://jikensitu.com/seo-knowledge/free-ssl-certificate/) · 2026-12-17 UTC · [主題參考](../../references/dns.md)

網站沒有 HTTPS，瀏覽器網址列可能標示「不安全」，表單頁面也可能出現警告。多數網站可用免費 SSL 憑證建立與付費 DV 憑證同等的網域驗證與傳輸加密；維運風險多半出在主機未自動續期、中繼憑證漏裝，或 HTTP 轉 HTTPS 的轉址未統一，讓搜尋引擎存取到兩個版本的網站。

先判斷網站是否適合免費憑證，再依序完成申請、安裝、驗證與續期，並在每一步檢查會影響上線的設定。

## 免費SSL憑證適合哪些網站

SSL 憑證（現在技術上稱為 TLS 憑證）的作用，是讓瀏覽器與伺服器之間的資料以加密方式傳輸，並且證明「你連到的這個網域，確實是由掌控該網域的人所持有」。免費憑證提供的是其中最基礎、也是最多人需要的一種：**DV 憑證（Domain Validation，網域驗證型）**。

DV 的驗證邏輯很單純：憑證機構（CA）只確認你能否控制網域，例如在伺服器指定路徑提供驗證檔，或在 DNS 新增 TXT 記錄。以 Let's Encrypt 為例，這些是 [HTTP-01 與 DNS-01 驗證](https://letsencrypt.org/docs/challenge-types/)；驗證通過後即可簽發，無須提交公司登記文件。

憑證是否免費不決定 TLS 版本、加密套件或金鑰設定；這些由伺服器與用戶端協商。只要憑證受信任、網域名稱吻合且伺服器設定妥當，免費與付費 DV 憑證都能建立受瀏覽器信任的 HTTPS 連線。

### 適合直接用免費憑證的情況

- 個人部落格、作品集、形象官網
- 內容型網站、媒體、知識庫、線上課程介紹頁
- 中小型電商（金流通常導向第三方支付頁，實際刷卡資訊不在你的主機上）
- 測試站、預備站（staging）、子網域服務、API 端點
- 大量子網域的網站群，需要頻繁簽發與更換憑證

### 需要考慮付費或企業級憑證的情況

- 需要在憑證資訊中顯示**經查驗的公司法人名稱**，例如金融、保險、醫療機構、政府相關單位
- 企業資安政策要求憑證必須有明確的保固額度與責任歸屬
- 需要單一憑證涵蓋多層子網域、多個不同主網域，且要由專人管理與稽核
- 內部系統需要 CA 提供技術支援窗口、SLA 與事故協助

簡單來說，如果你的需求是「讓網站跑 HTTPS、消除瀏覽器警告、保護表單與登入資料」，免費憑證完全足夠。如果你的需求牽涉到「向訪客或稽核單位證明營運主體身分」，那就需要 OV 或 EV 這類需要人工審核的憑證。

### 免費SSL憑證與付費憑證差在哪裡

先釐清一個常見誤解：憑證的價格並不對應加密強度。加密強度取決於伺服器設定的 TLS 版本與加密套件（cipher suite），以及金鑰長度，這些是你在主機端決定的，跟憑證從哪裡買來沒有直接關係。

實際的差異集中在驗證層級、管理方式與附加服務：

| 比較項目 | 免費 DV 憑證 | 付費 DV 憑證 | OV／EV 憑證 |
| --- | --- | --- | --- |
| 驗證內容 | 網域控制權 | 網域控制權 | 網域控制權＋組織身分查驗 |
| 簽發時間 | 數秒至數分鐘 | 數分鐘至數小時 | 數個工作天 |
| 憑證顯示資訊 | 僅網域名稱 | 僅網域名稱 | 含經查驗的組織名稱 |
| 保固／責任賠償 | 無 | 多數有 | 有，額度較高 |
| 技術支援 | 依簽發服務而定，常見為文件與社群 | 依方案提供客服 | 依方案提供企業支援與 SLA |
| 萬用字元（\*.example.com） | 多數服務支援，需 DNS 驗證 | 支援 | 支援 |
| 管理方式 | 幾乎必須自動化 | 可手動或自動 | 可手動或自動，常搭配管理平台 |

**萬用字元憑證**指的是一張憑證可以涵蓋某個網域下所有第一層子網域，例如 `blog.example.com`、`shop.example.com` 都適用。免費服務通常也提供，但驗證方式限定為 DNS-01，也就是必須在 DNS 新增 TXT 記錄，這一點在選擇 DNS 服務商時要先確認有沒有 API 可以讓工具自動寫入。

效期會直接影響日常維運。CA/Browser Forum 的生效時程將公開信任 TLS 憑證的最長效期分階段縮短為 2026 年 3 月 15 日起 200 天、2027 年 3 月 15 日起 100 天、2029 年 3 月 15 日起 47 天（[DigiCert 彙整說明](https://www.digicert.com/blog/tls-certificate-lifetimes-will-officially-reduce-to-47-days)）。[Let's Encrypt 目前的效期文件](https://letsencrypt.org/docs/cert-lifetimes/)則說明，預設仍為 90 天、可選 6 天短效憑證，並規劃在 2028 年 2 月前將最長效期降為 45 天。

短效期讓自動化續期逐漸成為所有公開信任憑證的維運基本功。付費憑證在目前規則下仍可採人工流程，但效期再縮短後，組織身分驗證、商業支援與集中管理會比「能否一年才換一次」更值得納入選擇。

## 免費SSL憑證申請與安裝步驟

下面的流程適用於大多數環境。開始之前先準備三樣東西：**網域的 DNS 管理權限**、**主機或控制台的管理權限**、以及**網站目前完整的網址清單**（包含 www 與非 www、所有子網域）。

### 步驟一，確認主機環境支援哪種申請方式

先從網站實際架設的位置找到對應的一列，申請入口和續期由誰負責都依這一列決定：

| 主機環境 | 常見例子 | 申請方式 | 先確認什麼 |
| --- | --- | --- | --- |
| 共享主機/虛擬主機 | cPanel、Plesk、DirectAdmin | 控制台內建申請，在「SSL/TLS」或「Let’s Encrypt」項目勾選網域後送出，續期多由主機商代管 | 帳號是否開放自動憑證功能，www 與非 www 是否都在申請範圍內 |
| 雲端平台或 PaaS | Cloudflare Pages、Vercel、Netlify、App Service | 平台代管憑證，將網域指向平台後由平台申請與續期 | 平台控制台的網域驗證狀態與憑證狀態是否已顯示完成 |
| 自架 VPS/雲端主機 | Nginx、Apache、Caddy | 用 ACME 用戶端自行申請。ACME 是憑證機構自動驗證網域並簽發憑證的標準協定，常見工具有 Certbot、acme.sh、lego，Caddy 則內建自動申請 | 80 埠能否對外開放、是否需要萬用字元憑證，兩者決定步驟二選哪種驗證 |
| CDN 或反向代理在前 | Cloudflare | 訪客到 CDN、CDN 到你的主機是兩段連線，兩段各自設定憑證 | CDN 是否攔截或快取驗證路徑，主機端憑證是否也已安裝 |
| 以 cPanel 主機為例，若主機商開放 AutoSSL，也就是 cPanel 內建的自動申請與續期功能，可以照下面的順序操作： |  |  |  |

1. 登入 cPanel，進入「安全性」區塊的 SSL/TLS Status，頁面會列出每個網域與子網域目前的憑證狀態，以及是否納入 AutoSSL。
2. 在清單中分別找到 `example.com` 與 `www.example.com`，確認兩者都顯示為納入 AutoSSL。若有一個被排除，勾選該網域後選 Include during AutoSSL，否則簽出的憑證會少涵蓋其中一個網址。
3. 選 Run AutoSSL，等待頁面上的執行進度完成，再重新整理清單，確認兩個網址的狀態都已更新為有效憑證。
4. 用瀏覽器分別開啟 `https://example.com` 與 `https://www.example.com`，從瀏覽器的網站資訊或連線安全性選單開啟憑證，核對涵蓋的網域名稱與到期日。
   如果 SSL/TLS Status 頁面沒有 Run AutoSSL 按鈕，通常是帳號權限未開放或主機商停用了 AutoSSL，這時到主機商的說明文件或後台方案頁查看自動憑證的限制，例如是否只在排程時段自動執行、是否需要升級方案，再決定改由客服代為申請或上傳自行取得的憑證。(參考：[cPanel SSL/TLS Status 說明](https://docs.cpanel.net/cpanel/security/ssl-tls-status/92/)）
   操作前提醒：網站前面有 CDN 或防火牆且採用 HTTP-01 驗證時，CA 會透過 `/.well-known/acme-challenge/` 路徑讀取驗證檔案，送出申請前先在 CDN 與防火牆後台確認這個路徑沒有被快取規則、強制重導向或存取規則擋掉，路徑被擋時驗證會直接失敗。

### 步驟二，完成網域驗證

常用的驗證方式是 HTTP-01 與 DNS-01，TLS-ALPN-01 則是 ACME 用戶端和網站前端都支援時才能使用的第三種選項。自架主機的用戶可以依下面的條件選擇：

- 80 埠可以對外開放、不需要萬用字元憑證：選 HTTP-01，設定最單純。
- **需要萬用字元憑證 (如 `*.example.com`)，或主機不對外開放網頁服務**：選 DNS-01，萬用字元憑證只能用這種方式驗證。
- 80 埠無法使用，但 443 埠直接連到你的主機，且使用的 ACME 用戶端支援：可選 TLS-ALPN-01。

| 驗證方式 | 運作原理 | 適用情境 | 常見卡關點 |
| --- | --- | --- | --- |
| HTTP-01 | CA 經由 80 埠讀取網站 `/.well-known/acme-challenge/` 路徑下的驗證檔案 | 單一網域或少量子網域、主機可對外開放 80 埠 | 80 埠被擋、強制轉址干擾、CDN 快取 |
| DNS-01 | CA 查詢網域公開的 TXT 記錄，網站不需要對外提供網頁服務 | 萬用字元憑證、主機不對外開放 | DNS 生效延遲、DNS 商無 API |
| TLS-ALPN-01 | 透過 443 埠的 TLS 交握完成驗證 | 80 埠不可用，且 ACME 用戶端支援、443 連線直接抵達主機 | 部分 ACME 用戶端不支援。前面有 CDN 或反向代理處理 443 連線時難以使用 |
| (參考：[Let’s Encrypt 驗證方式說明](https://letsencrypt.org/docs/challenge-types/)） |  |  |  |
| 送出申請前要確認的 DNS 設定依驗證方式而不同： |  |  |  |

- HTTP-01 與 TLS-ALPN-01：憑證要涵蓋的每個網址，包含 www 與非 www，應能經由公開 DNS 解析到會處理驗證的服務。若同時提供 IPv4 與 IPv6，兩種連線都要能抵達對應的驗證端點。
- DNS-01：核心是 `_acme-challenge.example.com` 這筆 TXT 記錄要能被公開查詢到，網域的 A 記錄指向哪裡不影響驗證，所以不必為了申請把所有網域都指向網站主機。新增記錄後可用 `dig TXT _acme-challenge.example.com` 或線上 DNS 查詢工具確認已經查得到正確的值再送出。若工具同時要求在同一名稱放置多個 TXT 值，例如同批驗證根網域與萬用字元，請保留該次驗證要求的所有值。
  送出前先確認公開 DNS 已能查到正確值。若驗證連續失敗，先修正設定，再依簽發機構的重試限制操作。
  採用 DNS-01 時，建議使用權限範圍最小的 DNS API 權杖，讓工具自動寫入 TXT 記錄。Let’s Encrypt 也提醒，把完整 DNS API 憑證放在網站主機，主機遭入侵時影響範圍會擴大到整個 DNS 設定，DNS 供應商若支援記錄層級權限，可限制在相關驗證記錄，也可由另一台主機負責驗證。(參考：[Let’s Encrypt 驗證方式說明](https://letsencrypt.org/docs/challenge-types/)）

### 步驟三，安裝憑證與中繼憑證

簽發成功後，你會拿到幾個檔案，名稱依工具而異，但角色固定：

- **憑證（cert.pem / your_domain.crt）**：你的網域憑證本體
- **中繼憑證（chain.pem / CA bundle）**：連結你的憑證與根憑證的中間環節
- **完整鏈（fullchain.pem）**：上面兩者合併，Nginx 多半直接用這個
- **私鑰（privkey.pem / .key）**：絕對不可外流，不要放進 Git、不要上傳到公開空間

**這一步最容易出錯的是漏裝中繼憑證。** 漏裝的症狀很典型：用桌機 Chrome 開網站一切正常，但 Android 舊版瀏覽器、部分 App 內建瀏覽器、或伺服器對伺服器的 API 呼叫卻報憑證錯誤。原因是桌機瀏覽器可能已快取過中繼憑證，而其他用戶端沒有。

Nginx 通常將完整鏈檔指定給 [`ssl_certificate`](https://nginx.org/en/docs/http/configuring_https_servers.html)，私鑰指定給 `ssl_certificate_key`。Apache 則使用 `SSLCertificateFile` 與 `SSLCertificateKeyFile`；自 Apache 2.4.8 起，`SSLCertificateChainFile` 已淘汰，中繼憑證可隨 `SSLCertificateFile` 的合併檔載入（[Apache mod_ssl 文件](https://httpd.apache.org/docs/current/mod/mod_ssl.html)）。實際路徑與參數仍要依主機版本核對官方文件。

### 步驟四，啟用 HTTPS 並安排轉址

憑證裝好只代表 HTTPS 能連，網站不會自動改用 HTTPS。接著要做的是：

1. **設定 301 轉址**，把所有 HTTP 請求永久導向對應的 HTTPS 網址，並保留原本的路徑與查詢字串。
2. **統一主機名稱**，同時決定 www 與非 www 哪一個是正式版本，另一個一併轉過去，避免同一頁面存在四個可存取版本。
3. **更新網站設定中的網址**，包含 CMS 的站點網址、canonical 標籤、hreflang、sitemap.xml、robots.txt 中的 sitemap 路徑。
4. **處理混合內容（mixed content）**，也就是 HTTPS 頁面中仍以 `http://` 載入的圖片、CSS、JS。這會讓鎖頭圖示消失或資源被瀏覽器直接封鎖。用瀏覽器開發者工具的 Console 面板可以直接看到被標記的資源清單。
5. **考慮啟用 HSTS**，這個標頭會要求瀏覽器後續以 HTTPS 連線。設定 `includeSubDomains` 前，先確認每個子網域都能以 HTTPS 正常服務；max-age 會被瀏覽器快取，應從較短期間逐步提高，再評估是否擴及子網域。
6. **更新 Google Search Console**，HTTPS 與 HTTP 在 GSC 中屬於不同資源。如果你用的是網址前置字元資源，要另外新增 HTTPS 版本，否則會看不到搬移後的數據。若使用網域資源（Domain property）則涵蓋所有協定與子網域，不需重建。

轉址設定完成後，實際測試這幾條路徑是否都只跳一次就到達正確位置：`http://example.com`、`http://www.example.com`、`https://www.example.com`、以及任一篇深層文章的 HTTP 網址。多層轉址（HTTP → HTTPS → www → 最終頁）會拖慢首次載入速度，也會消耗爬蟲預算，能合併成一跳就合併。

### 步驟五，測試與驗收

安裝完成後的檢查清單：

- [ ] 用線上 SSL 檢測工具（如 SSL Labs）跑一次，確認憑證鏈完整、無中繼憑證缺失警告
- [ ] 確認憑證涵蓋的網域清單（SAN 欄位）包含所有你要用的主機名稱
- [ ] 確認 TLS 版本，停用 TLS 1.0 與 1.1
- [ ] 用手機、平板實際開啟網站，確認沒有憑證警告
- [ ] 檢查 Console 是否還有 mixed content 訊息
- [ ] 在 GSC 用網址檢查工具抓取幾個 HTTPS 頁面，確認 Google 能正常索引
- [ ] 確認 sitemap 中的網址已全數改為 HTTPS 並重新提交

### 自動續期前要確認的兩件事

自動續期不等於不用管。實務上憑證突然過期的網站，多半都設定過自動續期，只是中間有環節悄悄壞掉沒人發現。

**第一件事：確認驗證路徑或 DNS 記錄仍然可用。**

續期會重新執行驗證與簽發流程。原先可通過的驗證方式，幾個月後可能已不再成立：

- 網站改版後加了強制轉址規則，把 `/.well-known/` 也一併導走
- 新裝了 WAF 或防火牆規則，擋掉 CA 的驗證請求
- 轉移到新的 DNS 服務商，舊的 API 權杖失效，DNS-01 無法自動寫入 TXT
- 主機防火牆關閉了 80 埠，HTTP-01 直接斷線
- 站台從單機搬到多台負載平衡，驗證檔案只寫入其中一台

檢查方式：直接用工具的預演模式跑一次，例如 Certbot 的 `certbot renew --dry-run`。它會向測試環境驗證未來續期設定，且不會把測試憑證寫入磁碟（[Certbot dry-run 說明](https://eff-certbot.readthedocs.io/en/stable/using.html#renewing-certificates)）。建議每次網站改版、換主機、換 DNS 或調整防火牆後都執行一次。

**第二件事：確認網站對外實際提供的憑證真的換了。**

續期成功和「網站正在使用新憑證」是兩回事。憑證檔案更新後，Nginx、Apache 等服務需要重新載入設定才會讀到新檔案。如果續期腳本裡的 reload 指令寫錯、權限不足，或服務名稱在系統升級後改變，你會拿到一份全新的憑證躺在硬碟上，而對外仍然送出舊的那一份。

CDN 或負載平衡器在前的架構更容易踩到，因為憑證可能同時存在於主機與邊緣節點兩處，只更新一邊也不會有錯誤訊息。

驗收應從外部連線檢查：

1. 用瀏覽器點擊網址列鎖頭，查看憑證的「有效期限」是否已更新
2. 或用指令從外部查詢：`openssl s_client -connect example.com:443 -servername example.com | openssl x509 -noout -dates`
3. 設定到期監控，市面上有免費的憑證到期提醒服務，設定在到期前 14 天與 7 天各通知一次

考慮到憑證效期正在逐年縮短，續期頻率只會越來越高，**建立一個自動監控比記住某個日期更可靠**。多網域、多子網域的站群尤其建議建立一份憑證清單，記錄每張憑證涵蓋的網域、簽發工具、部署位置與負責人。

## 常見問題

### 免費SSL憑證會影響 SEO 嗎

HTTPS 本身是 Google 公開確認過的排名訊號，Google 在 2014 年的官方公告中將它描述為「輕量級訊號」，影響範圍不到全球搜尋查詢的 1%，權重也低於高品質內容等其他訊號（[Google Search Central: HTTPS as a ranking signal](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)）。所以安裝憑證不會讓排名直接往上跳，把它理解成網站的基本條件比較準確。

不過 HTTPS 對 SEO 的實際影響，比「排名訊號」這三個字涵蓋的範圍大一些：

- **使用者信任與點擊行為**：網址列的「不安全」標示會影響訪客是否願意留在頁面或送出表單，連帶影響互動數據。
- **推薦來源資料完整性**：從 HTTPS 網站連到 HTTP 網站時，referrer 資訊會被剝除，GA4 中原本應計入推薦流量的訪客會被歸到直接流量，讓你誤判流量來源。
- **新技術的前提條件**：主流瀏覽器以 HTTPS 使用 HTTP/2、HTTP/3 與 Service Worker 等功能；這些技術與後續的載入效能優化密切相關。

免費憑證與付費憑證在搜尋引擎眼中沒有區別，Google 判斷的是連線是否加密、憑證是否有效，以及是否存在憑證錯誤或混合內容。憑證過期、轉址迴圈，或 HTTP 與 HTTPS 兩個版本同時可索引，都可能拖累索引狀況。若轉換 HTTPS 後 GSC 曝光下滑，先檢查索引涵蓋範圍報表是否大量出現「有重新導向」或「替代網頁」。

### 免費SSL憑證到期後網站會怎樣

憑證到期時，網站伺服器仍可能運作，但瀏覽器會在連線前顯示憑證錯誤警告。Chrome 常見訊息為「您的連線不是私人連線」與 `NET::ERR_CERT_DATE_INVALID`；是否能繼續前往取決於瀏覽器、網站設定與錯誤類型，許多訪客會直接離開頁面。

連帶的影響通常比想像中廣：

- 若先前啟用了 HSTS，瀏覽器會**完全不提供繞過選項**，訪客連手動略過都做不到
- 以 API 串接你的網站的服務（金流回傳、第三方整合、webhook）會直接連線失敗，且多半不會給你明顯的錯誤提示
- 電子報中的連結、廣告到達頁全部指向同一個警告畫面，廣告費照扣
- 搜尋引擎爬蟲抓取失敗，若持續多日，GSC 會出現抓取異常，頁面可能被移出索引

處理順序上，一旦發現憑證過期，先手動執行一次續期並重新載入網頁伺服器，讓網站恢復正常，再回頭排查自動續期為什麼失敗。排查時依序檢查：續期腳本或排程任務是否還在執行、驗證路徑是否被新規則擋住、DNS API 權杖是否過期、reload 指令是否有實際生效。

預防的做法很單純，設定到期前的提醒通知，並在每次改動主機、DNS 或防火牆之後跑一次續期預演。**只要憑證效期持續縮短，網站可容忍的疏忽期也會跟著縮短**，把續期狀態納入既有的網站健檢流程，比事後補救省力得多。

下一步建議從盤點開始：列出你名下所有網域與子網域，逐一確認目前的憑證來源、到期日、續期方式與部署位置，找出那些「當初手動裝的、沒人記得怎麼續」的項目優先改成自動化。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Let's Encrypt — Challenge Types](https://letsencrypt.org/docs/challenge-types/)
- [Let's Encrypt — Certificate Lifetime Rationale and Plans](https://letsencrypt.org/docs/cert-lifetimes/)
- [Let's Encrypt — 6-day and IP Address Certificates are Generally Available](https://letsencrypt.org/2026/01/15/6day-and-ip-general-availability)
- [Certbot — Renewing certificates](https://eff-certbot.readthedocs.io/en/stable/using.html#renewing-certificates)
- [Nginx — Configuring HTTPS servers](https://nginx.org/en/docs/http/configuring_https_servers.html)
- [Apache HTTP Server — mod_ssl](https://httpd.apache.org/docs/current/mod/mod_ssl.html)
- [DigiCert — TLS Certificate Lifetimes Will Officially Reduce to 47 Days](https://www.digicert.com/blog/tls-certificate-lifetimes-will-officially-reduce-to-47-days)
- [Google Search Central — HTTPS as a ranking signal](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)
