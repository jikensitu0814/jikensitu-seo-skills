# HTTPS憑證是什麼？從用途、選擇到啟用一次了解

[己見室原文](https://jikensitu.com/seo-knowledge/https-certificate/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站網址列出現不安全提示、會員登入頁被瀏覽器擋下，或搬到新主機後憑證突然失效，常常都和 HTTPS 憑證有關。它不只是主機後台的一個開關，還會影響傳輸資料安全、訪客信任與網站的基本使用體驗。網站負責人和行銷人員可從憑證用途、選擇、申請、安裝、檢查與續期逐步判斷下一步。

## HTTPS憑證能解決哪些網站安全問題

簡單來說，HTTPS 憑證是裝在網站伺服器上的數位憑證，用來協助瀏覽器建立加密連線，並驗證目前連線的網域名稱與受信任憑證鏈是否相符。它主要解決三個問題：

- **傳輸資料被偷看或竄改**：沒有加密時，訪客填寫的帳號、密碼、表單內容，在公共 Wi-Fi 或被動過手腳的網路環境中可能被第三方攔截。有了 HTTPS，傳輸內容會先加密，就算被攔截也讀不出來。
- **無法確認網站身分**：憑證由受信任的憑證機構（Certificate Authority，簡稱 CA）核發，瀏覽器會檢查憑證和網域是否相符，降低訪客連到假冒網站的機率。
- **瀏覽器安全警告影響轉換**：Chrome 會將 HTTP 網站標示為不安全；遇到登入、表單或付款頁面時，這類提示尤其容易讓訪客中止操作。Google 也建議網站使用 HTTPS 來改善使用者與網站的安全性（資料來源：[Google Search Central：Technical SEO](https://developers.google.com/search/docs/fundamentals/get-started)）。

在 SEO 上，Google Search Central 把安全連線列為良好頁面體驗的檢查面向之一，但沒有任何單一「頁面體驗分數」能保證排名。HTTPS 應視為網站的基本安全與使用條件，仍要和內容品質、可用性及技術維護一起處理（資料來源：[Google Search Central：Understanding Page Experience](https://developers.google.com/search/docs/appearance/page-experience)）。

### SSL、TLS 與 HTTPS 分別代表什麼

這三個名詞常被混用，實務上可以這樣區分：

| 名詞 | 白話解釋 | 現況 |
| --- | --- | --- |
| SSL（Secure Sockets Layer） | 早期的網路加密協定 | 已被淘汰，SSL 3.0 已正式停用，但「SSL 憑證」這個叫法一直沿用 |
| TLS（Transport Layer Security） | SSL 的後繼協定，負責實際加密 | 目前主流是 TLS 1.2 與 TLS 1.3 |
| HTTPS | 在 HTTP 上加入 TLS 加密的網站連線方式 | 網址開頭顯示 `https://` |

所以市面上賣的「SSL 憑證」技術上多是 TLS 憑證；主機後台的「SSL/TLS」、「SSL 憑證」或「HTTPS 憑證」通常都在處理同一套網站加密部署。檢查伺服器設定時，應停用 SSL 3.0、TLS 1.0 與 TLS 1.1 等舊協定，並依伺服器與訪客相容性設定支援 TLS 1.2、TLS 1.3（資料來源：[IETF RFC 7568：Deprecating SSL 3.0](https://datatracker.ietf.org/doc/html/rfc7568)、[IETF RFC 8446：TLS 1.3](https://datatracker.ietf.org/doc/html/rfc8446)）。

### HTTPS憑證如何保護資料與建立信任

訪客在網址列輸入 `https://` 開頭的網址後，瀏覽器和伺服器會先完成一段稱為「TLS 交握」的協商，才開始傳送網頁內容。流程可以簡化成四步：

1. **伺服器出示憑證**：網站把憑證交給瀏覽器，憑證裡有網域名稱、有效期限、核發機構和公開金鑰。
2. **瀏覽器驗證憑證**：瀏覽器會檢查憑證是否由受信任的 CA 核發、是否已過期，以及憑證上的網域和目前造訪的網址是否相符。只要有一項不符，就會跳出警告頁。
3. **協商連線金鑰**：瀏覽器會以憑證中的公開金鑰驗證伺服器身分，再透過 TLS 的金鑰交換機制建立只屬於這次連線的工作階段金鑰。
4. **開始加密傳輸**：之後的網頁內容、表單資料和 Cookie 都用工作階段金鑰加密。

放到實際情境裡：

- **會員登入**：帳號密碼送出時已經加密，同一個咖啡廳 Wi-Fi 上的其他人無法直接看到明文。
- **聯絡表單與詢價單**：姓名、電話、Email 這類個人資料在傳送途中有加密保護，也降低資料被竄改的機率。
- **線上付款**：結帳頁如果沒有 HTTPS，瀏覽器警告和付款服務的規範都會直接擋住交易流程。

TLS 保護的範圍是從訪客瀏覽器到你的伺服器之間的傳輸。資料存進資料庫之後的安全，要靠主機權限、備份和應用程式本身的防護（資料來源：[Cloudflare Learning：What happens in a TLS handshake](https://www.cloudflare.com/learning/ssl/what-happens-in-a-tls-handshake/)）。

(加入圖片：橫式流程示意圖，左側是筆電瀏覽器圖示，右側是伺服器圖示，中間用四個箭頭依序標示「出示憑證」「驗證網域與期限」「交換金鑰」「加密傳輸」，箭頭上方畫鎖頭與鑰匙小圖示；下方並排三個情境小卡「會員登入」「表單送出」「線上付款」；主色調為深藍與青綠，背景白色，文字使用繁體中文，風格為扁平資訊圖表)

## 選擇HTTPS憑證前，先判斷網站真正需要什麼

只要是對外公開的網站，不管是一頁式形象網站還是大型電商，都應該使用 HTTPS，差別在於要選哪一種憑證。挑選前可以先回答四個問題：

1. **網站有幾個網域？** 例如只有 `example.com`，還是同時有 `example.com.tw`、`example.jp`。
2. **有沒有子網域？** 例如 `blog.example.com`、`shop.example.com`、`member.example.com`。
3. **會不會處理會員或交易資料？** 登入、訂單、付款流程對身分辨識和維運穩定度的要求比較高。
4. **需要驗證到哪個程度？** 只要證明網域控制權，還是需要在憑證中載明公司組織資訊。

這四題的答案決定憑證的涵蓋範圍和驗證等級。另外，公開憑證的最長效期正在逐步縮短。依 CA/Browser Forum 通過的 SC-081v3 決議，2026 年 3 月 15 日起上限為 200 天，2027 年 3 月 15 日起降為 100 天，2029 年 3 月 15 日起再降到 47 天。不管選哪種憑證，都要把自動續期列進評估條件（資料來源：[CA/Browser Forum Ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)）。

### 免費與付費憑證差異不在加密強度

免費憑證和付費憑證在瀏覽器裡顯示的鎖頭一樣，使用的 TLS 加密演算法也一樣，訪客的資料不會因為憑證是免費的就比較容易被破解。兩者的差異在以下幾個面向：

| 比較面向 | 免費憑證 | 付費憑證 |
| --- | --- | --- |
| 驗證等級 | 以 DV（網域驗證）為主 | 可選 DV、OV、EV |
| 效期與續期 | 效期短，需要靠自動化續期 | 效期同樣受業界上限約束，部分方案提供管理平台協助續期 |
| 技術支援 | 多半靠社群文件或主機商協助 | 通常有客服或技術支援窗口 |
| 保障條款 | 一般沒有 | 部分方案附有保證金或責任保障條款 |
| 集中管理 | 多網站時需要自行建立管理機制 | 常提供多張憑證的集中管理介面 |

以 Let's Encrypt 為例，它目前核發的是 DV 憑證，並已公布效期縮短計畫：2026 年 5 月起，可自行選用的 tlsserver 設定檔改發 45 天憑證；2027 年 2 月起，預設設定檔改為 64 天；2028 年 2 月起，最長效期降為 45 天。Let's Encrypt 在 2025 年 6 月也停止寄送到期提醒信，所以使用免費憑證時，續期要靠伺服器上的自動化工具完成，不能等收到通知才處理（資料來源：[Let's Encrypt：Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45)、[Let's Encrypt：Expiration Notification Service Has Ended](https://letsencrypt.org/2025/06/26/expiration-notification-service-has-ended)）。

付費方案的費用會隨驗證等級、涵蓋網域數量和購買年限而有很大差距，而且效期縮短後，許多 CA 改用訂閱制，在訂閱期間內反覆重新簽發。比價時，建議把「一年內需要重新簽發幾次」和「是否支援自動化工具」一起列入比較，只看單張憑證價格容易算錯成本。

### DV、OV、EV 與單網域、多網域、萬用字元怎麼挑

選憑證要看兩個維度：驗證等級決定憑證能證明到什麼程度，涵蓋範圍決定一張憑證能保護哪些網址。

**驗證等級**

| 類型 | 驗證內容 | 核發速度 | 適合情境 |
| --- | --- | --- | --- |
| DV（Domain Validation，網域驗證） | 只確認申請者能控制該網域 | 快，自動化流程通常幾分鐘內完成 | 個人部落格、內容網站、多數中小企業官網 |
| OV（Organization Validation，組織驗證） | 除了網域，也查核公司登記資料 | 需要人工審核，通常以工作天計算 | 企業官網、B2B 服務、需要在憑證中載明組織名稱的網站 |
| EV（Extended Validation，延伸驗證） | 審核最嚴格，需要更完整的組織文件 | 最久 | 金融機構或有內控、稽核要求的單位 |

現在主流瀏覽器已經不在網址列顯示 EV 的公司名稱綠色標籤，一般訪客從外觀幾乎分不出 DV 和 EV。選擇 OV 或 EV 通常是因為企業內部稽核、合作夥伴規範或採購要求，一般網站選 DV 就能取得完整的加密保護。

**涵蓋範圍**

| 類型 | 保護範圍 | 適合情境 |
| --- | --- | --- |
| 單網域憑證 | 一個網域，例如 `www.example.com`；是否也涵蓋不含 www 的版本，要以憑證的 SAN 清單為準 | 只有一個網站的個人或品牌 |
| 多網域憑證（SAN/UCC） | 同一張憑證列出多個不同網域 | 集團有多個品牌網域或多國網域 |
| 萬用字元憑證（Wildcard） | `*.example.com`，涵蓋同一層的所有子網域 | 子網域多、會持續新增，例如 `blog.`、`shop.`、`help.` |

萬用字元憑證只涵蓋一層子網域，`*.example.com` 不包含 `api.shop.example.com`。另外，若透過 ACME 自動化協定申請萬用字元憑證，通常要用 DNS 驗證，所以需要 DNS 的修改權限或 DNS 服務商的 API（資料來源：[Let's Encrypt：Challenge Types](https://letsencrypt.org/docs/challenge-types/)）。

依常見情境整理如下：

- **個人網站或部落格**：DV + 單網域，搭配主機商內建的自動續期就夠用。
- **中小企業官網**：DV 或 OV + 單網域。若另外架了 `blog.` 子網域做內容行銷，可以直接各自申請，或改用萬用字元。
- **會員或電商服務**：DV 已經能提供完整加密；如果金流合作方或企業內控有要求，再評估 OV。這類網站更該投資的是續期監控，避免憑證過期讓結帳頁中斷。
- **集團多品牌、多子網域**：多網域或萬用字元憑證，並建立一份憑證清單，記錄每張憑證涵蓋哪些網址、由誰負責續期。

### 不要只看憑證類型，還要確認部署責任

實務上常見的狀況是：行銷部門買了一張付費憑證，拿到檔案後才發現主機是共享方案，不能上傳自訂憑證；或是網站前面接了 CDN，憑證裝在原始主機上，訪客看到的卻是 CDN 發的另一張憑證。所以申請之前，先確認憑證由誰部署、由誰續期。

| 部署方式 | 誰管憑證 | 你需要確認的事 |
| --- | --- | --- |
| 主機商代管 | 主機商在後台一鍵啟用並自動續期 | 方案是否包含免費憑證、是否支援上傳自購憑證、續期失敗時會不會通知 |
| CDN 或反向代理 | CDN 在邊緣節點提供憑證給訪客 | CDN 到原始主機這一段是否也加密。以 Cloudflare 為例，Flexible 模式只加密訪客到 Cloudflare 這段，建議原始主機也裝有效憑證，並改用 Full (strict) 模式 |
| 網站維護廠商 | 外包工程師負責安裝與續期 | 合約是否寫明續期責任、到期前多久處理、廠商更換時憑證和私密金鑰怎麼交接 |
| 自行管理（VPS、雲端主機） | 內部工程人員 | 是否已設定 ACME 自動續期、續期後網頁伺服器是否自動重新載入、有沒有到期監控 |

判斷順序建議是：先確認網域的 DNS 指向哪裡（主機或 CDN），再確認那個位置由誰管理，最後才決定要買哪張憑證、用什麼方式續期。網站搬家、換 CDN 或更換維護廠商時，也要重新走一次這個流程（資料來源：[Cloudflare Docs：Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)）。

## 申請與啟用HTTPS憑證的實際流程

確認憑證類型和部署責任後，就可以開始操作。每個步驟都依「動作、必要條件、完成確認」整理，照順序做完，網站就能正式使用 HTTPS。

(加入圖片：垂直五階段流程圖，由上而下依序為「選擇憑證」「網域驗證」「安裝憑證」「HTTPS 測試」「續期安排」，每階段左側有圓形圖示（清單、DNS 地球、伺服器、放大鏡、日曆循環箭頭），右側分三欄小字標示「動作／必要條件／完成確認」；配色為深藍底框搭配青綠重點色，淺灰背景，繁體中文標籤，扁平簡潔風格)

**步驟 1：選擇憑證**

- **動作**：依前一節的判斷，決定驗證等級、涵蓋範圍，以及使用主機商內建、CDN 提供還是自行申請。
- **必要條件**：列出所有需要 HTTPS 的網址，包含 www 與不含 www 的版本、所有子網域。
- **完成確認**：手上有一份網址清單，每個網址都對應到一張憑證和一位負責人。

**步驟 2：網域驗證**

- **動作**：CA 會要求你證明擁有網域控制權，常見方式有三種：在 DNS 新增指定的 TXT 記錄、在網站指定路徑放一個驗證檔案，或收取寄到網域管理信箱的驗證信。若是 OV/EV，還要配合公司資料審核。自行產生 CSR（Certificate Signing Request，憑證簽署請求，內含公開金鑰與網域資訊的申請檔）時，私密金鑰要留在伺服器上妥善保存，不要用 Email 傳送。
- **必要條件**：DNS 管理權限，或網站根目錄的寫入權限。
- **完成確認**：CA 通知驗證通過，並核發憑證檔案；如果是主機商或 CDN 代管，後台狀態會顯示「已啟用」或「有效」。

**步驟 3：安裝憑證**

- **動作**：把憑證、中繼憑證（完整憑證鏈）和私密金鑰設定到網頁伺服器或主機後台，然後重新載入伺服器設定。
- **必要條件**：伺服器管理權限，或主機後台的 SSL 設定頁面。
- **完成確認**：用 `https://` 開啟網站時沒有出現警告頁，點網址列的鎖頭圖示，看得到正確的網域和到期日。

**步驟 4：HTTPS 測試**

- **動作**：用 SSL Labs 的 SSL Server Test 等線上工具檢測網站，確認憑證鏈完整、協定版本和加密設定正常。
- **必要條件**：網站已經能對外連線。
- **完成確認**：檢測結果沒有憑證鏈不完整、網域不符的錯誤，且未啟用 TLS 1.1 以下的舊協定（資料來源：[Qualys SSL Labs SSL Server Test](https://www.ssllabs.com/ssltest/)）。

**步驟 5：續期安排**

- **動作**：設定自動續期（ACME 用戶端、主機商或 CDN 的自動續期功能），並另外建立到期監控，例如網站監控服務的憑證到期提醒。
- **必要條件**：續期工具要有持續可用的驗證權限，例如 DNS API 金鑰沒有失效、驗證路徑沒有被防火牆擋住。
- **完成確認**：做一次測試續期（許多 ACME 用戶端都有模擬續期指令），並在行事曆記下下一次到期日和負責人。

### 安裝後要完成HTTP轉HTTPS與網站檢查

憑證裝好只代表網站「可以」用 HTTPS 開啟。如果訪客輸入的是 `http://`，或 Google 索引裡還留著舊網址，網站仍然會以未加密的方式提供服務。正式上線前，建議依這份清單檢查：

**導向設定**

1. 把所有 HTTP 網址用 301 永久重新導向到對應的 HTTPS 網址，並保持同一路徑，例如 `http://example.com/about` 要導向 `https://example.com/about`，不要全部導回首頁。
2. 決定 www 或不含 www 的其中一個作為正式版本，其他組合只導向一次就到位，避免 `http → https → www` 這種多次跳轉。
3. 網站穩定運作一段時間後，再評估啟用 HSTS（HTTP Strict Transport Security，要求瀏覽器之後一律用 HTTPS 連線的標頭）。HSTS 一旦生效，瀏覽器會在設定期間內強制使用 HTTPS，萬一憑證出問題也無法退回 HTTP，所以要先確認續期機制穩定。

**網站內部檢查**

- **首頁與主要頁面**：開啟瀏覽器開發人員工具的 Console，看有沒有 Mixed Content 警告。混合內容指的是 HTTPS 頁面裡還載入 `http://` 開頭的圖片、JavaScript 或 CSS，瀏覽器可能直接封鎖這些資源，造成版面跑掉或功能失效。
- **表單與登入**：實際送出一次聯絡表單、登入一次會員，確認表單的 `action` 網址和登入後的跳轉網址都是 HTTPS。
- **網站資源與設定**：CMS 的網站網址設定、canonical 標籤、XML Sitemap、內部連結、結構化資料裡的網址，都要改成 HTTPS 版本。
- **追蹤與搜尋工具**：在 Google Search Console 確認 HTTPS 版本的資源已經驗證（網域資源會自動涵蓋兩種通訊協定），並檢查 GA4 資料串流的網址和轉換事件在切換後有沒有正常記錄。

如果你的網站遇到切換 HTTPS 後 GSC 曝光短暫波動的情況，可以先檢查導向是否全部為 301、Sitemap 是否已經換成 HTTPS 網址，以及 canonical 有沒有還指向 HTTP 版本。Google 把 HTTP 轉 HTTPS 視為網址變更的網站搬遷，同樣適用搬家時的檢查原則（資料來源：[Google Search Central：Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)、[MDN：Mixed content](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content)）。

### 憑證警告出現時，優先檢查哪些項目

網站突然出現「你的連線不是私人連線」這類警告時，建議照以下順序排查，越前面的原因越常見，也越容易處理：

| 優先順序 | 可能原因 | 常見錯誤訊息 | 檢查與處理方式 |
| --- | --- | --- | --- |
| 1 | 憑證已過期 | `NET::ERR_CERT_DATE_INVALID` | 點鎖頭或警告頁查看到期日；確認自動續期為什麼失敗，例如 DNS 驗證金鑰失效、伺服器沒有重新載入新憑證 |
| 2 | 網域名稱不符 | `NET::ERR_CERT_COMMON_NAME_INVALID` | 確認憑證有沒有涵蓋目前的網址，例如只簽了 `www.example.com`，訪客卻輸入 `example.com`；新增子網域後常發生 |
| 3 | 缺少中繼憑證 | 部分裝置或瀏覽器才出現警告 | 電腦正常、手機報錯時特別可疑；安裝時要使用完整憑證鏈（fullchain），再用 SSL Labs 檢測確認 |
| 4 | 自簽憑證 | `NET::ERR_CERT_AUTHORITY_INVALID` | 測試環境的憑證被搬到正式站，或伺服器預設憑證沒有替換；公開網站要改用受信任 CA 核發的憑證 |
| 5 | 混合內容 | 鎖頭消失、Console 出現 Mixed Content | 找出頁面上仍用 `http://` 載入的資源，改為 HTTPS 或移除 |

排查時另外有兩個細節可以一起看：訪客電腦的系統時間如果嚴重錯誤，也會誤判憑證過期；網站接了 CDN 的話，要分清楚出錯的是 CDN 邊緣憑證還是原始主機憑證。

公開網站不應該要求一般訪客點「繼續前往」或手動安裝、信任憑證。這樣做會讓訪客習慣忽略安全警告，也讓假冒網站更容易得手。自簽憑證只適合內部測試或封閉環境；對外服務出現憑證警告時，應該由網站端修正，不能用教學文件請訪客略過。

## 常見問題

### 如何申請HTTPS憑證

申請前先確認兩項權限：網域控制權（能修改 DNS 記錄或收取網域驗證信）和伺服器管理權（能進主機後台或伺服器安裝憑證）。確認後依序操作：

1. 選擇憑證來源：主機商內建、CDN 提供，或向 CA 自行申請。
2. 完成網域驗證（DNS 記錄、驗證檔案或 Email）。
3. 安裝憑證與完整憑證鏈，並設定 HTTP 301 導向 HTTPS。
4. 用瀏覽器和 SSL 檢測工具測試連線，並設定自動續期。

如果兩項權限分屬不同單位，例如網域在行銷部門手上、主機由外包廠商管理，先把雙方窗口約好再開始，驗證和安裝會順利很多。

### 哪裡可以免費獲得SSL憑證

取得免費憑證主要有三個方向：

- **主機服務**：許多虛擬主機和網站建置平台在後台提供免費憑證，通常能一鍵啟用並自動續期。
- **CDN 服務**：網站接上 CDN 後，多半可以使用 CDN 核發的邊緣憑證；若需要端到端加密，仍要確認 CDN 到原始主機的加密模式與原始站憑證。
- **免費憑證機構**：透過支援 ACME 協定的用戶端工具，在自己管理的伺服器上申請與自動續期 DV 憑證。

不管選哪一種，都要確認兩件事：續期是否完全自動化，以及續期失敗時由誰收到通知、誰負責處理。公開憑證的效期會持續縮短到 47 天，靠人工記日期續期的做法會越來越難維持。

### HTTPS一定安全嗎

HTTPS 保護的是傳輸途中的資料，並確認你連到的伺服器確實持有該網域的有效憑證。它無法保證網站內容可信，也無法防止帳號密碼外洩或交易詐騙。詐騙網站同樣能申請 DV 憑證，網址列一樣會出現鎖頭。

身為訪客，瀏覽時可以留意三點：網址的網域拼寫是否正確（例如數字 0 和字母 o 的替換）、要輸入個資或付款前確認網站身分和官方管道一致，以及瀏覽器跳出憑證警告時不要略過。身為網站管理者，除了維持憑證有效，還要搭配帳號雙重驗證、系統更新、權限控管與備份，網站安全才算完整。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Search Central：Technical SEO](https://developers.google.com/search/docs/fundamentals/get-started)：驗證 Google 對 HTTPS 與網站安全的建議。
- [Google Search Central：Understanding Page Experience](https://developers.google.com/search/docs/appearance/page-experience)：驗證安全連線與頁面體驗的關係。
- [IETF RFC 7568](https://datatracker.ietf.org/doc/html/rfc7568) 與 [IETF RFC 8446](https://datatracker.ietf.org/doc/html/rfc8446)：驗證 SSL 3.0 淘汰與 TLS 1.3 規範。
- [CA/Browser Forum Ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)：驗證公開憑證效期縮短時程。
- [Let's Encrypt：Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45)：驗證 Let's Encrypt 效期調整與自動續期需求。
- [Cloudflare Docs：Encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：驗證 CDN 與原始主機的加密模式。
- [Google Search Central：Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)：驗證 HTTP 轉 HTTPS 的重新導向與索引遷移建議。
