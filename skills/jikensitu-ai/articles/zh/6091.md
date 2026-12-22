# prompts 中文是什麼？提示詞的意思、寫法與可直接套用的範例

[己見室原文](https://jikensitu.com/seo-knowledge/prompt-meaning/) · 2026-12-07 UTC · [主題參考](../../references/tools.md)

在 ChatGPT、Gemini 或其他 AI 工具的教學裡，常會看到 prompts、prompt 或「AI 指令」這幾個詞。很多人第一次看到時不確定它的中文意思，也不知道怎麼把想完成的工作清楚告訴 AI。在 AI 文字對話的語境裡，prompt 通常譯為**提示詞**、**提示語**或**指令**，指的是你輸入給 AI、說明要它產出什麼的文字，prompts 就是它的複數。

下面依序說明三件事：怎麼依語境分辨 prompts 的中文意思、怎麼用中文寫出 AI 看得懂的提示詞，以及 AI 回答不合用時該從哪裡修改。內容只需要你會打字和描述工作，不需要先懂模型的專業術語。

## prompts 的中文意思要看語境

prompts 當名詞時是 prompt 的複數，但在英文句子裡，prompts 也可能是動詞「促使」的第三人稱單數，所以要看它在句子裡的位置和詞性。prompt 當形容詞時是「迅速的、及時的」，但形容詞不會加 s，看到 prompts 時可以先排除這個意思。

| 語境 | 常見中文 | 自寫例句 |
| --- | --- | --- |
| AI 工具（名詞） | 提示詞、提示語、指令 | I saved a few prompts for summarizing reports.（我存了幾組用來摘要報告的提示詞。） |
| 寫作課、練習題（名詞） | 寫作題目、引導語 | The teacher gave us three writing prompts.（老師給了我們三個寫作題目。） |
| 戲劇（名詞） | 提詞 | The actor forgot his line and needed a prompt.（演員忘詞，需要有人提詞。） |
| 動詞 | 促使、引發 | The error message prompts users to update the app.（錯誤訊息會提醒使用者更新 App。） |
| 形容詞（不加 s） | 迅速的、及時的 | Thank you for your prompt reply.（謝謝你的即時回覆。） |

Oxford Learner's Dictionary 的名詞詞條同時收錄了「提醒演員台詞的提詞」與「給 AI 程式、說明你希望它產出什麼的指令」兩種意思；Dictionary.com 則把對機器學習模型下指令的動詞用法，描述為透過指示、問題、範例或背景資料來要求特定產出。（資料來源：[Oxford Learner's Dictionaries](https://www.oxfordlearnersdictionaries.com/us/definition/english/prompt_3)、[Dictionary.com](https://www.dictionary.com/browse/prompt)）

從這個定義可以看出，AI 的 prompt 可以包含任務要求、背景資料、範例與輸出格式，長度不限於一個關鍵字。輸入「會議紀錄」四個字，AI 只能猜你要做什麼；寫成「根據下面這份會議紀錄，整理出結論和待辦事項」，它才知道該完成哪項工作。

## prompts 中文要怎麼寫，AI 才知道你要完成什麼？

寫中文提示詞可以分成四個動作：選定任務、補足受眾與資料、指定輸出形式、寫出限制與驗收條件。Google Workspace 的提示詞建議也提到，要用自然語言、清楚簡潔、提供背景，並把複雜任務拆成不同的提示詞。（資料來源：[Google Workspace 說明中心](https://support.google.com/a/users/answer/14200040)）

**動作一：選定一項明確任務**

- 必要條件：用一個動詞說清楚要 AI 做什麼，例如摘要、改寫、比較、解釋、列出。一次只放一項主要任務。
- 完成確認：把提示詞的第一句單獨念出來，如果別人聽完能說出要交付什麼成果，任務就夠明確。

**動作二：補足受眾與必要資料**

- 必要條件：說明成果要給誰看、用在什麼場合，並附上 AI 需要依據的原始資料。資料用引號或分隔線包起來，和指令分開。
- 完成確認：檢查 AI 需要的資訊是否都在提示詞裡。你知道但沒寫出來的背景，例如「這位客戶上週已經抱怨過一次」，若未曾在對話、記憶或可用資料來源提供，AI 就無法可靠得知。

**動作三：指定輸出形式與語言**

- 必要條件：寫明要條列、表格還是段落，大約多長，使用繁體中文和台灣用語。只寫出真的會影響使用的格式要求。
- 完成確認：想像拿到結果後要貼到哪裡（Email、簡報、Notion），確認你指定的格式能直接用。

**動作四：寫出限制和驗收條件**

- 必要條件：說明不能做的事，例如只能根據提供的資料、不要補上數字或日期、資料沒提到就標示「未提及」。驗收條件是你之後用來判斷結果合不合格的標準。
- 完成確認：驗收條件要能逐項打勾，例如「每個待辦事項都能在原文找到出處」。「寫得好一點」沒辦法逐項檢查，不能當作驗收條件。

下面是一個可以填空的中文提示詞骨架，方括號換成你的內容就能使用：

“`
請根據下方資料，完成［一項具體任務，例如：整理成三點摘要］。

用途與讀者：成果會給［對象］看，用在［情境］。

資料：

---

［貼上原始資料］

---

輸出要求：使用繁體中文與台灣常用詞，以［條列／表格／段落］呈現，長度約［範圍］。

限制：

- 只根據上方資料回答，不要自行補上資料中沒有的數字、日期、人名或結論。
- 資料不足以判斷的地方，直接標示「資料未提及」。

完成後，請另外列出你無法從資料確認的地方。
“`

角色設定（例如「你是資深編輯」）可以改變回答的角度和語氣，適合在立場確實會影響內容時加入，例如要從財務主管的角度檢視一份提案。不過，單靠角色設定不會補上缺少的資料，也不能保證答案正確，事實還是要回頭對照原始資料。（資料來源：[Claude Docs：提示詞最佳實務](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)、[Claude Docs：降低幻覺](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)）

## 用中文提示詞完成摘要、改寫與學習任務

以下三組範例都是示範用的原創內容，資料和對象都是虛構的，可以直接換成你自己的資料。每組都會列出原本的模糊需求、修改後的提示詞，以及拿到結果後怎麼檢查。

### 把會議紀錄整理成重點與待辦

**模糊需求：**「幫我整理這份會議紀錄。」

這句話沒有說明要整理成什麼樣子，AI 可能會改寫成一段流暢的摘要，把待辦事項混在裡面。

**修改後的提示詞：**

“`
請根據下方會議紀錄，整理出兩個部分：

1. 會議做出的結論（條列）
2. 待辦事項（表格：事項／負責人／期限）

規則：

- 只整理紀錄中明確出現的內容。
- 紀錄沒寫負責人或期限時，該欄填「未提及」，不要從上下文推測。
- 如果紀錄中沒有任何結論或待辦，直接說明「本次紀錄未出現」，不要硬湊。

會議紀錄：

---

［貼上會議紀錄］

---

“`

最後一條規則有它的用處：有些會議本來就只是在交換資訊，沒有做決定。如果要求 AI 一定要填滿表格，它可能會把「討論過」寫成「已決定」。

**完成確認：** 把表格中的每一列對回原始紀錄，確認事項真的有人提出，負責人和期限也有人明確說過。表格排得整齊只代表格式正確，內容對不對要回原文核對。

### 改寫給客戶看的文字，保留原本的事實

**模糊需求：**「幫我把這段改得專業一點。」

「專業一點」沒有說明要給誰看，AI 可能會加入「我們承諾」「保證準時」這類原文沒有的說法。

**示範用的虛構原文：**

> 那個網站改版的東西我們這邊延了，設計稿要到 11/15 才會出，因為你們上次給的 logo 檔案解析度不夠，要重給。上線時間會跟著往後，確定再說。

**修改後的提示詞：**

“`
請把下方訊息改寫成要寄給客戶窗口的 Email 段落。

對象：客戶的行銷負責人，和我們合作中，語氣要禮貌、清楚，不需要過度客套。

必須保留的事實：

- 設計稿延後到 11/15 提供
- 原因是先前提供的 logo 檔解析度不足，需要客戶重新提供
- 上線時間會跟著延後，確切日期尚未確定

限制：不要新增原文沒有的承諾、補償、優惠或確切上線日期。

原文：

---

［貼上原文］

---

“`

**完成確認：** 先核對三項事實是否都在、日期有沒有被改，以及「上線日期尚未確定」有沒有被改寫成具體日期。接著從客戶的角度讀一次，確認他看得出自己下一步要做什麼，也就是重新提供 logo 檔。文字華不華麗是最後才考慮的事。

### 請 AI 解釋新概念，再確認你是否理解

**模糊需求：**「什麼是 canonical 標籤？」

這樣問可能會得到一段偏教科書式的說明，看完可能還是不知道自己的網站要不要處理。

**修改後的提示詞：**

“`
我是剛開始接觸 SEO 的網站編輯，看得懂基本 HTML，但不熟技術名詞。

請用白話解釋 canonical 標籤：

1. 先用一兩句話說明它是什麼、用來解決什麼問題。
2. 舉一個電商或部落格網站會遇到的具體例子。
3. 如果你用了比喻，請說明這個比喻在哪些地方不準確。
4. 最後出一題情境題讓我自己判斷，先不要附答案。

“`

最後一步可以幫你確認自己是真的理解，還是只是覺得解釋聽起來很順。回答情境題之後，可以把答案貼回去，請 AI 指出判斷錯在哪一個條件。

**完成確認：** 檢查例子是否符合定義的適用條件，例如 canonical 用在內容相同或高度相似的網址之間，而且它是給搜尋引擎的建議訊號，搜尋引擎不一定照做。涉及搜尋引擎實際運作的部分，請以 Google 官方文件為準。AI 的解釋越流暢，越容易讓人跳過這一步。（資料來源：[Google Search Central：如何指定標準網址](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls?hl=zh-tw)）

## AI 回答不合用時，先判斷該改哪一部分

AI 的回答不合用時，先拿你原本寫的驗收條件逐條對照，找出是哪一條沒過，再決定要改提示詞還是補資料。不先定位就整段重寫，常常會改掉原本有效的部分，也不知道是哪個修改發揮了作用。

| 問題類型 | 常見表現 | 先改哪裡 |
| --- | --- | --- |
| 格式不符 | 要表格卻給段落、長度差很多 | 把格式要求寫得更具體，或附一小段格式範例 |
| 任務範圍太大 | 每一點都只寫一句、重點分散 | 把不同性質的任務拆開，一次處理一項 |
| 缺少必要內容 | 答案通用、套到哪裡都成立 | 補上受眾、用途或原始資料 |
| 包含未證實主張 | 出現原始資料沒有的數字、日期或結論 | 補充來源，或要求資料不足時標示未知 |

修改時一次只調整一個關鍵條件，再用同一份資料重跑一次，比較兩次結果的差異。例如會議摘要漏掉了待辦事項，就只補上「待辦事項請另外列成表格」，其他文字不動。這樣較容易比較這項修改的影響；由於 AI 輸出可能變動，若要判斷改善是否穩定，應固定工具、模型與資料，讓修改前後的版本各測試多次。

同一組提示詞換到不同的 AI 工具或模型版本，結果也可能不同。OpenAI 的官方文件也說明，模型的輸出並非固定不變，所以提示詞的寫法需要搭配反覆測試和調整。（資料來源：[OpenAI Prompt engineering 指南](https://developers.openai.com/api/docs/guides/prompt-engineering)）

### 答案太空泛時，先補一個必要條件

答案空泛，通常是因為少了受眾、用途、依據或交付格式其中一項。以前面的客戶 Email 為例，如果只寫「改寫成給客戶的 Email」，AI 可能會寫出一封適合任何延期情況的公版信。這時可以先判斷少了哪一項：

- 缺依據：沒有列出必須保留的事實，AI 就只能寫得很籠統。補上「必須保留：11/15、logo 解析度不足、上線日未定」。
- 缺受眾：不知道對方是窗口還是老闆，語氣就只能取中間值。補上「對象是合作中的行銷負責人」。
- 缺用途：不知道這段文字是要通知還是要對方行動。補上「希望對方本週重新提供 logo 檔」。

補完一個條件後重跑，結果仍然空泛才補下一個。提示詞寫得越長不一定越好，如果裡面同時寫了「簡短」和「詳細說明每個原因」，或放了和任務無關的公司沿革，AI 反而要猜哪一句比較重要。先刪掉互相矛盾的要求和無關的背景，常常比繼續加字更有效。

拆成多輪對話適合用在性質不同的任務，例如先整理會議紀錄，再根據整理結果寫客戶 Email。同一項任務的格式、語氣和限制，放在同一則提示詞裡就可以。

### 答案看起來很確定時，先確認資料是否足夠

措辭很肯定，不代表內容有根據。AI 可能用很篤定的語氣寫出一個日期或統計數字，但你提供的資料裡根本沒有。檢查時可以依序確認：

- 數字、日期、人名是否都能在你提供的原始資料中找到。
- 如果 AI 引用了外部來源，打開連結確認來源存在，內容也確實支持這句話。
- 涉及時效的資訊，例如法規、價格或產品功能，確認資料的發布或更新日期。

單寫「請保證正確」，無法確保 AI 已查證內容。資料不夠時，可以補上原始來源；工具支援搜尋或資料檢索時，明確要求查找並引用來源，否則在限制中寫明「無法從資料確認的內容請標示未知」，讓缺口直接顯示出來。（資料來源：[Claude Docs：降低幻覺](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)）

要貼外部資料給 AI 之前，先確認這份資料可以分享給這個工具，並刪除和任務無關的個資或內部敏感資訊，例如客戶的電話、合約金額。醫療、法律、財務這類高風險內容，或是會很快變動的資訊，最後仍要回到權威來源確認。

## 常見問題

### 一定要把中文提示詞翻成英文嗎？

不一定。選擇提示詞語言時，可以看你能用哪種語言把需求說清楚、原始資料是什麼語言，以及成果要用什麼語言輸出。如果要產出的是台灣讀者看的繁體中文內容，可以直接用繁體中文寫提示詞，並寫明「使用台灣常用詞」，再檢查結果是否符合用語習慣。例如 [Gemini 官方支援語言](https://support.google.com/gemini/answer/14579026?hl=en)包含繁體中文。

專有名詞、程式碼或特定格式名稱，例如 canonical、JSON、Schema，保留英文原文比較不容易被誤譯。如果想知道英文提示詞在你的任務上是否表現更好，可以固定工具與模型，用同一份資料、同一項任務，讓中英文版本各跑多次，比較結果再決定。英文提示詞在程式類任務上的經驗，不一定適用於中文寫作。

### 在對話框寫「你是專家」，就成為 System Prompt 了嗎？

不會。提示詞屬於哪一種類型，取決於平台怎麼傳遞這段文字，和文字內容寫了什麼無關。

| 類型 | 由誰設定 | 怎麼傳遞 |
| --- | --- | --- |
| 使用者提示（User Prompt） | 使用工具的人 | 在對話框輸入的內容 |
| 系統提示（System Prompt） | 開發者或平台 | 透過平台專用欄位或 API 參數隨請求傳給模型 |

以 Anthropic 的文件為例，系統提示是透過 API 的 `system` 參數設定；OpenAI 的文件則說明，使用者訊息的優先順序排在開發者訊息之後。在一般聊天框輸入「你是專家」，仍然是使用者訊息，它可以影響回答的角度和語氣，但不會因此取得系統層級的權限。（資料來源：[Claude Docs：提示詞最佳實務](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)、[OpenAI Prompt engineering 指南](https://developers.openai.com/api/docs/guides/prompt-engineering)）

### Prompt Engineering 中文是什麼，需要會寫程式嗎？

Prompt Engineering 常譯為**提示工程**。OpenAI 將它定義為撰寫有效指令、讓模型能穩定產出符合需求內容的過程，實務上包括設計提示詞、測試輸出、調整條件，以及檢查結果是否符合驗收標準。（資料來源：[OpenAI Prompt engineering 指南](https://developers.openai.com/api/docs/guides/prompt-engineering)）

日常使用 AI 處理摘要、改寫、學習時，練習提示詞不需要會寫程式，前面提到的四個動作和修正方法都能直接在對話框裡做。如果要大量自動化測試提示詞，或把 AI 接進自家產品、網站流程，才比較可能需要程式能力。Prompt 工程師的實際工作內容依公司和職務而不同，有些偏內容與流程設計，有些偏技術整合與評估。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Oxford Learner’s Dictionaries：prompt noun](https://www.oxfordlearnersdictionaries.com/us/definition/english/prompt_3)
- [Oxford Learner’s Dictionaries：prompt verb](https://www.oxfordlearnersdictionaries.com/us/definition/english/prompt_1)
- [Oxford Learner’s Dictionaries：prompt adjective](https://www.oxfordlearnersdictionaries.com/us/definition/english/prompt_2)
- [Dictionary.com：prompt](https://www.dictionary.com/browse/prompt)
- [Google Workspace：Tips to write prompts for Gemini](https://support.google.com/a/users/answer/14200040)
- [Google Search Central：如何指定標準網址](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls?hl=zh-tw)
- [OpenAI：Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [Claude：Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Claude：Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [Google：Gemini mobile app availability](https://support.google.com/gemini/answer/14579026?hl=en)
