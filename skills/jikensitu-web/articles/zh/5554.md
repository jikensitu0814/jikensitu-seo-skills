# DNS CNAME 是什麼？用途、設定方式與常見限制

[己見室原文](https://jikensitu.com/seo-knowledge/dns-cname/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

幫網站綁定 CDN、串接電商平台或新增部落格子網域時，服務商常會給你一段目標網域，要求新增一筆 CNAME 記錄。實務上常見的狀況是：記錄填了卻遲遲沒生效，或是設定 CNAME 後，原本的網域驗證或公司信箱突然出問題。只要弄懂 CNAME 怎麼運作、什麼時候該用、有哪些不能違反的規則，大部分狀況都可以在設定前就避開。

## DNS CNAME 如何把別名導向真正的網域

CNAME（Canonical Name，標準名稱記錄）的作用是把一個網域名稱設成另一個網域名稱的別名。它指向的是另一個網域名稱，不能填 IP 位址。

舉個例子，假設你的網站用 Shopify 或 Webflow 架設，平台要你把 `shop.example.com` 指向 `stores.platform.com`。設定後，DNS 解析會這樣進行：

1. 使用者在瀏覽器輸入 `shop.example.com`。
2. DNS 解析器查詢這個名稱，拿到一筆 CNAME，接著查詢 `stores.platform.com`。
3. 解析器接著查詢 `stores.platform.com`，找到它的 A 記錄（IPv4 位址）或 AAAA 記錄（IPv6 位址）。
4. 瀏覽器拿到最終 IP，連到平台的伺服器，平台再依照 Host 標頭判斷要回傳哪個店家的網站。

簡單來說，CNAME 本身不存 IP，它負責把查詢交給另一個名稱，最後由目標網域的 A 或 AAAA 記錄提供實際位址。這樣做的好處是，平台哪天更換伺服器 IP，只要更新自己網域的 A 記錄，所有用 CNAME 指過去的客戶網域都會自動跟著生效，你不必手動修改。依照 DNS 規範，解析器遇到 CNAME 時，會用它指定的標準名稱重新查詢，直到取得要找的記錄類型為止（[RFC 1034 §3.6.2](https://datatracker.ietf.org/doc/html/rfc1034#section-3.6.2)）。

### CNAME 與 A Record 有什麼不同

需要選擇記錄類型時，可以先看服務商給你的是什麼：拿到一組 IP，就設 A Record；拿到一個網域名稱，就設 CNAME。兩者的差異整理如下：

| 比較項目 | CNAME | A Record |
| --- | --- | --- |
| 指向內容 | 另一個網域名稱 | IPv4 位址（例如 `203.0.113.10`） |
| 解析步驟 | 需再查一次目標網域的 A/AAAA | 直接回傳 IP |
| IP 變動時 | 由目標網域端更新，你不用改 | 需要自行修改記錄 |
| 能否用在根網域 | 依 DNS 規範不建議，部分 DNS 商以攤平功能變通 | 可以 |
| 能否與其他記錄同名共存 | 不行 | 可以與 TXT、MX 等並存 |
| 適合情境 | SaaS 平台、CDN、第三方託管服務 | 自有主機、VPS、固定 IP 伺服器 |

直接設定 IP 的時機，通常是網站放在自己控制的主機或 VPS 上，IP 穩定、由你自己管理，或是要設定的正好是根網域（`example.com`）。可以用別名的時機，則是目標服務由第三方維運、IP 可能隨負載或機房調整而變動，例如 CDN 節點、雲端負載平衡器或網站平台。

以 GitHub Pages 為例，官方就分成兩種設定：`www` 子網域用 CNAME 指向 `<user>.github.io`，根網域則用 A 記錄填入 GitHub 提供的四組 IP（[GitHub Docs](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)）。同一個服務，會依根網域或子網域分別給出不同記錄類型。

## DNS CNAME 適合用在哪些網站情境

CNAME 最適合用在服務由別人維運、你只需要把名稱接過去的情境。常見用法與設定前要確認的重點如下：

| 情境 | 設定範例 | 要確認的目標網域 | 服務端要求 |
| --- | --- | --- | --- |
| 子網域指向主站 | `www.example.com` → `example.com` | 主站網域已有正確 A/AAAA | 網站伺服器需接受 `www` 的 Host，並設定 301 統一網址 |
| 第三方平台串接 | `shop.example.com` → 平台指定網域 | 平台後台顯示的目標值 | 多數平台要在後台先新增自訂網域，才會核發 SSL 憑證 |
| CDN 網域 | `static.example.com` → CDN 分配的網域 | CDN 為你的資源產生的專屬主機名稱 | CDN 端要設定回源位址與憑證 |
| 多個服務共用設定 | `blog`、`help`、`docs` 皆指向同一負載平衡器網域 | 負載平衡器或閘道的主機名稱 | 服務端依 Host 分流到不同應用 |
| 郵件行銷或追蹤網域 | `click.example.com` → 寄信平台網域 | 寄信平台提供的品牌連結網域 | 通常搭配 TXT 驗證與 DKIM 設定 |

從 SEO 角度看，這些情境各有要留意的地方。子網域指向主站時，如果 `www` 與非 `www` 版本都能開啟卻沒做 301 轉址，Google Search Console（GSC）可能會出現重複網頁或「替代網頁（有適當的標準網頁標記）」這類狀態，曝光與連結訊號被拆到兩個版本。CDN 網域若只套在圖片或靜態資源上，則要確認 CDN 回應的快取標頭與圖片網址能被 Googlebot 正常抓取，否則會影響圖片搜尋與 Core Web Vitals 的 LCP 表現。

多個服務共用同一個目標網域時，CNAME 的價值最明顯。後端基礎設施搬遷時，只要更新一個目標網域的 A 記錄，所有子網域都會一起切換，網站搬家期間能減少漏改記錄造成的斷線。

### 設定前先判斷要連的是網站、CDN 還是第三方平台

建立記錄之前，建議可以從以下三個問題開始判斷：

**1. 服務商提供的是 IP 還是目標網域？**

- 拿到的是 `192.0.2.1` 這類數字，就建立 A 記錄；如果是 `2001:db8::1` 這類 IPv6 格式，則建立 AAAA 記錄。
- 拿到的是 `xxx.cdn-provider.net` 這類主機名稱，才建立 CNAME。
- 同時提供兩者時，通常代表根網域用 IP、子網域用 CNAME，照服務商的分類填寫即可。

**2. 要設定的是根網域還是子網域？**

- 子網域（`www`、`shop`、`blog`）可以直接使用 CNAME。
- 根網域（`example.com`）通常已經有 SOA、NS 記錄，多半也有 MX 與 TXT，依規範不能再放 CNAME。如果服務只給目標網域，可以使用 DNS 商的 CNAME 攤平（CNAME Flattening）、ALIAS 或 ANAME 類功能。以 Cloudflare 為例，攤平功能會在根網域先替你解析 CNAME 目標，再以 IP 回應查詢（[Cloudflare Docs](https://developers.cloudflare.com/dns/cname-flattening/)）。

**3. 是否還有驗證記錄需求？**

- 很多平台除了 CNAME，還會要求一筆 TXT 記錄證明你擁有網域，或另一筆特定名稱的 CNAME（例如 `_acme-challenge` 或一串亂碼開頭的主機名稱）作為 SSL 憑證驗證。
- 驗證記錄通常使用不同的主機名稱，不會和主要 CNAME 衝突；如果服務商要求在同一個名稱上同時放 CNAME 與 TXT，就要回頭確認是否填錯欄位。

三個問題都確認清楚後，再決定建立 CNAME、A 記錄或攤平設定，可以避免設到一半才發現記錄互相衝突。

## DNS CNAME 怎麼設定並確認是否生效

不論使用 Cloudflare、GoDaddy、Gandi 或主機商內建的 DNS 控制台，新增 CNAME 的流程大致相同：

1. **登入 DNS 管理頁面**：找到網域的 DNS 設定、DNS Records 或區域檔（Zone）管理區。要確認正在編輯的是實際生效的 DNS 服務，如果網域的 NS 已經指到 Cloudflare，在註冊商後台修改的記錄就不會生效。
2. **檢查同名記錄**：搜尋你要設定的主機名稱，確認沒有已存在的 A、AAAA、TXT 或另一筆 CNAME。有衝突時先評估那筆記錄的用途，再決定刪除或改名。
3. **選擇記錄類型**：在 Type 下拉選單選擇 `CNAME`。
4. **填入 Host 或 Name**：多數控制台只需填子網域部分，例如要設定 `shop.example.com` 就填 `shop`。有些平台要求填完整網域，填錯可能變成 `shop.example.com.example.com`。
5. **填入 Target、Value 或 Points to**：貼上服務商提供的目標網域，例如 `stores.platform.com`。這裡不能填 IP，也不要加上 `https://` 或路徑。
6. **設定 TTL**：TTL（Time To Live）是解析結果被快取的秒數。剛上線或準備切換時可設短一點（例如 300 秒），方便修正；確認穩定後可調回 3600 秒或使用預設值。
7. **儲存並檢查結果**：儲存後用查詢工具確認回傳內容，再到服務商後台按下驗證或檢查網域狀態。

各平台的欄位名稱不太一樣，Host 可能叫 Name、Hostname 或主機記錄，Target 可能叫 Value、Content、Points to 或記錄值，但意思相同，照服務商設定頁提供的值逐欄對應填寫即可。如果使用 Cloudflare，還要注意橘色雲朵的代理（Proxy）開關：部分第三方平台需要直接看到 CNAME 目標才能完成驗證或核發憑證，這時要先設為 DNS only。

### 設定後用哪些方式查詢 CNAME 記錄

確認 CNAME 是否生效，最直接的方法是用 DNS 查詢指令，看回傳的目標是否和服務商指定的值一致：

| 工具 | 指令或用法 | 適用環境 |
| --- | --- | --- |
| dig | `dig shop.example.com CNAME +short` | macOS、Linux |
| nslookup | `nslookup -type=CNAME shop.example.com` | Windows、macOS、Linux |
| PowerShell | `Resolve-DnsName shop.example.com -Type CNAME` | Windows |
| 線上工具 | Google Admin Toolbox Dig、DNSChecker 等 | 任何瀏覽器 |

如果想排除本機或 ISP 快取的影響，可以指定公共 DNS 查詢，例如 `dig @8.8.8.8 shop.example.com CNAME`，或直接查詢網域的權威 DNS 伺服器。Google 提供的 [Admin Toolbox Dig](https://toolbox.googleapps.com/apps/dig/) 可以在網頁上選擇記錄類型查詢，不熟指令的人也能使用。

查詢結果和網站實際表現不一致時，可以依下列狀況區分問題出在哪一層：

| 觀察到的現象 | 可能原因 | 這時可以先檢查 |
| --- | --- | --- |
| 權威 DNS 查得到，公共 DNS 查不到或還是舊值 | 舊記錄的 TTL 尚未到期 | 舊記錄原本的 TTL 設定，等待快取過期 |
| 指令查詢正確，瀏覽器仍開到舊網站 | 瀏覽器或作業系統 DNS 快取 | 用無痕視窗、換網路，或在 Windows 執行 `ipconfig /flushdns` |
| DNS 正確，網頁顯示平台的 404 或「找不到網域」 | 服務端尚未綁定自訂網域 | 平台後台是否已新增並驗證該網域 |
| DNS 正確，瀏覽器出現憑證錯誤 | SSL 憑證尚未核發，或 CDN 代理擋住驗證 | 平台憑證狀態、Cloudflare 代理是否需暫時關閉 |
| 查詢結果完全沒有 CNAME | 記錄設在錯誤的 DNS 服務，或 Host 欄位填錯 | 網域目前的 NS 記錄、Host 是否重複加上網域 |

實務上最容易誤判的是第三種：DNS 其實早就生效了，問題出在服務端還沒完成綁定。所以指令查詢回傳正確目標後，下一步就該確認平台後台的網域狀態，不需要反覆修改 DNS。

## DNS CNAME 的限制與錯誤排查重點

CNAME 用起來方便，但 DNS 規範對它有幾條明確限制，違反時輕則設定失敗，重則讓網站、網域驗證或公司郵件互相衝突。

**CNAME 不可直接指向 IP**

CNAME 的值必須是網域名稱。把 `203.0.113.10` 填進 CNAME，多數控制台會直接拒絕儲存；即使寫進去了，解析器也會把它當成一個不存在的名稱。要指向 IP，就改用 A 或 AAAA 記錄。

**同一名稱不能與其他記錄共存**

依照 [RFC 2181 §10.1](https://datatracker.ietf.org/doc/html/rfc2181#section-10.1)，同一個名稱上只要有 CNAME，就不能再有 A、AAAA、TXT、MX 等一般記錄（DNSSEC 相關記錄除外）。原因在於 CNAME 的意思是這個名稱的所有資料都去別處找，同名的其他記錄會和它互相矛盾。常見的衝突例子有：

- 在 `www` 已經有 A 記錄時，又新增一筆 `www` 的 CNAME，控制台會報錯。
- 想在 `shop` 放 CNAME 指向平台，又在 `shop` 放 TXT 做 Google Search Console 驗證，兩者無法並存。這時可以改用 GSC 的網域資源驗證，把 TXT 放在根網域，或改用 HTML 檔案、HTML 標記驗證。
- 在根網域放 CNAME，會和根網域必定存在的 SOA、NS 記錄衝突，還可能連帶讓 MX 記錄失效，導致公司信箱收不到信。

**MX、NS 不應指向 CNAME**

[RFC 2181 §10.3](https://datatracker.ietf.org/doc/html/rfc2181#section-10.3) 明確規定，NS 記錄的值與 MX 記錄中的郵件主機名稱不能是別名。原因是 DNS 回應在附加區段帶回位址資料時不會處理 CNAME，郵件伺服器必須多查一次，部分系統甚至會直接失敗。所以 MX 記錄要指向一個本身有 A/AAAA 記錄的主機名稱，例如 Google Workspace 或 Microsoft 365 提供的郵件主機。

如果網站、驗證或郵件設定突然異常，可以依這個順序排查：先查衝突的名稱上有哪些記錄類型，再確認 MX、NS 的目標是否為別名，最後檢查根網域是否被誤設 CNAME。

### 為什麼應避免 CNAME 鏈結與錯誤目標

CNAME 鏈結是指 CNAME 指向的目標本身又是另一筆 CNAME，例如 `a.example.com` → `b.example.com` → `c.cdn.net` → 最終 A 記錄。技術上解析器會一路追下去，但每多一層就多一次查詢，當中任何一層的 DNS 服務變慢或故障，整條解析都會受影響；鏈結跨越多家服務商時，排查起來也更困難。RFC 1034 同時要求解析器把 CNAME 迴圈視為錯誤（[RFC 1034 §3.6.2](https://datatracker.ietf.org/doc/html/rfc1034#section-3.6.2)），也就是 A 指 B、B 又指回 A 的設定，最後只會得到解析失敗。

錯誤目標造成的問題更常見，典型情況包括：

- **拼寫錯誤**：目標網域少打一個字母或多了空格，解析會回傳 NXDOMAIN（網域不存在），網站直接打不開。
- **尾端點號處理不一致**：部分控制台在區域檔格式下，沒加尾端的 `.` 會自動接上你的網域，變成 `stores.platform.com.example.com`。
- **懸空 CNAME（Dangling CNAME）**：服務已經停用，DNS 上的 CNAME 卻沒刪除。除了網站打不開，有心人可能在同一平台註冊那個目標名稱，進而接管你的子網域（[Microsoft Learn](https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover)）。從 SEO 角度看，被接管的子網域若出現垃圾內容，也可能拖累品牌網域的信任度。

遇到解析異常時，建議優先核對三件事：

1. **最終目標網域**：用 `dig shop.example.com +trace` 或不帶 `+short` 的 `dig` 查詢，看完整解析路徑是否停在有 A/AAAA 的主機名稱，並把目標值和服務商設定頁逐字比對。
2. **既有同名記錄**：確認同一名稱上沒有殘留的 A、TXT 或重複的 CNAME。
3. **服務商設定說明**：部分平台規定只接受一層 CNAME，或必須直接指向指定網域，不能透過你自己的中介網域轉接。

定期盤點 DNS 記錄、刪除已停用服務的 CNAME，網站搬家或更換平台後也同步清理舊記錄，可以同時降低解析失敗與子網域被接管的風險。

## 常見問題

### CNAME 怎麼設定

1. 登入網域目前實際生效的 DNS 管理頁面。
2. 搜尋要設定的主機名稱，確認沒有同名的 A、AAAA、TXT 或其他 CNAME 記錄。
3. 新增記錄，類型選擇 CNAME。
4. Host 或 Name 填入子網域（例如 `www`、`shop`），Target 或 Value 填入服務商提供的目標網域。
5. 設定 TTL（剛上線可先用 300 秒），儲存。
6. 用 `dig` 或 `nslookup` 確認回傳的目標正確，再到服務商後台完成網域驗證。

同名記錄衝突是最常見的設定失敗原因，建立前先檢查可以省下很多排查時間。

### 如何查詢 CNAME 記錄

macOS 或 Linux 可以使用 `dig www.example.com CNAME +short`，Windows 可以使用 `nslookup -type=CNAME www.example.com` 或 PowerShell 的 `Resolve-DnsName www.example.com -Type CNAME`；不想開指令視窗的話，Google Admin Toolbox Dig 這類線上工具也能查詢。查到結果後，要把回傳的目標網域和服務商指定的 Target 值逐字比對，拼字、子網域層級都要一致。回傳值正確但網站仍無法開啟時，問題通常出在快取或服務端綁定，DNS 本身已經沒問題。

### DNS A Record 是什麼

A Record（Address Record）是把網域名稱直接對應到一組 IPv4 位址的 DNS 記錄，例如讓 `example.com` 解析到 `203.0.113.10`。它和 CNAME 的選用差異在於指向的對象：服務商給你固定 IP、網站放在自己管理的主機，或要設定的是根網域時，使用 A Record；服務商給你的是目標網域、IP 由對方維護時，子網域使用 CNAME。IPv6 位址則對應 AAAA 記錄。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 1034 §3.6.2](https://datatracker.ietf.org/doc/html/rfc1034#section-3.6.2)：驗證 CNAME 目標重新查詢與迴圈錯誤處理。
- [RFC 2181 §10.1](https://datatracker.ietf.org/doc/html/rfc2181#section-10.1)：驗證 CNAME 與同名其他資源記錄的共存限制。
- [RFC 2181 §10.3](https://datatracker.ietf.org/doc/html/rfc2181#section-10.3)：驗證 MX、NS 目標不能是 CNAME 的規則。
- [Cloudflare CNAME flattening 文件](https://developers.cloudflare.com/dns/cname-flattening/)：驗證根網域 CNAME 攤平的運作方式。
- [GitHub Pages 自訂網域文件](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)：驗證 GitHub Pages 根網域與子網域的設定方式。
- [Microsoft Learn：子網域接管](https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover)：驗證懸空 DNS 記錄的接管風險。
