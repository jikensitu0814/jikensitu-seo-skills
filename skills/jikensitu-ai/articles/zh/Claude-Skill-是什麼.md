# Claude Skill 是什麼？從重複工作建立可重用 AI 流程

[己見室原文](https://jikensitu.com/seo-knowledge/claude-skill/) · 2026-12-07 UTC · [主題參考](../../references/tools.md)

每次開新對話，都要再貼一次同樣的規則、同樣的格式要求、同樣的檢查清單——這大概是多數人用 Claude 一段時間後最耗神的地方。提示詞寫得再好，也只活在那一次對話裡；換個視窗、換個專案、換個同事，整套經驗就得重來。Claude Skill 要解決的正是這個落差：把你已經驗證過的做事方法，變成 Claude 可以自己找出來、自己讀懂、自己照著做的檔案。

對經營網站、內容與數據的團隊來說，這件事的價值很直接。SEO 稽核、文章結構檢查、GSC 資料整理、內部連結盤點，這些工作本來就有固定流程與固定輸出格式，只是每次執行都靠人腦記憶與臨場提示。把它寫成 Skill，等於替團隊建立一份會自動被叫用的標準作業流程。

## Claude Skill 是什麼，和提示詞有何不同

Claude Skill（官方稱 Agent Skills）本質上是一個資料夾，核心檔案是 `SKILL.md`。檔案開頭可用兩行 `---` 之間的 YAML frontmatter 描述 Skill 的名稱與用途，下方以 Markdown 寫操作指令；Claude Code 會用 `description` 判斷是否該自動載入，未填 `name` 時可採資料夾名稱。除了 `SKILL.md`，資料夾裡還可以放參考文件、範本、表單與可執行腳本（[Claude Code Skills 文件](https://code.claude.com/docs/zh-TW/skills)）。

最關鍵的差別在於「載入方式」。一般提示詞是你主動貼上去的，貼了才存在，不貼就沒有。Skill 走的是漸進式揭露（progressive disclosure），分成三層：

| 層級 | 載入內容 | 觸發時機 |
| --- | --- | --- |
| 第一層 | 只有 `name` 與 `description` | 對話啟動時就放進系統提示，Claude 知道有這個 Skill 存在 |
| 第二層 | 完整 `SKILL.md` 內容 | Claude 判斷目前任務符合 description 描述時 |
| 第三層 | 資料夾內的參考檔、範本、腳本 | `SKILL.md` 指示需要時才逐一讀取 |

這個設計讓你可以安裝多個 Skill，而不會在一開始就載入所有詳細指令；平常先以精簡描述協助判斷，真正用到才展開內容（[Anthropic Engineering: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)）。

實務上的差異可以這樣理解：

- **一次性 prompt**：適合探索型、還沒定型的任務。例如你正在試「這篇文章的標題要怎麼改」，每次條件都不一樣。
- **Skill**：適合已經有固定判斷邏輯與輸出格式的任務。例如「拿到一份 GSC 查詢字詞匯出檔，找出曝光高但 CTR 低於同組平均的頁面，輸出成含建議的表格」。

Skill 還能封裝提示詞做不到的東西：可執行的 Python 或 Shell 腳本、固定的 CSV／Markdown 範本、以及「什麼情況下不要做」的風險界線。當任務牽涉確定性運算（例如數值加總、檔案格式轉換），交給腳本比交給模型推論穩定得多。

在 Claude Code 中，常見的儲存位置有兩種（[Claude Code Skills 文件](https://code.claude.com/docs/zh-TW/skills)）：

- `~/.claude/skills/skill-name/SKILL.md`：個人層級，所有專案都能用。
- `.claude/skills/skill-name/SKILL.md`：專案層級，隨 Git 一起進版控，團隊成員 clone 下來就有。

同名時個人層級優先於專案層級。這個規則在團隊協作時很重要；若專案 Skill 沒生效，先檢查家目錄下是否有同名版本覆蓋。

資料夾結構可以跨採用 Agent Skills 格式的環境重用，但安裝方式不同：Claude Code 讀取本機或專案的 `.claude/skills/`；Claude 網頁版則需將整個 Skill 資料夾打包成 ZIP 後，在「Customize > Skills」上傳。API 使用情境也要確認已啟用 code execution，不能只把本機資料夾當成已部署（[Claude Help Center：使用 Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)）。

## 先判斷你的工作是否值得做成 Claude Skill

不是每件事都該做成 Skill。維護成本是真實存在的，寫了沒人用、或規則過期沒更新，反而會讓 Claude 照著錯的流程跑。建議用下面四個條件逐一打勾，全部符合再動手。

**條件一：步驟是否固定？**

把這件事口述給新同事，如果你能講出明確的第一步、第二步、第三步，而且順序不太會變，它就適合 Skill。反過來，如果你的說明是「要看狀況」「視資料而定」佔多數，先別急著封裝，可能表示你自己的流程還沒收斂。

**條件二：頻率夠不夠高？**

一個月至少執行兩到三次，或團隊中有多人各自在做同一件事，才值得投入。單次任務直接寫 prompt 更快。實務上常見的狀況是：你已經為同一類任務貼過三次以上幾乎一樣的說明，那就是明確訊號。

**條件三：輸出格式是否需要一致？**

需要固定欄位、固定章節、固定命名規則的產出，特別適合 Skill，因為你可以把範本檔直接放進資料夾。像網站健檢報告、每月成效摘要、文章大綱格式，這類「格式本身就是價值」的工作，Skill 的效益最明顯。

**條件四：有沒有需要寫死的風險界線？**

有些規則不能每次靠記憶提醒，例如「不得對排名做出保證性描述」「涉及醫療、金融內容必須標註資料來源」「批次改檔前必須先列出將變動的清單並等待確認」。把這些界線寫進 Skill，它會跟著流程一起被載入，而不是等到出事才補救。

可以用這張表快速定位：

| 工作樣態 | 建議做法 |
| --- | --- |
| 每月固定跑、格式固定、規則明確 | 建立 Skill |
| 偶爾做、每次條件差很多 | 直接寫 prompt |
| 需要讀取外部即時資料（資料庫、第三方 API） | 用 MCP 連線，再搭配 Skill 教它怎麼用 |
| 整個專案都需要的背景知識（品牌調性、產品資料） | 放 Projects 知識庫或 `CLAUDE.md` |

如果四個條件只符合兩三個，折衷做法是先把流程寫成一份 Markdown 筆記自己用一個月，確認步驟穩定了再轉成 Skill。

## 建立第一個 Claude Skill 的實作流程

下面的流程以 Claude Code 為例。資料夾內容可依 Agent Skills 格式重用，但 Claude.ai 需上傳 ZIP；若使用 API，還要依 API 的 code execution 與 Skill 設定完成部署。

### 步驟一，選一個範圍夠窄的題目

第一個 Skill 不要挑「全站 SEO 稽核」這種大題。挑一個你這週真的會做、而且十五分鐘內能講完流程的任務，例如「檢查一篇文章的 H 標籤層級與關鍵字配置」。

**完成確認**：你能用一句話寫出這個 Skill 的輸入是什麼、輸出是什麼。寫不出來就再縮小範圍。

### 步驟二，建立資料夾並寫好 description

在 `.claude/skills/` 底下建立資料夾。Claude Code 的 Skill 名稱使用小寫英文、數字與連字號，最長 64 字元；資料夾名稱應清楚對應工作用途（[Claude Code Skills 文件](https://code.claude.com/docs/zh-TW/skills)）。

“`.claude/skills/
└── heading-structure-check/
├── SKILL.md
├── templates/
│ └── report-template.md
└── scripts/
└── extract_headings.py`“

`SKILL.md` 的開頭這樣寫：

“`markdown

---

name: heading-structure-check
description: 檢查文章的 H1/H2/H3 層級是否正確、標題是否包含目標關鍵字、
是否有跳階或重複標題。當使用者提供文章草稿、Markdown 檔案或網址並要求
檢查標題結構、大綱層級或 SEO 標題配置時使用。

---

“`

`description` 是整個 Skill 最重要的一行，因為它決定 Claude 會不會在對的時候把這個 Skill 叫出來。它的讀者是模型不是人類，所以必須同時寫清楚「做什麼」與「什麼時候用」，並且把使用者可能講出來的字詞（標題結構、大綱、H2、SEO 標題）直接放進去。保持精簡且具體，比背一個固定字數更重要（[Anthropic：建立自訂 Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)）。

**完成確認**：把 description 拿給不熟這個流程的同事看，他能判斷「什麼樣的請求該用它、什麼樣的不該用」。

### 步驟三，撰寫主體指令

`SKILL.md` 的內文就是流程本身。建議用這個骨架：

1. **適用情境與不適用情境**：明確寫出排除條件，例如「本 Skill 不處理已發佈頁面的抓取，需先取得 Markdown 原始內容」。
2. **執行步驟**：用編號列出，每步一個動作、一個判斷依據。
3. **輸出格式**：直接指定章節與欄位，或指向 `templates/` 裡的範本檔。
4. **風險與例外**：把不可跨越的界線寫在相關步驟旁邊，而不是全部堆在最後。

主體不需要追求越長越完整。把只在特定條件下才需要的細節拆到同資料夾的參考檔，再由主指令指向它，例如「詳細的標題字數建議請參考 `reference/heading-length.md`」；這樣能維持主流程聚焦，也符合漸進式揭露的用途（[Anthropic：建立自訂 Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)）。

**完成確認**：你照著 `SKILL.md` 手動做一次，不需要回頭補問任何問題。

### 步驟四，加入 scripts 與 templates

凡是「同樣輸入必須得到同樣輸出」的部分，交給腳本。例如從 Markdown 抽出所有標題並計算層級深度，寫成十行 Python 比讓模型逐行閱讀可靠，也省 token。在 `SKILL.md` 中明確寫出呼叫方式：

“`markdown
執行` python scripts/extract_headings.py <檔案路徑> `取得標題清單，
再依下列規則判讀結果。`“

範本檔則負責固定輸出樣貌。把報告的章節標題、表格欄位、必填欄位預先寫在 `templates/report-template.md`，指令只要說「依照範本填寫」，就能大幅降低每次產出的格式漂移。

**完成確認**：腳本能在乾淨環境單獨執行成功，不依賴你本機的特殊設定。

### 步驟五，用真實任務測試觸發

新增或修改既有 skills 目錄中的檔案後，Claude Code 會在目前工作階段偵測變動；若是工作階段開始後才新建上層 skills 目錄，則需重新啟動（[Claude Code Skills 文件](https://code.claude.com/docs/zh-TW/skills)）。測試時不要直接說「用 heading-structure-check 這個 skill」——那只驗證了檔案能讀，沒驗證觸發條件。改用你日常會講的自然語句：

- 「幫我看一下這篇草稿的標題結構有沒有問題」
- 「這篇的 H2 分配合理嗎」
- 「檢查一下大綱層級」

至少準備三到五個測試句，其中一到兩個是「不該觸發」的案例，例如「幫我改一下這段文字的語氣」，確認 Skill 不會過度攔截。

**完成確認**：該觸發的都觸發、不該觸發的沒有誤觸，且輸出符合範本格式。三項全過，這個 Skill 才算可以交給團隊使用。

## Skill、Projects、MCP 與通用指令怎麼分工

很多人卡在這裡：同一個需求，到底該寫成 Skill、丟進 Projects 知識庫、接 MCP，還是寫進 `CLAUDE.md`？用一個問題就能分流——**你要給 Claude 的是流程、知識、連線，還是偏好？**

| 機制 | 給的是什麼 | 載入時機 | 典型用途 |
| --- | --- | --- | --- |
| Skill | 做事的步驟與規則 | 任務符合 description 時動態載入 | 月報產製流程、稽核清單、固定格式輸出 |
| Projects 知識庫 | 靜態背景資料 | 該 Project 內每次對話都載入 | 品牌調性文件、產品規格、既有文章庫 |
| MCP | 對外部系統的即時連線 | 需要呼叫工具時 | 讀取 GA4、查詢資料庫、操作內部系統 |
| `CLAUDE.md` / 通用指令 | 全域偏好與硬性規範 | 永遠生效 | 回覆語言、程式碼風格、禁止事項 |

三者的關係最常被誤解的是 Skill 與 MCP。Skill 的角色是提供可重複使用的流程與判斷規則；能否讀取本機檔案、執行腳本或連到外部 API，仍取決於執行環境授予的工具與權限。要拉即時資料時可用 MCP；MCP 提供連線，Skill 則定義公司流程中該怎麼正確使用這些工具。兩者是基礎建設與操作手冊的搭配（[Claude Help Center：什麼是 Skills？](https://support.claude.com/en/articles/12512176-what-are-skills)）。

Projects 與 Skill 的分界則看「是否每次都需要」。品牌禁用詞清單這種每次都要遵守的內容，放 Projects 或 `CLAUDE.md`；只有做特定任務才需要的三十條檢查規則，放 Skill，避免無關對話也被塞滿。

實際情境對照：

- **每月 SEO 成效報告**：MCP 接 GSC／GA4 拉數據 → Skill 定義分析步驟與報告格式 → Projects 放本季目標與競品名單 → `CLAUDE.md` 設定一律用繁體中文與台灣用語。
- **網站搬家檢查**：Skill 寫入 301 對照檢查、sitemap 重送、canonical 驗證的順序與確認點；舊網址清單這類一次性資料直接附在對話中即可。
- **文章排名停滯診斷**：Skill 定義「先看曝光趨勢、再看 CTR、再看內容覆蓋度」的判讀順序，避免每次都從頭想該先查什麼。

選不定的時候有個簡單判準：如果你希望 Claude「在對的時候自動想起來」，寫 Skill；如果你希望它「永遠記得」，寫通用指令；如果它需要「去外面拿東西」，接 MCP。

## 常見問題

### 不會寫程式也能建立 Claude Skill 嗎

可以。Skill 的最低要求只有一個 `SKILL.md`，而它是純 Markdown 檔案——用任何文字編輯器都能寫。只要能把工作流程用條列寫清楚，就足以建立一個可運作的 Skill，腳本與程式碼完全是選配。

建議的入門路徑是：先把你手上那份每次都要交代一遍的說明整理成編號步驟，存成 `SKILL.md`，在 frontmatter 寫好清楚的 `name` 與 `description`。在 Claude Code 可放進 `~/.claude/skills/`；在 Claude 網頁版則將資料夾打包成 ZIP 上傳。等到流程跑順了，再考慮把重複的計算或檔案處理抽成腳本。內容、行銷、企劃類的 Skill 很多從頭到尾都是純文字，也能穩定運作（[Anthropic：建立自訂 Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)）。

如果連 YAML 格式都不確定寫對沒有，可以直接請 Claude 幫你檢查檔案語法，或請它依照你的口述流程產出第一版草稿，你再逐行修正——這是最省力的起手式。

### 為什麼 Skill 沒有被自動觸發

常見原因出在 `description`。Claude 會以可用 Skill 的名稱與描述判斷目前任務是否適用；描述若寫成「處理文章相關工作」這種含糊語句，模型無從比對；寫成「當使用者提供文章草稿並要求檢查 H1/H2/H3 層級、標題關鍵字配置時使用」，命中率通常更好（[Claude Code Skills 文件](https://code.claude.com/docs/zh-TW/skills)）。

檢查順序建議這樣走：

1. 確認 `description` 同時寫了「做什麼」與「什麼時候用」，並包含使用者實際會講的詞彙。
2. 確認 frontmatter 語法正確——`---` 標記完整、`name` 符合小寫連字號規則、沒有角括號。
3. 確認檔案路徑是 `skills/<資料夾名>/SKILL.md`，不是直接把 `.md` 丟在 skills 根目錄。
4. 確認沒有同名的個人層級 Skill 蓋過專案層級版本。
5. 用三到五句不同說法的真實任務描述重測，而不是直接點名 Skill 名稱。

若前四項都沒問題仍不觸發，通常是描述用詞與你的實際說法有落差。把你測試時用的原話，挑關鍵名詞補進 description，多半就解決了。

### Skill 要寫得越長越完整嗎

不用。沒有適用所有 Skill 的固定行數門檻；指令越長，重點越容易被稀釋，維護也更困難。先保留能完成單一工作流程的必要指令，再把條件式細節放進參考檔。

該拆分的訊號有三個：同一個 Skill 開始處理兩種明顯不同的任務、主流程已難以快速理解，或某一段細節只在特定條件下才需要。前兩種情況拆成獨立 Skill，各自寫清楚 description；第三種情況則留在同一個資料夾，改放成 `reference/` 底下的參考檔，由主體用一句話指路，讓 Claude 需要時才載入。

維護角度也一樣。Skill 會跟著你的流程演進，規則改了卻沒同步更新，比沒有 Skill 更危險。短、聚焦、單一職責的 Skill 比較容易看出哪裡過期；動輒上千行的巨型檔案，往往寫完就沒人敢動。

建議先從一個小而明確的 Skill 開始，拿真實任務逐步測試；只有在反覆出現相同計算或檔案處理時，再加腳本。這種靠真實使用長出來的版本，比一次想到底的完整版可靠得多。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Claude Code Skills 文件](https://code.claude.com/docs/zh-TW/skills)：驗證 Claude Code 的 Skills 路徑、優先順序、名稱規則與變動偵測行為。
- [Anthropic：使用 Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)：驗證 Claude 網頁版的自訂 Skill ZIP 上傳方式與 code execution 前置條件。
- [Anthropic：建立自訂 Skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)：驗證自訂 Skill 的結構、測試與安全建議。
- [Anthropic：什麼是 Skills？](https://support.claude.com/en/articles/12512176-what-are-skills)：驗證 Skills 的漸進式揭露，以及與 Projects、MCP、通用指令的分工。
- [Anthropic Engineering：Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)：驗證 Agent Skills 的漸進式揭露設計。
