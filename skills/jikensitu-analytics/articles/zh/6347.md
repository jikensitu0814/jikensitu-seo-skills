# GA4 ChatGPT 流量怎麼查？從進站第一頁追到表單詢問

[己見室原文](https://jikensitu.com/seo-knowledge/track-chatgpt-traffic-in-ga4/) · 2026-12-06 UTC · [主題參考](../../references/analytics.md)

月底整理報表時，主管常一次問兩件事：「上個月 ChatGPT 帶來幾次造訪？這些人有填表嗎？」造訪數和詢問數要從同一批工作階段算出來。工作階段(session)指使用者一次造訪網站期間的連續互動。如果造訪數用來源報表抓，詢問數改看全站事件總數，兩個數字的範圍就對不上。讀完後，你能在 GA4 篩出 ChatGPT 帶來的工作階段，找到訪客進站的第一頁，再算出其中有多少工作階段真的送出表單，整理成每個月都能沿用的月報。

## 在流量開發報表找出 ChatGPT 帶來的工作階段

這個問題用 GA4 的「流量開發」報表就能回答。操作前先確認資源與日期：左上角要切到正式站的 GA4 資源，測試站或舊資源的數字不能併進月報。日期設成月報期間，例如 2026/11/1–2026/11/30。

1. 進入「報表 > 獲客 > 流量開發」。若左側沒有這張報表，可請資源編輯者將它加入導覽選單。[Google Analytics：流量開發報表](https://support.google.com/analytics/answer/12923437?hl=zh-Hant)。
2. 點表格左上的主要維度選單，改成「工作階段來源/媒介」。這個維度按工作階段歸因。同一個人曾從 ChatGPT 進站，之後直接回訪，若仍在回溯期內且 ChatGPT 是最近可辨識的非直接來源，這次回訪也可能算在 ChatGPT 名下。[Google Analytics：獲取新客與流量開發](https://support.google.com/analytics/answer/14731736?hl=zh-Hant)。
3. 在表格搜尋框分別查 `chatgpt` 和 `chat.openai.com`，記下實際出現的來源值，再清空搜尋框。
4. 點報表上方的「新增篩選器」，選「包含」和「工作階段來源」，在維度值選取剛確認的網域，例如 `chatgpt.com`。若也有 `chat.openai.com`，在同一條件一併勾選，月報寫明包含哪些來源。
5. 套用後讀取「工作階段」欄的總計，這就是 GA4 本期歸給這些 ChatGPT 來源的工作階段數。

同一個 `chatgpt.com` 可能搭配不同媒介。以下是月報中可能看到的組合。

| 來源/媒介 | 形成原因 | 月報處理 |
| --- | --- | --- |
| chatgpt.com / ai-assistant | 參照網址符合 GA4 的 AI 助理清單，媒介自動設為 ai-assistant | 計入 |
| chatgpt.com / referral | 這筆流量記為一般參照連結，查歷史期間時也可留意此列 | 計入 |
| chatgpt.com / (not set) | GA4 有來源值但缺少媒介值，可檢查連結是否只有 `utm_source` | 計入 |

Google 的預設管道定義列出「AI 助理」管道，規則是媒介完全符合 `ai-assistant`。參照網址比對到 AI 助理清單時，媒介會設為 `ai-assistant`，廣告活動設為 `(ai-assistant)`。這個管道包含 ChatGPT、Gemini、DeepSeek、Copilot、Grok 等來源。Google 搜尋中的 AI 摘要和 AI 模式另計。[Google Analytics：預設管道群組](https://support.google.com/analytics/answer/9756891?hl=zh-Hant)。

月報直接拿「AI 助理」管道的總數，會把 Gemini、Copilot 等其他助手一起算進去。若想看這個管道內的組成，可將主要維度設為「工作階段預設管道群組」，加入「工作階段來源/媒介」作為次要維度，再看「AI 助理」的各列。要統計所有可辨識的 ChatGPT 來源，回到上一個步驟用來源篩選，才能涵蓋 referral 和 (not set) 等其他媒介。

延伸閱讀｜[GA4 流量開發與獲取新客報表的差別](https://jikensitu.com/seo-knowledge/ga4_tutorial/)

## 用到達網頁找出 ChatGPT 訪客先看了哪一頁

到達網頁(Landing page)是一次工作階段中第一個網頁瀏覽的路徑，可以看出歸因給 ChatGPT 的工作階段從哪些頁面開始。

在 GA4 的「到達網頁」報表，選和上一節相同的日期，以「工作階段來源」篩選上一步確認的 ChatGPT 來源，再按工作階段數排序。前幾列就是這批訪客最常從哪一頁進站。[GA4 到達網頁報表](https://support.google.com/analytics/answer/12931766?hl=zh-Hant)

### 進階操作：用探索保留每月要比較的頁面

1. 進入「探索」，選「任意形式」。[Google Analytics：任意形式探索](https://support.google.com/analytics/answer/9327972?hl=zh-Hant)。
2. 在左欄「變數」設定和上一節相同的日期。
3. 點「維度」旁的「+」，匯入「工作階段來源」「到達網頁」和「事件名稱」。點「指標」旁的「+」，匯入「工作階段」和「事件計數」。
4. 在「設定」把「到達網頁」拖到「列」，把「工作階段」拖到「值」。
5. 在「篩選器」加入「工作階段來源」，選「完全符合」並填 `chatgpt.com`。來源值有兩個以上時，改選「符合規則運算式」並填 `^(chatgpt\.com|chat\.openai\.com)$`。
6. 點「工作階段」欄標題，由高到低排序。

完成後核對表格的工作階段總計。若和上一節的流量開發報表不同，先檢查日期和來源條件，再看探索的日期是否超出資料保留期限、是否有資料閾值提示。看到抽樣提示時，可以縮短查詢期間再比較。[Google Analytics：報表和探索的資料差異](https://support.google.com/analytics/answer/9371379?hl=zh-Hant)。

## 月報怎麼判讀有流量卻沒收到詢問的頁面？

詢問數要用一個確認可靠的事件來計算，建議選表單成功送出後才觸發的事件，例如 GA4 建議的 `generate_lead`，或你在 GTM 設定的感謝頁事件。

讀月報時先挑一個進站頁，對照同期間來自 ChatGPT 的工作階段數和成功送出表單的次數。例如某位訪客在同一次造訪中先送出報價需求，再補送一次聯絡資料，事件計數是 2，實際上只有 1 次造訪送過表單。表單送出代表有人留下聯絡方式，是否成為有效商機要靠後續業務紀錄確認。

### 進階操作：計算有送出表單的工作階段比例

若要使用 GA4 內建重要事件指標，可請資源編輯者在「管理 > 資料顯示 > 事件 > 近期事件」點選既有事件名稱旁的星號。標記從設定後生效。先前已收集的表單事件，仍可用事件名稱和事件計數檢視。[Google Analytics：將事件標示為重要事件](https://support.google.com/analytics/answer/13128484?hl=zh-Hant)。

1. 複製上一節的分頁，在篩選器加入「事件名稱」完全符合 `generate_lead`，值改成「事件計數」，得到每個到達網頁的表單送出次數。
2. 再複製一份最初只有來源篩選和工作階段數的分頁。在「變數 > 區隔」新增工作階段區隔，納入「事件名稱」完全符合 `generate_lead` 的工作階段，命名為「曾送出詢問」，並套用到這份副本。每個到達網頁的工作階段數，就是該頁進站後至少送出一次詢問的工作階段數。[Google Analytics：套用區隔和篩選器](https://support.google.com/analytics/answer/9328518?hl=zh-Hant)。
3. 用第 2 步的工作階段數，除以最初分頁同一個到達網頁的全部 ChatGPT 工作階段數，再以百分比呈現。兩個分頁應使用相同日期和來源條件。

### 同一張月報，先修追蹤還是先調內容？

某個到達網頁有 ChatGPT 流量卻沒有詢問時，依下面的順序排除，比較不會花時間改錯地方：

1. 從該頁實際送出一次表單。送出成功卻看不到事件，就先檢查追蹤，包括代碼觸發條件、感謝頁網址是否改過、表單外掛更新後事件是否失效。追蹤修好之前，該頁的詢問數不列入判讀。
2. 追蹤正常時，改以同一到達網頁、相同日期和表單事件定義，依工作階段管道群組比較自然搜尋等其他管道的詢問比例。其他管道也很少人從這頁填表，就先測試聯絡入口：手機版看不看得到表單或按鈕，按鈕文字是否說清楚下一步，表單欄位會不會太多。
3. 其他管道的詢問正常，只有 ChatGPT 的工作階段沒有詢問時，再看樣本數。只有少量 AI 工作階段時，月報同時寫出工作階段數，並列連續幾個月的資料，確認趨勢持續後再決定是否調整內容，例如讓頁面更直接回應訪客在表單或洽談中實際提到的問題，或在前段補上服務範圍和詢問方式。

表單送出代表有人留下聯絡方式，是否成為有效商機要靠後續業務紀錄確認。可以在 CRM 或業務追蹤表記下詢問日期與來源頁，月報再對照有效詢問數，避免只因送出次數增加就判定這頁表現好。

延伸閱讀｜[GA4 自訂事件設定與驗證](https://jikensitu.com/seo-knowledge/creat_ga4_event/)

## 常見問題

### 直接流量變多，有辦法認出是 ChatGPT 帶來的嗎？

已經歸到直接流量的工作階段，光靠這列資料無法逐筆還原原始來源。訪客從 ChatGPT 複製網址貼到瀏覽器，或從 App 開啟連結，若沒有參照資訊或 UTM，也沒有可沿用的非直接來源，就可能記成 `(direct) / (none)`。月報可觀察直接流量的到達網頁分布：若增加的造訪集中於 ChatGPT 常帶來的入口，可記下這個現象，來源仍列為直接流量。[Google Analytics：直接流量](https://support.google.com/analytics/answer/15258820?hl=zh-Hant)。

要補足線索，可以在表單加一個選填欄位「從哪裡得知我們」，選項包含「AI 助理(ChatGPT 等)」，由訪客自願填寫。UTM 只加在你能控制的連結上，例如自家電子報、社群貼文或合作夥伴頁面的連結。歷史的直接流量維持原分類，不回頭改寫，前後期間的數字才比較得起來。

### GA4 能查到訪客當時輸入哪一句問題嗎？

查不到。GA4 的工作階段報表能回答訪客從哪個來源進站、第一頁是哪裡、在站內做了哪些行動，看不到使用者在 ChatGPT 裡輸入的問句或得到的回答。

想研究 ChatGPT 怎麼回答你的主題，可以另外建立一份自家測試紀錄，每次記下測試的問句、日期、回答有沒有引用你的網站，以及被引用的網址。這份採樣是你自己的測試結果，月報中要和 GA4 的實際流量分開呈現。實際訪客問了什麼，只能由訪客本人自願提供，例如在表單選填欄位或業務洽談時詢問對方當初查了什麼問題。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Analytics：流量開發報表](https://support.google.com/analytics/answer/12923437?hl=zh-Hant)、[Google Analytics：獲取新客與流量開發](https://support.google.com/analytics/answer/14731736?hl=zh-Hant)、[Google Analytics：預設管道群組](https://support.google.com/analytics/answer/9756891?hl=zh-Hant)
- [Google Analytics：維度和指標](https://support.google.com/analytics/table/13948007?hl=zh-Hant)、[Google Analytics：網址參數與廣告活動](https://support.google.com/analytics/answer/10917952?hl=zh-Hant)
- [Google Analytics：任意形式探索](https://support.google.com/analytics/answer/9327972?hl=zh-Hant)、[Google Analytics：套用區隔和篩選器](https://support.google.com/analytics/answer/9328518?hl=zh-Hant)、[Google Analytics：報表和探索的資料差異](https://support.google.com/analytics/answer/9371379?hl=zh-Hant)
- [Google Analytics：建議事件 generate_lead](https://developers.google.com/analytics/devguides/collection/ga4/reference/events#generate_lead)、[Google Analytics：DebugView](https://support.google.com/analytics/answer/7201382?hl=zh-Hant)、[Google Analytics：將事件標示為重要事件](https://support.google.com/analytics/answer/13128484?hl=zh-Hant)
- [Google Analytics：重要事件歸因模式](https://support.google.com/analytics/answer/16291112?hl=zh-Hant)、[Google Analytics：直接流量](https://support.google.com/analytics/answer/15258820?hl=zh-Hant)
- [OpenAI：ChatGPT 網頁搜尋與引用](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt)
