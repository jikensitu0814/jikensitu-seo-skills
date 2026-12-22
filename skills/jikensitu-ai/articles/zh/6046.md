# DeepSeek 是什麼？功能、使用方式與資料隱私一次看懂

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-deepseek/) · 2026-12-07 UTC · [主題參考](../../references/tools.md)

很多人第一次想試 DeepSeek，會同時看到聊天網站、App、API、V4、R1，還有「開源免費」這類說法，很難分辨自己用的是哪一個。這些名稱分別指公司、模型和聊天服務，三者對功能、費用和隱私的影響都不同。分清這三層，就能判斷 DeepSeek 能做哪些工作、該從哪個入口開始，以及使用前要先確認的資料去向。

## deepseek 是什麼？先分清公司、模型與聊天服務

DeepSeek 是中國杭州的 AI 公司「深度求索」（杭州深度求索人工智能基礎技術研究有限公司）使用的品牌，2023 年成立，創辦人梁文鋒也是量化基金幻方量化的創辦人。公司的主要工作是開發大型語言模型（LLM），也就是能理解和產生文字的 AI 模型，並用這些模型提供聊天服務和開發者 API。（來源：[DeepSeek 官方模型頁](https://huggingface.co/deepseek-ai)、[中央社：梁文鋒與幻方量化](https://www.cna.com.tw/news/acn/202501280111.aspx)）

平常說的「DeepSeek」可能指下面三件事，最好分開理解：

| 層次 | 指的是什麼 | 讀者會接觸到的形式 |
| --- | --- | --- |
| 公司品牌 | 深度求索這家公司 | 官網、隱私政策、服務條款 |
| 模型 | 公司訓練出來的語言模型，例如 V3、R1、V4 系列 | API 的模型名稱、Hugging Face 上的權重檔 |
| 聊天服務 | 官方網頁版與 App | 在對話框打字、上傳檔案 |

模型會一直更新。DeepSeek-V3 在 2024 年 12 月推出，定位是通用任務；DeepSeek-R1 在 2025 年 1 月推出，主打先思考再回答的推理能力。後來公司推出同時支援思考和不思考模式的模型，經過 V3.1、V3.2，到 2026 年 4 月推出 V4-Pro 與 V4-Flash。截至 2026 年 10 月，官方 API 提供的是 DeepSeek-V4.1-Flash-1017（模型名稱 `deepseek-flash`）和 DeepSeek-V4-Pro-0813（`deepseek-v4-pro`）。舊的 `deepseek-chat`、`deepseek-reasoner` 原本對應 V3 和 R1 路線，官方已在 2026 年 4 月公告這兩個名稱的停用時程。因此閱讀 R1 的評測時，要核對它使用的是 2025 年 1 月初版、後續更新版，或其他模型，不能直接視為目前 API 的表現。（來源：[DeepSeek API 更新紀錄](https://api-docs.deepseek.com/updates/)）

### 開放權重與低成本，實際代表什麼？

「開放權重」是指 DeepSeek 把部分模型的參數檔放上 Hugging Face，任何人都能下載。不過「能下載」、「怎麼部署」和「能怎麼用」是三個不同的問題：

- **可取得權重**：例如 DeepSeek-V4-Pro 的權重和程式碼採 MIT 授權公開，條件相對寬鬆，商業使用也在授權範圍內。（來源：[Hugging Face DeepSeek-V4-Pro 模型頁](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)）
- **部署方式**：下載後要有足夠的 GPU 和推論環境才跑得起來，這部分是自己出錢、自己維護。
- **使用授權**：每個模型的授權要看各自的模型頁。透過第三方平台使用時，還要多看該平台自己的條款。

DeepSeek 常被說「便宜又有效率」，主要原因之一是混合專家（Mixture-of-Experts，MoE）架構。簡單來說，模型裡有很多組專家，每次處理文字只叫用其中一部分，不用每次啟用全部參數。以官方公開數字為例：

| 模型版本 | 總參數 | 每個 token 啟用參數 | 來源 |
| --- | --- | --- | --- |
| DeepSeek-V3（2024 年 12 月） | 6,710 億 | 370 億 | [V3 技術報告](https://arxiv.org/abs/2412.19437) |
| DeepSeek-V4-Pro（2026 年 4 月預覽版） | 1.6 兆 | 490 億 | [Hugging Face 模型頁](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) |

坊間流傳的「DeepSeek 只花 560 萬美元」出自 V3 技術報告。報告的算法是：正式訓練用了 278.8 萬 H800 GPU 小時，假設每小時 2 美元，得出約 557.6 萬美元。報告也寫明，這個數字不包含先前的研究和消融實驗，所以不能當成研發總成本。至於 API 費用，是使用者呼叫官方服務時依 token 計價付的錢；自架成本則是自己的硬體、電費和人力。這三種成本互不相同，不能拿來直接比較。（來源：[V3 技術報告](https://arxiv.org/html/2412.19437v2)）

## DeepSeek 能協助哪些工作，與 ChatGPT 怎麼選？

DeepSeek 可以協助處理文字整理、摘要與翻譯、程式協作，以及需要多步驟推理的問題。實務上可以依下表安排輸入內容，並預先知道哪些地方需要人工確認：

| 用途 | 你提供的資料 | 可期待的輸出 | 仍需人工確認 |
| --- | --- | --- | --- |
| 文字整理 | 會議紀錄、零散筆記 | 分段、條列、標題建議 | 有沒有漏掉重點、語氣是否合適 |
| 摘要與翻譯 | 公開文章、外文文件 | 重點摘要、中譯稿 | 專有名詞、數字、原意是否被改寫 |
| 程式協作 | 錯誤訊息、片段程式碼 | 除錯方向、範例程式 | 實際執行結果、安全性、相依套件版本 |
| 多步驟推理 | 數學題、規劃問題 | 推理過程與結論 | 前提是否正確、每一步算式 |

如果你在 DeepSeek 和 ChatGPT 之間猶豫，可以依自己的需求條件判斷，不必找一個總排名。以下依功能、部署方式與計費條件比較：

| 比較條件 | DeepSeek（官方網頁／App、V4 系列 API） | ChatGPT（OpenAI 網頁／App 各方案） |
| --- | --- | --- |
| 外部工具整合 | API 支援工具呼叫、JSON 輸出，並相容 OpenAI 與 Anthropic 的介面格式，適合開發者自己串接 | 消費者方案內建應用程式整合、資料分析、專案等功能，開放程度依方案而定 |
| 輸入形式 | API 中 V4.1 Flash 支援影像理解，V4-Pro 不支援；兩者的上下文長度都是 100 萬 token | 文字、檔案、圖片與語音都在同一個介面，額度依方案而定 |
| 部署選項 | 官方雲端，或下載開放權重自行部署 | ChatGPT 服務本身不提供自行部署；OpenAI 另有可下載的 gpt-oss 模型，與 ChatGPT 分開提供 |
| 費用條件 | 網頁與 App 可直接使用；API 依 token 計費，有尖峰和離峰價 | 有 Free、Go、Plus、Pro 及企業方案，進階功能和額度隨方案提高 |

簡單來說，如果你需要可以自架的 DeepSeek 模型，或要把 DeepSeek API 串接自家系統，可以分別評估模型授權、硬體需求與 token 費率。如果你需要一個介面就能處理檔案、語音和應用程式整合，ChatGPT 的付費方案會比較省事。（來源：[DeepSeek 模型與價格](https://api-docs.deepseek.com/quick_start/pricing)、[OpenAI 說明中心：ChatGPT Go](https://help.openai.com/en/articles/11989085-what-is-chatgpt-go)、[ChatGPT 方案功能](https://chatgpt.com/pricing/)、[OpenAI 開放權重模型](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss)）

### 回答很完整，仍要確認資料從哪裡來

己見室在檢查 AI 輔助產出的內容時，會先把回答裡的資訊分成三種來源：

1. **模型自己產生的說法**：來自訓練資料的記憶，可能過時，也可能是編出來的。
2. **你提供的資料**：你貼上的文件或規格，可信度取決於原始資料。
3. **啟用搜尋後取得的外部來源**：有附網址，但仍要確認引用的頁面確實有寫那件事。

例如請 DeepSeek 整理某產品的公開資訊，或寫一篇文章草稿時，價格、上市日期、版本號、法規條文和引文都可能出錯。這些內容要逐項回到原始頁面核對。推理模式會顯示一長段思考過程，但思考寫得再長，也不代表結論正確；前提錯了，後面推得再細也是錯的。

任務需要最新資訊或可追溯來源時，例如近期產品更新、新聞或研究出處，可以開啟搜尋功能。一般的改寫、翻譯或推理題不用搜尋，答案主要取決於你提供的內容。另外，AI 寫出來的草稿是否能讓文章排名變好，要看內容有沒有回答讀者的問題、事實是否正確，Google 評估的是內容品質與實用性，使用 AI 本身不會帶來排名優勢。（來源：[Google 對 AI 生成內容的指引](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content)）

## DeepSeek 如何開始使用？依需求選擇入口

一般使用者從官方網頁或 App 登入就能直接對話。開發者要把 DeepSeek 接進自己的系統時，需要申請 API；想把模型放在自己的伺服器上，則是另一套準備工作。三種入口的適用對象如下：

| 入口 | 適合誰 | 第一步 | 營運者 |
| --- | --- | --- | --- |
| 網頁版與 App | 想試用對話功能的一般使用者 | 從 [deepseek.com](https://www.deepseek.com/) 進入對話頁面或下載 App | DeepSeek 官方 |
| API | 要串接網站、內部工具的開發者 | 到 [DeepSeek 開放平台](https://platform.deepseek.com/) 註冊並儲值 | DeepSeek 官方 |
| 自行部署 | 有 GPU 資源、要求資料不出內網的團隊 | 到 [Hugging Face 的 deepseek-ai 頁面](https://huggingface.co/deepseek-ai) 選模型、讀授權 | 自己 |

另外，[NVIDIA 的 DeepSeek 模型頁](https://build.nvidia.com/deepseek-ai/deepseek-r1)也提供模型試用及部署入口，若使用第三方託管服務，費用、條款和資料處理方式都依該平台的規定；下載後自行部署則由自己的團隊維運。

### 網頁與 App 適合先完成一次小任務

第一次使用時，可以用一個簡單的小任務熟悉介面：

1. **確認入口**：從 deepseek.com 官網點進對話頁面。下載 App 時，沿用[官方下載頁](https://www.deepseek.com/download/)提供的商店連結，並核對開發者是杭州深度求索的官方帳號，不要下載名稱相近的同名服務。
2. **登入**：依當時介面提供的方式，用手機號碼、電子郵件或第三方帳號登入。
3. **輸入不含敏感資料的任務**：例如貼上一段公開的新聞稿，請它「整理成三點摘要，每點不超過 30 字」。
4. **檢查並補充條件**：摘要漏掉重點時，直接補一句「請保留發布日期與數字」，看它怎麼修正。

介面上如果有「深度思考」或「智能搜尋」之類的選項，按任務需要開啟。數學、邏輯或程式除錯可以開思考模式；要查近期資訊或尋找原始來源時可以開搜尋。單純整理你貼上的文字，兩個都不用開。

### API 與自行部署需要另外估算成本和維護

API 和自行部署都能把 DeepSeek 接進自己的產品，但成本結構差很多：

| 項目 | API | 自行部署 |
| --- | --- | --- |
| 運作方式 | 把請求送到 DeepSeek 伺服器，回傳結果 | 在自己的機器上執行下載的模型 |
| 主要成本 | 依 token 用量計費 | 硬體、電力、維運人力 |
| 要先檢查 | 當期費率、尖離峰時段、併發限制 | 模型授權、GPU 記憶體需求、團隊維運能力 |
| 資料去向 | 送到 DeepSeek 官方雲端 | 留在自己的環境（前提是設定正確） |

依[官方模型價目](https://api-docs.deepseek.com/quick_start/pricing)，`deepseek-flash` 在尖峰時段每百萬 token 輸入（快取未命中）為 0.3 美元、輸出為 1.2 美元，離峰時段打五折。尖峰時段是週一到週五 UTC 01:00–04:00 與 06:00–10:00，換算台灣時間為 09:00–12:00 與 14:00–18:00，中國國定假日除外。估算模型月費時，可把尖峰／離峰、輸入快取命中／未命中分開計算，再加總「各類 token 數 ÷ 1,000,000 × 對應單價」；呼叫獨立 Search／Fetch API 時，還要另計每 1,000 次成功請求各 0.75 美元的費用。費用會先從贈送餘額扣，再扣儲值餘額。（來源：[DeepSeek 模型與價格](https://api-docs.deepseek.com/quick_start/pricing)）

真的有整合需求時，可以在開放平台建立 API 金鑰，再照 [DeepSeek API 官方文件](https://api-docs.deepseek.com/) 先用少量請求測試。金鑰放在環境變數或密鑰管理工具裡，不要寫進程式碼或貼到對話中。自行部署要注意，V4-Pro 這類兆級參數的模型，對硬體的要求遠高於一般工作站。權重可以免費下載，但硬體和維運的成本還是要自己負擔。

## 使用 DeepSeek 前，先確認資料會送到哪裡

己見室判斷 AI 工具的隱私風險時，會依序問三個問題：你用的是誰的服務？資料傳到哪裡？誰能存取、保存多久？同樣叫 DeepSeek，答案會因入口而不同：

| 使用方式 | 資料傳往哪裡 | 誰可以存取與保存 | 要先確認的文件 |
| --- | --- | --- | --- |
| 官方網頁、App、API | DeepSeek 伺服器 | DeepSeek 及其關係企業、服務供應商 | DeepSeek 隱私政策、服務條款 |
| 第三方託管平台 | 平台伺服器，或其轉接的上游服務 | 平台營運者及其列明的服務供應商 | 該平台的隱私政策、資料處理條款與上游供應商清單 |
| 自行部署 | 自己的機器或私有雲 | 自己的團隊 | 內部資安規範、存取權限與日誌設定 |

DeepSeek 隱私政策（2026 年 2 月 10 日更新）寫明，官方服務會收集帳號資訊、你輸入的提示詞、上傳的檔案、聊天紀錄，以及裝置型號、IP 位址等資料，並存放在中華人民共和國境內的伺服器。這些資料可能用於訓練和改善模型，政策列有拒絕將個資用於模型訓練或技術最佳化的權利，適用方式受居住地法律及例外條件影響，可寄信到 privacy@deepseek.com 提出。政策也列有透過第三方搜尋 API 分享輸入關鍵字的情境；另一方面，官方在 2026 年 10 月 17 日宣布網頁與 API 搜尋採用自家搜尋引擎，不能把每次搜尋都視為一定傳給第三方。（來源：[DeepSeek 搜尋更新公告](https://api-docs.deepseek.com/updates/)）用分享連結公開的對話，也可能被網路爬蟲讀取。（來源：[DeepSeek 隱私政策](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)）

這份政策適用於連結或引用它的 DeepSeek 服務，並明確排除開發者下游應用對終端使用者個資的處理規則。透過第三方平台使用 DeepSeek 模型時，資料要看該平台的條款；自行部署時，則是你自己負責。因此不同入口不能共用同一個隱私結論。

使用時有幾條界線：

- **個資與客戶機密**：DeepSeek 隱私政策明示不應提供敏感個資，因此病歷等資料不要上傳；身分證字號、客戶名單、未公開財報等其他敏感業務內容，也不要直接放進雲端 AI 服務。組織如有處理需求，應先確認授權、服務條款與合約是否允許，並優先去識別化。
- **組織內規**：公司或學校另有 AI 使用規範時，以內規為準。個人帳號可以登入，不代表組織允許你用它處理公務。
- **自行部署也要檢查**：確認推論環境沒有對外連線、限制誰能登入主機和呼叫模型、日誌存放位置與保存期限。斷網和開放權重能降低資料外流的機會，但設定不當仍會有風險，不等於絕對安全。

## 常見問題

### DeepSeek 在台灣可以使用嗎，哪些單位有限制？

一般民眾在台灣可以使用 DeepSeek，數發部公告未限制一般民間下載使用。公務機關則受禁用要求約束：數位發展部在 2025 年 1 月 31 日提出資安警示；行政院在 2025 年 2 月 3 日宣布公務機關全面禁用 DeepSeek AI 服務，雲端服務、App 和下載後斷網使用都在禁止範圍內，依據是行政院的「各機關對危害國家資通安全產品限制使用原則」。公立大學和研究機關因研究需要使用時，須依規定申請核准並採取管制措施。（來源：[數發部資安警示](https://moda.gov.tw/press/press-releases/15104.html)、[資通安全署禁用範圍說明](https://moda.gov.tw/ACS/press/news/press/15296.html)、[行政院說明](https://www.ey.gov.tw/Page/9277F759E41CCD91/2fe41e7e-8ac3-44b6-8d8a-379707abae1e)）

國家安全局在 2025 年 11 月公布對 5 款中國生成式 AI App 的抽測結果。當時受測的 DeepSeek App 在 15 項資安指標中有 8 項違規，國安局建議民眾避免下載具資安疑慮的應用程式。（來源：[聯合新聞網](https://udn.com/news/story/6656/9142600)）一般民間企業、私立學校還要遵守自身內規及契約；行政院另要求主管機關督導《資通安全管理法》所定關鍵基礎設施提供者及政府捐助的財團法人比照辦理，不能只視為自願採取較嚴格限制。（來源：[行政院說明](https://www.ey.gov.tw/Page/9277F759E41CCD91/2fe41e7e-8ac3-44b6-8d8a-379707abae1e)）

### 顯示服務繁忙或無法登入時，可以先檢查什麼？

可以依下面順序排查：

1. **官方服務狀態**：到 [DeepSeek 服務狀態頁](https://status.deepseek.com/) 看是否有正在處理的故障。若是官方確認的服務故障，可依狀態頁進度稍後重試；有持續作業需求時，可評估經組織允許的替代服務。
2. **網路連線**：換一個網路或關掉 VPN 再試一次，確認問題是不是出在連線。
3. **帳號與用戶端**：重新登入、清除瀏覽器快取，App 更新到最新版。
4. **依錯誤訊息查官方說明**：記下畫面上的錯誤文字；API 呼叫可對照 [DeepSeek 錯誤代碼](https://api-docs.deepseek.com/quick_start/error_codes)，網頁或 App 登入問題則依用戶端提示處理。

API 使用者另外要檢查金鑰是否有效、帳戶餘額是否足夠，以及是否超過併發限制。急著用的時候，可以評估 Hugging Face 上有提供推論端點的模型或其他雲端平台上的 DeepSeek 服務，這些都是第三方服務，要先看過它們的條款。網路上自稱「DeepSeek 鏡像站」、要你貼金鑰或上傳檔案的陌生代理站，營運者和資料去向都不明，不要把敏感資料交給它們。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [中央社：梁文鋒與幻方量化](https://www.cna.com.tw/news/acn/202501280111.aspx)
- [DeepSeek API 更新紀錄](https://api-docs.deepseek.com/updates/)
- [DeepSeek-V4-Pro 模型卡](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)
- [V3 技術報告摘要](https://arxiv.org/abs/2412.19437)
- [V3 技術報告全文](https://arxiv.org/html/2412.19437v2)
- [DeepSeek 模型與價格](https://api-docs.deepseek.com/quick_start/pricing)
- [ChatGPT Go 官方說明](https://help.openai.com/en/articles/11989085-what-is-chatgpt-go)
- [ChatGPT 方案功能](https://chatgpt.com/pricing/)
- [OpenAI gpt-oss](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss)
- [Google AI 內容指引](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content)
- [NVIDIA DeepSeek-R1](https://build.nvidia.com/deepseek-ai/deepseek-r1)
- [DeepSeek 第一個 API 請求](https://api-docs.deepseek.com/)
- [DeepSeek 隱私政策](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html)
- [數發部 2025-01-31 公告](https://moda.gov.tw/press/press-releases/15104.html)
- [資通安全署 2025-02-20 說明](https://moda.gov.tw/ACS/press/news/press/15296.html)
- [行政院 2025-02-06 說明](https://www.ey.gov.tw/Page/9277F759E41CCD91/2fe41e7e-8ac3-44b6-8d8a-379707abae1e)
- [聯合報：國安局抽測](https://udn.com/news/story/6656/9142600)
- [DeepSeek API 錯誤代碼](https://api-docs.deepseek.com/quick_start/error_codes)
