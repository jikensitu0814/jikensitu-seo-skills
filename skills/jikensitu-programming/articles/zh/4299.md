# GitHub Copilot Code Review MCP 怎麼導入？建立安全可控的完整團隊審查流程

[己見室原文](https://jikensitu.com/digital-marketing/github-copilot-code-review-mcp/) · 2026-12-07 UTC · [主題參考](../../references/dev.md)

導入 AI code review 後，很多團隊會發現一個矛盾：Copilot 在單檔的 diff 判斷很快，但一遇到需要參考 issue 需求、內部服務目錄或架構決策的 PR，就可能給出「看起來合理但脫離團隊脈絡」的建議。GitHub 在 2026 年 7 月 29 日宣布 Copilot code review 的 Agent Skills 與 MCP 支援正式上線（GA），讓團隊可以把規範寫成 Skill，並透過 MCP 將外部知識帶進審查流程；其中 code review 執行的 MCP 工具呼叫限制為唯讀。[官方公告](https://github.blog/changelog/2026-07-29-copilot-code-review-agent-skills-and-mcp-now-generally-available/)

這篇文章會從 MCP 對審查流程的影響切入，接著整理設定順序、驗證方式與人工覆核的守門機制，讓你在導入前能先想清楚哪些判斷該自動化、哪些必須留在人工手上。

## MCP 怎麼補足程式碼審查脈絡？

MCP（Model Context Protocol）是一套讓 LLM 以標準方式連接外部工具與資料來源的開放協定。Copilot code review 設定 MCP 後，可以在審查同一支 PR 時，取得 issue 描述、文件系統、服務目錄或事件工具中的相關脈絡，讓建議不只建立在程式碼片段上。GitHub 的官方說明也列出 issue tracking、文件系統、service catalog 與 incident tooling 等常見情境。[Copilot code review 的 MCP 說明](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/code-review)

Agent Skills 則是另一個補位。Skill 是包含指令、腳本與資源的資料夾；核心指令放在 `SKILL.md`，可置於儲存庫的 `.github/skills` 子目錄。當 Copilot 判定某個 Skill 與任務相關時，會將其指令帶入工作脈絡；對 code review 而言，使用像 `code-review` 這樣具審查意圖的目錄名稱，有助於提高被採用的機會。[GitHub 的 Agent Skills 文件](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

不過 MCP 與 Skill 的擴充能力並不代表所有判斷都能交給 agent。適合自動化的通常是規則明確、可驗證、失敗成本低的檢查，例如命名慣例、必填測試、log 格式、Schema 是否遺漏欄位。至於架構取捨、業務邏輯是否符合需求、資料權限設計是否安全，仍應交由人工把關；把這類決策丟給 agent，容易出現「語意上合理，實務上錯誤」的建議。GitHub 也明確提醒，Copilot 不保證找出 PR 的所有問題，仍應以人工審查補強。[驗證 Copilot code review 的官方建議](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/code-review)

### 團隊規範怎麼寫成 Skill？

判斷一條規範適不適合寫成 Skill，可以先問三個問題：能不能寫成清楚的檢查條件？是否能對照 diff 直接判斷？出錯後容不容易復原？符合這三點的規則，才值得花時間維護成 Skill。

- 程式風格：命名慣例、檔案結構、註解格式、匯入順序等，屬於典型「一眼可驗證」的規則，能減少 reviewer 花時間在瑣碎討論。
- 測試門檻：新增 handler 是否附上單元測試、修改共用元件是否更新 snapshot、關鍵路徑是否維持覆蓋率下限，這類要求可以直接對照 PR 檔案清單。
- 安全檢查：敏感欄位是否經過遮罩、SQL 是否使用參數化查詢、外部 API 是否加上逾時與重試上限，通常能透過明確條件或 pattern 觸發。

反過來，「架構是否合理」「這個抽象是否過度設計」這類需要跨檔思考、依賴業務背景的判斷，即使寫進 Skill，也較難得到穩定結論，不如留給熟悉系統脈絡的工程師。

## MCP 審查設定怎麼建立？

(加入圖片：一張 GitHub 儲存庫設定畫面的示意插圖，左側是 Copilot 設定側欄，中間顯示 MCP servers 與 Agent skills 的清單卡片，右側有一個掛著鎖頭的 read-only 標籤，整體採用 GitHub 深色介面配深藍與紫色高亮，畫面右下角疊上「MCP × Copilot」文字浮水印)

設定 MCP 審查前，先在儲存庫層級盤點三件事：要接哪些外部系統、Skill 目錄要怎麼放、機密要放在哪裡。順序沒有做好，後面很容易在 PR 現場才發現 token 沒設，或是 Skill 被誤觸發到不該檢查的檔案。

1. 建立 Skill 目錄：在儲存庫根目錄下建立 `.github/skills/<skill-name>/SKILL.md`。若用途是 PR 審查，目錄名稱可直接表達審查意圖，例如 `code-review`；在檔案中以短標題與觸發條件描述用途，例如「當 PR 動到 `/api/` 底下的檔案時，檢查是否有錯誤處理與 log」。
2. 設定 MCP servers：進入 Repository settings → Copilot → MCP servers，以 JSON 設定啟用的伺服器與工具。GitHub MCP server 與 Playwright MCP server 預設啟用；其他伺服器則需自行加入設定。[設定位置與 JSON 格式](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
3. 收斂工具權限：在每個 MCP 設定的 `tools` 欄位只允許這次審查真正需要的工具。GitHub 建議優先 allowlist 特定的唯讀工具，因為 Copilot 可自主使用已設定的工具，不會逐次要求批准。
4. 存放認證資訊：若 MCP 伺服器需要變數、金鑰或 secret，請在 Repository settings → Secrets and variables → Agents 建立 Agents secret 或 variable，名稱以 `COPILOT_MCP_` 開頭；遠端 MCP 目前不支援 OAuth 驗證，因此要先確認所串接服務的認證方式可相容。[認證與 secret 規則](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
5. 建立審查回饋機制：讓 reviewer 在 PR 上記錄「這條建議使用了哪個 Skill／MCP 脈絡」。Copilot code review 的留言會標示是否使用 agent skills 或 MCP；需要看實際被呼叫的伺服器與工具時，可從 PR 時間軸的 review session logs 查驗。[MCP 使用紀錄的驗證方式](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)

GitHub 公告指出，Copilot code review 所進行的 MCP 工具呼叫限定為唯讀；內建 GitHub MCP server 使用的預設 token 也只具目前儲存庫的唯讀權限。這能降低審查工具意外變更 issue 或文件的風險；若團隊另外設定範圍更廣的 personal access token，仍應依最小權限原則限制可存取的儲存庫與工具。

### 只讀工具怎麼驗證上下文？

新接一個 MCP 伺服器時，不要一次就開放給所有 PR。建議先讓 agent 只做「讀取＋建議」，觀察它抓進來的上下文是否對得上團隊實際流程。

先讓 agent 讀 issue 與 PR 描述，確認它能正確引用需求編號、驗收條件與相關工單，再逐步擴大到內部文件庫、服務目錄或設計稿。這個階段的目標是驗證資料源本身是否可靠：如果 Confluence 上的頁面已經過期、issue 描述沒寫清楚，agent 就可能把錯的資訊當成依據。

驗證過程中，人的角色是最後把關者：reviewer 應檢視 agent 引用的外部上下文，再決定是否採納。等到誤報數穩定下降、Skill 的規則描述被磨到夠精準，才把該伺服器納入常態審查範圍。

## 人工覆核怎麼降低審查風險？

(加入圖片：一張分割式插圖，左半邊是 Copilot 產生的 PR 建議氣泡，標示著 Skill 與 MCP 的來源標籤，右半邊是一位工程師在筆電前打勾覆核的簡潔線稿，中央用一條虛線分隔，色調以白底搭配 GitHub 綠與己見室品牌紫，右下角以小字寫「Human in the loop」)

MCP 與 Skill 能加快審查，但真正決定品質的還是人工覆核制度。可以先用一份 checklist 把治理面的細節收齊，導入前逐項對過再上線。

- 可追溯性：每一則採納的 agent 建議都要能對回使用的 Skill、MCP 脈絡與外部資料版本；發生誤判時，團隊才能快速回推。
- 來源標示：Copilot 會標示留言是否使用 agent skills 或 MCP。團隊 review 規範裡應要求 reviewer 讀完來源再回應，不要把「AI 說的」直接視為結論。
- 誤報處理：建立固定的回報流程，例如以 label 或 issue 收集誤報樣本，定期回頭修 Skill 條件與 MCP 抓取範圍，讓規則越用越準。
- 例外規則：明確列出哪些檔案、哪些分支、哪些情境不接受 agent 建議，例如安全性修補、hotfix、資料庫遷移，仍以人工覆核為主。
- 合併責任：不論 agent 給出多少建議，最終合併決定權都應留在具備該領域責任的工程師身上，並在 CODEOWNERS 明確寫清楚。

導入初期建議每週回顧一次 agent 的表現：抓幾支 PR 對比 agent 建議與 reviewer 的最終決定，累積成 Skill 迭代的依據。這個回顧機制不需要太重，重點是讓團隊不會把「agent 有跑」當成「審過了」。

## 常見問題

以下回答以 GitHub 官方文件與團隊治理常見做法為準，實際導入時仍要以你們儲存庫的權限設定與內部政策為主。

### MCP 審查能直接修改程式嗎

Copilot code review 的 MCP 工具呼叫限制為唯讀，內建 GitHub MCP server 的預設 token 也只有目前儲存庫的唯讀權限，因此 code review 不會藉由這些 MCP 工具直接修改程式或送出 commit。實務上較安全的做法，是讓 agent 產生建議與草稿，再由開發者在 IDE 或 PR 介面上決定是否採納、是否合併。注意，這只描述 code review 的 MCP 工具呼叫；其他 Copilot 功能或另行設定的整合，仍應個別確認其權限範圍。

### Skill 應該放哪些規則

Skill 適合放明確、可驗證，而且與這個儲存庫直接相關的規範。例如專案的命名慣例、必填測試、log 格式、API 錯誤處理、Schema 欄位檢查，這些規則能對照 diff 直接判斷，寫進 Skill 後 agent 才給得出較穩定的建議。不建議把整份工程守則、公司文化或跨團隊流程塞進 Skill：內容太長會稀釋重點，跨儲存庫的規則放在單一 repo 也難以維護。原則上一個 Skill 只處理一個明確的檢查目標，改動時容易追蹤，誤報時也知道回頭修哪一份 `SKILL.md`。

---

如果你正在評估把 AI code review 導入既有工程流程，或希望把 MCP、Skill 與內部規範整合成一份可維護的審查制度，歡迎到 [己見室 JiKenSitu](https://jikensitu.com/) 了解我們在 AI 工作流與內容治理上的顧問服務，一起把「AI 可用」變成「AI 可控」。

## 官方資料連結要去哪裡查？

- [Copilot code review：Agent skills 與 MCP 正式上線（GitHub Changelog，2026-07-29）](https://github.blog/changelog/2026-07-29-copilot-code-review-agent-skills-and-mcp-now-generally-available/)：驗證 GA 範圍、唯讀 MCP 呼叫、留言標示與設定入口。
- [Configure MCP servers for your repository（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)：驗證設定路徑、`tools` allowlist、Agents secret、OAuth 限制、session logs 與內建 GitHub MCP 權限。
- [About GitHub Copilot code review（GitHub Docs）](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/code-review)：驗證 Agent Skills／MCP 使用條件、外部脈絡範圍與人工覆核要求。
- [Adding agent skills for GitHub Copilot（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)：驗證 `.github/skills` 與 `SKILL.md` 的 Skill 結構。
