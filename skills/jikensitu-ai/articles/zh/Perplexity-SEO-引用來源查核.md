# Perplexity SEO 怎麼做？查出回答引用哪一頁，再決定官網該改哪一段

[己見室原文](https://jikensitu.com/seo-knowledge/perplexity-seo-citation-audit/) · 2026-12-06 UTC · [主題參考](../../references/ai-search.md)

在 Perplexity 問一題產品比較，如果回答提到自家品牌，點開引註卻連到經銷商去年的方案，該改哪一頁？可以逐句核對引註，找出來源中支持這句話的段落，再判斷官網要先處理爬蟲存取、改寫條款，還是請第三方更新內容。這套固定問題、逐句核對、再次重測的做法，可以用一份試算表完成，並將結果交給內容、技術與業務團隊討論。

## 用固定問題查一次 Perplexity，留下可重測的回答

簡單來說，Perplexity SEO 是讓網站內容能被 Perplexity 讀到、在回答中被正確引用，並讓讀者願意點進網站的一系列優化。實際觀測時要把它拆成三層，因為每一層要查的資料不同：

| 觀測層次 | 看的是什麼 | 主要檢查資料 |
| --- | --- | --- |
| 可被檢索 | Perplexity 的爬蟲能否讀到公開頁面 | HTTP 狀態、robots.txt、CDN/WAF 紀錄、伺服器日誌中的 PerplexityBot |
| 回答呈現引註 | 回答的句末標記或來源清單是否列出本站網址 | 回答畫面、引註網址、對應原文段落 |
| 訪客實際點入 | 讀者是否點進網站並留下工作階段 | GA4 的工作階段來源/媒介、到達網頁 |

頁面能被讀到，不一定會出現在回答裡；回答引用了本站，讀者也可能只看答案就離開。三層分開記錄，後面才看得出問題卡在哪一層。

### 把問題寫成讀者會打的原句

問題清單要用讀者實際會輸入的完整句子，不用關鍵字片段。以辦公設備租賃為例，可以這樣設計：

- 非品牌問題：「小工作室租印表機，月印量少要看哪些合約條件？」
- 非品牌問題：「印表機租賃的最低租期通常多久，提前解約怎麼算？」
- 品牌指名問題：「○○品牌的印表機租賃方案包含到府維修嗎？」

非品牌問題反映讀者還在比較時品牌能不能被提到，品牌指名問題則檢查 Perplexity 描述自家條件時用了哪個來源。兩類分開統計，重測時就能看出是哪一組有變化，也能避免題型占比的改變影響整體比較。

### 固定執行條件，並保存完整回答

每一題都要在相同條件下執行，重測時才比得出差異：

1. 使用同一種提問語言，並在帳號的 Preferences 確認偏好回答語言。它和介面顯示語言是兩個選項，重測時應沿用相同設定。[Perplexity 帳號設定](https://www.perplexity.ai/help-center/en/articles/10352990-account-settings)
2. 固定帳號、網路所在地區與介面(網頁版、桌面 App 或手機 App)。
3. 固定搜尋模式。若測一般搜尋，就整批選 Search，並記下帳號方案與模型選項。符合方案條件時，系統會自動使用 Pro Search，達到用量限制後可能改用基本搜尋。要測報告型的 Deep Research，另開一組紀錄。[Perplexity 搜尋模式說明](https://www.perplexity.ai/help-center/en/articles/10352903-what-is-pro-search)
4. 每題開新對話，避免前一題的上下文影響後一題的來源。
5. 記下執行日期、問題原句、完整回答文字，並截圖或保存分享連結，日後才能回看當時的引註位置。

## 點開引用網址，對照回答中的那一句話

以辦公設備租賃為例，假設回答說「最低租期 12 個月，且包含到府維修」。點開這句話旁的引用網址，找到經銷商的原文「租期最短 12 個月起」。這一句能支持租期。到府維修要另找寫明維修條件的段落。

若它和官網談的是同一方案，而現行條款已改為 6 個月，讀者得到的答案就已過期。先確認方案與生效日期，再請通路窗口更新舊頁。

延伸閱讀｜[Perplexity 操作與回答來源查證](https://jikensitu.com/seo-knowledge/what-is-perplexity/)

## 從核對結果決定先修存取、改寫段落或更新來源

核對引用後，可以依看到的情況決定先改哪裡。

| 觀測結果 | 先處理的方向 | 檢查重點 |
| --- | --- | --- |
| 本站目標頁在這批回答中都未出現 | 先查能否存取 | 核對 HTTP 狀態、可讀文字、robots.txt 與 CDN 紀錄，能讀取時再比對回答採用的資料 |
| 本站被引用，但匹配度為僅支持部分或找不到依據 | 核對段落 | 確認條件、對象與例外是否完整，只有說明缺漏或易混淆時才改寫 |
| 回答引用第三方頁面，且內容過期或錯誤 | 更新來源 | 兩頁的更新日期、方案版本、誰有權修改 |

### 公開頁讀不到：先查狀態碼、文字與爬蟲規則

先確認未登入的讀者能打開目標網址，最終頁面回傳 HTTP 200，且顯示現行方案，而非登入畫面或錯誤頁。如果主要條款只放在圖片裡，或要操作才能載入，可把價格、對象與條件也放進公開頁面的 HTML 文字。遇到 403 或 503 時，記下時間與網址，再對照伺服器及 CDN 紀錄排查。

Perplexity 用兩種不同的 user agent 存取網頁，日誌中的名稱可以協助辨認請求用途。[Perplexity 爬蟲文件](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)

- PerplexityBot 用於在搜尋結果中呈現並連結網站，不用於蒐集基礎模型訓練內容。官方建議在 robots.txt 允許搜尋爬蟲讀取要公開的頁面，並核對請求的來源 IP。[PerplexityBot 官方 IP 清單](https://www.perplexity.ai/perplexitybot.json)
- Perplexity-User 在使用者提問時可能造訪頁面以協助回答。這類使用者觸發的請求一般會忽略 robots.txt，來源 IP 另有清單。[Perplexity-User 官方 IP 清單](https://www.perplexity.ai/perplexity-user.json)

若網站打算向 PerplexityBot 開放所有路徑，robots.txt 可以這樣寫。只開放部分頁面時，請依實際公開範圍設定。

“`User-agent: PerplexityBot
Allow: /`“

若伺服器日誌找不到請求，先確認日誌涵蓋的時間，再查 CDN 邊緣紀錄。有 403 時，查明是哪條規則攔截了哪個網址。確認 WAF 誤擋後，以對應的 user agent 和該爬蟲的官方 IP 範圍共同設定規則，再查同一路徑的後續回應。PerplexityBot 成功取得頁面，可以證明該次存取成功。Perplexity-User 的紀錄則用來辨認使用者觸發的存取。[Perplexity 防火牆設定](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)

延伸閱讀｜[robots.txt 的爬取規則與檢查方法](https://jikensitu.com/seo-knowledge/robotstxt-introduction/)

### 頁面讀得到但條件模糊：把問題、對象與例外寫在一起

頁面能被讀取、回答卻只對上一半，可以先查條件是否分散在不同區塊。例如租期寫在方案卡片，提前解約的費用藏在頁尾條款。把適用方案、最低租期與提前解約的計費方式放在同一段，並連到完整條款。重測時，逐項核對回答中的租期與費用是否符合該方案。

### 引錯的內容來自第三方：比對版本再分工

回答引用經銷商、比價網站或舊新聞稿時，先看兩邊寫的是不是同一個方案，再比對生效日期。如果官網也留著舊條款，先把現行條件和生效日寫清楚。

如果官網已經更新，就把新版條款發給通路窗口。下次問同一題時，點開那個經銷商網址，看讀者看到的租期是否已經改為 6 個月。

## 同一組問題再測，怎麼算本站被引用幾次？

改動上線後，記下改了哪一頁、哪一段、上線日期，再用第一輪的語言、地區、介面與搜尋模式，開新對話逐題重測。

以回答為單位計算：同一個回答引用本站三頁，仍只算一次。正文有引註和僅在下方來源清單出現分開記錄。逾時、錯誤或沒有回答的題目另列。

例如某一輪 20 題有 18 題取得回答，其中 4 個回答含本站引用，引用率就是 4 ÷ 18 ≈ 22%。非品牌與品牌指名問題各算一次。

例如同一個回答原本引用本站的產品介紹，也引用經銷商的舊條款。重測後，條款的引註換成官網現行版本，這一題前後都算一次本站引用，但讀者看到的條件已更新。兩輪之間模型和頁面都可能變動，單次回測只能描述觀察到的差異。

## 常見問題

### 查到本站引用，為什麼 GA4 看不到對應的造訪？

回答顯示本站連結時，讀者可能看完就離開。即使有點擊，GA4 也要收到可辨認的來源資訊，才能把該次工作階段歸到 Perplexity。缺少可辨認的來源時，報表可能顯示 (direct) / (none)。若缺少 session_start 事件，工作階段來源/媒介可能顯示 (not set)，並在預設管道群組中歸入 Unassigned。[GA4 直接流量](https://support.google.com/analytics/answer/15258820)、[GA4 未設定值](https://support.google.com/analytics/answer/13504892)

試算表記錄每輪含本站引用的回答數與被引用網址，GA4 則以「工作階段來源/媒介」篩選 perplexity 相關來源，看同期記錄到的工作階段數與到達網頁。兩邊可以比較趨勢，例如被引用的網址是否也出現在到達網頁清單。測試只涵蓋固定問題，GA4 則彙整網站可辨認的實際造訪，資料無法逐筆對回某次回答。[GA4 流量來源維度](https://support.google.com/analytics/answer/11080067)

### 試算表何時值得換成 Perplexity 引用監測工具？

如果需要定時測多個市場或語言、讓多人覆核同一份原始回答，或要快速比對幾個月來的歷史引文，人工截圖與複製貼上的成本就會明顯升高，這時評估工具比較有意義。

試用時拿同一批問題同時跑工具與人工流程，確認工具能匯出回答原文、引文網址、執行日期與執行環境(語言、地區、模式)，再估算每輪能省下多少手工作業。要特別留意工具實際使用的查詢方式，有些透過 API 取得回答，與一般使用者在網頁介面看到的來源未必相同。把這項條件記在紀錄裡，API 結果與介面結果分開比較，不混在同一個引用率中計算。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Perplexity 帳號設定](https://www.perplexity.ai/help-center/en/articles/10352990-account-settings)
- [Perplexity Pro Search](https://www.perplexity.ai/help-center/en/articles/10352903-what-is-pro-search)
- [Perplexity 爬蟲文件](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)
- [PerplexityBot IP](https://www.perplexity.ai/perplexitybot.json)
- [Perplexity-User IP](https://www.perplexity.ai/perplexity-user.json)
- [GA4 流量來源維度](https://support.google.com/analytics/answer/11080067)
- [GA4 直接流量](https://support.google.com/analytics/answer/15258820)
- [GA4 未設定值](https://support.google.com/analytics/answer/13504892)
