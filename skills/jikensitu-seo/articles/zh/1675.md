# robot.txt 教學，從 SEO 收錄觀念到 robots.txt 設定的 5 個步驟完整解析

[己見室原文](https://jikensitu.com/seo-knowledge/robotstxt-introduction/) · 2026-12-07 UTC · [主題參考](../../references/technical.md)

搜尋「robot.txt 教學」時，多數網站主其實是想處理測試頁被收錄、後台頁面外流，或希望 Google 把抓取資源花在重要內容上。進入設定前要先提醒，正確的檔名是 robots.txt 而不是 robot.txt，少了那個 s 就會被搜尋引擎忽略，這是 SEO 現場常見的低級錯誤。這篇會從收錄觀念、語法結構、常見情境範例，一路帶到上線後測試與檢查清單，幫你把 robots.txt 從「聽過但不敢動」變成「可以照著做」的操作工具。

## robot.txt／robots.txt 是什麼？先搞懂它能控制什麼、不能控制什麼

robots.txt 比較像放在網站門口的告示牌，告訴搜尋引擎爬蟲哪些區域可以走進來、哪些區域不要踩進去。它是一份放在網站根目錄、副檔名為 .txt 的純文字檔，Google、Bing 與各種 AI 爬蟲在抓取網站前，會先到 `https://你的網域/robots.txt` 讀一次，再決定接下來的路線。

要特別釐清的是，robots.txt 控制的是「爬取（crawl）」，不是「索引（index）」。把某個網址寫進 Disallow，只代表爬蟲不會主動抓那個網址的內容，但如果這個網址被其他網站連到、或本來就已經被 Google 收錄，搜尋結果仍可能出現該網址，只是會缺少標題、描述或顯示「因網站 robots.txt 而無法提供說明」之類的訊息。想要完全不被列入搜尋結果，需要搭配 meta robots noindex 或 X-Robots-Tag。

在 SEO 上 robots.txt 真正能幫的是節省爬取資源。電商的篩選參數頁、站內搜尋結果、購物車、後台路徑、開發中的測試環境都不需要被爬蟲反覆抓取，把這些低價值路徑擋掉，等於讓 Googlebot 把更多次數留給商品頁、文章、分類頁這類需要排名的內容，對中大型網站效益最明顯。

## robot.txt 教學 5 步驟，從建立檔案到提交 Google

robots.txt 看起來只有幾行文字，但影響範圍從爬取預算到索引品質都會被牽動；少一個斜線、放錯資料夾或漏寫一行 Sitemap，都可能讓整站表現走樣。建議照下面的順序執行，避免邊寫邊改、邊上線邊出包。

實務上常見的完整流程是這樣安排：

1. 確認檔名、格式與位置：檔名一定是 robots.txt、全小寫、放在根目錄。
2. 撰寫核心語法：用 User-agent、Disallow、Allow、Sitemap 四個指令組成規則。
3. 套用情境範例：依照網站類型選擇全站開放、封鎖後台、封鎖測試環境等模板。
4. 測試與驗證：在瀏覽器與 Google Search Console 中各檢查一次。
5. 提交並持續維護：在改版、搬遷、目錄調整時重新檢查，避免舊規則沿用到新環境。

把這五步當成檢查清單，每次調整 robots.txt 都跑一遍，可以大幅降低設定錯誤造成的流量損失。後面會把每一步拆開說明，照著做就能完成基本設定。

### 確認檔名、格式與根目錄位置

robots.txt 的第一個重點是「放對地方」。檔名必須全部小寫，不能寫成 Robots.txt 或 robot.txt；格式是 UTF-8 編碼的純文字檔，不要用 Word 存成 .docx 或帶 BOM 的格式。

位置上只認根目錄，也就是 `https://example.com/robots.txt`，放在 `/blog/robots.txt` 或 `/wp-content/` 都不會被讀取。子網域 `blog.example.com` 與主網域 `example.com` 屬於兩份不同的 robots.txt，http 與 https 也各自獨立。如果你管理多個子網域，每一個都要各自準備一份，避免某個版本沒有規則就裸奔。

### 寫出 User-agent、Disallow、Allow、Sitemap 基本語法

最常用的四個指令可以這樣理解：

| 指令 | 作用 | 範例 |
| --- | --- | --- |
| User-agent | 指定規則套用到哪個爬蟲 | `User-agent: *` |
| Disallow | 禁止爬蟲抓取的路徑 | `Disallow: /admin/` |
| Allow | 在已禁止範圍內開放例外 | `Allow: /admin/help.html` |
| Sitemap | 告訴爬蟲網站地圖位置 | `Sitemap: https://example.com/sitemap.xml` |

路徑一律以斜線 `/` 開頭，例如 `Disallow: /search` 會封鎖所有以 `/search` 起頭的網址。`User-agent: *` 代表所有爬蟲，也可以單獨針對 Googlebot、Bingbot 寫規則。Sitemap 不限定要放在哪個位置，但通常會集中放在檔案最下方方便維護。

### 用常見情境範例套用規則，避免從零開始

直接套用情境模板，會比自己從頭硬寫更安全。下面三組是最常見的起手式，可以依照網站類型挑一組調整。

- 全站開放（部落格、官網最常用）

“ `User-agent: * Disallow: Sitemap: https://example.com/sitemap.xml` “

- 封鎖後台與系統路徑（WordPress 等 CMS）

“ `User-agent: * Disallow: /wp-admin/ Allow: /wp-admin/admin-ajax.php` “

記得保留 `admin-ajax.php`，否則前台部分功能會失效。

- 封鎖整個測試環境

“ `User-agent: * Disallow: /` “

只用於 `staging.example.com` 這類開發站，正式站千萬不要套用。

### 上傳後用瀏覽器與 GSC 測試

robots.txt 上傳到伺服器後，先在瀏覽器輸入 `https://你的網域/robots.txt`，確認檔案能正常顯示且內容正確，避免出現 404 或空白。

接著到 Google Search Console，使用「網址審查」工具輸入幾個重要網頁，看 Google 回傳的是「允許爬取」還是「已封鎖」。測試時挑兩種頁面：一是首頁、商品頁這類重要頁面，確認沒有被誤擋；二是 `/admin/`、`/test/` 這類本來就要封鎖的頁面，確認規則確實生效。GSC 也提供 robots.txt 報告，可以看到 Google 最新抓取版本與解析結果。

### 提交與持續檢查，別讓正式站被誤擋

robots.txt 不像 sitemap 需要手動提交，Google 會自行定期重新抓取，通常 24 小時內就會更新；若想加速，可以在 GSC 的 robots.txt 報告中要求重新檢索。

真正容易出事的是後續維護。網站改版、目錄結構調整、從測試站搬到正式站、CMS 升級時，都建議重新檢查 robots.txt 是否符合現況。最常見的事故，是把開發環境的 `Disallow: /` 原封不動帶上正式站，一上線就把全站關進小黑屋，等到流量掉光才發現。建議在發佈流程中加入一個檢查節點，每次上線前都看一眼這份檔案。

## robots.txt、meta robots noindex 怎麼選？常見錯誤一次避開

這三種工具經常被混用，但用途並不一樣，選錯就會出現「不該被擋的被擋了、想擋的反而擋不掉」的情況。

| 工具 | 控制範圍 | 適用場景 |
| --- | --- | --- |
| robots.txt | 控制爬取，不保證不被索引 | 節省爬取預算、封鎖大量低價值參數頁 |
| meta robots noindex | 控制索引，需要爬蟲能讀到原始碼 | 個別頁面不想出現在搜尋結果 |
| X-Robots-Tag | 透過 HTTP Header 控制索引，可用於非 HTML 檔案 | PDF、圖片、影片等無法插入 meta 的資源 |

關鍵判斷是「想擋爬取還是想擋索引」。要節省 Googlebot 抓取次數，用 robots.txt；想讓網址完全不出現在搜尋結果，用 noindex 或 X-Robots-Tag。

實務上最常踩的 4 個雷：

- 把 CSS、JS 一起 Disallow，導致 Google 無法正常渲染頁面，影響排名判斷。
- 誤封鎖重要分類頁或商品頁，曝光與點擊瞬間下滑。
- 想移除已索引頁卻只用 Disallow，Google 反而看不到 noindex 標籤，網址繼續留在搜尋結果。
- 正式站直接沿用測試站的 `Disallow: /`，整站從搜尋結果消失。

## robot.txt 教學 FAQ，新手最容易卡住的 3 個問題

**robots.txt 一定要放在根目錄嗎？**

是的。Google 只會從網域或子網域的根目錄讀取 robots.txt，例如 `https://example.com/robots.txt`。放在 `/blog/`、`/site/` 等子資料夾都不會被認可。若網站有多個子網域，例如 `shop.example.com`、`blog.example.com`，每個子網域都要各自準備一份，主網域那一份不會自動套用過去。

**Disallow 了之後，頁面是不是就不會出現在 Google？**

不一定。Disallow 只是請爬蟲不要主動抓取，若網址被外站連到，仍可能以「無說明文字」的形式留在搜尋結果。要徹底從結果移除，應先把 Disallow 拿掉，放上 noindex 等 Google 重新爬到並讀取，或在 GSC 使用網址移除工具加速處理。

**Google 支援 Crawl-delay 嗎？**

不支援。Google 官方文件已明確說明不會讀取 robots.txt 裡的 Crawl-delay，2026 年也再次更新文件強調這件事。想調整 Googlebot 抓取頻率，要透過 Search Console 的爬取頻率設定處理。Bingbot 等其他爬蟲仍會讀 Crawl-delay，這行寫進去對 Bing 還是有意義。如果你需要更完整的網站抓取與索引健檢，己見室（jikensitu.com）可以協助從 robots.txt、Sitemap 到內部連結結構一起盤點。

## 引用連結、參考連結

- [Google：建立並提交 robots.txt 檔案](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt)：用於驗證 robots.txt 檔案位置、格式、語法與提交觀念。
- [Google：robots.txt 規格與規則](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)：用於確認 User-agent、Allow、Disallow、Sitemap 與規則限制。
