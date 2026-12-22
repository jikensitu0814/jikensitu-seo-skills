# DNSparse 是什麼？看懂 DNS 解析流程與常見失敗原因

[己見室原文](https://jikensitu.com/seo-knowledge/dns-resolution-troubleshooting/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站明明還在，瀏覽器卻跳出找不到伺服器；主機商後台顯示一切正常，但同事的電腦打得開、你的打不開。這類狀況多半出在網域名稱轉換成 IP 位址的 DNS 查詢或快取階段。DNS_parse 這個詞描述讀取並判斷 DNS 資訊的過程；理解它經過的節點與失敗徵兆，才能在網站搬家、換主機、改 CDN 或調整信箱設定時，快速判斷問題是在設定、快取，還是網域拼寫。

## DNS_parse 在網站連線中負責什麼

DNS_parse 可理解為系統向 DNS 查詢網域資訊，並把回傳結果讀取、解析成可用資料的整個動作。它常出現在程式語言的函式名稱、伺服器錯誤日誌或網路工具訊息中，例如某支程式嘗試解析 `example.com` 卻拿不到有效回覆，就可能拋出帶有 parse 或 resolve 字樣的錯誤。

網際網路上的機器彼此溝通靠的是 IP 位址（例如 `203.0.113.10`），但人類記得住的是網址。當你在瀏覽器輸入 `jikensitu.com`，電腦必須先取得這個名稱對應的 IP，接著才會建立 TCP 連線、完成 TLS 握手並送出 HTTP 請求。[DNS 的 resolver 與名稱伺服器分工](https://www.rfc-editor.org/rfc/rfc1034.html)涵蓋前面的查詢與讀取答案階段；網頁內容則由後續的連線與 HTTP 傳輸取得。

這個區別在排查時很關鍵。網站顯示 500 錯誤或白畫面時，通常要先檢查主機端程式與伺服器日誌，因為 DNS 已成功解析。若錯誤訊息是 `DNS_PROBE_FINISHED_NXDOMAIN`、`ERR_NAME_NOT_RESOLVED` 或 `getaddrinfo ENOTFOUND`，連線尚未到達主機，應優先檢查 DNS 記錄、NS 委派與快取，而不是先修改 Nginx 設定。

對 SEO 而言，DNS 異常會直接影響抓取。Google 說明，DNS 錯誤會讓 Google 無法成功抓取 URL；持續無法存取時，既有索引 URL 可能在數天內被移除，因此搬家期間應用 [Google 的 DNS／網路錯誤排查文件](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)與 Search Console 追蹤異常。

### 一次 DNS 解析會經過哪些節點

完整解析會沿著多個節點取得答案。依序理解這些節點，才能判斷問題可能卡在哪一層。

1. **瀏覽器與作業系統快取**：瀏覽器與作業系統可能保有 DNS 或連線快取，Windows 的 DNS Client 服務也會快取結果。本機的 hosts 檔會直接覆寫查詢結果；命中快取時不會往外查，因此看到的可能是先前的答案。
2. **遞迴解析器（Recursive Resolver）**：通常是 ISP 提供的 DNS，或你手動設定的 8.8.8.8、1.1.1.1。它代替用戶端完成後面的查詢，並依 TTL 快取結果供後續查詢使用。
3. **根伺服器與 TLD 伺服器**：解析器沒有可用快取時，會先取得根區對 `.com` 的委派資訊，再向 `.com` 的 TLD 伺服器取得 `example.com` 的名稱伺服器資訊。這一層回的是委派資訊，不是網站 IP。
4. **權威名稱伺服器（Authoritative Nameserver）**：真正存放 DNS 記錄的服務，可能由網域註冊商、Cloudflare 或主機商提供。它回覆的 A、AAAA、CNAME、MX、TXT 記錄才是該網域區域的權威資料。
5. **記錄回覆與快取寫入**：答案沿原路回到解析器與用戶端；各快取依記錄的 TTL 決定可保留多久。

延伸閱讀｜[Nameserver 設定與檢查](https://jikensitu.com/seo-knowledge/nameserver/)

最容易混淆的一點是權威名稱伺服器和網頁主機分屬不同服務。名稱伺服器回答名稱對應的 DNS 記錄，網站檔案可能放在另一台機器。因此 DNS 可託管在 Cloudflare、網站放在自架 VPS、信箱走 Google Workspace；改錯後台時，設定不會生效。

## DNS_parse 失敗時怎麼檢查

排查應由淺到深、由本機到外部，避免一開始大改記錄而製造新問題。以下順序適用於多數情境。

**第一步：確認網域拼寫與註冊狀態。** 檢查是否少了字母、多了連字號、把 `.com.tw` 打成 `.com`，或是中英文標點混入網址。再用 WHOIS 與註冊商後台確認網域仍在有效狀態；依註冊商與網域種類的到期處理規則，過期網域可能被中斷 DNS 服務，導致網站與信箱都無法使用。[ICANN 的 ERRP 說明](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)列出適用 gTLD 的 DNS 中斷規則。

**第二步：驗證名稱伺服器委派。** 在終端機執行 `dig NS example.com +short`（Windows 可用 `nslookup -type=ns example.com`），看回傳的 NS 是否就是你正在編輯記錄的服務商。若你在 Cloudflare 改記錄，但 NS 仍指向原主機商，改再多次都不會生效。委派資訊要在註冊商後台修改，不是在 DNS 託管端。

**第三步：檢查 A 或 CNAME 記錄。** 直接向權威伺服器查詢，跳過遞迴解析器快取：`dig @ns1.yourdns.com example.com A`。根網域（`example.com`）在傳統 DNS 區域頂點通常已有 SOA、NS 等資料，不能再設 CNAME；可改用 A／AAAA 記錄，或使用服務商提供的 CNAME flattening、ALIAS 等替代功能。`www` 與根網域都應有符合部署需求的記錄；此外，[CNAME 的同一名稱不能與其他資料並存](https://www.rfc-editor.org/rfc/rfc2181.html#section-10.1)。

**第四步：看 TTL 設定。** `dig example.com` 回覆中，記錄前方的數字是該回覆剩餘的 TTL 秒數。TTL 設為 86400 代表快取最長可留一天；若預計切換記錄，應在切換前至少一個既有 TTL 週期先降低 TTL，待舊快取走完再切換，確認穩定後才調回較長的值。

**第五步：清本機快取。** Windows 可執行 [`ipconfig /flushdns`](https://learn.microsoft.com/en-gb/windows-server/administration/windows-commands/ipconfig)，它會清除 DNS Client Resolver Cache，包含負向快取。macOS 的清除方式會依版本而異；若瀏覽器仍顯示舊結果，可關閉後重新開啟瀏覽器，並以終端機查詢結果判斷 DNS 本身是否已更新。也要檢查 hosts 檔是否留有測試期間手動加入的項目。

| 檢查項目 | 驗證指令或方法 | 典型徵兆 | 改哪裡 |
| --- | --- | --- | --- |
| 拼寫與註冊 | WHOIS 查詢、逐字核對網址 | 所有裝置皆 NXDOMAIN 或網域服務中斷 | 註冊商後台確認／續約 |
| NS 委派 | `dig NS example.com` | 改了記錄完全沒反應 | 註冊商的名稱伺服器設定 |
| A／CNAME | `dig @權威NS example.com` | `www` 可開、根網域不行 | DNS 託管端記錄 |
| TTL | `dig` 回覆中的秒數 | 部分人看到新站、部分看到舊站 | DNS 記錄的 TTL 欄位 |
| 本機快取 | `ipconfig /flushdns` | 只有自己打不開 | 本機，非伺服器問題 |

還有一種容易被忽略的情況：解析成功但答案是錯的。當 `dig` 回傳的 IP 是前一台主機，或指向已停用的 CDN 節點，瀏覽器可能顯示連線逾時而非 NXDOMAIN。這時錯誤訊息不一定提到 DNS，容易被誤判成主機故障。

### DNS 設定已改卻還沒生效的判讀方式

DNS 全球生效需要 24 到 48 小時是常見的粗略說法，並非固定機制。實際等待長度受原本 TTL、解析器的快取策略與使用者最近一次查詢時間影響。TTL 設為 300 秒時，多數快取可在約五分鐘後重新查詢；TTL 設為 86400 時，即使現在把設定改成 60 秒，已快取舊值的解析器仍可能保留舊答案直到原本期限結束。

判斷是在等待快取還是設定錯誤，可分兩層比對：

1. **先查權威伺服器**：用 `dig @你的權威NS example.com A` 直接問來源。權威回覆已是新 IP，表示目前區域設定已更新；接下來要等待各遞迴解析器的快取到期。權威回覆仍是舊值或空值時，則要檢查是否未存檔、改錯區域檔，或在錯誤的服務商後台操作。
2. **再比對不同解析器**：分別查 `dig @8.8.8.8`、`dig @1.1.1.1` 與 ISP 的 DNS。結果彼此不同通常是快取過渡期；全部一致指向錯誤答案時，應回頭檢查記錄本身。

另一個影響判讀的因素是負向快取。NXDOMAIN 這類否定回答可依 SOA 記錄的規則被快取；連線逾時等未得到有效回答的解析失敗，則由 [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html)要求 resolver 快取至少 1 秒、最多 5 分鐘。因此在記錄尚未建好時測試，短時間內仍可能看到舊的失敗結果；先用 `dig` 確認權威回覆，再以不同解析器交叉驗證，能較快分辨設定問題與快取問題。

搬家期間可依下列節奏處理：

1. 在切換前至少一個既有 TTL 週期降低 TTL。
2. 切換當天保持舊主機運作，避免在快取仍指向舊 IP 時中斷服務。
3. 確認權威與主要公共解析器回覆新 IP，再依 [Google 的主機搬遷指引](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)觀察舊、新主機日誌與 Search Console 的抓取情況。
4. 網址結構同時變更時，依 [Google 的網站搬遷指引](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)設定永久的 301 或 308 轉址；DNS 只把流量導向正確機器，無法處理舊網址到新網址的對應。

## 常見問題

### DNS_parse 和 DNS 解析是一樣的嗎

在實務語境中，兩者通常都指向讀取並解析 DNS 資訊。DNS_parse 較常出現在程式碼、函式庫與系統日誌，描述程式呼叫解析功能的動作；DNS 解析則泛指整個查詢流程的中文說法。

要區分時，先看錯誤訊息出現的位置。錯誤來自瀏覽器（`DNS_PROBE_FINISHED_NXDOMAIN`）或系統層（`getaddrinfo ENOTFOUND`）時，先查 DNS 記錄、委派或快取。若錯誤只出現在特定應用程式，而同一台機器上的其他程式能解析同一網域，則應檢查該程式的自訂解析設定、連線逾時、容器內 `/etc/resolv.conf`，以及程式是否正確處理回應格式；在同一台機器以 `dig` 查詢同一網域，可協助切分問題範圍。

### DNS_parse 失敗會讓網站完全打不開嗎

不一定，影響範圍取決於失效的記錄類型與各處快取狀態。

A 或 AAAA 記錄失效時，網站可能無法連線；仍有快取的使用者在 TTL 到期前可能可以正常瀏覽，因此會出現有人能開、有人不能的情況。若 `www` 的 CNAME 設定錯誤，根網域可能仍正常，只有 `www` 開頭的網址失敗，外部連結與既有排名頁面也可能受影響。

信箱與子網域是獨立的服務路徑。MX 記錄負責收信，SPF、DKIM、DMARC 等 TXT 記錄影響寄信驗證與送達；更換 DNS 服務商時應一併比對。子網域若指向不同服務，例如 `shop.` 指向電商平台、`blog.` 指向部落格服務，也會各自失敗、互不影響。

排查時不建議把 `dig example.com ANY` 當成完整盤點方式。依 [RFC 8482](https://www.rfc-editor.org/rfc/rfc8482.html)，DNS 伺服器可對 ANY 查詢回覆最小資料或拒絕提供傳統完整回覆；應逐項查 A、AAAA、CNAME、MX、TXT、NS，才能判斷是全面失效還是局部問題，也能決定要先救網站還是先救信箱。

解析恢復後，可回到 Search Console 的 Crawl Stats 與主要 URL 的索引狀態持續觀察。Google 不提供固定的重新抓取或收錄時程；實際速度會受網站規模、伺服器可存取性與抓取需求影響。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 1034：Domain Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)：驗證 resolver、名稱伺服器、權威區域與快取的 DNS 流程。
- [RFC 2181：Clarifications to the DNS Specification](https://www.rfc-editor.org/rfc/rfc2181.html)：驗證 CNAME 與同名稱其他 DNS 記錄不可並存的限制。
- [RFC 9520：Negative Caching of DNS Resolution Failures](https://www.rfc-editor.org/rfc/rfc9520.html)：驗證解析失敗快取的要求與時間上限。
- [RFC 8482：Minimal-Sized Responses to QTYPE=ANY](https://www.rfc-editor.org/rfc/rfc8482.html)：驗證 ANY 查詢不保證回覆完整 DNS 記錄。
- [Microsoft：ipconfig](https://learn.microsoft.com/en-gb/windows-server/administration/windows-commands/ipconfig)：驗證 Windows `ipconfig /flushdns` 的快取清除行為。
- [ICANN：Expired Registration Recovery Policy](https://www.icann.org/resources/pages/registrant-about-errp-2018-12-07-en)：驗證適用 gTLD 的到期網域 DNS 服務中斷規則。
- [Google：Debug Network and DNS Errors for Google's Crawlers](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)：驗證 DNS 錯誤對 Google 抓取與索引的影響。
- [Google：Changing Your Web Hosting and SEO](https://developers.google.com/search/docs/crawling-indexing/site-move-no-url-changes)：驗證主機搬遷時的 DNS 與抓取監控方式。
- [Google：Site Moves and Migrations](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)：驗證 URL 變更時使用永久轉址的做法。
