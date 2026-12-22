# Markdown 語法教學：從標題、連結到表格的常用寫法一次掌握

[己見室原文](https://jikensitu.com/seo-knowledge/markdown-syntax-guide/) · 2026-12-15 UTC · [主題參考](../../references/dev.md)

打開 GitHub 專案的 README、在 Notion 貼上一段筆記、或用 ChatGPT 產出一份文件，看到滿螢幕的 `#`、`**`、`|` 符號時，很多人會卡在同一個問題：這些符號到底怎麼記、哪些是通用的、哪些換個平台就失效。Markdown 的語法量其實不大，真正花時間的是搞懂各家工具的差異，以及怎麼把它用成一份讀者看得懂的文件。以下整理常用寫法與可直接複製的範例，也標出最容易出錯的地方。

## Markdown 是什麼？適合哪些寫作與協作情境

Markdown 是一種用純文字符號標記格式的輕量標記語言；[John Gruber 在 2004 年發布 Markdown 1.0.1](https://daringfireball.net/projects/markdown/)。核心概念是：你寫的原始檔案本身就要好讀，就算沒有經過任何轉譯，`重點` 或 `- 項目` 這樣的寫法人眼也看得懂；而一旦交給支援 Markdown 的工具，它就會被轉成 HTML 顯示成粗體與清單。

實務上會遇到三個層次的語法，分清楚可以省掉大半的踩雷時間。

| 層次 | 內容 | 代表 |
| --- | --- | --- |
| 原始 Markdown | 標題、粗體、斜體、清單、連結、圖片、引用、程式碼、分隔線 | John Gruber 1.0.1 版說明 |
| CommonMark 規格 | 把原始語法的模糊地帶明確定義，目前版本為 0.31.2（2024-01-28） | [CommonMark 規格](https://spec.commonmark.org/) |
| 平台延伸語法 | 表格、刪除線、任務清單、自動連結、警告框、數學公式 | GitHub Flavored Markdown、GitLab、Obsidian、Notion 等 |

值得先記住的一點：表格、刪除線、任務清單都不在最原始的 Markdown 定義裡，而是後來由 GitHub 等平台以延伸語法補上，所以同一份檔案可能在 A 工具排版正常、貼到 B 工具卻散掉。

常見的使用情境包括：

- **GitHub / GitLab 專案文件**：README、CONTRIBUTING、Issue 與 Pull Request 的說明欄位幾乎都吃 Markdown。
- **個人與團隊筆記**：Obsidian、Bear、Logseq 以 `.md` 純文字檔儲存，不綁單一軟體，換工具也帶得走。
- **技術文件與知識庫**：Docusaurus、MkDocs、VitePress 等文件系統直接以 Markdown 當內容來源。
- **部落格與 CMS**：Hugo、Astro、Ghost 支援 Markdown 撰稿，寫作時不需要離開鍵盤去點工具列。
- **AI 工具輸出**：多數生成式工具預設以 Markdown 回覆，懂語法才知道哪些符號要保留、哪些要清掉。

對 SEO 與內容工作者來說，還有一個實際好處：Markdown 的標題階層會直接對應到 HTML 的 `<h1>`～`<h6>`，寫作當下就等於在排版文件結構，不會出現滿篇都用粗體假裝標題、搜尋引擎卻讀不到層級的情況。

## Markdown 語法速查，最常用的 8 個基礎寫法

以下每一項都附上輸入與顯示結果，建議邊看邊在編輯器裡實際敲一次，肌肉記憶比死背語法表有效。

### 標題與段落

標題用井字號 `#` 開頭，一個井字號是 H1，六個是 H6，井字號與文字之間要留一個半形空格；[GitHub 的標題語法](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#headings)也是這個層級。

```
## 二級標題
### 三級標題
```

段落的規則常被忽略：**兩個段落之間要空一行**。如果只是按 Enter 換行而沒有空行，多數解析器會把兩行視為同一段落合併顯示。

```
這是第一段。

這是第二段。
```

一份文件通常只放一個 H1 當主標題，下層用 H2、H3 依序展開，不要為了字比較大而跳著用（例如 H2 直接跳 H4），階層亂掉會影響目錄自動生成與無障礙閱讀。

### 粗體、斜體、刪除線與行內程式碼

| 輸入 | 顯示結果 | 說明 |
| --- | --- | --- |
| `重點文字` | **重點文字** | 粗體，`__重點文字__` 同效 |
| `強調文字` | *強調文字* | 斜體，中文字型斜體效果有限 |
| `同時使用` | ***同時使用*** | 粗體加斜體 |
| `~~刪除線~~` | ~~刪除線~~ | GFM 延伸語法，非通用 |
| `npm install` | `npm install` | 行內程式碼，用反引號包住 |

行內程式碼（inline code，夾在單一反引號之間的短片段）適合標示檔名、指令、變數名稱與參數，它會關掉內部的 Markdown 解析，所以 `*不會變斜體*` 可以原樣顯示星號。

如果文字本身就含有反引號，外層改用兩個反引號包起來即可：``含有`  的內容``。

### 無序與有序清單

無序清單可用 `-`、`*`、`+` 三種符號，效果相同，但同一份文件建議固定用一種（多數團隊採用 `-`）。

```
- 關鍵字研究
- 內容撰寫
- 內部連結規劃
```

有序清單用數字加英文句點：

```
1. 盤點現有頁面
2. 標記重複主題
3. 合併或改寫
```

實務上常被問到的兩件事：

- **數字不必寫對**。全部寫 `1.` 也會自動編成 1、2、3，方便中途插入項目。想自訂起始編號時，改寫第一項的數字即可（例如從 `3.` 開始）。
- **巢狀清單靠縮排**。子項目縮排 2 到 4 個空格，同一份文件維持一致，避免混用 Tab 與空格導致某些解析器把層級判斷錯。

```
- 技術 SEO
  - 索引檢查
  - Core Web Vitals
- 內容 SEO
```

### 連結與圖片

連結的基本結構是中括號放顯示文字、小括號放網址：

```
[CommonMark 規格](https://spec.commonmark.org/)
```

加上滑鼠停留提示（title）可以寫成 `[文字](網址 "提示文字")`。同一個網址會重複出現時，用參考式連結讓正文乾淨：

```
詳細定義可參考 [規格文件][spec]。

[spec]: https://spec.commonmark.org/
```

圖片語法就是連結前面加一個驚嘆號，中括號內填替代文字（alt text）：

```
![GSC 曝光與點擊趨勢圖](/images/gsc-trend.png)
```

替代文字不是可省略的裝飾。[GitHub 將它定義為圖片資訊的簡短文字等值](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#images)，也能幫助搜尋引擎理解圖片內容。寫法上描述圖片實際內容即可，例如「2025 年第三季自然流量折線圖」，避免只寫「圖片」或硬塞關鍵字。

想讓圖片本身可以點擊連到其他頁面，把圖片語法整個包進連結的中括號中：

```
[![報表縮圖](/images/thumb.png)](https://example.com/report)
```

### 引用區塊

引用用大於符號 `>` 開頭，適合放原文引述、規範條文或需要跟正文區隔的補充。

```
> Markdown 的設計目標是讓文件在未經轉譯時也易於閱讀。
```

多層引用就多加一個 `>`，引用區塊內部同樣可以放清單、粗體與程式碼：

```
> 執行前請確認：
>
> > - 已備份資料庫
> > - 已通知相關人員
```

GitHub 另外提供警告框語法，在引用區塊第一行寫 `> [!NOTE]`、`> [!TIP]`、`> [!IMPORTANT]`、`> [!WARNING]`、`> [!CAUTION]`，會渲染成帶顏色與圖示的提示框（[GitHub 官方語法說明](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)）。這是 GitHub 專屬功能，貼到別的平台會退回成一般引用文字。

### 程式碼區塊與語言標示

多行程式碼用三個反引號（圍籬式程式碼區塊，fenced code block）包住，開頭那行接著寫語言名稱就能啟用語法高亮：

```
```bash
npm run build
```
```

```
```json
{
  "name": "site",
  "version": "1.0.0"
}
```
```

常用的語言標示有 `bash`、`javascript`（可簡寫 `js`）、`python`、`json`、`html`、`css`、`sql`、`yaml`、`diff`。標不出語言時可以留空，或寫 `text` 表示純文字。

如果程式碼內容本身就含有三個反引號（例如你正在寫 Markdown 的教學），外層改用四個反引號包住即可。

### 分隔線與跳脫字元

分隔線在單獨一行寫三個以上的 `-`、`*` 或 `_`：

```
---
```

注意一個常見意外：如果分隔線的上一行有文字且中間沒有空行，`---` 會被解析成把上一行變成 H2 標題（這是 Setext 式標題寫法）。習慣在 `---` 前後各空一行就不會踩到。

想讓 Markdown 符號原樣顯示，在符號前加上反斜線 `\` 跳脫：

| 輸入 | 顯示結果 |
| --- | --- |
| `\不變斜體\` | \*不變斜體\* |
| `\# 不變標題` | \# 不變標題 |
| `2 \* 3 = 6` | 2 \\* 3 = 6 |

可跳脫的字元包括 ` `\`  \* _ { } [ ] ( ) # + – . ! | “ 等。

### 表格

GitHub Flavored Markdown (GFM) 支援表格。在支援這項語法的編輯器，用直線 `|` 分隔欄位，第一列放表頭，第二列是分隔列，依 GitHub 的寫法每欄用至少三個連字號 `-`。範例的三欄依序靠左、置中、靠右，可直接複製下方原始碼。[GitHub 表格語法說明](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-tables)

```
| 項目 | 工具 | 檢查頻率 |
| :--- | :---: | ---: |
| 索引狀態 | Search Console | 每週 |
| 轉換追蹤 | GA4 | 每月 |
```

| 項目 | 工具 | 檢查頻率 |
| --- | --- | --- |
| 索引狀態 | Search Console | 每週 |
| 轉換追蹤 | GA4 | 每月 |

對齊方式靠分隔列的冒號控制：

| 寫法 | 效果 |
| --- | --- |
| `:---` | 靠左對齊 |
| `:---:` | 置中對齊 |
| `---:` | 靠右對齊（數字欄常用） |

幾個實用細節：

- 每列首尾的 `|` 可以省略，但寫齊比較好維護。
- 儲存格內不能直接換行，需要換行時用 `<br>` 標籤代替。
- 表格內若要放直線符號本身，寫成 `\|`。
- 欄位寬度由內容自動決定，原始碼的空格對齊只是為了好讀，不影響渲染結果。

## 三個容易踩到的 Markdown 差異

語法本身不難，真正會讓文件在交付時出包的，是以下幾處跨平台行為不一致的地方。

**第一，表格與延伸語法的支援度不同。** 表格、刪除線、任務清單、自動連結都屬於 GitHub Flavored Markdown 等延伸規格，原始 Markdown 與嚴格的 CommonMark 解析器不一定處理。純 CommonMark 環境下貼上表格語法，結果會是一整片帶著直線符號的文字。遇到不確定的編輯器，先用一個兩欄兩列的小表格測試，再決定要不要改用清單或直接寫 HTML `<table>`。

**第二，換行行為差很多。** 這是最常見的抱怨來源。在 GitHub 的 `.md` 檔案中，單純按 Enter 不會產生換行，需要在行尾補兩個半形空格、加一個反斜線，或改用 `<br>` 標籤；Issue、Pull Request 與 Discussion 則會自動保留單一換行，[GitHub 官方的換行說明](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#line-breaks)清楚區分這兩種情況。Slack、Notion、Discord 等工具也各有自己的處理方式。文件裡如果有地址、詩句、參數清單這種需要逐行呈現的內容，改用清單語法會比依賴換行穩定得多。

**第三，任務清單與數學公式各家不一。** 任務清單 `- [ ] 未完成` 與 `- [x] 已完成` 在 GitHub、GitLab、Obsidian 可以渲染成可勾選的方框，在許多輕量解析器裡則會原樣顯示中括號。數學公式的差異更大：[GitHub 支援以 `$...$` 與 `$$...$$` 顯示 LaTeX 數學式](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions)，部分靜態網站產生器需要另外安裝 KaTeX 或 MathJax 外掛才會生效，也有平台改用 `\(...\)` 的寫法。

處理原則很單純：發布前一定要在實際要呈現的平台預覽一次，而不是只看本機編輯器的效果。同一份 `.md` 檔案若要同時投放到 GitHub、公司 Wiki 和部落格，就把跨平台差異大的語法（任務清單、警告框、公式、複雜表格）集中處理，並在 README 或交稿說明裡註明這份文件的目標渲染環境。多人協作時，先講好用哪一套規格，可以省下後續反覆修版的時間。

## 用 Markdown 寫一份清楚文件的實作順序

語法背完不代表能寫出好文件。以下順序適合用在 README、SOP、企劃書或知識庫文章。

1. **先用標題建立文件層級。** 動筆前把 H2、H3 列出來，確認從上到下的邏輯走得通，再往裡面填內容。標題階層等於文件的骨架，也是多數工具自動產生目錄與錨點連結的依據。
2. **以短段落與清單拆解步驟。** 一段控制在三到五行，讀者在手機上才不會看到一整片文字牆。有先後順序的內容用數字清單，沒有順序的並列項目用符號清單，有比較關係的用表格。
3. **將網址改成有意義的連結文字。** 避免直接貼 `https://...` 或寫成「點這裡」。連結文字要能讓人不點開也猜得到目的地，例如「GitHub 基本語法說明」。這對螢幕閱讀器使用者與搜尋引擎理解連結關係都有幫助。
4. **對程式與指令保留 code block。** 指令、路徑、設定檔一律放進程式碼區塊並標上語言，避免智慧引號或自動排版把符號改掉，讀者也才能一鍵複製。行內的檔名與參數則用單反引號標示。
5. **用預覽檢查表格、圖片替代文字與連結。** 送出前在目標平台看一次渲染結果，重點檢查：表格欄數是否對齊、圖片是否顯示且 alt 文字寫得具體、每個連結是否都能打開、程式碼區塊有沒有因為反引號數量不對而吃掉後面的內容。

補充一個維護面的建議：把 `.md` 檔案放進版本控制（Git），每次修改都能比對差異、回溯版本。這正是純文字格式相對於一般文書軟體的優勢，也是技術團隊普遍以 Markdown 管理文件的原因。

## Markdown 語法常見問題

### Markdown 可以直接控制字體顏色或大小嗎？

標準 Markdown 沒有提供字體顏色與大小的語法。它的設計定位是標記內容的語意結構（這是標題、這是強調、這是程式碼），視覺樣式交給 CSS 或平台主題決定。

如果平台允許內嵌 HTML，可以用 `<span style="color:red">文字</span>` 之類的寫法達成，但 GitHub 基於安全考量會過濾掉 `style` 屬性，所以在 README 裡這樣寫不會生效。GitHub 上常見的替代作法是使用 Shields.io 產生的彩色標章圖片，或用 emoji 做視覺區隔。Notion、HackMD、Obsidian 等工具則各自提供了自家的高亮或顏色語法。真正要控制外觀時，較穩定的方式是在網站端用 CSS 定義樣式，讓 Markdown 只負責結構。

### 換行為什麼在不同平台顯示不同？

因為原始 Markdown 規格把單一換行視為同一段落內的空白，只有空行才會分段。為了在段落內強制換行，規格提供的方法是在行尾加兩個半形空格，CommonMark 另外允許行尾加一個反斜線 `\`。

問題在於行尾空格看不見、很容易被編輯器的自動修剪功能刪掉，因此許多平台乾脆改變預設行為：GitHub 的 Issue、Pull Request 留言以及多數即時通訊工具會把 Enter 直接當成換行，但 GitHub 儲存庫裡的 `.md` 檔案仍遵循原始規則。想要跨平台都穩定，用 `<br>` 標籤或改成清單呈現是比較保險的作法。

### Markdown 與 HTML 可以混用嗎？

可以，原始 Markdown 規格就允許在文件中直接寫 HTML 區塊，常見用途包括建立複雜表格、加入 `<details>` 摺疊區塊、置中圖片或設定圖片寬度。

混用時有三個限制要留意。其一，在 HTML 區塊標籤內部，Markdown 語法通常不會被解析，`<div>` 裡面寫 `粗體` 多半會原樣顯示星號，需要改寫成 `<strong>`。其二，各平台會基於安全性過濾標籤與屬性，`<script>`、`<iframe>` 與行內 `style` 常被移除。其三，混用會降低可攜性，同一份文件搬到其他渲染環境時可能失效。建議把 HTML 當成補足語法缺口的工具，能用 Markdown 表達的部分就保持 Markdown。

## 結語，先掌握通用語法，再依平台測試延伸功能

Markdown 真正的門檻不在語法量，而在分清楚哪些寫法到哪裡都通、哪些是平台特有。標題、段落、粗體斜體、清單、連結圖片、引用、程式碼區塊與分隔線這八類屬於通用基礎，練熟之後幾乎所有寫作場景都能應付；表格、刪除線、任務清單、警告框與數學公式則歸在延伸語法，用之前先確認目標平台支不支援。

建議從一份實際的文件開始練習：挑一個現有的專案 README 或內部 SOP，照著標題層級、短段落與清單、語意化連結、程式碼區塊、預覽檢查這個順序重寫一次，比單純背語法表更快建立手感。日後遇到語法行為不一致時，回頭查 [CommonMark 規格](https://spec.commonmark.org/) 確認標準定義，再對照該平台的官方文件看它做了哪些延伸，多數問題都能在幾分鐘內定位。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Markdown 1.0.1／Daring Fireball](https://daringfireball.net/projects/markdown/)：驗證 Markdown 的發布時間、設計目標與純文字轉 HTML 的基本定位。
- [CommonMark Spec](https://spec.commonmark.org/)：驗證目前 CommonMark 規格版本與發布日期。
- [GitHub 基本寫作與格式語法](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)：驗證標題、連結、圖片替代文字與 `.md`、Issue、Pull Request 的換行差異。
- [GitHub 程式碼區塊說明](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks)：驗證圍籬式程式碼區塊、語言標示與巢狀反引號寫法。
- [GitHub 數學式說明](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions)：驗證 GitHub 的 LaTeX 行內與區塊數學式寫法。
