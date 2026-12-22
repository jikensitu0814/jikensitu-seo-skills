# user-agent 是什麼？從查詢、解析到爬蟲應用的 5 個實用重點

[己見室原文](https://jikensitu.com/digital-marketing/what-is-user-agent/) · 2026-12-15 UTC · [主題參考](../../references/technical.md)

打開開發者工具或線上工具，看到一長串混著「Mozilla」、「Chrome」、「Windows NT」的字母，第一次看的人很容易愣住——這到底是什麼語法？又為什麼網站需要這串字？不論是想查自己用的瀏覽器版本、想知道為什麼手機看到的網站和電腦不一樣，或是在寫爬蟲時不確定該怎麼設定請求標頭，問題的核心通常都會回到 user-agent。這篇文章會用一個範例字串、三個查詢步驟與實際應用情境，帶你從「看懂」走到「會用」，順便提醒幾個使用上常被忽略的限制。

## user-agent 到底在告訴網站什麼？先把這串身分資訊看懂

User-Agent 是 HTTP 請求標頭，用來傳送瀏覽器或其他用戶端程式的自我描述。字串可能包含應用程式名稱、作業系統或版本等資訊。部分瀏覽器會簡化作業系統版本、裝置型號和瀏覽器次版本等細節，因此適合從這串文字讀取用戶端回報的大致資訊，確認實際裝置型號或使用者身分則需要其他資料。[MDN 的 User-Agent 標頭說明](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent)

要查自己的瀏覽器，在開發者工具的 Console 輸入 `navigator.userAgent` 並按 Enter，就能看到瀏覽器回報的字串。想核對某次 HTTP 請求帶的值，可以在 Network 分頁重新整理網頁，點選重新載入時送出的文件請求，再到 Headers → Request Headers 找 User-Agent。[MDN 的 Navigator.userAgent 說明](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgent)、[Chrome DevTools 的請求標頭說明](https://developer.chrome.com/docs/devtools/network/reference#headers)

舉一個常見的 Chrome 桌機 user-agent 範例：

“ `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36` “

把這串拆開來看，大致包含幾個訊息：

- `Mozilla/5.0`：歷史相容字串，現在幾乎所有瀏覽器都會帶，不代表真的是 Firefox。
- `Windows NT 10.0; Win64; x64`：作業系統與架構，這裡指 Windows 10/11 的 64 位元版本。
- `AppleWebKit/537.36 (KHTML, like Gecko)`：渲染引擎標示，源自早期 Safari 的相容寫法。
- `Chrome/124.0.0.0`：真正的瀏覽器品牌與版本。
- `Safari/537.36`：再次為了相容性而保留的 Safari 標記。

簡單來說，這串字並不是單純的「我是 Chrome」，而是一張帶著歷史包袱、由多個欄位拼成的識別資訊。看似冗長，是因為這些欄位是為了讓老網站也能正確判讀新瀏覽器。

## 怎麼查自己的 user-agent？3 步驟看懂瀏覽器字串

想知道自己現在用的瀏覽器送出什麼 user-agent，其實不需要寫程式，只要善用線上工具、瀏覽器內建的開發者工具或請求標頭檢視就能完成。下面三個步驟會依序帶你查詢、拆解，再進一步比對人類瀏覽器、搜尋引擎爬蟲與程式工具的差異，讓你能用同一套方法快速分辨流量身分。

### Step 1 先查出目前瀏覽器送出的 user-agent

最快的方式是打開任意「what is my user agent」類的線上查詢頁，或直接在瀏覽器網址列輸入 `about:` 系列的偵錯頁面。如果你想看實際的 HTTP 標頭，可以按 F12 打開開發者工具，切到「Network（網路）」分頁，重新整理頁面後點任一筆請求，在 Request Headers 區塊就會看到 `User-Agent` 欄位。要留意的是，同一台裝置在 Chrome、Safari、Edge，甚至是 LINE、Facebook 內建的瀏覽器，或開啟模擬手機模式時，送出的字串都不一樣，不能只看一次就斷定「我的 user-agent 是什麼」。

### Step 2 拆解瀏覽器、系統與裝置資訊，不要被長字串嚇到

拿到字串後，可以從關鍵字下手，先抓品牌與版本，再對應系統與裝置。以下用一個簡化對照幫助理解：

| 看到關鍵字 | 通常代表 |
| --- | --- |
| Chrome / Edg / Firefox / Safari | 瀏覽器品牌與版本 |
| Windows NT / Macintosh / X11 | 桌機作業系統 |
| Android / iPhone / iPad | 行動裝置與系統 |
| Mobile / Tablet | 裝置類型提示 |
| AppleWebKit / Gecko | 渲染引擎 |

由於 user-agent 帶著二十多年的相容包袱，很多欄位的字面意義和你直覺想像的不同，看起來不直覺是正常現象，只要抓住「品牌＋版本＋系統」三個重點就能讀出八成資訊。

### Step 3 比較一般瀏覽器、爬蟲與工具的 user-agent 差異

從字串特徵也能初步辨識請求是誰送的：

- **一般瀏覽器**：字串長、欄位多，會帶完整作業系統、渲染引擎、品牌版本。
- **搜尋引擎爬蟲**：通常較精簡，會包含明確識別字，例如 `Googlebot`、`bingbot`，並附上官方說明網址。
- **程式庫或工具**：例如 `python-requests/2.x`、`curl/8.x`、`Java/17`，幾乎只有版本與用途。

對網站管理者來說，這是判斷流量來源的第一個線索，但 user-agent 可以被自由竄改，所以建議搭配 IP 反查、行為模式與伺服器日誌一起判斷，不能單看字串就下結論。

## user-agent 可以拿來做什麼？開發、測試、爬蟲都會用到

user-agent 看起來只是文字欄位，實際上是前後端、SEO 與資料抓取都會接觸的訊號。從工程師、SEO 到爬蟲開發者，使用情境差異不小，下面用一張表整理常見任務、做法與要注意的地方。

| 情境 | 怎麼用 | 注意事項 |
| --- | --- | --- |
| 切換行動版／桌機版 | 後端依 user-agent 偵測裝置，回傳對應模板或樣式 | 建議以 RWD 為主，user-agent 只當輔助，避免過度依賴 |
| 跨瀏覽器測試 | 透過開發者工具或自動化測試工具切換 user-agent，模擬不同瀏覽器 | 模擬只改字串，渲染引擎仍是原本的，無法完全替代真機測試 |
| 分析伺服器日誌 | 從 access log 統計 user-agent，分辨真人流量與爬蟲 | 部分機器人會偽裝成 Chrome，需搭配 IP 與行為判斷 |
| 設定 SEO 爬蟲規則 | 在 robots.txt 針對 `Googlebot`、`bingbot` 等指定規則 | 名稱與大小寫要符合官方文件，避免誤封正規爬蟲 |
| 撰寫爬蟲程式 | 在 requests、Scrapy 等工具的 headers 設定合理 user-agent | 若使用預設字串容易被擋，但偽裝過頭也可能違反對方使用條款 |
| 行銷數據與廣告 | GA4、廣告平台會用 user-agent 推測裝置類型與系統版本 | 隱私保護下，字串資訊愈來愈精簡，部分維度需改用 Client Hints 補上 |

對 SEO 來說，user-agent 還有一個常被忽略的價值，就是檢查「網站對 Googlebot 是不是回傳和真人一樣的內容」。如果你的網站在做動態渲染或地區重導，建議定期用模擬 Googlebot 的方式檢查回傳結果，避免發生隱形的「Cloaking」風險。

## user-agent 不是萬能 使用時最容易踩到的 4 個誤區

user-agent 雖然方便，但它先天就不是設計來做「身份驗證」的，過度依賴會踩到不少坑。

- **可以被任意偽造**：瀏覽器擴充功能、爬蟲程式、自動化測試工具，都能在一行設定裡改寫整串 user-agent。用它擋廣告、擋爬蟲、擋特定地區，多半擋不了真有意圖的人。
- **格式沒有統一規範**：不同瀏覽器、App 內建瀏覽器與舊版裝置的字串長度、欄位順序差異很大，用正則表達式硬解很容易在新版本上線時出錯。
- **隱私保護下資訊愈來愈少**：Chrome、Edge 等 Chromium 系列瀏覽器已在推動 User-Agent Reduction，逐步把細節版本、平台版本縮短，目的是降低指紋追蹤風險。如果你的判斷邏輯仰賴小版號，未來只會愈來愈不準。
- **過度依賴會做錯判斷**：例如只看 user-agent 就決定要不要載入某個 JS 功能，遇到新瀏覽器或內嵌瀏覽器很容易整段壞掉；正確做法是搭配「功能偵測（feature detection）」一起判斷。

現代的替代方向是 **User-Agent Client Hints**，伺服器可以透過 `Sec-CH-UA`、`Sec-CH-UA-Mobile`、`Sec-CH-UA-Platform` 等標頭，分別取得品牌、行動裝置與作業系統資訊，並且預設只回傳「低熵」內容，需要更細節才額外請求。實務上建議把 Client Hints 當成主力，user-agent 字串保留為相容方案。Firefox 與 Safari 目前尚未實作 Client Hints，所以兩種寫法短期內仍要並存。

## FAQ user-agent 常見問題

**Q1：user-agent 可以自己修改嗎？會不會違法？** 可以，瀏覽器內建的開發者工具、Edge/Chrome 的「裝置模式」或像 User-Agent Switcher 這類擴充功能，都能改寫送出的字串。本身屬於用戶端設定，並不違法；但若用來繞過授權、爬取明確禁止抓取的網站、或違反服務條款，仍可能衍生法律與民事責任，務必依目的判斷。

**Q2：Chrome 的「User-Agent Switcher」是什麼？適合誰用？** 這類擴充功能可以快速把 Chrome 偽裝成 iPhone Safari、Android Chrome、Googlebot 等身分，常見於前端開發者測試 RWD、SEO 工程師檢查網站是否對爬蟲回傳不同內容。一般使用者通常用不到，反而可能讓部分網站功能顯示異常。

**Q3：寫爬蟲時 user-agent 一定要設定嗎？** 通常會強烈建議設定。許多網站會擋掉預設的 `python-requests` 或 `curl` 字串，留下合理的 user-agent 並附上聯絡資訊或專案說明，比較容易被站方信任；但仍要遵守 robots.txt、控制請求頻率，並尊重對方的使用條款。

**Q4：修改 user-agent 會影響 Google 怎麼看我的網站嗎？** 你在自己瀏覽器上改 user-agent 不會直接影響 SEO，但如果你的伺服器是根據 user-agent 對 Googlebot 回傳不同內容，就可能被視為 Cloaking，影響收錄與排名。建議用「正常使用者看到的內容」當基準，再針對效能與結構去優化。

—

把 user-agent 看懂之後，下一步可以做的，是回頭盤點自己的網站：log 裡有沒有大量可疑爬蟲？行動版與桌機版的判斷邏輯，是不是還停留在 user-agent 硬比對？有沒有針對 Googlebot 做過抓取結果檢查？這些都是 SEO 與技術優化常見的切入點。如果想更全面地檢視網站在搜尋與 AI 回答場景中的可見度，**己見室 JiKenSitu** 也可以協助從技術 SEO、伺服器日誌到內容策略一起盤點，把這些零散的訊號整合成可執行的優化清單。

## 引用連結、參考連結

- [MDN：User-Agent header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/User-Agent)：用於驗證 User-Agent HTTP header 的定義、格式與用途。
- [Google Search Central：Google crawlers and fetchers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers)：用於驗證 Googlebot 與 Google 搜尋相關爬蟲 user-agent 說明。
