# Claude Code 教學！新手從安裝到首個任務完整上手指南

[己見室原文](https://jikensitu.com/digital-marketing/claude-code-tutorial/) · 2026-12-07 UTC · [主題參考](../../references/dev.md)

排名下滑、程式碼出錯、文件整理不完整——這些任務過去只能靠自己盯著終端機一行行處理。Claude Code 出現後，很多人開始問：這個工具到底怎麼用？安裝完之後要怎麼啟動第一個任務？

這篇教學從環境確認、安裝登入到第一個工作流程，拆成可以照做的步驟，適合第一次接觸 Claude Code、想穩紮穩打建立習慣的讀者。

---



## 先選哪種使用方式最適合你

Claude Code 是可在終端機執行的 AI 開發助理；在本機工作時，它能在你授權的範圍內讀取專案檔案、使用終端機工具、檢視 Git 狀態與提出或執行修改。它也提供桌面版、IDE 擴充與網頁等介面，因此「在哪裡操作」和「程式實際在哪裡執行」需要分開理解。[官方運作說明](https://code.claude.com/docs/en/how-claude-code-works)指出，本機模式預設在你的電腦上處理檔案與工具。

下表整理三種常見起點的差異，幫助你在開始前先選對方式：

| 使用方式 | 執行環境 | 專案檔案與指令 | 適合任務 |
| --- | --- | --- | --- |
| Claude Code CLI | 終端機 | 在工作目錄與權限設定範圍內讀取檔案、使用終端機 | 程式碼修改、專案操作、批次任務 |
| Claude Code 桌面版／IDE 擴充 | 桌面應用程式或 IDE | 可用圖形介面檢視計畫與差異，依權限決定是否修改 | 偏好編輯器或視覺化審閱的開發工作 |
| Claude.ai Chat | 瀏覽器 | 以對話、上傳內容與已連接服務為主，不會自動取得本機專案目錄 | 文字問答、草稿產出、概念討論 |

如果你的目標是操作本機專案、修改程式碼或讓 AI 協助執行測試，CLI 是直接的起點；若你偏好在圖形介面檢視計畫與差異，桌面版或 IDE 擴充也能使用 Claude Code。若只是要討論問題或寫文案，Claude.ai Chat 通常就足夠。

### CLI 或桌面版該怎麼選

選擇使用方式前，先確認你的工作目標和環境條件，三個常見情境可以參考：

**情境一：第一次接觸，沒有開發背景**

CLI（命令列介面）需要打開終端機、輸入指令，對從未接觸過的人來說有一定門檻。若你已在 VS Code 工作，可先安裝 Claude Code 擴充，使用圖形介面檢視計畫和修改差異；若要操作本機專案，仍要理解它可讀取的資料夾與權限範圍。[VS Code 官方整合說明](https://code.claude.com/docs/en/vs-code)提供原生介面、計畫審閱與差異接受流程。

**情境二：有既有專案要維護或開發**

這是 Claude Code CLI 很直接的應用場景。你可以在終端機進入專案資料夾，讓 Claude Code 先理解結構，再分步驟協助修改。必要條件包括：可使用的終端機、可存取的專案資料夾、可登入的帳號，以及已建立版本控制或備份。**備份這步不要跳過**，因為 Claude Code 在取得許可後確實可以修改檔案。

**情境三：想在編輯器（如 VS Code）裡工作**

Claude Code 有官方 VS Code 擴充。可在擴充功能頁搜尋「Claude Code」安裝，並透過 Spark 圖示或命令面板開啟；擴充功能會提供對話面板、檔案參照與差異審閱。若只想使用 CLI，也可直接在 VS Code 的整合終端機執行 `claude`；這種方式需要先完成獨立 CLI 安裝。

---

## 如何安裝登入並確認可用

安裝 Claude Code 前，先確認以下環境都到位，再依序執行。官方目前支援 Windows、macOS、Linux 與 WSL 等環境；Windows 可原生執行，也可在 WSL 內使用。詳細系統需求與支援版本請以[官方安裝文件](https://code.claude.com/docs/en/setup)為準。

**環境確認清單：**

- 可正常開啟終端機或命令提示字元
- 有可操作的專案資料夾，且你具備讀寫權限
- 網路可正常連線
- 有 Claude Pro、Max、Team、Enterprise、Claude Console 帳號，或公司已設定支援的雲端供應商存取方式
- 若使用 Windows 原生環境，安裝 Git for Windows 有助於 Claude Code 使用 Bash；未安裝時會使用 PowerShell

每個步驟都用「動作、必要條件、完成確認」的格式說明：

**步驟一：安裝 Claude Code**

- 動作：Windows PowerShell 可執行官方原生安裝指令：`irm https://claude.ai/install.ps1 | iex`
- 替代方式：也可使用 `winget install Anthropic.ClaudeCode`；macOS、Linux 與 WSL 有各自的官方安裝方式
- 必要條件：網路可正常連線，且終端機具備執行安裝的權限
- 完成確認：輸入 `claude --version`，出現版本號與 `(Claude Code)` 即代表安裝成功；若需更完整診斷，可執行 `claude doctor`

原生安裝會自動在背景更新；WinGet 安裝則需要定期執行 `winget upgrade Anthropic.ClaudeCode`。安裝指令與更新機制可能調整，請以[Claude Code Quickstart](https://code.claude.com/docs/en/quickstart)為準。

**步驟二：登入帳號**

- 動作：在終端機輸入 `claude`，首次啟動時依瀏覽器提示完成登入；要切換帳號或重新登入時，在 Claude Code 工作階段內輸入 `/login`
- 必要條件：已有支援 Claude Code 的帳號或組織存取權
- 完成確認：可執行 `claude auth status --text` 確認登入狀態，或在工作階段使用 `/status` 查看目前使用的帳號與設定

個人帳號可使用 Claude Pro、Max、Team 或 Enterprise；企業也可透過 Claude Console、Amazon Bedrock、Google Cloud 或 Microsoft Foundry 設定存取。免費 Claude.ai 方案不包含 Claude Code 存取權。[官方驗證文件](https://code.claude.com/docs/en/authentication)也說明了 API 金鑰與訂閱帳號的優先順序，團隊環境不應直接共用個人憑證。

**步驟三：進入專案資料夾並啟動**

- 動作：用 `cd` 切換到專案資料夾，再輸入 `claude` 啟動互動工作階段
- 必要條件：資料夾存在，且你有讀寫權限
- 完成確認：提示列會顯示版本、使用模型與目前工作目錄；可輸入 `/help` 查看可用指令

建議在專案根目錄啟動，避免讓工具在不相關的資料夾中取得不必要的上下文。首次使用時，先要求它說明專案結構或檔案用途，再決定要不要授權修改。

### 無法啟動時該怎麼排查

安裝後最常卡住的三種問題，可依序確認：

**問題一：找不到指令（`claude: command not found`）**

這代表安裝沒有被系統正確辨識。安全的檢查順序：

1. 先輸入 `claude --version`，確認安裝是否完成。
2. 執行 `claude doctor`，查看安裝與設定診斷結果。
3. 重新開啟終端機視窗後再試一次。
4. 若仍失敗，回到[官方安裝與疑難排解文件](https://code.claude.com/docs/en/setup)比對目前的安裝方式，不要直接修改不熟悉的系統設定。

**問題二：登入未完成或憑證失效**

若啟動後出現授權錯誤或要求重新登入：

1. 在 Claude Code 工作階段中輸入 `/logout`，再輸入 `/login` 重新完成授權。
2. 確認瀏覽器沒有封鎖授權視窗或 OAuth 流程。
3. 執行 `claude auth status --text`，確認目前認證狀態。
4. 確認帳號方案或組織設定包含 Claude Code 存取權；團隊帳號可請管理員檢查邀請與角色設定。

**問題三：啟動後行為不符預期（例如讀不到專案檔案）**

這通常是因為啟動時所在資料夾不對，或權限模式不符合預期：

1. 先輸入 `pwd` 確認目前所在路徑；Windows PowerShell 也可用 `Get-Location`。
2. 用 `ls` 或 `dir` 確認資料夾內容是否為你的專案。
3. 若位置錯誤，輸入 `/exit` 離開，切換到正確資料夾後重新啟動。
4. 檢查目前的權限模式。預設情況下，Claude Code 會在檔案變更與多數指令前要求許可；不要在尚未理解影響範圍時切換為自動接受修改。

---

## 第一個任務怎麼安全開始

第一次使用 Claude Code，建議選一個低風險任務練習完整流程，而不是直接上生產環境的重要功能。所謂低風險，是指改錯後能還原，或不會影響核心程式碼與正式資料。

一個適合練習的任務範例：**讓 Claude Code 整理一個測試用資料夾裡的 Markdown 文件，建立索引檔案**。

**如何描述這個任務：**

給 Claude Code 的需求描述應該包含三個部分：

- **目標是什麼**：我想要在這個資料夾下建立一個 `README.md`，列出所有 `.md` 檔案的標題與檔名。
- **預期結果**：`README.md` 的格式為 Markdown 列表，每行包含檔名與第一行的標題文字。
- **不可修改的範圍**：不要修改任何現有的 `.md` 檔案內容，只能新增 `README.md`。

描述越清楚，Claude Code 的執行結果越接近你的預期。「幫我整理文件」這類模糊描述會讓它需要猜測意圖，結果可能偏離需求。官方 Quickstart 同樣建議先用自然語言請它理解專案，再從小範圍變更開始。

執行過程中，人仍然需要審核每個步驟的結果。Claude Code 是能操作工具的助理，不會自動知道你的業務規則、資料敏感度或發布標準。

### 修改前怎麼規劃與授權

執行任何任務前，建議先用這份清單確認你走了正確的步驟：

**只要求分析與計畫（不動檔案）的時機：**

- [ ] 第一次對這個專案用 Claude Code 時，先請它描述資料夾結構，自己確認它讀對了。
- [ ] 任務牽涉多個步驟時，先請它列出計畫，例如「你打算怎麼完成這件事，分步驟說明，先不要執行」。
- [ ] 對某個檔案不確定是否可以修改時，先問它這個步驟會影響哪些檔案。

**可以同意修改的時機：**

- [ ] 你已看懂計畫內容，也確認不會動到不應該碰的範圍。
- [ ] 任務可回復，有備份或 Git 版本控制。
- [ ] 你知道執行後要檢查哪裡，例如測試、差異檢視或實際輸出。

**執行後要確認：**

- [ ] 實際被修改或新增的檔案符合計畫描述。
- [ ] 測試或預覽結果符合預期輸出。
- [ ] 若結果不對，先用 `git diff` 或備份比對差異，再決定回復或繼續修正。

Claude Code 的權限模式可讓你選擇手動審核、只看計畫，或自動修改；初次使用建議保留手動審核。這能把「請 AI 協助」與「同意變更」拆開，降低不必要的修改風險。

### 怎麼用 CLAUDE.md 固定規則

`CLAUDE.md` 是放在專案根目錄或 `.claude/` 目錄的 Markdown 說明檔。Claude Code 會在工作階段載入其中的專案指示，讓你不必每次重複說明相同規則。它適合放置專案架構、程式碼規範、常用指令與驗證要求；個人偏好可放在 `CLAUDE.local.md`，並加入 `.gitignore`，避免提交到版本控制。[官方記憶機制文件](https://code.claude.com/docs/en/memory)也提醒，`CLAUDE.md` 是指示內容而非硬性安全控制；需要強制限制時，應另以權限設定或 hooks 處理。

**適合放進 CLAUDE.md 的內容：**

- 專案背景：這是什麼類型的專案、技術棧、主要功能。
- 不可修改的檔案或目錄，例如 `config/production.yaml`。
- 驗證規則，例如每次修改後需要執行哪個測試指令。
- 命名規範或格式要求。
- 常用指令，例如啟動開發伺服器的指令。

**CLAUDE.md 短小範例結構：**

```
## 專案說明該怎麼寫？
這是一個用 Next.js 建立的部落格網站，主要語言為繁體中文。

## 禁止修改檔案怎麼列？
- `/config/production.yaml`
- `/public/` 目錄下的所有靜態資源

## 驗證規則怎麼設定？
每次修改程式碼後，請執行 `npm run test` 確認測試通過。

## 命名規範怎麼制定？
組件檔名使用 PascalCase，工具函式使用 camelCase。
```

兩個重要提醒：

1. **不要把密碼、API Token 或任何憑證寫入 CLAUDE.md**。這個檔案通常會進版本控制，一旦上傳就可能外洩。
2. **CLAUDE.md 需要隨專案更新**。如果規則變了，記得同步修改；過期或衝突的指示會降低工具遵循規則的一致性。

---

## 常見問題

### 不會寫程式也能開始嗎

可以從特定類型的任務開始，但需要對自己的目標描述清楚，並願意花時間確認結果。

適合非工程師從低風險任務入手，例如：

- 整理 Markdown 或文字文件：新增、分類、建立索引。
- 讓 Claude Code 解釋一段程式碼的功能，而不要求修改。
- 請它列出某個資料夾的檔案結構，說明各檔案的用途。

需要學會的核心能力有三件：清楚描述目標、預期結果與不可修改範圍；看懂 Claude Code 回傳的計畫與說明；執行後自行驗證結果是否正確。

沒有程式背景不代表無法使用，但也不建議直接把陌生的程式專案交給它自動執行。建立對工具的信任，需要從小任務開始累積，而不是跳過驗證直接用在重要系統上。

### Claude Code 要花多少錢

費用結構有幾個面向需要分開確認：

- **帳號訂閱**：Claude Code 可透過 Claude Pro、Max、Team 或 Enterprise 帳號使用；實際可用功能與用量限制會依方案而異。
- **Console／API 用量**：若以 Claude Console 或 API 金鑰使用，費用依該帳戶的計費方式與模型用量計算。
- **雲端供應商**：使用 Amazon Bedrock、Google Cloud 或 Microsoft Foundry 時，還要依供應商帳戶與組織設定確認費用。

由於定價與方案會調整，這裡不列固定金額。請直接到 [Anthropic 官方定價頁](https://www.anthropic.com/pricing)確認目前方案與費用說明；在 Claude Code 或 VS Code 擴充中，也可使用帳戶與用量檢視功能查看當前限制與使用狀態。

### Claude Code 能和 VS Code 搭配嗎

可以。除了在 VS Code 的整合終端機執行 CLI 外，Claude Code 也有官方 VS Code 擴充。擴充提供原生圖形介面，可參照檔案、檢視或修改計畫、查看差異，並在接受前審閱變更。使用擴充需要 VS Code 1.94.0 或以上與可用的 Anthropic 帳號；若要在整合終端機執行 `claude`，仍需完成獨立 CLI 安裝。[VS Code 安裝與使用文件](https://code.claude.com/docs/en/vs-code)提供目前的前置條件與設定步驟。

選擇整合方式前，先確認你的工作流程：如果只是想在 VS Code 旁邊開終端機使用，直接開整合終端機即可；如果想在編輯器內檢視計畫、檔案參照與差異，再安裝官方擴充會更合適。

如果你還在評估 Claude Code 是否適合你的工作流程，或是安裝後遇到環境問題、權限設定困難，歡迎找[己見室](https://jikensitu.com/)討論。我們處理的不只是 SEO 與 AI 搜尋優化，也協助團隊把 AI 工具整合進實際的內容與技術工作流程中。

## 引用連結、參考連結

- [Claude Code Quickstart](https://code.claude.com/docs/en/quickstart)：驗證安裝、登入、啟動工作階段與預設權限模式。
- [Claude Code Advanced setup](https://code.claude.com/docs/en/setup)：驗證系統需求、Windows 安裝、診斷與更新方式。
- [Claude Code Authentication](https://code.claude.com/docs/en/authentication)：驗證帳號類型、重新登入與認證狀態指令。
- [Use Claude Code in VS Code](https://code.claude.com/docs/en/vs-code)：驗證官方 VS Code 擴充與前置條件。
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)：驗證 CLAUDE.md、CLAUDE.local.md 與專案指示的用途。
- [Anthropic Pricing](https://www.anthropic.com/pricing)：確認方案與定價。
