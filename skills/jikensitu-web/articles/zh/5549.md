# DNS A Record 是什麼？了解用途、設定欄位與檢查方式

[己見室原文](https://jikensitu.com/seo-knowledge/dns-a-record/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站搬家、換主機、架新的子網域，或把網域從註冊商轉到 Cloudflare，幾乎都得動到 DNS A Record。這筆紀錄設對了沒人會發現，設錯的話網站可能打不開、跑回舊站，甚至只有部分使用者連不上，排查起來很花時間。以下從 A 記錄的作用講起，接著說明後台四個欄位怎麼填、跟 AAAA 和 CNAME 的差別，再整理修改前該評估的風險，以及怎麼確認設定已經生效。

## DNS A Record 如何讓網域連上網站

簡單來說，DNS A Record（Address Record，A 記錄）負責把網域或子網域名稱對應到一組 IPv4 位址。人記得住 `example.com`，電腦連線卻要靠 `192.0.2.10` 這種數字位址。瀏覽器輸入網址後會向 DNS 查詢，查到 A 記錄裡的 IPv4 位址，才知道要連到哪一台主機拿網頁內容。

整個解析流程大致如下：

1. 使用者在瀏覽器輸入 `example.com`。
2. 裝置先看本機有沒有暫存的解析結果，沒有的話就交給遞迴解析器（通常由電信業者提供，或是 Google Public DNS、Cloudflare 1.1.1.1 這類公共 DNS）。
3. 解析器一路往上查到負責這個網域的權威 DNS 伺服器，也就是實際存放 DNS 紀錄的地方。
4. 權威 DNS 回傳 A 記錄裡的 IPv4 位址。
5. 瀏覽器用這組 IP 連到網站主機，送出 HTTP 請求。

A 記錄的格式與 IPv4 位址長度（32 位元）定義在 DNS 的基礎規範 RFC 1035，這套規則沿用至今。（資料來源：[RFC 1035 – Domain Names: Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035)）

A 記錄常用在兩種情境：

| 使用位置 | 常見寫法 | 實務用途 |
| --- | --- | --- |
| 根網域（apex） | `example.com` | 官網主站，通常直接指向網站主機或 CDN 提供的 IP |
| www 子網域 | `www.example.com` | 很多網站會讓 www 和根網域指向同一台主機，再用 301 轉址統一成一個版本 |
| 功能型子網域 | `blog.example.com`、`shop.example.com` | 部落格、電商、活動頁放在不同主機時，各自設定 A 記錄 |
| 內部或測試用途 | `staging.example.com` | 測試站、後台系統，常搭配 IP 限制或密碼保護 |

從 SEO 的角度看，A 記錄屬於地基。它一出錯，Googlebot 就抓不到頁面，Google Search Console 的網頁索引和檢索統計資料報表會開始出現伺服器錯誤或 DNS 錯誤。網站搬家後如果流量突然掉下來，DNS 解析是否正確是最先該檢查的項目之一。

## 設定 DNS A Record 前要看懂的四個欄位

不管是 Cloudflare、GoDaddy、Gandi 還是台灣的網域註冊商，新增 A 記錄時幾乎都會看到四個核心欄位。介面用詞可能不一樣，意思是相通的。

| 欄位 | 其他常見名稱 | 代表意義 | 填寫重點 |
| --- | --- | --- | --- |
| TYPE | 類型、Record Type | 紀錄種類 | 選 `A` |
| NAME | 主機名稱、Host、名稱 | 要設定的網域或子網域 | 根網域常填 `@`，子網域填前綴如 `www` |
| VALUE | 值、Points to、IPv4 位址、Content | 對應的 IPv4 位址 | 填主機商提供的 IP，格式如 `192.0.2.10` |
| TTL | 存留時間 | 解析結果可被快取多久（秒） | 一般可用預設值，準備搬遷前可先調低 |

以網域 `example.com`、主機 IP 為 `192.0.2.10` 為例（這組 IP 屬於 RFC 5737 保留給文件範例的位址，不會對應真實主機），根網域和 www 子網域的設定大致是這樣：

| TYPE | NAME | VALUE | TTL |
| --- | --- | --- | --- |
| A | @ | 192.0.2.10 | 3600 |
| A | www | 192.0.2.10 | 3600 |

（資料來源：[RFC 5737 – IPv4 Address Blocks Reserved for Documentation](https://www.rfc-editor.org/rfc/rfc5737)）

每個欄位在實務上容易出錯的地方如下：

- **NAME 重複填網域**：有些後台會自動在後面補上主網域。這時 NAME 如果填 `www.example.com`，實際產生的可能是 `www.example.com.example.com`。填完後看一下後台顯示的完整名稱，就能避開這個問題。
- **VALUE 填錯格式**：A 記錄只接受 IPv4 位址，不能填網址，也不能加 `http://`。主機商給的如果是一串主機名稱（例如 `xxx.hosting-provider.net`），通常代表要用 CNAME。
- **TTL 單位搞混**：TTL 的單位是秒，`3600` 是一小時，`86400` 是一天。有些後台用下拉選單顯示「1 小時」「自動」，Cloudflare 的 Auto 預設是 300 秒。
- **IP 位址來源**：主機 IP、要不要同時設定 www、要不要開 CDN 代理，都依主機商目前提供的設定值為準。雲端主機重建、方案升級或換機房都可能換 IP，舊教學或舊信件裡的數字不一定還能用。

（資料來源：[Cloudflare Docs – DNS record types](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/)）

### A 記錄、AAAA 與 CNAME 該怎麼選

選哪一種紀錄，取決於主機商給你的是什麼：拿到一組 IPv4 位址就用 A 記錄，拿到 IPv6 位址就用 AAAA 記錄，拿到的是一個主機名稱就用 CNAME。

| 紀錄類型 | VALUE 內容 | 適合情境 | 範例 |
| --- | --- | --- | --- |
| A | IPv4 位址 | 自架主機、VPS、主機商提供固定 IPv4 | `@ → 192.0.2.10` |
| AAAA | IPv6 位址 | 主機支援 IPv6，想讓 IPv6 使用者直接連線 | `@ → 2001:db8::10` |
| CNAME | 另一個網域名稱 | SaaS 平台、電商建站服務、CDN，IP 可能隨時變動 | `shop → stores.platform.net` |

幾個判斷情境：

- **自己的 VPS 或雲端主機**：主機有固定 IPv4 就設 A 記錄；也有 IPv6 的話可以再加一筆 AAAA，兩者可以並存在同一個名稱下。
- **子網域要接 Shopify、Webflow、HubSpot 這類平台**：平台多半請你把子網域 CNAME 到它們的主機名稱，由平台自己管理背後的 IP，你不必跟著改。
- **根網域要接只給主機名稱的服務**：DNS 規範不允許在根網域放 CNAME，因為根網域一定有 NS、SOA 等紀錄。這時可以改用平台提供的 A 記錄 IP，或使用 DNS 服務商的 CNAME Flattening、ALIAS、ANAME 功能。

AAAA 記錄的規格定義在 RFC 3596，存放的是 128 位元的 IPv6 位址。（資料來源：[RFC 3596 – DNS Extensions to Support IP Version 6](https://www.rfc-editor.org/rfc/rfc3596)）

CNAME 最容易出問題的是衝突。RFC 1034 規定，一個名稱只要有 CNAME，就不應該再有其他紀錄。所以同一個 `www` 如果已經有 A 記錄，又想加 CNAME，多數 DNS 後台會直接擋下；少數寬鬆的系統就算讓你存檔，解析結果也可能不穩定。實務上常見的狀況是：接新平台時照著教學加 CNAME，結果被擋，原因就是舊的 A 記錄還沒刪。遇到這種情況，先確認舊的 A 記錄是否還有服務在使用，再決定要刪除還是改用別的子網域。至於根網域能不能用平面化 CNAME、代理模式下有哪些限制，各家 DNS 服務商規則不同，要以你所用服務商的技術文件為準。（資料來源：[RFC 1034 – Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034)、[Cloudflare Docs – CNAME flattening](https://developers.cloudflare.com/dns/cname-flattening/)）

## 修改 DNS A Record 時先判斷哪些風險

改 A 記錄本身只要幾秒，風險在於改錯地方、改錯 IP，或主機還沒準備好就先切過去。建議照以下順序判斷，每一步都確認完再往下走：

1. **確認 DNS 由哪組 NS 管理**：網域在 A 公司註冊，DNS 卻可能交給 Cloudflare 或主機商代管。用 `nslookup -type=NS example.com` 或 WHOIS 查詢，看目前生效的 Name Server 是哪一組。在非生效的後台改 A 記錄，改了也不會有任何效果，這是很常見的白工。
2. **比對新舊主機 IP**：把目前解析出的 IP 和新主機 IP 並排列出來，確認新 IP 來自主機商後台的最新資訊，並確認沒有抄錯任何一碼。
3. **確認新主機已綁定網域**：新主機要先加上 `example.com` 和 `www.example.com`，SSL 憑證、網站檔案和資料庫也要到位。可以先改本機 hosts 檔，讓自己的電腦指向新 IP 預覽網站，確認正常再切 DNS。
4. **保留原始紀錄**：把現有的 DNS 紀錄匯出或截圖，包含 A、AAAA、CNAME、MX、TXT。切換後出狀況時，這份資料就是回滾的依據。MX 和 TXT 跟郵件、網域驗證有關，搬家時很容易不小心被覆蓋。
5. **安排變更時間與驗證**：挑流量低的時段，提前 24 到 48 小時把 TTL 調低（例如改成 300 秒），讓變更能較快反映到各地的解析器。切換後依序驗證解析結果、網站內容、SSL 與表單功能。

改完之後，不同使用者可能在一段時間內看到不同結果。原因在於 DNS 有好幾層快取：瀏覽器、作業系統、路由器、電信業者或公共 DNS 的解析器，都可能在 TTL 期間繼續使用舊的解析結果。原本 TTL 設 86400 秒的話，最長可能要一天左右，所有人才會看到新 IP。這段期間同事看到新站、你看到舊站，屬於正常現象，別急著判定設定失敗而一改再改；反覆修改只會讓快取狀態更亂。

搬家期間，舊主機至少要保留到舊紀錄的 TTL 過期，最好再多留幾天，避免仍連到舊 IP 的使用者和 Googlebot 撲空。這時可以同時觀察 GSC 的檢索統計資料，看主機回應狀態有沒有異常起伏。（資料來源：[Google Search Central – 移轉網站的 URL 變更](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)）

### 多筆 A 記錄不一定代表設定錯誤

同一個名稱底下有兩筆以上的 A 記錄，在 DNS 規範裡完全合法。DNS 會回傳整組 IP，客戶端通常從中挑一個連線，很多解析器還會輪流調整回傳順序，形成最基本的 DNS 輪詢（Round Robin）。

多筆 A 記錄常見的合理用途：

- **流量分配**：兩到三台規格相同的網站主機分攤請求。
- **備援**：其中一台故障時，部分客戶端會改連另一組 IP。不過 DNS 本身不做健康檢查，主機掛掉時，那組 IP 還是會被回傳。
- **CDN 或負載平衡器**：服務商本來就提供多組 Anycast IP，要求你全部加上。
- **不同服務需求**：某些平台會要求根網域同時指向多組 IP，以確保可用性。

多筆紀錄也可能是舊設定留下來的。實務上常見的狀況是：網站搬到新主機，只新增了新 IP，卻沒刪掉舊 IP。結果大約一半的訪客被分到舊主機，看到過期的內容或錯誤頁面，GSC 也可能出現時好時壞的伺服器錯誤。

判斷時可以按這個方式對照：

| 檢查項目 | 偏向合理設定 | 偏向遺留問題 |
| --- | --- | --- |
| IP 歸屬 | 同一家主機商、CDN 或同一組負載平衡架構 | 一組是新主機，一組是已停用或準備退租的舊主機 |
| 服務商文件 | 文件明確要求設定多組 IP | 文件只提供一組 IP |
| 實際連線 | 分別連到每組 IP，看到的網站內容一致 | 其中一組 IP 回應錯誤、逾時或顯示舊版網站 |
| 變更紀錄 | 有明確的架構規劃或團隊紀錄 | 沒人說得出這筆紀錄的來源 |

只有在確認某組 IP 已經不屬於目前的主機架構後，才刪除它。沒辦法確認時，先用 `curl` 指定 IP 分別測試（例如 `curl -I --resolve example.com:443:192.0.2.10 https://example.com`），看每組 IP 的回應內容，比直接刪除安全得多。

### 如何確認 A 記錄已正確生效

驗證的重點很單純：查出目前解析到的 IPv4 位址，和預期的主機 IP 比對。以下幾種方式可以交叉使用。

**命令列查詢**

- Windows：`nslookup example.com`
- macOS 或 Linux：`dig example.com A +short`
- 直接問權威 DNS，略過中間的快取：`dig @ns1.你的DNS服務商.com example.com A`
- 指定公共 DNS 比較結果：`nslookup example.com 8.8.8.8`、`nslookup example.com 1.1.1.1`

`dig` 的完整輸出會顯示剩餘的 TTL 秒數，方便判斷快取還要多久才會過期。

**線上 DNS 查詢工具**

Google Admin Toolbox 的 Dig 工具可以直接查 A、AAAA、CNAME、NS 等紀錄。DNSChecker 這類全球傳播檢查工具，則能一次看到不同國家解析器回傳的結果，適合搬家後觀察更新進度。（資料來源：[Google Admin Toolbox – Dig](https://toolbox.googleapps.com/apps/dig/)）

查出來的 IP 和預期不一致時，建議按照這個順序排查：

1. **管理後台**：確認改的是目前生效的 NS 所屬後台，而且紀錄已經儲存。NAME 欄位要檢查有沒有重複網域，VALUE 要檢查有沒有抄錯 IP。
2. **權威 DNS 的回應**：直接查權威 DNS。如果權威 DNS 已經回傳新 IP，代表設定沒問題，剩下的是快取時間。如果權威 DNS 還是舊 IP，就回到後台找原因。
3. **TTL 快取**：比對舊紀錄的 TTL，推算最晚什麼時候會全面更新。等待期間清除本機 DNS 快取，或換一組公共 DNS 查詢。
4. **網域綁定**：IP 已經正確，網站卻顯示主機商預設頁、403 或 SSL 錯誤，通常是新主機還沒綁定這個網域或還沒簽發憑證，跟 A 記錄無關。
5. **不同網路環境**：用手機行動網路、公司網路和家用網路分別測試。只有特定網路看到舊結果的話，多半是那個網路的解析器快取還沒更新。

另外，如果網域有啟用 Cloudflare 代理（橘色雲朵），查到的會是 Cloudflare 的 IP，而不是你的主機 IP，這是正常行為。比對時請以後台設定的原始 IP 和網站實際回應內容為準。

## 常見問題

### DNS A Record 是什麼

DNS A Record 是把網域或子網域名稱對應到 IPv4 位址的 DNS 紀錄。瀏覽器靠它查出網站主機的 IP 才能連線，所以架站、換主機、設定子網域時，最常用到的 DNS 設定就是它。

### DNS A Record 的 TTL 是什麼意思

TTL（Time to Live）是 DNS 查詢結果可以被快取的秒數。RFC 1034 的定義是：TTL 描述一筆紀錄在被丟棄前可以快取多久。例如 TTL 3600，代表解析器拿到結果後，一小時內會直接用快取回答，不會重新查詢。所以修改 A 記錄後，其他人要多久才會看到新結果，取決於舊紀錄的 TTL 還剩多少、各層解析器的快取狀況，以及 DNS 服務商將變更同步到權威伺服器的速度。準備搬家時先調低 TTL，可以縮短新舊並存的時間。（資料來源：[RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)）

### 清除 DNS 快取會怎樣

清除本機或瀏覽器的 DNS 快取，會刪掉裝置上暫存的解析結果，下次連線時會重新向解析器查詢。常用的方法有：

- Windows：`ipconfig /flushdns`
- macOS：`sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder`
- Chrome：進入 `chrome://net-internals/#dns` 清除主機快取

這個動作不會刪除任何網站資料，也不會影響其他人。它只能排除自己裝置上的快取，電信業者或公共 DNS 解析器的快取不在範圍內，更無法修正後台設定錯誤。清完快取還是看到舊 IP 的話，應該回頭查權威 DNS 的回應和 NS 設定。

### A 記錄設錯會發生什麼事

常見的後果有三種：

- **IP 填錯**：網站打不開、連線逾時，或連到別人的主機。
- **紀錄衝突或多餘的舊紀錄**：部分使用者被導向舊站，出現時好時壞的連線狀況，GSC 也可能回報間歇性伺服器錯誤。
- **主機未綁定網域**：IP 正確，畫面卻是主機商預設頁、403 錯誤或 SSL 憑證警告。

網站停擺時間拉長，也會影響 Googlebot 檢索，進而拖累索引與排名。發現異常時，建議先查出目前的解析結果，和預期的主機 IP 比對，確認問題出在哪一層再修改，別憑印象直接改 DNS，才不會越改越亂。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 1034 – Domain Names: Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034)：用於確認 DNS TTL 定義與 CNAME 不可與同名其他資料並存的規則。
- [RFC 1035 – Domain Names: Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035)：用於確認 A 記錄與 IPv4 位址的基礎規格。
- [RFC 3596 – DNS Extensions to Support IP Version 6](https://www.rfc-editor.org/rfc/rfc3596)：用於確認 AAAA 記錄與 IPv6 位址規格。
- [RFC 5737 – IPv4 Address Blocks Reserved for Documentation](https://www.rfc-editor.org/rfc/rfc5737)：用於確認文中 `192.0.2.10` 為保留的文件範例位址。
- [Cloudflare DNS record types](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/)：用於確認 A、AAAA、CNAME 與 TTL 設定行為。
- [Google Search Central：移轉網站的 URL 變更](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)：用於確認網站移轉時的搜尋檢索注意事項。
- [Google Admin Toolbox Dig](https://toolbox.googleapps.com/apps/dig/)：用於確認文中 DNS 查詢工具。
