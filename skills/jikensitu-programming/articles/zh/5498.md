# Lazy Loading 是什麼？網站延遲載入的原理、SEO 影響與實作重點

[己見室原文](https://jikensitu.com/seo-knowledge/lazy-loading/) · 2026-12-07 UTC · [主題參考](../../references/frontend.md)

網站明明圖片不多，行動版首頁卻要等三、四秒才看得到主視覺；或是把 Lazy Loading 外掛一開，PageSpeed 分數上去了，Google Search Console 的圖片索引卻慢慢掉下來——這兩種情況在技術 SEO 診斷裡都很常見，而且問題往往出在同一個地方：延遲載入的範圍抓錯了。

Lazy Loading 本身是很成熟的效能技術，原生語法只有一個屬性。需要判斷的是哪些資源可以晚一點載、哪些絕對不能晚，以及延後之後，搜尋引擎與關掉 JavaScript 的使用者還拿不拿得到內容。

## Lazy Loading 是什麼，不要急著載入看不到的資源

Lazy Loading（延遲載入）指的是瀏覽器在開啟頁面時，先不下載目前螢幕上看不到的資源，等使用者捲動到接近該位置時才去要檔案。最典型的對象是圖片與 iframe，例如長篇文章下半段的示意圖、頁尾的 Google Map、文中嵌入的 YouTube 影片。

用個具體的情境理解差異：一篇有 30 張圖的產品開箱文，如果全部一次載入，使用者光是打開頁面就要下載 30 張圖的流量，即使他只看了前兩段就離開。加上延遲載入之後，初始只會請求首屏那兩、三張圖，其餘的等捲動時再補。對使用者來說，畫面出現得更快；對伺服器與行動網路流量來說，也省下大量沒被看到的傳輸。

實務上會遇到三種不同做法，運作方式與風險差很多：

| 做法 | 實作方式 | 特性與適用情境 |
| --- | --- | --- |
| 原生延遲載入 | 在 `<img>`、`<iframe>` 加上 `loading="lazy"` | 由瀏覽器決定觸發距離，不需寫 JavaScript，`src` 直接寫在 HTML 裡，對爬蟲最安全，是一般網站的首選 |
| JavaScript 觀察器 | 用 IntersectionObserver 偵測元素進入視窗，再把真實網址寫進 `src` | 可自訂觸發距離與載入動畫，也能延遲圖片以外的區塊；但原始碼中常只有 `data-src`，實作不當就可能讓資源抓不到 |
| 無限捲動 | 捲到底部時用 AJAX 追加下一批內容 | 適合資訊流式的列表頁，但整批內容都依賴使用者互動才出現，是三者中 SEO 風險最高的 |

原生做法的 `loading` 屬性有兩個值：`lazy` 表示延後到接近視窗時才載入，`eager` 表示立刻載入，沒有寫的話預設就是 `eager`。要注意的是，瀏覽器把延遲載入視為需要 JavaScript 的功能，當使用者停用 JavaScript 時，`loading="lazy"` 的圖片會退回成直接載入，這是為了避免網站藉由圖片載入時機反推使用者的捲動位置（[MDN：img 的 loading 屬性](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img)）。

## Lazy Loading 能改善什麼，又可能帶來什麼問題

延遲載入直接影響的是「初始頁面重量」，也就是瀏覽器在第一時間必須下載的位元組數。圖片通常是網頁中體積最大的資源類型，把非首屏圖片移出初始請求，能減少同時競爭頻寬的連線數，讓 HTML、CSS 與首屏圖片更早拿到資源。使用者在 4G 或訊號不穩的環境下，感受會比在辦公室 Wi-Fi 測試時明顯得多。

不過，這裡要很誠實地說：延遲載入不等於 Core Web Vitals 一定會變好。LCP（Largest Contentful Paint，最大內容繪製）量測的是首屏最大元素的呈現時間，而那個元素在多數版型中恰好就是主視覺圖片。一旦把它也設成 lazy，瀏覽器必須先完成版面計算、確認該圖片在視窗內，才會發出請求，等於在關鍵路徑上多插了一段延遲，LCP 反而會惡化。

常見的負面影響可以歸成幾類：

- **首屏圖片被延遲**：LCP 變慢，畫面先出現空白或佔位色塊。
- **沒有保留尺寸**：圖片載入後把下方內容往下推，CLS（Cumulative Layout Shift，累計版面配置位移）升高。
- **重要內容綁在互動上**：商品規格、評價、分頁清單要點擊或捲動才載入，爬蟲與部分使用者看不到。
- **觸發距離太短**：使用者快速捲動時圖片來不及載入，一路看到空框，體感反而比不做延遲載入更差。

判斷的原則其實不難：延遲載入省的是「使用者可能不會看到的東西」。如果一項資源幾乎每個訪客都會在進站三秒內看到，它就不屬於可以延後的範圍。

## 圖片 Lazy Loading 的實作原則

### 首屏主視覺不要盲目 lazy load

很多網站的問題來自外掛或框架的全站設定——一個開關把所有 `<img>` 都加上 `loading="lazy"`，包含 Banner、商品主圖、文章首圖。Google 在官方說明中也明確提醒，不要對開啟頁面時就會立即可見的內容套用延遲載入，否則只會讓這些內容更慢出現（[Google Search Central：修正延遲載入的網站內容](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading)）。

實務上建議這樣分工：首屏範圍內的圖片維持 `eager`，其中確定是 LCP 元素的那一張，再加上 `fetchpriority="high"` 提高抓取優先序；首屏以下的圖片才使用 `lazy`。

“`html
<!– 首屏主視覺 –>
<img src="hero-1200.webp" width="1200" height="630"
fetchpriority="high" alt="門市外觀">

<!– 頁面下方的說明圖 –>
<img src="step-3.webp" width="800" height="600"
loading="lazy" decoding="async" alt="安裝步驟三：鎖上固定螺絲">
“`

要確認哪一張才是 LCP 元素，可以在 Chrome DevTools 的 Performance 面板錄製一次載入，或用 PageSpeed Insights 看報告中標示的 LCP element。桌機與手機的首屏高度不同，兩種裝置都要各看一次，不要只用桌機結果套用全站。

### 為圖片保留寬高或比例，減少版面跳動

延遲載入最容易被忽略的副作用是版面位移。圖片還沒下載時若沒有指定尺寸，瀏覽器不知道要留多少空間，等圖片進來才把後面的段落往下推，使用者正在讀的句子就會跳掉，點按鈕時也容易誤觸。

解法是讓瀏覽器提前算得出長寬比：在 HTML 直接寫上 `width` 與 `height` 屬性（填原始像素值即可，實際尺寸交給 CSS 控制），或在 CSS 用 `aspect-ratio` 指定比例。

“`css
img { max-width: 100%; height: auto; }
.card-thumb { aspect-ratio: 4 / 3; object-fit: cover; }`“

驗收方式是在 DevTools 開啟 Rendering 面板的 Layout Shift Regions，慢速捲動整頁，觀察圖片載入瞬間有沒有出現位移標示；同時對照 Search Console 的 [Core Web Vitals 報表](https://support.google.com/webmasters/answer/9205520)中 CLS 未達標的網址清單，看是否集中在同一種版型。

### 使用合適格式與 responsive 圖片，而非只靠延遲載入

延遲載入改變的是「什麼時候載」，不會讓檔案變小。一張 3MB 的 PNG 就算延後到捲動時才抓，使用者仍然要等它下載完。真正能壓低成本的是格式與尺寸：

1. **換格式**：把 JPEG／PNG 轉成 WebP 或 AVIF，同樣視覺品質下通常能省下三成以上的體積。
2. **給多組尺寸**：用 `srcset` 與 `sizes` 讓手機只下載手機需要的那一版，不要讓 390px 寬的螢幕去抓 2000px 的原圖。
3. **設定快取**：靜態圖片給長效 `Cache-Control`，回訪的使用者不必重抓。

“`html
<img src="product-800.webp"
srcset="product-400.webp 400w, product-800.webp 800w, product-1600.webp 1600w"
sizes="(max-width: 600px) 100vw, 50vw"
width="800" height="800" loading="lazy" alt="陶瓷馬克杯側面">`“

檢查目前的浪費程度，可以在 DevTools 的 Network 面板依 Size 排序，找出單張超過 200KB 的圖片；或用 PageSpeed Insights 的「適當調整圖片大小」與「採用新世代格式」兩項建議當作優先處理清單。

### 為失敗與無 JavaScript 情境保留可用替代方案

延遲載入一定會遇到載不出來的時候——CDN 異常、使用者網路中斷、廣告攔截器誤擋、或 JavaScript 執行錯誤導致觀察器沒跑起來。這時畫面該留下什麼，決定了使用者是「少看一張圖」還是「看不懂這段在說什麼」。

幾個可以先做的準備：

- **alt 要能獨立成立**。把 alt 寫成能替代圖片資訊的敘述，例如「三種尺寸濾網的直徑比較：58mm、64mm、70mm」，而不是「濾網圖片」。圖片失敗時，這行文字就是使用者唯一的資訊。
- **用 JavaScript 觀察器時搭配 `<noscript>`**。若實作採用 `data-src` 形式，在 `<noscript>` 中放一份完整的 `<img src>`，確保沒有 JavaScript 的環境仍能取得圖片。
- **處理 onerror 狀態**。載入失敗時替換成佔位圖或顯示說明文字，避免整片破圖圖示。
- **重要資訊不要只存在圖片裡**。價格、規格表、活動時間如果只做成一張圖，圖片載不出來就等於內容消失，搜尋引擎也讀不到；這類資料應同時以 HTML 文字呈現。

如果只是使用原生 `loading="lazy"`，其實不需要額外的 `<noscript>` 版本，因為 `src` 本來就寫在 HTML 中，瀏覽器在停用 JavaScript 時會直接載入。需要備援機制的，主要是把真實網址藏在自訂屬性裡的 JavaScript 方案。

## Lazy Loading 對 SEO 的影響，讓搜尋引擎與使用者都能取得內容

Google 的爬蟲會渲染頁面，但不會像使用者一樣捲動、點擊或滑動。它的做法比較接近「把視窗拉得很長，然後看畫面上有什麼」。只要延遲載入是由元素進入視窗自動觸發，內容通常能被取得；改成「點擊才展開」或「捲到底才追加」後，那批內容就有可能完全不被看到。[Google 的延遲載入文件](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading)建議使用原生 `loading` 屬性、IntersectionObserver 或支援視窗觸發的函式庫，並指出實作不應依賴捲動、點擊這類使用者動作。

所以評估 SEO 風險時，要確認重要的文字與連結沒有藏在互動後面。以下這些內容特別要確認能在無互動的情況下出現在渲染後的 HTML 裡：

- 商品的規格、價格、庫存與評價區塊
- 文章的主要段落，尤其是「閱讀更多」按鈕之後的部分
- 分類頁的商品清單與分頁連結
- 麵包屑、側欄與頁尾的內部連結

交叉檢查的方式建議至少用三種角度，不要只憑單一工具下結論：

1. **Search Console 網址審查**：查看「已檢索的網頁」原始碼與螢幕截圖，確認圖片的 `src`、主要文字與內部連結是否都在。
2. **瀏覽器模擬**：在 DevTools 切換不同裝置尺寸與較大的視窗高度，並用 Network 節流模擬慢速 4G，觀察資源的載入順序。
3. **停用或限制 JavaScript**：在 DevTools 的 Command 面板執行 Disable JavaScript 重新載入，檢查頁面還剩下多少可讀內容。

這三者的結果不一定一致。渲染有快取、有超時，也會因伺服器回應速度而異，看到單次差異時，先重測幾次、換個時段再判斷，不要憑一次結果就全面回退設定。

至於無限捲動，Google 的建議是同時提供分頁版本：每一批內容都有固定且唯一的網址（例如 `?page=12` 這種絕對頁碼，而非 `?date=yesterday` 這類相對參數），頁與頁之間以 `<a href>` 連結，捲動時再用 History API 同步更新網址。這樣使用者能分享特定位置的內容，搜尋結果也能直接帶到那一頁，而不是每次都回到最上方。

## 上線前的 Lazy Loading 檢查清單

1. **確認 LCP 圖片與首屏內容的載入策略。** 用 PageSpeed Insights 或 DevTools 找出行動版與桌機版各自的 LCP 元素，確認它沒有被加上 `loading="lazy"`，也沒有被 JavaScript 觀察器接管；必要時補上 `fetchpriority="high"`，並確認它不是靠 CSS 背景圖呈現（背景圖無法使用 `loading` 屬性，優先序也較難控制）。
2. **檢查圖片尺寸、alt、替代文字與載入失敗狀態。** 全站圖片是否都有 `width`／`height` 或 `aspect-ratio`；alt 是否寫出實際內容而非檔名；把網路改成 Offline 重新載入一次，看破圖時畫面是否仍可閱讀。
3. **測試慢速網路、手機與長頁面捲動。** 在節流模式下以中等速度捲完整頁，觀察圖片是否來得及出現；快速拖曳捲軸時若大量空框，代表觸發距離需要放寬或圖片檔案太大。
4. **檢查重要內容、產品資訊與內部連結是否可被取得。** 用網址審查工具比對渲染後的 HTML，確認規格、價格、清單項目與分頁連結都在；無限捲動的頁面要能以獨立網址直接開啟第二頁以後的內容。
5. **上線後觀察效能與實際使用者行為。** 兩到四週內追蹤 Search Console 的 Core Web Vitals 報告（實地資料會有延遲，不會立即反映），並在 GA4 檢查互動率、平均互動時間與圖片密集頁面的轉換變化，確認實際使用者的體感與實驗室分數方向一致。

## Lazy Loading 常見問題

### 所有圖片都應該 lazy load 嗎？

不應該。首屏會立即看到的圖片維持立即載入，才不會拖慢 LCP；首屏以下的圖片才適合延遲。判斷邊界時可以用一個簡單方法：在手機尺寸下載入頁面，不捲動，畫面上看得到的所有圖片都排除在延遲載入之外，並且多留一點緩衝，因為不同機型的螢幕高度差異不小。

另外，數量太少的頁面也不必特別處理。整頁只有三、五張圖時，延遲載入省下的流量有限，卻多了一層出錯機會；Lazy Loading 的效益主要出現在圖片多、頁面長的內容型與電商型頁面。

### Lazy Loading 和圖片壓縮有什麼差別？

兩者解決的是不同層面的問題，而且互補。

| 項目 | Lazy Loading | 圖片壓縮／格式優化 |
| --- | --- | --- |
| 改變什麼 | 載入的時機 | 檔案的大小 |
| 主要效益 | 降低初始請求數與初始頁面重量 | 降低每張圖的傳輸與解碼成本 |
| 對 LCP 的影響 | 用對可間接改善，用錯會惡化 | 首屏圖片變小，通常直接改善 |
| 需要調整的地方 | HTML 屬性或前端腳本 | 圖片產製流程、CDN、上傳規範 |

只做延遲載入而沒有壓縮，使用者捲動時仍要等大檔；只做壓縮而不延遲載入，圖片很多的長頁初始負擔還是重。合理的順序是先把格式與尺寸規範建立起來，再套延遲載入。

### 無限捲動的內容要怎麼兼顧 SEO？

關鍵在於為每一批內容保留可以獨立存取的網址。具體做法是在無限捲動之外同時維護一套分頁結構：`/products?page=1`、`?page=2` 這樣的絕對頁碼網址各自能單獨開啟並回傳完整內容，頁與頁之間用真正的 `<a href>` 串連（放在 `<noscript>` 或頁尾都可以），捲動載入新批次時再用 History API 更新網址列。

同時要檢查兩件事：分頁網址不要被 `robots.txt` 擋住或統一 canonical 到第一頁，否則第二頁以後的商品等於放棄索引；每批內容的邊界要固定，避免同一項商品在不同頁重複出現，造成爬蟲反覆抓到相同內容。如果清單很長且商品頁本身有穩定的內部連結來源，也可以搭配 XML sitemap 補足發現途徑。

## 結語，延後非必要資源，不要延後關鍵體驗

Lazy Loading 的價值在於分配注意力：把頻寬與解碼資源留給使用者馬上要看的東西，其餘的往後排。一旦排錯順序，把主視覺、商品資訊或內部連結也丟進佇列，省下的流量就換成更慢的首屏與更難被取得的內容。

如果想從現況開始整理，建議的順序是：先在行動版找出 LCP 元素並確認它沒有被延遲，接著補齊全站圖片的寬高與 alt，再把格式與 `srcset` 的產製流程規範起來，最後才處理無限捲動與互動式區塊的分頁備援。每完成一項，用 Search Console 的網址審查與 PageSpeed Insights 回頭驗證一次，累積幾週的實地資料後再調整策略，比一次改完全站、出事後難以定位原因來得安全。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [MDN Web Docs：`<img>` 元素與 loading 屬性](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/img)：驗證原生 `loading` 的觸發距離、寬高保留與 JavaScript 停用時的行為。
- [Google Search Central：修正延遲載入的網站內容](https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading)：驗證搜尋引擎可取得的延遲載入、無限捲動與網址審查方式。
- [web.dev：最佳化 Largest Contentful Paint](https://web.dev/articles/optimize-lcp)：驗證 LCP 資源應儘早開始載入，以及以 DevTools 與 PageSpeed Insights 判讀 LCP 元素。
- [Google Search Central：Core Web Vitals 與搜尋結果](https://developers.google.com/search/docs/appearance/core-web-vitals)：驗證 LCP、INP、CLS 指標及目前 Search Console 的 Core Web Vitals 報表。
