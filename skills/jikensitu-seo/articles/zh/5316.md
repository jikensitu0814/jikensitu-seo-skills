# Product Schema 怎麼做？商品結構化資料欄位、JSON-LD 與驗證教學

[己見室原文](https://jikensitu.com/seo-knowledge/product-schema/) · 2026-12-07 UTC · [主題參考](../../references/technical.md)

商品頁明明寫了價格、庫存和評價，搜尋結果上卻只有一行標題和描述，這是很多電商網站都遇過的情況。常見原因有兩種：搜尋系統沒有讀到結構清楚的商品資料，或者讀到的資料和頁面內容對不起來。Product Schema 就是處理這個問題的標記方式。下面依序說明它適合哪些頁面、該先整理哪些商品資料、上線怎麼驗證，以及上線後怎麼維持資料一致。

## Product Schema 是什麼以及何時該使用

簡單來說，Product Schema 是把商品頁上看得到的資訊，例如商品名稱、圖片、價格、幣別、庫存狀態、品牌與評價，改寫成搜尋引擎能直接讀的結構化資料。結構化資料指的是用固定格式描述頁面內容的程式碼，Google 建議使用 JSON-LD 格式，也就是在頁面中放一段 `<script type="application/ld+json">`，一個欄位對應一項資訊。

它在 SEO 實務上的用途，是讓商品頁有機會以比較豐富的樣式出現在搜尋結果，例如顯示價格、庫存、星等或運送資訊。這只是讓頁面「符合資格」。Google 官方寫明，搜尋結果的強化呈現由各搜尋體驗自行決定，而且會隨時間調整，所以標記完成不保證排名上升，也不保證一定顯示。

Google 把商品相關的豐富結果分成兩類：一類是讀者可以直接購買的商品頁，對應商家資訊（merchant listings）；另一類是無法直接購買的頁面，例如編輯撰寫的商品評測，對應產品摘要（product snippets）。

動手前，可以先用下表判斷自己的頁面適不適合標成單一 Product：

| 頁面類型 | 是否適合標成單一 Product | 原因 |
| --- | --- | --- |
| 單一可購買商品頁（有明確價格、庫存、加入購物車） | 適合 | 頁面主體就是一項商品，欄位可以一一對應 |
| 含尺寸或顏色選項的商品頁 | 適合，但要處理變體 | 各變體的價格與庫存可能不同 |
| 商品評測或開箱文章 | 可考慮產品摘要類型 | 沒有購買行為，重點放在評價內容 |
| 商品分類頁、搜尋結果頁 | 不適合 | 頁面上有多項商品，沒有單一價格與庫存 |
| 品牌故事、使用教學等純內容頁 | 不適合 | 頁面主體不是一項可購買的商品 |

如果你的網站主要是分類頁和部落格文章，商品頁數量很少，Product Schema 的優先順序可以往後排；如果商品頁是主要的營收入口，就值得優先處理。

資料來源：[Google Search Central：產品結構化資料簡介](https://developers.google.com/search/docs/appearance/structured-data/product)

## 先把商品資料對應好再寫標記

Product Schema 做得好不好，要看每個欄位能不能在商品頁和後台資料中找到依據。從網路複製一段範例程式碼，把商品名稱換掉，技術上可能也能通過驗證，但價格一變、庫存一改，標記就會和頁面脫節。搜尋系統發現標記與可見內容不一致時，可能會把這些資料當成不可信。

寫程式碼之前，建議先列一張商品資料盤點表，把資料從哪裡來、由誰負責更新、多久會變動寫清楚：

| 資料項目 | 常見來源 | 更新負責人 | 變動頻率 |
| --- | --- | --- | --- |
| 商品名稱、描述 | CMS 商品編輯頁 | 商品或內容團隊 | 低 |
| 商品圖片 | 媒體庫、CDN | 設計或商品團隊 | 低到中 |
| 價格、特價期間 | ERP、電商後台 | 營運或行銷團隊 | 高 |
| 庫存狀態 | 倉儲或庫存系統 | 倉儲或營運團隊 | 高 |
| SKU、GTIN | 商品主檔 | 採購或商品管理 | 低 |
| 評價與評分 | 評價系統或外掛 | 客服或行銷團隊 | 中 |

這張表的用處是找出後面會出問題的地方。例如價格在 ERP 裡改了，但前台頁面要等排程同步，這段時間的 Product Schema 應該跟著哪一邊，就要事先講好。

### 商品主體與 Offer 欄位的最小可用組合

Product 描述的是商品本身，Offer 描述這項商品目前的販售條件。一個商品頁最少需要下面這些欄位：

| 欄位 | 用途 | 應對應的頁面內容或系統資料 | 注意事項 |
| --- | --- | --- | --- |
| `name` | 商品名稱 | 頁面 H1 或商品標題 | 與頁面顯示的名稱一致，不要另外塞關鍵字 |
| `image` | 商品圖片 | 商品主圖網址 | 使用可被爬取的完整 URL |
| `description` | 商品描述 | 頁面上的商品說明 | 摘錄可見內容，不另寫一段隱藏文案 |
| `sku` | 賣方庫存編號 | 商品主檔中的 SKU | 不含空白，建議使用 ASCII 字元 |
| `brand` | 品牌 | 頁面標示的品牌 | 以 `Brand` 類型加上 `name` 表示 |
| `offers.price` | 目前售價 | 頁面顯示的實際成交價 | 只寫數字，例如 `1280`，不加「NT$」或千分位逗號 |
| `offers.priceCurrency` | 幣別 | 網站結帳幣別 | 使用 ISO 4217 三碼，例如 `TWD` |
| `offers.availability` | 庫存狀態 | 庫存系統狀態 | 使用標準值，例如 `https://schema.org/InStock`、`OutOfStock`、`PreOrder` |
| `offers.url` | 購買頁網址 | 商品頁的標準網址 | 與 canonical 網址一致 |

以單一商品為例，基本的 JSON-LD 寫法如下：

“`json
{
"@context": "https://schema.org",
"@type": "Product",
"name": "手沖咖啡濾杯 V60 陶瓷款",
"image": "https://example.com/images/v60-ceramic.jpg",
"description": "有田燒陶瓷濾杯，適合 1 至 4 杯份量的手沖咖啡。",
"sku": "V60-CER-02-WH",
"brand": { "@type": "Brand", "name": "Example Coffee" },
"offers": {
"@type": "Offer",
"price": 1280,
"priceCurrency": "TWD",
"availability": "https://schema.org/InStock",
"url": "https://example.com/products/v60-ceramic"
}
}`“

遇到特價時，Google 的做法是把目前實際售價放在 `price`，原價另外以 `priceSpecification` 標示，並設定 `priceType` 為 `StrikethroughPrice`；特價期間則用 `validFrom` 與 `priceValidUntil` 記錄。商家資訊的規範中，`price` 必須大於零，所以贈品或價格未定的商品，不應填 0 湊數。

Google 的必要欄位與建議欄位會隨功能更新而調整，例如運送、退貨政策等欄位就是陸續加入的。上表是實務上的最小組合，正式開發時應以團隊當下查核的 Google 與 Schema.org 規範作為驗收標準。

資料來源：[Google Search Central：商家資訊結構化資料](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)、[Schema.org：Product](https://schema.org/Product)

### 評價與商品變體不能用方便的假資料處理

`aggregateRating`（彙總評分）與 `review`（單則評價）是最容易被濫用的欄位，因為搜尋結果上的星等很搶眼。只有同時符合以下條件時才應加入：

- 評價來自真實的消費者或評測者，不是自己撰寫或從其他網站搬來的。
- 讀者在同一個商品頁上看得到這些評價與評分。
- 評價對應的就是這一項商品，不是整個品牌或整個分類的平均分數。
- 標記中的評分數字、評價數量與頁面上顯示的相同。

實務上常見的狀況是：評價外掛輸出了全站平均 4.8 分，卻套用在每一個商品頁；或新品還沒有評價，模板就預設一個 5 分。這類做法違反 Google 的評論摘要規範，嚴重時可能被施以人工處置，失去豐富結果資格。商品沒有評價時，直接不輸出這兩個欄位就好。

變體的處理邏輯相同。假設一件 T 恤有 S、M、L 三個尺寸與黑、白兩色，其中 L 號黑色售價較高，白色 S 號已缺貨。這時如果在標記裡寫一個平均價格，或把整個商品標成有庫存，搜尋系統讀到的條件就和消費者實際能買到的不同。比較正確的做法有兩種：

1. **每個變體有獨立網址時**：各變體頁輸出自己的 Product 與 Offer，並透過 `ProductGroup` 的 `hasVariant`，或變體上的 `isVariantOf`、`inProductGroupWithID` 串回同一個父商品。
2. **所有變體在同一頁切換時**：以 `ProductGroup` 描述父商品，用 `variesBy` 說明差異維度（尺寸、顏色），每個變體各自帶有 `sku`、`price` 與 `availability`。

使用哪一種結構，要看網站的網址設計。判斷原則是：消費者選到哪個規格，標記裡就要有那個規格真實的價格與庫存。

資料來源：[Google Search Central：評論摘要](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)、[Google Search Central：產品變體結構化資料](https://developers.google.com/search/docs/appearance/structured-data/product-variants)

## 依網站規模完成 Product Schema 上線流程

商品數量和變動頻率決定了實作方式。先用下表找出自己屬於哪種情況：

| 網站狀況 | 建議做法 | 適合原因 | 主要風險 |
| --- | --- | --- | --- |
| 商品少於數十項、價格很少變動 | 用結構化資料產生器產出後放進頁面 | 成本低、上手快 | 改價時容易忘記同步標記 |
| 商品數量多、常調價或有促銷 | 由商品資料來源動態產生 | 價格與庫存自動同步 | 需要工程資源建置模板 |
| 多變體商品（尺寸、顏色、容量） | 動態產生，並使用 ProductGroup 結構 | 每個變體條件都能精準對應 | 模板邏輯較複雜，需完整測試 |

確定做法之後，按照以下流程上線：

1. **盤點商品資料**
   - 動作：完成前面的資料盤點表，確認每個欄位的來源。
   - 必要條件：各資料項目都有明確的負責人與更新方式。
   - 完成確認：每個欄位都能指出對應的頁面位置與系統欄位。
2. **檢查現有輸出**
   - 動作：查看頁面原始碼中是否已經有 Product 相關的 JSON-LD 或 Microdata。
   - 必要條件：能取得商品頁的原始碼與渲染後的 HTML。
   - 完成確認：列出目前所有輸出來源（主題、外掛、客製程式）。
3. **建立或調整模板**
   - 動作：依商品規模選擇產生器或動態模板，產出 JSON-LD。
   - 必要條件：只保留一個輸出來源。
   - 完成確認：一個商品頁只有一組 Product 標記。
4. **上線前測試**
   - 動作：以測試環境或實際商品 URL 執行驗證。
   - 必要條件：頁面可以被測試工具存取。
   - 完成確認：沒有錯誤，並已人工比對過資料。
5. **分批上線與觀察**
   - 動作：先上線一個商品類別，確認沒有問題再全面套用。
   - 必要條件：Search Console 已完成網站驗證。
   - 完成確認：報表中開始出現有效項目，而且沒有新增錯誤。

### 選定唯一的輸出來源並建立 JSON-LD

很多網站在商品頁上同時有兩到三組 Product 標記，自己卻不知道。例如 Shopify 或 WooCommerce 的主題本身就會輸出一組，安裝 SEO 外掛後又多一組，工程師後來再手寫一組。三組資料的價格、評分或庫存只要有一點不同，搜尋系統就無法判斷哪一組才正確。

這時可以先檢查：

- **CMS 或電商平台內建功能**：許多平台的主題預設就會輸出 Product 標記。
- **SEO 外掛**：Yoast、Rank Math 等外掛可能有獨立的商品標記設定。
- **評價外掛**：有些評價工具會自己輸出 `aggregateRating`。
- **客製模板或 Google 代碼管理工具**：過去專案可能留下手動插入的程式碼。

檢查方式是打開商品頁原始碼，搜尋 `"@type": "Product"` 或 `itemtype="https://schema.org/Product"`，看出現幾次、分別從哪裡輸出。接下來決定保留哪一個來源：原本的輸出欄位完整、資料正確，就保留並補齊缺少的欄位；原本的輸出品質不佳，就關閉它，改由新模板輸出。

不管保留哪一個，JSON-LD 都應該和頁面顯示內容讀取同一套商品資料。頁面上的價格來自商品資料庫的 `price` 欄位，JSON-LD 的 `offers.price` 也應讀同一個欄位，不要另外存一份手動輸入的數值。這樣改價時頁面和標記會一起更新，Product、Offer、Review 之間也不會互相衝突。

資料來源：[Google Search Central：結構化資料一般規範](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)

### 用測試工具確認格式也核對頁面內容

上線前需要用兩個工具，功能各不相同：

| 工具 | 檢查什麼 | 適合用途 |
| --- | --- | --- |
| [Google 複合式搜尋結果測試](https://search.google.com/test/rich-results) | 標記是否符合 Google 豐富結果的資格 | 確認 Google 能不能讀到，以及是否缺少必要欄位 |
| [Schema.org 驗證工具](https://validator.schema.org/) | 語法與 Schema.org 詞彙是否正確 | 抓出拼錯的屬性名稱與類型錯誤 |

測試時請用實際商品 URL，不要只貼程式碼片段，因為有些標記是由 JavaScript 渲染後才出現的，只貼程式碼測不出這種問題。

工具顯示通過之後，還要人工比對。建議挑幾個不同類型的商品，例如一般商品、特價商品、缺貨商品、多變體商品，用下面的清單核對：

- [ ] 頁面 H1 與 JSON-LD 的 `name` 相同
- [ ] 頁面顯示價格、JSON-LD 的 `price`、後台價格三者一致
- [ ] 缺貨商品的 `availability` 確實是 `OutOfStock`
- [ ] 頁面上的評分與評價數，和 `aggregateRating` 的數字相同
- [ ] 切換變體時，對應變體的價格與庫存都正確
- [ ] `offers.url` 與頁面 canonical 網址一致

驗證通過只代表技術上符合資格，不代表搜尋結果一定會出現價格或星等。實際是否呈現，Google 還會考量查詢情境、頁面品質，以及資料是否可信。

## 把資料同步列為 Product Schema 的日常維護

Product Schema 上線之後就進入維護階段。最常見的問題是資料過時：促銷結束，標記仍是特價；商品已經缺貨，標記還寫有庫存。

實務上可以用以下方式判斷該先處理什麼：

| 觀察到的狀況 | 根本原因 | 優先處理方向 |
| --- | --- | --- |
| 價格不一致的錯誤反覆出現 | 標記與頁面讀取不同的資料來源 | 把標記改成讀取同一個價格欄位 |
| 缺貨商品仍顯示有庫存 | 庫存同步有延遲或沒有串接 | 串接庫存系統，縮短同步週期 |
| 變體價格錯誤 | 模板只輸出預設變體 | 改寫模板，讓每個變體獨立輸出 |
| 改版後大量商品出現錯誤 | 主題更新覆蓋了原本的標記 | 將 Schema 模板納入改版測試清單 |

原則是：價格、庫存與變體經常變動的網站，應優先修正資料來源與同步機制。每次測試工具報錯才去手動改程式碼，商品一多就改不完，而且在發現問題之前，錯誤資料已經被抓取了一段時間。

上線後建議建立固定的觀察節奏：

1. **每週查看 Search Console 的「商家資訊」與「產品摘要」報表**：Search Console（簡稱 GSC）是 Google 提供的網站成效與索引監控工具，這兩份報表會列出有效項目、帶警告的項目與無效項目的數量變化。
2. **注意有效頁面數量是否突然下降**：通常代表模板被改動，或資料來源出了狀況。
3. **抽樣檢查高價值與易變動商品**：例如營收前 20 名的商品、正在促銷的商品、庫存常歸零的熱銷品，每月以複合式搜尋結果測試抽查。
4. **區分錯誤與警告**：錯誤會讓頁面失去資格，要優先修正；警告代表缺少建議欄位，可以依資源安排補齊。
5. **把 Schema 檢查放進上架與改版流程**：新商品上架、主題更新、外掛升級後，都做一次抽樣驗證。

資料來源：[Google Search Console 說明：複合式搜尋結果狀態報表](https://support.google.com/webmasters/answer/7552505)

## 常見問題

### Product Schema 會直接提升商品排名嗎

不會直接提升。Product Schema 的功能是協助搜尋系統理解商品資料，並評估頁面有沒有資格以豐富樣式呈現。它對流量的影響，主要來自搜尋結果中顯示價格、庫存或星等後，點閱率（CTR，看到搜尋結果後點擊的比例）可能跟著提高。排名仍取決於頁面內容品質、使用者體驗與整體網站權威。如果標記的資料與頁面不一致，還可能讓頁面失去豐富結果資格。

### SKU 在 Product Schema 裡代表什麼

SKU（Stock Keeping Unit，庫存單位）是賣方自己用來辨識商品或變體的編號。同一件 T 恤的黑色 M 號和白色 L 號，通常會是兩個不同的 SKU。在 Product Schema 中，`sku` 應與商品系統、庫存系統裡的實際編號一致，才能讓每個變體對應到正確的價格與庫存。不要為了填滿欄位而隨手編一組號碼；Google 也要求 SKU 不含空白字元，並建議使用 ASCII 字元。

### 驗證通過後為什麼搜尋結果還沒顯示價格或星等

驗證工具確認的是格式正確、符合基本資格，搜尋結果要不要呈現，Google 會依查詢情境、頁面品質與資料可信度決定，而且同一個頁面在不同的關鍵字下，顯示結果也可能不同。遇到這種情況，可以先檢查頁面上看得到的價格、庫存、評價與標記是否同步，再到 Search Console 確認頁面已被索引、報表中沒有錯誤。Google 沒有公開固定的顯示時程，所以也無法預估多久會出現。

### 商品分類頁可以標成單一 Product 嗎

通常不適合。分類頁上有多項商品，找不到一個能代表整頁的價格與庫存狀態；硬把分類頁標成單一 Product，會讓標記與頁面內容對不起來，Google 的規範也要求標記應描述特定商品，不應描述分類或商品清單。分類頁可以依實際內容選擇其他結構化資料，例如用 `BreadcrumbList` 標示頁面層級，或用 `ItemList` 描述頁面上的商品列表。Product 標記則放在各個商品頁上。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Search Central｜產品結構化資料簡介](https://developers.google.com/search/docs/appearance/structured-data/product)：驗證商品頁與編輯型商品內容可使用的 Product 結構化資料情境。
- [Google Search Central｜商家資訊結構化資料](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing)：驗證 `Product`、`Offer`、價格、SKU、變體、上線與測試流程。
- [Google Search Central｜產品變體結構化資料](https://developers.google.com/search/docs/appearance/structured-data/product-variants)：驗證 `ProductGroup` 與變體資料的處理方式。
- [Google Search Central｜評論摘要](https://developers.google.com/search/docs/appearance/structured-data/review-snippet)：驗證評價與彙總評分的標記原則。
- [Google Search Central｜結構化資料一般規範](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)：驗證結構化資料應與頁面內容一致的要求。
- [Schema.org｜Product](https://schema.org/Product)：驗證 `Product` 類型與屬性定義。
