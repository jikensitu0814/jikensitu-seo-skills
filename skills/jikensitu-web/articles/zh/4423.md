# Yoast SEO 教學：新手完成 WordPress 安裝、設定到綠燈優化 5 步驟

[己見室原文](https://jikensitu.com/seo-knowledge/yoast-seo-tutorial/) · 2026-12-07 UTC · [主題參考](../../references/web.md)

剛接觸 WordPress 的網站主，常以為裝好 Yoast SEO 就等於完成 SEO；實際進入後台後，真正容易卡住的是全站設定、文章設定與搜尋引擎收錄設定混在一起看。外掛能協助整理網站訊號與內容檢查，但不會自動替網站取得排名。這篇依實際操作順序，帶你從安裝前檢查、首次設定、文章層級的搜尋外觀，到 Sitemap、麵包屑與後續驗收，建立能持續維護的基礎。

## Yoast SEO 是什麼？先搞懂它能幫 WordPress 處理哪些 SEO 基礎

Yoast SEO 是 WordPress 的 SEO 外掛，協助網站管理搜尋外觀、XML Sitemap、Schema 資料與文章層級的內容分析。可把它當成網站的檢查與設定工具：它能讓網站描述更一致、提醒你常見缺口，但內容是否回答搜尋意圖、網站是否可被順利檢索，以及競爭程度，仍需要另外判斷。

免費版可使用的功能會隨版本調整，但目前 Yoast 的設定指南列有 SEO analysis、readability analysis、Schema Framework、XML sitemaps、Open Graph 與 X card data；文章側邊欄也能設定焦點關鍵字與搜尋外觀。實際可用功能仍應以你後台已安裝的版本為準，可從 [Yoast SEO configuration guide](https://yoast.com/help/configuration-guide-for-yoast-seo/) 查看現行設定位置。

建立合理期待很重要：Yoast 的綠燈代表分析規則中沒有出現某些常見問題，不是 Google 的排名承諾。把它當成 SEO 的地基工具，並搭配關鍵字研究、內容品質、技術可檢索性與內部連結規劃，才比較符合實務。

## 安裝 Yoast SEO 前要先檢查什麼？3 個設定別急著跳過

外掛安裝很快，但先檢查既有設定能減少後續重工。建議在按下安裝前完成下表三件事：

| 檢查項目 | 為什麼重要 | 建議做法 |
| --- | --- | --- |
| 後台是否具有管理員權限 | 全站設定、外掛啟停與部分進階索引控制需要足夠權限 | 使用管理員帳號登入，確認能看到「外掛」與 Yoast SEO 的全站設定 |
| 是否已啟用其他 SEO 外掛 | 多個外掛同時輸出同類 SEO 資訊，會提高設定衝突與維護難度 | 先備份網站與既有資料；規劃遷移後再關閉舊外掛，不要讓兩套全站設定長期並行 |
| 分類、標籤、作者與附件頁的索引規則 | 不同網站不必有相同的收錄策略 | 先盤點哪些頁型能提供搜尋價值，再到 Yoast 的 Content types、Categories & tags 或 Archives 設定中調整 |

Yoast 目前提供從其他 SEO 外掛匯入資料的工具。若你要由 All in One SEO、Rank Math 等工具切換，先完整備份，使用匯入流程後抽查多篇文章的 SEO title、meta description 與焦點關鍵字；確認資料正確後再停用舊外掛。Yoast 的[匯入與匯出說明](https://yoast.com/help/yoast-seo-tools-import-and-export/)與遷移文件都建議把驗證資料列為流程的一部分。

也可以先準備網站名稱、替代名稱、代表對象是個人或組織、Logo 與公開社群帳號。這些資料會影響 Yoast 建立的網站表徵與結構化資料，之後再頻繁更改會增加檢查成本。

## Yoast SEO 教學 5 步驟，從安裝、設定到文章綠燈檢查

完整操作可拆成五個階段：安裝與啟用、首次設定、文章層級搜尋外觀、網站技術基礎，以及內容分析與驗收。選單名稱可能會隨 Yoast 版本微調，因此遇到名稱不同時，先從 WordPress 後台的「Yoast SEO」→「Settings」或「General」尋找 First-time configuration 與相關設定，不要只依賴舊版截圖。

先分清楚兩個層級會更容易操作：

- **網站層級設定**：影響網站資訊、內容類型、XML Sitemap、Schema、收錄偏好與社群資料，通常只需建立後定期檢查。
- **文章層級設定**：每篇文章或頁面各自處理焦點關鍵字、SEO 標題、網址代稱、Meta Description、社群外觀與必要的索引控制。

把兩者分開後，就不會把文章的標題設定誤認成全站 Title 模板，也能更快找到需要調整的位置。

### Step 1，開啟 WordPress 後台，搜尋並啟用 Yoast SEO

登入 WordPress 後台後，從「外掛」新增頁面搜尋 Yoast SEO，確認發布者與外掛名稱無誤後安裝並啟用。啟用後，左側會出現 Yoast SEO 的選單；若網站已使用其他 SEO 外掛，先依遷移計畫備份與匯入資料，再關閉舊外掛，避免兩個外掛同時管理同一批全站輸出。

啟用後先確認後台沒有外掛衝突、網站前台可正常瀏覽，以及管理者可進入 Yoast SEO 設定。這些基本檢查完成，再進入設定精靈會比邊安裝邊修改全站索引規則更安全。

### Step 2，完成首次設定，確認網站名稱、代表對象與索引規則

在 Yoast SEO 的 First-time configuration 中，依畫面完成初始資料優化、網站資訊、網站代表對象與社群資料。現行 Yoast 文件指出，首次設定會建立 indexables 資料，並可設定 site representation 與社群檔案；完成後仍可回到設定頁修改。[Yoast 的首次設定與 Site representation 說明](https://yoast.com/help/configuration-guide-for-yoast-seo/)可作為操作依據。

設定時特別確認以下內容：

1. **網站名稱與替代名稱**：使用和品牌公開資訊一致的名稱。
2. **代表對象**：選擇組織或個人，並提供適當 Logo 或圖片。
3. **內容類型與分類頁**：依網站內容價值決定是否允許出現在搜尋結果，不要只為了減少頁數就一律設為 noindex。
4. **網站連線與管理工具驗證**：可利用 Yoast 的 Site connections 協助放置驗證資訊；Search Console 的實際資料檢查仍在 Google Search Console 進行。
5. **資料優化完成狀態**：內容量較大的網站需要等資料優化完成，才較適合開始依文章分析結果批次調整。

### Step 3，設定 SEO Title、Slug 與 Meta Description，讓搜尋結果更想被點

進入任一篇文章或頁面的編輯器，開啟 Yoast SEO sidebar 或 meta box，再檢查搜尋外觀。不同編輯器與版本的入口位置可能不同，但設定重點一致：讓搜尋結果呈現的資訊忠實反映頁面內容、清楚回答讀者搜尋的問題。

- **SEO 標題**：把主題與讀者價值寫清楚，必要時保留品牌名稱。不要用固定字數硬湊；應以 Yoast 預覽、主要裝置與實際 SERP 的截斷情況檢查可讀性。
- **Slug 網址代稱**：維持簡短、穩定且能反映頁面主題；既有已被收錄的網址不要為了美觀任意修改，改址時要規劃適當轉址。
- **Meta Description**：用一兩句說明內容能解決的問題與差異，不堆疊關鍵字，也不承諾文章做不到的結果。

Yoast 的文章側邊欄會以焦點關鍵字驅動 SEO analysis，並提供搜尋與社群外觀預覽；[Yoast SEO sidebar 文件](https://yoast.com/help/optimize-your-content-with-yoast-seo-sidebar/)也提醒，分析只是協助檢查，不應取代對內容品質與搜尋意圖的判斷。完成後同時看桌機與手機預覽，避免標題、描述與正文承諾不一致。

### Step 4，開啟 XML Sitemap、麵包屑與 Schema，補齊網站技術基礎

這三項功能都和搜尋引擎理解網站有關，但功能與設定位置不同：

- **XML Sitemap**：Yoast 可建立 sitemap index，常見網址為 `你的網域/sitemap_index.xml`。確認可正常開啟後，在 Google Search Console 的 Sitemaps 報表提交 sitemap index；新增、刪除或修改內容時，Yoast 會更新該索引。[Yoast 的 sitemap 提交指引](https://yoast.com/help/submit-sitemap-search-engines/)可用來核對流程。
- **Breadcrumbs 麵包屑**：先確認主題是否支援 Yoast breadcrumbs。若主題未支援，可能需要主題開發者加入 PHP 程式碼；也可依需求使用 Yoast 的 block 或 shortcode。不要只打開開關就假定前台一定會顯示。[Yoast Breadcrumbs 設定說明](https://yoast.com/help/yoast-seo-settings-breadcrumbs/)列出目前位置與主題整合條件。
- **Schema 結構化資料**：Yoast 預設會為不同內容型態建立 Schema graph；例如頁面與文章的預設型態不同。應依內容真實性選擇適合類型，並避免另一個外掛同時輸出衝突的 Schema。需要檢查時，可用 [Google Rich Results Test](https://search.google.com/test/rich-results) 驗證 Google 支援的 rich result 項目與錯誤。

技術設定應讓可收錄頁面、網站結構與內容類型一致。Sitemap 成功載入不保證收錄或排名；它只是提供搜尋引擎發現網址與理解更新的輔助訊號。

### Step 5，用 Yoast SEO Analysis 檢查文章，不要只追求全綠燈

回到文章編輯器，在 Yoast SEO 區塊設定這篇要處理的焦點關鍵字。Yoast 會提供 SEO analysis 與 readability analysis；可優先檢查標題與描述是否清楚、首段是否自然進入主題、圖片是否有合適 ALT 文字、內外部連結是否真正有助閱讀，以及段落是否容易掃讀。

綠燈是檢查清單，不是排名保證。若為了把每一格變綠而重複塞入關鍵字、加入無關連結或犧牲中文自然度，反而偏離讀者需求。當頁面已清楚回答問題、資料可靠且結構易讀時，少數建議維持橘燈並不需要硬改。

## Yoast SEO 設定完成後怎麼確認？常見錯誤與 FAQ 一次排除

完成五個步驟後，可依下列順序做驗收：

1. 在代表性文章的前台檢查 `<title>` 與 meta description 是否和後台設定、正文主題一致。
2. 開啟 `sitemap_index.xml`，確認 sitemap index 可讀取，且應收錄的內容類型沒有意外缺失。
3. 到 Google Search Console 的網址審查與 Sitemaps 報表，確認 Google 看到的索引狀態與提交結果；不要只看 Yoast 後台燈號。
4. 隨機抽查幾篇文章的 Yoast sidebar，確認焦點關鍵字與搜尋外觀設定沒有遺漏。
5. 回到 Content types、Categories & tags 與 Archives，檢查分類、標籤、作者與附件頁的收錄策略仍符合網站規劃。

若 sitemap 異常、前台輸出與後台不一致，或搜尋結果遲遲沒有變化，優先檢查快取、其他 SEO 外掛、主題輸出、robots 與 Search Console 的實際回報。把問題分成「設定是否輸出」「Google 是否可抓取」「內容是否符合搜尋意圖」，會比一直調整分析分數更快找到原因。

### Yoast SEO 一定要升級 Premium 嗎？

大多數剛建立網站的新手不必立刻升級。先用免費版完成網站資料、文章搜尋外觀、Sitemap 與內容檢查，通常足以建立基本流程。當團隊確實需要 Premium 的功能時再評估，例如 related keyphrases、內部連結建議或 Redirect Manager；這些功能的可用範圍應以當下方案與官方頁面為準。[Yoast 的 sidebar 文件](https://yoast.com/help/optimize-your-content-with-yoast-seo-sidebar/)列有 Premium 專屬的 related keyphrase 與內部連結建議，[Redirect Manager 文件](https://yoast.com/help/the-redirect-manager-in-yoast-seo-premium/)則說明轉址管理功能。

是否升級不該只看綠燈數量，而是看團隊是否真的需要這些工作流。若目前連基本 Sitemap、內容策略與收錄檢查都還沒建立，先把免費版流程跑順，通常更有效。

### Yoast SEO 可以和其他 SEO 外掛一起用嗎？

不建議長期同時啟用兩套主要 SEO 外掛。兩者可能同時管理 title、meta description、XML Sitemap 或 Schema，造成輸出難以追查。若要切換，先備份、用 Yoast 的 Import and Export 工具匯入可遷移資料、抽查文章與前台原始碼，確認後再關閉舊外掛。遷移期間尤其要檢查 canonical、meta robots、Sitemap 與 Schema，避免因設定交接造成可見度問題。

### 綠燈都亮了，為什麼網站還是沒有排名？

Yoast 的分析只處理頁面層級的一部分訊號。排名還會受搜尋意圖、內容完整度、網站技術品質、內部連結、競爭頁面與 Google 對頁面的理解影響。若完成基礎設定後仍沒有預期成效，建議回到 Search Console 看曝光、點擊與索引，再用 SERP 比較判斷是內容主題、點擊承諾，還是技術檢索需要優先處理。

如果網站已完成 Yoast SEO 基礎設定，卻不知道下一步要從內容、技術或數據哪一端開始，也可以讓 [己見室 JiKenSitu](https://jikensitu.com/) 協助盤點，把頁面優化接到網站整體的內容策略、技術 SEO 與 AI Search 可引用性規劃。

## 引用連結、參考連結

- [Yoast SEO Configuration guide](https://yoast.com/help/configuration-guide-for-yoast-seo/)：確認首次設定、網站資訊、內容類型、Schema 與 XML Sitemap 的現行設定位置。
- [Yoast SEO Sidebar guide](https://yoast.com/help/optimize-your-content-with-yoast-seo-sidebar/)：確認焦點關鍵字、分析、搜尋外觀、Schema 與 Premium 功能的範圍。
- [Yoast XML Sitemap submission guide](https://yoast.com/help/submit-sitemap-search-engines/)：確認 sitemap index 與 Google Search Console 的提交步驟。
- [Yoast Breadcrumbs settings](https://yoast.com/help/yoast-seo-settings-breadcrumbs/)：確認麵包屑需主題支援或額外整合的條件。
- [Google Rich Results Test](https://search.google.com/test/rich-results)：檢查 Google 支援的結構化資料結果與錯誤。
