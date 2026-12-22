# Cloudflare DNS 完整指南，分清 1.1.1.1 與網站代管並正確設定

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-dns/) · 2026-12-17 UTC · [主題參考](../../references/dns.md)

不少人在網路上看到 Cloudflare 的 1.1.1.1，會直覺以為它跟把網站託管到 Cloudflare 是同一件事。實際上兩者的角色、設定位置與影響範圍都不一樣：一個是裝置端可指定的公用 DNS 解析器，另一個是把整個網域的 DNS 記錄與名稱伺服器交由 Cloudflare 管理。搞混這兩者，容易把郵件寄不出去、憑證出錯等問題怪錯地方。下面依實際使用情境把兩條路徑拆開來說明，並帶出切換前的盤點原則與設定步驟。

## Cloudflare DNS 的兩種用途，先依需求選擇設定方式

DNS 的角色可以想成網際網路的電話簿：使用者在瀏覽器輸入 `jikensitu.com` 這樣的網域名稱，DNS 負責把它翻譯成伺服器實際的 IP 位址，瀏覽器才知道要跟哪一台機器要資料。這中間有兩層角色，一是替使用者的裝置向外查詢的遞迴解析器，二是掌管某個網域答案的權威伺服器。Cloudflare 在這兩端都提供服務，但對應的設定位置與影響對象不同。

從讀者情境切入會比較清楚：如果你關心的是自己這台電腦、手機打開網頁時解析 DNS 的速度與隱私，操作對象是裝置的網路設定；如果你負責的是一個網站的可用性、要調整子網域、CDN 或 SSL，操作對象是網域註冊商與 Cloudflare 的儀表板。兩條路徑可以獨立使用，也可以同時採用，但不會互相取代。

| 使用情境 | 對應的 Cloudflare 服務 | 設定位置 | 影響範圍 |
| --- | --- | --- | --- |
| 個人裝置上網解析 DNS | 1.1.1.1 公用遞迴 DNS | 作業系統或路由器的 DNS 欄位 | 這台裝置或這個網路內的使用者 |
| 網站的網域解析 | Cloudflare 權威 DNS 代管 | 網域註冊商的名稱伺服器、Cloudflare Dashboard | 全世界對這個網域的查詢 |

### 給電腦與手機使用的 1.1.1.1 公用 DNS

1.1.1.1 與備援位址 1.0.0.1 是 Cloudflare 對外提供的公用遞迴 DNS，IPv6 對應 `2606:4700:4700::1111` 與 `2606:4700:4700::1001`，任何裝置都可以在網路設定中直接指定使用。Cloudflare 承諾不會把個人資料出售或分享給第三方，也不會用查詢紀錄鎖定使用者投放廣告；若在支援的裝置、瀏覽器或路由器啟用 DNS over HTTPS（DoH）或 DNS over TLS（DoT），DNS 查詢才會透過加密通道傳送，降低中間節點得知查詢網域的機會（詳見 [Cloudflare 1.1.1.1 Privacy 文件](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)與[加密 DNS 文件](https://developers.cloudflare.com/1.1.1.1/encryption/)）。

實務上可把 1.1.1.1 理解成更重視隱私的電話簿，不把它當作萬用加速器。裝置上網的速度受很多因素影響：路由器與 ISP 的品質、對方伺服器的位置、Wi-Fi 訊號強弱、行動網路壅塞程度，都會蓋過 DNS 查詢那幾十毫秒的差距。有些企業內網或校園網路會強制使用內部 DNS 來解析內網主機，改用公用 DNS 反而會讓內網服務找不到位址。改用 1.1.1.1 值得試，但先記下原本的 DNS 設定，遇到問題可以快速換回來排查。

### 給網站管理者使用的權威 DNS 代管

當你把一個網域的名稱伺服器（NS）指向 Cloudflare 時，等於把整個網域的解析權交給 Cloudflare 的權威 DNS。這時候管理的對象是 Cloudflare Dashboard 上那份 DNS 記錄清單（A、AAAA、CNAME、MX、TXT、SRV 等），不再是網域註冊商後台的 DNS 設定。這與個人裝置填入 1.1.1.1 是兩件完全不同的事：前者影響全世界所有訪客解析你的網域，後者只影響自己這台裝置的查詢行為。

將提供網站流量的 A、AAAA 或 CNAME 記錄設為代理狀態（橘色雲朵）後，HTTP/HTTPS 流量會先進入 Cloudflare 網路，可套用快取、SSL/TLS 與已啟用的 DDoS 緩解、WAF 等功能（參考 [Cloudflare Proxy status 文件](https://developers.cloudflare.com/dns/proxy-status/)）。評估代理效果時，可以比較切換前後的頁面載入時間，並一併記錄原站架構、快取設定與流量變化。決定是否切換前，先確認代理狀態會不會影響現有服務，例如某些對來源 IP 有白名單限制的第三方 API。

## 切換前先盤點 DNS 記錄與服務相依性

變更名稱伺服器是一次性切換：原本在既有 DNS 服務商上的記錄，未來會由 Cloudflare 這端回覆查詢，若某筆記錄沒有匯入或匯錯，最直接的結果就是網站顯示不到、郵件收不到、SSO 或第三方驗證失敗。切換前的動作核心只有一個——完整盤點目前所有正在使用的 DNS 記錄與相依服務，再逐筆確認 Cloudflare 這邊是否也備妥。

建議可以依這個順序整理：

1. 從現有 DNS 服務商匯出完整區域檔（Zone File），或至少把所有記錄截圖存檔備份。
2. 列出網站主機、CDN、圖片來源、金流、客服系統等所有指向此網域的服務。
3. 檢查郵件是否使用此網域（含員工信箱、電子報系統、交易通知信）。
4. 找出所有 TXT 驗證記錄，例如 Google Search Console、Microsoft 365、SPF、DKIM、DMARC。
5. 確認網域是否啟用 DNSSEC；有啟用的話，先在網域註冊商停用 DNSSEC 或移除 DS 記錄，完成名稱伺服器變更與 Cloudflare 啟用後再重新啟用，避免解析鏈斷掉造成網域無法解析（[Cloudflare 更換 Nameservers 官方說明](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）。

盤點清楚後，才能判斷這次切換是全域搬遷，還是只想用 Cloudflare 的部分功能（例如 CNAME Setup 部分代管）。清單越清楚，切換當下要對照的檢核點就越明確。

### 容易遺漏的郵件與驗證設定

DNS 記錄各有用途，切換過程最常被忽略的就是郵件與驗證類的設定。下面把常用的幾類整理成一張表，方便對照：

| 記錄類型 | 常見用途 | 能否使用 Cloudflare 代理（橘色雲朵） |
| --- | --- | --- |
| A / AAAA | 網站或服務對應的 IPv4 / IPv6 位址 | 可代理，僅適用網站 HTTP/HTTPS 流量 |
| CNAME | 別名，把子網域指到另一個網域 | 若用於網站 HTTP/HTTPS 流量可代理；驗證或非網頁服務應維持 DNS Only |
| MX | 郵件伺服器位址 | 不可代理，Cloudflare Proxy 不處理一般 SMTP 流量 |
| TXT | SPF、DKIM、DMARC、網站所有權驗證 | 不涉及代理，只需正確填寫值 |
| NS | 指定子網域使用其他名稱伺服器 | 不代理，通常用於子網域委派 |

只有 A、AAAA 與供網站 HTTP/HTTPS 流量使用的 CNAME 才適合啟用橘色雲朵；MX、SMTP 相關主機（例如 `mail.example.com`）應維持 DNS Only，因為一般 Cloudflare Proxy 不會轉發 SMTP 流量（[Cloudflare 設定 Email 記錄官方文件](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/)）。網站主機可以代理，郵件相關主機請保持灰色雲朵，這是實務上最容易踩到的雷區。

TXT 記錄同樣重要：SPF、DKIM、DMARC 決定收件伺服器如何驗證你發出的郵件真偽，任何一項缺漏或值錯誤，都可能讓寄出的信件被判為垃圾信；Google、Microsoft 365、Zoom、Slack 等第三方服務常用 TXT 或 CNAME 做網域所有權驗證，這類記錄看起來像亂碼，但只要缺失就會造成整合中斷。建議切換前對照現有郵件服務商與各第三方系統的官方文件，再回到 Cloudflare 介面逐筆核對，不要只依賴自動匯入結果。

## 網站 DNS 代管到 Cloudflare 的設定流程

盤點完成後，把網域接到 Cloudflare 大致可以拆成六個步驟。具體介面選項會隨 Cloudflare 更新調整，操作前建議搭配 [Cloudflare 新增網站官方指南](https://developers.cloudflare.com/fundamentals/manage-domains/add-site/) 對照最新畫面。

1. 註冊或登入 Cloudflare 帳號後，在 Dashboard 選擇「Add a site」，輸入要接手的網域（例如 `example.com`），不需要加 `http://` 或子網域。
2. 選擇符合需求的方案；個人網站或測試可從 Free 方案開始，進階功能與限制請以當前方案頁為準。
3. Cloudflare 會自動掃描現有的公開 DNS 記錄並匯入，此時要對照剛才盤點的清單，確認每一筆都在，缺的手動補齊，並依用途決定橘色或灰色雲朵。
4. Cloudflare 會指派兩台專屬的名稱伺服器（格式為 `<name>.ns.cloudflare.com`），畫面上會直接顯示這組值。
5. 登入你的網域註冊商（例如 GoDaddy、Namecheap、Gandi、PChome、TWNIC 代理商等），在 DNS 或名稱伺服器設定將原本的 NS 替換成 Cloudflare 指派的兩台。
6. 回到 Cloudflare Dashboard 等待驗證，狀態變成「Active」代表接手成功；註冊商端的名稱伺服器變更最多可能需要 24 小時生效。

進到這個階段前，別忘了再檢查 DNSSEC 狀態。原本已啟用 DNSSEC 的網域，應先在註冊商停用 DNSSEC 或移除 DS 記錄，再變更 NS；待網域在 Cloudflare 啟用後，可依官方流程重新啟用 DNSSEC。

### 匯入後用記錄用途逐筆驗證

Cloudflare 的自動匯入很方便，但它只能掃到目前對外查得到的公開記錄，遇到 DNS TTL 過長、之前臨時關掉的記錄，或原本設在其他子網域服務商的記錄，都可能漏掉。真正可靠的做法是拿盤點清單當母本，依用途逐筆走過：

- **網站主機**：透過瀏覽器連線測試網站首頁、主要子網域是否正常，有 CDN 加速需求的可以打開代理；管理介面若必須公開提供 HTTP/HTTPS，代理狀態與存取控管應依原站架構設計，灰色雲朵會直接公開原站 IP，不能當成防護設定。
- **郵件收發**：MX、`mail`、`smtp`、`imap`、`pop` 這類主機一律灰色雲朵；發送測試信、收信驗證是否進得來。
- **API 或 Webhook**：如果第三方服務會回打你的網域，先確認對方是否對來源 IP 有白名單需求；有的話代理狀態要留意，因為代理後對外看到的 IP 會是 Cloudflare。
- **驗證類 TXT**：把 SPF、DKIM、DMARC、GSC 驗證字串、Microsoft 365 驗證等一項項複製比對，確認前後空白與引號都沒有多餘符號。

判斷是否開啟代理的原則：提供網站 HTTP/HTTPS 流量的記錄可考慮代理，讓流量使用 CDN、WAF 與 SSL/TLS 等設定；郵件、網域驗證及其他不相容 HTTP Proxy 的服務則維持灰色雲朵。灰色雲朵會讓 DNS 回覆原站 IP，因此不應把它視為保護來源站的設定。

### 完成切換後再檢查解析與憑證狀態

名稱伺服器更新後，Cloudflare 會寄出啟用通知信，但通知只代表 NS 已指到 Cloudflare，不代表所有服務都正常運作。實務上建議至少再檢查以下幾個面向：

- 從外部工具（例如 `dig`、`nslookup`、公開 DNS 查詢網站）確認每筆記錄回傳的值符合預期，並且從不同地區測試是否已完成全球傳播。
- 主網域與常用子網域用瀏覽器實際打開，觀察是否正確連上原站或代理節點；若有啟用 Always Use HTTPS，再確認 HTTP 是否會自動轉向 HTTPS。
- 發送與接收測試郵件，確認 MX、SPF、DKIM 沒被打斷；如果使用 Google Workspace 或 Microsoft 365，登入後台看看網域狀態是否仍為健康。
- 若啟用代理與 HTTPS，到 Cloudflare 的 SSL/TLS 設定確認加密模式。常見模式包括 Off、Flexible、Full、Full (Strict)；Full (Strict) 會驗證來源站憑證，來源站可使用公開 CA 或 Cloudflare Origin CA 的有效憑證（詳見 [Cloudflare SSL/TLS encryption modes 文件](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)）。原則上建議以 Full 或 Full (Strict) 為目標。
- 檢查 Edge Certificates 是否成功簽發；若長時間未簽發，先檢查網域是否已啟用、DNS 記錄與 CAA 設定是否正確，再依 Cloudflare 的憑證疑難排解文件處理。

只用有沒有收到啟用通知信判斷切換完成太粗略，把上面幾項跑一輪，才能盡早發現漏掉的記錄或設定衝突。

## 將裝置改用 1.1.1.1 前，評估速度與隱私需求

回到個人裝置這條路徑。Windows、macOS、iOS、Android 都允許在網路設定裡自訂 DNS，方式各有不同但邏輯一致：找到目前連線的網路介面，把 DNS 欄位改成想要的公用 DNS 位址即可。決定要不要換之前，建議依這幾個角度比較：

- **隱私政策**：這家業者會不會保留、販售或分析查詢紀錄？1.1.1.1 承諾不販售個資、不用查詢紀錄投放廣告，並定期接受第三方稽核（[Cloudflare 1.1.1.1 隱私總覽](https://developers.cloudflare.com/1.1.1.1/privacy/)）。
- **加密支援**：裝置或瀏覽器是否支援 DoH、DoT，且已實際啟用？只有使用這些協定時，DNS 查詢才會加密傳送。
- **所在地連線品質**：DNS 業者在你所在地區有沒有節點，會影響解析延遲；實際差異應自行在相同網路環境測試後再決定。
- **相容性**：公司內網、家中 NAS、路由器綁定的服務、電視盒與智慧家電有時只認 ISP 提供的 DNS。切換前務必記下目前是自動取得還是手動設定，以及現有位址；遇到內部服務找不到、企業 VPN 連不上時可以快速還原排查。

### 電腦與手機的基本設定方式

各平台的操作邏輯大同小異，都是找到「網路 / Wi-Fi」設定，進入目前連線的網路詳細資訊，把 DNS 欄位填成 `1.1.1.1` 與備援 `1.0.0.1`，IPv6 則填 `2606:4700:4700::1111` 與 `2606:4700:4700::1001`：

- **Windows 11 / 10**：設定 → 網路和網際網路 → Wi-Fi 或乙太網路 → 進入該連線 → DNS 伺服器指派改為手動，填入位址；新版本還可以選擇加密方式（僅加密 / 加密偏好），啟用 DoH。
- **macOS**：系統設定 → 網路 → 選取連線 → 詳細資訊 → DNS 分頁，加入 IPv4 與 IPv6 位址。
- **iOS / iPadOS**：設定 → Wi-Fi → 點選目前網路右側的「i」→ 設定 DNS 改為手動；若要讓行動網路也使用加密 DNS，可使用 Cloudflare 的 1.1.1.1 + WARP App。
- **Android**：設定 → 網路與網際網路 → 私人 DNS → 選擇私人 DNS 供應商主機名稱，填 `one.one.one.one`，同時對 Wi-Fi 與行動數據生效。

只填入 IP 位址不等於已啟用加密 DNS；請確認裝置、瀏覽器或路由器已依支援方式啟用 DoH 或 DoT。各家系統版本更新頻繁，介面名稱可能微調，最快的方式是打開 Cloudflare 的官方安裝指引照著做（[1.1.1.1 setup 官方文件](https://developers.cloudflare.com/1.1.1.1/setup/)），照著你的裝置類型選擇對應章節即可。

### 何時需要 WARP 或家長控制 DNS

改用 1.1.1.1 只是換 DNS 解析器，只影響解析網域這一步的隱私與速度，不會把所有網路流量加密。想要更完整的保護時，Cloudflare 還提供另外兩層服務，適用情境不同：

| 服務 | 位址 / 名稱 | 主要用途 | 提供的保護 |
| --- | --- | --- | --- |
| 1.1.1.1 標準版 | 1.1.1.1 / 1.0.0.1 | 公用遞迴 DNS 解析 | 不過濾內容；使用 DoH 或 DoT 時加密 DNS 查詢 |
| 1.1.1.1 for Families 惡意站阻擋 | 1.1.1.2 / 1.0.0.2 | 阻擋惡意軟體、釣魚網域 | DNS 層過濾，不含成人內容 |
| 1.1.1.1 for Families 家長模式 | 1.1.1.3 / 1.0.0.3 | 阻擋惡意 + 成人內容 | 家庭或兒童裝置適用的 DNS 層過濾 |
| 1.1.1.1 + WARP | App 型服務 | 加密裝置送往 Cloudflare 的流量與 DNS | 走 Cloudflare 網路的加密通道 |

差異可以這樣理解：只換 DNS 位址，其他流量還是走原本的 ISP；若要保護 DNS 查詢，還要在相容的用戶端啟用 DoH 或 DoT。WARP 模式則會將裝置流量與 DNS 加密送往 Cloudflare 網路，較接近一般人熟悉的 VPN 體驗，但不提供商用 VPN 常見的自選國家出口功能（[Cloudflare WARP modes 文件](https://developers.cloudflare.com/warp-client/warp-modes/)）。DNS 過濾服務適合家庭或裝置管理，把已知的惡意網域直接擋在解析階段，但過濾清單無法涵蓋所有威脅，仍需搭配作業系統更新、瀏覽器安全設定與可靠的防毒方案。DNS 只是一層防線，不能當成完整資安對策。

## 常見問題

### Cloudflare DNS 是什麼

Cloudflare DNS 涵蓋兩種服務：一是 1.1.1.1 公用遞迴 DNS 解析器，讓個人裝置指定使用；二是網域權威 DNS 代管，把整個網域的 DNS 記錄與名稱伺服器交由 Cloudflare 管理。要設定裝置的話對象是作業系統的 DNS 欄位，要管理網域的話對象是網域註冊商的名稱伺服器與 Cloudflare Dashboard，兩者不會互相取代。

### 1.1.1.1 DNS 怎麼用

電腦、路由器或手機的網路設定中，如果有一般的 IPv4 DNS 伺服器欄位，請填入 `1.1.1.1` 與 `1.0.0.1`。網路有 IPv6 時，在 IPv6 DNS 欄位填入 `2606:4700:4700::1111` 與 `2606:4700:4700::1001`。動手前建議先記下原本的 DNS 值或自動設定狀態，日後連不上企業內網或特殊服務時，就能還原設定排查。([Cloudflare 1.1.1.1 設定指南](https://developers.cloudflare.com/1.1.1.1/setup/))

Android 9 以上可以使用內建的私人 DNS 加密查詢。在網路設定裡開啟「私人 DNS」，選擇「私人 DNS 供應商主機名稱」，輸入 `one.one.one.one` 後儲存。設定完成後，用瀏覽器打開 [Cloudflare 連線檢查頁](https://1.1.1.1/help)，查看「Connected to 1.1.1.1」是否顯示「Yes」，確認目前的瀏覽器測試是否使用 Cloudflare 的解析器。([Cloudflare 的 Android 設定說明](https://developers.cloudflare.com/1.1.1.1/setup/android/)、[Cloudflare 連線驗證說明](https://developers.cloudflare.com/1.1.1.1/check/))

### 1.1.1.1 DNS 安全嗎

從隱私角度看，Cloudflare 承諾不販售 1.1.1.1 使用者的個資、不用查詢紀錄投放廣告，並支援 DoH 與 DoT 加密協定；在相容的用戶端啟用後，可減少 DNS 查詢被中間節點竊聽的風險。實際安全性仍取決於裝置本身有沒有更新、有沒有安裝可信的作業系統與應用程式、所在網路是否受信任，以及使用者的帳號密碼強度。把 1.1.1.1 想成一層加固過的 DNS 解析，它無法取代系統更新、防毒軟體、雙因素驗證與其他完整的資訊安全措施。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare 1.1.1.1 Public DNS Resolver Privacy](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)：公用解析器的隱私承諾與資料保留說明。
- [Cloudflare Encrypt DNS traffic](https://developers.cloudflare.com/1.1.1.1/encryption/)：DoH、DoT 與 ODoH 的加密條件。
- [Cloudflare Full DNS setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)：網域加入、DNSSEC 停用、名稱伺服器更換與啟用驗證流程。
- [Cloudflare Proxy status](https://developers.cloudflare.com/dns/proxy-status/)：可代理的記錄類型、HTTP/HTTPS 流量範圍與 DNS Only 行為。
- [Cloudflare Set up email records](https://developers.cloudflare.com/dns/manage-dns-records/how-to/email-records/)：郵件記錄與 SMTP Proxy 限制。
- [Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：Flexible、Full 與 Full (Strict) 的來源端加密差異。
- [Cloudflare WARP modes](https://developers.cloudflare.com/warp-client/warp-modes/)：DNS only 與 WARP 流量加密模式。
