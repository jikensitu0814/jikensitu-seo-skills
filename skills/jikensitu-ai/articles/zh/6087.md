# Perplexity 是什麼？功能、操作，以及怎麼核對 AI 答案的出處

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-perplexity/) · 2026-12-07 UTC · [主題參考](../../references/tools.md)

要查一個工具的功能限制，常見的情況是：開了官方說明、社群討論和幾篇部落格，十幾個分頁的說法不太一樣，最後還得自己整理答案，再回頭確認每句話出自哪裡。Perplexity 想處理的正是這一段：它會先搜尋網路，再把結果整理成一則附編號來源的回答。

不過，回答附了引用，只代表你能找到出處，結論是否成立還要另外確認。下面從 Perplexity 的搜尋方式、第一次使用的操作、研究模式和檔案功能適合的任務，談到它和 ChatGPT、Google 怎麼分工，最後說明怎麼核對來源。

## Perplexity 是什麼？把搜尋結果整理成可追查的答案

簡單來說，Perplexity 是一套 AI 搜尋與答案整理工具。你用自然語言提問後，它會依序做四件事：理解問題、從文章、網站、期刊等來源搜尋資料、把相關重點整理成一則回答，再用編號引用標出每段內容的出處，方便你點回原文確認（[Perplexity Help Center：How does Perplexity work?](https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work)）。

舉一個假設的例子：你想知道「Google Search Console 的成效報表可以回看多久的資料」。用傳統搜尋，你要自己從搜尋結果挑頁面、逐一閱讀再整理。在 Perplexity 裡，你會先拿到一段整理好的回答，句子旁邊有 [1]、[2] 這類編號，點下去就能看到它參考了哪個頁面。

主要功能可以分成以下幾類：

| 功能 | 用途 | 使用前要知道的事 |
| --- | --- | --- |
| 一般搜尋 | 快速取得附來源的答案 | 簡短的關鍵字或完整句子都能問 |
| Pro Search | 從更多來源整理答案；付費方案可選擇進階 AI 模型 | 回答較慢，參考的來源較多；免費版每天 3 次 |
| 追問 | 在同一個對話裡繼續問 | 會保留前面的脈絡，不用重新交代背景 |
| Research（深度研究） | 多次搜尋、閱讀大量來源後產出完整報告 | 官方說明約需 2 至 4 分鐘；免費版每月 1 次 |
| 檔案上傳 | 針對 PDF、文字、程式碼、圖片、音訊、影片提問 | 單檔上限 40 MB，上傳額度依方案而不同 |
| Projects（原 Spaces） | 把同一主題的對話、檔案和指示集中管理 | 原本的 Spaces 已自動轉移成 Projects |

（資料來源：[How does Perplexity work?](https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work)、[Getting started with Perplexity](https://www.perplexity.ai/help-center/en/articles/10354975-getting-started-with-perplexity)、[File Uploads](https://www.perplexity.ai/help-center/en/articles/10354807-file-uploads)、[Perplexity Projects](https://www.perplexity.ai/en-GB/hub/products/projects)）

有兩點要先釐清。一、搜尋範圍、使用的模型和模式都會影響回答；你上傳檔案後提問，答案主要根據檔案內容，未必每次都會連網查最新資料。二、AI 在整理摘要時，可能誤讀來源、把不同條件混在一起，或引用和句子對不上，所以有引用的回答一樣可能出錯。這也是 Perplexity 把引用做成可點擊的原因，讓你能回頭檢查。

## 第一次使用 Perplexity 如何完成一個查詢

第一次使用，可以把一次查詢拆成四步：提出問題、讀回答、打開來源、追問補缺口。以下沿用「查 Google Search Console 成效報表的資料保留期間」這個假設情境。

1. **提出問題**：在首頁輸入框用一般句子提問。官方建議，需要脈絡時寫完整句子，只想快速得到答案時輸入兩三個關鍵字也可以（[Getting started with Perplexity](https://www.perplexity.ai/help-center/en/articles/10354975-getting-started-with-perplexity)）。
2. **讀回答**：先看回答有沒有直接回應你的問題，再看哪些句子有編號引用。沒有引用的句子要特別留意。
3. **打開來源**：點擊編號引用就能開啟原始頁面。在回答的三點選單裡選 Sources，可以查看來源；回答下方的 Source 按鈕則提供使用的模型、搜尋模式和來源模式（[Perplexity Help Center：What is a Session?](https://www.perplexity.ai/help-center/en/articles/10354769-what-is-a-thread)）。
4. **追問**：在同一個對話裡直接問下去。Perplexity 會沿用前面的脈絡，所以不必重寫背景。如果發現第一個問題本身寫得不好，把滑鼠移到原問題上，點編輯圖示就能修改後重新查。

登入帳號後，整串對話會保存在同一個 session 裡，問題、追問、回答和來源都在。之後要回頭核對，或用 Share 分享給同事，都不用重新查一次。未登入建立的匿名對話只保留 14 天，若要長期保存，應先登入（[What is a Session?](https://www.perplexity.ai/help-center/en/articles/10354769-what-is-a-thread)）。

### 問題要寫到什麼程度才容易得到可用答案

問題要寫到對方不必猜你想問什麼。重點在條件給得夠不夠，字數多少不是關鍵。比較這兩種問法：

| 問法 | 範例 | 可能的結果 |
| --- | --- | --- |
| 過度寬泛 | 「Search Console 有什麼限制？」 | 回答可能同時談資料保留、篩選條件、匯出列數和權限，每一項都講得很淺 |
| 有條件 | 「Google Search Console 成效報表最多能查詢多久以前的資料？請以 Google 官方說明文件為主，並說明匯出資料時是否有不同限制。」 | 對象、需要的資訊和來源範圍都清楚，比較容易得到能直接核對的答案 |

實務上，通常補這幾類條件就夠了：

- **對象**：哪個工具、哪個報表、哪個版本或地區。
- **時間**：要現行規定，還是某個年份以後的變化。
- **需要的資訊**：數字、步驟、限制，還是比較。
- **來源條件**：以官方文件為主，或排除論壇內容。
- **輸出形式**：要表格、條列，還是繁體中文。

第一輪回答範圍太大時，用追問縮小，例如：「只看成效報表，不要包含其他報表，並列出你引用的官方頁面。」提示詞寫得很長也不保證比較準，條件清楚、來源範圍明確才有幫助。每題的條件也不一樣，不必每次都套用固定模板。

### 查複雜題目時何時需要研究模式或指定文件

要不要切換模式，看三件事：任務需要幾步整理、資料來自網路還是你手上的文件、最後要產出什麼。

| 任務類型 | 適合的用法 | 需要的來源 | 常見產出 |
| --- | --- | --- | --- |
| 單一事實或規格 | 一般搜尋或 Pro Search | 少量、權威的網頁 | 一段附引用的回答 |
| 需要多步驟比較或彙整的題目 | Research（深度研究） | 大量網頁，需交叉整理 | 結構化的研究報告 |
| 針對已有的文件提問 | 上傳檔案，或放進 Projects | 你提供的 PDF、試算表、會議逐字稿等 | 摘要、重點擷取、問答 |
| 同一主題要長期反覆查 | Projects | 固定的檔案、指示與對話紀錄 | 累積在同一工作區的成果 |

Research 適合「整理某個產業的競品功能差異」這類需要多次搜尋再彙整的題目。官方說明它會進行數十次搜尋、閱讀數百個來源，大約 2 到 4 分鐘產出報告（[How does Perplexity work?](https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work)）。如果只是查一個數字，開 Research 反而要多花時間讀冗長的報告。

檔案上傳支援文字類檔案（含 PDF、程式碼）、圖片、音訊和影片。音訊和影片會轉成文字再分析，影片中的畫面內容不會被索引。所有檔案類型單檔上限都是 40 MB；Free、Pro、Max 方案的上傳額度按滾動的每週計算，每筆上傳大約一週後就不再佔用額度，但帳號設定裡看不到剩餘額度（[File Uploads](https://www.perplexity.ai/help-center/en/articles/10354807-file-uploads)）。

Projects 是原本的 Spaces 升級而來，可以集中放同一項工作的檔案、對話和專案指示。舊的 Spaces 已自動轉移，對話、檔案和紀錄都保留（[Perplexity Projects](https://www.perplexity.ai/en-GB/hub/products/projects)）。不同方案能放的檔案數量不同，官方方案表列出 Pro 每個 Project 最多 50 個檔案（[Which Perplexity Subscription Plan is right for you?](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you)）。

## Perplexity、ChatGPT 與 Google 該怎麼搭配

這三個工具的功能已經有不少重疊。ChatGPT 遇到需要最新資訊的問題時，可能自動搜尋，也能手動開啟，回答附行內引用和 Sources 區塊（[OpenAI Help Center：Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt)）。Google 的 AI 模式會在 AI 回答旁附上網頁連結；如果系統對 AI 回答的品質信心不足，則改為提供一組網頁連結（[Google 搜尋說明：AI 模式](https://support.google.com/websearch/answer/16011537)）。

所以與其比哪個工具最強，不如照任務決定先用哪一個：

| 任務 | 可以先用 | 原因 | 仍需補做的一步 |
| --- | --- | --- | --- |
| 取得來源與最新資料 | Perplexity | 預設以搜尋加引用的形式整理答案，方便逐句追出處 | 打開關鍵引用，確認日期與適用條件 |
| 反覆推敲或產出內容 | ChatGPT | 適合在同一對話裡改寫、擴寫、調整結構，需要時也能開搜尋 | 涉及事實的段落，回頭用來源核對 |
| 直接查找指定網頁 | Google 搜尋 | 已知網站或頁面名稱時，傳統搜尋結果和 `site:` 這類指令最直接 | 確認找到的是最新版本頁面 |

實務上常見的組合是：用 Perplexity 快速找出有哪些來源、各自說了什麼；用 Google 直接打開官方文件或指定網站確認原文；需要寫成提案、文章或簡報時，再用 ChatGPT 推敲結構和用字。不論用哪一個，OpenAI 自己也提醒，搜尋結果與引用可能不完整、過時或有錯，重要內容要打開引用頁面、確認發布或更新日期（[Searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt)）。

### 免費版是否夠用，先看哪個限制影響工作

判斷要不要升級，先看工作中實際卡在哪裡，再看功能清單。偶爾查資料、每天問幾個問題，免費版通常夠用；如果每天都要做多來源研究、常上傳文件，或常常剛查到一半就用完額度，再考慮付費方案。

可以用這幾個欄位評估：

| 評估欄位 | 要問自己的問題 | 傾向升級的情況 |
| --- | --- | --- |
| 使用頻率 | 每天需要幾次 Pro Search？ | 免費版每天 3 次常不夠用 |
| 研究需求 | 每月有幾個主題需要深度研究？ | 免費版每月 1 次 Research 明顯不足 |
| 檔案需求 | 是否常針對 PDF、報告、逐字稿提問？ | 上傳額度或 Project 檔案數成為瓶頸 |
| 實際限制 | 最近一次卡住，是額度、模型還是功能？ | 卡住的地方正好是付費方案放寬的項目 |
| 總成本 | 是否已在付費使用其他 AI 工具？ | 功能重疊時，評估是否只留一個訂閱 |

Perplexity 官方說明的個人與團隊方案如下（價格以美元標示）：

| 方案 | 價格 | Pro Search | Research | 其他重點 |
| --- | --- | --- | --- | --- |
| Free | 免費 | 每天 3 次 | 每月 1 次 | 檔案上傳有限、不含進階模型 |
| Pro | US$20／月或 US$200／年 | 每週額度（一般使用量） | 每月額度（一般使用量） | 可用進階模型、圖片與影片生成、每個 Project 最多 50 個檔案 |
| Max | US$200／月或 US$2,000／年（年繳限官網） | 每週額度（進階使用量） | 每月額度（進階使用量） | 額度最高的個人方案，可較早使用新模型 |
| Enterprise Pro | 每席 US$40／月或 US$400／年 | 每週 400 次 | 每月 50 次 | 席次管理，資料不用於 AI 訓練 |

（資料來源：[Which Perplexity Subscription Plan is right for you?](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you)、[Using the Connector for Slack](https://www.perplexity.ai/help-center/en/articles/12167980-using-the-connector-for-slack)）

Pro 和 Max 的額度官方只標示為「一般使用量」或「進階使用量」，沒有公布具體次數，所以無法直接換算成每天能查幾次。另外，開發者用的 API 另外計費，不包含在上面的訂閱費用裡。

企業版只有在團隊需要統一管理席次、權限與資料保存時才需要考慮。例如 Enterprise 方案的資料不會用於訓練 AI 模型，Enterprise Max 還提供 SCIM、稽核紀錄和資料保存等管理功能（[Which Perplexity Subscription Plan is right for you?](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you)）。

## 有來源連結，還要怎麼判斷答案能不能用

有引用，只代表這句話有出處可以追；結論成不成立，要等你看過原文才知道。己見室建議依這個順序核對：

1. **打開原文**：至少打開支撐關鍵結論的那幾個引用，別只看摘要。
2. **確認日期**：看頁面的發布或更新時間，判斷資料是否還是現行版本。
3. **確認適用條件**：地區、方案、產品版本、適用對象是否和你的問題一致。
4. **核對是否真正支持敘述**：在原文裡找到對應的句子或數據，確認 AI 沒有擴大解讀、漏掉前提或把兩個來源拼在一起。

以下兩個假設例子，示範引用存在但結論不成立的情況：

- **假設例子一：舊方案頁**。你問某工具「現在的免費方案每天能用幾次」，回答引用了一個兩年前的方案說明頁。引用是真的，頁面也確實寫了那個數字，但方案改過之後，這個數字已經不適用。
- **假設例子二：只描述相關現象的來源**。你問「AI 摘要是否讓所有網站流量下降」，回答引用了一篇文章，內容只提到部分網站觀察到點擊率下降。來源談的是部分案例，回答卻寫成普遍結論，等於用相關現象支撐一個更大的主張。

一個回答附了很多引用，也不代表已經完成獨立驗證。這些引用可能全都在轉述同一份資料，下一段會談到這種情況。

### 多個網站說法一致時，先追到最初資料

好幾個網站說法相同，可能只是它們都引用同一個源頭。一個常見的轉載鏈長這樣（假設情境）：

> 某研究機構發布一份調查報告 → 一家媒體寫成新聞 → 三篇部落格引用這則新聞 → AI 回答引用了其中四個頁面

畫面上看起來有四個來源，實際上只有一份證據。如果原報告的樣本只涵蓋特定產業或地區，四個轉載頁面也都繼承同樣的限制。

遇到這種情況，可以這樣處理：

- **追原始發布者**：從轉載頁面找到最早發布資料的機構或作者。
- **看資料方法**：確認樣本、調查期間和定義，判斷是否適用你的情境。
- **看更新時間**：確認原始資料有沒有新版本。
- **決定是否需要獨立資料**：結論會影響預算或策略時，再找一份不同來源、不同方法的資料交叉比對。

如果怎麼找都找不到原始資料，就把這個結論記為「尚未證實」，寫報告或做決策時也保留這層不確定性，不要因為很多網站都這樣說，就改寫成肯定句。

## 常見問題

### Perplexity 可以用繁體中文提問和回答嗎

可以。直接用繁體中文提問就行，也可以在帳號設定的 Preferences 裡指定 AI 的回答語言，介面語言則另有選單可以調整（[Perplexity Help Center：Account & Settings](https://www.perplexity.ai/help-center/en/articles/10352990-account-settings)）。如果需要台灣用詞，可以在問題裡加一句「請用繁體中文與台灣用語回答」。不過，回答是中文，不代表來源來自台灣，也不代表內容適用台灣的法規或市場；查在地資訊時，最好在問題裡寫明地區。

### 手機上也能使用 Perplexity 嗎

可以。手機瀏覽器可以直接開啟網頁版；iPhone 和 iPad 用 Safari 需要 iOS／iPadOS 17 以上（[Supported Browsers for Perplexity Web App](https://www.perplexity.ai/help-center/en/articles/11502647-supported-browsers-for-perplexity-web-app)）。也可以安裝官方 App：iOS 版在 App Store 的名稱是「Perplexity: AI Agent & Search」，需要 iOS／iPadOS 18.0 以上（[App Store](https://apps.apple.com/us/app/perplexity-ai-agent-search/id1668000334)）；Android 版可從 [Google Play](https://play.google.com/store/apps/details?hl=en_US&id=ai.perplexity.app.android) 安裝，確認開發者顯示為 PerplexityAI，不要從第三方 APK 網站下載。電腦則有 Windows 與 Mac 桌面版（[Get started with the desktop apps](https://www.perplexity.ai/help-center/en/articles/19800002-get-started)）。

### 可以把公司文件直接上傳嗎

技術上可以，但上傳前要先確認公司允許、方案條款符合需求。幾個會影響判斷的官方設定如下：

- **AI 訓練設定**：Free、Pro、Max 帳號預設開啟 AI Data Retention，可以在帳號設定的 Preferences 關閉；關閉後只對之後的資料生效，先前已收集的訓練資料無法透過退出設定刪除（[Data Collection at Perplexity](https://www.perplexity.ai/help-center/en/articles/11564572-data-collection-at-perplexity)）。
- **檔案保存期間**：在對話中上傳的檔案保存 30 天，Enterprise Pro 為 7 天；放在 Projects 裡的檔案會保留到你刪除為止（[Security and Privacy with File Uploads](https://www.perplexity.ai/help-center/en/articles/10354810-security-and-privacy-with-file-uploads)）。
- **企業方案**：Enterprise 方案的資料不會用於訓練 AI 模型。

付費訂閱不等於任何資料都能放心上傳。含個資、客戶資料或機密的文件，應依公司資安政策決定能不能上傳，必要時先去識別化，或改用公司核准的企業方案。

## 引用連結、參考連結

- [How does Perplexity work?](https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work)
- [Which Perplexity Subscription Plan is right for you?](https://www.perplexity.ai/help-center/en/articles/11187416-which-perplexity-subscription-plan-is-right-for-you)
- [File Uploads](https://www.perplexity.ai/help-center/en/articles/10354807-file-uploads)
- [What is a Session?](https://www.perplexity.ai/help-center/en/articles/10354769-what-is-a-thread)
- [Perplexity Projects](https://www.perplexity.ai/en-GB/hub/products/projects)
- [Data Collection at Perplexity](https://www.perplexity.ai/help-center/en/articles/11564572-data-collection-at-perplexity)
- [Security and Privacy with File Uploads](https://www.perplexity.ai/help-center/en/articles/10354810-security-and-privacy-with-file-uploads)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。
