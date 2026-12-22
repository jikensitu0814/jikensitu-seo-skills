# Cloudflare錯誤怎麼處理？先判斷原因再依序排除

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-errors/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

打開網站時跳出 Cloudflare 的錯誤頁面，常見的有「Error 521」、「502 Bad Gateway」，或是一直卡在「確認您是人類」的驗證畫面。很多人第一個反應是狂按重新整理，或馬上去改 DNS、重設路由器。Cloudflare 是提供 CDN（內容傳遞網路）、DNS 與網站防護的服務商，很多網站的流量都會先經過它，再轉到網站自己的主機。所以看到 Cloudflare 的錯誤畫面時，問題可能出在你的連線、網站主機，或 Cloudflare 本身，三種情況的處理人和做法都不一樣。

下面依照「先自救、再判斷、最後決定要不要等」的順序整理，一般使用者和網站管理者都能照著排查。

## 看到 Cloudflare錯誤時先做這 3 個動作

遇到錯誤頁面時，先從最不會改壞東西、最快能驗證的動作開始。以下三個動作請照順序做，每做完一步就重新整理一次頁面，確認有沒有恢復，再決定要不要做下一步。

1. **清除該網站的 Cookie 與快取**

Cookie 是網站存在瀏覽器裡的小型紀錄，Cloudflare 驗證通過後會寫入一個叫 `cf_clearance` 的 Cookie。如果這筆紀錄損毀或過期，就可能一直重複驗證。建議只清除出問題網站的資料，例如在 Chrome 點網址列左側的圖示，進入「網站設定」後清除資料，其他網站的登入狀態就不會一起被清掉。
**確認方式**：清完後按 `Ctrl + Shift + R`（Mac 是 `Cmd + Shift + R`）強制重新整理。能正常進入頁面，或驗證畫面只出現一次就放行，代表問題已經解決。

1. **暫停 VPN、Proxy 與隱私類擴充功能**

VPN 和公司或學校的 Proxy 常常很多人共用同一組 IP，Cloudflare 判斷這組 IP 的風險偏高時，就會一直要求驗證，甚至直接擋下連線。廣告攔截、防追蹤這類擴充功能也可能擋掉驗證用的腳本。Cloudflare 官方的排錯文件也建議先暫時停用這些工具，並把瀏覽器更新到最新穩定版。
**確認方式**：關掉 VPN 或擴充功能後，開一個無痕視窗（預設不載入大多數擴充功能）再開一次網站。無痕視窗能開、原本的視窗不能開，問題大多出在擴充功能或舊的 Cookie。

1. **切換 Wi-Fi 或行動網路後重新整理**

上面兩步都沒用的話，把手機從 Wi-Fi 切到 4G/5G，或讓電腦改連手機熱點。換網路等於換一組 IP 和 DNS 解析路徑，可以直接看出問題是否跟目前的網路環境有關。
**確認方式**：換網路後能正常開啟，就是原本的網路（路由器、公司防火牆、電信商 DNS）有狀況，可以先用能連的網路，再回頭處理原本的網路設備。

資料來源：[Cloudflare Challenges 排錯說明](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/)

### 先確認是單一網站故障還是多個服務都無法開啟

三個動作做完還是打不開，先別急著改電腦或路由器設定，花一兩分鐘確認影響範圍。這一步決定了接下來該自己處理，還是交給網站方或 Cloudflare。

可以用下面的交叉測試表判斷：

| 測試方式 | 結果 | 可能的判斷 |
| --- | --- | --- |
| 同一個網路開其他常用網站（例如 Google、新聞網站） | 其他網站正常，只有這個網站錯誤 | 多半是該網站的主機或設定有問題 |
| 同一個網路開多個使用 Cloudflare 的服務 | 好幾個不相關的服務同時跳錯誤頁 | 可能是 Cloudflare 平台層級的異常 |
| 換成行動網路開同一個網站 | 行動網路正常、Wi-Fi 不正常 | 問題在原本的網路環境 |
| 請不同地區或不同電信的朋友幫忙開 | 大家都打不開 | 跟你的裝置無關，不必再調整自己的設定 |

實務上常見的狀況是：使用者還沒確認範圍，就先改 DNS、重設網卡、重灌瀏覽器，結果問題其實出在網站那一端，白忙一場之外，還可能把原本正常的網路設定改亂，之後要還原反而更麻煩。只要交叉測試顯示「換網路、換裝置都一樣」，就可以停下手邊的設定調整，改看錯誤訊息判斷該由誰處理。

## 用錯誤訊息判斷 Cloudflare錯誤該由誰處理

簡單來說，Cloudflare 錯誤可以分成三類：**讀者端連線問題**、**網站來源伺服器異常**、**Cloudflare 大規模服務中斷**。一般使用者能處理的只有第一類，後兩類多半只能等網站管理者或 Cloudflare 官方修好。

Cloudflare 的錯誤頁面通常會畫出一條「瀏覽器 → Cloudflare → 主機（Host）」的連線示意，並在出錯的那一段標上紅色叉號，這是最直接的判斷線索。

| 類型 | 常見畫面或代碼 | 錯誤頁示意 | 誰來處理 | 讀者可以做什麼 |
| --- | --- | --- | --- | --- |
| 讀者端連線問題 | 反覆驗證、瀏覽器顯示連線不安全 | 瀏覽器那段異常，或只有你打不開 | 讀者自己 | 清 Cookie、關 VPN、換網路、校正裝置時間 |
| 網站安全規則拒絕 | 1020 存取被拒 | 請求被網站設定的安全規則擋下 | 網站管理者；讀者可先排除 VPN、擴充功能與異常網路 | 若仍無法開啟，提供 Ray ID 與發生時間給網站方 |
| 來源伺服器異常 | 521、522、523、524、525、526、502 | Cloudflare 正常、Host 那段打叉 | 網站管理者或主機商 | 稍後再試，或通知網站客服 |
| Cloudflare 服務中斷 | 大量網站同時出現 500、502 等 5xx 錯誤 | Cloudflare 那段異常，多個網站同時出錯 | Cloudflare 官方 | 保留畫面，等待官方更新 |

5xx 是 HTTP 狀態碼的一類，代表伺服器端出錯；4xx 則通常代表請求本身被拒絕或找不到資源。如果你是網站經營者，這張表也能幫你判斷該先看主機還是先看 Cloudflare 後台。從 SEO 角度來看，5xx 錯誤如果持續太久，Google 會降低檢索頻率，網址也可能暫時從索引中掉出去，所以網站方要盡快排除。

資料來源：[Cloudflare 5xx 錯誤說明](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/)、[Google 搜尋中心：HTTP 狀態碼對 Google 搜尋的影響](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

### 出現 5xx 或 521 時網站管理者要檢查什麼

Error 521 的意思是 Cloudflare 連不上你的來源伺服器（Origin，也就是網站實際放置的主機），常見原因有兩個：主機上的網站服務停了，或主機的安全設定擋掉了 Cloudflare 的連線。建議網站管理者依照下面的順序檢查，**每做完一項就重新測一次網站回應**，確認問題解決了沒，不要一次改好幾個地方。

1. **確認來源伺服器是否正常運作**

登入主機，確認 Nginx、Apache 等網頁服務有在執行（例如用 `systemctl status nginx` 查看狀態），並檢查錯誤日誌裡有沒有程式崩潰、記憶體不足或磁碟已滿的紀錄。
**重新測試**：在主機上執行 `curl -I http://localhost`，或從外部繞過 Cloudflare 直接連主機 IP，看能不能拿到 200 或 301 這類正常回應。

1. **確認防火牆沒有擋到 Cloudflare IP**

Cloudflare 會用自己的 IP 範圍連到你的主機。如果防火牆、iptables、主機商的安全群組，或 Fail2ban 這類防暴力破解工具把這些 IP 當成異常流量封鎖，就會出現 521。Cloudflare 官方建議把它公布的所有 IP 範圍加入允許清單。
**重新測試**：放行後清除 Cloudflare 快取，再開一次網站，並檢查防火牆日誌裡還有沒有 Cloudflare IP 被拒絕的紀錄。

1. **確認連接埠 443 能建立連線**

SSL/TLS 模式設成 Full 或 Full (Strict) 時，Cloudflare 會透過 443 連接埠用 HTTPS 連到主機；Flexible 模式則走 80 連接埠。主機沒開 443、沒裝憑證，或網頁服務沒有監聽 443，連線都會失敗。
**重新測試**：在外部電腦執行 `curl -vk --resolve 你的網域:443:你的主機IP https://你的網域/`，確認 TLS 握手成功並拿到正常回應。

三項都正常，錯誤卻還在的話，把錯誤發生時間、錯誤頁底部的 Ray ID（Cloudflare 每次請求的追蹤編號）和主機日誌一起交給主機商，對方會比較快找到原因。

資料來源：[Cloudflare Error 521 排錯文件](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-521/)、[Cloudflare IP 範圍](https://www.cloudflare.com/ips/)

### 連線警告不一定是 Cloudflare 當機

瀏覽器顯示「你的連線不是私人連線」這類警告時，通常是 SSL/TLS 憑證或加密設定出了問題，跟 Cloudflare 有沒有當機沒什麼關係。SSL 憑證是網站用來證明身分、替連線加密的數位證書。處理前請先查看網站實際的憑證資訊：在 Chrome 點網址列左側圖示，選「連線安全」→「憑證有效」，就能看到簽發者、有效期限和涵蓋的網域名稱；管理者也可以用 `openssl s_client -connect 網域:443 -servername 網域` 直接讀取伺服器送出的憑證。

| 錯誤情況 | 常見瀏覽器訊息 | 應檢查的項目 |
| --- | --- | --- |
| 憑證不受信任 | `NET::ERR_CERT_AUTHORITY_INVALID` | 檢查憑證簽發者是否為受信任的憑證機構、中繼憑證是否完整安裝 |
| 憑證過期 | `NET::ERR_CERT_DATE_INVALID` | 先看**裝置時間**是否正確；時間正常就檢查憑證的到期日，由管理者續約 |
| TLS 版本不相容 | `ERR_SSL_VERSION_OR_CIPHER_MISMATCH` | 讀者更新瀏覽器或作業系統；管理者檢查主機與 Cloudflare 的最低 TLS 版本設定 |
| 網域名稱不符 | `NET::ERR_CERT_COMMON_NAME_INVALID` | 讀者確認**網址**有沒有打錯；管理者確認憑證涵蓋該子網域，例如 `a.b.example.com` 這種第二層子網域通常不在免費通用憑證範圍內 |
| 未使用 SNI | 舊瀏覽器顯示連線不安全 | SNI 是讓同一台主機依網域名稱送出對應憑證的機制，讀者要更新瀏覽器，管理者檢查**主機設定**是否正確對應網域 |

如果讀者端的時間正確、網址無誤、瀏覽器也是新版，警告卻還在，問題大多在網站端的憑證設定。網站管理者要特別留意 Cloudflare 的 525（SSL 握手失敗）和 526（來源憑證無效），這兩個代碼表示 Cloudflare 到主機這一段的憑證有問題，要去主機上更新或重新安裝憑證。

資料來源：[Cloudflare 一般 SSL 錯誤排錯](https://developers.cloudflare.com/ssl/troubleshooting/general-ssl-errors/)

## 先查狀態再決定是否等待修復

如果交叉測試發現好幾個不相關的服務同時打不開，錯誤頁也顯示 Cloudflare 那一段異常，這時可以先查 [Cloudflare 官方狀態頁](https://www.cloudflarestatus.com/)，再看你要開的網站有沒有在官方社群或公告發出服務異常通知。

狀態頁會列出目前正在處理的事件、受影響的服務（例如 CDN、DNS、WAF、Workers）和最新進度。確認是平台級事件後，可以這樣處理：

- **一般使用者**：記下錯誤發生的時間，截圖保留錯誤頁（包含底部的 Ray ID），然後等官方更新，不需要一直重新整理或更改裝置設定。
- **網站管理者**：同樣保留錯誤時間與畫面，暫停不必要的設定變更，例如修改 DNS、更換憑證、調整防火牆規則；需要的話，在網站社群或客服管道發一則簡短公告，說明服務暫時受到外部平台影響。
- **有 SEO 考量的網站**：事件結束後，到 Google Search Console（GSC，Google 提供的網站搜尋表現與索引管理工具）的「檢索統計資料」看有沒有伺服器錯誤暴增，確認檢索量有沒有回到正常水準。

以 2025 年 11 月 18 日的事件為例，Cloudflare 從 UTC 11:20 開始出現大範圍 5xx 錯誤，14:30 恢復核心流量，17:06 才完全排除。這段期間大量網站的訪客都看到錯誤頁，個別網站管理者自己再怎麼調整也無法排除。

資料來源：[Cloudflare Status](https://www.cloudflarestatus.com/)、[Cloudflare Blog：2025 年 11 月 18 日服務中斷說明](https://blog.cloudflare.com/18-november-2025-outage/)

### 為什麼不要看到錯誤就立刻改 DNS 或重設整個網站

處理順序可以依照三個判斷依據排定：

| 判斷依據 | 要問的問題 | 影響處理方式 |
| --- | --- | --- |
| 影響範圍 | 只有我的網站，還是很多網站一起出錯？ | 單一網站才需要動自己的設定 |
| 錯誤類型 | 錯誤頁指出的是 Host 那段，還是 Cloudflare 那段？ | Host 異常查主機；Cloudflare 異常先查狀態頁 |
| 發生時間 | 錯誤開始前，自己有沒有改過設定？ | 有改動就先還原那一項；沒有改動就優先懷疑外部因素 |

如果問題來自外部服務或 Cloudflare 的核心代理（負責接收並轉送所有網站流量的核心程式），在這時候修改 DNS、重新簽發憑證或放寬安全規則，通常解決不了問題，還可能帶出新的風險：

- **改 DNS**：把橘色雲朵（代理模式）關掉，或把網域指到別處，DNS 生效需要時間，Cloudflare 恢復後還要再改回來，中間可能出現部分訪客連得到、部分連不到的混亂狀況，同時也會暴露主機的真實 IP，增加直接遭受攻擊的機會。
- **重設憑證或 SSL 模式**：把 Full (Strict) 改成 Flexible，平台恢復後可能變成加密不完整，甚至產生重新導向迴圈。
- **放寬 WAF 或防火牆規則**：為了排錯暫時關掉防護，事後很容易忘記開回來。
- **一次改好幾處**：服務恢復時，你分不清是哪個動作生效，也不容易還原到原本的設定。

建議可以從「有沒有在錯誤發生前改過東西」開始回想。有改過，就只還原那一項；沒改過，就先查狀態頁、看主機日誌，範圍確定後再動手。做任何變更前，先匯出 DNS 記錄並截圖目前的 SSL/TLS 與安全規則設定，萬一需要還原也有依據。

## 常見問題

### 如何解決 Cloudflare錯誤？

先判斷自己屬於哪一種情境，再做對應的第一個動作：

| 情境 | 第一個動作 | 怎麼確認完成 |
| --- | --- | --- |
| 只有自己打不開（讀者端） | 清除該網站 Cookie、關閉 VPN，或換成行動網路 | 用無痕視窗或換網路後能正常開啟 |
| 只有某個網站打不開 | 網站管理者檢查主機狀態、防火牆與 443 連接埠 | `curl` 從外部測試拿到正常回應，網站恢復顯示 |
| 多個服務同時異常 | 查看 Cloudflare 狀態頁與服務公告 | 狀態頁顯示事件已解決，網站能正常載入 |

### 為什麼 Cloudflare 無法驗證？

驗證一直失敗，常見原因有這幾種：瀏覽器快取或 Cookie 損毀，導致通過紀錄存不下來；VPN 或 Proxy 的 IP 風險分數偏高；網路不穩，驗證腳本載入不完整；擴充功能擋掉 JavaScript。清快取、關 VPN、換網路後就能通過，屬於讀者端問題，自己處理即可。如果驗證頁之後接著出現憑證不受信任或網域名稱不符的警告，而且換裝置、換網路都一樣，就是網站的 SSL 憑證或名稱設定有問題，需要網站管理者處理。

資料來源：[Cloudflare Challenges 排錯說明](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/)

### Cloudflare 為什麼當機？

大規模異常的原因不一定跟網路攻擊有關，內部組態變更、資料處理錯誤或代理程式缺陷都可能引發全球性中斷。以 2025 年 11 月 18 日的事件來說，Cloudflare 一開始懷疑是 DDoS 攻擊，事後查明是一次資料庫權限變更，讓 Bot Management 使用的特徵設定檔出現重複資料、檔案大小變成兩倍，超過核心代理程式預設的 200 項上限，導致程式崩潰並回傳 5xx 錯誤。Cloudflare 也明確表示，這次事件與任何網路攻擊或惡意行為無關。實際原因應以 Cloudflare 官方部落格發布的事件報告為準，不要只看社群上的推測。

資料來源：[Cloudflare Blog：2025 年 11 月 18 日服務中斷說明](https://blog.cloudflare.com/18-november-2025-outage/)、[Cloudflare Blog：Outage 標籤文章](https://blog.cloudflare.com/tag/outage/)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare Challenges 排錯說明](https://developers.cloudflare.com/cloudflare-challenges/troubleshooting/)：驗證重複驗證的常見原因與讀者端排除方式。
- [Cloudflare Error 521 排錯文件](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-521/)：驗證來源伺服器、Cloudflare IP 放行與 SSL/TLS 連接埠檢查。
- [Cloudflare 一般 SSL 錯誤排錯](https://developers.cloudflare.com/ssl/troubleshooting/general-ssl-errors/)：驗證 SSL/TLS 憑證與連線異常的排查方向。
- [Google：HTTP 狀態碼對檢索的影響](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)：驗證持續性 5xx 對 Google 檢索與索引的影響。
- [Cloudflare：2025 年 11 月 18 日服務中斷報告](https://blog.cloudflare.com/18-november-2025-outage/)：驗證事件時間軸、成因與修復資訊。
