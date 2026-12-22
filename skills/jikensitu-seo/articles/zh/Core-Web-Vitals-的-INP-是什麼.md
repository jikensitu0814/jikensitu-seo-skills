# Core Web Vitals 的 INP 是什麼？

[己見室原文](https://jikensitu.com/seo-knowledge/core-web-vitals-inp/) · 2026-12-07 UTC · [主題參考](../../references/technical.md)

網站看起來明明打開了，但點按鈕沒反應、下拉選單卡一下才動、表單輸入時字都慢半拍。這些「操作起來怪怪的」時刻，其實正是 Google 用來衡量網站體驗的重要訊號之一。Core Web Vitals 從 2024 年 3 月起把 INP（Interaction to Next Paint）納入正式指標，用來衡量使用者互動後，瀏覽器多快能把下一個畫面回饋呈現出來。這篇會把 INP 的定義、分數區間、優化方向與常見量測工具整理清楚，讓你在檢查網站健康度時知道該看哪些數字、從哪裡下手。

## Core Web Vitals / INP 為什麼重要？別只看速度，互動順不順也會影響體驗

[Core Web Vitals](https://web.dev/articles/vitals) 是 Google 用來觀察網站使用者體驗品質的核心指標組合，包含衡量載入速度的 LCP、衡量視覺穩定度的 CLS，以及衡量互動反應的 INP。這三項會反映在 PageSpeed Insights、Chrome User Experience Report（CrUX）與 Search Console 的相關報告中，也屬於 Google 頁面體驗評估會參考的訊號之一。

在這三項裡，[INP](https://web.dev/articles/inp) 是最貼近「互動當下感受」的指標。頁面打開快，只代表使用者「看得到」內容；INP 觀察的是使用者點擊、按鍵、觸控之後，畫面能不能快速提供可感知的回饋。簡單來說，LCP 像是餐廳上菜快不快，INP 則像是你舉手點餐後，服務生多久才轉頭回應。前者決定第一印象，後者決定整段體驗的流暢感。

實務上常見的狀況是，網站在 Lighthouse 或 PageSpeed Insights 拿到不錯的載入分數，但真實使用者仍反映「按了沒反應」「一直等」。這通常代表互動流程、JavaScript 執行或畫面更新仍有瓶頸。像是購物網站加入購物車按鈕卡住、部落格文章切換分頁延遲、表單送出後畫面沒有立即回饋，都可能反映在 INP 數據上。對 SEO 而言，Core Web Vitals 不是保證排名上升的單一開關，但它會影響頁面體驗判讀，也可能連帶影響跳出率、停留時間與轉換效率。

## INP 分數怎麼看？200 毫秒、500 毫秒代表什麼差異

Google 目前公布的 INP 分數區間，是以真實使用者資料中的第 75 百分位數作為判斷基準，並分別檢視行動裝置與桌機資料。三個區間的判斷方式如下：

| INP 分數 | 判定等級 | 使用者感受 |
| --- | --- | --- |
| ≤ 200 毫秒 | 良好（Good） | 點擊、切換、輸入幾乎沒有察覺延遲，操作流暢 |
| > 200 毫秒且 ≤ 500 毫秒 | 需改善（Needs Improvement） | 開始出現延遲感，複雜互動明顯拖慢 |
| > 500 毫秒 | 不良（Poor） | 使用者會感覺網站卡頓、按鈕沒反應，容易離開 |

值得留意的是，INP 不是只看單一次點擊，而是在整段瀏覽期間觀察點擊、觸控與鍵盤輸入等互動延遲，再回報一個能代表整體互動反應的數值。多數頁面會回報最慢的一次互動；如果某個頁面互動次數很多，INP 會忽略部分極端值，避免少數偶發卡頓過度扭曲結果。

這種計算方式代表：只要頁面上有一個常被點的按鈕反應慢，就可能把整個頁面的 INP 拉到需改善或不良區間。實務上常見的狀況是，行銷活動頁的 CTA、部落格的搜尋框、電商的規格選擇按鈕，這些「高頻互動點」最容易讓分數失守。檢查 INP 時，別只看整體分數，順便盤點使用者在頁面上一定會按哪些地方，通常就能更快鎖定要優化的元件。

## 要改善 INP，先從這 3 個卡住網站互動的環節下手

INP 的延遲可以拆成三個階段來看，理解這三段之後，優化方向就會清楚很多。

**輸入延遲（Input Delay）**：使用者點下去之後，瀏覽器要花多久才開始執行對應的事件處理。這段時間常常被主執行緒上的其他任務占用，例如載入時大量執行的第三方追蹤腳本、廣告碼、A/B 測試工具，都會讓瀏覽器來不及回應點擊。

**事件處理時間（Processing Duration）**：實際執行事件處理程式的時間。如果按鈕背後綁了一堆邏輯，例如同時觸發表單驗證、狀態管理、API 呼叫、動畫效果，處理時間就會被拉長。過度依賴大型 JavaScript bundle、沒有拆分程式碼、單一函式做太多事，都是常見原因。

**呈現延遲（Presentation Delay）**：事件處理完成後，瀏覽器要把新畫面繪製出來的時間。DOM 過度龐大、樣式計算與版面配置成本過高、重排（reflow）與重繪（repaint）頻繁，都會讓最後這一步慢下來。

實務上可以先從這幾個方向盤點：

- 檢查頁面載入的第三方腳本是否過多，能延後載入的就用 `defer`、`async` 或 lazy load。
- 用 Chrome DevTools 的 Performance 面板錄一段互動，看主執行緒是否被長任務卡住，尤其是腳本載入、解析、編譯與執行階段。
- 拆解大型 JavaScript bundle，把非關鍵程式碼延到真正需要互動時再載入。
- 減少單一元件同時觸發的狀態更新，必要時把非關鍵工作延後到下一個 task 或空閒時間處理。
- 精簡 DOM 結構，避免一次渲染過多節點；動畫優先使用 CSS `transform` 與 `opacity`，降低版面重算成本。

## Core Web Vitals / INP 常見問題 FAQ

### core web vitals 是什麼？

Core Web Vitals 是 Google 提出的一組使用者體驗指標，用來衡量網站在載入速度、互動反應與視覺穩定度上的表現。目前包含三項：LCP（Largest Contentful Paint）看主要內容多久出現、INP（Interaction to Next Paint）看互動反應多快、CLS（Cumulative Layout Shift）看畫面會不會亂跳。三者會出現在 Search Console 的網站使用體驗核心指標報告，也會被納入頁面體驗訊號，是 SEO 檢查網站健康度時必看的基本盤。

### INP 和 FID 有什麼不同？

FID（First Input Delay）只看「第一次」互動的輸入延遲，而且只計算使用者互動到瀏覽器開始處理事件的那一段時間；INP 則觀察頁面生命週期中的互動，包含輸入延遲、事件處理與下一次畫面呈現三個階段。簡單來說，FID 像是只評估握手時反應快不快，INP 則是看整場對話有沒有卡頓。這也是為什麼有些網站 FID 分數漂亮，實際操作卻很鈍：第一次點擊快，不代表後面所有互動都順。Google 已在 2024 年 3 月正式用 INP 取代 FID，作為 Core Web Vitals 的互動指標。

### 要用哪些工具量測 INP？

常用工具可以分成「現場資料」與「實驗室資料」兩類。PageSpeed Insights 會顯示來自 CrUX 的現場資料，也會提供 Lighthouse 的實驗室分析；其中 INP 最終仍要以真實使用者互動資料判斷。Google Search Console 的網站使用體驗核心指標報告會用 CrUX 資料把問題頁面分群，適合找出哪些頁面被判定為不良。CrUX Dashboard、CrUX API 或 BigQuery 的 CrUX 資料集則能看更完整的分佈。想追蹤自家使用者的實際互動，可以導入 RUM（Real User Monitoring）方案，直接記錄真實流量的表現。要提醒的是，INP 本質上需要真的有人互動才量得到；沒有互動或只跑載入流程的實驗室測試，可能無法完整呈現 INP 問題。

—

盤點 INP 時，別只把它當作技術指標，而是回到讀者實際操作網站的每個關鍵動作：點擊 CTA、切換分頁、送出表單、加入購物車。這些互動順不順，會直接影響停留時間、轉換率與搜尋端對整體體驗的評估。如果你在 Search Console 看到 INP 被標為「不良」，或不確定該從哪個頁面、哪支腳本開始優化，己見室 JiKenSitu 可以協助從技術 SEO 診斷、Core Web Vitals 資料判讀到內容與互動優化，一起把使用者體驗和搜尋表現補齊。

## 引用連結、參考連結

- [Interaction to Next Paint (INP) – web.dev](https://web.dev/articles/inp)：用於查核 INP 定義、觀察互動類型、計算方式、FID 差異與 200ms / 500ms 閾值。
- [Optimize Interaction to Next Paint – web.dev](https://web.dev/articles/optimize-inp)：用於查核 INP 優化方向、三段延遲拆解、現場資料與實驗室診斷建議。
- [Web Vitals – web.dev](https://web.dev/articles/vitals)：用於查核 Core Web Vitals 指標組合與第 75 百分位數判斷原則。
- [Advancing Interaction to Next Paint – web.dev](https://web.dev/blog/inp-cwv)：用於查核 INP 取代 FID 的時程背景。
- [Overview of CrUX – Chrome for Developers](https://developer.chrome.com/docs/crux)：用於查核 CrUX 是 Google Web Vitals 資料集、資料用途與 Search 相關頁面體驗訊號。
