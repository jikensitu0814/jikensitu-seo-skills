# DNS 是什麼？看懂解析原理、設定差異與連線問題

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-dns/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

很多人第一次注意到 DNS，通常是在架網站時被主機商要求「把 A 記錄指到某個 IP」，或者換了 Wi-Fi 之後瀏覽器跳出「DNS 伺服器沒有回應」。這兩種情況都會碰到 DNS，要做的事卻差很多。把手機或電腦的 DNS 改成公共解析器，改的是「你的裝置去哪裡查位址」。修改網站的 DNS 記錄，改的是「全世界查詢這個網域時會拿到什麼答案」。

掌握 DNS 的運作原理，就能分清這兩種設定分別要在哪裡改，以及網站打不開時怎麼判斷問題是不是出在 DNS。換 DNS 能處理名稱解析相關的問題，但很多連線故障跟 DNS 沒有關係，換了也不會好。

## DNS 的用途是什麼？從網域名稱找到連線位址

DNS 的全名是 Domain Name System，中文叫「網域名稱系統」。它負責把人記得住的網域名稱（例如 `example.com`）轉換成電腦連線用的 IP 位址，例如文件示範用的 IPv4 位址 `192.0.2.1`（[RFC 5737](https://www.rfc-editor.org/rfc/rfc5737)），或者更長的 IPv6 位址。網頁、電子郵件、App 的 API 連線，幾乎所有網路服務都要先完成這一步，裝置才知道要連到哪一台伺服器。

這裡有三個概念要分開：

| 概念 | 是什麼 | 實務上由誰管理 |
| --- | --- | --- |
| 網域名稱 | 給人看、可以記住的名字，例如 `jikensitu.com` | 向網域註冊商註冊與續約 |
| IP 位址 | 網路上用來定位主機的數字位址 | 由主機、CDN 或雲端服務商分配 |
| 網站主機 | 實際存放網頁檔案、執行程式的伺服器 | 主機商或自架伺服器 |

DNS 負責查詢網域對應的資料，除了 IP 位址，也包括郵件伺服器與驗證文字等紀錄（[DNS 紀錄介紹](https://www.cloudflare.com/learning/dns/dns-records/)）。裝置拿到 IP 之後，還要跟那台主機建立連線、完成 HTTPS 加密交握，再下載網頁內容。所以 DNS 解析正常，網站仍可能因為主機當機、憑證錯誤或防火牆阻擋而打不開。

入門時常把 DNS 比喻成電話簿，但它並不是一本集中放在某台伺服器上的大電話簿。DNS 是分散式、階層式的系統，每個網域的紀錄由各自指定的伺服器保存，各層伺服器分工回答查詢（[RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)）。

### 一次解析會經過哪些 DNS 伺服器？

以未命中快取的一般公開網域查詢為例，解析會經過以下四種角色。可以分成兩類來看：一類代替你去問，一類保存正式答案。

| 角色 | 職責 | 類型 |
| --- | --- | --- |
| 遞迴解析器（Recursive Resolver） | 接收你裝置的查詢，代你逐層詢問，最後把答案交回來，通常由電信業者、公司網路或公共 DNS 提供 | 代為查詢 |
| 根伺服器（Root Server） | 不知道 `example.com` 的 IP，但知道 `.com` 由哪些伺服器負責 | 指路 |
| 頂級網域伺服器（TLD Server） | 負責 `.com`、`.tw` 等頂級網域，知道 `example.com` 的權威伺服器是誰 | 指路 |
| 權威 DNS（Authoritative DNS） | 保存 `example.com` 的正式紀錄，例如 A、MX、TXT | 保存正式紀錄 |

以查詢 `example.com` 為例：

1. 瀏覽器向遞迴解析器詢問 `example.com` 的位址。
2. 解析器向根伺服器詢問，根伺服器回覆「`.com` 去問這幾台 TLD 伺服器」。
3. 解析器向 `.com` 的 TLD 伺服器詢問，對方回覆 `example.com` 的權威名稱伺服器（NS）。
4. 解析器向權威 DNS 詢問，取得 A 或 AAAA 紀錄中的 IP。
5. 解析器把答案交給你的裝置，同時暫存起來。

實際上並不是每次都要跑完這五步。解析器或你的裝置如果已經快取了答案，或至少快取了 `.com` 的 TLD 位址，就會直接跳過前面幾層。快取可減少查詢往返，但實際耗時仍受網路距離與解析器狀態影響。根伺服器的部分，全球目前有 13 組根伺服器名稱，背後由分布在各地的大量實體節點提供服務（[root-servers.org](https://root-servers.org/)）。整體流程也可以參考 [Cloudflare 的 DNS 介紹](https://www.cloudflare.com/learning/dns/what-is-dns/)。

### DNS 快取與 TTL 為什麼會影響更新？

DNS 查詢結果會被多個地方暫存：瀏覽器、作業系統、路由器，以及遞迴解析器本身。快取讓下一次查詢不必再問權威 DNS，速度更快，但也代表你在管理平台修改紀錄後，有些人看到的仍是舊答案。

每筆紀錄能被快取多久，由 TTL（Time To Live，存活時間，以秒為單位）決定。權威 DNS 回答時會附上 TTL，解析器在時間到之前，通常會直接沿用手上的快取（[RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)）。舉例來說，TTL 設為 3600 的 A 記錄，某個解析器剛好在你修改前查過，在依 TTL 正常使用快取的情況下，可能要等約一小時才會重新查詢。

實務上常見的狀況是：網站搬家後，辦公室網路已經看到新主機，手機 4G 卻還連到舊主機。兩個網路用的是不同解析器，快取到期的時間也不一樣。有幾個地方要注意：

- 更新生效時間取決於各個解析器的快取狀態，沒有統一保證的時間。權威伺服器無法連線時，支援 serve-stale 的解析器可能暫時提供已過期資料（[RFC 8767](https://www.rfc-editor.org/rfc/rfc8767)）。
- 清除自己電腦的快取，只影響這台電腦。其他訪客使用的解析器，你清不到。
- 預計要搬家或更換 IP 時，可以先把相關紀錄的 TTL 調短，等舊 TTL 過完再修改紀錄。可設定的最小值以你使用的 DNS 平台文件為準。

## 要改哪裡的 DNS？先分清上網設定與網站紀錄

排查網站時，要先分清裝置的解析器與網域的權威紀錄。有人為了讓網站「快點生效」，把自己電腦改成 8.8.8.8，結果訪客那邊完全沒變；也有人在網域管理後台改了 A 記錄，以為這樣就換掉了自家的上網 DNS。先用下表確認你要做的是哪一件：

| 比較項目 | 更換查詢用的解析器 | 修改網域的權威紀錄 |
| --- | --- | --- |
| 誰會做 | 一般上網者、IT 管理者 | 網站或網域管理者 |
| 目的 | 換一個代你查詢的遞迴解析器，可能是為了穩定性、隱私或過濾功能 | 決定別人查詢你的網域時拿到什麼答案 |
| 設定位置 | 手機、電腦網路設定或路由器 | 權威 DNS 管理平台，例如註冊商、Cloudflare 或主機商後台 |
| 影響範圍 | 使用該設定的裝置；瀏覽器安全 DNS、VPN 或手動設定可能另行指定解析器 | 所有查詢這個網域的使用者 |
| 不會做到的事 | 不會讓網站搬家，也不會改變別人看到的紀錄 | 不會更換任何訪客裝置使用的解析器 |

### 裝置或路由器更換的是查詢用的解析器

更換解析器之前，先記錄目前的設定：是「自動取得」還是手動填了某組位址。出問題時，就能直接改回原狀。接著依作業系統或路由器的官方說明修改，改完再確認兩件事：查詢是否送到新解析器（可以用下文的 `nslookup` 看該次回應的伺服器；瀏覽器若自設安全 DNS，還要另外檢查），以及常用網站與服務都能正常連線。

如果是公司或學校的裝置，先依管理規範處理。這類網路常用內部 DNS 解析內網網域，例如內部系統或印表機，自行改成公共 DNS 後，這些內部服務可能就連不上了。

選擇解析器時，可以從以下三家的定位開始比較：

| 服務 | IPv4 | IPv6 | 定位與功能 |
| --- | --- | --- | --- |
| [Google Public DNS](https://developers.google.com/speed/public-dns/docs/using) | 8.8.8.8、8.8.4.4 | 2001:4860:4860::8888、2001:4860:4860::8844 | 一般不提供內容過濾，但有安全或法律要求的封鎖例外（[官方 FAQ](https://developers.google.com/speed/public-dns/faq)）；支援 DoT（主機名稱 `dns.google`）與 [DoH](https://developers.google.com/speed/public-dns/docs/doh)（`https://dns.google/dns-query`） |
| [Cloudflare 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/ip-addresses/) | 1.1.1.1、1.0.0.1 | 2606:4700:4700::1111、2606:4700:4700::1001 | 標準版不過濾；1.1.1.2／1.0.0.2 封鎖惡意軟體，1.1.1.3／1.0.0.3 再加上成人內容過濾；支援 [DoT、DoH 與 ODoH](https://developers.cloudflare.com/1.1.1.1/encryption/) |
| [Quad9](https://www.quad9.net/service/service-addresses-and-features) | 9.9.9.9、149.112.112.112 | 2620:fe::fe、2620:fe::9 | 預設封鎖已知惡意網域並驗證 DNSSEC；DoH 為 `https://dns.quad9.net/dns-query`，DoT 為 `dns.quad9.net`；不需要封鎖功能可改用 9.9.9.10 |

三家各有側重，哪一家在你的網路環境回應最快，要看所在地與電信業者的線路，所以這裡不做無條件排名。

### 網站管理要確認權威平台與紀錄用途

修改網站紀錄之前，先確認目前的權威名稱伺服器是誰。網域在 A 公司註冊，NS 卻可能已經指向 Cloudflare 或主機商；這時候到註冊商後台改紀錄，完全不會生效。可以用 `nslookup -type=NS 你的網域` 查詢 NS，或在註冊商後台檢查名稱伺服器欄位。NS 指向哪個平台，就到那個平台管理紀錄。

常見的紀錄類型與用途：

| 紀錄 | 用途 | 常見限制 |
| --- | --- | --- |
| A | 把網域指向 IPv4 位址 | 值由主機商提供 |
| AAAA | 把網域指向 IPv6 位址 | 主機不支援 IPv6 時不要亂填 |
| CNAME | 把一個名稱設為另一個名稱的別名，例如 `www` 指向 CDN 主機名稱 | 同一名稱不能和 A、MX、TXT 等一般資料紀錄並存，根網域一般不能直接使用 CNAME（[RFC 1034 §3.6.2](https://www.rfc-editor.org/rfc/rfc1034)）；部分平台提供 CNAME flattening 等替代做法 |
| MX | 指定負責收信的郵件伺服器 | 值與優先順序依郵件服務商提供 |
| TXT | 存放文字資料，常用於網域擁有權驗證（例如 [Google Search Console 的 DNS 驗證](https://support.google.com/webmasters/answer/9008080)）及 SPF 等郵件驗證 | 各服務格式不同，同一名稱只能有一筆用於 SPF 判定的 TXT 紀錄（[RFC 7208](https://www.rfc-editor.org/rfc/rfc7208)） |
| NS | 指定哪些伺服器是這個網域的權威 DNS | 在註冊商修改網域的名稱伺服器委派，才會改變對外使用的權威伺服器；只改區域內的 NS 不一定完成切換 |

紀錄類型的完整說明可參考 [Cloudflare 的 DNS 紀錄介紹](https://www.cloudflare.com/learning/dns/dns-records/)。

操作時，先匯出或截圖保存現有的所有紀錄，再依主機或郵件服務商提供的值逐筆修改，改完用 `nslookup -type=A 你的網域 權威DNS位址` 直接查指定權威伺服器，確認新值；查其他紀錄時改用相應的類型（[nslookup 說明](https://learn.microsoft.com/windows-server/administration/windows-commands/nslookup)）。

更換名稱伺服器會影響整個網域的解析，切換前尤其要核對完整性。切換 NS 本身不會搬移紀錄；即使新平台提供自動掃描，也可能漏掉資料（[Cloudflare 掃描限制](https://developers.cloudflare.com/dns/zone-setups/reference/dns-quick-scan/)）。委派與快取更新後，新平台未建立的紀錄就無法正常提供。例如搬到新平台只建了 A 記錄，網站可能正常，但漏搬 MX 會影響收信，漏搬 SPF 則會影響寄件網域的授權驗證。切換前，先把舊平台的 A、AAAA、CNAME、MX、TXT 及其他使用中的紀錄逐筆核對到新平台，再改 NS。若已啟用 DNSSEC，還要依新平台流程處理註冊商的 DS 紀錄，避免舊信任資料造成驗證失敗（[名稱伺服器切換流程](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）。

## 網站打不開時，如何判斷是不是 DNS 問題？

看到網頁錯誤時，先不急著換 DNS。可以依以下順序檢查：

1. **記錄錯誤與影響範圍**：抄下瀏覽器的完整錯誤訊息，例如 `DNS_PROBE_FINISHED_NXDOMAIN`、`ERR_CONNECTION_TIMED_OUT` 或憑證錯誤，並確認是只有這個網站打不開，還是所有網站都打不開。
2. **查詢網域能否解析**：用 `nslookup` 看能不能拿到 IP。
3. **比較不同裝置或網路**：用手機行動網路、另一台電腦，或指定另一個解析器查詢，看結果是否一致。
4. **區分解析與連線**：已經拿到正確 IP 卻還是打不開，可先查主機、網路連線或 HTTPS 設定；若瀏覽器使用不同的安全 DNS，或 A 與 AAAA 指向不同環境，仍要分別核對。

| 觀察結果 | 可能方向 | 下一步 |
| --- | --- | --- |
| 回覆 NXDOMAIN 或缺少指定類型紀錄 | NXDOMAIN 表示名稱不存在；名稱存在但缺少指定紀錄類型時，則可能回覆 NOERROR 且沒有該類答案 | 核對完整名稱、網域狀態與權威紀錄，並分別查 A、AAAA |
| 查詢逾時或無回應 | 解析器故障、連線受阻或上游查詢沒有及時完成 | 比較指定另一個解析器的結果，檢查網路及防火牆；逾時本身不能證明網域不存在 |
| 能解析，但拿到舊 IP | 快取尚未過期，或權威紀錄還沒改對 | 直接查權威 DNS 的值；權威 DNS 已正確，就等 TTL 到期或清除本機快取 |
| 解析正常，頁面仍失敗 | 主機停機、防火牆阻擋、憑證錯誤或網站程式錯誤 | 依錯誤訊息聯絡主機商或檢查伺服器設定 |

有些人會用修改 hosts 檔或 [`curl --resolve`](https://curl.se/docs/manpage.html#--resolve) 指定 IP 來測試連線。這可以確認某台主機有沒有回應，但網站如果經過 CDN 或負載平衡，直連單一 IP 的結果不一定能代表一般訪客的狀況，只適合在你清楚主機架構時使用。

### 先看查詢結果，再決定是否清快取或改設定

最小的檢查只要一行指令，Windows、macOS 與已安裝 `nslookup` 的 Linux 都可以使用：

“`nslookup example.com`“

回應大致會分成兩段：

“`
Server: 你目前使用的解析器名稱
Address: 解析器的 IP

Non-authoritative answer:
Name: example.com
Address: 查到的 IP 位址
“`

讀法如下：

- **Server／Address**：這次是哪個解析器回答的。可以確認這一次查詢送到哪個解析器；若顯示路由器或本機轉送服務的位址，還要到該服務確認上游 DNS。
- **Non-authoritative answer**：答案來自解析器（可能是快取），而不是直接來自權威 DNS。這是一般正常的回應。
- **Address（下方）**：查到的 IP。直接連主機時可和主機商提供的 IP 比對；使用 CDN 或 DNS 代理時，則應核對該服務預期回傳的節點位址。
- **錯誤訊息**：出現 `Non-existent domain` 代表查不到這個名稱；出現 `timed out` 代表解析器沒有回應。

需要指定解析器或紀錄類型時，Windows 的寫法是 `nslookup -type=MX example.com 8.8.8.8`，其他參數可參考 [Microsoft 的 nslookup 說明](https://learn.microsoft.com/windows-server/administration/windows-commands/nslookup)。

當系統保留過期或錯誤的解析結果，包括先前查不到名稱的負快取時，可以清除本機快取。`nslookup` 不使用 Windows 的 DNS 用戶端快取，因此它回傳舊值時，要先檢查所查解析器及權威資料（[Microsoft DNS 排查文件](https://learn.microsoft.com/en-us/windows-server/networking/dns/troubleshoot/troubleshoot-dns-client)）。Windows 可以執行 `ipconfig /flushdns` 清除系統的解析快取（[Microsoft 文件](https://learn.microsoft.com/windows-server/administration/windows-commands/ipconfig)）。如果權威 DNS 回傳的值本身就錯了，要回管理平台修正紀錄。清快取、換解析器、重開路由器輪流試，只會讓狀況更難判斷。

## 常見問題

### 換成公共 DNS 一定能加快網速或降低遊戲延遲嗎？

不一定。DNS 最直接影響的是連線前查位址的時間，通常只發生在第一次連到某個網域，或快取過期之後。檔案下載速度取決於頻寬與伺服器線路；遊戲的 Ping 是你和遊戲伺服器之間每個封包的往返時間。連到同一台伺服器後，換 DNS 不會直接增加頻寬或改變封包路徑。

原本的解析器如果經常回應很慢或沒有回應，換成穩定的解析器，網頁開始載入的速度確實可能改善，斷線式的「DNS 沒有回應」也會變少。不過哪一家最快，要在你的所在地與實際網路上測試。另外，部分 CDN 會依解析器的位置回傳較近的節點，換成某些解析器，下載路線反而可能變遠（[Google Public DNS 的 CDN 說明](https://developers.google.com/speed/public-dns/faq)）。

### 手機的私人 DNS 與 VPN 是同一件事嗎？

兩者保護的流量範圍不同。Android 9 起提供「私人 DNS」，支援 DNS over TLS；自動模式要在伺服器支援時才使用加密，指定供應商模式則要求建立安全連線。使用者可以填入供應商主機名稱，例如 `dns.google` 或 `dns.quad9.net`，指定加密解析器（[Google Security Blog](https://security.googleblog.com/2018/04/dns-over-tls-support-in-android-p.html)）。Android 11 起的部分裝置透過 Google Play 系統更新，也可對支援的已知供應商使用 DoH3（[Google 官方說明](https://security.googleblog.com/2022/07/dns-over-http3-in-android.html)）。這類加密保護的是裝置與解析器之間的 DNS 查詢；解析器仍能看到查詢，自行實作 DNS 的 App 也未必沿用系統設定。

VPN 可把網路流量導入加密通道；全通道與分流模式的涵蓋範圍不同，經 VPN 出口的流量通常會使用該出口 IP（[Microsoft VPN 路由說明](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/vpn/vpn-routing)）。私人 DNS 不會改變你對外的 IP 或所在地，網站仍可看到你的來源 IP，網路業者也仍可能看到你連線的目的 IP，所以它無法隱藏全部瀏覽活動。另外，Android 的私人 DNS 和企業在內網自建、只供內部解析的私有 DNS 區域也是不同的東西，只是名稱相近。

### DNS 被竄改會發生什麼事？

DNS 一旦被竄改，你輸入正確的網址，卻可能被帶到假網站，例如仿冒的銀行登入頁，或者收不到原本該寄給你的信。常見的情況有三種：

- **不可信的解析器**：公共 Wi-Fi 或被入侵的路由器把 DNS 設定改成惡意解析器，回傳假的位址。
- **錯誤或被改的權威紀錄**：網域管理帳號被盜，攻擊者直接修改 A 或 MX 紀錄，影響所有訪客。
- **快取中毒**：攻擊者讓解析器快取了偽造的答案，在 TTL 到期之前，使用該解析器的人都會拿到錯誤結果（[Cloudflare 說明](https://www.cloudflare.com/learning/dns/dns-cache-poisoning/)）。

基本的防護方向：使用可信的解析器，並確認路由器的 DNS 設定沒有被更動；網域註冊商與 DNS 平台帳號啟用雙重驗證；瀏覽時留意網址列的網域與 HTTPS 憑證警告。網站管理者可以評估啟用 DNSSEC。DNSSEC 以數位簽章讓解析器驗證紀錄確實來自權威來源、沒有被竄改（[ICANN](https://www.icann.org/resources/pages/dnssec-what-is-it-why-important-2019-03-05-en)），但它不加密查詢內容，也不保護網站本身的連線，傳輸隱私仍要靠 DoH／DoT 與 HTTPS。這些措施各自處理不同環節，沒有單一設定能排除所有風險。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737)
- [DNS 紀錄介紹](https://www.cloudflare.com/learning/dns/dns-records/)
- [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)
- [root-servers.org](https://root-servers.org/)
- [Cloudflare 的 DNS 介紹](https://www.cloudflare.com/learning/dns/what-is-dns/)
- [RFC 8767](https://www.rfc-editor.org/rfc/rfc8767)
- [Google Public DNS](https://developers.google.com/speed/public-dns/docs/using)
- [官方 FAQ](https://developers.google.com/speed/public-dns/faq)
- [DoH](https://developers.google.com/speed/public-dns/docs/doh)
- [Cloudflare 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/ip-addresses/)
- [DoT、DoH 與 ODoH](https://developers.cloudflare.com/1.1.1.1/encryption/)
- [Quad9](https://www.quad9.net/service/service-addresses-and-features)
- [Google Search Console 的 DNS 驗證](https://support.google.com/webmasters/answer/9008080)
- [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208)
- [nslookup 說明](https://learn.microsoft.com/windows-server/administration/windows-commands/nslookup)
- [Cloudflare 掃描限制](https://developers.cloudflare.com/dns/zone-setups/reference/dns-quick-scan/)
- [名稱伺服器切換流程](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)
- [`curl --resolve`](https://curl.se/docs/manpage.html#--resolve)
- [Microsoft DNS 排查文件](https://learn.microsoft.com/en-us/windows-server/networking/dns/troubleshoot/troubleshoot-dns-client)
- [Microsoft 文件](https://learn.microsoft.com/windows-server/administration/windows-commands/ipconfig)
- [Google Security Blog](https://security.googleblog.com/2018/04/dns-over-tls-support-in-android-p.html)
- [Google 官方說明](https://security.googleblog.com/2022/07/dns-over-http3-in-android.html)
- [Microsoft VPN 路由說明](https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/vpn/vpn-routing)
- [Cloudflare 說明](https://www.cloudflare.com/learning/dns/dns-cache-poisoning/)
- [ICANN](https://www.icann.org/resources/pages/dnssec-what-is-it-why-important-2019-03-05-en)
