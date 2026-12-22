# NotebookLM 是什麼？從資料整理到來源查證的新手指南

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-notebooklm/) · 2026-12-07 UTC · [主題參考](../../references/tools.md)

手上有十幾份 PDF、幾週的會議紀錄、一疊研究報告，偏偏下週就要交接或開會，根本沒時間逐份讀完。NotebookLM 適合這種情況：你把選定的資料放進一個筆記本，它會根據這些資料回答問題、整理重點，並附上可以點回原文的引用。

先交代名稱：Google 在 2026 年 7 月 16 日把 NotebookLM 改名為 Gemini Notebook，官方說明仍是同一個獨立產品，舊連結與已分享的筆記本會自動轉址（[Google 官方部落格](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)、[Google Workspace Updates](https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html)）。很多人和搜尋習慣仍沿用 NotebookLM，所以接下來的內容也用這個名稱，兩個名字指的是同一個工具。

讀完之後，你會知道 NotebookLM 能處理哪些資料工作、怎麼完成第一次文件問答，以及怎麼判斷它的回答能不能直接拿來用。

## NotebookLM 是什麼？能幫你處理哪些資料工作

簡單來說，NotebookLM 是 Google 推出的 AI 研究與筆記工具。它跟一般 AI 聊天最大的差異在於回答依據：你先指定一組來源，例如 PDF、Google 文件、網頁或 YouTube 影片，它就以這些來源為基礎來理解、問答和整理內容，回答裡會附上行內引用，點下去可以看到對應的原文段落（[Gemini Notebook 說明中心](https://support.google.com/gemininotebook/answer/16164461?hl=en)）。

三種常見的使用情境：

| 使用者 | 手上的資料 | NotebookLM 可以幫忙的事 |
| --- | --- | --- |
| 學生 | 教科書章節、講義、論文 | 整理章節重點、比較不同作者的論點、做學習卡與測驗自我檢查 |
| 專案工作者 | 需求書、會議紀錄、時程表、合約 | 整理交接重點、找出各文件對同一事項的不同說法、列出待確認問題 |
| 內容工作者 | 訪談逐字稿、產業報告、競品資料 | 彙整論點、抓出可引用的段落、把資料轉成大綱或簡報草稿 |

來源引用是方便追溯的設計，不代表答案一定正確。Google 自己的說明也提醒工具可能出錯、輸出需要再檢查（[Use chat in Gemini Notebook](https://support.google.com/gemininotebook/answer/16179559?hl=en)）。實務上常見的狀況是：引用確實存在，但 AI 把兩份文件的條件混在一起，或漏掉原文的但書。所以引用的用途是幫你快速找到原文核對，核對這一步還是要自己做。

### 已經有資料要讀懂，和從零探索題目有什麼不同？

先問自己需要的是哪一種：

- **閱讀我選定的資料**：資料已經在手上，要的是理解、比較、整理。這是 NotebookLM 最擅長的工作，因為回答範圍被限制在你放進去的來源裡。
- **先替我尋找資料**：題目還很模糊，需要先找有哪些資料值得讀。可以使用 NotebookLM 的來源探索，或通用型 AI 對話與研究工具。

NotebookLM 也能聯網找資料。在來源面板選擇從網路搜尋，可以選快速研究（Fast Research）或深度研究（Deep Research），快速研究會列出候選來源與簡介，深度研究則提供研究報告及來源清單，由你決定哪些要匯入筆記本（[Google 官方來源探索說明](https://support.google.com/gemininotebook/answer/16215270?hl=en)）。來源要不要進入筆記本是你決定的，匯入之後的問答才會以它們為依據。

和其他工具怎麼分工，可以這樣看：

| 工具類型 | 適合的任務 | 回答依據 |
| --- | --- | --- |
| NotebookLM（Gemini Notebook） | 讀懂、比較、整理一組指定資料 | 以你選定的來源為主，附原文引用 |
| Gemini 通用對話 | 腦力激盪、改寫、一般問答、初步探索題目 | 模型知識加上可能的網路搜尋 |
| 其他 AI 研究工具（例如 [Perplexity](https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work)） | 從公開網路快速蒐集與彙整資訊 | 即時搜尋結果 |

Gemini 是 Google 的 AI 模型與 App 名稱，NotebookLM 則是另一個獨立產品，改名後名稱裡雖然有 Gemini，兩者還是不同的服務。Google 表示 Gemini App 裡已經可以建立和使用筆記本，並與獨立的 Gemini Notebook 同步；已分享的筆記本則不會顯示在 Gemini App 中（[Google 官方整合說明](https://support.google.com/gemininotebook/answer/17003757?hl=en)）。

## 用 NotebookLM 把來源轉成適合閱讀的成果

NotebookLM 的介面分成三個區域，各自負責一件事：

- **來源**：管理這個筆記本裡的資料，可以勾選哪些來源要納入回答。
- **對話**：針對來源提問，回答附行內引用，好的回答可以釘選成筆記保存。
- **工作室（Studio）**：把來源轉成其他形式，例如音訊摘要、心智圖、學習卡、測驗、報告、簡報與影片摘要（[建立筆記本與工作室功能](https://support.google.com/gemininotebook/answer/16206563?hl=en)）。

依目的整理，大致可以分成兩類：

| 目的 | 適合使用的功能 |
| --- | --- |
| 理解資料 | 對話問答、摘要、跨文件比較、點引用回看原文 |
| 重新呈現資料 | 音訊摘要、影片摘要、心智圖、學習卡與測驗、報告、簡報 |

可以匯入的來源格式相當廣，包括 PDF、Word、PowerPoint、純文字、Markdown、CSV、ePub、音訊檔（如 MP3、WAV）、圖片、Google 文件／簡報／試算表、網址、公開 YouTube 影片和貼上的文字。每份來源上限為 50 萬個單字（words），本機上傳檔案上限 200MB；Google 簡報最多 100 張投影片，Google 試算表最多 10 萬個 token。公開 YouTube 影片必須有字幕，匯入的是逐字稿；一般網頁網址只擷取文字，不包含圖片、內嵌影片或下一層網頁，也不支援付費牆內容（[Gemini Notebook 來源說明](https://support.google.com/gemininotebook/answer/16215270?hl=en)）。

### 摘要與跨文件問答，要先說清楚想找什麼答案

只丟一句「幫我摘要」，得到的通常是平均分配篇幅的概述，不一定是你需要的重點。比較好的提問方式，是先交代三件事：問題範圍、比較欄位、輸出格式。

以下用一組**示範用的假設專案**說明：某電商網站改版專案，筆記本裡有「需求書 v1（3 月）」、「需求書 v2（5 月）」、「5 月 12 日會議紀錄」和「上線時程表」四份文件。

比較籠統的問法：

> 幫我摘要這個專案。

比較好的問法：

> 只根據需求書 v1、v2 和 5 月 12 日會議紀錄，整理「會員登入方式、首頁版型、上線日期」三項內容。請用表格呈現，欄位為：項目、v1 內容、v2 內容、會議決議、引用來源。如果三份文件說法不一致請標出來；如果文件沒有記載，請寫「來源未記載」，不要自行推測。

第二種問法的效果比較好，因為它把範圍限定在三份文件裡，指定了要比較的欄位，也要求 AI 分開標示衝突和缺口。這樣一來，AI 比較不會把來源沒寫的內容當成事實補進去，你也能一眼看出哪些地方要回頭找人確認。

### 音訊、心智圖與學習工具各適合什麼時候用？

工作室的功能很多，選擇時看你當下要解決哪一種需求：

| 需求 | 建議功能 | 作用 |
| --- | --- | --- |
| 通勤時用聽的掌握內容 | 音訊摘要 | 以雙人對談或單人重點的方式講解來源內容 |
| 掌握概念之間的關係 | 心智圖 | 把主題、子題與關聯畫成可展開的結構圖 |
| 檢查自己是否真的讀懂 | 學習卡、測驗 | 用問答卡和題目自我測驗，找出還沒掌握的地方 |
| 需要交付給別人的成品 | 報告、簡報、影片摘要 | 把來源整理成可分享的文件或視覺化內容 |

音訊摘要目前有四種格式：深入探討（Deep Dive，預設）、簡報重點（The Brief，兩分鐘內的單人重點）、評論（The Critique）與辯論（The Debate）。長度可以選較短、預設或較長，但「較長」只支援英文。生成前也可以補充提示，指定要聚焦的主題或聽眾程度（[Generate Audio Overview](https://support.google.com/gemininotebook/answer/16212820?hl=en)）。

這些成果全部由 AI 生成。Google 也說明音訊摘要可能有內容錯誤或聲音瑕疵，所以要拿去引用或交付給別人之前，關鍵數字和結論都要回到來源核對。

## 第一次使用 NotebookLM，從一個問題開始

第一次使用時，不必急著把所有資料搬進去。建議從一個能驗證答案的小任務開始：建立筆記本、匯入相關來源、提問並核對。以下延續電商改版專案交接的示範，走一次完整流程。

### 建立筆記本，並界定這次要回答的問題

用 Google 帳號登入官方服務（目前官方入口為 notebook.google，舊網址 notebooklm.google 仍會轉址），點選建立新筆記本。公司或學校帳號需要管理員先開啟這項服務才能使用（[Gemini Notebook 說明中心](https://support.google.com/gemininotebook/answer/16164461?hl=en)）。

建立後，先用明確的問題替筆記本命名，例如「電商改版交接：確認登入方式與上線日期」，不要只寫「專案資料」。名稱寫成問題，之後打開筆記本就知道這裡要回答什麼，也比較容易判斷哪些資料該放進來。

一般來說，按專案或按問題來管理筆記本會比較清楚，但這只是管理習慣。如果兩個問題共用大部分資料，放在同一個筆記本、提問時勾選不同來源也可以。這次交接只需要釐清幾項關鍵決議，就不必把專案三年來的所有歷史文件一次搬進來。

### 匯入來源時，先分清楚版本與資料缺口

己見室小編建議先檢查來源本身：資料放得多，答案不一定更可靠。挑選來源時可以照這個順序檢查：

1. **只挑與這次問題直接相關的文件。** 能回答「登入方式」與「上線日期」的需求書、會議紀錄、時程表優先，無關的行銷素材先不放。
2. **在檔名或來源名稱標上版本與日期。** 例如「需求書_v2_2026-05_生效版」。
3. **確認工具實際讀到的範圍。** 匯入後點開來源，看看內容是否完整，掃描版 PDF 或圖片裡的表格要特別檢查文字有沒有讀進去。

常見的反例是：新舊兩版需求書一起上傳，卻沒標明哪一版生效。這時你問「登入方式是什麼」，AI 可能引用舊版內容，也可能把兩版混在一起回答，而且每一句都附有引用，看起來很可信。解決方法是在來源名稱標註版本，或在提問時直接說明「以 v2 為準，v1 僅供比對差異」。

如果發現關鍵文件根本不在手上，例如最後一次確認上線日期的會議沒有紀錄，應該先去補資料，不要期待 AI 從其他文件推敲出答案。

匯入 Google 雲端硬碟的文件需要至少檢視權限。官方說明表示雲端硬碟來源會在開啟筆記本時自動更新、每隔幾分鐘同步，也可以手動點選同步；不過 Google 文件裡的註腳與註解不會被匯入，原始檔被刪除或失去權限時，該來源就無法再使用，但仍會佔用來源數量（[Gemini Notebook 來源說明](https://support.google.com/notebooklm/answer/16215270?hl=en)）。如果遇到匯入失敗，可以先檢查檔案是否超過 200MB 或 50 萬個單字，或把掃描檔轉成可選取文字的 PDF 再上傳。

### 點開引用，確認答案是否真的回答了問題

接著實際提問並核對。示範提問：

> 以需求書 v2 為準，這次改版的會員登入方式是什麼？上線前有哪些前提條件？請附上引用，若會議紀錄與需求書說法不同請標出。

拿到回答後，把滑鼠移到引用編號上可以看到被引用的原文，點選引用則會跳到該段落的上下文（[Use chat in Gemini Notebook](https://support.google.com/gemininotebook/answer/16179559?hl=en)）。核對時檢查三件事：

| 檢查項目 | 要看什麼 | 常見問題 |
| --- | --- | --- |
| 回答是否涵蓋原文條件 | 原文的「但」「須在……之後」「僅限……」有沒有被保留 | 回答只寫結論，漏掉前提條件 |
| 引用是否支持結論 | 被引用的段落是否真的說了這件事 | 引用段落只是提到相關詞，沒有支持該結論 |
| 不同文件有無衝突 | 需求書與會議紀錄的說法是否一致 | 會議已改決議，回答仍引用需求書舊內容 |

如果來源不足以回答，可以直接追問：

> 請列出這個問題還缺少哪些資訊，以及目前哪些來源完全沒有提到。

拿到缺口清單後，補上對應文件再問一次，或把清單帶去問專案負責人。

核對過的回答可以釘選成筆記保存，表格和行內引用都會保留下來；對話紀錄只有自己看得到，不需要時可以從對話面板的選單刪除（[Use chat in Gemini Notebook](https://support.google.com/gemininotebook/answer/16179559?hl=en)）。到這一步，你手上就有一份每項結論都能點回原文的交接摘要。

## 免費版夠不夠用？先看卡住的是額度還是資料

NotebookLM 有免費方案，用 Gmail 帳號註冊就能使用標準版。要不要升級，可以從四個面向判斷：來源容量夠不夠、使用頻率會不會碰到額度、是否需要進階分享，以及組織是否需要集中管理。

各方案的筆記本與來源上限如下（[Gemini Notebook 方案說明](https://support.google.com/notebooklm/answer/16213268?hl=en)）：

| 方案 | 取得方式 | 筆記本數 | 每本來源數 |
| --- | --- | --- | --- |
| 標準版 | 免費，或符合資格的 Workspace／Workspace for Education 授權 | 100 | 50 |
| Plus | Google AI Plus（限有開放的地區） | 200 | 100 |
| Pro | Google AI Pro，或符合資格的 Workspace 授權 | 500 | 300 |
| Ultra（20 TB） | Google AI Ultra，或符合資格的 Workspace 授權 | 500 | 500 |
| Ultra（30 TB） | Google AI Ultra，或符合資格的 Workspace 授權 | 500 | 600 |

方案越高，可用的使用額度也越多。目前採依運算量計算的 AI 使用額度，每 5 小時補充，並有每週上限；提示複雜度、模型、功能與對話長度都會影響用量。在「設定 → 使用量」可以查看自己的額度與重置時間（[Google 官方使用額度說明](https://support.google.com/gemininotebook/answer/17670842?hl=en)）。企業則可以透過 Google Cloud 的 Gemini Notebook for Enterprise 等方案，由管理員統一開通。

升級前，先分清楚問題出在哪裡：

| 你遇到的狀況 | 屬於哪一種問題 | 處理方式 |
| --- | --- | --- |
| 回答混用新舊版本、引用到過時內容 | 資料品質 | 標註版本、移除或取消勾選舊來源 |
| 回答說「來源未記載」或明顯缺資訊 | 資料缺口 | 補上缺少的文件 |
| 單一筆記本需要超過 50 份來源 | 方案限制 | 先合併或精簡來源，仍不夠再考慮升級 |
| 每天頻繁使用，經常碰到額度上限 | 方案限制 | 評估 Plus 或 Pro |
| 組織需要進階分享、集中管理與資料保護 | 帳號與管理需求 | 評估 Workspace 或企業方案 |

付費方案提高的是容量與額度，無法修正缺漏或過時的來源。如果答案品質不好的原因是資料混亂，升級後問題還是一樣存在。

## 常見問題

### 上傳的資料會被拿去訓練 AI，或讓其他人看到嗎？

這要分成三件事來看。

**模型訓練**：個人帳號的資料不會用來訓練模型，除非你主動提供回饋；送出讚或倒讚等回饋時，Google 可能會審閱那次互動的完整內容，包括你的提問、上傳資料和回答。Workspace 與 Workspace for Education 帳號的上傳資料、提問和回答不會經過人工審閱，也不會用於訓練 AI 模型，即使送出回饋也一樣（[Gemini Notebook 說明中心](https://support.google.com/gemininotebook/answer/16164461?hl=en)）。所以處理敏感資料時，個人帳號最好不要對該筆記本送出回饋。若改在 Gemini App 與筆記本對話，該對話另依 Gemini Apps 的活動設定與隱私政策處理（[跨 App 資料使用說明](https://support.google.com/gemininotebook/answer/17003757?hl=en)）。

**分享權限**：筆記本預設只有自己看得到。分享時可以指定「檢視者」或「編輯者」；個人帳號可以開放公開連結，Workspace Enterprise 與 Education 帳號目前不支援公開分享（[Google 官方公開分享限制](https://support.google.com/gemininotebook/answer/16212820?hl=en)）。選擇只分享對話畫面時，官方提醒這只是隱藏來源與成果，檢視者仍可能找到被隱藏的內容。個人 Gmail 帳號最多可分享給 50 位使用者（[Gemini Notebook 分享說明](https://support.google.com/gemininotebook/answer/16206563?hl=en)）。官方說明沒有提到分享筆記本會一併更改雲端硬碟原始檔的權限，分享前要記得，被分享的人可以在筆記本裡讀到來源內容。

不訓練模型不代表資料不會被處理或儲存，Google 仍會為了防範詐欺、濫用和技術問題處理資料。公司機密文件能不能上傳，應依組織的資安規定和帳號類型判斷。

### NotebookLM 能用繁體中文問答和製作音訊嗎？

三項功能可以分開確認：

- **介面**：手機 App 支援繁體中文介面（[App Store 台灣頁面](https://apps.apple.com/tw/app/gemini-notebook/id6737527615)）。
- **音訊摘要**：支援超過 80 種語言，清單中包含繁體中文（台灣）。預設使用 Google 帳戶的偏好語言，生成時也可以在選項中改選語言（[語音摘要說明（繁體中文）](https://support.google.com/gemininotebook/answer/16212820?hl=zh-Hant)）。要注意的是，較長版本和互動模式目前只支援英文。
- **文字問答**：可以直接用繁體中文提問。輸出語言預設跟隨帳戶偏好語言；如果來源是英文、回答卻想要繁體中文，在提問時寫明「請用繁體中文回答」最直接，也可以到「設定 → 輸出語言」調整（[Google 官方輸出語言說明](https://support.google.com/gemininotebook/answer/16261963?hl=en)）。

### 手機也能用嗎？沒有網路時可以做哪些事？

可以。Gemini Notebook 有 Android 與 iPhone／iPad 版 App，iOS 版可在台灣 App Store 下載，需要 iOS 17.0 或 iPadOS 17.0 以上（[App Store 台灣頁面](https://apps.apple.com/tw/app/gemini-notebook/id6737527615)）。手機版支援的國家與功能可能和網頁版不同，部分工作室功能在 App 上會有限制（[Google 官方行動版說明](https://support.google.com/gemininotebook/answer/16296687?hl=en)）。

離線時能做的主要是聽音訊摘要：App 支援背景播放和[下載音訊後離線收聽](https://support.google.com/gemininotebook/answer/16296687?hl=en)，適合在通勤前先在有網路時準備好。提問、匯入來源和生成新成果都需要連線，整套服務並不能離線使用。

## 參考資料

- [Google：NotebookLM 更名公告](https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)
- [Google：產品、帳號與資料保護](https://support.google.com/gemininotebook/answer/16164461?hl=en)
- [Google：來源對話與引用](https://support.google.com/gemininotebook/answer/16179559?hl=en)
- [Google：來源格式與研究探索](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- [Google：筆記本、工作室與私人分享](https://support.google.com/gemininotebook/answer/16206563?hl=en)
- [Google：音訊摘要](https://support.google.com/gemininotebook/answer/16212820?hl=en)
- [Google：方案與筆記本容量](https://support.google.com/gemininotebook/answer/16213268?hl=en)
- [Google：AI 使用額度](https://support.google.com/gemininotebook/answer/17670842?hl=en)
- [Google：Gemini App 筆記本整合](https://support.google.com/gemininotebook/answer/17003757?hl=en)
- [Google：輸出語言](https://support.google.com/gemininotebook/answer/16261963?hl=en)
- [Google：行動版功能](https://support.google.com/gemininotebook/answer/16296687?hl=en)
- [App Store 台灣：Gemini Notebook](https://apps.apple.com/tw/app/gemini-notebook/id6737527615)
- [Perplexity：運作方式](https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。
