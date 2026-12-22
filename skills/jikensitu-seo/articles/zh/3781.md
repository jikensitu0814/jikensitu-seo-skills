# URL Slug 網址優化怎麼做？5步驟打造 SEO 友善網址完整解析

[己見室原文](https://jikensitu.com/seo-knowledge/url-slug-optimization/) · 2026-12-18 UTC · [主題參考](../../references/technical.md)

網址看起來只是瀏覽器上一段字串，實際上會影響 Google 判讀頁面主題、使用者點擊意願，甚至後續改版時的維護難度。實務上常見的狀況是：文章內容做得不錯，卻因為 slug 塞滿亂碼或日期，讓搜尋結果的點擊率被同競品拉開。這篇會從 URL Slug 的定義開始，帶你走過操作前的檢查清單、5 個實作步驟，以及改完之後如何驗收與排錯，讓網址成為 SEO 的助力而不是包袱。

## URL Slug 是什麼？先搞懂它在網址裡的位置

URL Slug 是網址中用來識別「特定頁面」的那一段文字，通常位在網域與目錄之後、參數之前。以 `https://example.com/blog/url-slug-optimization` 為例，`example.com` 是網域，`blog` 是目錄層級，最後的 `url-slug-optimization` 就是這篇文章的 slug。

用書店的比喻會更直覺：網域像整間書店的招牌，目錄層級像「商業書區 → SEO 專櫃」的分類動線，slug 則是那本書的書名。書名夠清楚，客人拿在手上一秒就知道講什麼；書名寫成一串亂碼或流水號，就只能靠翻內文猜測。

Google 的[網址結構最佳實務](https://developers.google.com/search/docs/crawling-indexing/url-structure)提醒，網址需要能被有效抓取，並避免用 fragment 改變頁面內容。這代表 slug 雖然不是決定排名的最大因子，但會影響 SERP 中網址預覽的可讀性、社群分享時的信任感，以及內部連結管理是否直觀。理解位置後，後續的優化才不會只把 slug 當成「隨便填一段英文」。

## 做 URL Slug 優化前，先檢查這 4 件事

動手前先分清楚手上的頁面屬於哪一種情況：還沒上線的新頁，重點在把網址命名清楚。已經公開、累積曝光或外部連結的舊頁，改網址等於搬家，要先評估轉址與成效比對，再決定是否更動。下表依這兩種情況整理四個檢查項，先看「適用情況」欄找到自己的頁面類型，再依「怎麼確認」逐項核對。

| 檢查項目 | 適用情況 | 為什麼重要 | 怎麼確認 |
| --- | --- | --- | --- |
| 網址是否讓人一眼看懂 | 新頁命名、舊頁重整後的新網址 | slug 是頁面主題的濃縮，主題與主關鍵字沒先選定，就容易塞太多詞、選錯詞或出現流水號 | 用一句話講出這頁解決什麼問題，從 GSC 或關鍵字工具選出主關鍵字與 1–2 個輔助詞，再確認網址用讀者熟悉的語言、以半形連字號分隔字詞 |
| 頁面能否從站內正常導覽找到 | 新頁與舊頁 | 讀者與爬蟲都靠選單、分類頁和內部連結找到頁面，網址目錄層數本身沒有固定上限 | 從首頁或所屬分類頁沿著選單、麵包屑或相關文章連結點進去，確認不需要靠站內搜尋或手動輸入網址才能抵達 |
| 是否有可有可無的參數或重複版本 | 新頁與舊頁 | 同一頁若能用帶追蹤碼、排序參數或其他變體網址開啟，可能出現多個能存取同一內容的網址 | 列出這頁實際會被連到的網址版本，讓站內導覽與 canonical 指向主要網址，並保留活動追蹤所需的 UTM。接著在 GSC「網頁索引」報表檢查是否出現重複網頁相關狀態 |
| 是否要更動已公開的舊網址 | 舊頁遷移 | 伺服器端永久轉址能讓既有訪客和外部連結抵達新址，也提供 Google 選擇 canonical 的訊號 | 只為了讓網址變短，通常先保留原網址。確定要重整時，先列出舊→新網址對照表，用 GSC 成效與連結報表核對曝光、點擊和外部連入連結，並用 GA4 核對舊網址的進站流量，並確認網站主機或 CMS 能設定 301/308 轉址 |
| 網址命名方式參考 Google 的[網址結構最佳做法](https://developers.google.com/search/docs/crawling-indexing/url-structure)，轉址作法參考 Google 的[重新導向與 Google 搜尋](https://developers.google.com/search/docs/crawling-indexing/301-redirects)。 |  |  |  |
| 新頁完成前三項確認後，就可以照下方 5 個步驟命名 slug。舊頁決定保留原網址時，前三項仍可用來補強站內連結與清理重複版本。決定重整時，先把對照表與 GSC 成效資料匯出作為基準，新網址同樣依 5 個步驟命名，上線時再逐筆設定轉址。品牌型或電商網站要一併確認分類架構，讓同一目錄下的 slug 維持一致的命名邏輯。 |  |  |  |

## URL Slug 網址優化怎麼做？5 個 Step 跟著設定

Slug 優化不只是把文章標題翻成英文丟進網址，而是要讓 Google 爬蟲、AI 搜尋引擎與真人使用者，都能在 3 秒內看懂這頁在講什麼。以下 5 個步驟會從關鍵字挑選、精簡處理、格式規範，一路走到重複性檢查，適合套用在部落格文章、產品頁、服務頁與分類頁。

操作順序建議是：先決定核心關鍵字 → 精簡字詞 → 調整格式 → 處理特殊字元 → 全站盤點重複性。每一步做完都要回頭看一次網址，確認在瀏覽器分頁、社群預覽與 SERP 中都是可讀的。

### Step 1 放入核心關鍵字，讓網址一眼看出主題

從頁面主題挑出「1 個」最能代表內容的核心關鍵字放進 slug。像這篇談 URL Slug 優化，slug 可以整理成 `url-slug-optimization`，主題明確、關鍵字完整。

不要為了 SEO 硬塞多組近義詞，例如 `url-slug-seo-optimization-guide-tips`，看似關鍵字很多，實際上會被視為過度堆疊，也讓網址變長難記。

### Step 2 刪掉多餘字詞，讓 Slug 簡短但不失語意

冠詞（the、a）、連接詞（and、of）、無意義的形容詞（best、amazing）與過長的標題片段，都可以拿掉。

以下是常見的修改示範：

- 修改前：`how-to-do-the-best-url-slug-optimization-for-seo-in-2026`
- 修改後：`url-slug-optimization`

保留主題語意即可。實務上可優先控制在 3–5 個核心單字，重點不是追求固定字元數，而是讓使用者、編輯與工程團隊都能快速判斷頁面主題。

### Step 3 使用連字號與小寫，避免搜尋引擎誤讀

多個英文單字之間用「半形連字號 -」分隔，例如 `url-slug-optimization`。Google 在 URL 結構文件中也建議使用容易理解、可抓取的 URL 格式，避免讓參數、片段或非標準寫法增加理解成本。

字母統一使用小寫，避免出現 `URL-Slug-Optimization` 這種混用形式。伺服器對大小寫的辨識規則不一定相同，混用容易造成同一頁被視為兩個網址，或後續維護時因大小寫錯誤而 404。

### Step 4 避開特殊字元、日期與看不懂的參數

問號、驚嘆號、`%20`、`&id=123`、`?utm=xxx` 這類字元或參數放在 slug 裡，會讓網址看起來像系統自動產生、缺乏語意。年份日期（如 `-2025`）則會讓內容更新時顯得過期，還可能被迫改網址、做轉址。

動態網址並非不能用，電商的商品篩選頁或搜尋結果頁本來就會帶參數。但對於主要要做 SEO 的落地頁、文章頁與服務頁，靜態、乾淨的路徑仍然是首選。

### Step 5 全站避免重複 Slug，分類與層級也要一起看

同一個網站內，不要出現高度相似的 slug，例如 `/blog/seo-tips` 與 `/blog/seo-tip`。這種情況容易造成內容混淆、內部連結指錯頁面，甚至導致關鍵字蠶食，讓權重分散。

部落格、產品分類、服務頁三者的 slug 命名邏輯要能區分，例如統一以 `/blog/`、`/product/`、`/service/` 做為目錄前綴，讓網址結構在使用者與爬蟲眼中都清楚。

## 改完 URL Slug 後怎麼確認？常見錯誤與 FAQ

需要更改既有網址的情況，通常是頁面遷移或網站結構整併，例如把散落在 `/news/` 的教學文移進 `/blog/` 目錄，或把兩篇主題重疊的文章合併成一頁。如果只是更新文章標題，可以沿用原本的網址，讓原有書籤及外部連結繼續可用。確定要改網址後，先整理每個舊網址對應的新網址，再依序驗收。以下用一組虛構網址示範，舊網址是 `https://example.com/news/seo-url-tips/`，新網址是 `https://example.com/blog/url-slug-optimization/`：

1. 開啟新網址，確認頁面回應 HTTP 200(伺服器正常回傳頁面的狀態碼)，內容與樣式也都正確。
2. 用瀏覽器開發者工具的「網路」(Network)分頁或轉址檢查工具輸入舊網址，確認舊網址只跳轉一次，以 HTTP 301 或 308(兩者都是永久轉址)直接抵達新網址。如果舊網址先轉到中繼網址再轉到新網址，請把轉址規則改成舊網址直接指向最終網址。
3. 打開新頁原始碼，確認 `<link rel="canonical">` 填的是 `https://example.com/blog/url-slug-optimization/`。
4. 更新 sitemap.xml，加入新網址並移除舊網址。
5. 用站內搜尋或爬蟲工具找出仍連到 `/news/seo-url-tips/` 的頁面，將選單、內文與麵包屑連結都改成新網址。
6. 到 Google Search Console(GSC，Google 提供的免費搜尋成效與收錄檢查工具)的「網址檢查」輸入新網址，檢查目前收錄狀態，需要時先「測試實際網址」。確認頁面可存取後，可以送出「要求建立索引」。

Google 的網站遷移文件也建議先準備舊網址到新網址的對照表，同步更新內部連結、canonical 與 sitemap，完成後持續監測（[Google 搜尋中心：變更網址的網站遷移](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)）。
常見錯誤包含：沒有設定永久轉址、canonical 留著舊網址、內部連結沒有一起更換，以及社群分享或廣告投放連結沒有同步更新。新舊網址替換期間，可以定期到 GSC 的「網址檢查」確認新網址的收錄與 canonical，再到「成效」報表比對兩個網址的曝光，看曝光是否從舊網址逐步移到新網址。如果新網址一直沒有收錄，回到「網址檢查」查看 Google 抓到的轉址狀態與所選的 canonical，並依結果修正轉址規則或 canonical 設定。

### 修改舊 URL Slug 一定要做 301 轉址嗎？

舊網址已經被 Google 收錄、有自然流量或外部連結時，修改網址就要設定伺服器端的永久轉址，使用 301 或 308 都可以。Google 會把永久轉址視為新網址應成為 canonical 的訊號，使用者從舊書籤或外部連結點進來，也會直接抵達新頁，不會看到 404 錯誤頁（[Google 搜尋中心：重新導向與 Google 搜尋](https://developers.google.com/search/docs/crawling-indexing/301-redirects)）。
尚未公開、也沒有對外分享過的新文章，可以在上線前直接調整 slug。已發布的文章如果只是更新標題，保留原網址就不需要設定轉址。

### 中文 Slug 和英文 Slug 哪個比較適合？

中文 slug 在瀏覽器網址列顯示時是中文，讀者容易看懂主題；但被複製、分享或貼到 IG、LINE 時，會被編碼成 `%E4%B8%AD%E6%96%87` 這種字串，觀感較差，也不利品牌一致性。

英文 slug 的可讀性、跨系統相容性與維護成本較低，適合有國際使用者、跨語系經營或希望網址一致的品牌。若網站主要服務中文使用者、且沒有多語系規劃，中文 slug 也可以，重點是全站保持同一種規則。

### 為什麼不要把年份或日期放進 Slug？

`/blog/seo-trends-2024` 這類 slug 在跨年後就會顯得過期，即使內文已更新為 2026 版本，使用者在 SERP 看到網址仍會覺得資訊老舊，直接影響點擊率。日後想改網址，還必須額外做 301，增加維護成本。

若是新聞、活動、法規時效性內容，日期本身就是資訊的一部分（例如 `/news/2026-tax-reform`），則可以視情況保留，反而更有辨識度。

網址是網站中最容易被忽略、卻牽動 SEO 與品牌信任的細節。改動之前先盤點現況、選定關鍵字，改動之後記得驗收轉址與索引；若你的網站正面臨改版、搬家或大規模內容重整，己見室 JiKenSitu 可以協助從網址結構、技術 SEO 到 AI 搜尋可引用性做一次完整診斷，讓每一頁都被搜尋引擎與使用者穩定看見。

## 引用連結、參考連結

- [Google Search Central：URL structure best practices](https://developers.google.com/search/docs/crawling-indexing/url-structure)：用於驗證 URL 可抓取結構、fragment 與參數格式建議。
- [Google Search Central：Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)：用於驗證永久轉址與 canonical 訊號。
- [Google Search Central：How to specify a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)：用於驗證 canonical 設定與重複網址管理。
- [Google Search Central：Ask Google to recrawl your URLs](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)：用於驗證重新抓取時間與網址檢查工具說法。
