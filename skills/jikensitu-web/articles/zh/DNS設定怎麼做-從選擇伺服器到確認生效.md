# DNS設定怎麼做 從選擇伺服器到確認生效

[己見室原文](https://jikensitu.com/seo-knowledge/dns-setup/) · 2026-12-17 UTC · [主題參考](../../references/dns.md)

網路連不到、Email 突然收不到信、換了主機商後網站顯示舊內容，這些情況背後多半和 DNS 設定有關。DNS 是網路世界的地址簿；當它出錯或設錯地方，使用者可能連不到目的地，網站流量與郵件也會受到影響。先釐清裝置端與網域端的分工，再依裝置完成設定與驗證，就能避免在錯誤的位置反覆調整。

## 先分清楚裝置 DNS 與網域 DNS 的設定目的

DNS（Domain Name System）的核心工作，是把 `jikensitu.com` 這種人類看得懂的網域名稱，翻譯成瀏覽器與郵件伺服器能連線的 IP 位址。裝置端與網域端是兩個常被混淆的設定位置，後續操作前要先分清楚它們的分工。

**裝置端 DNS 設定**：改的是電腦、手機或平板要使用哪一家 DNS 解析服務來查詢網址。這類設定影響這台裝置的上網體驗，例如解析速度、遇到 ISP 解析故障時的替代選擇，以及能否使用支援加密查詢的解析器；可在作業系統的網路設定或 Wi-Fi 詳細資訊找到。

**網域端 DNS 紀錄**：改的是網域被查詢時應回傳的答案。權威 DNS 伺服器可回覆 A 紀錄（IPv4）、AAAA 紀錄（IPv6）、MX 紀錄（郵件伺服器）等資訊；這類設定通常在網域註冊商或 DNS 代管服務的控制台調整，影響訪客如何找到網站。A 與 AAAA 分別對應 IPv4、IPv6 位址，MX 用於郵件投遞，[Cloudflare 的 DNS 紀錄說明](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/)可作為查閱各欄位用途的起點。

實務上，訪客反映網站打不開時，網站管理者若只改自己的電腦 DNS，通常只會改變自己的查詢路徑，無法修正網域對外回傳的紀錄。先判斷問題在這台裝置的解析，還是網域對外的解析結果，再決定要動哪一邊。

### 網域設定時要先備妥的資訊

要動網域端的 A、MX、TXT 或名稱伺服器（NS）紀錄之前，把下列資訊備妥可以大幅降低失誤率。

- **主機商或服務商提供的目標值**：例如網站主機的 IPv4 位址（填入 A 紀錄）、郵件服務商指定的 MX 主機名稱與優先值、SPF/DKIM/DMARC 的 TXT 內容。這些值必須完全依照服務商官方文件填寫，一個字元錯誤就可能導致郵件被退回或網站連不到。
- **目前的紀錄快照**：修改前先截圖或匯出區域檔（Zone File），保留舊值以便回滾。特別是準備切換主機商時，舊 IP、舊 MX 若在切換過程中被誤刪，回復時間就會拉長。
- **影響範圍評估**：A 紀錄改變會影響網站；MX 改變會影響信件收發；TXT 改變會影響郵件驗證與各種第三方服務歸屬驗證。NS 變更會改變網域的權威 DNS 指向，切換前要先在新 DNS 服務商建立完整區域紀錄，否則網站或郵件可能無法解析。
- **TTL 現值**：TTL（Time To Live）決定遞迴解析器快取回應的時間。若服務商允許，預計搬家或大改動時可先把 TTL 調低，例如 300 秒，確認變更穩定後再調回；TTL 的作用可參考 [DNS 紀錄欄位文件](https://developers.cloudflare.com/dns/manage-dns-records/)。

每一種紀錄的用途都不同。公共 DNS（例如 `8.8.8.8`）是裝置端要使用哪家解析器的答案，不是網域紀錄欄位該填的值；A 紀錄應填網站來源主機的 IPv4 位址，而非公共 DNS 位址。

## 選擇公共 DNS 時兼顧速度、隱私與安全需求

挑選公共 DNS 時，速度只是其中一項條件。實務上會影響體感的變數包含所在地到最近節點的路徑、ISP 與公共 DNS 的互連品質、服務可靠性、隱私政策，以及是否支援 DNS over HTTPS（DoH）與 DNS over TLS（DoT）等加密查詢。

以下三家是台灣使用者常見的選擇，可作為評估起點；位址、支援方式與隱私政策應以服務商最新官方文件為準。

| 服務 | IPv4 位址 | IPv6 位址 | 特色 |
| --- | --- | --- | --- |
| Google Public DNS | 8.8.8.8 / 8.8.4.4 | 2001:4860:4860::8888 / 2001:4860:4860::8844 | 全球公共解析服務，支援 DoH／DoT，並提供 DNS64 服務；[官方設定文件](https://developers.google.com/speed/public-dns/docs/using)列出位址與適用情境。 |
| Cloudflare | 1.1.1.1 / 1.0.0.1 | 2606:4700:4700::1111 / 2606:4700:4700::1001 | 支援 DoH／DoT；官方承諾不販售或以個資投放廣告，並在 25 小時內刪除有限的交易與除錯日誌。 |
| 中華電信 HiNet | 168.95.1.1 / 168.95.192.1 | 2001:b000:168::1 / 2001:b000:168::2 | 中華電信文件列為固定制雙協定服務的手動 DNS 位址，適用條件與方案仍應向服務商確認。 |

Cloudflare 的 Public Resolver 隱私承諾、加密傳輸方式與日誌保留範圍，應以其[官方隱私文件](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)為準。Google Public DNS 的位址與 DoH／DoT 支援則可從 [Google Public DNS 文件](https://developers.google.com/speed/public-dns/docs/using)查閱；中華電信的 IPv4、IPv6 位址可核對[官方 IPv6 用戶連線參考手冊](https://www.cht.com.tw/home/campaign/Hinet/download/HiNet-IPv6_User_Guide.pdf)。

如果最在意延遲，先在實際使用的網路測試候選服務；重視隱私與加密查詢時，可評估 Cloudflare 1.1.1.1；需要全球公共解析服務時，可評估 Google 8.8.8.8。決定前應在同一台裝置分別測試多組位址的解析速度與網頁載入體感，不要只以單次 ping 測試下結論。

### 不同裝置的輸入格式可能不同

要注意各作業系統填寫 DNS 的欄位格式不完全相同，混用會直接導致無法連線。

- **Windows 與 iOS**：手動 DNS 欄位可填入 IP 位址，例如 `1.1.1.1`、`8.8.8.8` 或對應的 IPv6。
- **Android（Android 9 以後）**：內建的私人 DNS 使用 DNS over TLS。選擇私人 DNS 供應商主機名稱時，應填入主機名稱；Google 是 `dns.google`，Cloudflare 可用 `one.one.one.one`。Android 介面或 VPN 設定可能因版本、品牌與管理政策不同而異，請以裝置與服務商文件為準。

第一次操作前，先依作業系統欄位提示確認要輸入 IP 還是主機名稱，可避免照搬不相容教學而失敗。

## 在 Windows、iPhone 與 Android 完成 DNS設定

實際動手之前，建議先把目前使用的 DNS 記下來，例如螢幕截圖或抄下欄位內容。切換後若出現網頁打不開或部分服務登入失敗，即可還原原本設定，先排除 DNS 以外的問題。以下步驟以主流版本示範；系統版本較舊或介面被廠商客製化時，選單名稱可能略有差異，請對照相近字樣操作。

### Windows 10 與 Windows 11 的設定步驟

Windows 10 與 Windows 11 都能手動指定 DNS；[Microsoft 的網路設定文件](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows)指出，Windows 11 才提供系統層級的 DNS over HTTPS 選項。

1. 點選開始 → 設定 → 網路和網際網路。
2. 依使用的連線方式選擇 Wi-Fi 或乙太網路，接著點進目前已連線的介面詳細資訊。
3. 找到 DNS 伺服器指派欄位，點編輯，從自動（DHCP）切換為手動。
4. 打開 IPv4 開關，在慣用 DNS 填入已查核的主要位址，例如 `1.1.1.1`；在其他 DNS 填入備用位址，例如 `1.0.0.1`。
5. 若使用 Windows 11 且 DNS 服務商支援 DoH，可在 DNS over HTTPS 選擇開啟（自動範本）或開啟（手動範本），並決定是否允許無法加密時回退為明文查詢。
6. 點儲存，回到網路詳細資訊確認 DNS 欄位已顯示新值。
7. 重新連線；需要清空本機快取時，可用系統管理員身分執行 `ipconfig /flushdns`。

按 Win+R，輸入 ncpa.cpl 後按 Enter。對使用中的網卡按右鍵選「內容」，選取 TCP/IPv4 再按「內容」，選「使用下列的 DNS 伺服器位址」，分別填入慣用及其他 DNS 後按確定。

若只要改 DNS，請不要同時填寫固定 IP、子網路遮罩與預設閘道。保留 DHCP 的 IP 指派，能避免因網路參數不符而連不上區網或路由器。

### macOS 的 DNS 設定步驟

Mac 的 DNS 會在系統設定中的各個網路服務分開設定。以下以同一家解析器的主要位址 1.1.1.1 和備用位址 1.0.0.1 為例，依序操作：

1. 打開系統設定 → 網路，從清單點選目前使用中的 Wi-Fi 或乙太網路。
2. 點該網路服務的詳細資訊，在側邊欄切換到 DNS。
3. 在 DNS 伺服器清單下方按加號(+)，先新增 1.1.1.1，再新增 1.0.0.1，按「好」儲存。重新打開詳細資訊的 DNS 頁面，確認清單已顯示這兩個位址。

這組 DNS 只套用在步驟 1 選取的網路服務。例如設定在 Wi-Fi 後，改接乙太網路時仍會使用原本的 DNS，所以需要對該網路服務重複一次上述步驟。完整畫面可對照 Cloudflare 的 [macOS 設定文件](https://developers.cloudflare.com/1.1.1.1/setup/macos/)。

### iPhone 與 iPad 只在指定 Wi-Fi 套用 DNS

iOS/iPadOS 的手動 DNS 設定只套用到目前選取的 Wi-Fi，換到其他 Wi-Fi 或行動數據時不會沿用。Cloudflare 的[iOS 設定文件](https://developers.cloudflare.com/1.1.1.1/setup/ios/)與 Google 的[裝置設定文件](https://developers.google.com/speed/public-dns/docs/using)都指出這項限制。

1. 打開設定 → Wi-Fi，點選目前已連線 Wi-Fi 右側的 ⓘ 圖示。
2. 往下滑到設定 DNS，從自動切換為手動。
3. 在 DNS 伺服器下方點加入伺服器，輸入已查核的位址，例如 `1.1.1.1`；可再新增備用位址，例如 `1.0.0.1`。
4. 若原本列有其他 DNS 伺服器，先確認是否為家用路由器、公司 IT 或描述檔指定的設定；確定不需要後再移除，避免混用多組解析器。
5. 點右上儲存，回到 Wi-Fi 主頁確認該連線仍為已連線狀態。
6. 開瀏覽器測試網頁；若設定 Cloudflare 1.1.1.1，可開啟 `https://1.1.1.1/help` 確認連線。

每個 Wi-Fi 要各自設定一次。iOS 的手動設定無法替行動數據指定自訂 DNS；若需要在所有網路使用同一 DNS，應選擇可設定 DNS 的 VPN App 或服務商 App，並理解其 VPN／隱私權限與管理方式。iCloud Private Relay 並不是選擇自訂 DNS 解析器的設定工具。

### Android 依私人 DNS 欄位完成設定

Android 9 之後支援私人 DNS（Private DNS）；選擇私人 DNS 供應商主機名稱後，可在 Wi-Fi 與行動網路使用該解析器。Google 與 Cloudflare 的官方文件均將此模式說明為 DNS over TLS 設定，但 VPN、裝置管理或服務商網路政策可能覆蓋設定。

1. 打開設定 → 網路和網際網路；部分品牌可能標示為連線或無線與網路。
2. 找到私人 DNS；有些介面會放在進階或更多連線設定裡。
3. 選擇私人 DNS 供應商主機名稱。
4. 輸入服務商官方提供的主機名稱，例如：
   - Cloudflare：`one.one.one.one`
   - Google：`dns.google`
5. 點儲存；若欄位出現無效提示，先檢查拼字、網路連線與裝置的 VPN／管理設定。
6. 開瀏覽器確認連線正常。

若儲存後出現網路可用但打不開網頁，先把私人 DNS 切回自動或關閉，等連線恢復後再檢查主機名稱與服務商狀態。公司、校園的強制 DNS 過濾或 VPN 也可能與私人 DNS 衝突。

### 想讓全家 Wi-Fi 一起換 DNS，就改路由器

上網正常時，維持自動取得 DNS 即可。只想測試一台裝置就用前面的單機設定，想替家中自動取得 DNS 的裝置一起改，再到路由器設定。

在 Windows 執行 ipconfig，查看 Wi-Fi 的預設閘道，對照機型說明確認管理網址。以管理員帳密登入後，先記下原本的設定。WAN 頁通常指定路由器查詢的上游 DNS，支援自訂 DNS 的機型還能在 [LAN 的 DHCP 設定](https://www.asus.com/tw/support/faq/1050080/)指定配給裝置的位址。

以 [Google 公共 DNS](https://developers.google.com/speed/public-dns/docs/using) 為例，在 DHCP 的主要和備用 DNS 欄分別填入 8.8.8.8 和 8.8.4.4。儲存後重連 Wi-Fi，核對裝置取得的 DNS 並開啟網站測試。若連線異常，恢復先前的設定再重連。

若要讓自有網域的 www 指向另一個主機名稱，則到網域的 DNS 代管後台設定 [CNAME 紀錄](https://www.cloudflare.com/learning/dns/dns-records/dns-cname-record/)。

## 用測試結果確認 DNS設定是否真的生效

改完後，除了確認網頁能開，還要檢查裝置實際使用的 DNS 與網域回傳紀錄。先重新連線並視系統情況清空 DNS 快取，再以可重複執行的方式驗證。

**裝置端可用的驗證方式**：

- 前往 `https://1.1.1.1/help`：Cloudflare 的[連線檢查頁](https://developers.cloudflare.com/1.1.1.1/check/)會顯示 DNS 查詢是否走向 1.1.1.1，並列出服務請求的資料中心。
- Windows 可先執行 `Get-DnsClientServerAddress` 查看各介面已設定的 DNS 位址，再執行 `Resolve-DnsName jikensitu.com` 測試預設 DNS 是否能回覆。若要直接比對指定服務，可使用 `Resolve-DnsName jikensitu.com -Server 1.1.1.1`；[Microsoft 的 Resolve-DnsName 文件](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname)說明未指定 `-Server` 時會查詢介面上的 DNS 伺服器。
- macOS/Linux 可執行 `dig jikensitu.com` 或 `nslookup jikensitu.com`。`dig` 輸出的 `SERVER` 欄位可顯示此次查詢使用的解析器；使用 `dig @1.1.1.1 jikensitu.com` 可明確指定服務測試。

**網域端的驗證方式**：

- 用 `dig` 或 `nslookup` 指定不同 DNS 查詢同一網域，例如 `dig @1.1.1.1 jikensitu.com`、`dig @8.8.8.8 jikensitu.com`，比對回傳 IP 是否符合剛設定的目標值。
- 使用 [DNS Checker](https://dnschecker.org) 這類工具，一次觀察全球多個節點的解析結果，判斷變更是否已擴散。
- 檢查 MX、TXT 紀錄可執行 `dig MX yourdomain.com`、`dig TXT yourdomain.com`，確認回傳值與後台填入內容一致；若要指定解析器，加入 `@1.1.1.1` 或其他服務位址。

裝置端與網域端都取得符合預期的結果後，才能較有把握地判定新設定已在目標範圍生效。

### 網域紀錄變更後要預留傳播時間

網域端 DNS 紀錄異動不會在全世界瞬間同步。遞迴解析器會在 TTL 期間快取既有回應，因此變更時間取決於原本的 TTL、解析器是否已取得舊回應，以及裝置或應用程式的本機快取。

- **紀錄本身的 TTL**：常見設定可見 300 秒（5 分鐘）或 86400 秒（24 小時），但可用範圍由 DNS 服務商與紀錄類型決定。TTL 越長，已快取舊值的解析器越晚重新查詢。
- **遞迴解析器的快取狀態**：在變更前已快取舊資料的解析器，通常會等原回應的剩餘 TTL 到期才再次查詢；變更後才第一次查詢的解析器則會取得新值。
- **裝置與應用程式快取**：作業系統、瀏覽器或應用程式可能另有快取。排查時可重新連線、重開應用程式，並用不同解析器的指定查詢確認權威紀錄。

實務上可採先降 TTL、再改內容、確認穩定後再拉回 TTL 的順序。舉例來說，若服務商支援，準備搬家前先把 A 紀錄 TTL 降到 300 秒；正式切換當天更新目標 IP；確認網站與郵件服務穩定後，再依需求調回 3600 秒或更長。切換期間，舊主機或舊郵件服務應維持運作直到已確認不再需要回滾；MX、SPF、DKIM 等郵件相關紀錄尤其要避免過早刪除。

切換後先依原紀錄的 TTL 觀察，逾時仍未同步時再以指定解析器、權威 DNS 與後台紀錄逐層排查，並在服務尚未穩定前保留舊紀錄與回滾方式。

## 常見問題

### DNS哪個最快

沒有所有人都適用的最快 DNS。實際體感速度會受到所在地到 DNS 節點的路徑、ISP 與解析器之間的互連品質、目標網站使用的 CDN，以及當下網路擁塞等因素影響。同一組 `8.8.8.8`，在台北的固網與偏遠地區的行動網路可能得到不同結果。可從 Cloudflare 1.1.1.1、Google 8.8.8.8、HiNet 168.95.1.1 等可查證的服務開始，在自家實際環境比較多次解析與使用結果，再決定是否固定使用；單次 ping 或一次測速站結果只能作為參考。

### 中華電信 DNS 是多少

中華電信 HiNet 的[官方 IPv6 用戶連線參考手冊](https://www.cht.com.tw/home/campaign/Hinet/download/HiNet-IPv6_User_Guide.pdf)列出固定制雙協定服務手動設定的 IPv4 位址為 `168.95.1.1` 與 `168.95.192.1`，IPv6 位址為 `2001:b000:168::1` 與 `2001:b000:168::2`。企業專線與不同方案可能有專屬設定，使用前應以中華電信最新公告或客服回覆核對。這組位址用於裝置端解析器設定，不應填入網域註冊商後台的 A 或 MX 紀錄欄位。

### 手機 DNS 怎麼設定

iOS 與 Android 的設定路徑不同，操作前都建議先記下原本的值。

- **iPhone／iPad**：到設定 → Wi-Fi → 點目前 Wi-Fi 的 ⓘ → 設定 DNS → 手動，加入 DNS 伺服器的 IP 位址後儲存。這個設定只套用在該 Wi-Fi。
- **Android 9 以上**：到設定 → 網路和網際網路 → 私人 DNS → 私人 DNS 供應商主機名稱，輸入服務商官方的主機名稱，例如 Cloudflare 的 `one.one.one.one` 或 Google 的 `dns.google` 後儲存；私人 DNS 通常會套用到 Wi-Fi 與行動網路，但 VPN 或裝置管理政策可能覆蓋它。

若儲存後手機無法上網或部分 App 無法登入，先把 DNS 切回自動或關閉私人 DNS，確認恢復連線後再檢查輸入格式、VPN 與服務商狀態。

### 1.1.1.1 DNS 安全嗎

Cloudflare 的[官方 Public Resolver 隱私文件](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)說明，1.1.1.1 支援加密 DNS 傳輸，且承諾不出售或以 Public Resolver 使用者個資投放廣告；有限的交易與除錯日誌在 25 小時內刪除。這些條件可降低 DNS 查詢在傳輸與資料保留上的風險，但 DNS 服務本身無法取代作業系統更新、應用程式修補、帳號多因素驗證、防釣魚意識與瀏覽器安全設定。採用前仍要依個人或組織的合規、隱私偏好與網路環境評估。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare DNS record types](https://developers.cloudflare.com/dns/manage-dns-records/reference/dns-record-types/)：驗證 A、AAAA、MX、TXT、NS 與 TTL 的用途。
- [Google Public DNS：Get Started](https://developers.google.com/speed/public-dns/docs/using)：驗證 Google Public DNS 位址、iOS／Android 設定與 DNS64 說明。
- [Google Public DNS：DNS-over-TLS](https://developers.google.com/speed/public-dns/docs/dns-over-tls)：驗證 `dns.google` 與嚴格 DoT 設定條件。
- [Cloudflare 1.1.1.1 Public DNS Resolver privacy](https://developers.cloudflare.com/1.1.1.1/privacy/public-dns-resolver/)：驗證 Cloudflare 隱私承諾與 25 小時日誌刪除政策。
- [Cloudflare：Android 設定 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/setup/android/)：驗證 Android 9 以上 Private DNS、主機名稱與網路範圍。
- [Cloudflare：iOS 設定 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/setup/ios/)：驗證 iOS 手動 DNS 僅套用於目前 Wi-Fi，及行動網路限制。
- [Cloudflare：驗證 1.1.1.1 連線](https://developers.cloudflare.com/1.1.1.1/check/)：驗證 `https://1.1.1.1/help` 的用途。
- [Microsoft：Windows 基本網路設定](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows)：驗證 Windows 10／11 手動 DNS 與 Windows 11 DoH 選項。
- [Microsoft：Resolve-DnsName](https://learn.microsoft.com/en-us/powershell/module/dnsclient/resolve-dnsname)：驗證 PowerShell DNS 查詢與 `-Server` 參數。
- [中華電信 HiNet IPv6 用戶連線參考手冊](https://www.cht.com.tw/home/campaign/Hinet/download/HiNet-IPv6_User_Guide.pdf)：驗證 HiNet 固定制雙協定服務的 DNS 位址與前置條件。
