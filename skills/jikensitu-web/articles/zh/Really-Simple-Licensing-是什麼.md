# Really Simple Licensing 是什麼？AI 時代網站內容授權的 RSL 入門

[己見室原文](https://jikensitu.com/seo-knowledge/really-simple-licensing/) · 2026-12-17 UTC · [主題參考](../../references/web.md)

在網站內容授權情境中，RSL 指 Really Simple Licensing，讓出版者用機器可讀的 XML 條款宣告網站內容供 AI 使用的授權條件。網站負責發布授權文件，寫明內容可用於哪些自動化用途、是否需要付費，以及適用哪些法律條款；AI 爬蟲、搜尋服務或其他應用程式等用戶端讀取這些條款，判斷自己能否使用內容、要依什麼條件使用。例如一家新聞網站可以允許 AI 檢索服務參考文章來生成回答，並要求在回答中標示出處及原文連結；想把同一批內容用於模型訓練的業者，則需要另外取得付費授權。

網站可以用 robots.txt 宣告爬蟲應遵循的路徑規則，並依 RSL 規格第 4.4 節加入 `License` 指令，讓相容的用戶端找到授權文件。RSL 文件可列出內容的適用範圍、用途及條件。若網站要在回傳內容前驗證授權，可由伺服器或 CDN 檢查授權權杖；需要線上收費時，再串接授權伺服器或付款服務。內容網站、媒體或擁有資料庫的品牌，可以從 RSL 的條款寫法、技術選項與平台方案差異，評估是否適合導入。

## Really Simple Licensing 如何讓網站宣告 AI 可使用內容的條件

RSL 是開放、以 XML 表示的內容授權標準。出版者可在授權文件中描述自動化使用的條件、付款要求與法律資訊；符合規格的用戶端可據此判斷是否取得使用內容的授權。[RSL 1.0 規格](https://rslstandard.org/rsl)於 2025 年 12 月 10 日以 Recommendation 狀態發布，代表規格已具備實作與部署的穩定性。

RSL 的命名與設計思路來自 RSS（Really Simple Syndication）。RSS 以統一格式發布內容更新；RSL 以統一格式發布授權條款。RSL 1.0 的官方發表資料列出 Associated Press、Vox Media、The Guardian、Stack Overflow、Cloudflare、Akamai 與 Creative Commons 等支持者（[RSL 1.0 發表資料](https://rslstandard.org/press/rsl-1-specification-2025)）。

RSL 與單純封鎖爬蟲的差別如下：

| 比較面向 | robots.txt 封鎖／放行 | RSL 授權宣告 |
| --- | --- | --- |
| 表達內容 | 某個爬蟲可否存取某些路徑 | 可處理哪些自動化用途、哪些使用者類別，以及付款或署名條件 |
| 選項 | 主要為允許或禁止 | 可設定條件，例如禁止訓練、允許付費爬取 |
| 對商業模式的影響 | 封鎖會限制該爬蟲的存取 | 可公開條款並保留後續授權協商空間 |
| 執行力 | 用戶端是否遵守取決於其實作與政策 | 宣告需由相容用戶端遵守；可搭配授權伺服器、加密或存取控制強制執行 |

網站管理者常會在 robots.txt 封鎖 GPTBot、CCBot 等爬蟲。這個作法直接，但也可能限制部分 AI 系統讀取內容的機會。RSL 可按用途細分，例如允許傳統搜尋索引、禁止模型訓練，並為 AI 即時檢索或引用設定授權條件；實際支援情況仍取決於各 AI 用戶端是否採用 RSL。

## RSL 的授權條款能涵蓋哪些 AI 使用情境

RSL 1.0 的核心條款可分為用途、使用者類別與付款／交換條件。出版者可用 `<permits>` 表示允許項目、用 `<prohibits>` 表示禁止項目，再以 `<payment>` 描述補償條件。以下依 [RSL 1.0 規格](https://rslstandard.org/rsl)整理。

**用途類（usage）**

| 規格值 | 官方定義重點 | 實務情境 |
| --- | --- | --- |
| `all` | 所有自動化處理，包含 AI 訓練與搜尋 | 整體允許或整體禁止 |
| `ai-all` | AI 系統的用途，包含訓練、推論、索引、檢索、生成、grounding、模型評估 | 一次處理所有 AI 用途 |
| `ai-train` | 訓練或微調 AI 模型 | 文章收進大型語言模型訓練資料 |
| `ai-input` | 作為 AI 模型輸入，例如 RAG、grounding 或產生生成式回答／搜尋摘要 | AI 搜尋讀取文章後生成答案 |
| `ai-index` | 收進 AI 系統的內部索引或檢索資料庫 | AI 服務先建索引，再依需求調用 |
| `search` | 建立搜尋索引並提供連結與短摘錄的搜尋結果，不包含 AI 生成摘要 | 保留傳統搜尋結果呈現 |

`search` 與 `ai-input` 分開定義，讓網站能保留傳統搜尋索引，同時為 AI 搜尋應用設定不同條件。

**使用者類（user）**

規格值包括 `commercial`（商業）、`non-commercial`（非商業）、`education`（教育）、`government`（政府）與 `personal`（個人）。例如研究型資料庫可對教育與非商業使用給予不同條件，商業 AI 公司則要求授權。`geo` 類型可用 ISO 3166-1 alpha-2 國家代碼或 `EU` 為特定地區設定限制。

**付費與交換條件（payment）**

| 規格值 | 意思 | 適合情境 |
| --- | --- | --- |
| `free` | 不要求付款或署名 | 希望擴大可用性的內容 |
| `attribution` | 使用者必須提供可見署名與有效的原始來源連結 | 重視品牌露出與來源引用 |
| `purchase` | 一次性付款 | 圖庫、報告等單件資產 |
| `subscription` | 定期付款以取得存取權 | 持續更新的資料或新聞 |
| `training` | 每次用於 AI 訓練時付款 | 內容用於模型訓練 |
| `crawl` | 每次爬取時付款 | 高頻被抓取的網站 |
| `use` | 每次內容貢獻於 AI 輸出時付款 | AI 回答實際使用內容 |
| `contribution` | 要求支持內容或內容生態系的金錢或實物貢獻 | 非商業知識與開放內容 |

`<amount>` 可指定幣別與金額，`<standard>` 可連結標準授權框架，`<custom>` 可指向出版者的授權頁。`<copyright>` 與 `<terms>` 可補充權利人及人類可閱讀的條款連結。

官方規格示範可禁止模型訓練，並對每次爬取設定 0.015 美元的付款條件：

“`xml
<rsl xmlns="https://rslstandard.org/rsl">
<content url="/" server="https://api.example.com">
<license>
<prohibits type="usage">ai-train</prohibits>
<payment type="crawl">
<standard>https://example.com/pay-per-crawl</standard>
<amount currency="USD">0.015</amount>
</payment>
</license>
</content>
</rsl>`“

可先決定哪些用途不能允許，再決定其餘用途採免費、署名或付費。條款數量越多，後續管理與驗證成本也會提高。

### 從 robots.txt 到授權伺服器的運作流程

RSL 的流程可分為宣告、發現、授權與存取控制。單獨發布條款可讓條件被發現；若要讓受保護內容只提供給已授權用戶端，還需要授權伺服器、加密或伺服器／CDN 控制。

1. **網站設定授權文件並公開位置**

網站將 RSL XML 文件放上伺服器，並用關聯機制告知文件位置。RSL 規格支援 robots.txt 的 `License: https://example.com/license.xml` 指令、HTTP `Link` 標頭、HTML `<link>` 或 `<script>`、RSS 模組，以及 XMP、ID3、EPUB、PNG iTXt 等檔案中繼資料（[RSL 關聯機制](https://rslstandard.org/rsl)）。`License:` 是 RSL 定義、可與 Robots Exclusion Protocol 一起使用的指令。

1. **AI 系統讀取條款**

相容的 RSL 用戶端必須找到對應授權文件、解析 XML，並在處理內容前遵守用途、使用者、地區、付款、署名與報告要求。未取得有效 RSL 文件的資源，依 RSL 規格應視為未授權。

1. **向授權伺服器取得授權**

`<content>` 設定 `server` 屬性時，用戶端必須向指定的 License Server 取得授權，即使付款類型為 `free` 或 `attribution`。OLP 使用 OAuth 2.0 client authentication，並定義 `/token`、`/introspect`、`/key` 端點；後者用於受 Encrypted Media Standard 保護的資產（[Open License Protocol](https://rslstandard.org/api)）。

1. **使用與紀錄**

取得授權後，用戶端依條款處理內容。付款、計費、註冊與服務層級政策屬於各 License Server 的實作範圍；網站可透過伺服器紀錄與授權系統追蹤已授權的請求。

| 階段 | 性質 | 網站能掌握到的程度 |
| --- | --- | --- |
| robots.txt `License:` 指令、HTML／HTTP 宣告 | 技術宣告 | 提供條款位置，仍需用戶端實作支援 |
| AI 系統讀取 XML 條款 | 用戶端合規 | 可由相容用戶端執行，網站無法只靠宣告證明所有爬蟲都遵守 |
| 授權伺服器核發權杖、加密內容 | 授權執行 | 可驗證權杖，並限制受保護資產的存取 |
| 付費牆、CDN 規則配合 | 存取控制 | 可在伺服器或 CDN 層拒絕未符合條件的請求 |

RSL 將 OLP、Crawler Authorization Protocol 與 Encrypted Media Standard 定義為可選擴充。若網站只在 robots.txt 加入 `License:`，可觀察伺服器紀錄中相關用戶端的行為，但不應假定所有爬蟲都已接受或履行條款。

## 出版者導入 Really Simple Licensing 前要先判斷的三件事

RSL 的 XML 宣告可快速建立，但導入前的權利、商業與分流決策更重要。以下三項若未釐清，條款可能與實際營運衝突。

**判斷一：內容權利歸屬是否清楚**

授權前應確認自己確實具備授權權利。導入前可盤點：

- 文章是內部撰寫、外包撰稿還是投稿？合約是否約定著作權與再授權範圍？
- 圖片是自行拍攝、向圖庫購買，還是由合作方提供？既有圖庫授權是否涵蓋此類再授權？
- 使用者生成內容（留言、論壇、評論）的權利，網站條款涵蓋到什麼程度？
- 轉載或聯合發布內容的原始權利人是誰？

權利不明確的區塊可先排除於 RSL 授權範圍，或只表達禁止的使用情境。

**判斷二：授權目標是什麼**

網站導入 RSL 的目的會影響條款方向：

| 授權目標 | 條款方向 | 適合的網站 |
| --- | --- | --- |
| 擴大 AI 搜尋曝光 | `ai-input` 設為免費或僅需署名 | 品牌官網、B2B 內容行銷網站 |
| 保護核心資產 | 禁止 `ai-train`，其他用途另設條件 | 獨家研究、付費內容 |
| 建立授權收入管道 | 對訓練、爬取或使用設定計費 | 大型媒體、專業資料庫 |
| 支持非商業共享但要求回饋 | 非商業用途免費，商業用途另設條件或採 contribution | 開放知識、教育型內容 |

同一網站可依目錄分別設定，例如部落格文章開放 AI 引用，付費報告區禁止訓練；較具體的條款會優先於較廣泛的條款。

**判斷三：收益與曝光要怎麼取捨**

授權條件愈嚴格，部分 AI 系統可能愈少使用這些內容。仰賴自然流量與品牌認知的網站，可先評估對 `ai-input` 收費是否符合其內容策略；擁有獨家數據的網站，則可評估免費開放與付費授權的取捨。

可檢查 GSC 的曝光與 CTR、GA4 中可識別的參照流量，以及伺服器紀錄裡 AI 爬蟲的抓取頻率，再判斷哪些內容適合授權、付費或維持封鎖。RSL 不保證帶來收入，也無法單獨阻止所有未授權使用；它是內容授權策略中的一項工具。

## RSL 與平台型 AI 內容付款方案有何不同

出版者除 RSL 外，也可考慮特定平台的 AI 爬取付費方案，或直接與 AI 公司簽訂商務授權。

Cloudflare 的 Pay Per Crawl 是平台型方案之一，於 2025 年 7 月公布，目前官方文件標示為 closed beta。網站可依 AI 爬蟲設定 Block、Charge 或 Allow；遭收費保護的頁面會回傳 HTTP 402 Payment Required 與價格資訊，合格爬蟲在附上付款與驗證資訊後可取得 HTTP 200 回應（[Cloudflare：Pay Per Crawl](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/)）。RSL 的 `<accepts>` 元素可宣告如 `application/x402+json` 的付款協定，因此 RSL 與平台付款方案可搭配，但實際互通性要依各產品支援度確認。

| 比較面向 | RSL 開放標準 | 平台型付款方案（如 CDN 付費爬取） | 直接商務授權 |
| --- | --- | --- | --- |
| 控制權 | 出版者自訂條款，可自建或選用授權伺服器 | 規則和結算由平台決定，出版者在平台提供的選項內設定 | 雙方協商，條件最有彈性 |
| 適用範圍 | 相容 RSL 的 AI 用戶端 | 經過該平台且支援方案的爬蟲 | 僅限簽約的 AI 公司 |
| 技術門檻 | 需撰寫 XML 並設定宣告位置，強制執行要另外建置 | 較低，多半在後台設定即可 | 依合約需求，可能要提供 API 或資料匯出 |
| 透明度 | 條款公開，任何人都能讀取 | 價格與規則可見程度依平台與方案而定 | 合約內容通常不公開 |
| 適合對象 | 想用統一語言對外宣告條件的出版者 | 已使用該平台服務且希望試行收費的網站 | 有議價能力的大型媒體或資料擁有者 |
| 未確定處 | AI 用戶端的採用與合規程度仍在發展 | 綁定單一平台，跨平台一致性有限 | 小型網站不一定容易取得談判機會 |

RSL Collective 是非營利的集體權利組織，主張透過 RSL 標準為出版者、創作者與 AI 公司建立標準化授權與權利金機制（[RSL Collective](https://rslcollective.org/about)）。RSL 1.0 的支持名單包括多種出版與基礎設施組織；個別 AI 公司是否採用與如何履約，仍須以其公開技術與商務政策為準。

AI 內容授權的技術標準、平台方案與各地法律都在發展。可先用 RSL 清楚表達內容條件，同時保留平台方案或直接授權的選擇空間；涉及著作權歸屬、跨國使用或高價值內容時，應取得合格法律專業意見。

## 常見問題

### Really Simple Licensing 會取代 robots.txt 嗎

不會。RSL 在既有爬蟲控制之外補上授權資訊。RSL 1.0 可在 robots.txt 加入 `License:` 指令，指向 RSL 授權文件；原本的 `User-agent`、`Disallow`、`Allow` 規則仍維持各自的存取控制語意。

兩者可並用：robots.txt 管理爬蟲能否存取路徑，RSL 說明相容用戶端在存取與處理內容時適用的條件。若某個 AI 爬蟲不得存取特定目錄，仍需保留對應的 robots.txt 或伺服器端封鎖規則（[RSL robots.txt 關聯規則](https://rslstandard.org/rsl)）。

### 導入 RSL 是否代表 AI 公司一定會付費

不代表。RSL 讓 AI 系統能讀取出版者的條件；對方是否支援 RSL、是否取得授權及是否付款，取決於用戶端與授權伺服器的實作。RSL 的宣告可搭配付費牆、CAP、OLP 或 CDN／伺服器層存取控制。

想提高條款的實際效力，可採取以下做法：

- 對受保護內容設定 License Server 與加密，讓相容用戶端必須先取得權杖與解密金鑰。
- 搭配 CDN 或伺服器層的存取控制，拒絕未符合條件的爬蟲請求。
- 對重要授權對象另簽書面契約，載明使用範圍、計費方式與違約處理。

### 哪些內容網站適合先研究 RSL

內容有獨特價值且權利歸屬清楚的網站，通常較適合先研究 RSL。可依下表盤點：

| 網站類型 | 可授權資產 | 優先盤點方向 |
| --- | --- | --- |
| 新聞與專業媒體 | 原創報導、專題、評論 | 撰稿合約權利歸屬、即時新聞與長青內容的差別待遇 |
| 資料庫與研究型網站 | 統計數據、產業報告、規格資料 | 哪些資料是獨家整理、是否要區分商業與教育用途 |
| 圖片與影音網站 | 攝影作品、插圖、影片、音訊 | 檔案中繼資料能否嵌入 RSL、是否需要加密派送 |
| 知識型社群與問答平台 | 使用者貢獻內容 | 會員條款是否涵蓋對外授權 |
| 教育與出版業者 | 課程、電子書、教材 | 付費內容範圍、EPUB 中繼資料設定 |
| B2B 品牌內容網站 | 技術文章、案例、白皮書 | 希望被 AI 引用的內容可設為免費或需署名 |

盤點時可先列出網站主要目錄、每類內容的權利來源與目前流量表現，再從權利最清楚、定位最明確的一個區塊開始試行 RSL 條款。之後觀察伺服器紀錄中 AI 爬蟲行為，以及 GSC、GA4 的可量測曝光與參照流量，再決定是否擴大到整個網站。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RSL 1.0 Specification](https://rslstandard.org/rsl)：用途、使用者、付款詞彙、RSL 關聯機制、授權伺服器與強制執行規格。
- [Open License Protocol](https://rslstandard.org/api)：OAuth 2.0 驗證、`/token`、`/introspect` 與 `/key` 端點。
- [RSL 1.0 發表資料](https://rslstandard.org/press/rsl-1-specification-2025)：發布日期、Recommendation 狀態與支持組織。
- [Cloudflare Pay Per Crawl](https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/)：closed beta 狀態、HTTP 402、按爬取收費與平台角色。
- [RSL Collective](https://rslcollective.org/about)：組織定位與授權機制說明。
