# Nameserver 是什麼？搞懂網域解析、DNS 管理與變更方式

[己見室原文](https://jikensitu.com/seo-knowledge/nameserver/) · 2026-12-06 UTC · [主題參考](../../references/dns.md)

網站突然打不開、企業信箱收不到信，或者主機商請你把 Nameserver 改成他們的，卻不確定該進哪個後台？這些狀況大多和網域的解析設定有關。實務上常見的狀況是 DNS 紀錄明明已儲存，網站仍指向舊主機，原因是改到了沒有實際負責這個網域的平台。弄清楚 Nameserver 的角色、它和 DNS 紀錄及網域註冊商的分工，便能先判斷該去哪裡處理，也能降低網站搬家時 SEO 流量和信箱一起中斷的風險。

## Nameserver 如何讓網域找到正確的服務位置

簡單來說，Nameserver（名稱伺服器）是一種 DNS 伺服器，負責回答這個網域的設定。有人在瀏覽器輸入 `example.com` 時，電腦要先查出它對應的 IP 位址，才能連到網站主機；本文的 `203.0.113.10` 與 `2001:db8::1` 是 RFC 文件保留的示例位址，並非可直接使用的主機位址。這份網域對應資料存放在 Nameserver 上，並依用途分成多筆 DNS 紀錄。

網域名稱、IP 位址和 Nameserver 的關係可以這樣理解：

| 角色 | 白話說明 | 範例 |
| --- | --- | --- |
| 網域名稱 | 人容易記住的網路名稱 | `example.com` |
| IP 位址 | 伺服器在網路上的實際位置 | `203.0.113.10`（IPv4）、`2001:db8::1`（IPv6；皆為文件示例） |
| Nameserver | 保存並回應網域對應位置的伺服器 | `ns1.example-dns.com` |

網站和信箱都要靠這套解析才能運作。網站依賴 A 或 AAAA 紀錄找到主機；信箱靠 MX 紀錄知道信件該送到哪個郵件伺服器；SPF、DKIM 等寄件驗證則寫在 TXT 紀錄裡。Nameserver 指錯或紀錄缺漏時，可能出現網站打不開、信件退回或被判為垃圾郵件。DNS 解析錯誤也會讓 Googlebot 無法正常抓取頁面；Google 將此類錯誤視為類似 `5xx` 的可用性問題，持續無法取得內容可能影響索引狀態與 Search Console 的錯誤回報。[Google 的 DNS 錯誤說明](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)可用來排查這類問題。

### 權威名稱伺服器與遞迴解析器的分工

DNS Server 一詞其實涵蓋好幾種角色，網站管理者最常碰到的是權威名稱伺服器和遞迴解析器：

| 項目 | 權威名稱伺服器（Authoritative Nameserver） | 遞迴解析器（Recursive Resolver） |
| --- | --- | --- |
| 主要責任 | 保存特定網域的正式 DNS 設定，回答最終答案 | 代替使用者裝置一路查詢，再把結果回傳 |
| 資料來源 | 管理者在 DNS 平台上建立的紀錄 | 向根伺服器、頂級網域伺服器、權威伺服器查來的結果 |
| 快取 | 提供其管理區域的權威資料 | 會依 TTL 暫存查詢結果，加快下次回應 |
| 常見提供者 | 註冊商內建 DNS、主機商、Cloudflare、Google Cloud DNS 等 | 電信業者 DNS、`8.8.8.8`、`1.1.1.1`、公司內網 DNS |
| 你能否修改網域設定 | 可以，這裡就是編輯紀錄的地方 | 不行，只能等待快取到期或清除本機快取 |

對網站管理來說，重點是要修改網域設定時，必須找權威名稱伺服器所在的 DNS 平台。遞迴解析器只負責查詢和暫存；公司網路設定裡的 `8.8.8.8`，只是裝置向誰發問，和網域正式設定存放位置無關。

改完紀錄後，自己的電腦仍連到舊網站，通常是遞迴解析器或本機還在使用快取，要等 TTL（紀錄存活時間）到期才會更新。可先用線上 DNS 查詢工具，從不同地區的解析器查一次，比較結果是否已經改變。

解析時，遞迴解析器會依委派鏈一路找資料：先從根區域得知頂級網域的權威伺服器，再從頂級網域得知 `example.com` 的權威 Nameserver，最後向該 Nameserver 查詢 A、MX 或 TXT 等紀錄。權威伺服器提供自己管理區域的正式答案，並不應對外提供遞迴查詢服務；這也是 [IANA 的權威名稱伺服器技術要求](https://www.iana.org/help/nameserver-requirements)所列的基本原則。了解這條查詢鏈，可幫助你區分「委派沒有換成功」與「新平台某筆紀錄填錯」兩種不同問題。

## Nameserver、DNS 紀錄與網域註冊商各自管什麼

一個網域的解析管理通常涉及三方，各自負責的範圍不同：

- **網域註冊商**：你向它購買、續約網域；後台最關鍵的設定之一是這個網域交給哪一組 Nameserver 管理，也就是委派。
- **DNS 平台（權威名稱伺服器所在處）**：被註冊商指定的那組 Nameserver 所屬平台，才是實際編輯 A、AAAA、CNAME、MX、TXT 等紀錄的地方。
- **服務提供者**：網站主機、Google Workspace 或 Microsoft 365 等信箱服務，會告訴你需要新增哪些紀錄與數值。

常見 DNS 紀錄的用途整理如下：

| 紀錄類型 | 用途 | 常見情境 |
| --- | --- | --- |
| A | 將主機名稱指向 IPv4 位址 | 主網域指向網站主機 |
| AAAA | 將主機名稱指向 IPv6 位址 | 主機支援 IPv6 時設定 |
| CNAME | 將子網域設為另一個名稱的別名 | `www` 指向主網域、指向 CDN 或 SaaS 服務 |
| MX | 指定收信的郵件伺服器 | 企業信箱收信 |
| TXT | 放置文字驗證資訊 | SPF、DKIM、DMARC、GSC 網域驗證 |
| NS | 指定負責該網域或子網域的名稱伺服器 | 委派整個網域或特定子網域 |

用兩個情境建立判讀順序：

1. **一般網站**：主機商給你一個 IP，要你把網域指過去。你要處理的是 A 紀錄，而 A 紀錄要在目前負責的 DNS 平台修改。網域在 A 註冊商購買、Nameserver 卻指向 Cloudflare 時，就要進 Cloudflare 修改。
2. **企業信箱**：導入 Google Workspace 時，需要新增 MX 紀錄和驗證用 TXT 紀錄。這些紀錄同樣寫在權威 DNS 平台；網站主機的 cPanel 不是目前的權威平台時，在那裡新增的 MX 紀錄不會對外生效。

每家服務商的介面名稱差異很大，有的叫 DNS 管理，有的叫 Zone Editor 或進階 DNS。先找出誰負責這個網域，再到那裡改紀錄，會比記住各家介面位置可靠。

### 先確認委派位置，再判斷該在哪個後台修改

如果你的網站遇到紀錄改了卻沒反應，建議從以下三步開始排查：

1. **查出目前實際使用的 Nameserver**：用 [ICANN Lookup](https://lookup.icann.org/) 查詢，或在命令列輸入 `nslookup -type=ns example.com`（macOS／Linux 可用 `dig NS example.com`），取得公開的 Nameserver 名稱，例如 `ada.ns.cloudflare.com`、`ns1.hinet.net` 或 `ns-xxx.awsdns-xx.com`。
2. **從名稱判斷它屬於哪一類服務**：Nameserver 的網域通常會透露提供者：

| Nameserver 名稱特徵 | 可能的管理平台 | 修改紀錄的位置 |
|—|—|—|
| 含註冊商品牌名稱 | 註冊商內建 DNS | 註冊商後台的 DNS 管理頁 |
| 含主機商品牌或主機名稱 | 虛擬主機／託管主機 | 主機控制台，例如 cPanel Zone Editor |
| `cloudflare.com` | Cloudflare | Cloudflare 儀表板的 DNS 頁面 |
| `awsdns`、`googledomains`、`azure-dns` 等 | 雲端 DNS 服務 | 對應雲端平台的 DNS 服務 |

1. **登入對應平台再修改紀錄**：確認帳號裡確實有這個網域的 DNS 區域（Zone），而且狀態是啟用中，再新增或修改紀錄；完成後用查詢工具確認公開結果是否更新。

跳過前兩步最容易踩的坑，是直接進 cPanel 或舊 DNS 後台修改。這些平台多半允許你新增紀錄，也會顯示儲存成功；只要註冊商的委派不在它們身上，資料就不會被遞迴解析器查到，對外解析完全不變。網站搬家時特別常見這種狀況：舊主機的 cPanel 裡還留著一份完整的 DNS 區域，看起來像能用，實際上網域早就委派到 Cloudflare，改再多次也不會生效。

查詢時也要分開看「父層委派」和「區域內的紀錄」。對一般網域而言，註冊商送往登錄局的 Nameserver 設定決定父層如何委派；DNS 平台裡的 A、MX、TXT 則由被委派的權威伺服器回答。若公開查到的 NS 仍是舊平台，先回註冊商確認委派是否已送出；若 NS 已指向新平台、A 或 MX 卻不正確，再到新平台核對該筆紀錄。這個順序能避免在錯誤的後台反覆修改。

## 變更 Nameserver 前後的檢查清單

更換 Nameserver 等於把整個網域的解析管理權移到另一個平台。新平台少一筆紀錄，對應服務就可能中斷，建議依以下順序處理：

**切換前**

1. **完整盤點現有紀錄**：在目前的權威 DNS 平台匯出或截圖所有紀錄，包括主網域、`www`、各子網域（如 `shop`、`blog`、`api`）的 A／AAAA／CNAME，郵件相關的 MX 與 SPF、DKIM、DMARC 等 TXT，以及 GSC、Meta、第三方工具的驗證 TXT。
2. **在新 DNS 平台建立對應設定**：逐筆比對，確認數值、優先順序（MX）與主機名稱都一致。部分平台會自動掃描既有紀錄，但仍可能漏掉不常見的子網域或 DKIM 選擇器，應人工核對。
3. **處理 DNSSEC**：網域已啟用 DNSSEC 時，先在註冊商端移除 DS 紀錄或停用 DNSSEC，待其於父層 TTL 到期後再變更 Nameserver；新平台生效並完成簽署後，再依新平台提供的 DS 資料重新啟用。Cloudflare 對既有網域的建議流程也要求先處理 DNSSEC，避免 DS 與新金鑰不匹配而造成解析失敗。
4. **提前調低 TTL（選擇性）**：舊平台允許時，可在切換前一兩天把重要紀錄的 TTL 調低，縮短快取殘留時間。

**切換中**

1. **到註冊商更新 Nameserver**：把新 DNS 平台指派的名稱伺服器填入註冊商後台。每個帳號看到的名稱可能不同，要照後台實際顯示內容填寫；欄位名稱與可填寫數量也會因註冊商而異。
2. **記下變更時間**：方便後續判斷異常是否和切換有關。

**切換後（生效期間）**

1. **驗證網站**：用查詢工具確認 NS 與 A 紀錄已更新，瀏覽主網域與 `www`，並檢查 SSL 憑證是否正常。
2. **驗證郵件**：從外部信箱寄信測試收發，確認沒有退信，也可檢查郵件標頭中的 SPF、DKIM 是否通過。
3. **檢查重要子網域**：購物車、會員系統、API、CDN 等子網域逐一測試。
4. **觀察 SEO 數據**：後續幾天留意 GSC 的檢索統計是否出現 DNS 解析錯誤，以及網域驗證是否仍有效。

生效時間取決於註冊商更新委派的速度和各地解析器的快取。Cloudflare 文件指出，變更 Nameserver 後需等待前一筆 NS 紀錄的 TTL 到期，通常為一小時或更短；DNSSEC 的 DS 紀錄常見需要 24 至 48 小時傳播。實際狀況仍以註冊商與新 DNS 平台顯示的狀態為準。切換完成前不要立刻刪除舊平台的紀錄，可降低中斷風險。

### 哪些情況不該直接更換 Nameserver

不少人把改 DNS 和換 Nameserver 混為一談。遇到以下需求時，通常只要在目前的權威 DNS 平台編輯紀錄，不需要動委派：

- **網站換到新 IP**：修改 A 或 AAAA 紀錄即可。
- **調整郵件驗證**：新增或修改 SPF、DKIM、DMARC 的 TXT 紀錄。
- **新增或修改子網域**：例如把 `blog.example.com` 用 CNAME 指向部落格平台。
- **更新單筆紀錄**：GSC 網域驗證、第三方工具驗證、更換 MX 等。

有些主機商會直接請你把 Nameserver 改成他們的，因為這樣較容易管理。網域上還掛著企業信箱、電商子網域或其他服務時，整組切換前必須把所有紀錄搬到主機商平台；漏掉任何一筆都可能造成服務中斷。只需要讓網站指向新主機時，改 A 紀錄的影響範圍通常較小。

較可能需要變更 Nameserver 的情境如下：

| 情境 | 為什麼需要變更委派 | 切換前特別要注意 |
| --- | --- | --- |
| 接手網站，原 DNS 帳號無法取得 | 拿不回舊平台權限，只能改由新平台管理 | 先用查詢工具盡量還原現有紀錄 |
| 搬遷主機，並決定由新主機商統一管理 DNS | 讓網站與 DNS 集中在同一平台 | 信箱與第三方服務紀錄要一併搬移 |
| 改用 Cloudflare 等第三方 DNS 或 CDN | 需要使用該平台的加速、防護或 DNS 功能 | DNSSEC 處理、代理模式對郵件紀錄的影響 |
| 註冊商內建 DNS 功能不足 | 需要 API 管理、更多紀錄類型或更穩定的解析 | 比對新舊平台支援的紀錄類型 |

想改某一筆紀錄的內容時，編輯紀錄即可；想改由誰管理整個網域的紀錄時，才更換 Nameserver。

## 常見問題

### Nameserver 和 DNS 伺服器是一樣的嗎？

在一般網站管理情境中，大家說的 Nameserver 通常指權威名稱伺服器，它是 DNS 伺服器的一種。DNS 服務涵蓋的角色更廣，包括保存網域正式設定的權威名稱伺服器、替裝置查詢網址的遞迴解析器，以及暫存查詢結果的快取功能。想知道誰管理這個網域的設定時，要看網域的 Nameserver；想知道誰替這台電腦或這個網路查詢網址時，要看裝置或路由器設定的 DNS 解析器，例如 `8.8.8.8` 或電信業者提供的 DNS。

### 如何知道我的網域目前使用哪一組 Nameserver？

常用的方法有三種：

1. **網域註冊商後台**：網域管理頁面通常會顯示目前設定的 Nameserver。
2. **RDAP 查詢**：到 [ICANN Lookup](https://lookup.icann.org/) 輸入網域，結果可列出名稱伺服器與註冊商。ICANN 的查詢工具以 RDAP 為主要資料來源；沒有可用 RDAP 資料時，才可能使用 WHOIS 作為備援查詢。
3. **NS Lookup 類工具**：在命令列執行 `nslookup -type=ns example.com` 或 `dig NS example.com`，也可使用線上 DNS 查詢工具從多個地區比對。

查到的結果最好和實際管理後台交叉比對。剛更換過 Nameserver 時，部分解析器可能還回傳舊資料；註冊商後台顯示的值也可能已送出但尚未完全生效。註冊商設定、公開查詢結果和 DNS 平台上的區域狀態三者一致，才能確定目前的委派位置。

若是使用 `dig`，可先執行 `dig NS example.com` 確認公開 NS，再執行 `dig @ns1.example-dns.com A www.example.com` 直接詢問特定權威伺服器。第二種查法適合比對新平台是否已經準備好資料，但範例中的 Nameserver 與網域必須替換為自己實際使用的值。不要把文件裡的示例 IP、主機名稱或 Nameserver 原樣填入正式設定。

### 網域名稱、網址和 Nameserver 有什麼差別？

三者分別在不同層次運作：

| 名詞 | 是什麼 | 範例 |
| --- | --- | --- |
| 網域名稱 | 可讀的網路名稱，代表一個網站或服務的身分 | `example.com` |
| 網址（URL） | 包含協定、主機名稱與路徑的完整存取位置 | `https://www.example.com/blog/seo-guide` |
| Nameserver | 提供網域解析資訊的服務 | `ns1.example-dns.com` |

以開啟一篇文章為例：讀者點擊 `https://www.example.com/blog/seo-guide`，瀏覽器先從網址中取出主機名稱 `www.example.com`，透過遞迴解析器查到負責 `example.com` 的 Nameserver，再從那裡取得 `www` 的 IP 位址，連上主機後依 HTTPS 協定建立加密連線，最後向伺服器請求 `/blog/seo-guide` 這個路徑的頁面。網域名稱決定找誰，Nameserver 回答位置，網址則完整描述要取得哪一頁與使用的方式。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 1034：Domain Names – Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034)：DNS 階層、權威伺服器與解析概念。
- [IANA：權威名稱伺服器技術要求](https://www.iana.org/help/nameserver-requirements)：權威伺服器不得提供遞迴服務，以及 DNSSEC 驗證的技術背景。
- [Google：排查爬蟲的 DNS 與網路錯誤](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)：DNS 解析失敗對 Google 抓取與索引的影響。
- [Cloudflare DNSSEC 文件](https://developers.cloudflare.com/dns/dnssec/)：切換 Nameserver 前移除 DS 紀錄、等待 TTL 與重新啟用 DNSSEC 的步驟。
- [ICANN Lookup FAQ](https://lookup.icann.org/en/faq)：以 RDAP 查詢網域註冊資料、名稱伺服器與註冊商的方式。
