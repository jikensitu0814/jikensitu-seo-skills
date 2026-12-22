# Elementor 怎麼用？官方下載、免費版與 Pro 的選擇，到做出第一個 WordPress 頁面

[己見室原文](https://jikensitu.com/seo-knowledge/elementor-guide/) · 2026-12-07 UTC · [主題參考](../../references/web.md)

想自己改 WordPress 頁面，搜尋「Elementor 下載」或「Elementor 教學」時，常會看到外掛目錄、官網方案、主機套裝和各種外掛包混在一起，很難分清哪個才是官方版本、免費版夠不夠用。己見室小編依官方資料整理三件事：官方下載入口在哪裡、安裝前要先確認什麼，以及用免費版做出第一個介紹頁的完整流程。最後也會談到後續維護與網站速度。

## Elementor 是什麼？官方下載入口在哪裡

Elementor 是 WordPress 的視覺化網站建構外掛。它的核心外掛免費，用拖放的方式在畫面上直接排版，所見即所得，不用寫程式碼。官方入口有兩個：產品說明、付費方案和說明中心在 [Elementor 官方網站](https://elementor.com/)；免費核心外掛則放在 [WordPress 官方外掛目錄的 Elementor 頁面](https://tw.wordpress.org/plugins/elementor/)，外掛名稱為「Elementor Website Builder」，作者標示為 Elementor。

開始之前，先把三個常被混在一起的東西分清楚：

| 項目 | 角色 | 由誰提供 |
| --- | --- | --- |
| 主機服務 | 存放網站檔案與資料庫、提供網址與 PHP 環境 | 主機商 |
| WordPress | 網站的內容管理系統，管理頁面、文章、使用者與外掛 | 安裝在主機上的開源系統 |
| Elementor | WordPress 裡的頁面編輯外掛，負責視覺排版 | Elementor 官方 |

安裝 Elementor 的前提是已經有一個能登入後台的 WordPress 網站。免費核心外掛主要負責視覺編排；網域、主機、網站備份與 WordPress 本身的更新仍需由網站管理者或所選主機服務處理。

外掛目錄列出的穩定版為 4.3.5，需要 WordPress 6.8 以上與 PHP 7.4 以上，有效安裝數超過一千萬（[WordPress.org 外掛頁](https://tw.wordpress.org/plugins/elementor/)）。

## 免費版和 Elementor Pro 怎麼選

一般內容頁用免費版就能完成。需要控制整站的頁首頁尾、收集表單資料、製作彈出視窗或自訂 WooCommerce 商品頁時，才需要評估 Pro。下表依需求整理：

| 你的需求 | 免費核心外掛 | 需要 Pro 或其他搭配的情況 |
| --- | --- | --- |
| 單頁內容排版（標題、文字、圖片、按鈕、影片） | 可以，提供 40 多種免費元件、拖放編輯與響應式設定 | 一般不需要 |
| 全站色彩、字型一致 | 可以用 Variables、Classes 等設計系統管理 | 一般不需要 |
| 從模板起手、儲存自己的版型 | 可以使用免費官方模板與網站套組；標示 Pro 的內容需付費授權 | Components（把容器變成可重用元件）屬 Pro 功能 |
| 自訂頁首、頁尾、文章頁版型（Theme Builder） | 免費版不含，要靠佈景主題本身的設定 | 每個 Pro 方案都有 |
| 聯絡表單 | 免費版沒有表單元件，可另外搭配表單外掛 | Essential 有表單建構器，可透過電子郵件收件，但不含 WordPress 後台 Submissions 儲存與管理；Advanced Solo 以上包含此功能 |
| 彈出視窗、自訂程式碼與 CSS | 不含 | Advanced Solo 以上 |
| WooCommerce 商品頁、結帳頁客製 | 不含 | Advanced Solo 以上 |

表單收件方式可參考 [Elementor 電子郵件設定](https://elementor.com/help/form-widget-email-settings/)，方案功能則見 [官方比較表](https://elementor.com/pricing/)。

付費部分，官網的 Pro 方案分為 Essential、Advanced Solo（1 個網站）、Advanced（3 個網站）與 Expert（25 個網站）。官方標示 Essential 為 1 個網站、每年 US$60，採年繳；續約時以當期定價計費，價格不含稅（[Elementor 方案頁](https://elementor.com/pricing/)、[官方價格資料](https://elementor.com/pricing.md)）。首次購買 Pro 訂閱有 30 天退款期，升級、續約及其他訂閱變更不適用（[購買與退款條款](https://elementor.com/terms/store-policies/)）。各方案金額會隨促銷調整，建議以結帳頁的金額與續約價為準來比較，比沿用網路上的舊報價可靠。

用頁數判斷要不要升級不太準。十頁的形象網站，如果頁首頁尾交給主題處理、表單用其他外掛，免費版就夠了。只有一頁的活動網站，如果必須做彈出視窗，就會碰到 Pro 的範圍。

方案頁上的 Elementor One 系列（One、One Agency），是 Pro 功能再加上每月額度與其他工具的整合訂閱（[Elementor 方案頁](https://elementor.com/pricing/)）。只是想編輯頁面的話，看 Editor Pro 的方案就夠了。

## 用 Elementor 完成第一個頁面

這一節的目標是做出一個簡單的介紹頁，包含清楚的標題、一段說明文字、一張圖片和一個可點擊的按鈕。開始前先準備好：

- WordPress 管理員帳號（要能安裝外掛）
- 頁面標題與說明文案
- 一張已壓縮的圖片，以及一句描述圖片內容的替代文字
- 按鈕要連到的網址，例如聯絡頁或服務頁

**操作環境**：Elementor 4.3.x 免費版，全新安裝。官方說明 2026 年 4 月起新網站預設使用版本 4，元件面板上方會出現新的 Atomic 元素；舊網站升級到 4.x 時不會自動切換，維持原本的編輯方式（[Elementor V4 FAQ](https://elementor.com/products/website-builder/v4-faq/)）。如果你的面板看起來不一樣，可能是網站關閉了 Atomic Editor，元件名稱會和下文不同，但「容器 → 內容 → 樣式」的順序還是一樣。

### 安裝官方外掛，建立可編輯的頁面

1. **確認系統需求**：WordPress 6.8 以上、PHP 7.4 以上（官方強烈建議 8.3 以上）、MySQL 5.6 或 MariaDB 10.5 以上，WordPress 記憶體上限至少 256 MB（建議 512 MB；另裝 WooCommerce 等外掛時也須符合其需求），瀏覽器不支援 Internet Explorer（[Elementor 系統需求](https://elementor.com/help/requirements/)）。PHP 版本和記憶體上限可在主機控制台查看，或到 WordPress 後台「工具 → 網站狀態 → 資訊」查看。
2. **先備份，在測試環境試裝**：已經上線的正式網站，先完整備份檔案與資料庫，再到主機提供的測試站（staging）安裝確認。
3. **從後台找到官方外掛**：進入「外掛 → 安裝外掛」，搜尋 Elementor，確認名稱為 Elementor Website Builder、作者為 Elementor，再按「立即安裝」並「啟用」（[官方安裝流程](https://elementor.com/help/find-install-wordpress-plugins/)）。
4. **新增頁面並開啟編輯器**：到「頁面 → 新增頁面」，輸入頁面標題，點選「使用 Elementor 編輯」（Edit with Elementor）按鈕進入編輯畫面。

如果找不到「安裝外掛」選單，通常是帳號權限不夠，或主機方案限制安裝外掛。安裝時出現 PHP 版本、記憶體不足等錯誤，要先請網站管理者或主機商調整環境。重複刪除再安裝解決不了這類問題，還可能留下殘缺的設定。

已經決定使用 Pro 的話，Pro 是另一個外掛，要保留免費核心外掛：到 Elementor 官網帳戶下載 Pro 外掛的 zip 檔，在「外掛 → 安裝外掛 → 上傳外掛」安裝啟用，再依畫面提示連結帳戶、啟用授權（[Pro 安裝說明](https://elementor.com/help/installing-elementor-pro/)）。

### 先建立容器，再放入文字、圖片與按鈕

Elementor 的排版邏輯是先放一個容器決定區塊的排列方式，再往容器裡放內容元件。以這個介紹頁為例：

1. **建立版面容器**：從左側元素面板拖入 Flexbox 版面元素，方向設為直向排列，內容就會由上而下依序堆疊。Flexbox 適合一排或一列的排列；如果需要多欄網格，可以改用 Grid（[Elementor 開發者文件：Atomic Elements](https://developers.elementor.com/docs/data-structure/atomic-elements)）。
2. **拖入標題與說明文字**：把標題元件拖進容器，輸入頁面主標題；下方再放一個段落元件，貼上說明文字。
3. **放置圖片**：拖入圖片元件，從媒體庫選圖。替代文字（alt）建議在媒體庫的圖片詳細資訊中填寫，用一句話描述圖片內容，例如「團隊在會議室討論網站架構」。螢幕閱讀器會讀出這段文字，搜尋引擎也靠它理解圖片內容；純裝飾圖使用空的 alt 值（[Google 圖片 SEO 最佳做法](https://developers.google.com/search/docs/appearance/google-images)、[W3C 裝飾圖片說明](https://www.w3.org/WAI/tutorials/images/decorative/)）。
4. **設定按鈕連結**：拖入按鈕元件，修改按鈕文字，在連結欄位貼上目標網址。連到外部網站時，再決定要不要在新分頁開啟。

**字級和標題層級是兩個設定。** 標題元件的 HTML 標籤（H1–H6）決定它在頁面結構中的層級，字體大小則在樣式中調整。整頁通常只用一個 H1 作為主標題，其他段落標題依層級使用 H2、H3。不要為了讓字變大就把小標題設成 H1，也不要為了讓字變小就把主標題設成 H4（[標題元件設定](https://elementor.com/help/heading-element/)）。

**全域色彩與字型**：在 4.x 的 Atomic 編輯器中，可以把品牌色、字體和尺寸存成 Variables，或把常用樣式存成 Classes。之後只要修改變數或類別，所有套用的元件都會一起更新（[Elementor 4.0 發布說明](https://elementor.com/blog/editor-40-atomic-forms-pro-interactions/)）。第一個頁面建議先建立主色、輔助色和內文字體，再套到標題與按鈕上，以後新增頁面才不用逐一調色。

**調整間距**：選取容器，用 padding（內距）控制內容和容器邊緣的距離，用 gap 控制元件之間的距離。不必在每個元件上各自加 margin，這樣比較好維護。

編輯時可能想改容器卻選到裡面的標題。這時打開頂部工具列的 Structure 結構面板（舊稱 Navigator），用樹狀結構點選正確的容器或元件即可（[頁面結構面板](https://elementor.com/help/navigator/)）。

如果有現成的官方模板或網站套組符合需求，也可以從模板起手，再替換文字與圖片。容器、標題層級與替代文字的檢查方式跟上面相同。

### 檢查手機版與實際連結後再發布

編輯器裡看到的畫面是「編輯中的預覽」，還載入了編輯工具；訪客看到的是發布後的前端頁面，可能還會受到快取、主題樣式和其他外掛影響。發布前建議依下列順序檢查：

- [ ] 用編輯器頂部工具列的 Responsive views 切換桌機、平板與手機，確認字體大小、行距與段落間距（[頂部工具列說明](https://elementor.com/help/elementor-top-bar/)）
- [ ] 圖片在手機上沒有被裁切或變形，檔案沒有大到拖慢載入
- [ ] 按鈕在手機上夠大、方便點擊，周圍沒有其他連結擠在一起
- [ ] 實際點一次每個按鈕與連結，確認目的地正確
- [ ] 先存成草稿並預覽，確認沒問題再發布
- [ ] 發布後用無痕視窗（未登入狀態）和自己的手機打開正式網址再看一次

如果這個頁面要當作網站首頁，再到 WordPress 後台「設定 → 閱讀」，把「首頁顯示」設為「靜態頁面」並選擇這個頁面後儲存。一般內頁不需要這個步驟（[WordPress 靜態首頁設定](https://wordpress.org/documentation/article/create-a-static-front-page/)）。

## 版面做得出來，之後也要維護得了

Elementor 降低了排版門檻，但網站上線後，內容更新、外掛相容性和版本升級的工作仍然存在。決定要不要大量使用 Elementor 時，可以從四個方面評估：

| 評估面向 | 可以先問的問題 |
| --- | --- |
| 更新頻率 | 這類頁面多久改一次？是改文字，還是改版型？ |
| 維護人員 | 日後誰負責更新？對方熟悉 Elementor 還是區塊編輯器？ |
| 既有編輯器 | 網站現在用什麼建置？全面改用的工作量多大？ |
| 頁面效能 | 代表頁面在手機上的實測載入表現如何？ |

工具本身不會決定 SEO 的好壞。標題層級、內容品質、圖片處理和載入速度，用哪種編輯器都要顧好；網路上個別使用者遇到的問題，也不一定會出現在你的網站。

### 先決定哪些內容需要視覺編排

比較常見的三類頁面：

| 頁面類型 | 版面客製程度 | 更新頻率 | 適合的編輯方式 |
| --- | --- | --- | --- |
| 活動頁、銷售頁 | 高，需要特殊版型與視覺 | 活動期間常改 | Elementor 能發揮優勢 |
| 公司介紹、服務頁等固定形象頁 | 中到高 | 低 | 適合用 Elementor 建立，再存成可重用版型 |
| 部落格文章、最新消息 | 低，重點在文字 | 高，持續新增 | 用 WordPress 區塊編輯器通常就夠了 |

原則是把複雜版型集中在少數幾個可重用的模板，日常內容保留簡單的編輯方式。如果每篇文章都用 Elementor 從頭排版，接手的人得先學會工具才能更新內容，版面也容易越改越不一致。文章類內容如果用不到特殊版型，保留 WordPress 區塊編輯器即可。不用全站都改成 Elementor，也不必為了整齊把它全部移除。

### 網站變慢時，先找出瓶頸，不要急著加外掛

頁面變慢時，可以照下列順序排查：

1. **量測代表頁面**：挑首頁、主要服務頁和一篇文章，用 PageSpeed Insights 和實際手機測量，記錄 LCP 等指標作為基準。PageSpeed Insights 會同時顯示真實使用者資料（如果有）和實驗室測試結果（[PageSpeed Insights 說明](https://developers.google.com/speed/docs/insights/v5/about)）。
2. **檢查圖片**：先檢查圖片尺寸過大、沒有壓縮，或首屏 LCP 大圖被設為延遲載入的情況（[Google LCP 優化指南](https://web.dev/articles/optimize-lcp)）。
3. **檢查第三方腳本**：聊天工具、追蹤碼、嵌入影片、社群小工具，逐一確認還有沒有在用。
4. **檢查未使用的元件與版面結構**：容器一層包一層、隱藏起來但仍會載入的區塊、頁面上用不到的動畫與元件，都會增加頁面負擔。
5. **調整 Elementor 的效能選項**：官方說明中心列出 Optimized Image Loading（替 LCP 圖片加上優先載入、首屏以下圖片延遲載入）、Lazy Load Background Images（除第一張外的背景圖延遲載入）、Optimized Gutenberg Loading（移除用不到的區塊編輯器腳本與樣式）等選項，另外還有實驗性的 Element Caching（[Elementor：Improve performance features](https://elementor.com/help/what-are-performance-experiments/)）。如果快取外掛已經做了圖片延遲載入，要確認兩邊沒有重複設定。
6. **最後評估主機、快取與加速外掛**：前面都處理過仍然偏慢，再看主機資源是否不足，或是否需要伺服器端快取。

一次只調整一類因素，改完用同一組頁面重新量測，才知道是哪個調整有效。頁面變慢的原因不一定在 Elementor，同時疊加多個加速外掛，反而可能造成衝突或讓問題更難追查。這些調整的效果要靠實測確認，分數和排名都不會因為某個選項就有固定的提升。

## 常見問題

### Elementor 的中文介面在哪裡設定？

Elementor 編輯器會跟著 WordPress 的語言設定顯示。整個網站要用中文，到「設定 → 一般 → 網站語言」選擇繁體中文。只想讓自己的編輯介面變成中文、網站維持其他語言，則到「使用者 → 個人資料 → 語言」選擇偏好語言，儲存個人資料後，編輯器會使用該語言。若清單沒有繁體中文，先在網站語言安裝繁體中文，再切回原網站語言；必要時到「控制台 → 更新」更新翻譯（[Elementor：設定編輯器語言](https://elementor.com/help/set-editor-language/)）。翻譯完整度會依版本和元件而不同，新功能或第三方擴充元件可能還是英文；找不到中文選項時，可以用英文功能名稱對照官方說明。

### 編輯畫面一直載入，該先檢查什麼？

先儲存目前的內容並備份網站，可以的話在測試站排查，再依序檢查：

1. **環境需求**：PHP 版本與記憶體上限是否符合官方最低需求。
2. **版本相容性**：Elementor、Pro 與 WordPress 版本是否相符，最近有沒有更新過哪個外掛。
3. **快取**：清除快取外掛、主機與 CDN 的快取，排除最佳化外掛合併腳本造成的問題。
4. **外掛或主題衝突**：用 Elementor 的 Safe Mode（到「Elementor → Editor → Tools」啟用；單站需管理員權限，多站網路需超級管理員）。它會在編輯器內暫時隔離其他主題、外掛與實驗功能，不改變訪客看到的網站；開啟後能正常編輯，可優先在測試站逐項排查外掛、主題與實驗功能。排查完成後關閉 Safe Mode（[Elementor：Safe Mode](https://elementor.com/help/what-is-safe-mode/)）。

Safe Mode 開啟後還是無法編輯的話，官方建議接著檢查記憶體、前後台網址是否一致，以及進階設定中切換編輯器載入方式等選項（[Elementor：Can't edit with Elementor](https://elementor.com/help/cant-edit-with-elementor/)）。不要直接在正式站停用所有外掛，這可能讓表單、會員或金流功能中斷。

### 使用 Elementor 一定要換佈景主題嗎？

不一定。多數正常維護的主題都能搭配 Elementor 使用，先在測試站開一個頁面試編輯，確認畫面正常即可。要注意的是頁首、頁尾和內容寬度由誰控制：免費版不含 Theme Builder，這些通常仍由主題設定。

遇到主題樣式和 Elementor 互相干擾，或者想讓 Elementor 完整掌控版面時，才需要考慮換主題，例如官方提供的輕量主題 [Hello Elementor](https://elementor.com/hello-theme/)。切換前先在測試站確認頁首、頁尾、選單和既有頁面都正常，再套用到正式站。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [WordPress 官方 Elementor 外掛目錄](https://tw.wordpress.org/plugins/elementor/)
- [Elementor 方案比較](https://elementor.com/pricing/)
- [Elementor 官方價格資料](https://elementor.com/pricing.md)
- [Elementor 購買與退款條款](https://elementor.com/terms/store-policies/)
- [Elementor V4 FAQ](https://elementor.com/products/website-builder/v4-faq/)
- [Elementor 系統需求](https://elementor.com/help/requirements/)
- [Elementor Core 安裝](https://elementor.com/help/find-install-wordpress-plugins/)
- [Elementor Pro 安裝](https://elementor.com/help/installing-elementor-pro/)
- [Atomic Elements 開發者文件](https://developers.elementor.com/docs/data-structure/atomic-elements)
- [Google 圖片 SEO](https://developers.google.com/search/docs/appearance/google-images)
- [W3C 裝飾圖片](https://www.w3.org/WAI/tutorials/images/decorative/)
- [Elementor 標題元件](https://elementor.com/help/heading-element/)
- [Elementor 4.0 發布說明](https://elementor.com/blog/editor-40-atomic-forms-pro-interactions/)
- [Elementor 頁面結構面板](https://elementor.com/help/navigator/)
- [Elementor 頂部工具列](https://elementor.com/help/elementor-top-bar/)
- [WordPress 靜態首頁設定](https://wordpress.org/documentation/article/create-a-static-front-page/)
- [PageSpeed Insights 說明](https://developers.google.com/speed/docs/insights/v5/about)
- [Google LCP 優化指南](https://web.dev/articles/optimize-lcp)
- [Elementor 效能功能](https://elementor.com/help/what-are-performance-experiments/)
- [Elementor 編輯器語言](https://elementor.com/help/set-editor-language/)
- [Elementor Safe Mode](https://elementor.com/help/what-is-safe-mode/)
- [Elementor 編輯器載入排查](https://elementor.com/help/cant-edit-with-elementor/)
- [Elementor 表單電子郵件](https://elementor.com/help/form-widget-email-settings/)
- [Hello Elementor 官方主題](https://elementor.com/hello-theme/)
