# subdomain 是什麼？子網域用途、與子目錄的差異和設定重點

[己見室原文](https://jikensitu.com/seo-knowledge/subdomain/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

公司要新增網路商店、部落格或測試站時，常會在 shop.example.com 和 example.com/shop 之間猶豫。兩種網址都能用，實際選哪一種，要看網址結構怎麼分層，以及新內容由哪套系統、哪個團隊負責。理解 subdomain 在網址裡的位置後，比較容易判斷這次需不需要子網域。建立時要完成哪些 DNS 與 HTTPS 設定、上線後 SEO 和追蹤要檢查什麼，也能一次理清。

## subdomain 是什麼？用網址拆解子網域的位置

subdomain 是 DNS 命名階層中隸屬於另一個網域的名稱，中文常稱為子網域或子域名。依 DNS 規範的定義，一個網域如果包含在另一個網域之內，名稱以上層網域結尾，就是它的子網域。例如 A.B.C.D 同時是 B.C.D、C.D 和 D 的子網域 ([RFC 1034](https://www.rfc-editor.org/rfc/rfc1034))。

套到一般網站情境：example.com 是品牌註冊的網域，shop.example.com 裡的 shop 是加在左邊的標籤，整個名稱就是 example.com 的子網域。子網域可以一層層往下加，例如 tw.shop.example.com 同時是 shop.example.com 和 example.com 的子網域。所以「三級網域」不能當成子網域的同義詞，加上台灣常見的 .com.tw，層數算法會更混亂。

| 名稱 | 範例 | 指的是什麼 |
| --- | --- | --- |
| 網域 (可註冊網域) | example.com、example.com.tw | 向註冊商取得管理權的名稱，底下可再自行建立子網域 |
| 主機名稱 (hostname) | shop.example.com、www.example.com | 瀏覽器實際連線的名稱，可以是網域本身或子網域 |
| 完整網址 (URL) | https://shop.example.com/products/a | 協定 + 主機名稱 + 路徑，指向某一個頁面或資源 |
| 子目錄 | https://example.com/shop/ | 同一個主機名稱底下的路徑，不屬於 DNS 階層 |

遇到 .com.tw 時要分三層看。頂級網域是 .tw；com.tw 在 DNS 階層裡雖然位於 tw 之下，但一般使用者只能在它底下登記名稱，這種名稱稱為公眾後綴 (public suffix)，跟 .com、.co.uk 屬於同一類 ([Public Suffix List](https://publicsuffix.org/))。品牌真正取得管理權的可註冊網域是 example.com.tw，所以 shop.example.com.tw 對品牌來說是 example.com.tw 底下的子網域。瀏覽器的 Cookie 規則也參考公眾後綴，網站不能把 Cookie 設在 com.tw 這一層，避免所有 .com.tw 網站共用同一組 Cookie。

## 什麼情況適合 subdomain，什麼情況用子目錄

以下幾種情況常用到子網域：

- **獨立商店**：使用 Shopify 等 SaaS 開店平台，例如 shop.example.com
- **客服中心或說明中心**：由客服系統提供的 help.example.com、support.example.com
- **不同系統或團隊**：會員後台 app.example.com、徵才頁 careers.example.com，各自有負責團隊與發布流程
- **測試環境**：staging.example.com、dev.example.com，用來在正式上線前驗證改版
- **地區站**：例如 tw.example.com、jp.example.com，由各地區團隊分別維運

子目錄則是把新內容放在同一個主機名稱底下，例如 example.com/blog/、example.com/help/。兩者的差異可以從以下幾個面向比較：

| 比較面向 | 子網域 (shop.example.com) | 子目錄 (example.com/shop/) |
| --- | --- | --- |
| 網址形式 | 主機名稱改變，路徑另計 | 主機名稱不變，以路徑區分 |
| 技術部署 | 在 DNS 新增記錄後，可指向另一台主機或 SaaS 平台 | 由同一主機名稱回應，可以用同一套 CMS，也能用反向代理把特定路徑轉給其他伺服器 |
| 維運責任 | 容易劃分給不同團隊或廠商，各自管理憑證、robots.txt 與追蹤碼 | 通常和主站共用設定，修改時要協調主站的發布流程 |
| 內容關聯 | 適合功能、使用者或系統明顯不同的服務 | 適合和主站主題緊密相連、需要共用導覽的內容 |
| SEO 設定 | robots.txt 只對該子網域有效，需要獨立設定 | 沿用主站的 robots.txt 與網站設定 |

兩種做法都可以跨伺服器實作。子網域可以和主站放在同一台主機，子目錄也可以透過反向代理交給另一套系統處理，DNS 階層跟實體資料夾、主機隔離是兩件事。SEO 上，Google 的入門指南建議依業務或管理需求選擇子網域或子目錄，採用符合自身架構、長期能維持的形式 ([Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide))。放在子目錄的內容仍要靠自身品質與內部連結取得表現，不會自動繼承主站的全部訊號；子網域也能透過連結與品牌關聯被理解為同一網站的一部分，網址形式本身不決定排名。

### 先看是否真的需要獨立系統，再決定網址形式

第一個情境是品牌知識文章：主題和產品頁緊密相關，用同一套 CMS 就能發布，行銷團隊同時負責主站和文章。這時放在 example.com/blog/ 可以直接共用導覽、版型和追蹤設定，維運上比較單純。如果 CMS 不適合寫文章，或文章由外部團隊在另一個平台維護，子目錄就得靠反向代理整合，要先評估技術團隊能不能長期維護這種設定。

第二個情境是獨立客服平台：客服系統由 SaaS 廠商提供，通常只開放綁定自訂網域，帳號、權限和更新都由客服團隊管理。這時 help.example.com 比較符合系統分工，只是要事先約定由誰維護頁面品質、標題與索引設定，以及誰負責埋 GA4 和 Search Console 驗證。

判斷時可以沿著三個問題想：內容和主站的關聯有多緊密、部署與維運能否和主站共用、上線後誰負責品質與追蹤。三個答案都偏向共用時，子目錄通常比較省事；系統和團隊本來就分開時，子網域比較好管理。要注意的是，子網域不會自動隔離資安風險或 Cookie。主站把 Cookie 設在 example.com 時，所有子網域都會收到；如果子網域被他人接管，對方有機會讀取這類 Cookie 或冒用品牌內容 ([MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Subdomain_takeover))。安全隔離要靠 Cookie 範圍、權限與主機設定處理。

## 建立 subdomain 要同時完成 DNS、網站綁定與 HTTPS

子網域要能正常開啟，必須同時完成三件事：DNS 能解析這個名稱、主機或平台知道要回應這個名稱、HTTPS 憑證涵蓋這個名稱。操作時先準備平台站點，再依平台驗證流程設定 DNS，並完成以下檢查：

1. **確認管理權與用途**：找出網域的 DNS 目前由哪裡管理 (註冊商、Cloudflare 或主機商)，確定你有權限修改，並決定子網域名稱和要接的服務。完成確認：知道要登入哪個 DNS 控制台，也拿到平台提供的設定值，並先在平台建立好要綁定的站點。
2. **依平台要求新增 DNS 記錄**：平台給 IPv4 位址時設 A 記錄，給 IPv6 位址時設 AAAA 記錄 ([RFC 3596](https://www.rfc-editor.org/rfc/rfc3596))，給主機名稱 (例如 shops.myshopify.com) 時設 CNAME ([RFC 1035](https://www.rfc-editor.org/rfc/rfc1035))。CNAME 只能填主機名稱，不能填 https:// 或帶路徑的完整網址。DNS 只負責把名稱解析到位址，不做 HTTP 轉址；要把舊網址導到新網址，需要在主機或平台上設定 301 轉址。例如 Shopify 子網域使用 CNAME 指向 shops.myshopify.com ([Shopify 說明](https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains/connect-subdomain))。完成確認：記錄類型、名稱和值與平台要求一致。
3. **完成主機或 SaaS 平台的自訂網域綁定**：在主機的虛擬主機設定或 SaaS 後台加入 shop.example.com，讓伺服器收到這個名稱的請求時，知道要回應哪個網站。少了這一步，DNS 雖然通了，瀏覽器可能只看到預設頁面或錯誤訊息。完成確認：平台後台顯示網域已驗證或已連結。
4. **設定有效的 TLS 憑證與網站內容**：有些 SaaS 平台會在網域連結後自動簽發憑證，例如 [Shopify](https://help.shopify.com/en/manual/domains/managing-domains/secure-connections)；其他平台要確認其憑證功能，自架主機則要自行申請並安裝。完成確認：憑證涵蓋這個子網域，網站內容已經發布。
5. **檢查解析與瀏覽器結果**：用 `nslookup shop.example.com` 或 `dig shop.example.com` 確認解析到預期的位址或主機名稱，再用瀏覽器開啟 https:// 版本，確認沒有憑證警告、頁面正確，http:// 也會轉到 https://。DNS 變更要等快取過期才會全面生效，TTL 設得越長，舊結果保留越久。

### 憑證是否涵蓋新子網域，不能只看主站有沒有 HTTPS

主站有 HTTPS，不代表新子網域也有。憑證只對它列出的名稱有效，常見有三種涵蓋方式：

| 憑證類型 | 涵蓋範圍 | 適合情境 |
| --- | --- | --- |
| 單一名稱 | 只涵蓋一個名稱，例如 shop.example.com | 單一服務，或由 SaaS 平台自動簽發 |
| SAN (多名稱) | 在同一張憑證列出多個名稱，例如 example.com、www.example.com、shop.example.com | 少數幾個固定名稱放在同一台主機或 CDN |
| Wildcard (萬用字元) | \*.example.com 涵蓋 example.com 下一層的任一名稱 | 同一台主機或 CDN 上有多個同層子網域 |

Wildcard 的規則常被誤解：萬用字元只能放在最左邊的標籤，而且只對應一層。所以 \*.example.com 涵蓋 shop.example.com，但不涵蓋 example.com 本身，也不涵蓋 tw.shop.example.com 這種多層名稱 ([RFC 9525](https://www.rfc-editor.org/rfc/rfc9525))。Wildcard 憑證需要部署到實際終止 TLS 的主機或 CDN 才會生效；同一張憑證可依服務支援與授權部署到多台伺服器 ([DigiCert 說明](https://knowledge.digicert.com/general-information/microsoft-exchange-2007-digicert-wildcard-plus-certificate))。指向 SaaS 平台的子網域，通常使用平台自動簽發或由你上傳的憑證，要確認該平台支援哪一種方式。所以每個子網域可依平台支援選用自動簽發、單一名稱或共用憑證，並點開瀏覽器網址列的憑證資訊，確認主體別名 (SAN) 裡列有這個名稱，或有能涵蓋它的萬用字元名稱。

## 子網域上線後，SEO與維運還要檢查什麼

Google 可以處理子網域和子目錄，成效仍取決於內容品質與技術實作。實務上常見的狀況是：子網域開好了，主站卻沒有連過去，Google 和使用者都很難發現它。上線後可以依序檢查：

| 檢查項目 | 要確認什麼 | 影響 |
| --- | --- | --- |
| 導覽與內部連結 | 主站選單、頁尾或相關頁面有連到子網域，子網域也有連回主站 | 使用者動線、Google 能否發現與理解頁面關係 |
| 索引存取 | 子網域若有 robots.txt，規則沒有擋住正式頁面；未提供時確認回應 404，正式頁面沒有誤設 noindex | robots.txt 只對它所在的主機名稱有效 ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt))，主站的設定不會套用到子網域 |
| Sitemap | 子網域頁面列在 Sitemap 裡，並提交到能涵蓋它的 Search Console 資源 | 協助 Google 發現新頁面 ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)) |
| HTTPS 與轉址 | http:// 轉到 https://，沒有混合內容或憑證警告 | 使用者信任、標準網址的一致性 |
| Search Console | 確認現有資源是否涵蓋子網域 | 能否看到曝光、點擊與索引報表 |
| GA4 | 子網域頁面有安裝追蹤碼，報表能看到正確的 hostname | 流量與轉換是否完整 |

Search Console 有兩種資源類型。網域資源 (例如 example.com) 涵蓋所有子網域與協定，包括 m.example.com、www.example.com，甚至 a.b.c.example.com，但需要用 DNS 記錄驗證。網址前置字元資源只涵蓋以該前置字元開頭的網址，https://example.com/ 不包含 https://shop.example.com/ ([Search Console 說明](https://support.google.com/webmasters/answer/34592))。已經有網域資源的網站不必再為子網域另建資源，只用網址前置字元資源的網站才需要補建；想單獨看某個子網域的報表時，也可以另外建立。

GA4 方面，同一個可註冊網域下的子網域，如果使用同一個評估 ID，而且 Cookie 網域設定一致，通常可透過共用 Cookie 識別同一使用者，不必額外設定跨網域評估 ([Google tag 說明](https://developers.google.com/tag-platform/security/guides/customize-cookies))。各子網域的 Cookie 網域設定不一致時，使用者在子網域之間移動可能被記成自我參照流量。Google 建議統一 Cookie 網域設定，或把子網域加入不想要的參照連結清單 ([Analytics 說明](https://support.google.com/analytics/answer/10071811))。上線後可以在探索報表加入「主機名稱」維度，確認 shop.example.com 的流量和轉換確實有進來。

### 測試站和停用的子網域，需要不同的收尾方式

測試站要處理的是存取權限與索引風險。staging.example.com 應該用密碼、IP 白名單或登入機制擋住外部存取，robots.txt 不能當作保護方式，Google 明確說明 robots.txt 不是把網頁排除在 Google 之外的機制 ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/robots/intro))。如果測試站沒有存取限制，又用 robots.txt 封鎖檢索，Google 讀不到頁面上的 noindex，網址仍可能出現在搜尋結果 ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/block-indexing))。測試內容複製到正式站時，也要把 noindex 和測試用的設定一起移除。

服務停用時，要清除不再使用的 DNS 記錄和第三方平台綁定。DNS 記錄還在，不代表網站還有人維護。如果 CNAME 仍指向已解約的 SaaS 平台，其他人有機會在該平台認領這個名稱，用你的子網域放上他們的內容。MDN 建議停用時先刪除 DNS 記錄，再註銷平台上的網站；建立時則反過來，先在平台設定好網站，最後才新增 DNS 記錄 ([MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Subdomain_takeover))。最好維護一份自家子網域清單，記下每個名稱指向哪個服務、由誰負責、合約何時到期，每次有服務上下線就更新。

## 常見問題

### 建立 subdomain 需要另外註冊網域嗎

通常不需要。只要你擁有 example.com 的 DNS 管理權，就能自行新增 shop.example.com 這類記錄，不必再向註冊商註冊。不過子網域背後的網站仍可能產生費用，例如主機空間、SaaS 平台綁定自訂網域的方案、憑證，以及維運人力。有些平台只在特定方案開放自訂網域，部分代管 DNS 服務也可能限制可新增的記錄數量，所以要先看平台方案條件。

### www 也算 subdomain 嗎

算。在 www.example.com 裡，www 是加在 example.com 左邊的子網域標籤。www.example.com 和 example.com 會不會顯示同一個網站，取決於兩個名稱的 DNS 記錄、主機綁定和轉址設定，兩者不會天生共用內容或設定。常見做法是選一個當正式網址，另一個用 301 轉址導過去，並確認兩者都有有效憑證，避免同一份內容出現在兩個網址。

### 一個主網域可以建立幾個子網域網站

沒有適用所有服務商的固定數字。DNS 規範限制每個標籤最多 63 個位元組、完整名稱的 DNS 編碼(含標籤長度與根標籤)最多 255 個位元組 ([RFC 1034](https://www.rfc-editor.org/rfc/rfc1034))，實際能建幾個子網域網站，更常受 DNS 代管服務的記錄上限、主機方案能綁定的網站數、憑證涵蓋範圍和伺服器資源影響。另外，一個 DNS 名稱也不一定對應一個獨立網站，多個子網域可以指向同一個網站，也可以只用於郵件驗證或 API 這類用途。規劃前先列出每個子網域的用途與負責人，比較能判斷現有方案夠不夠用。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)
- [Public Suffix List](https://publicsuffix.org/)
- [Google SEO 入門指南](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [MDN：子網域接管](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Subdomain_takeover)
- [RFC 3596](https://www.rfc-editor.org/rfc/rfc3596)
- [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035)
- [Shopify：連接第三方子網域](https://help.shopify.com/en/manual/domains/add-a-domain/connecting-domains/connect-subdomain)
- [Shopify：安全連線](https://help.shopify.com/en/manual/domains/managing-domains/secure-connections)
- [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525)
- [DigiCert：萬用憑證](https://knowledge.digicert.com/general-information/microsoft-exchange-2007-digicert-wildcard-plus-certificate)
- [Google：robots.txt 規範](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)
- [Google：建立 Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Search Console 資源設定](https://support.google.com/webmasters/answer/34592)
- [Google tag：Cookie 設定](https://developers.google.com/tag-platform/security/guides/customize-cookies)
- [GA4：跨網域評估](https://support.google.com/analytics/answer/10071811)
- [Google：robots.txt 簡介](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google：noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
