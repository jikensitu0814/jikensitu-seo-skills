# Cloudflare CDN 是什麼？先理解快取、加速與網站適用條件

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-cdn/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站載入慢、活動檔期一上流量就掉、主機商每個月寄來的頻寬用量越看越心驚，常會讓人開始考慮導入 CDN。台灣的中小型網站與電商常把 Cloudflare 列為候選方案之一。

Cloudflare CDN（Content Delivery Network，內容傳遞網路）是一層架在網站主機前面的全球快取網路。將網域設為 Cloudflare 代理後，訪客會先連到 Cloudflare 的 Anycast 網路；若邊緣節點已有可直接回應的內容，就不必再次向來源站取得資料。縮短回源與重複傳輸，正是使用者可能感受到載入變快的原因。

CDN 處理的是內容傳遞與快取層；程式邏輯、資料庫查詢和主機規格仍由來源站負責。先釐清慢在哪一層，才能避免導入後出現文章更新未反映、登入狀態異常等更難追查的問題。

## Cloudflare CDN 如何讓內容更快送到訪客手上

CDN 的核心機制是邊緣快取（edge cache）與就近傳遞。Cloudflare 目前在全球 [348 個城市](https://www.cloudflare.com/network/)設有資料中心；代理 DNS 記錄時，訪客查到的是 Cloudflare IP，而 Anycast 路由會把請求送往鄰近的資料中心，再由 Cloudflare 視快取與規則決定是否向來源站取回內容。[Cloudflare 對 Anycast 與代理 IP 的說明](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)指出，DNS 不會固定指向某一台最近伺服器，實際傳遞路徑由網路路由決定。

實際流程可以拆成三步：

1. 訪客在瀏覽器輸入網址，DNS 解析後先連到 Cloudflare 邊緣網路。
2. 節點檢查資源是否已在快取中；若有且仍可使用，便直接回應給訪客，這次請求不必向來源站取回內容。
3. 若快取不存在、過期或規則要求回源，Cloudflare 才向來源站取得內容，並依快取規則決定是否保留副本。

例如首位訪客可能觸發回源，後續請求若命中可共用的快取，便能直接取得副本。距離與回源次數減少，對圖片、CSS、JavaScript 這類體積大且不常變動的檔案通常特別有幫助。

### CDN 與網站主機分別負責什麼

CDN 與網站主機各自處理不同工作：

| 角色 | 負責的工作 | 沒有它會怎樣 |
| --- | --- | --- |
| 來源站（網站主機） | 儲存原始檔案與資料庫、執行 PHP／Node 等程式、產生動態頁面、處理會員登入與訂單寫入 | 網站沒有可提供的原始內容與動態處理能力 |
| Cloudflare CDN | 在邊緣節點保存可快取副本、就近回應、承接重複流量、代理 TLS 連線與部分防護功能 | 網站仍可運作，但請求更常回到來源站，延遲與負載可能上升 |

來源站是內容的真實來源（source of truth）。邊緣節點保存的是有存活時間的副本；TTL（Time To Live）到期後，Cloudflare 會依回應標頭與規則重新取得或驗證內容。這也解釋了內容已更新、前台仍顯示舊版的情況：來源站已變更，訪客取得的可能仍是未失效的快取副本。

Cloudflare 預設依副檔名快取多種靜態資源，但**預設不快取 HTML 與 JSON**；因此只開啟代理時，文章頁 HTML 通常仍會回到來源站，效益主要來自靜態資產與連線層。[Default Cache Behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)列出預設可快取的副檔名、回應標頭優先順序與 Edge TTL。

## 導入 Cloudflare CDN 能解決哪些網站問題

導入 CDN 後可以合理期待的改善集中在四個面向，但每一項都有它到不了的地方。把限制也一起理解，才能正確判讀導入成效。

### 載入速度

**可預期的改善**：靜態資源的傳輸時間可能下降，尤其是來源站與訪客相距較遠時。Cloudflare 也在訪客與來源站之間代理連線，支援的通訊協定與快取設定可能降低部分連線與傳輸成本。這些改善有機會反映在 LCP（Largest Contentful Paint，最大內容繪製）或 TTFB（Time To First Byte，首位元組時間），但仍要以實際欄位資料與測試結果判斷。

**限制**：若瓶頸是伺服器產生 HTML 的時間過長，例如未加索引的 SQL 查詢跑了 1.8 秒，未快取 HTML 時 CDN 仍得等待來源站回應。前端 JavaScript 執行過重導致 INP（Interaction to Next Paint，互動至下次繪製）不佳，也需要從前端程式與第三方資源處理。

### 流量尖峰

**可預期的改善**：媒體報導、電子報發送或廣告投放帶來的短時間流量，若大部分請求命中快取，來源站只需處理其中一部分請求。對規格有限的共享主機或小型 VPS，這能降低來源站直接承受的重複靜態請求。

**限制**：尖峰若集中在結帳、會員登入、搜尋等不宜共用快取的動態路徑，來源站仍需處理實際交易與查詢。促銷活動前除了 CDN，仍應測試後端容量與關鍵流程。

### 來源站頻寬

**可預期的改善**：命中快取的請求不需要每次都由主機傳送相同檔案。圖片與影音占比較高的網站，能減少回源傳輸量，對按流量計費的主機可能帶來成本差異。

**限制**：節省頻寬不代表主機資源一定足夠。CPU、記憶體與資料庫連線數仍可能成為獨立瓶頸。

### 基礎防護

**可預期的改善**：代理 DNS 記錄會讓訪客取得 Cloudflare IP，降低來源站 IP 直接暴露的機會；Cloudflare 也提供 DDoS 防護與免費 Universal SSL。Free 方案可啟用 Bot Fight Mode 進行全網域的基礎機器人挑戰，但它的控制粒度與企業級 Bot Management 不同，應依方案與需求評估。[來源站保護指南](https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/)、[Universal SSL](https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/)與 [Bot Fight Mode](https://developers.cloudflare.com/bots/plans/free/)可供核對功能範圍。

**限制**：來源站 IP 可能因歷史 DNS、未代理的子網域或郵件設定等因素外洩，攻擊者仍可能直接連線。來源站防火牆應只允許 Cloudflare IP 範圍及必要的可信服務來源；應用程式層漏洞，例如未更新外掛或 SQL Injection，也需要由網站本身修補。

## Cloudflare CDN 的快取設定要先看什麼

設定快取之前，先盤點四件事：內容的動靜態屬性、來源站回應了哪些標頭、需要哪些規則覆寫預設行為，以及 HTTPS 模式是否設對。這四件事互相牽動，只調其中一項常會得到不如預期的結果。

### 靜態內容與動態內容的界線

靜態內容是所有訪客看到都一樣的資源，例如圖片、CSS、JS、字型與 PDF。這類資源可設定較長 TTL；搭配帶版本雜湊的檔名，例如 `main.a3f9c2.css`，便能在更新時以新檔名避開舊快取。

動態內容會因使用者或時間而異，例如購物車、會員中心、後台、即時庫存與個人化推薦。這些內容不應進入共用快取，否則可能讓使用者看到其他人的資料。

部落格文章、商品頁與分類頁則常介於兩者之間。匿名訪客看到的內容大致相同，登入後卻可能出現個人化訊息；能否快取取決於頁面架構是否可將個人化區塊交由前端 JavaScript 或獨立 API 處理。

### 來源站回應標頭決定一切的起點

Cloudflare 預設會依來源站的快取指令判斷。當回應含有 `Cache-Control: private`、`no-store`、`no-cache` 或 `max-age=0`，帶有 `Set-Cookie`，或請求方法不是 GET 時，預設不會快取；`Cache-Control: public` 且 `max-age` 大於 0，或 `Expires` 指向未來時間時，則可快取。若規則沒有覆寫，`max-age` 與 `Expires` 同時存在時以 `max-age` 為準。[Cloudflare 的預設快取行為](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)可用來核對完整條件。

若來源站沒有提供這些指示，Cloudflare 對特定狀態碼套用預設 Edge Cache TTL：

| HTTP 狀態碼 | 預設 Edge Cache TTL |
| --- | --- |
| 200、206、301 | 120 分鐘 |
| 302、303 | 20 分鐘 |
| 404、410 | 3 分鐘 |

其餘狀態碼預設不快取。[官方 TTL 表](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/#edge-ttl)會隨產品行為調整，設定前應再核對。

許多 WordPress 網站加速效果不如預期，可能是外掛或主機環境送出 `Set-Cookie`，使回應不符合共用快取條件。調整規則前，先在瀏覽器開發者工具的 Network 分頁檢查實際 Response Headers，通常比反覆嘗試設定更有效率。

### 用 Cache Rules 覆寫預設行為

Cloudflare 現行可用 [Cache Rules](https://developers.cloudflare.com/cache/how-to/cache-rules/)依網址、副檔名、Cookie 等條件調整資源是否符合快取資格、Edge TTL 與 Browser TTL。常見的規則配置邏輯是：

- 對 `/wp-admin/`、`/my-account/`、`/cart/`、`/checkout/` 明確設為 Bypass cache。
- 對帶有登入 Cookie，例如 `wordpress_logged_in_*` 的請求設為 Bypass cache。
- 對 `/wp-content/uploads/*` 等靜態目錄設定較長的 Edge TTL。
- 其餘匿名訪客的 HTML，視頁面內容、Cookie 與更新流程決定是否啟用短 TTL 快取。

**Edge TTL 與 Browser TTL 要分開看**：前者控制內容在 Cloudflare 邊緣保留多久，可用清除快取讓節點重新取回內容；後者影響訪客瀏覽器的本機快取，已下載的資源通常會在 TTL 到期前沿用。因此 HTML 的 Browser TTL 不宜設得過長。

### HTTPS 設定不對，快取設得再細也沒用

SSL/TLS 加密模式決定 Cloudflare 與來源站如何連線。目前可選 Off、Flexible、Full、Full (strict) 與 Strict (SSL-Only Origin Pull)；Cloudflare 建議在可行時使用 Full 或 Full (strict)，其中 Full (strict) 會驗證來源站憑證。[SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)說明各模式的條件與差異。

Flexible 模式表示訪客到 Cloudflare 可使用 HTTPS，但 Cloudflare 到來源站使用 HTTP。當來源站自動把 HTTP 導向 HTTPS 時，便可能產生重新導向迴圈。若來源站已安裝有效憑證，使用 Full (strict) 較合適；也可使用 Cloudflare Origin CA 憑證。請依 [Cloudflare 的重新導向迴圈排查文件](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)核對來源站既有導向規則與加密模式。

### 用實際流量與內容更新頻率決定快取策略

不需要一開始就追求完美設定。將網址依更新頻率與個人化程度分類，通常能先形成可操作的快取策略：

| 內容類型 | 代表頁面 | 更新頻率 | 建議做法 |
| --- | --- | --- | --- |
| 高頻更新頁 | 首頁、分類頁、最新消息列表 | 每天到每小時 | 短 Edge TTL，例如數分鐘到 1 小時；發布後清除對應網址 |
| 穩定內容頁 | 部落格文章、服務介紹、關於我們 | 數週到數月 | 較長 Edge TTL，更新時單一網址清除 |
| 靜態資產 | 圖片、CSS、JS、字型 | 幾乎不變或改名更新 | 長 Edge TTL，例如一個月以上，檔名帶版本號 |
| 個人化／交易頁 | 登入、購物車、結帳、會員中心、後台 | 每次請求都不同 | Bypass cache，不設共用快取 |
| API 回應 | 即時庫存、搜尋建議 | 秒級 | 預設不快取；確認資料安全與一致性後，再評估極短 TTL |

分類後還要驗證，不能只看設定畫面是否儲存成功。

**怎麼確認快取真的命中**

開啟瀏覽器開發者工具的 Network 分頁，點選任一請求，在 Response Headers 查看 `cf-cache-status`。這個欄位顯示 Cloudflare 對該請求的快取判斷：

| 值 | 意義 | 你該怎麼解讀 |
| --- | --- | --- |
| `HIT` | 在 Cloudflare 快取中找到並直接回應 | 資源由快取提供 |
| `MISS` | 回應可快取，但當下不在快取中，已由來源站回應 | 初次請求可能正常；後續是否變成 HIT 仍取決於快取鍵、節點與規則 |
| `EXPIRED` | 找到已過期的快取，已改由來源站回應 | 檢查 TTL 與更新頻率是否合適 |
| `REVALIDATED` | 來源站以條件式請求確認內容未變 | 快取已完成同步驗證 |
| `DYNAMIC` | 請求在快取查詢前就被判定為不符合快取資格 | 若想快取該頁，檢查檔案類型與規則 |
| `BYPASS` | 請求原本符合快取資格，但來源回應或設定使其不能快取 | 檢查 `Cache-Control`、`Set-Cookie` 等回應標頭 |
| `STALE` | 快取已過期且 Cloudflare 無法聯繫來源站，回應舊版本 | 來源站可能有異常，應檢查可用性 |
| `UPDATING` | 已過期快取在背景重新驗證時，先回應舊版本 | 常見於 `stale-while-revalidate` 的非同步更新 |

[Cloudflare cache responses](https://developers.cloudflare.com/cache/concepts/cache-responses/)對每一個值有完整定義。測試時可用無痕視窗減少登入 Cookie 與本機快取的干擾，並對同一 URL 連續發出多次請求；不同節點與快取鍵仍可能讓結果不同。也可用指令列快速確認：`curl -sI https://你的網址 | grep -i cf-cache-status`。

上線後可追蹤 Google Search Console 的網頁體驗與 Core Web Vitals 報告，並與實際使用者資料交叉判讀。Google 將 LCP、INP 與 CLS 用於衡量載入、互動與視覺穩定性；設定畫面的變化不等於真實使用者體驗已改善。[Google Search Central 的 Core Web Vitals 說明](https://developers.google.com/search/docs/appearance/core-web-vitals)可作為檢查基準。

## 哪些情況不該只靠 CDN 處理

CDN 能降低部分傳遞層負擔，但不會修正來源站與前端本身的問題。以下三類訊號出現時，應把診斷重點放回網站架構。

**訊號一：`cf-cache-status` 顯示 HIT，但頁面還是慢**

快取命中代表該資源由 Cloudflare 快取回應，頁面仍慢時通常要回頭檢查前端：圖片是否壓縮並提供正確尺寸、是否一次載入過多第三方追蹤腳本、字型是否阻塞渲染，以及 CSS 或 JavaScript 是否過大。可用 PageSpeed Insights 或 Chrome DevTools 的 Performance 面板錄製載入過程，找出主要耗時點。

**訊號二：MISS 的請求 TTFB 特別長**

TTFB 包含來源站產生回應的等待時間。若未命中快取的請求 TTFB 長期偏高，例如超過 1.5 秒，就應檢查主機端與應用程式。常見原因包括：

- 資料庫慢查詢，例如缺少索引或關聯查詢過多。
- 外掛過多或相互影響。
- PHP 版本過舊。
- 主機 CPU 長期滿載。
- 記憶體不足導致頻繁 swap。

此時應查看主機慢查詢日誌，或用 APM、Query Monitor 等工具檢查單頁查詢與執行時間。延長 Edge TTL 只能減少部分回源，無法排除來源站效能問題。

**訊號三：行為異常而非速度異常**

登入後被登出、表單送出失敗、後台編輯無法儲存、A/B 測試結果錯亂，或看到其他人的購物車內容，都可能與快取規則誤套用有關。先確認哪些路徑遭到誤快取，將其加入 Bypass 規則，再檢查來源站是否正確提供 `Cache-Control: private` 與 Cookie。

**判讀順序整理**

遇到網站異常時，可依序進行：

1. 確認症狀屬於速度慢或行為錯誤，兩者的處理路徑不同。
2. 查看 `cf-cache-status`，先區分問題發生在邊緣快取還是來源站。
3. 若為 HIT 仍慢，檢查前端資源與第三方腳本。
4. 若為 MISS 且 TTFB 高，檢查主機資源、程式邏輯與資料庫查詢。
5. 若為行為異常，檢查 Cache Rules 與來源站的 Cookie／Cache-Control 設定。
6. 排除以上項目後仍無改善，再評估主機規格與系統架構是否需要調整。

CDN 位於整體效能架構的外層。來源站回應穩定、程式與資料庫健康時，快取與就近傳遞才能提供較可預期的效益。

## 常見問題

### Cloudflare CDN 可以取代網站主機嗎

不能。網站主機是來源站，負責儲存原始檔案、執行程式碼、連接資料庫與處理會員、訂單等寫入行為；CDN 在邊緣節點保存可快取內容的副本，並在副本有效期間代為回應。副本過期後仍需回到來源站取得或驗證內容。來源站離線時，多數請求最終會失敗；Cloudflare 僅可能在特定情況下回應標記為 `STALE` 的舊版本，不能作為長期可用性的替代方案。

若希望減少傳統主機的管理工作，可評估 Cloudflare Pages、Workers 或 R2 等託管與運算產品；這些產品把來源站功能部署到 Cloudflare 的服務上，與本文討論的 CDN 快取層屬於不同類別。

### 小型網站需要使用 Cloudflare CDN 嗎

可從以下條件評估：

- **受眾地區**：訪客集中在單一國家、主機也在同一地區時，加速幅度可能較有限；跨區或海外訪客通常更容易受益。
- **內容型態**：圖片、影音與下載檔案比重高的網站，更有機會降低回源傳輸量；純文字小型形象網站的體感差異可能較小。
- **流量規模與波動**：日常流量低但偶爾被分享而爆量的網站，可將 CDN 當作靜態內容的緩衝；長期穩定低流量則可依效能測試決定優先順序。
- **維運能力**：CDN 多了一層快取與規則需要管理。若團隊尚不熟悉 `cf-cache-status` 或內容發布後的清除流程，宜先以預設快取開始。

即使快取效益有限，Cloudflare 的免費 Universal SSL、DNS 管理與基礎 DDoS 防護對不少小型網站仍有實用價值。可先開啟代理與預設快取、不立即新增自訂規則，觀察實際命中率與使用者資料後，再決定是否對 HTML 建立專門的 Cache Rules。

### 開啟 CDN 後網站內容沒有更新怎麼辦

先保留目前設定並縮小問題範圍，再依序處理：

1. **用無痕視窗開啟該網址**，排除瀏覽器本機快取。若無痕視窗正常，問題較可能在 Browser TTL 或本機快取。
2. **檢查 `cf-cache-status`**。顯示 `HIT` 代表邊緣仍持有可回應的副本；顯示 `MISS`、`DYNAMIC` 或 `BYPASS` 但仍是舊內容時，則一併檢查來源站頁面快取外掛、Redis／Memcached 或 OPcache。
3. **執行單一網址清除（Purge by URL）**。Cloudflare 建議優先使用單一檔案／URL 清除，並支援 URL、cache-tag、主機名稱、前綴與 Purge Everything 等方式。[Purge cache 文件](https://developers.cloudflare.com/cache/how-to/purge-cache/)可核對方案支援項目與速率限制。
4. **檢視 Cache Rules 的 Edge TTL**。若頁面更新頻繁卻設為長 TTL，可縮短 TTL，或在發布流程中觸發對應 URL 的清除。
5. **整站大量變更時才使用 Development Mode 進行排查**。它會暫時略過 Cloudflare 邊緣快取，最長三小時後自動關閉，而且不會清除既有快取。[Development Mode 文件](https://developers.cloudflare.com/cache/reference/development-mode/)可確認目前行為。

Purge Everything 會讓所有快取重新暖機，短時間內可能增加來源站回源壓力，也會讓問題診斷少掉既有快取狀態。內容更新後清除對應網址、靜態資產採用檔名版本控制，重大改版先在測試環境驗證規則，通常能減少內容不同步問題。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare Global Network](https://www.cloudflare.com/network/)：核對全球資料中心城市數量。
- [Cloudflare IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)：核對 Anycast、代理 DNS 與來源站 IP 保護方式。
- [Default Cache Behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/)：核對預設可快取資源、回應標頭條件與 Edge TTL。
- [Cache Rules](https://developers.cloudflare.com/cache/how-to/cache-rules/)：核對快取資格與 TTL 規則配置。
- [Cloudflare cache responses](https://developers.cloudflare.com/cache/concepts/cache-responses/)：核對 `cf-cache-status` 各值。
- [SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：核對 Cloudflare 與來源站間的加密模式。
- [Protect your origin server](https://developers.cloudflare.com/fundamentals/security/protect-your-origin-server/)：核對來源站防火牆與 IP allowlist 建議。
- [Purge cache](https://developers.cloudflare.com/cache/how-to/purge-cache/)：核對快取清除方式。
- [Development Mode](https://developers.cloudflare.com/cache/reference/development-mode/)：核對三小時暫時略過邊緣快取的行為。
- [Google Search Central：Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals)：核對 LCP、INP、CLS 的衡量方式。
