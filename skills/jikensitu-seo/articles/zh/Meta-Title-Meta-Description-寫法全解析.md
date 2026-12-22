# Meta Title / Meta Description 寫法全解析，5步驟寫出更想被點擊的搜尋結果

[己見室原文](https://jikensitu.com/seo-knowledge/meta-title-meta-description/) · 2026-12-21 UTC · [主題參考](../../references/seo.md)

明明每個頁面都認真寫了標題與摘要，上線後打開 Google 搜尋，顯示出來的內容卻和自己寫的不一樣。你也可能在 Search Console 看到曝光增加，點擊率卻停在低點。遇到這類狀況，可以先分清楚幾個欄位各自負責什麼。Meta Description 是放在 HTML `<head>` 裡的 `<meta name="description">`，用一小段文字說明這一頁的內容，供 Google 產生搜尋結果摘要時參考。Meta Title 是同樣位於 `<head>` 的 `<title>`，負責說明頁面主題，也會影響瀏覽器分頁與搜尋結果中的可點擊標題。H1 則是讀者進到頁面後看到的主標題，用來確認自己找對了內容。[Google 搜尋中心：標題連結說明](https://developers.google.com/search/docs/appearance/title-link?hl=zh-tw)

搜尋結果的摘要主要從頁面內容自動產生，Google 會依每次搜尋的字詞挑出最能回應的段落。當 meta description 更能準確描述頁面時，Google 也可能採用它。同一個網址在不同查詢下因此可能出現不同摘要。寫 Meta 文案時，除了把主關鍵字與讀者能得到的資訊放進標題和描述，也要讓 H1、開頭段落與小標題清楚回答主要問題，再用 SERP 預覽與 Search Console 的查詢、曝光和點擊率資料檢查調整後的效果。[Google 搜尋中心：管理搜尋結果摘要](https://developers.google.com/search/docs/appearance/snippet?hl=zh-tw)

這篇文章會把兩個標籤的定義、任務、字數判斷、5 步驟寫作流程、修改前後範例，以及上線前常見錯誤整理成一份「寫完就能檢查」的 SEO 補帖，讓讀者知道自己的頁面文案還可以怎麼調整。

## Meta Title、Meta Description 是什麼？先看懂它們在搜尋結果扮演的角色

Meta Title 通常指網頁 `<head>` 中 `<title>` 標籤的內容，會影響瀏覽器分頁、書籤，以及 Google 搜尋結果中可點擊標題的呈現。Google 官方把搜尋結果中的可點擊標題稱為 [title link](https://developers.google.com/search/docs/appearance/title-link)，並說明系統會參考 `<title>`、頁面主標題、`<h1>`、`og:title`、頁面上醒目的文字與連到該頁的錨文字等多種來源來產生標題。

Meta Description 則是 `<meta name="description">` 的內容，常被拿來影響搜尋結果標題下方那段摘要。Google 的 [snippet 說明文件](https://developers.google.com/search/docs/appearance/snippet)指出，摘要主要會從頁面內容自動產生；當 meta description 比頁面其他內容更能準確描述該頁時，Google 也可能採用它。

簡單來說，Meta Title 負責讓使用者在滑動 SERP 時，第一眼判斷「這個頁面是不是我要找的」；Meta Description 則用一小段文字補足細節，幫助使用者判斷要不要點進來。

用店面的比喻來說，Meta Title 像是店門口的招牌，主要說明這家店賣什麼、有什麼特色，能不能在整條街裡被一眼認出；Meta Description 則像是門口那塊小黑板或菜單簡介，補充招牌沒寫完的內容，例如服務範圍、適合對象、可取得的資訊或行動指引。招牌讓人願意停下腳步，黑板讓人願意推門走進來。

實務上，Google 會依據使用者的搜尋字詞、頁面內容與搜尋結果呈現需求，決定要不要沿用你寫的版本，或另外組合一段更符合搜尋意圖的文字。所以與其把 Meta 當成填欄位，更適合把它看成「為每一個頁面設計一組搜尋結果版位的迷你廣告」：它需要同時對搜尋者和搜尋系統都說得通，也必須和頁面真正內容一致。

## Meta Title / Meta Description 怎麼寫？用5步驟完成一組可上線文案

寫 Meta 文案時，可以按照以下 5 個步驟操作，讓每一個頁面都有明確主題、清楚利益點與合理長度。

1. **確認主關鍵字**：先從關鍵字研究或 [Search Console 成效報表](https://support.google.com/webmasters/answer/7576553)中，挑出這個頁面最想爭取的一組查詢字詞。一個頁面通常聚焦一個主關鍵字，再搭配 1-2 個相關詞即可。
2. **理解搜尋意圖**：判斷這組關鍵字背後想找的是資訊、比較、購買還是操作教學，用符合意圖的語氣寫，不要拿產品頁去搶知識型查詢，也不要讓文章頁看起來像純銷售頁。
3. **放入利益點**：想清楚「使用者點進來會得到什麼」，例如完整懶人包、可下載範本、價格比較、實作流程、免費諮詢或限時活動，讓文案有具體吸引力。
4. **控制長度與位置**：主關鍵字盡量往前放，避免手機顯示時被截斷。Google 沒有規定固定字數上限，而是會依裝置寬度截斷；以繁體中文網站實務來看，Meta Title 可先抓 25-30 個中文字左右，Meta Description 可先抓 65-80 個中文字左右，再用 SERP 預覽與實際搜尋結果微調。
5. **收尾補上品牌或 CTA**：Title 結尾可以用「｜品牌名」補品牌辨識度，Description 結尾可以放「立即了解」「線上預約」「查看完整清單」等行動指引，但不要為了塞 CTA 犧牲主資訊。

舉一個修改前後的例子。修改前：「服務項目 – 我的公司」、「歡迎瀏覽我們的服務內容，包含各種項目介紹」。

修改後：「SEO 顧問服務｜排名診斷與內容策略規劃｜己見室」、「從網站健檢、關鍵字盤點到內容優化一次到位，協助品牌在 Google 與 AI 搜尋中提升曝光與被引用機會，立即預約免費諮詢」。

前者只是頁面名稱，後者則同時說明關鍵字、服務範圍、利益與行動。這類寫法不保證 Google 一定照原文顯示，但更容易讓搜尋系統與使用者理解頁面重點。

## 字數、關鍵字、Google 改寫，寫 Meta 文案時最容易踩到的3個坑

第一個坑，是把建議字數當成硬性規則。Google 實際上會依搜尋結果版面與裝置寬度截斷標題與摘要，而不是按照固定中文字數決定顯示範圍。因此「Meta Title 25-30 個中文字、Meta Description 65-80 個中文字」比較適合作為寫作與預覽時的粗略抓法，不是官方規格。更重要的是把主關鍵字、頁面主題與利益點放在前段，避免最有價值的資訊在手機畫面上被截掉。

第二個坑，是以為只要把關鍵字塞滿，Google 就會照單全收。Google 官方建議 `<title>` 應該簡潔、具描述性，並避免關鍵字堆疊與重複樣板文字；meta description 也應該清楚描述頁面，而不是一串關鍵字清單。實務上，關鍵字出現很重要，但它必須自然服務於讀者理解，而不是讓標題變成「SEO, SEO 優化, SEO 公司, SEO 顧問」這類難以閱讀的清單。

第三個坑，是忽略頁面內容本身。Google 改寫 title link 或 snippet，通常和頁面內文、主標題、使用者查詢與原本 Meta 文案的相關性有關。當頁面內容與 Meta 描述不一致、多個頁面共用同一組 Title、關鍵字堆疊嚴重、文字太籠統，或原本描述無法對應目前這筆搜尋意圖時，Google 就可能改用頁面其他文字產生搜尋結果。想降低被改寫的機率，讓 Meta 文案自然承接頁面內容與搜尋意圖。

上線前可以檢查以下項目：

- 主關鍵字是否出現在 Title 前段，且與內容一致。
- Title、Description 有沒有和其他頁面重複。
- Description 有沒有具體利益點與行動指引，而不是通用歡迎詞。
- 長度是否落在實務建議範圍，手機預覽有沒有被截掉重點。
- 是否避免堆疊多個關鍵字、全大寫、過多符號或過度情緒化用語。
- 品牌名稱是否放在合適的位置，不會擠壓主資訊。

## Meta Title / Meta Description 常見問題 FAQ

以下整理三個實務上最常被問到的問題，幫讀者快速判斷是否需要重寫、會不會影響 SEO 表現，以及不同頁型該怎麼處理。

### Meta Description 會直接影響 SEO 排名嗎？

Meta Description 不應被當成「寫好就能直接推升排名」的欄位。它真正重要的地方，是能影響搜尋結果上的資訊清楚度與點擊意願：當摘要能準確傳達頁面內容與利益，使用者更容易判斷這個結果是否值得點進來。

因此，Meta Description 的優化重點不是硬塞關鍵字，而是讓搜尋者一眼理解這個頁面能幫他什麼。可讀性、相關性、具體資訊與頁面內容一致性，通常比關鍵字密度更值得優先處理。

### 每個頁面都需要寫不同的 Meta Title 和 Description 嗎？

原則上，每個對 SEO 有意義的頁面，都應該有一組獨立的 Title 與 Description。首頁、服務頁、商品頁與部落格文章對應的搜尋意圖差異很大，共用同一組文案容易讓使用者難以判斷該點哪一頁，也不利於 Google 產生能準確代表該頁的搜尋結果。

| 頁面類型 | 撰寫重點 |
| --- | --- |
| 首頁 | 品牌定位＋主要服務或產品類別 |
| 服務頁 | 服務名稱＋主要痛點或成效 |
| 商品頁 | 商品型號＋規格或使用情境 |
| 文章頁 | 主關鍵字＋讀者能得到的資訊 |

如果網站頁面很多，沒有時間一次寫完所有 Description，可以先處理首頁、熱門頁、主要服務頁、自然流量高但 CTR 偏低的頁面，再逐步補齊長尾內容頁。

### Meta Title 最後一定要放品牌名稱嗎？

品牌名稱放在標題尾端是常見做法，例如「主要關鍵字｜品牌名」，能同時兼顧關鍵字前置與品牌辨識。但這不是硬性規定：如果字數已經接近上限，或是品牌本身尚未累積搜尋量，強行加上反而會擠壓主關鍵字與吸引點。

品牌辨識度較低時，可以優先把版位留給關鍵字與利益；品牌搜尋量逐漸成長後，再依 Search Console 的查詢、頁面、CTR 與平均排名資料調整策略。首頁與品牌型頁面通常可以更明確放品牌，文章頁與商品頁則要看搜尋意圖與版位長度取捨。

如果盤點下來，發現網站的 Meta 文案還有很多可以優化的空間，可以先從流量最大的頁面開始重寫，再搭配 Search Console 觀察曝光、CTR、平均排名與查詢變化。想進一步做整站的標題與摘要診斷，或是把 Meta 文案與 AI 搜尋可引用性一起規劃，也歡迎交給[己見室 JiKenSitu](https://jikensitu.com/) 協助梳理與執行。

## 引用連結、參考連結

- [Google Search Central：Influencing your title links in search results](https://developers.google.com/search/docs/appearance/title-link)：用於查核 title link 的產生來源、標題撰寫建議、避免關鍵字堆疊與重複樣板文字。
- [Google Search Central：Control your snippets in search results](https://developers.google.com/search/docs/appearance/snippet)：用於查核 snippet 與 meta description 的關係、摘要產生方式、長度截斷與品質建議。
- [Search Console Help：Performance report (Search results)](https://support.google.com/webmasters/answer/7576553)：用於查核 Search Console 成效報表中的曝光、點擊、CTR、平均排名與頁面/查詢資料用途。
