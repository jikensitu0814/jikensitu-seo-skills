# GA4 跨網域追蹤怎麼設定？5步驟避免來源與轉換失真

[己見室原文](https://jikensitu.com/seo-knowledge/ga4-cross-domain-tracking/) · 2026-12-07 UTC · [主題參考](../../references/tracking.md)

官網把使用者導到獨立結帳頁、會員中心或活動網站後，很多人打開 GA4 才發現：來源突然多出一大票 referral、原本從 Google 進站的工作階段被切成兩段、轉換也被拆到不同來源。這通常不是報表壞了，而是不同根網域之間沒有串起同一位訪客的識別資訊；GA4 因而在目的網域建立新的識別與工作階段。

這篇會帶你一步步判斷網站到底需不需要設定 GA4 跨網域追蹤（Cross-domain measurement），從前置檢查、後台操作到驗證與排錯都拆給你看，讓你知道設定是否真的跑通。

## 什麼情況要設定跨網域追蹤？

GA4 跨網域追蹤會讓同一位使用者在多個網域之間跳轉時，盡可能維持同一位使用者與同一段工作階段的識別。Google Analytics 會把用於連結的 `_gl` 參數加到連結或表單的目的網址，將既有的識別資訊帶到另一個網域；設定正確時，跨越不同根網域的旅程不會被拆成兩位使用者與兩段工作階段。[Google 的跨網域測量說明](https://support.google.com/analytics/answer/10071811)也指出，這項設定適用於官網與獨立購物車等跨網域旅程。

實務上會遇到的場景通常有幾種：

- 官網 `brand.com` 導到不同根網域的結帳網站，例如 `checkout-partner.com`
- 品牌官網跳到活動頁 `event-brand.com` 或落地頁 `campaign.com`
- 主站與會員中心、預約系統、線上課程平台分屬不同根網域

不過，不是所有「網址不一樣」都必須設定跨網域追蹤，可以先用下表判斷：

| 網址類型 | 範例 | 是否需要跨網域設定 |
| --- | --- | --- |
| 不同根網域 | `brand.com` → `checkout.com` | 通常需要 |
| 不同 TLD | `brand.com` → `brand.com.tw` | 通常需要 |
| 子網域 | `brand.com` → `shop.brand.com` | 多數情況可共用 Cookie；若出現 self-referral 或 Cookie domain 不同，再檢查設定 |
| 同網域不同路徑 | `brand.com/a` → `brand.com/b` | 不需要 |

子網域能否直接延續識別，取決於實際 Cookie domain 與標籤部署。Google 特別提醒，子網域若使用不同 Cookie domain 而出現 self-referral，應檢查各頁是否都有 Analytics 標籤、Cookie domain 設定，以及跨網域測量設定；因此不要只憑「同一品牌」或網址有 `www` 就判定不需要處理。[官方的 Cookie 與子網域排錯說明](https://support.google.com/analytics/answer/10071811)可作為檢查依據。

若不確定屬於哪一種，先在瀏覽器打開網站、觀察跳轉時根網域是否改變，再回頭判斷是否要動到 GA4 設定。

## 設定前要檢查哪4件事？

跨網域追蹤最常見的失敗，不是設定畫面填錯，而是網站本身環境沒對齊。在打開 GA4 管理頁之前，建議先照下面的檢查清單確認一次：

- **所有要串接的網域都使用同一個網頁資料串流的 Google tag**：每個頁面的 tag 必須使用同一個 `G-` ID、來自同一個 web data stream，這是 GA4 後台設定跨網域測量的前提。[官方設定步驟](https://support.google.com/analytics/answer/10071811)對此有明確要求。
- **確認 Google tag 的實際部署方式**：不論是直接放置 Google tag 或透過 GTM，GA4 的一般跨網域設定優先在 GA4 管理介面完成；若另外在 GTM 的 Google tag 設定 `linker` 參數，該設定會覆寫 GA4 管理介面的網域設定，需一併檢查。[Google tag 的開發文件](https://developers.google.com/tag-platform/devguides/cross-domain)有說明這個覆寫關係。
- **檢查跳轉路徑中是否有重新導向（Redirect）**：如果 A 網域帶著 `_gl` 參數跳到 B，但中間經過 301、302 或伺服器重寫，參數可能被移除，導致 B 網域收不到連結資訊。Google 建議讓重新導向保留 `_gl`。
- **檢查是否有腳本改寫連結或攔截點擊事件**：跨網域連結靠使用者點擊時的事件處理來附加 `_gl`；JavaScript 導頁或在點擊流程中呼叫 `Event.stopPropagation()` 的其他腳本，都可能讓這個流程失效。[官方疑難排解](https://support.google.com/analytics/answer/10071811)列出這些情境。

先確認這幾項，正式進到 GA4 後台設定時，才不會出現「畫面已儲存、實際卻沒串起來」的狀況。

(加入圖片：一張俯拍風格的示意圖，桌面上放著筆記本、放大鏡與寫著「GA4 Checklist」的清單卡片，背景色調偏乾淨的米白與淺灰，卡片上以簡潔字樣列出四個檢查項目，畫面右上角小標「Before Setup」，整體風格專業且帶點編輯排版感)

## GA4 跨網域追蹤怎麼設定？

這段以 GA4 後台介面為主。Google 建議 GA4 使用者優先透過管理介面設定；若你有以程式或 GTM 覆寫 Google tag 的 `linker` 設定，則應由工程確認其網域清單與 GA4 後台設定一致。[Google tag 文件](https://developers.google.com/tag-platform/devguides/cross-domain)另有手動設定的適用情境。

下面 5 個 Step 會依序帶你從 GA4 管理入口、資料串流、Google tag 設定、輸入網域到儲存後測試。每一步都確認目前選到正確的資源與資料串流，就能把跨網域追蹤穩穩接起來。

### Step 1 如何選對資料串流？

登入 GA4 後，點左下角齒輪圖示「管理」，在「資料收集與修改」下點選「資料串流」，再選擇要設定的 Web 資料串流。這項設定需要資源的 Editor 或更高權限；公司同時有正式站、測試站或子品牌站時，也要先確認上方資源名稱，避免改到錯的資源。[GA4 官方操作路徑](https://support.google.com/analytics/answer/10071811)以資料串流為設定入口。

延伸閱讀｜[確認 GA4 評估 ID](https://jikensitu.com/digital-marketing/ga-id/)

### Step 2 在哪裡設定跨網域？

進入 Web 資料串流詳細頁後，在底部點選「設定代碼設定（Configure tag settings）」，接著於設定區選擇「設定網域（Configure your domains）」。GA4 介面文字會隨版本調整，但應以資料串流內的 Google tag 設定區為準；找不到時可用頁面搜尋功能尋找「網域」或 `Configure your domains`。

### Step 3 網域條件怎麼填？

點選「新增條件」，為每個需要串接的網域建立規則。選擇適當的比對方式後，在 Domain 欄位輸入網域識別字串，例如 `example.com`；設定條件以 OR 邏輯評估，因此每個要納入跨網域測量的網域都要加入。Google Analytics 4 每個資源最多可建立 100 個條件。[官方說明](https://support.google.com/analytics/answer/10071811)也建議優先接受 GA4 偵測到的同一 Google tag 網域推薦，再補上手動條件。

只填入自家或確定需合併同一段使用者旅程的網域。社群平台、一般外部網站或沒有共同追蹤目的的金流頁面，不適合為了消除 referral 一律加入；先確認你是否在目的網域擁有同一資料串流的 Google tag 與可控的跳轉流程。

### Step 4 怎麼避免標籤衝突？

先確認每個網域上的 Google tag 都使用相同的 `G-` ID，並避免同一頁重複載入同一組 GA4 標籤，以免事件重複送出。若用 GTM，請檢查容器中的 Google tag 是否依預期在目標頁載入；若有設定 `linker` 參數，必須把全部網域放入 `domains` 陣列，因為這個自訂設定會覆寫 GA4 後台的網域清單。[Google tag 的 linker 設定說明](https://developers.google.com/tag-platform/devguides/cross-domain)提供了對應範例。

Conversion Linker 是 Google Ads 與 Floodlight 跨網域轉換量測的 GTM 標籤；它不是 GA4 一般跨網域設定的必要條件。若同時要追蹤 Google Ads 或 Floodlight 轉換，才依 [GTM 的 Conversion Linker 指引](https://developers.google.com/tag-platform/devguides/cross-domain)設定 Auto Link Domains 與觸發條件。

### Step 5 如何確認 `_gl` 有保留？

儲存完成後，實際打開 A 網域，點擊會連到 B 網域的連結或送出跨網域表單。目的頁應能正常載入，網址列也應出現類似 `?_gl=1xxxxxx` 的 linker 參數；這是 Google 官方列出的跨網域測量驗證方式。[驗證流程](https://support.google.com/analytics/answer/10071811)也要求一併確認含有 linker 參數的頁面不會造成下載或載入失敗。

`_gl` 會在使用者點擊連結或送出表單時加入，並把可延續使用者與工作階段識別的資訊帶到目的網域。只看到「設定已儲存」不代表流程已跑通；必須用真實的跨站跳轉測一次。若是以 `#` 而非 `?` 管理網址的應用程式，才需要依 [linker 的 `url_position`](https://developers.google.com/tag-platform/devguides/cross-domain) 特別設定 fragment。

## 怎麼驗證跨網域追蹤成功？

設定完別急著回報完成，建議照下面順序驗證，可以在報表出錯之前先攔下問題：

1. **檢查跳轉後 URL 是否保留 `_gl`**：從 A 網域點到 B 網域後，確認目的頁正常載入，網址列能看到 `_gl`。若參數在跳轉後消失，先用瀏覽器開發者工具檢查重新導向與 Network request；Google 的排錯文件指出，目的頁重新導向或不接受任意 query parameter 時，可能移除 `_gl`，應由工程調整為保留該參數。
2. **用 DebugView 確認事件是否從測試裝置送達**：開啟 GA4 DebugView，確認測試裝置在跨網域跳轉後仍持續送出預期事件。DebugView 適合驗證事件與參數是否收到，但它為了即時性只做有限度的歸因分析；來源歸因應再以 Acquisition 報表確認。[DebugView 官方說明](https://support.google.com/analytics/answer/7201382)有這項限制。
3. **回到流量開發報表檢查來源與工作階段**：GA4 的部分報表與探索資料處理可能需要 24 至 48 小時，因此在資料完成處理後，查看 Traffic acquisition 的來源／媒介、工作階段與 key event。若原本大量出現的自我 referral 已下降，且跨站轉換的來源能延續原始進站來源，通常代表歸因已改善；正式歸因判讀仍以 Acquisition 報表為準。[GA4 的資料確認說明](https://support.google.com/analytics/answer/9333790)也建議以 Realtime、DebugView 先確認收數，再等待報表處理。

常見錯誤包含：網域條件填漏、網域條件與實際連結 hostname 不一致、兩個網域裝在不同資料串流、重新導向移除 `_gl`，或 JavaScript 導頁與其他腳本攔截點擊流程。排錯時先從「目的網址有沒有保留 `_gl`」開始追，通常比直接翻報表更快。

(加入圖片：一張電腦螢幕特寫，畫面同時顯示瀏覽器網址列出現藍色高亮的 _gl 參數、旁邊分割視窗開著 GA4 DebugView 事件列表，色調為深色開發者模式配上藍紫色點綴，右下角有一個綠色勾勾圖示暗示驗證成功，整體像是技術教學截圖風格)

## 常見問題

### 跨網域追蹤會影響 SEO 嗎？

跨網域追蹤本身是 GA4 與 Google tag 的量測設定，主要影響分析資料與歸因結果，不會直接改動搜尋排名或 Google 對頁面的評分。若追蹤實作另外造成不必要的重新導向、參數遺失、頁面載入失敗或網址正規化問題，才需要由工程與 SEO 一起檢查跳轉流程、canonical 與使用者體驗；這些屬於網站實作問題，不是 `_gl` 參數本身的排名效果。

### 子網域一定要跨網域追蹤嗎？

不一定。`blog.example.com` 與 `example.com` 這類同一根網域下的子網域，常能共用適當設定的第一方 Cookie；但 Google 也明確指出，子網域使用不同 Cookie domain 時可能出現 self-referral，這時應先檢查各頁標籤、Cookie domain，再決定是否納入跨網域測量或調整排除設定。[官方說明](https://support.google.com/analytics/answer/10071811)可作為判斷依據。

### 不同資料串流能跨網域追蹤嗎？

不適合把它當成一般 GA4 跨網域追蹤的做法。GA4 的跨網域測量是在單一資料串流內設定；同一位使用者若由不同資料串流收集資料，會在各資料串流中被視為不同使用者。若多個網站確實是一段消費旅程，先評估是否應由同一個 Web 資料串流量測；若是不同品牌或市場，維持獨立分析通常更容易解讀。[GA4 官方說明](https://support.google.com/analytics/answer/11526039)也提醒不同資料串流不會以跨網域測量方式去重。

跨網域追蹤看似只是後台改幾個設定，但真正影響的是後續所有歸因、廣告成效判讀與轉換分析。如果你的網站正好卡在 referral 爆量、轉換數字對不上，或不確定是否該合併資料串流，建議回頭盤點一次網站架構、GA4 資源配置與 Google tag，再依照這篇的 Step 逐項處理。若想進一步規劃整站追蹤架構、SEO 與 AI Search 引用診斷，也歡迎讓 [己見室 JiKenSitu](https://jikensitu.com/) 一起協助。

## 引用連結、參考連結

- [Google Analytics：設定跨網域測量](https://support.google.com/analytics/answer/10071811)：驗證適用情境、同一資料串流與 tag 前提、GA4 管理介面步驟、`_gl` 驗證與重新導向／腳本排錯。
- [Google for Developers：跨網域量測](https://developers.google.com/tag-platform/devguides/cross-domain)：驗證 Google tag 的 `linker` 覆寫行為、GTM 與 Conversion Linker 的適用範圍、表單與 fragment 設定。
- [Google Analytics：在 DebugView 監控事件](https://support.google.com/analytics/answer/7201382)：驗證 DebugView 的即時事件用途與歸因判讀限制。
- [Google Analytics：確認正在收集資料](https://support.google.com/analytics/answer/9333790)：驗證 DebugView／Realtime 的測試用途與報表常見處理時間。
- [Google Analytics：關於彙總資源](https://support.google.com/analytics/answer/11526039)：驗證跨網域測量在單一資料串流內設定，以及不同資料串流的使用者去重限制。
