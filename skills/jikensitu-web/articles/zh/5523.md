# Cloudflare 522 是什麼？從來源站連線逾時找到修復方向

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-522/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站掛上 Cloudflare 後，即使流量、DNS 與部署都沒有明顯變動，前台仍可能突然顯示 `Error 522 Connection timed out`。錯誤頁由 Cloudflare 產生，但排查重點通常在 Cloudflare 與來源站之間的連線：若拖延處理，Googlebot 可能降低抓取速度，使用者也無法正常瀏覽。先辨識錯誤訊號，再依來源站、阻擋規則與網路設定的順序檢查，能避免在不相關的設定上反覆嘗試。

## Cloudflare 522 代表什麼狀況

522 是 Cloudflare 的來源站連線逾時錯誤。Cloudflare 官方列出兩種觸發情境：送出 SYN 後 19 秒內未收到來源站的 SYN+ACK，或 TCP 連線建立後 90 秒內未收到來源站對資源請求的 ACK（[Cloudflare Error 522 文件](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/)）。

白話來說，訪客已經連到 Cloudflare，Cloudflare 也已嘗試把請求送往來源伺服器（origin server，也就是真正執行網站程式與資料的主機），但來源站沒有在時限內回應。排查範圍應放在 Cloudflare 邊緣節點到來源主機的路徑，包括主機資源、Web 服務、防火牆、來源 IP 設定與網路封包遺失。

錯誤頁帶有 Cloudflare 標誌，不足以判定 Cloudflare 本身故障；522 是來源連線問題的訊號。常見原因包括主機 CPU 或記憶體耗盡、PHP-FPM 工作程序卡住、防火牆封鎖 Cloudflare IP、Cloudflare DNS 中的來源 IP 已過期，或來源站側發生封包遺失。

順帶釐清相鄰錯誤碼，有助於快速縮小排查方向：

| 錯誤碼 | 訊號意義 | 典型情境 |
| --- | --- | --- |
| 521 | 來源站拒絕連線 | Web 服務停止、連接埠關閉，或防火牆明確拒絕連線 |
| 522 | Cloudflare 與來源站的連線逾時 | 主機過載、封包被靜默丟棄，或 Cloudflare IP 被封鎖 |
| 523 | 來源站無法到達 | 來源 IP 改變但 DNS 未更新，或 Cloudflare 到來源站的網路不可達 |
| 524 | TCP 已連線，但來源站未在 Proxy Read Timeout 前回傳 HTTP 回應 | 程式或資料庫查詢過久、同步執行長任務 |

Cloudflare 的 [52x 狀態碼說明](https://developers.cloudflare.com/analytics/account-and-zone-analytics/status-codes/) 將 521、522、523 與 524 都歸為來源連線問題，但各自代表的連線階段不同。先分清訊號，才能把慢查詢、防火牆與 DNS 問題分到正確的處理路徑。

## 先用錯誤發生位置安排排查順序

排查 522 時，依來源站、連線阻擋、網路與名稱解析三層由近到遠檢查。先確認來源站能否回應，再核對連線是否被規則攔下，最後才調整 DNS、路由或 KeepAlive 設定。這個順序讓每個觀察結果都能縮小範圍，避免同時改 Nginx、防火牆與 DNS 後無法回推根因。

排查開始前，記錄錯誤發生時間（含時區）、完整 URL，以及問題是全站或特定路徑才出現。Cloudflare 的 Analytics 可依 5xx 狀態碼檢視流量；[Origin Analytics](https://developers.cloudflare.com/analytics/account-and-zone-analytics/origin-analytics/) 也可用來觀察來源端 TCP 失敗率與高失敗率端點。這些紀錄可用於後續比對，也能在向主機商回報時提供可重現的線索。

### 檢查來源伺服器是否過載或無法接受連線

第一層要回答的問題很直接：繞過 Cloudflare 後，來源主機是否仍能正常回應。

可從外部對來源 IP 測試，但測試主機必須能連到來源站，且來源站的防火牆規則可能只允許 Cloudflare IP。若環境允許，依序執行下列檢查：

1. 使用 `curl -I --resolve yourdomain.com:443:來源IP https://yourdomain.com` 指定來源 IP 發送 HTTPS 請求；確認回應符合網站原本設計，例如正常的 2xx 或預期轉址。
2. 用 `nc -vz 來源IP 443` 或系統現有的連接埠測試工具，確認 TCP 443 是否接受連線。
3. 若外部無法連入，登入主機後用 `curl -I http://127.0.0.1` 測試本機 Web 服務；若站點只提供 HTTPS，改用實際的本機 upstream 或虛擬主機設定測試。

外部連不上、本機卻正常時，Web 服務仍在運作，應優先查防火牆、負載平衡器或網路路徑。本機也無法回應時，則先處理 Web 服務、應用程式或主機資源。

確認問題落在主機端後，接著檢查資源與服務狀態：

- **CPU 與記憶體**：用 `top` 或 `htop` 檢視程序、load average 與可用記憶體，並以主機平常基線判斷是否異常；load average 也包含等待 I/O 的工作，不能只用 CPU 核心數下結論。以 `dmesg -T | grep -i oom` 查是否發生 OOM Killer。
- **Web 服務狀態**：用 `systemctl status nginx`、`systemctl status apache2` 或發行版實際服務名稱確認服務是否為 `active (running)`；PHP 網站也要檢查實際版本的 PHP-FPM 服務。
- **連線數與工作程序**：用 `ss -s` 看連線概況，必要時以 `ss -ant` 檢視大量 `SYN-RECV` 是否持續堆積。PHP-FPM 若已啟用 `pm.status_path`，可觀察 active processes 是否長時間貼近 `pm.max_children`。
- **磁碟空間**：執行 `df -h` 與 `df -i`。磁碟或 inode 耗盡可能讓服務無法寫入暫存檔與日誌，進而影響回應。
- **維護與批次工作**：向主機商確認維護或硬體遷移，也核對是否剛執行大型備份、資料庫最佳化或批次匯入。

`/var/log/nginx/error.log` 的 `worker_connections are not enough`、`upstream timed out`，或 PHP-FPM 日誌中的 `server reached pm.max_children setting`，都值得與錯誤時間交叉比對。恢復判斷不要只靠前台能開啟：在一段可代表平常流量的觀察期內，確認外部請求穩定、資源回到既有基線，並且錯誤日誌不再新增相同逾時紀錄。

### 檢查防火牆與 Cloudflare IP 是否被阻擋

本機回應正常、外部卻無法連線時，第二層是確認來源站前方是否攔下 Cloudflare 的請求。

常見攔截點包括伺服器上的 iptables、nftables、firewalld 或 ufw，主機商的機房防火牆與 DDoS 防護，以及 fail2ban、CSF 等自動封鎖機制。啟用 HTTP Proxy 的網域，來源站看到的是 Cloudflare IP 而非各訪客 IP；大量請求集中在少數 Cloudflare IP 時，過度嚴格的速率限制或自動封鎖可能誤判。因此 Cloudflare 明確建議在來源端允許其完整 IP 範圍（[Cloudflare IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)）。

檢查步驟如下：

1. 查看目前的封鎖與速率限制規則。例如 iptables 可用 `iptables -L -n`，CSF 可用 `csf -g 該IP`，fail2ban 則以 `fail2ban-client status` 和各 jail 狀態檢查 banned IP。
2. 將命中的 IP 與 [Cloudflare 官方 IP 清單](https://www.cloudflare.com/ips/) 比對，並確認允許規則同時涵蓋 IPv4 與 IPv6。不要沿用舊文件複製的靜態清單。
3. 在 Web 伺服器與應用程式設定可信代理來源，才讀取 `CF-Connecting-IP` 還原訪客 IP。Nginx 可使用 `ngx_http_realip_module`、將 `set_real_ip_from` 限為 Cloudflare IP 範圍，並設定 `real_ip_header CF-Connecting-IP`；完整方式可參考 [Cloudflare 的原始訪客 IP 還原文件](https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/)。

處理時應以官方 IP 清單與既有規則逐條核對。若要測試某條規則是否為根因，只針對該規則做短時間、可還原的變更，並預先準備已驗證的還原方式；直接停用整套防火牆會把主機暴露在公開網路，也無法留下可用的根因證據。

若來源站只服務 Cloudflare 代理流量，可在來源端只允許 Cloudflare IP 與其他必要的可信來源，以降低來源 IP 外洩後被直接繞過的風險。Cloudflare 的來源端設定指南也建議封鎖非 Cloudflare、非信任來源的 HTTP/HTTPS 流量；實作前要先列入監控、部署與管理所需的例外 IP，避免把自己鎖在站外。

### 檢查 DNS、網路路由與 KeepAlive 設定

第三層屬於設定與網路層，應在前兩層沒有發現問題時再檢查。DNS、路由與 KeepAlive 各有明確觸發條件，符合情境才處理。

**什麼時候該查 DNS**：剛換主機、更換來源 IP、網站搬家，或 Cloudflare 控制台中的 DNS 記錄與主機商提供的來源 IP 不一致時。橘雲代理的公開 DNS 查詢通常回傳 Cloudflare 的 Anycast IP，不能用 `dig yourdomain.com @1.1.1.1` 的結果與來源 IP 比對。應在 Cloudflare DNS 控制台核對該記錄的目標值，再向主機商或主機網路設定確認目前對外的來源 IP。Cloudflare 官方把「DNS App 中的來源 IP 與主機商目前配置的來源 IP 不一致」列為 522 常見原因。

**什麼時候該查路由**：全站間歇性出現 522、主機資源正常、防火牆已確認未封鎖，且錯誤集中在特定時段時。Cloudflare 建議從來源主機向錯誤發生前曾連入的 Cloudflare IP 執行 MTR 或 traceroute；可先從來源站 access log 取得該 IP，再執行例如 `mtr -rwc 100 <Cloudflare_IP>`。若終點也有持續性封包遺失，將報告連同錯誤時間交給主機商；單一中繼節點的 ICMP 遺失、終點卻正常，通常只是該節點限制 ICMP 回應。

**什麼時候該查 KeepAlive**：來源站前方有自架負載平衡器、反向代理，或曾停用 HTTP keep-alive 的環境。Cloudflare 會重複使用到來源站的 TCP 連線，官方要求來源站保持 HTTP keep-alive 啟用（[Cloudflare connection limits](https://developers.cloudflare.com/fundamentals/reference/connection-limits/)）。Nginx 可檢查 `keepalive_timeout`；Apache 可檢查 `KeepAlive On` 與 `KeepAliveTimeout`。數值應配合目前的反向代理、應用程式與資源限制評估，避免直接套用其他主機的範例值。

修改設定時遵守三個原則：

1. 在改動前備份設定檔並記錄原始值，例如 `cp /etc/nginx/nginx.conf /etc/nginx/nginx.conf.bak-0913`。
2. 改動後先執行語法檢查，再重載服務；Nginx 可用 `nginx -t` 後再執行 `systemctl reload nginx`。
3. 用日誌與直接連線驗證，而非只看前台。重載後觀察錯誤日誌，同時以 `curl --resolve` 測試來源站；若更新 DNS，則依 TTL 與實際解析狀態拉長觀察時間。

一次只改一個設定，完成觀察後再決定是否進入下一層。這樣即使網站恢復，也能辨別真正有效的修正。

## 522 修好後仍要避免的三個誤判

網站恢復不代表根因已經排除。522 的觸發條件可能在流量下降後自行緩解，讓剛執行的動作看似有效。以下情境容易讓同一問題再次發生。

### 只重啟服務就結案

`systemctl restart nginx` 或重開主機通常會清除卡住的連線與工作程序，522 因而暫時消失；記憶體洩漏、慢查詢、外掛迴圈或排程衝突仍可能存在。重啟後應回頭擷取重啟前的日誌，例如用 `journalctl --since "2026-09-13 14:00" --until "2026-09-13 15:00"` 搭配 Nginx error log 與資料庫 slow query log，找出最早出現的異常紀錄。將重啟時間記入工單或事件紀錄，日後才能比較是否出現固定間隔。

後續處理可依日誌結果選擇：

- PHP-FPM 工作程序耗盡時，檢查每個程序的實際記憶體用量，再調整 `pm.max_children` 與主機容量。
- 慢查詢造成資料庫壅塞時，針對查詢計畫、索引與應用程式邏輯處理。
- 暫時找不到原因時，建立主機資源、Web 服務狀態與外部連線的監控告警，保存下一次事件的現場資料。

### 為了快速恢復而過度放寬防火牆

清空 iptables 或停用 fail2ban 可能讓網站恢復，卻會留下長期安全風險。診斷時應縮小範圍：先停用最可疑的單一機制並觀察，再針對 Cloudflare IP 區段暫時插入允許規則；變更前備份規則，並以主機既有排程或維運程序安排自動還原。測試結束後，改為依 [Cloudflare 官方 IP 清單](https://www.cloudflare.com/ips/) 維護精確允許規則，並讓其他防護持續運作。

每次調整都記錄日期、規則、原因與還原方式。這些紀錄比「曾經把防火牆關掉就好了」更能協助下一次故障定位。

### 忽略流量尖峰的關聯性

522 若發生在電子報寄出、廣告啟動、每日備份或內容被大量分享的時段，應檢查來源容量與同時請求量。把 Cloudflare Analytics 的請求量曲線、主機 CPU／記憶體監控與 GA4 即時使用者數放在同一時間軸上比較，可以找到值得進一步驗證的關聯；GA4 無法完整代表爬蟲或所有非 JavaScript 請求，因此仍要以來源日誌與 Cloudflare 資料交叉確認。

確認尖峰造成來源端飽和後，再依瓶頸處理：調整 PHP-FPM 工作程序與主機容量、提高適合快取頁面的 Cloudflare 快取命中率，或對異常機器人流量設計速率限制。實際變更前先量測目前負載與回應時間，才能避免容量調整反而造成記憶體不足。

建議維護一份簡短事件紀錄，每次 522 都填入：

- 發生時間與持續長度。
- 影響範圍，例如全站或特定路徑。
- 當下的主機資源與來源日誌摘要。
- 已採取的動作與觀察到的恢復條件。

累積數次事件後，重複模式通常會逐漸浮現，也可作為與主機商討論升級或路由排查的依據。

SEO 層面也要一併收尾。Google 將網路逾時與連線重設視為與 5xx 類似的可用性問題，會降低抓取速度；持續的可用性問題也可能影響既有索引頁（[Google 的網路與 DNS 錯誤說明](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)）。事件結束後，在 Search Console 的「網頁索引」與「檢索統計資料」檢視可用性、主機狀態與抓取趨勢；Google 也建議用 URL 檢查工具測試個別重要 URL（[Google Search crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)）。對已修復且重要的新頁面，可視情況重新要求建立索引，但這不保證立即收錄。

## 常見問題

### Cloudflare 522 是 Cloudflare 當機嗎

通常不是。522 代表 Cloudflare 無法在時限內與來源站完成所需通訊，因此第一順位應檢查來源站負載、Web 服務與 Cloudflare IP 是否被封鎖。

若來源站指標正常、從合適的外部位置直連來源站也正常，且同一地區或多個站點在同一時段出現問題，再查看 [Cloudflare System Status](https://www.cloudflarestatus.com/) 是否有相關事件。若懷疑 Cloudflare 到機房之間的路由問題，準備來源主機到曾連入之 Cloudflare IP 的 MTR 報告，並同時向 Cloudflare 與主機商提供錯誤時間與日誌。

### 重啟主機後 522 消失，還需要處理嗎

需要。重啟會清除異常狀態，卻不會自動移除造成異常的根因。重啟後應完成下列三項檢查：

1. 回看重啟前的資源紀錄，確認 CPU、記憶體與磁碟空間是否異常，並檢查 OOM 事件。
2. 檢視重啟前一小時的 Web 服務錯誤日誌與資料庫慢查詢日誌，找出最早出現的異常訊息。
3. 對照同時段的流量、爬蟲抓取與排程工作，判斷是否有共同觸發條件。

日誌若顯示 PHP-FPM 耗盡，依程序記憶體用量與可用 RAM 調整容量；慢查詢拖垮資料庫時，處理該查詢與索引。尚未找到具體原因時，至少保留監控與告警，讓下一次事件有足夠的現場證據可分析。

### 可以先把防火牆關掉測試嗎

可以作為受控診斷手段，但必須限定範圍與時間，不能作為正式解法。

較安全的順序如下：

1. 先暫停最可疑的單一機制，例如 fail2ban 的某個 jail，並在短時間內觀察結果。
2. 未改善時，再針對 Cloudflare IP 區段暫時加入允許規則，不要清空完整規則表。
3. 變更前備份規則並設定可靠的自動還原；測試後依官方 IP 清單建立精確規則，同時保留其他防護。

當次事件處理完畢後，把排查順序整理到維運文件，並為主機資源、Web 服務狀態與外部連線設定基本監控。下次 522 出現時，就能依事件證據逐層定位，而不是重新從頭嘗試。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare：Error 522](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/)：驗證 522 的觸發時限、常見原因與 MTR 查核方向。
- [Cloudflare：Connection limits](https://developers.cloudflare.com/fundamentals/reference/connection-limits/)：驗證 Cloudflare 到來源站的 TCP 與 HTTP keep-alive 限制。
- [Cloudflare：IP addresses](https://developers.cloudflare.com/fundamentals/concepts/cloudflare-ip-addresses/)：驗證來源站允許 Cloudflare IP 與限制非信任來源的作法。
- [Cloudflare：Restoring original visitor IPs](https://developers.cloudflare.com/support/troubleshooting/restoring-visitor-ips/restoring-original-visitor-ips/)：驗證 Nginx 的 `CF-Connecting-IP` 與可信代理設定方向。
- [Google：Debug network and DNS errors for crawlers](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)：驗證網路逾時對 Google 抓取的影響。
- [Google：Troubleshoot crawling errors](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)：驗證檢索統計資料與 URL 檢查的後續查核方式。
