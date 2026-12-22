# Cloudflareerror 是什麼？常見錯誤代碼判讀與排除順序

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-error-codes/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站前一秒還正常，下一秒訪客就看到 Cloudflare 標誌與四位數或三位數錯誤碼，通常表示請求在傳遞的某個環節受阻。Cloudflare 在已代理的 DNS 記錄上會以反向代理與 CDN 的方式，處理訪客到原始主機（origin server，實際存放網站檔案與程式的伺服器）之間的 HTTP/HTTPS 流量；任一環節失敗時，可能由 Cloudflare 顯示錯誤頁面。[Cloudflare 的反向代理說明](https://developers.cloudflare.com/fundamentals/concepts/how-cloudflare-works/)

看到錯誤頁面後，先讀懂代碼，再決定要檢查 Cloudflare 設定、主機商，或網站開發端。先清快取、關閉 Proxy 或暫停服務，會同時改變多個變因，反而不利於定位原因。

## 先看 Cloudflare_error 顯示的代碼與畫面

Cloudflare 的預設錯誤頁面通常會顯示訪客瀏覽器（You）、Cloudflare 節點與主機（Host）的連線狀態；自訂錯誤頁面可能改變外觀。若能重現問題，也可在瀏覽器開發者工具或 `curl -v` 檢查回應標頭的 `cf-error-type`，協助判斷是 DNS、原始主機連線或其他 Cloudflare 元件產生的錯誤。[Cloudflare 錯誤診斷標頭](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-error-headers/)

- **訪客 → Cloudflare 這一段失敗**：可能與訪客端網路、地區封鎖、防火牆規則或安全性設定有關，例如 1020 存取遭拒。
- **Cloudflare → 原始主機這一段失敗**：多數 5xx 系列錯誤屬於此類，代表 Cloudflare 已接到請求，但無法取得原始主機的正常回應。
- **DNS 解析階段失敗**：1000、1001、1016 這類代碼表示網域或原始主機的解析設定需要檢查。

在動手排除之前，先記錄下列三項資料：

1. **完整錯誤代碼**：不要只記 5 開頭；520 與 522 的處理方向不同。
2. **Ray ID**：錯誤頁面下方或回應標頭的 `Cf-Ray` 值可用來對照 Cloudflare 與原始主機紀錄。Ray ID 是每次經過 Cloudflare 的請求識別資訊，但不保證在所有情況下絕對唯一。[Cloudflare Ray ID 說明](https://developers.cloudflare.com/fundamentals/reference/cloudflare-ray-id/)
3. **發生時間與時區**：精確到分鐘並註明本地時間或 UTC，才能與伺服器紀錄及 Cloudflare 分析資料對齊。

另外補記兩項資訊可加快判斷：錯誤是**所有人都遇到**還是**只有部分地區或部分使用者**，以及是**整站失敗**還是**只有特定路徑失敗**。單一 URL 出錯時，程式邏輯、特定 API 或慢查詢較值得優先檢查；整站同時出錯時，則要先確認 DNS、主機與網路連線。

例如，若錯誤碼為 522，且以原始主機 IP 直連測試正常、經 Cloudflare 卻失敗，主機防火牆或資安設備封鎖 Cloudflare IP 範圍便是常見原因；仍應以主機紀錄與設定完成確認。[Error 522 的官方排查項目](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/)

### Cloudflare_error 常見代碼如何分群

把代碼分群，有助於快速決定優先聯絡或檢查的責任端。以下三群涵蓋常見情況。

**第一群：5xx 原始主機連線問題**

這一群的共同點是 Cloudflare 已收到請求，但與原始主機的連線或回應出了狀況。Cloudflare 建議，多數 5xx 錯誤應先請主機商或網站管理者協助檢查，並提供錯誤碼、完整網址、發生時間與時區。[Cloudflare 5xx 疑難排解](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

| 代碼 | 含義 | 常見原因 |
| --- | --- | --- |
| 520 | 原始主機回傳空白、異常或 Cloudflare 無法解讀的回應 | 程式或主機異常、回應標頭過大、格式錯誤的回應 |
| 521 | 原始主機拒絕連線 | Web 服務停止、原始主機防火牆封鎖 Cloudflare IP |
| 522 | Cloudflare 連線至原始主機逾時 | 主機過載、封鎖 Cloudflare IP、TCP 交握或後續 ACK 逾時 |
| 523 | 原始主機無法到達 | DNS 記錄指向錯誤 IP，或 Cloudflare 與主機之間有路由問題 |
| 524 | Cloudflare 已建立 TCP 連線，但主機未在 Proxy Read Timeout 內送出 HTTP 回應 | 長時間程式、慢查詢或主機資源不足 |

524 代表 TCP 連線已建立，但原始主機預設在 125 秒內沒有送出 HTTP 回應。大量報表匯出、圖片處理或缺少索引的資料庫查詢都可能觸發它；優先縮短請求、改用背景工作與狀態查詢，或由符合資格的 Enterprise 設定評估逾時調整。[Error 524 的逾時條件與處理方式](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/)

**第二群：SSL 驗證問題**

525 與 526 都發生在 Cloudflare 嘗試以 HTTPS 連到原始主機時。525 是 SSL/TLS 握手失敗；526 則是 Full (strict) 模式無法驗證原始主機憑證。[Error 525](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/)／[Error 526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)

Cloudflare 的 SSL/TLS 加密模式包括 Off、Flexible、Full、Full (strict) 與 Strict (SSL-Only Origin Pull)。Flexible 的 Cloudflare 至原始主機區段使用 HTTP；Full 使用 HTTPS 但不驗證原始主機憑證；Full (strict) 則要求憑證未過期、主機名稱相符，且由公開 CA 或 Cloudflare Origin CA 簽發。[SSL/TLS 加密模式](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)

主機憑證過期、名稱不符或憑證鏈不完整且 Cloudflare 設為 Full (strict) 時，訪客可能看到 526。處理方向是修正憑證設定，或安裝 [Cloudflare Origin CA 憑證](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/) 後使用 Full (strict)。若改用 Flexible，Cloudflare 到主機的流量不加密，也可能引發重新導向迴圈，因此不應作為常態解法。

**第三群：DNS 設定問題**

1000、1001、1016 的共同訊號是 DNS 或原始主機名稱解析需要優先檢查。

- **[1000（DNS points to prohibited IP）](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1000/)**：常見於 A 記錄指向 Cloudflare IP，或原始端反向代理又將請求送回 Cloudflare，形成迴圈。
- **[1001（DNS resolution error）](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1001/)**：可能是請求送至不存在的 Cloudflare 網域、外部網域 CNAME 指向 Cloudflare 網域，或 CNAME 目標本身無法解析。
- **[1016（Origin DNS error）](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1016/)**：Cloudflare 無法解析原始主機 IP，常見於缺少 A 記錄或 CNAME 指向無法解析的外部網域。

這一群應先檢查 Cloudflare DNS 面板與網域設定。網站搬遷後若主機 IP 或 CNAME 目標已改變，舊 DNS 記錄便可能導致 1016。

## Cloudflare_error 的排除流程

排錯時避免同時調整多項設定。依下列順序進行，並在每一步留下完成判斷，下一次事件才有可追溯的依據。

**步驟一：確認代碼並縮小範圍**

記下錯誤碼、Ray ID、時間、時區與完整 URL，接著以不同網路環境和裝置重試，確認是全站性問題或單一路徑問題。可執行 `curl -I https://你的網域.com` 觀察回傳狀態與標頭；若回應含 `cf-ray`，表示該次請求經過 Cloudflare。[Cloudflare 的 `cf-ray` 檢查方式](https://developers.cloudflare.com/speed/troubleshooting/slow-website/)

*完成判斷*：能明確說出代碼、受影響環節與影響範圍。

**步驟二：檢查 DNS 與主機可達性**

進入 Cloudflare 的 DNS 頁面，核對 A 記錄或 CNAME 是否指向正確主機，並確認代理狀態：橘色雲朵代表 HTTP/HTTPS 流量經過 Cloudflare，灰色雲朵則只提供 DNS 解析。

接著以保留正確網域名稱與 SNI 的方式測試原始主機。例如：

1. 使用 `curl --resolve 你的網域.com:443:主機IP https://你的網域.com/`，讓請求直連主機 IP，但仍傳送正確的 Host 與 TLS SNI。單獨對 IP 執行 HTTPS `curl` 常因憑證名稱或虛擬主機設定而無法正確判讀。
2. 也可暫時在本機 hosts 檔加入「主機 IP 網域」對應，再以瀏覽器或 `curl` 測試；測試完成後立即還原 hosts 檔。
3. 若直連正常、經 Cloudflare 失敗，請主機商確認防火牆、WAF 或速率限制是否允許 [Cloudflare 官方 IP 範圍](https://www.cloudflare.com/ips/)。

*完成判斷*：能確認原始主機可正常回應，或已取得其無法回應的紀錄與原因。

**步驟三：檢查 SSL 模式與憑證**

只有錯誤碼為 525、526，或出現 HTTPS 重新導向迴圈時，才優先進行這一步。檢查原始主機憑證的有效期間、CN/SAN 是否涵蓋請求主機名稱、憑證鏈是否完整，以及 Cloudflare 的加密模式是否與主機能力相符。Full (strict) 的原始主機必須在 443 埠提供符合驗證條件的憑證。[Full (strict) 的必要條件](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)

可用 `openssl s_client -connect 主機IP:443 -servername 你的網域.com -showcerts` 確認主機實際送出的憑證與 SNI 行為。Cloudflare Origin CA 僅供 Cloudflare 與原始主機之間使用，直接以一般瀏覽器或公開信任鏈檢查時可能顯示不受信任，這不代表它無法搭配 Full (strict)。

*完成判斷*：主機的 443 埠、SNI、憑證有效期、主機名稱與 Cloudflare SSL/TLS 模式均已核對，且測試後不再出現相同 525 或 526。

**步驟四：查看伺服器紀錄**

到主機檢視 Web server 的錯誤紀錄（例如 Nginx `error.log`、Apache `error_log`）、PHP 或應用程式錯誤紀錄，以及系統資源紀錄。以步驟一記下的時間對照 OOM、程式例外、資料庫連線滿載、服務重啟，以及位於 Cloudflare 與原始主機之間的負載平衡器、快取或防火牆紀錄；問題未必只會出現在 Web server log。[Cloudflare 5xx 的紀錄檢查建議](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

Cloudflare HTTP Traffic 的 Error analytics 可用 Edge status code 或 Origin status code 篩選 5xx；Log Explorer 可在可用的帳戶方案與權限範圍內，以 Ray ID 查詢。Error analytics 是流量樣本，應與主機紀錄交叉比對。[Cloudflare 5xx 分析功能說明](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)

*完成判斷*：能在紀錄中指出一項與錯誤時間吻合的具體訊息，或明確記錄已檢查但未命中的紀錄範圍。

**步驟五：修正後再次驗證**

修正後，清除瀏覽器快取再開啟網站、換另一個網路環境測試，並持續觀察 15 至 30 分鐘是否間歇性復發。原本屬於間歇性錯誤時，可加設外部 uptime 監測，保留發生時間與影響範圍。

*完成判斷*：觀察期間未再出現同一錯誤碼，且 Cloudflare 與主機的狀態碼趨勢回穩。

### 不要只重開 Cloudflare 快取

清除快取（Purge Cache）適用於內容更新後，訪客仍看到舊文章、舊圖片或舊版 CSS/JavaScript 的情境。這類狀況是快取副本過期或需要立即刷新，清除後會重新向原始主機取得內容。Cloudflare 建議優先使用單一 URL 的 Purge by URL；也可依需求使用 prefix、hostname 或其他範圍的清除方式。[Cloudflare 快取清除選項](https://developers.cloudflare.com/cache/how-to/purge-cache/)

520、521、522、524 表示原始主機連線或回應已有問題，525、526 屬於 TLS 連線問題，1016 則是原始主機 DNS 解析問題；這些狀況需要依代碼處理，清除快取無法修正根因。全站清除後，原本由邊緣快取回應的資源會在後續請求成為 cache miss，因而增加回源請求；主機已高負載時應更謹慎評估範圍。

建議固定採用以下順序：**先讀錯誤碼 → 判斷責任端 → 查主機與中介層紀錄 → 執行對應修正**。內容更新確實需要暫時略過快取時，可使用 Development Mode；它會暫停邊緣快取三小時，且不會清除既有快取。[Development Mode 的行為與期限](https://developers.cloudflare.com/cache/reference/development-mode/)

## 常見問題

### Cloudflare_error 會影響 SEO 嗎

短暫的 5xx 錯誤通常不會立刻讓既有網址消失，但 Googlebot 會暫時降低抓取頻率；當伺服器重新穩定回傳 2xx，Google 會逐步提高抓取。持續回傳伺服器錯誤的已收錄 URL，最終可能被移出索引。[Google：HTTP 狀態碼如何影響爬蟲](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)

持續且高頻率的可用性問題，會降低可成功抓取的頁面數，拖慢新內容被重新處理的機會，也會直接造成訪客流失與轉換中斷。判斷頻率可用下列三組資料交叉對照：

| 資料來源 | 要看什麼 | 判讀方式 |
| --- | --- | --- |
| Google Search Console → 設定 → 檢索統計資料 | 伺服器錯誤（5xx）的回應數與趨勢 | 5xx 佔比是否出現明顯尖峰或持續攀升 |
| GSC → 網頁索引狀態報表 | 「伺服器錯誤 (5xx)」分類下的網址數 | 數量持續增加代表問題尚未排除 |
| Cloudflare HTTP Traffic／Analytics | 依狀態碼分組的請求量與時間分布 | 錯誤是否集中在特定時段或路徑 |

若同一時間區間在三處都出現吻合尖峰，先處理主機穩定度與錯誤根因，再回頭觀察抓取與索引恢復情況。外部 uptime 監測可保留長期紀錄，方便與主機商溝通。

### Cloudflare_error 出現後應先找誰

把錯誤碼對應到責任端，可減少來回確認。以下表格可作為初步判斷依據：

| 錯誤類型 | 先找誰 | 具體要問什麼 |
| --- | --- | --- |
| 521、522、523 | 主機商 | 主機服務是否運行？防火牆或速率限制是否封鎖 Cloudflare IP 範圍？ |
| 520、524 | 網站開發端與主機商 | 程式是否有例外、異常回應標頭或慢查詢？主機資源是否不足？ |
| 525、526 | 主機商（憑證）＋ 核對 Cloudflare SSL/TLS 模式 | 443 埠、SNI、憑證有效期、主機名稱與憑證鏈是否正確？ |
| 1000、1001、1016 | 檢查 Cloudflare DNS 設定，必要時洽網域或主機供應商 | A/CNAME 記錄是否正確？是否仍指向舊主機或無法解析的目標？ |
| 1020 及存取遭拒類 | 檢查 Cloudflare 安全性設定 | WAF 規則、IP 存取規則或 Bot 管理是否誤擋？ |

Cloudflare 對多數 5xx 的官方建議是先聯絡主機商或網站管理者。聯絡時一併提供錯誤代碼、Ray ID、發生時間（含時區）、受影響的完整 URL，以及已完成的測試結果，例如「以 `--resolve` 直連正常，經 Cloudflare 失敗」。這些資訊可讓對方直接對照紀錄。

**接下來可以做的事**：將本次事件的代碼、原因與修正方式記成簡短處理紀錄，為網站建立外部 uptime 監測，並定期查看 GSC 檢索統計資料與 Cloudflare 通知。持續累積事件紀錄，有助於在訪客回報前發現重複性的可用性問題。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare：5xx errors](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)：驗證 5xx 的初步處理、必備回報資料與分析功能。
- [Cloudflare：Error 524](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/)：驗證 524 的 125 秒預設 Proxy Read Timeout 與處理方向。
- [Cloudflare：SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：驗證 Full、Full (strict) 與 Strict (SSL-Only Origin Pull) 的模式差異。
- [Cloudflare：Error 1000、Error 1001、Error 1016](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/)：驗證 DNS 類錯誤的分類；正文已分別連至各代碼官方頁。
- [Cloudflare：Purge cache](https://developers.cloudflare.com/cache/how-to/purge-cache/)：驗證建議優先以單一 URL 清除快取。
- [Google：How HTTP Status Codes Affect Google's Crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)：驗證 5xx 對抓取與索引的影響。
