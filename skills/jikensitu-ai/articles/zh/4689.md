# AI 爬蟲 robots.txt 設定指南

[己見室原文](https://jikensitu.com/seo-knowledge/ai-crawler-robots-txt/) · 2026-12-07 UTC · [主題參考](../../references/ai-search.md)

GPTBot、ClaudeBot、Google-Extended 這些名字越來越常出現在伺服器紀錄裡，站長也開始碰到同一組問題：要不要擋？擋了會不會連 ChatGPT 搜尋或 Google 搜尋的曝光一起丟掉？robots.txt 到底管得了多少？實務上常見的狀況是，有人從網路上複製一段全擋的規則貼上去，幾週後才發現連一般搜尋爬蟲都受到影響。

下面依序說明 robots.txt 的控制範圍、怎麼按內容價值選策略、寫好規則後怎麼驗證，最後回答幾個設定時最容易搞混的問題。

## 先分清楚 AI 爬蟲 robots.txt 能控制什麼

robots.txt 是一個放在網域根目錄的純文字檔，網址固定是 `https://你的網域/robots.txt`。它用 `User-agent`（爬蟲名稱）、`Disallow`（不要抓取的路徑）和 `Allow`（允許抓取的路徑）等指令，告訴爬蟲網站哪些範圍可以抓。這套規則在 2022 年正式成為網際網路標準 RFC 9309；各服務的自動爬蟲是否遵守、使用哪個名稱，仍應以業者當前的官方文件為準。

它的定位是一份「公開的抓取偏好聲明」，只對願意遵守規則的爬蟲有效。它不會要求登入，也沒有辦法在技術上阻止請求送達伺服器。設定之前先有這個認知，後面挑策略時就比較不會高估它的效果，也不會低估設錯的代價。

資料來源：[RFC 9309 Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)、[Google 搜尋中心：robots.txt 簡介](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

### 先辨識訓練爬蟲與搜尋爬蟲的差別

同一家 AI 公司常常同時派出好幾種爬蟲，用途各不相同。有的抓內容來訓練模型，有的建立 AI 搜尋索引，有的則是使用者在對話中要求讀取某個網頁時才臨時抓取。把它們當成同一個對象一起擋，常會擋掉你其實想保留的曝光管道。

設定前，建議先回答兩個問題：

1. **你是否願意讓內容被用於模型訓練？** 這決定訓練型爬蟲要不要擋。
2. **你是否希望在 AI 搜尋或 AI 回答中被找到、被引用？** 這決定搜尋型與使用者觸發型爬蟲要不要放行。

以下是主要業者在官方文件中公布的爬蟲名稱與用途（2026 年 9 月整理）：

| 業者 | User-agent | 主要用途 | 擋掉後的影響 |
| --- | --- | --- | --- |
| OpenAI | `GPTBot` | 蒐集可能用於模型訓練的內容 | 降低內容進入訓練資料的機會 |
| OpenAI | `OAI-SearchBot` | 讓網站出現在 ChatGPT 搜尋結果並被連結 | 可能減少在 ChatGPT 搜尋中被呈現 |
| OpenAI | `ChatGPT-User` | 使用者在 ChatGPT 中觸發的頁面讀取 | OpenAI 已調整說明，robots.txt 不一定適用 |
| Anthropic | `ClaudeBot` | 蒐集可能用於模型訓練的公開內容 | 未來內容會被排除於訓練資料 |
| Anthropic | `Claude-SearchBot` | 提升 Claude 搜尋結果的品質與相關性 | 可能降低在 Claude 搜尋回答中的能見度 |
| Anthropic | `Claude-User` | 使用者提問時由 Claude 讀取網頁 | Claude 無法應使用者要求讀取你的頁面 |
| Google | `Google-Extended` | 控制內容是否用於 Gemini 訓練與 grounding | Google 表示不影響 Google 搜尋收錄與排名 |

有一點要特別留意：`Google-Extended` 沒有獨立的 HTTP User-agent 字串，它只是一個 robots.txt 控制標記，實際抓取仍由既有的 Google 爬蟲完成，所以你在伺服器紀錄裡找不到它。另外，`Googlebot` 是 Google 搜尋的主要爬蟲，擋掉它會直接影響一般搜尋收錄，千萬別和 `Google-Extended` 搞混。

延伸閱讀｜[robots.txt 的基礎設定](https://jikensitu.com/seo-knowledge/robotstxt-introduction/)

爬蟲名稱與用途會隨業者政策調整，例如 OpenAI 曾修改 `ChatGPT-User` 的說明，拿掉原本遵守 robots.txt 的描述。表格請當作設定起點，每次調整規則前，最好逐一重新確認各服務的官方文件。

資料來源：[OpenAI 爬蟲總覽](https://developers.openai.com/api/docs/bots)、[Anthropic 爬蟲說明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)、[Google 常見爬蟲文件](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)

### 不要把 robots.txt 當成敏感資料保護措施

robots.txt 的內容任何人都能打開來看，不遵守協議的程式也可以直接略過。如果你在檔案裡寫了 `Disallow: /internal-reports/`，等於公開告訴所有人這個路徑存在。

實務上要把兩種需求分開處理：

| 需求 | 典型內容 | 適合的做法 |
| --- | --- | --- |
| 不希望被爬取 | 站內搜尋結果頁、篩選參數頁、測試用頁面 | robots.txt 規則 |
| 必須限制存取 | 會員資料、客戶報表、付費內容、後台管理介面 | 登入驗證、帳號權限、IP 限制、伺服器端存取控制 |

屬於第二類的內容，應該在後端設好權限，讓未授權的請求直接拿到 401 或 403 回應。敏感路徑也不需要寫進 robots.txt，被權限擋住的頁面本來就抓不到，列出來反而多暴露一條線索。如果擔心不守規則的爬蟲大量抓取，可以用 WAF 或 CDN 的機器人管理功能按 User-agent 或 IP 驗證阻擋，這屬於伺服器層的控制，效力比 robots.txt 強。

資料來源：[Google 搜尋中心：robots.txt 簡介](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

## 依內容價值選擇 AI 爬蟲 robots.txt 策略

寫規則之前，先用四個條件幫網站定位：

| 判斷條件 | 傾向開放 | 傾向限制 |
| --- | --- | --- |
| 內容公開程度 | 部落格、產品介紹、服務說明 | 會員區、半公開資源 |
| 付費或機密性 | 免費公開、以導流為目的 | 付費報告、獨家研究、授權內容 |
| 伺服器負載 | 流量穩定、主機資源充足 | 爬蟲請求量已明顯拖慢網站 |
| AI 搜尋能見度需求 | 希望在 ChatGPT、Claude、Gemini 回答中被引用 | 對 AI 導流沒有需求，或有授權考量 |

以 B2B 服務網站為例，內容多半是用來建立專業形象與吸引詢問，通常會傾向保留搜尋能見度；新聞媒體或付費研究機構的內容本身就是商品，就比較常限制訓練用途。沒有一種設定適合所有網站，而且就算放行搜尋型爬蟲，也只是讓內容具備被發現的條件，AI 平台會不會實際引用，還要看內容品質、主題相關性和平台自己的機制。

### 策略一 保留公開內容的搜尋可見性

適合對象：多數以公開內容為主的企業官網、部落格、電商網站。公開頁面照常開放，只限制後台、購物車、站內搜尋這類不需要被處理的路徑。

“`txt

## 一般搜尋引擎，保留公開內容，限制非公開路徑

User-agent: Googlebot
Disallow: /wp-admin/
Disallow: /cart/
Disallow: /search/
Allow: /wp-admin/admin-ajax.php

## AI 搜尋用途爬蟲，同樣只限制非公開路徑

User-agent: OAI-SearchBot
Disallow: /cart/
Disallow: /search/

User-agent: Claude-SearchBot
Disallow: /cart/
Disallow: /search/

Sitemap: https://www.example.com/sitemap.xml
“`

這個寫法的重點在於「按爬蟲個別寫、路徑寫清楚」。只擋功能性路徑，文章、產品和服務頁都保持可抓取。範例裡的爬蟲名稱僅供示範，正式發布前，請對照 OpenAI、Anthropic、Google 等服務的官方文件，確認名稱拼法正確、目前仍在使用，以及對方支援哪些指令（例如 Anthropic 表示支援 `Crawl-delay`，Google 則不支援）。

資料來源：[Google 搜尋中心：建立 robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt)、[Search Engine Journal：Anthropic 爬蟲細分](https://www.searchenginejournal.com/anthropics-claude-bots-make-robots-txt-decisions-more-granular/568253/)

### 策略二 限制訓練並保留搜尋用途

適合對象：擔心原創內容被拿去訓練模型，但仍希望在 AI 搜尋回答裡被找到的網站，例如專業顧問、原創評測、研究型內容。做法是只擋訓練型爬蟲，搜尋型爬蟲照常放行，不要用 `User-agent: *` 一次全部擋掉。

“`txt

## 訓練用途爬蟲，全站不允許抓取

User-agent: [訓練用爬蟲名稱-A]
Disallow: /

User-agent: [訓練用爬蟲名稱-B]
Disallow: /

## 搜尋用途爬蟲，開放公開內容，僅限制非公開路徑

User-agent: [搜尋用爬蟲名稱-A]
User-agent: [搜尋用爬蟲名稱-B]
Allow: /
Disallow: /cart/
Disallow: /search/

Sitemap: https://www.example.com/sitemap.xml
“`

以 2026 年 9 月的官方文件來說，訓練用途可以替換成 `GPTBot`、`ClaudeBot`、`Google-Extended`，搜尋用途可以替換成 `OAI-SearchBot`、`Claude-SearchBot`。業者會新增或調整爬蟲，這份名單要定期更新，不能當成一次設定就一勞永逸。

範例中三個元素的作用：

- **規則群組**：一個或多個 `User-agent` 行加上底下的指令，組成一個群組。爬蟲會找到最符合自己名稱的群組，只套用那一組規則，不會同時套用  群組。所以如果你另外有一段 `User-agent:` ，裡面的限制不會自動套到已經有專屬群組的爬蟲身上，專屬群組要自己寫完整。
- **Disallow**：列出不要抓取的路徑。`Disallow: /` 代表整站。
- **Allow**：在較大的禁止範圍中開放特定路徑。依 RFC 9309，規則衝突時以路徑比對最長、最精確的那條為準；長度相同時，Allow 優先。

資料來源：[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)、[Google 搜尋中心：robots.txt 規格解讀](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)、[OpenAI 爬蟲總覽](https://developers.openai.com/api/docs/bots)

### 策略三 全面限制前先檢查代價

全站封鎖只適合少數情境，例如內容全部是付費授權、網站還在內部測試，或業主明確不希望與任何 AI 服務互動。發布之前，建議逐項確認：

- **有沒有誤擋一般搜尋引擎？** 用 `User-agent: *` 搭配 `Disallow: /`，連 Googlebot、Bingbot 都會一起擋，自然搜尋流量可能大幅下滑。
- **公開內容的發現管道會不會受影響？** 擋掉 AI 搜尋型爬蟲後，品牌在 ChatGPT、Claude 等平台的回答中被提及、被連結的機會可能減少。
- **需求是不是其實該用權限控管？** 如果目標是防止內容外流，robots.txt 擋不了不守規則的程式，登入與權限才是對的工具。
- **伺服器負載能不能用其他方式解決？** 如果是爬蟲請求太頻繁，先考慮 `Crawl-delay`（有支援的業者）、CDN 快取或流量限制，不需要一刀切。

全擋的代價通常要幾週後才會在流量報表上出現，要還原也需要時間等爬蟲重新抓取。這個決定最好放在內容授權策略裡評估，不要當成預設值。

## 寫入規則後用三步確認沒有誤擋

規則上線後，照以下順序檢查：

1. **確認檔案可讀**
   - 動作：用瀏覽器開啟 `https://你的網域/robots.txt`。
   - 必要條件：檔案放在網域根目錄、回應狀態碼是 200、編碼為 UTF-8 純文字。子網域（例如 `blog.example.com`）要各自放一份。
   - 完成確認：看得到剛寫入的最新規則，不是舊版快取，也不是 404 或 5xx 錯誤頁。依 Google 說明，robots.txt 若回應 5xx，Google 可能暫停抓取整個網站。

1. **逐條比對 User-agent 與路徑**
   - 動作：把每個群組的爬蟲名稱與官方文件對照，檢查拼字、大小寫、路徑開頭的斜線，以及萬用字元 `*`、結尾符號 `$` 的使用。
   - 必要條件：手邊有一份要保護與要開放的重要 URL 清單。
   - 完成確認：每個重要 URL 都能說出它會被哪個群組、哪條規則處理，而且結果符合預期。

1. **用工具與紀錄觀察結果**
   - 動作：到 Google Search Console 的 robots.txt 報告查看 Google 抓到的版本與錯誤，並用網址檢查工具測試重點頁面；另外從伺服器紀錄或 CDN 報表篩選 AI 爬蟲的 User-agent。
   - 必要條件：已驗證 GSC 資源，並能取得存取紀錄。
   - 完成確認：GSC 沒有剖析錯誤，被擋的爬蟲請求在紀錄裡減少或只剩抓取 robots.txt，開放的爬蟲仍能正常取得頁面。

資料來源：[Google 搜尋中心：robots.txt 報告](https://support.google.com/webmasters/answer/6062598)、[Google 如何解讀 robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)

### 檢查公開網址與必要資源沒有被擋住

驗證時請拿實際 URL 測試，不要只憑規則推想。建議列一份清單，至少包含：

- 流量最高的 5 到 10 篇文章
- 主要產品頁、服務頁、分類頁
- 首頁與聯絡頁
- 頁面渲染需要的 CSS、JavaScript 與圖片檔

CSS 和 JavaScript 特別容易被忽略。像 `Disallow: /assets/` 或 `Disallow: /wp-includes/` 這類規則，可能讓 Google 無法完整渲染頁面，進而影響它對版面與行動裝置友善程度的判斷。可以在 GSC 網址檢查工具中執行「測試線上網址」，查看已渲染的畫面和「網頁資源」是否有項目顯示遭 robots.txt 封鎖。

如果規則是從測試站複製過來的，一定要搜尋整份檔案有沒有殘留 `User-agent: *` 加 `Disallow: /`。網站搬家或改版上線後自然流量突然下滑，這是最常見的原因之一。這時可以先檢查 GSC 的「網頁索引」報告中，「遭到 robots.txt 封鎖」的網址數量是否在上線日前後暴增。

資料來源：[Google 搜尋中心：網址檢查工具](https://support.google.com/webmasters/answer/9012289)

### 將 Sitemap 與爬取管理一起檢查

在 robots.txt 中宣告 Sitemap，可以幫爬蟲更快找到你認為重要的 URL。這個宣告只是提示，爬蟲會不會抓、多久抓一次，還是看網站品質、內容更新頻率與伺服器回應狀況。

檢查重點：

- **使用完整網址**：要寫 `Sitemap: https://www.example.com/sitemap.xml`，包含通訊協定與網域，不能只寫相對路徑。
- **網址與規則一致**：Sitemap 裡的 URL 不應落在 Disallow 範圍內，否則等於一邊邀請、一邊拒絕。
- **多個 Sitemap 可以分行列出**：大型網站若使用 Sitemap 索引檔，宣告索引檔的網址即可。

網站規模越大，越需要把爬取資源留給重要頁面。電商網站的篩選組合（顏色、尺寸、價格排序）、站內搜尋結果頁、帶追蹤參數的重複網址，可能產生數萬個低價值 URL。這類網站可以考慮用 `Disallow: /*?sort=` 或 `Disallow: /search` 這類規則排除；頁數只有幾百頁的中小型網站，通常不必過度處理，先確保 Sitemap 正確、內部連結清楚就好。

資料來源：[Google 搜尋中心：建立並提交 Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)、[Google 大型網站檢索預算管理](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget)

## 常見問題

### robots.txt 擋住 AI 爬蟲就能完全防止內容被使用嗎

沒辦法完全防止。robots.txt 只是寫給遵守規則的爬蟲看的公開指引，對不守協議的程式沒有強制力；另外，內容也可能透過第三方轉載、使用者貼上等管道被取用。業者承諾的效力也有範圍，例如 Anthropic 表示擋掉 ClaudeBot 後，會把網站「未來」的內容排除在訓練資料外。如果內容有存取限制需求，還是要回到登入驗證、帳號權限和伺服器端的保護措施。

資料來源：[Anthropic 爬蟲說明](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)

### 使用 User-agent 星號會影響哪些爬蟲

`User-agent: *` 是通用規則，適用於所有「沒有專屬群組」的爬蟲，範圍包含 Googlebot、Bingbot 等一般搜尋引擎，不限於 AI 爬蟲。在星號群組寫 `Disallow: /`，等於要求所有沒被個別點名的爬蟲都不要抓取整站。想做精細控制，建議改用經官方文件確認過的個別 User-agent 分別寫規則；星號群組只保留大家都適用的限制，例如後台與站內搜尋路徑。發布前，記得用重要頁面實測一次。

### robots.txt 與 noindex 該怎麼選

兩者處理的目的不同。robots.txt 管理的是「能不能抓取」，noindex 則是要求搜尋引擎「不要把這頁放進索引」。被 robots.txt 擋住的頁面，如果有其他網站連過來，仍可能以只有網址、沒有摘要的形式出現在搜尋結果，所以封鎖抓取不等於不收錄。

如果目的是讓頁面不出現在搜尋結果，應該讓爬蟲可以讀取該頁，再在 HTML 中加上 `<meta name="robots" content="noindex">`；PDF、圖片等非 HTML 檔案，則用 HTTP 回應標頭 `X-Robots-Tag: noindex`。同一個頁面不要同時用 robots.txt 擋住又加 noindex，爬蟲讀不到頁面，就看不到 noindex 指令。等頁面確定從索引移除後，再依需求決定要不要加上抓取限制。

資料來源：[Google 搜尋中心：使用 noindex 封鎖索引](https://developers.google.com/search/docs/crawling-indexing/block-indexing)、[Google 搜尋中心：robots.txt 簡介](https://developers.google.com/search/docs/crawling-indexing/robots/intro)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 9309：Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html)：驗證 robots.txt 的標準化規格與規則語意。
- [OpenAI：Overview of OpenAI Crawlers](https://developers.openai.com/api/docs/bots)：驗證 GPTBot、OAI-SearchBot 與 ChatGPT-User 的用途，以及 robots.txt 的適用範圍。
- [Anthropic：網站擁有者如何控制爬蟲](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)：驗證 ClaudeBot、Claude-SearchBot、Claude-User 與 Crawl-delay 支援情況。
- [Google：Google's common crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)：驗證 Google-Extended 的控制範圍、HTTP User-agent 與 Google 搜尋收錄的關係。
- [Google：Create and Submit a robots.txt File](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt)：驗證 robots.txt 的公開測試與 Search Console 檢查方式。
