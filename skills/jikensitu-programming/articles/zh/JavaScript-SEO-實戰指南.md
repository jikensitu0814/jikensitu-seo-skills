# JavaScript SEO 實戰指南

[己見室原文](https://jikensitu.com/seo-knowledge/javascript-seo/) · 2026-12-07 UTC · [主題參考](../../references/frontend.md)

網站改版成 React、Vue 或無頭 CMS 之後，前台畫面看起來一切正常，GSC 卻出現大量「已檢索 – 目前尚未建立索引」，或者產品頁在搜尋結果中只剩一段空白摘要。這通常代表搜尋引擎拿到的內容和使用者看到的畫面不一樣。可依序從概念、渲染架構、訊號一致性與上線驗證流程，判斷 JavaScript 網站的搜尋可見性並安排修正優先順序。

## JavaScript SEO 的重點是讓重要內容可被抓取與索引

簡單來說，JavaScript SEO 要處理的是：當網站內容由 JavaScript 產生或組裝時，搜尋引擎能不能取得、處理並索引頁面上真正重要的內容。Google 處理 JavaScript 頁面分成三個階段：檢索（Crawling）、轉譯（Rendering）、建立索引（Indexing）。Googlebot 會先抓取原始 HTML，回傳 200 狀態碼且沒有被 noindex 排除的頁面，會排入轉譯佇列，由無頭 Chromium 執行 JavaScript，再根據轉譯後的 HTML 建立索引。
（資料來源：[Google 搜尋中心：JavaScript SEO 基本概念](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)）

這個流程對以下幾類網站影響特別大：

| 網站類型 | 常見架構 | 主要風險 |
| --- | --- | --- |
| SPA（單頁應用程式） | React、Vue、Angular 用戶端渲染 | 初始 HTML 幾乎只有空的 `<div id="app">`，內容、連結、標題全靠 JS 產生 |
| 動態內容網站 | 電商列表、篩選頁、會員推薦區 | 內容依 API 回應載入，API 慢或失敗時轉譯結果不完整 |
| 無頭 CMS 網站 | Contentful、Strapi 等搭配前端框架 | 內容與前台分離，meta、canonical、結構化資料容易在串接時遺漏 |

篩選器、購物車、即時搜尋、互動圖表都可由 JavaScript 提供使用體驗，Google Search 也會以 evergreen Chromium 處理 JavaScript 頁面。問題通常出在實作方式：核心文字要等 API 回來才出現、連結寫成 `onclick` 事件、錯誤頁一律回 200、canonical 被前端改成別的網址。診斷時應先確認搜尋引擎取得的版本是否含有重要內容與訊號，再判斷框架與渲染策略。

## 依核心內容的更新頻率選擇渲染策略

渲染策略是 JavaScript SEO 最根本的架構選擇，決定內容在哪裡、什麼時候變成 HTML。同一個網站裡，不同頁面可以用不同策略，沒必要全站套同一種解法。

常見的渲染方式如下：

| 渲染方式 | 運作方式 | 適合頁面 | SEO 影響 |
| --- | --- | --- | --- |
| CSR（用戶端渲染） | 瀏覽器下載 JS 後才產生內容 | 會員後台、儀表板、登入後功能 | 初始 HTML 內容少，依賴 Google 轉譯 |
| SSR（伺服器端渲染） | 每次請求由伺服器產生完整 HTML | 價格、庫存常變動的商品頁、新聞頁 | 初始 HTML 就有內容，但伺服器負擔較高 |
| SSG（靜態網站產生） | 建置時預先產生 HTML | 部落格、說明文件、服務介紹頁 | 速度快、內容穩定，更新需重新建置 |
| ISR／混合輸出 | 靜態頁定期或按需重新產生 | 大量商品頁、分類頁 | 兼顧速度與更新頻率 |

判斷哪些頁面要優先把可索引內容放進初始 HTML，可以問三個問題：

1. **這個頁面需要從搜尋帶來流量嗎？** 需要的話（產品頁、分類頁、文章頁、服務頁），核心內容應出現在初始 HTML。登入後頁面、結帳流程通常不需要。
2. **內容多久更新一次？** 一年改幾次的服務頁適合 SSG；每天變動價格的商品頁適合 SSR 或 ISR；每秒變化的即時報價區塊可以留給用戶端更新，但頁面主體仍要能被索引。
3. **互動需求有多重？** 重度互動的工具頁可以用 CSR 處理互動，同時用 SSR 輸出標題、說明文字與 FAQ 這些可被搜尋的內容。

延伸閱讀｜[CSR 和 SSR 的 SEO 差異](https://jikensitu.com/seo-knowledge/csr-vs-ssr-seo/)

Google 官方也建議優先考慮伺服器端渲染、靜態渲染或搭配 hydration 的做法，因為這些方式讓使用者和爬蟲都能更快拿到內容。
（資料來源：[web.dev：Rendering on the Web](https://web.dev/articles/rendering-on-the-web)）

### 別把互動需求誤判成必須用 CSR 載入核心內容

實務上常見的狀況是：團隊因為頁面有篩選、切換規格、加入購物車等功能，就把整頁做成 CSR，連商品名稱、說明、H1 都等 JS 執行後才出現。其實互動和內容可以分開處理。

以電商商品頁為例，可以這樣分：

| 元素 | 建議輸出方式 | 原因 |
| --- | --- | --- |
| H1、商品名稱、商品說明 | 初始 HTML | 直接影響搜尋引擎對頁面主題的理解 |
| 價格、規格表 | 初始 HTML（SSR 或 ISR 更新） | 影響搜尋摘要與商品結構化資料 |
| 主要導覽、麵包屑、分類連結 | 初始 HTML | 影響爬蟲發現其他頁面與理解網站階層 |
| 規格切換、數量選擇、加入購物車 | 用戶端 JS | 純互動行為，不影響搜尋理解 |
| 個人化推薦、瀏覽紀錄 | 用戶端 JS | 每位使用者不同，也不需要被索引 |

採用 hydration 的框架（Next.js、Nuxt、Remix 等）都能做到先輸出 HTML、再在瀏覽器掛上互動行為，所以保留互動體驗不必犧牲可索引性。

至於動態渲染（對爬蟲提供預先渲染的 HTML，對使用者提供 CSR 版本），Google 已明確說明它是權宜做法，不適合當成長期方案，因為要多維護一套渲染服務，兩個版本也容易出現落差。如果網站暫時無法重構，可以用動態渲染先解決索引問題，同時把 SSR、SSG 或混合輸出排進長期架構規劃。
（資料來源：[Google 搜尋中心：動態轉譯是一種權宜做法](https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering)）

## 讓網址、內容與訊號在渲染前後保持一致

就算內容能被渲染，SEO 訊號在原始 HTML 和渲染後 HTML 之間互相矛盾，搜尋引擎還是可能誤判。JavaScript 網站最常遺漏或出錯的訊號有這幾項：

| 訊號 | 正確狀態 | 常見錯誤 |
| --- | --- | --- |
| `<title>` 與 meta description | 每頁獨立、描述該頁內容 | 全站共用同一組 title，路由切換後才用 JS 改寫 |
| canonical | 每頁單一、指向正確網址 | 原始 HTML 指向首頁，JS 再改成本頁，或出現兩個 canonical |
| 內部連結 | `<a href="/path">` | 用 `<div onclick>` 或 `<span>` 觸發路由 |
| HTTP 狀態碼 | 正常頁 200、不存在頁 404／410、搬移頁 301 | 所有路由都回 200 |
| robots meta | 原始 HTML 就設定正確 | 原始 HTML 寫 noindex，想靠 JS 移除 |

有兩點要特別留意。Google 建議 JavaScript 設定的 canonical 要和原始 HTML 一致，避免出現多個互相衝突的標準網址。另外，Google 在原始 HTML 看到 `noindex` 時可能跳過轉譯，用 JavaScript 移除 noindex 就不一定有效，所以索引設定最好直接寫在原始 HTML。
（資料來源：[Google 搜尋中心：JavaScript SEO 基本概念](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)）

檢查方式很直接，就是比對兩個版本：

1. **原始 HTML**：瀏覽器按「檢視網頁原始碼」（`view-source:`），或用 `curl` 抓取頁面。這是爬蟲第一眼看到的版本。
2. **渲染後 HTML**：用 GSC 網址審查的「測試線上網址」查看轉譯後 HTML，或用 Chrome 開發者工具的 Elements 面板。

兩邊逐項比對 title、description、canonical、H1、主要內文與連結。前端畫面正常只能證明瀏覽器執行成功，無法證明 Googlebot 取得的結果相同，比如 API 對爬蟲限流、資源被 robots.txt 封鎖、渲染逾時等，都只會在爬蟲端出現。

### 用可抓取連結與正確回應避免 SPA 索引死角

Google 主要透過 `<a>` 元素的 `href` 屬性發現新網址。下面這些寫法的差別很關鍵：

“`html
<!– 可被抓取 –>
<a href="/products/running-shoes">跑鞋</a>

<!– 無法可靠被抓取 –>
<span onclick="goTo('/products/running-shoes')">跑鞋</span>
<a onclick="goTo('/products/running-shoes')">跑鞋</a>
<a href="#/products/running-shoes">跑鞋</a>
“`

框架提供的路由元件（例如 Next.js 的 `<Link>`、Vue Router 的 `<router-link>`）預設都會輸出帶 `href` 的 `<a>`，問題通常出在自訂按鈕元件或卡片整塊綁點擊事件的地方。
（資料來源：[Google 搜尋中心：讓連結可供檢索](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)）

路由方面，每個主要內容頁都應有能獨立存取的網址。以 `#/about` 這種 hash 片段承載主要內容，Google 通常會忽略 `#` 後面的部分，把它們都視為同一頁。改用 History API 路由（`/about`），並確認直接在瀏覽器輸入這個網址時，伺服器能正確回應該頁內容，而不是跳回首頁。

狀態碼是 SPA 最常見的死角。CSR 架構下伺服器對所有路徑都回傳同一個 `index.html` 與 200，查無資料的頁面只在畫面上顯示「找不到商品」。Google 會把這類頁面判為 soft 404：狀態碼說成功，內容卻是錯誤頁。Google 建議的兩種處理方式：

- 用 JavaScript 導向伺服器端會回傳 404 的網址（例如 `/not-found`）。
- 在錯誤狀態下動態加入 `<meta name="robots" content="noindex">`。

採用 SSR 的網站可以更直接地讓伺服器在查無資料時回傳 404 或 410。要分辨真正錯誤頁和 soft 404，可以在 GSC 的「網頁索引」報告中查看「Soft 404」類別，再抽樣用網址審查確認：如果頁面其實有內容卻被判為 soft 404，通常是渲染時 API 失敗或內容過少；如果頁面確實不存在，就修正回應狀態碼。

### 將延遲載入與結構化資料納入內容可見性檢查

延遲載入（lazy loading）可以減輕首次載入負擔，適合用在首屏以下的圖片、留言區、相關推薦等次要區塊。主要文字、重要圖片資訊與結構化資料則不應等使用者捲動、點擊或其他互動後才出現，因為 Googlebot 不會點擊按鈕，也不會像使用者一樣捲動，靠這些互動觸發的內容可能完全不會被看到。

實作上建議：

- 圖片使用原生 `loading="lazy"` 或 IntersectionObserver，別只綁 scroll 事件。
- 首屏主圖（通常也是 LCP 元素）不要延遲載入。
- 「展開更多」的內容若需要被索引，應已存在於 DOM 中，用 CSS 收合，不要點擊後才向 API 取得。
- 無限捲動列表要搭配有獨立網址的分頁（例如 `?page=2`），並以 `<a href>` 連結串起來。

（資料來源：[Google 搜尋中心：修正延遲載入的內容](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading)）

結構化資料也一樣。很多網站的 JSON-LD 由前端元件產生，程式碼放在專案裡，工程師就預設 Google 讀得到。實際上元件可能只在特定條件下渲染，或資料欄位依賴的 API 在爬蟲請求時回傳空值，結果輸出一個 `price` 為空的 Product 標記。驗證時要看渲染後的 HTML 中 JSON-LD 是否完整，欄位值是否和畫面上顯示的一致。Google 支援用 JavaScript 產生的結構化資料，前提是渲染後能正確取得。
（資料來源：[Google 搜尋中心：使用 JavaScript 產生結構化資料](https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript)）

## 把 JavaScript SEO 驗證納入每次上線流程

JavaScript 網站的 SEO 問題常常在一次看似無關的前端更新後出現，例如換了路由套件、調整 API 快取、改寫共用 Layout 元件。建議把下面的流程固定在部署前後執行：

1. **挑選高價值頁面**
   - 動作：從各頁面範本（首頁、分類頁、商品頁、文章頁、服務頁）各挑 2–3 個代表網址，加上 GSC 中點擊數最高的頁面。
   - 必要條件：已有頁面範本清單與 GSC 成效資料。
   - 完成確認：形成一份 10–30 個網址的固定檢查清單，每次上線沿用。

1. **檢查原始碼與渲染後內容**
   - 動作：逐一比對原始 HTML 與渲染後 HTML 的 title、description、canonical、H1、主要內文、內部連結與 robots meta。
   - 必要條件：可存取測試站或正式站，並能使用 `curl` 或開發者工具。
   - 完成確認：核心內容與訊號在原始 HTML 中已存在（SSR／SSG 頁面），或至少在渲染後完整且一致（CSR 頁面），沒有衝突的 canonical 或 noindex。

1. **用 Google Search Console 確認 Google 取得的結果**
   - 動作：以網址審查工具的「測試線上網址」查看轉譯後 HTML、螢幕截圖與「更多資訊」中的載入失敗資源；上線後追蹤「網頁索引」報告的變化。
   - 必要條件：擁有 GSC 資源權限，頁面已部署到公開網址。
   - 完成確認：轉譯後 HTML 包含主要內容，沒有關鍵 JS／CSS／API 被封鎖，索引報告沒有異常增加的排除項目。

（資料來源：[Search Console 說明：網址審查工具](https://support.google.com/webmasters/answer/9012289)）

1. **測試結構化資料**
   - 動作：用 Rich Results Test（複合式搜尋結果測試）檢查代表頁面，確認 JSON-LD 在渲染後被偵測到且沒有錯誤。
   - 必要條件：頁面有部署 Product、Article、FAQ、Breadcrumb 等結構化資料。
   - 完成確認：工具偵測到預期的項目類型，必填欄位完整，數值和畫面內容一致。

（資料來源：[Google 複合式搜尋結果測試](https://search.google.com/test/rich-results)）

1. **追蹤載入與互動體驗**
   - 動作：用 PageSpeed Insights 查看 LCP、INP、CLS，並在 GSC 的「核心網頁指標」報告觀察範本層級的趨勢。
   - 必要條件：頁面有足夠實際使用者資料（CrUX）；資料不足時先參考 Lighthouse 實驗室數據。
   - 完成確認：核心範本沒有因這次上線出現指標明顯退步。

（資料來源：[web.dev：Core Web Vitals](https://web.dev/articles/vitals)）

遇到以下情況，就該由工程與 SEO 一起排查，不要只由其中一方處理：

- 原始 HTML 與渲染後內容落差大，但測試站和正式站表現不同。
- 網址審查顯示 API 請求失敗或資源載入逾時。
- 上線後一週內「已檢索 – 目前尚未建立索引」或 Soft 404 明顯增加。
- 結構化資料在本機正常，GSC 卻偵測不到。

### 優先修正影響核心頁面的落差而非追逐單一分數

檢查出來的問題通常很多，資源有限時可以依照影響程度排序：

| 優先級 | 問題類型 | 判斷依據 | 會影響的指標 |
| --- | --- | --- | --- |
| P1 | 重要頁面內容遺失 | 渲染後 HTML 缺少 H1、主要內文、商品資訊 | 收錄、排名、搜尋摘要 |
| P1 | 不可抓取的連結 | 主要導覽或分類連結沒有 `href` | 新頁面被發現的速度、內部權重傳遞 |
| P1 | 錯誤狀態碼 | 不存在頁回 200、正常頁回 404、canonical 衝突 | 索引數量、重複內容 |
| P2 | 索引異常 | GSC 排除項目大量增加 | 有效索引頁面數 |
| P3 | 渲染延遲的 JavaScript 負擔 | bundle 過大、長任務多、第三方腳本阻塞 | LCP、INP、轉譯穩定度 |

P1 問題直接決定頁面能不能被找到、被正確理解，修好通常能看到最明確的收錄變化。P3 的 JavaScript 效能問題也要處理，但它要在內容與訊號都正確之後才發揮作用。

Lighthouse 分數適合用來定位問題，比如找出哪個腳本阻塞主執行緒、哪張圖片拖慢 LCP。它是單次、模擬環境下的實驗室數據，不代表真實使用者體驗，也不會告訴你 Google 有沒有收錄頁面。實務上常見的狀況是：團隊花兩週把 Lighthouse 從 70 分拉到 95 分，商品頁的描述卻始終沒出現在渲染後 HTML 中。判讀時，把 Lighthouse 分數、GSC 網址審查的渲染結果、索引報告與 CrUX 實際使用者數據放在一起看，才能確認問題真的影響到搜尋可見性。
（資料來源：[web.dev：實驗室數據與實際數據的差異](https://web.dev/articles/lab-and-field-data-differences)）

## 常見問題

### React 或 Vue 網站能做好 SEO 嗎

可以。框架本身不會決定 SEO 成敗，關鍵是每個頁面的核心內容、內部連結、標題、canonical 與狀態碼能不能被穩定取得。React 生態有 Next.js、Remix，Vue 生態有 Nuxt，都支援 SSR、SSG 與混合輸出。如果現有網站是純 CSR 的 SPA，建議先盤點哪些頁面需要搜尋流量，再針對這些頁面導入伺服器端或靜態輸出，大多不需要換框架。部落格與說明頁可以用 SSG，商品頁用 SSR 或 ISR，會員功能繼續維持 CSR。

### Google 能轉譯 JavaScript 是否就不必做 JavaScript SEO

Google 能轉譯 JavaScript，但不保證每個頁面都能及時、完整地被理解。轉譯需要額外資源，頁面可能在佇列中等待；JS、CSS 或 API 被 robots.txt 封鎖時，轉譯結果會缺內容；API 回應太慢或出錯，Googlebot 看到的可能是載入中的空殼。其他搜尋引擎可能選擇忽略 JavaScript，因此核心內容放在初始 HTML，通常能讓使用者與爬蟲更快取得內容。仍應定期檢查資源能否取得、渲染是否完成，以及重要內容是否過度依賴延遲載入或互動觸發。

### JavaScript SEO 會直接提升排名嗎

不會直接提升。JavaScript SEO 的目標是排除抓取、渲染與索引的障礙，讓既有內容和頁面訊號有機會被 Google 正確理解。頁面內容若本身不符合搜尋需求，技術修好後排名也不會自動上升；反過來說，內容品質很好但被 JS 擋住的網站，修正後常能看到明顯的收錄與流量回升。評估成效時，建議追蹤三類資料：GSC 網頁索引報告中有效頁面與排除原因的變化、網址審查中核心範本的渲染完整性，以及核心頁面在 GSC 的曝光與點擊趨勢，並以修正前後各 4–8 週的資料比較。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Search Central：JavaScript SEO 基本概念](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)：驗證 Google 的 JavaScript 處理流程、canonical、HTTP 狀態碼、History API、robots meta 與結構化資料原則。
- [Google Search Central：動態轉譯是一種權宜做法](https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering)：驗證動態轉譯並非長期建議方案，以及 SSR、靜態輸出與 hydration 的替代方向。
- [Google Search Central：讓連結可供檢索](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)：驗證內部連結須使用可檢索的 `<a href>`。
- [Google Search Central：修正延遲載入的內容](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading)：驗證延遲載入內容的可檢索實作原則。
- [Google Search Central：使用 JavaScript 產生結構化資料](https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript)：驗證 JavaScript 產生 JSON-LD 的測試要求。
- [Search Console 說明：網址審查工具](https://support.google.com/webmasters/answer/9012289)：驗證轉譯結果與已檢索頁面的檢查方式。
- [web.dev：Core Web Vitals](https://web.dev/articles/vitals)：驗證 LCP、INP 與 CLS 的效能監測用途。
- [web.dev：實驗室數據與實際數據的差異](https://web.dev/articles/lab-and-field-data-differences)：驗證 Lighthouse 實驗室資料與 CrUX 實際使用者資料的差異。
