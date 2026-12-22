# Google Search Console 教學怎麼看才有用？從安裝、報表到 SEO 優化的 5 個實戰重點

[己見室原文](https://jikensitu.com/seo-knowledge/google-search-console-tutorial/) · 2026-12-07 UTC · [主題參考](../../references/analytics.md)

網站上線後，不知道有沒有被 Google 收錄、關鍵字明明有曝光卻看不到流量、報表打開一堆數字卻不知道哪一個重要，是很多剛接觸 SEO 的人會遇到的困擾。[Google Search Console](https://support.google.com/webmasters/answer/9128668)（簡稱 GSC）就是用來回答這些問題的官方工具。

不過，如果只把 GSC 當作「看排名」的儀表板，會錯過大半的優化線索。這篇會用新手也跟得上的節奏，帶你完成 GSC 設定與驗證、串接 GA4，讀懂幾個核心報表，並從報表中找到下一步可以執行的 SEO 優化方向。

## Google Search Console 是什麼？先搞懂它能幫你看見哪些 SEO 問題

Google Search Console 是 Google 官方免費提供的網站搜尋監測工具，主要功能是讓網站擁有者看到自己在 Google 搜尋結果中的實際表現，包含點擊數、曝光數、平均排名、點擊率，以及網頁被 Google 發現、檢索與索引的狀況。

它和 GA4 最大的差別在於觀察的位置不同。GA4 關心的是使用者進站後做了什麼，GSC 則站在搜尋結果端，告訴你哪些查詢字詞讓網站被看到、被點進來，以及 Google 在嘗試理解或索引頁面時遇到了什麼問題。可以把它想成網站和 Google 搜尋之間的健康檢查表：平常固定看趨勢，等到流量出狀況時再回頭比對紀錄，通常能更快找到原因。

實務上會用到 GSC 的角色很廣：

- 站長與網站擁有者：確認網站是否被正確索引，有沒有安全性問題或人工介入處置通知。
- 內容行銷與編輯：看哪些文章帶來自然搜尋流量，哪些查詢字詞值得追加內容。
- SEO 人員：追蹤關鍵字成效、診斷索引與檢索異常、規劃結構化資料與內容優化。
- 工程師：監控 Core Web Vitals、HTTPS、Sitemap、robots.txt、noindex 與頁面可檢索狀態。
- 經營者與老闆：用成效報表掌握自然搜尋整體趨勢，作為投資 SEO 的依據。

## Google Search Console 教學第一步，4 步驟完成設定、驗證與 GA4 串接

開始之前先準備三樣東西：一個 Google 帳號、網站後台或主機管理權限，以及 DNS 設定權限。如果是租用網站平台，可以先確認客服或代理商能不能協助新增 TXT 紀錄。若是公司網站，建議使用部門或公司可交接的 Google 帳號管理權限，避免人員異動時資源所有權跟著個人帳號離開。

接下來的流程可以拆成四個步驟：先完成資源新增與網站擁有權驗證，確認 GSC 開始收資料後，再補上 Sitemap 提交與 GA4 串接。實務上常見的狀況是，很多人卡在驗證那一步就放棄；但只要選對驗證方式，操作本身通常不複雜。要注意的是，DNS 記錄有時需要等待網域商生效，不一定每次都能立即完成。

### Step 1，新增資源時，網域資源與網址前置字元該選哪個

進入 GSC 後第一個畫面就是「新增資源」。選擇正確的資源類型，會影響後續報表的完整度。

| 資源類型 | 涵蓋範圍 | 驗證方式 | 適合情境 |
| --- | --- | --- | --- |
| 網域資源 | 整個網域，包含所有子網域，以及 http 與 https | 需使用 DNS 驗證 | 想完整追蹤整個網域，且有 DNS 權限 |
| 網址前置字元 | 只追蹤指定網址前綴，例如 `https://www.example.com/` | 可用 DNS、HTML 檔、HTML 標記、Google Analytics、Google Tag Manager 等方式 | 沒 DNS 權限，或只想看單一網站版本、子資料夾或特定前綴 |

新手如果有 DNS 權限，通常建議直接選網域資源，因為它能一次涵蓋同一網域下的多個版本，後續比較不容易漏看 `http`、`https`、`www` 或子網域資料。若你只能管理單一網站後台，或只需要追蹤某個指定前綴，就可以先用網址前置字元。

### Step 2，選對驗證方式，讓 Google 確認你是網站擁有者

GSC 的[網站擁有權驗證](https://support.google.com/webmasters/answer/9008080)方式包含 DNS TXT 紀錄、上傳 HTML 檔案、放置 HTML meta 標記、透過 Google Analytics 或 Google Tag Manager 驗證等。判斷的關鍵是：你手上有哪些權限。

有 DNS 權限時，網域資源必須用 DNS 驗證，通常是把 Google 提供的 TXT 紀錄新增到網域 DNS。沒有 DNS 權限時，如果網站後台可以編輯首頁原始碼，可以用 HTML 標記；如果能上傳檔案，可以用 HTML 檔案；如果網站已正確安裝 GA4 或 GTM，且帳號權限符合 Google 要求，也可以考慮沿用既有工具驗證。

驗證通過後，務必不要刪除原本的 TXT 紀錄、HTML 檔案或標記。Google 可能會定期重新檢查驗證狀態，一旦驗證方式失效，資源權限也可能受到影響。

### Step 3，提交 Sitemap，幫 Google 更快理解網站架構

Sitemap 是一份列出網站重要頁面的清單，常見網址是 `/sitemap.xml`。多數 CMS 或架站平台，例如 WordPress、Wix、Blogger、Shopify 等，通常會自動產生 Sitemap；實際網址仍要以網站平台或 SEO 外掛設定為準。你可以在 GSC 左側選單的「Sitemap」頁面貼上網址並送出。

提交 Sitemap 不代表 Google 一定會抓取或索引每個頁面。依照 Google 的[Sitemap 說明](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)，它的作用比較像是主動告訴 Google「這些是我認為重要的頁面」，協助 Google 發現新頁面或更新頁面。新站、頁面數量多、文章更新頻繁、剛做完網站改版或網址結構調整時，提交 Sitemap 特別值得做。

### Step 4，串接 GA4，把搜尋數據和站內行為放在一起看

GSC 看的是搜尋結果端的表現，GA4 看的是進站後的行為。兩邊串接後，才比較容易把「自然搜尋帶來的流量品質」放在同一個脈絡下觀察。

依照 Google Analytics 的[Search Console 連結說明](https://support.google.com/analytics/answer/10737381)，你需要是 Search Console 資源的已驗證擁有者，並在 GA4 資源具備足夠權限，才能建立連結。常見路徑是進入 GA4 後台的「管理」，在「產品連結」中選擇 Search Console 連結，依指示選擇 Search Console 資源與網站資料串流。串接完成後，Search Console 報表集預設可能不會出現在左側報表選單，需要到「媒體庫」發布。

串接完成後，可以觀察：

- 自然搜尋著陸頁的工作階段、互動率與重要事件表現。
- 哪些搜尋查詢帶來點擊，以及這些點擊進站後是否有互動。
- 哪些著陸頁從自然搜尋取得流量，但進站後表現不理想。

要注意的是，Search Console 資料在 GA4 中通常會在 Search Console 收集後約 48 小時才可用，而且 Search Console 報表與 GA4 維度並不是完全自由混搭，分析時要先確認報表維度與指標是否相容。

## 報表不只拿來看數字！用 GSC 找出收錄問題、關鍵字機會與優化方向

GSC 報表很多，但日常維運只要掌握幾個就夠。實務上常見的工作流程是：先看成效掌握整體趨勢，再用網址檢查確認單頁狀態，接著用網頁索引找未索引原因，最後回到成效報表挖優化機會。

| 報表 | 看什麼 | 下一步行動 |
| --- | --- | --- |
| 成效（搜尋結果） | 點擊、曝光、CTR、平均排名與查詢字詞 | 找出高曝光低點擊、排名接近首頁但尚未穩定進入前段的關鍵字 |
| 網址檢查 | 單一網址是否在 Google 索引中、是否可被 Google 存取、Google 看到的頁面狀態 | 修正明確錯誤後，可用網址檢查要求重新索引 |
| 網頁索引 | 已索引與未索引頁面數量、未索引原因 | 對症處理 noindex、robots.txt、重複內容、404 或伺服器錯誤 |
| Sitemap | 提交狀態、Google 讀取情況、Sitemap 解析錯誤 | 新站、改版、網址結構變動或內容大量更新後重新檢查 |
| 體驗（Core Web Vitals） | 依實際使用者資料檢視 LCP、INP、CLS 表現 | 把問題網址群組交給工程師處理載入速度、互動延遲與版面位移 |

挖優化機會時，最常用的角度之一是排名約 11 到 20 名的關鍵字。這些字詞通常已經有一定相關性，但還沒有穩定進入首頁前段；補強內容深度、調整標題與段落重點、補上內部連結或必要的結構化資料，往往比從零開始寫新內容更有效率。

另一個值得看的方向是高曝光低點擊的查詢字詞。這通常代表頁面有被看見，但標題、摘要、內容角度或搜尋意圖對焦不夠。這時可以回到 SERP 觀察前排頁面的標題與內容形式，再調整自己的 Title、Description、H1 與開頭段落，而不是只盯著平均排名。

## 新手最容易誤會的 GSC 觀念，這 4 件事先記起來

剛接手網站的行銷人，常常會被 GSC 的數字嚇到或誤判方向。幾個基本觀念先記起來，看報表時會更穩。

- **GSC 數據不是完整即時數據**：成效報表會顯示「最後更新」日期，部分最近資料可能仍是初步資料。GA4 中的 Search Console 資料通常也會在 Search Console 收集後約 48 小時才可用。做週報或月報時，建議抓完整週期，避免最後幾天資料尚未穩定造成誤判。
- **平均排名不是固定排名**：GSC 的[平均排名與曝光計算](https://support.google.com/webmasters/answer/7042828)有自己的規則，報表上的「平均排序」不是你在瀏覽器手動搜尋時看到的固定名次，會受查詢、裝置、地區、搜尋結果型態與不同曝光情境影響。
- **要求建立索引不等於保證收錄**：在[網址檢查工具](https://support.google.com/webmasters/answer/9012289)送出索引要求，只是請 Google 重新處理該網址；最後是否收錄、何時收錄，仍取決於 Google 的檢索、索引與品質判斷。
- **未索引頁面要看原因與影響範圍**：網頁索引報表中的「未編入索引」不一定都要修。像是預期中的 noindex、robots.txt 規則、重複頁面、已移除且無替代頁的 404，都可能是合理狀態。要先判斷是不是重要頁面、影響網址數量，以及原因是否符合網站設計。

建議的檢查節奏可以這樣安排：每週看一次成效報表，觀察點擊、曝光、CTR 與主力查詢波動；每月看一次網頁索引、Sitemap、Core Web Vitals 與安全性相關報表，確認技術面沒有明顯異常；網站有改版、搬家、網址結構調整或大量內容更新時，再額外做一次完整檢查。

## Google Search Console 教學 FAQ，設定後常見疑問一次看

**GSC 設定完成後多久會有資料？**

驗證通過不代表立刻就會有完整成效資料。一般來說，Search Console 需要先累積搜尋曝光、點擊與索引資料；GA4 中的 Search Console 資料也通常會在 Search Console 收集後約 48 小時才可用。若是新站、外部連結少、尚未被 Google 發現，初期資料累積會更慢。如果一週後仍完全沒有資料，建議回頭確認資源類型是否選對、網站是否能被 Google 存取，以及重要頁面是否已被索引。

**為什麼網頁已上線卻在 Google 查不到？**

常見原因包括：Google 尚未發現或檢索該頁、頁面被 noindex 或 robots.txt 阻擋、伺服器回應異常、內容被判斷為重複，或頁面品質不足以被索引。可以先用 GSC 的網址檢查工具看 Google 給的狀態說明，再依錯誤訊息調整。若頁面本身已修正，可以再送出重新索引要求；如果是大量新頁或更新頁，提交 Sitemap 會比逐頁送出更適合。

**GSC 和 GA4 的數字不一樣，是不是哪邊壞了？**

通常不是壞掉，而是兩邊計算方式本來就不同。GSC 算的是搜尋曝光、點擊、CTR 與搜尋結果端的平均排名；GA4 算的是進站後的工作階段、使用者、事件與重要事件。再加上時區、資料延遲、Cookie 與同意模式、過濾條件、維度相容性不同，數字不會完全一致。分析時應該看趨勢與相對變化，不需要硬把兩邊數字對齊。

**沒有工程師也能完成驗證嗎？**

可以，但取決於網站平台與你擁有的權限。如果是 WordPress、Wix、Shopify 等平台，多半能在後台貼上 HTML 標記、使用外掛或選擇既有 GA/GTM 驗證，不一定要改伺服器程式。真正比較需要協助的是 DNS TXT 紀錄、伺服器檔案上傳、robots.txt 或 noindex 調整。遇到這類項目時，可以把 Google 提供的驗證字串或錯誤說明交給網域商、IT 或工程師處理。

把 GSC 從「偶爾打開看一眼」變成「每週能拿來判斷下一步」的工具，是進入 SEO 的第一個門檻。完成設定、串好 GA4、養成固定看報表的習慣後，下一步可以回頭盤點網站現況，把高曝光低點擊的頁面、排名接近首頁但尚未穩定進入前段的內容列出優化清單。若希望進一步做完整的 SEO 與 AI Search 診斷，己見室也能協助從技術面、內容策略與被引用機會三個角度，把 GSC 的數據轉成可執行的優化計畫。

## 引用連結、參考連結

- [Google Search Console 說明](https://support.google.com/webmasters/answer/9128668)：用於確認 GSC 的工具定位與主要用途。
- [Search Console 網站擁有權驗證](https://support.google.com/webmasters/answer/9008080)：用於確認網域資源、網址前置字元與驗證方式。
- [Google Search Central：Sitemap 說明](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview)：用於確認 Sitemap 的功能與不保證索引的限制。
- [GA4：連結 Search Console](https://support.google.com/analytics/answer/10737381)：用於確認 GA4 串接權限、報表集與資料可用時間。
- [Search Console 成效報表](https://support.google.com/webmasters/answer/7576553)：用於確認點擊、曝光、CTR、平均排名與初步資料說明。
- [Search Console 點擊、曝光與排名計算](https://support.google.com/webmasters/answer/7042828)：用於確認平均排名不是固定排名。
- [Search Console 網址檢查工具](https://support.google.com/webmasters/answer/9012289)：用於確認要求索引不保證收錄。
- [Search Console 網頁索引報表](https://support.google.com/webmasters/answer/7440203)：用於確認 noindex、robots.txt、重複頁、404 等未索引原因。
- [Search Console Core Web Vitals 報表](https://support.google.com/webmasters/answer/9205520)：用於確認 LCP、INP、CLS 與 URL 群組說明。
