# Screaming Frog 教學，新手完成 SEO 健檢的 5 步驟完整解析

[己見室原文](https://jikensitu.com/seo-knowledge/screaming-frog-tutorial/) · 2026-08-01 UTC · [主題參考](../../references/technical.md)

第一次打開 Screaming Frog，畫面上密密麻麻的頁籤、Response Codes、Issues 一路跳出上百筆紅字，很多人反而不知道從哪裡下手。有人卡在不知道要看哪個欄位，有人被 Issues 清單嚇到，也有人擔心是不是要全部修完排名才會回來。這篇文章會從安裝、基本設定、爬取到判讀報表，帶你用最少的步驟跑一次可執行的網站 SEO 健檢。

## Screaming Frog 是什麼？為什麼 SEO 健檢常會用到它？

[Screaming Frog SEO Spider](https://www.screamingfrog.co.uk/seo-spider/) 是一款模擬搜尋引擎爬蟲的桌面工具，會沿著網站內部連結逐頁抓取，把每個頁面的 HTTP 狀態碼、Title、Meta Description、H1、Canonical、圖片 Alt、noindex 標籤與內部連結結構整理成可篩選、可匯出的資料表。

做 SEO 健檢時，會需要一個能一次看完整站狀況的工具，才有辦法判斷問題是單頁還是全站性質。Screaming Frog 的價值在於把「爬取」與「彙整」兩件事同時完成，讓你可以：

- 一次列出所有 404、301、500 狀態碼的頁面
- 找出重複 Title、缺漏 Meta Description、多個 H1 的頁面
- 檢查 canonical、hreflang、noindex 是否正確設定
- 匯出圖片缺少 Alt、檔案過大的項目
- 觀察內部連結深度與網站結構

對新手而言，可以把它想成 SEO 健檢的「基礎體檢報告」；[Google Search Console](https://support.google.com/webmasters/answer/9128668?hl=zh-Hant) 告訴你 Google 如何看見、檢索與呈現網站資料，Screaming Frog 則協助你從網站本身檢查爬蟲能取得什麼內容。兩者搭配，才能還原比較完整的檢查現場。

## 開始 Screaming Frog 教學前，要先準備哪些設定

正式啟動爬取前，先把幾項準備確認好，可以省下重跑一次的時間。

- **下載來源** 一律從官方網站 screamingfrog.co.uk 下載，避免其他鏡像站塞入惡意程式。
- **作業系統** 官方支援 Windows、macOS 與 Linux；若要跑大型網站，建議使用 SSD 與充足記憶體，並依網站規模調整儲存模式與記憶體配置。
- **免費版 vs 付費版** 根據官方 [SEO Spider Pricing](https://www.screamingfrog.co.uk/seo-spider/pricing/) 頁面，免費版單次最多爬取 500 URL；付費授權為每位使用者每年 £199 起，可移除 500 URL 限制並開啟進階功能。官方也說明，實際可爬取的 URL 數仍取決於記憶體與儲存空間。
- **目標網址確認** 決定要爬整站首頁還是特定資料夾（例如 /blog/），一開始限縮範圍會更好判斷。
- **確認是否為 JavaScript 網站** 如果使用 React、Vue、Next.js 這類前端框架，內容需要靠 JS 渲染才會顯示，需要開啟 Rendering 設定為 JavaScript；此類進階功能通常需要付費授權。
- **爬取速度** 第一次跑陌生站，建議先把速度調低，例如 Max Threads 與 Max URI/s 都先從 2-3 左右開始觀察，避免觸發伺服器 403、429 或 WAF 規則。

準備動作看似瑣碎，但省下的往往是後續排錯的時間。

## Screaming Frog 怎麼用？用 5 步驟完成第一次網站 SEO 健檢

第一次操作最容易犯的錯，是想把全部頁籤都看過一次。Screaming Frog 的功能很多，全看不但沒效率，還很容易迷失在細節裡。健檢的重點是「先抓出真的會影響 SEO 的問題」，其他等有餘力再回頭看。

以下這五步是新手最推薦的順序，每一步完成後你都能明確知道下一步要做什麼。

1. 下載安裝並確認版本能力，避免走到一半才發現超過爬取上限
2. 輸入網址並設定爬取範圍與速度，讓爬蟲順利跑完
3. 檢查 Response Codes，快速抓出 404、301、500 等異常
4. 檢查 Page Titles、Meta Description、H1 與圖片 Alt，處理 On-page 基礎
5. 打開 Issues 頁籤與匯出報表，決定哪些問題真的要動手修

跑完這五步，你就會拿到一份可以直接交給自己或工程師的健檢待辦清單。

### 下載並安裝 Screaming Frog，先確認版本限制

到官方網站的 SEO Spider 頁面下載對應作業系統的安裝檔，依照精靈完成安裝後開啟軟體。第一次打開建議先點 Licence 檢查目前是免費版還是已授權。小型網站（例如品牌官網、Landing Page 或內容量在 500 URL 內的部落格）可以直接用免費版練習操作。如果網站超過 500 URL、需要 JavaScript Rendering、想串接 GA4、GSC 或 PageSpeed Insights API，或需要排程定期爬取，就是評估付費版的時機。

### 輸入網站網址，設定爬取範圍與速度

在畫面最上方的輸入框貼上完整網址（含 https），按下右側的 Start 就會開始爬取。若只想檢查特定目錄，可先到 Configuration -> Include 加入 regex（例如 `.\*/blog/.\*`），再開始爬。官方文件也提醒，Include 規則會限制可爬取的 URL 路徑，起始頁必須能連到符合規則的網址，否則可能只抓到很少頁面。

大型網站建議先到 Configuration -> Speed 把 Max Threads 與 Max URI/s 調低，觀察伺服器反應再決定是否加速。速度太快最容易觸發 403 Forbidden 或 429 Too Many Requests，也可能被 WAF 誤判成異常流量。

### 先看 Response Codes，快速抓出 404、301 與異常頁

爬取跑到一定程度後，切換到 Response Codes 頁籤。狀態碼問題最直接影響檢索、索引與使用者體驗，處理起來也最有優先順序。用右側 Filter 依序看 Client Error (4xx)、Redirection (3xx)、Server Error (5xx)。優先處理有內部連結指向的 404、還在收流量卻壞掉的重要頁、以及應該一步到位卻走了兩三跳的 301 鏈。

看到紅字先分類，把問題分成「網站主自己能改」與「工程師才能改」，不要整包丟出去，工程師收到會很難拆解。若要確認 Google 端是否已經受到影響，再回到 Search Console 的[網頁索引報表](https://support.google.com/webmasters/answer/7440203?hl=zh-Hant)檢查該 URL 是否有未建立索引、重新導向、noindex 或無法存取等狀態。

### 檢查 Page Titles、Meta Description、H1 與圖片 Alt

接著切到 Page Titles、Meta Descriptions、H1、Images 四個頁籤，用右側 Filter 過濾出常見狀況：

- Page Titles Missing、Duplicate、Over 60 Characters
- Meta Description Missing、Duplicate、Below 70 Characters
- H1 Missing、Multiple、Duplicate
- Images Missing Alt Text、Over 100 KB

第一次做健檢不必一次全站修完，可以用 Bulk Export 匯出到 CSV，按頁面重要性（首頁、主要商品頁、主力文章）排序，先修流量與轉換影響最大的那批。Google 的 [SEO 入門指南](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=zh-tw)也把標題連結、摘要、圖片與結構化資料列為搜尋外觀與內容理解的重要基礎，因此這一段不只是「補欄位」，而是協助搜尋引擎與使用者更快判斷頁面內容。

### 看 Issues 與匯出報表，確認哪些問題真的需要修

右側的 Issues 面板會把上面所有頁籤的問題匯整成一份清單，並以 High / Medium / Low 標示嚴重度。可以直接把它當成待辦清單，但仍要根據頁面重要性、問題類型、影響範圍再排序一次。例如 canonical 指錯全站的問題，會比某篇冷門文章缺 Meta Description 重要得多。

修完之後，用 Bulk Export -> Issues 匯出 CSV，重新跑一次爬取，比對錯誤數是否下降，就是最直接的完成確認方式。若有串接 Search Console 或 GA4，也可以把爬取結果和流量、曝光、點擊資料放在一起看，避免只修工具報紅、卻沒有實際搜尋影響的低優先問題。

### 常見錯誤排除 爬不到、資料怪怪的，先查這 4 件事

第一次跑常會遇到「怎麼只抓到首頁一頁」「怎麼很多欄位空白」這類狀況，按下面順序檢查通常就能定位：

1. 網址是否正確（有沒有加 https、www、尾斜線設定是否與網站一致）
2. robots.txt 或 meta robots 是否封鎖了爬蟲，可到 Configuration -> robots.txt 或相關設定確認
3. 網站是否需要 JavaScript Rendering，到 Configuration -> Spider -> Rendering 切換為 JavaScript
4. 是否因為速度太快被伺服器擋，Response Codes 出現大量 403 或 429 就要降速

四項排除完還是不對，可以試著換一組網路環境、調整 User-Agent，或先用少量 URL 進行 List Mode 測試。若是需要登入的網站，則要特別注意爬蟲登入後可能觸發登出、建立、修改或刪除等操作，正式站建議使用測試帳號與受控環境。

### Screaming Frog 常見問題 FAQ

**Screaming Frog 和 Google Search Console 差在哪？**  
GSC 是 Google 官方提供的資料，看到的是 Google 對網站檢索、索引與搜尋表現的紀錄。Screaming Frog 則是你自己模擬爬取，可以看到 Google 尚未反應、或 GSC 不會集中列出的技術細節。兩者互補，不是替代關係。

**需要登入的頁面可以抓嗎？**  
可以，Screaming Frog 支援 Basic Auth 與 Forms Based 登入等驗證情境。若是會員系統，記得使用測試帳號，並確認爬蟲不會點擊會改變資料狀態的連結或按鈕，避免在正式會員紀錄中留下不必要的操作痕跡。

**大型網站要怎麼分批檢查？**  
建議依目錄分批爬（例如先 /product/、再 /blog/），或搭配 Database Storage Mode，把爬取資料存到硬碟而不是全部塞在記憶體，較能穩定跑完大型網站。官方文件說明，Database Storage Mode 是預設模式，也較適合 SSD 與大規模爬取；實際可爬取量仍會受到硬體、記憶體配置與網站複雜度影響。

—

跑完這五步，你手上會有一份具體的健檢清單，可以優先處理狀態碼異常與 On-page 基礎，再回頭規劃內容策略與 AI Search 可引用性的優化。若想把 Screaming Frog 的原始資料進一步對應到搜尋意圖、SERP 版位與 AI Overviews 引用機會，己見室 JiKenSitu 可以協助銜接後段的技術診斷與內容策略規劃。

## 引用連結、參考連結

- [Screaming Frog SEO Spider 官方頁面](https://www.screamingfrog.co.uk/seo-spider/)：用於確認工具定位、支援平台、主要爬取與 SEO 健檢功能。
- [Screaming Frog SEO Spider Pricing](https://www.screamingfrog.co.uk/seo-spider/pricing/)：用於確認免費版 500 URL 限制、付費授權 £199/年起、授權與大量購買資訊。
- [Screaming Frog SEO Spider Configuration User Guide](https://www.screamingfrog.co.uk/seo-spider/user-guide/configuration/)：用於確認 Include、Authentication、Storage Mode、記憶體與大規模爬取相關設定。
- [Google Search Console 簡介](https://support.google.com/webmasters/answer/9128668?hl=zh-Hant)：用於確認 GSC 可監控檢索、索引、搜尋流量與網站問題。
- [Google Search Console 網頁索引報表](https://support.google.com/webmasters/answer/7440203?hl=zh-Hant)：用於確認索引狀態、noindex、重新導向與 Google 無法存取頁面的判讀。
- [Google SEO 入門指南](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=zh-tw)：用於確認標題連結、摘要、圖片、結構化資料等 SEO 基礎項目。
