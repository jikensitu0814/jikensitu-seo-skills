# opengraph 是什麼？從 OG 標籤到社群分享預覽的完整解析

[己見室原文](https://jikensitu.com/seo-knowledge/open-graph-meta/) · 2026-12-07 UTC · [主題參考](../../references/frontend.md)

分享同一個網址到 Facebook、LINE、Threads、LinkedIn 或 X 時，有時會出現漂亮的縮圖、精準的標題與描述，有時卻只抓到不相關的圖片，甚至連標題都和頁面內容對不上。這個落差通常不是單一平台「壞掉」，而是頁面沒有提供完整的 Open Graph 資訊，或是平台讀到的版本和你在 CMS 後台看到的不一致。

這篇文章會整理 opengraph 的用途、必備標籤、OG 圖片規格、設定方式與常見除錯流程，協助內容、行銷與網站維運團隊在規劃活動頁、文章頁或產品頁時，先把社群分享預覽的基本盤做好。

## opengraph 是什麼？先搞懂社群分享卡片背後的 OG 標籤

Open Graph Protocol（常簡稱 OGP 或 OG）是一組放在 HTML `<head>` 區塊中的 meta 標籤，用來描述一個網頁在社群平台、通訊軟體或其他外部服務中被分享時應該如何呈現。根據 [Open Graph Protocol 官方規格](https://ogp.me/)，每個頁面的核心必填屬性是 `og:title`、`og:type`、`og:image` 與 `og:url`；`og:description` 雖然不是 OGP 官方列出的四個必填欄位，但在實務上幾乎也是社群預覽品質的關鍵欄位。

可以把 OG 標籤想成「替每一個連結準備的社群名片」。當你貼上網址時，平台爬蟲會讀取頁面 HTML 與其中的 metadata，再產生分享卡片。若沒有 OG 標籤，平台仍可能從 `<title>`、頁面文字、圖片或其他 metadata 推測預覽內容，但結果不一定符合你希望呈現的品牌語氣、行銷主軸或視覺版本。

實務上，一個完整的 opengraph 設定至少會包含五個常用欄位：`og:title`（標題）、`og:type`（內容類型）、`og:description`（描述）、`og:image`（縮圖）與 `og:url`（正式網址）。對 SEO 與內容團隊而言，OG 不是用來直接保證 Google 排名的設定；它更直接影響的是「網址被分享出去後，是否能形成清楚、有吸引力、品牌一致的點擊入口」。

要補充的是，Google 的自然搜尋標題不完全等於 `<title>`，也不完全排除 OG。Google Search Central 說明，搜尋結果的 title link 可能參考 `<title>`、頁面主要標題、H1、`og:title` 等多種來源；但這不代表 OG 本身是可直接操控排名的主要欄位。規劃時應把 SEO title、meta description、頁面內容與 OG 預覽分開管理，再讓它們彼此一致。

## 沒有設定 Open Graph 會怎樣，3 個最常見的分享翻車情境

少了 OG 標籤，平台會自行推測分享預覽，這時最常出現幾種讀者很有感的問題。

- **標題不是行銷想呈現的版本**：平台可能抓到 `<title>`、H1 或其他顯眼文字。如果 SEO 標題塞了過多關鍵字、品牌名後綴太長，或與社群貼文文案不一致，分享卡上就可能出現冗長、生硬或重點失焦的標題。
- **平台抓到錯誤圖片**：沒有指定 `og:image` 時，平台可能改抓頁面上其他圖片，例如 Logo、版位圖、文章內圖或載入順序較前面的圖片。若圖片尺寸太小、比例不適合或無法被公開存取，也可能導致預覽圖消失或裁切失敗。
- **描述空白、太短或被截斷**：如果沒有設定 `og:description`，有些平台會留白，有些平台會抓 meta description 或頁面文字。被自動抽取的句子不一定完整，也不一定能呈現點擊理由。

這些問題會影響三件事：社群點擊率、品牌專業感，以及內容被分享後的辨識度。對投放廣告、經營內容行銷或重視品牌一致性的網站來說，OG 設定錯誤等同於把流量入口的第一印象交給平台臨時推測。

不過也要把邊界講清楚：OG 標籤不是 Google 排名的直接保證。Google 對搜尋結果標題與摘要會依頁面內容、查詢意圖與可用 metadata 自動產生；OG 可以作為其中某些呈現來源之一，但不能取代 SEO title、meta description、結構化內容與頁面本身品質。

## Open Graph 怎麼設定？必備標籤、圖片尺寸與檢查流程一次看

最基本的 opengraph 設定可以先從 OGP 必填欄位與常用描述欄位開始，並放在每一頁的 `<head>` 區塊。

“`html <meta property="og:title" content="opengraph 是什麼？從 OG 標籤到社群分享預覽的完整解析"> <meta property="og:type" content="article"> <meta property="og:description" content="一次看懂 OG 標籤的用途、必備欄位、圖片尺寸與除錯流程。"> <meta property="og:image" content="https://example.com/og/opengraph-cover.jpg"> <meta property="og:image:width" content="1200"> <meta property="og:image:height" content="630"> <meta property="og:image:alt" content="Open Graph 社群分享預覽示意圖"> <meta property="og:url" content="https://example.com/blog/opengraph">` “

| 標籤 | 用途 | 撰寫重點 |
| --- | --- | --- |
| `og:title` | 社群卡片標題 | OGP 必填；保持清楚、可讀，通常不需要塞滿關鍵字 |
| `og:type` | 內容類型 | OGP 必填；文章常用 `article`，一般頁面常用 `website` |
| `og:description` | 社群卡片描述 | 實務常用；用 1 到 2 句說明點擊理由，不必完全複製 meta description |
| `og:image` | 預覽縮圖 | OGP 必填；使用可公開存取的絕對網址，建議同時提供寬高與替代文字 |
| `og:url` | 正式網址 | OGP 必填；使用 canonical URL，避免追蹤參數造成不同平台快取分散 |

OG 圖片尺寸沒有一個能保證所有平台完全不裁切的單一標準，但跨平台常見做法是使用接近 **1200 x 630 像素、1.91:1** 的橫式圖片，並把 Logo、主標與重要人物或產品放在中央安全區。若你的內容也會大量分享到 LINE、Threads 或其他可能使用方形、直式或小圖預覽的平台，設計時不要把重要文字貼齊邊緣。

設定完成後，請直接檢查「實際輸出的 HTML」，不要只看 CMS 後台欄位。開啟頁面原始碼或瀏覽器 DevTools，搜尋 `og:`，確認同一個屬性不要輸出多組互相衝突的版本，並確認 `og:image` 是完整的 HTTPS 絕對網址、圖片可以被未登入的外部爬蟲存取。

檢查工具可以依平台分開使用：Facebook 可用 Meta Sharing Debugger 檢查網址預覽；LinkedIn 可用 [Post Inspector](https://www.linkedin.com/help/linkedin/answer/a6233775) 更新新貼文的 URL 預覽；X 則要同時注意 [X Cards markup](https://developer.x.com/cards/markup) 中 Twitter Card 標籤與 Open Graph fallback 的對應關係。

## Open Graph 設定完成卻仍顯示錯誤，問題通常出在這幾個環節

OG 設定寫好了，分享出去卻仍顯示舊圖、舊標題，是很常見的狀況。多數時候不是單純的程式碼壞掉，而是平台快取、平台讀取規則與網站輸出結果之間有落差。

第一層是**平台快取**。Facebook、LinkedIn、LINE、X 等平台為了節省抓取成本，可能沿用先前讀過的 URL 預覽資料。LinkedIn 官方說明也提到，同一個 URL 之前分享過時，預覽圖片與資訊可能已被快取，需透過 Post Inspector 更新新貼文的預覽。Facebook 則可使用 Sharing Debugger 重新抓取；不同平台的更新速度與快取策略不一定公開，建議不要在對外溝通中承諾固定幾小時一定刷新。

第二層是**平台支援差異**。同一張 `og:image` 在 Facebook 可能顯示為大圖，在 LINE、Threads 或 X 上可能因版面、比例或平台規則而被裁切。X 官方文件也列出 Twitter Card tags 與 Open Graph fallback 的對應方式，因此若 X 是主要分享渠道，除了 OG 之外，也應補齊 `twitter:card`、`twitter:title`、`twitter:description` 與 `twitter:image`。

第三層是**CMS 外掛或主題覆蓋**。以 WordPress 為例，如果同時啟用 Yoast SEO、Rank Math、All in One SEO，或主題本身也會輸出 OG 模板，就可能出現多組 `og:title`、`og:image` 互相衝突。最後平台讀到的內容，不一定是你以為在後台填寫的那一組。

排查時建議從「平台實際抓得到什麼」開始，而不是只看 CMS 後台欄位。確認原始碼中每一個 OG 屬性只有一組主要版本，再確認圖片 URL 可公開存取、HTTP 狀態正常、沒有 robots 或防盜連設定擋住外部爬蟲，最後再用各平台檢查工具重新抓取。

### opengraph 設定完成了，為什麼 Facebook 或 LINE 還是顯示舊圖片

社群平台與通訊軟體通常會對分享預覽做快取，因此你更新網站後，平台不一定會立刻重新讀取最新的 OG 標籤。處理順序可以這樣排：

1. 先檢查網頁原始碼，確認新的 `og:title`、`og:description`、`og:image`、`og:url` 已經實際輸出。
2. 直接開啟 `og:image` 圖片網址，確認未登入、無 cookie 的狀態下也能讀取。
3. 到 Facebook Sharing Debugger 或 LinkedIn Post Inspector 重新抓取 URL。
4. 若圖片換過但平台仍顯示舊圖，可改用新的圖片檔名或版本化路徑，例如 `/og/opengraph-cover-v2.jpg`。

LINE 官方 FAQ 說明，即使沒有設定 OGP，LINE 也可能自動從 URL 內取得文字或圖片產生預覽；這也代表若你沒有明確設定 OG，LINE 顯示的內容更可能由平台自行推測。若 LINE 是重要渠道，發布前應實際用手機與桌面版各測一次。

### OG 圖是什麼？尺寸要怎麼抓才不容易被裁切

`og:image` 指的是社群分享卡片上顯示的預覽縮圖，是讀者第一眼看到的視覺元素。跨平台實務上常用 **1200 x 630 像素、1.91:1** 的圖片作為主要版本，因為它能兼顧 Facebook、LinkedIn 與多數大圖預覽場景。

設計時請把主視覺、品牌標誌、人物臉部、產品與重點文字放在中央安全區，不要貼齊四邊。圖片文字越多，越容易在手機預覽或小圖裁切時失去可讀性；若一定要放字，建議只保留一句主標或品牌識別，並確保縮小後仍能辨識。

技術上也建議補上 `og:image:width`、`og:image:height` 與 `og:image:alt`。OGP 官方規格將 `og:image:alt` 視為建議搭配 `og:image` 提供的結構化屬性，可幫助描述圖片內容，也利於後續維護與檢查。

### WordPress、Next.js 或其他網站系統，要怎麼加入 Open Graph

不同系統的加入方式略有差異，但原則都是讓每個重要頁面輸出對應自身內容的 OG metadata。

WordPress 多數會透過 Yoast SEO、Rank Math、All in One SEO 等外掛，在文章或頁面編輯畫面設定 OG 標題、描述與圖片。若主題也有社群分享圖片欄位，請確認最終只輸出一組主要 OG 標籤，避免平台抓到重複或衝突版本。

Next.js App Router 可以使用 `metadata` 或 `generateMetadata` 宣告 metadata，官方文件說明 Next.js 會依這些設定產生相關 `<head>` tags；若需要每篇文章有不同 OG 圖，也可以搭配 `opengraph-image` 或動態 metadata 流程處理。使用 Pages Router、傳統前端框架或客製 CMS 時，則要確認 meta tags 是在初始 HTML 中就能被爬蟲讀到，而不是只靠前端 JavaScript 在瀏覽器端延後插入。

無論使用哪一種系統，原則都一樣：每個首頁、服務頁、產品頁、文章頁與活動頁，都應該有符合該頁內容的 `og:title`、`og:type`、`og:description`、`og:image` 與 `og:url`。不要全站共用同一張縮圖，也不要讓所有頁面輸出同一組社群標題。

完成 OG 設定後，可以回頭盤點網站現有內容頁、產品頁與活動頁，確認分享預覽是否符合行銷想呈現的版本。如果在過程中發現整體 SEO 結構、社群曝光與技術設定仍有優化空間，己見室 JiKenSitu 可以協助從 SEO 健檢、內容策略到 AI Search 可引用性一起盤整，讓網站在搜尋結果頁與社群分享場景都更穩定。

## 引用連結、參考連結

- [Open Graph Protocol 官方規格](https://ogp.me/)：用於確認 OGP 必填屬性、`og:image` 結構化屬性與 `og:image:alt` 建議。
- [Google Search Central：Influencing your title links in search results](https://developers.google.com/search/docs/advanced/appearance/good-titles-snippets)：用於確認 Google 產生搜尋標題可能參考 `<title>`、H1、`og:title` 等多種來源。
- [Google Search Central：Meta tags and attributes that Google supports](https://developers.google.com/search/docs/crawling-indexing/special-tags)：用於確認 Google 支援的主要 meta tags 與搜尋 snippet 控制邏輯。
- [Next.js：Metadata and OG images](https://nextjs.org/docs/app/getting-started/metadata-and-og-images)：用於確認 App Router 可透過 `metadata`、`generateMetadata` 與 OG image 檔案慣例產生 metadata。
- [X Developer Platform：Cards markup](https://developer.x.com/cards/markup)：用於確認 Twitter/X Cards 標籤與 Open Graph fallback 的對應關係。
- [LinkedIn Help：Use Post Inspector to refresh URL](https://www.linkedin.com/help/linkedin/answer/a6233775)：用於確認 LinkedIn URL 預覽可能使用快取，以及 Post Inspector 可更新新貼文預覽。
- [LINE Developers FAQ](https://developers.line.biz/en/faq/)：用於確認 LINE 對 OGP tags 與 URL preview 的官方說明。
- [Meta Sharing Debugger](https://developers.facebook.com/tools/debug/)：用於檢查 Facebook 分享預覽與重新抓取 URL。
