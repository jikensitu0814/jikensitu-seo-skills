# SEO Canonical 是什麼？從重複內容到標準網址設定，4 步驟完整解析

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-canonical-tag/) · 2026-12-07 UTC · [主題參考](../../references/technical.md)

排名突然下滑、商品頁明明寫了內容卻沒被收錄，或同一篇文章在 Google Search Console 出現好幾個網址版本，常見原因不一定是文章品質不足，而是搜尋引擎還無法穩定判斷你希望它把哪一個網址當作主版本。商品排序、UTM 參數、HTTP/HTTPS 切換、相似主題文章、行動版與電腦版網址，都可能讓同一份或高度相似的內容被拆成多個網址版本。

SEO canonical 的核心價值，就是協助搜尋引擎判斷「哪個網址才是這組相似內容的代表版本」。Google 將 canonicalization 定義為從一組重複或相似頁面中選出代表 URL 的流程，並會依內容、轉址、Sitemap、HTTPS、`rel="canonical"` 等訊號綜合判斷。設定方向一致時，可以幫助搜尋引擎集中重複頁面的訊號、減少追蹤數據分散；設定錯誤時，則可能讓 Google 選到不是你預期的網址。

接下來會從概念出發，帶你看懂 canonical 何時該用、和 301/Sitemap 怎麼選、如何實作，以及哪些設定錯誤最容易讓 Google 忽略你的指定。

## 網址看起來不同、內容卻一樣？先搞懂 SEO Canonical 解決的問題

簡單來說，canonical URL 是「標準網址」或「代表網址」，canonical tag 是把這個偏好寫進 HTML 或 HTTP header 的工具，而 `rel="canonical"` 是這段語法的核心屬性。三個名詞講的是同一件事的不同角度：當好幾個網址內容相同或非常相似時，你希望搜尋引擎優先把哪一個網址視為主版本。

可以把它想成同一本書貼了不同書籤，你翻到的內文一樣，但書籤上的標籤不同。搜尋引擎在面對 `?sort=price`、`?utm_source=fb`、有無斜線結尾、HTTP 與 HTTPS、www 與非 www 等情境時，會看到一組看起來不同、內容卻高度重疊的網址。它需要從中挑一個最適合呈現在搜尋結果中的代表版本，這個代表版本就是 canonical URL。

如果沒有明確處理，最常見的影響有三種。第一是收錄判斷不穩定，Google 可能把你不希望被看到的參數網址視為代表版本；第二是連結與內容訊號被分散，內部連結、外部連結與 Sitemap 各自指向不同網址；第三是 GSC 報告變得難判讀，曝光與點擊散落在多個 URL 版本，看不出真實流量輪廓。

Google 官方文件也提醒，網站上有一些重複內容是正常現象，不必把所有相似 URL 都視為處罰風險；真正需要處理的是「多個網址都可存取相同或非常相似內容，導致代表版本不清楚」的情境。Canonical 的目的不是掩蓋低品質內容，而是讓搜尋引擎更清楚地理解你的網址偏好。

## Canonical、301、Sitemap 怎麼選？用一張表判斷標準化做法

設定「哪一個網址才是主版本」的方法不只 canonical 一種。Google 官方列出的主要 canonicalization 訊號包含永久轉址、`rel="canonical"` link annotation 與 Sitemap inclusion；其中轉址與 canonical 都屬於較強訊號，Sitemap 則是較弱但有幫助的輔助訊號。實務上常見的問題是：明明設了 canonical，Google 還是選別的版本，多半是因為其他訊號彼此打架。

| 做法 | 是否保留可瀏覽 | 訊號強度 | 適合情境 |
| --- | --- | --- | --- |
| `rel="canonical"` | 保留，使用者仍可進入 | 強提示，非強制命令 | 商品變體、參數網址、相似內容、轉載副本 |
| 301/永久轉址 | 不保留原網址瀏覽，使用者會被導到目標頁 | 強訊號，適合合併退役頁 | 網站搬家、舊網址退役、HTTP 升 HTTPS、網址結構改版 |
| Sitemap 收錄 | 保留 | 弱訊號，輔助發現與偏好判斷 | 告訴 Google 你認為重要、希望被發現的 canonical URL 清單 |
| 內部連結一致性 | 保留 | 輔助判斷，會影響整體訊號方向 | 全站連到同一版本，避免選單、麵包屑、文章內鏈互相矛盾 |

判斷時可以先問三個問題：頁面是否仍需要讓使用者直接瀏覽？是否要永久合併？還是只想輔助 Google 判斷？舉例來說，網站搬家或舊網址退役通常適合永久轉址，因為舊 URL 不需要再被打開；商品有不同顏色或排序參數、但頁面仍需要讓使用者操作，通常適合 canonical，因為你仍希望保留那些變體頁的可瀏覽性。

要特別記得，canonical 是「偏好訊號」，不是命令。Google 會綜合內容相似度、轉址、Sitemap、HTTPS、內部連結、`hreflang` 等線索做最後判斷；當這些訊號全部指向同一個網址時，canonical 才最容易發揮效果。

## SEO Canonical 怎麼設定與檢查？4 個實作步驟照著做

接下來這段會帶你從「決定哪一頁是主版本」到「驗證 Google 是否採納你的指定」走一輪。流程適合網站管理者自行盤點，也適合 SEO 人員和工程端協作時當作溝通腳本使用。

每個步驟最容易卡住的點，都是「指定的標準網址是否可被收錄、是否與網站其他訊號一致」。常見失誤包括：canonical 指向 404、指向被 `noindex` 排除的頁面、Sitemap 列了另一個 URL、內部連結仍大量連到參數頁，或 HTTP/HTTPS、www/非 www 訊號沒有統一。建議每完成一步，就回頭比對內部連結、Sitemap、`hreflang` 與重新導向設定，確認所有訊號方向一致再進到下一步。

### 先選對標準網址，別急著貼程式碼

選 canonical URL 之前，先確認候選網址符合幾個條件：

- 內容最完整，能代表這個主題的主要版本
- 是你希望被搜尋收錄的網址，而不是測試頁、暫存頁或參數頁
- 優先使用 HTTPS，且 www 與非 www 已統一
- 不是錯誤頁、不是 `noindex` 頁、不是被 robots.txt 擋住而導致 Google 無法檢視內容的頁面
- 有穩定的內部連結、外部連結或流量基礎

商品頁、分類頁、參數頁、相似主題文章在選 canonical 前，要先理清主從關係。例如同一商品有 3 種顏色變體頁，可以選內容最完整、最能代表商品主需求的頁面當主版本；如果每個顏色頁都有獨立搜尋需求與明顯不同內容，就不一定要強行 canonical 到同一頁。

### 把 rel=”canonical” 放在正確位置，語法要乾淨

基本寫法是在 HTML 的 `<head>` 區段內加入：

“`html <link rel="canonical" href="https://example.com/page/" />` “

Google 官方建議 `rel="canonical"` 使用絕對 URL，並且只在 HTML 的 `<head>` 區段中才會被接受。WordPress 使用者通常可透過 Yoast SEO、Rank Math 等 SEO 外掛產生，不一定要手動改模板；自架網站則建議由工程在模板層統一輸出。

PDF、Word 文件等非 HTML 檔案無法放 HTML `<head>`，可以改用 HTTP response header，例如：

“`http Link: <https://example.com/white-paper/>; rel="canonical"` “

實作上要注意幾件事：不要讓同一頁透過不同 canonicalization 方法指定不同 URL，例如 HTML canonical 指 A、HTTP header 指 B、Sitemap 又列 C；不要把 URL fragment 當作 canonical；如果使用 JavaScript 補 canonical，需確認 Google 最終能清楚看到該設定，且不要讓前後端輸出的 canonical 互相覆蓋。

### 讓內部連結、Sitemap、hreflang 不要互相打架

Canonical 不是單獨存在的設定。內部連結、Sitemap、`hreflang`、HTTP/HTTPS 重新導向、行動版與 AMP 對應網址，都會一起影響 Google 對代表 URL 的判斷。

可以把它想成同一張地圖不能有兩個目的地。如果 canonical 指向 A 網址，但 Sitemap 列的是 B、內部連結又大量連到 C，Google 會認為網站本身提供的訊號不一致，最後可能挑一個它認為更合理的版本。建議工程端與內容端定期同步維護一份「標準網址清單」，更新網址時同步調整模板、選單、麵包屑、文章內鏈、Sitemap 與轉址規則。

多語系網站也要特別注意 `hreflang`。如果有 `hreflang`，canonical 應指向同語言版本，或在不存在同語言 canonical 時選擇最合適的替代語言版本，避免語言版本與標準網址彼此衝突。

### 用工具檢查 Google 是否真的看懂你的指定

驗證方式可以搭配幾種工具一起使用：

- 直接檢視原始碼或用瀏覽器開發者工具檢查 `<link rel="canonical">`
- 使用 SEO 瀏覽器外掛快速檢視 canonical、title、description 等基本標記
- 在 Google Search Console 的「網址檢查」工具查看「使用者宣告的標準網址」與「Google 選定的標準網址」
- 用 Screaming Frog、Sitebulb 等 SEO 爬蟲做全站盤點，找出缺漏、重複、跨訊號不一致的頁面

重點不是只看頁面有沒有出現 canonical，而是比對「你宣告的 canonical」和「Google 選定的 canonical」是否一致。Search Console 說明文件也提醒，Google 可能採納使用者宣告的 canonical，也可能選擇它認為更適合的另一個 URL；如果結果不一致，就要回頭檢查內容相似度、內部連結方向、Sitemap 收錄狀態、可索引設定與轉址規則。

## SEO Canonical 常見問題，搜尋引擎一定會照做嗎？

**Q1. canonical 到底是什麼？一定要設嗎？**

Canonical 是告訴搜尋引擎「這組重複或相似頁面中，我偏好哪個 URL 作為代表版本」的訊號。Google 會自行選擇 canonical，因此網站沒有設定 canonical 不代表一定會出問題；但對有參數頁、商品變體、內容轉載、多版本 URL 的網站來說，明確指定 canonical 能降低判斷混亂。實務上，也常見每個可索引頁設定自我參照 canonical，用來維持訊號一致。

**Q2. canonical 和 noindex 可以一起用嗎？**

不建議把 `noindex` 當成 canonicalization 工具。`noindex` 的目的，是在 Googlebot 能抓取並讀到該規則時，讓頁面從 Google 搜尋結果中移除；`rel="canonical"` 則是用來表達哪個 URL 應作為相似內容的代表版本。若目標是合併重複頁面的訊號，應優先使用 canonical 或轉址；若目標是完全不讓某頁被收錄，才考慮 `noindex`。此外，若頁面被 robots.txt 擋住，Google 可能看不到頁面上的 `noindex` 或 canonical，因此 robots.txt 不應拿來處理 canonicalization。

**Q3. 跨網域可以設定 canonical 嗎？**

可以。當同樣內容同步發布在不同網域，例如合作轉載、內容聯播或品牌子站時，可以在副本頁加上指向原始網域的 canonical。不過跨網域 canonical 仍是偏好訊號，Google 仍會依內容、權威度、連結結構與其他線索判斷，不保證一定採納。若是正式內容授權或轉載，建議同時在合約、頁面標示、內部連結與 canonical 上保持一致。

最後要記得，canonical 是強提示但不是命令。它能引導 Google 的判斷方向，不能強迫搜尋結果一定顯示你指定的 URL。要讓設定真正發揮效果，仍要回到內容品質、網站架構與整體訊號一致性。若不確定自家網站的 canonical 是否被正確識別，或想盤點全站重複內容問題，可以由己見室從技術 SEO 角度協助診斷與規劃，找出哪些頁面正在分散你的搜尋表現。

## 引用連結、參考連結

- [Google Search Central：What is canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization)：用於確認 canonicalization 定義、Google 如何選擇 canonical URL、重複內容情境與「偏好訊號不是規則」。
- [Google Search Central：How to specify a canonical URL with rel=”canonical” and other methods](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)：用於確認 canonical、redirect、Sitemap 訊號強弱、`rel="canonical"` 實作位置、絕對 URL、HTTP header、Sitemap 與 robots.txt/noindex 相關建議。
- [Google Search Central：Block Search indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)：用於確認 `noindex` 的用途、meta tag/HTTP header 形式，以及被 robots.txt 阻擋時可能無法被 Google 讀取。
- [Google Search Console Help：URL Inspection tool](https://support.google.com/webmasters/answer/9012289?hl=en)：用於確認「User-declared canonical」與「Google-selected canonical」欄位，以及 Google 可能選擇不同 canonical 的說明。
