# Cloudflare 是什麼？從網站加速到安全防護一次看懂

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站上線後，很多站長會遇到類似的煩惱：頁面在海外開得比國內慢、突然被大量可疑流量灌爆、DNS 換手後才發現一些設定沒同步、甚至排名頁面偶爾出現連線逾時。這些看似分散的問題，常可由網站前方的服務一起處理，Cloudflare 就是常見選擇之一。以下從 SEO 技術盤點的角度說明 Cloudflare 的定位、能做到的事，以及接入前後容易踩到的細節。

## Cloudflare 在網站與主機之間扮演什麼角色

Cloudflare 位在訪客的瀏覽器與你的網站主機之間，是網站流量會經過的中間層。當使用者輸入網址、搜尋引擎或 AI 服務存取你的頁面時，經代理的 HTTP/HTTPS 請求會先送到 Cloudflare 的節點；節點可依設定回應快取內容、套用安全規則，或把請求轉送回來源主機。[Cloudflare 的 Proxy Status 文件](https://developers.cloudflare.com/dns/proxy-status/)說明，這類代理設定可讓快取、WAF 與轉址規則作用於網站流量。從讀者的體驗來看，網頁載入速度、連線穩定性與遭到攻擊時的反應都跟這一層有關。

實務上會考慮接 Cloudflare 的網站，通常有幾種情境：

1. 流量分布橫跨多個國家、來源主機只設在單一地區，頁面在遠端開起來明顯偏慢。
2. 網站曾遭遇異常流量或機器人爬取，主機負載一度撐不住。
3. SEO 工作進行到需要處理跳轉、Header、SSL、快取與 Core Web Vitals 等技術面優化，希望有一個能集中設定的位置。
4. 預算有限的小型網站，希望先用免費方案整合 DNS、憑證與基本防護。

這些情境的共通點是：讀者在頁面上的實際體驗與搜尋引擎爬取頁面的效率，都可能受這一層的設定影響。

正因為 Cloudflare 一次覆蓋效能、安全與網域解析，技術診斷時應逐項確認設定是否符合網站需求，不能只看是否已啟用服務。

## Cloudflare 的三項核心能力如何影響網站體驗

要判斷 Cloudflare 值不值得接、要開哪些功能，可以先把它的服務分成效能、安全與網域解析三個層次來看。這三層解決的問題不同，也對應到讀者在網站上不同的感受：頁面開得快不快、有沒有被打掛、輸入網址後能不能正確連到伺服器。

### CDN 快取如何縮短內容傳遞距離

CDN 全名是 Content Delivery Network，白話說就是把網站的靜態資源放到接近訪客的節點。Cloudflare 的快取會把常被存取的圖片、影片或網頁內容副本放在分布式資料中心，降低來源主機負載並改善網站效能；快取規則則可指定哪些資源應被快取及保存多久（[Cloudflare Cache 文件](https://developers.cloudflare.com/cache/)）。下一位在附近的訪客再打開相同資源時，節點可直接回應，不必每次都走回來源主機。這可能改善伺服器回應與實際載入表現，進而影響 [Core Web Vitals](https://web.dev/articles/vitals) 中的 LCP；TTFB 則是診斷載入速度時常一起觀察的指標。

CDN 對 SEO 的價值還包括減輕來源主機的重複負載。當爬蟲和真人同時大量抓取相同頁面時，若沒有中間層代為回應，主機容易在流量尖峰時回應變慢甚至逾時，這種訊號會反映在 Google Search Console 的抓取統計與伺服器紀錄。實務上常見的狀況是：文章頁點閱穩定成長、但主機規格沒有跟著擴充，這時 CDN 快取就能延緩硬體升級的壓力。

快取成效不會自動最大化。如果頁面回應的 Cache-Control 標頭寫著 no-store、每個頁面都因為使用者狀態被個人化，或 Cache Rules 沒有為適合快取的資源設定 TTL，節點就沒有可重複使用的副本，快取命中率會偏低。建議從 Cloudflare 後台的 [Cache Analytics](https://developers.cloudflare.com/cache/performance-review/cache-analytics/) 觀察命中率，再對照網站上真正該被快取的資源類型調整規則。

### DDoS 防護與 WAF 分別守住哪些風險

在安全這一層，Cloudflare 最常被提到的兩個名詞是 DDoS 防護與 WAF，兩者守的是不同層面的風險。

DDoS（分散式阻斷服務攻擊）會以大量流量耗盡網站資源，讓真正的訪客無法連線。Cloudflare 表示其 DDoS 系統會自動偵測與緩解第 3／4 層與第 7 層的攻擊，且標準 DDoS 防護適用於所有方案（[Cloudflare DDoS Protection 文件](https://developers.cloudflare.com/ddos-protection/)）。對只有單一機房的自架網站而言，經代理的網站流量可先在 Cloudflare 網路上過濾，再轉送至來源主機。

WAF（Web Application Firewall）處理的則是應用層攻擊，例如 SQL injection、XSS、路徑遍歷、已知漏洞的利用與惡意機器人測試登入頁等。這類攻擊的流量規模不見得很大，但只要有一次成功就可能造成資料外洩或後台被接管。WAF 會用一組規則檢視進來的 Web 與 API 請求；其受管規則集可涵蓋常見攻擊手法與已知漏洞（[Cloudflare WAF 文件](https://developers.cloudflare.com/waf/)）。

DDoS 防護與 WAF 能降低常見攻擊造成的影響，但無法保證所有攻擊都會被攔下，也不能取代來源主機本身的漏洞修補、後台密碼強度與備份策略。把它們視為額外的防護層，較符合實務。

### DNS 代管與公共 DNS 為何不能混為一談

聊到 DNS 時，很多人會把 Cloudflare 提供的兩種服務搞混：一種是幫網域擁有者管理解析紀錄的權威 DNS 代管，另一種是讓一般裝置用來查詢網域的公共 DNS，也就是常被介紹的 1.1.1.1。這兩者的使用者、設定位置、影響範圍都不一樣。

權威 DNS 代管的使用者是網域擁有者，你在 Cloudflare 後台管理 A、AAAA、CNAME、MX、TXT 等紀錄，並依 Cloudflare 指定的名稱伺服器完成網域委派。權威名稱伺服器保存網域的實際紀錄，遞迴解析器會向它查詢答案（[Cloudflare 對權威名稱伺服器的說明](https://developers.cloudflare.com/1.1.1.1/upstream-resolution/)）。這是網站與郵件能不能正確被找到的關鍵。

公共 DNS 的使用者則是一般的網路連線裝置，例如電腦、手機或路由器，它是設定在裝置端而不是網域端。當你把電腦的 DNS 設成 1.1.1.1，代表你自己在瀏覽網路時使用 Cloudflare 的遞迴解析服務，但這不會改變自己的網域由誰提供權威 DNS（[Cloudflare 1.1.1.1 文件](https://developers.cloudflare.com/1.1.1.1/)）。

實務上會遇到這樣的誤解：站長把 1.1.1.1 設在電腦上，就以為網站已經接 Cloudflare，但實際上網站的名稱伺服器可能還是指到網域註冊商或原本的主機商。做 SEO 技術盤點時，兩邊要分開檢查：網域的權威 DNS 由誰管、裝置的解析走哪一組 DNS。

## 接上 Cloudflare 前先判斷 DNS、代理與服務邊界

決定要接 Cloudflare 之後，比起直接把名稱伺服器改掉，更保險的做法是先花時間盤點現況，再決定切換順序。實務上會建議先確認四件事：網域註冊商的登入權限、目前的 DNS 紀錄清單、既有的名稱伺服器設定，以及哪些 Web 流量需要走代理。

第一步是把網域目前的所有 DNS 紀錄完整導出，包含 A、AAAA、CNAME、MX、TXT、SRV 等，並確認每一筆紀錄的用途，例如是網站主頁、後台、郵件、SPF/DKIM 驗證，還是第三方驗證用的 TXT。Cloudflare 支援匯出 BIND 格式的 DNS 紀錄（[DNS 匯入與匯出文件](https://developers.cloudflare.com/dns/manage-dns-records/how-to/import-and-export/)）。如果直接把名稱伺服器切到 Cloudflare 卻漏了幾筆紀錄，很容易發生郵件收不到、驗證失敗、子網域打不開的狀況。

第二步是決定哪些紀錄要走 Cloudflare 代理（俗稱橘色雲）、哪些維持 DNS only（灰色雲）。這個決定會直接影響 CDN 是否生效、SSL 憑證怎麼發、WAF 規則能不能作用。Cloudflare 只允許 A、AAAA、CNAME 紀錄開啟代理，並建議將提供 Web 流量的這類紀錄設為 Proxied；其他類型，例如 MX、TXT，固定為 DNS only（[Proxy Status 文件](https://developers.cloudflare.com/dns/proxy-status/)）。郵件、SSH 與未由 Cloudflare 支援的非 HTTP/HTTPS 服務，應依服務需求維持 DNS only 或改用適用產品。

第三步是理解服務邊界。Cloudflare 可以幫你處理節點層的快取、防護、SSL 卸載，但來源主機仍然要維持正常運作。若主機端有 IP 白名單，應依 [Cloudflare IP ranges](https://www.cloudflare.com/ips/) 允許相應來源；若有 rate limit 或 log 分析，也要注意訪客 IP 需透過 [CF-Connecting-IP](https://developers.cloudflare.com/fundamentals/reference/http-headers/#cf-connecting-ip) 或其他受信任的轉送標頭取得，否則記錄可能只看到 Cloudflare 節點。

### 哪些 DNS 紀錄不應開啟代理

Cloudflare 的代理是為處理 Web 流量而設計，並不是所有紀錄都適合掛上橘色雲。判斷時可以先把紀錄依用途分類，再對照下表初步判斷是否應該保持 DNS only。

| 紀錄類型 | 常見用途 | 建議代理狀態 | 說明 |
| --- | --- | --- | --- |
| A / AAAA（網站主機） | 首頁、部落格、子網域頁面 | Proxied | Web 流量走代理，才能套用 CDN、WAF 等設定 |
| A / AAAA（mail、smtp、imap） | 收發信主機 | DNS only | 郵件協定不會透過一般 HTTP/HTTPS 代理 |
| MX | 指向郵件主機的路由 | DNS only | MX 本身不能開啟代理，目標郵件主機也應維持 DNS only |
| TXT（SPF、DKIM、DMARC、網站驗證） | 郵件驗證、第三方所有權驗證 | 不適用（純文字紀錄） | 沒有代理與否的問題，但要保留完整內容 |
| CNAME（第三方服務） | 例如 CDN、驗證用子網域 | 視服務規範 | 提供 Web 流量時可代理；第三方驗證用途通常應維持 DNS only |
| 特殊埠號的 A 紀錄 | SSH、遊戲伺服器、資料庫連線 | DNS only 或使用適用產品 | 一般代理只支援指定的 HTTP/HTTPS 連接埠（[支援埠號清單](https://developers.cloudflare.com/fundamentals/reference/network-ports/)） |

MX 是最容易踩雷的一筆。MX 本身不會被代理；若 MX 指向的郵件主機名稱是 A 或 CNAME 紀錄，則該主機應維持 DNS only，讓寄件方取得真正的郵件伺服器位址。Cloudflare 也明確指出，MX 與 TXT 等紀錄固定為 DNS only（[Proxy Status 文件](https://developers.cloudflare.com/dns/proxy-status/)）。

實際操作時，建議把每一筆紀錄逐筆對照網域註冊商的匯出資料與 Cloudflare 官方文件，確認代理狀態符合服務類型。切換名稱伺服器前也保留一份原始紀錄的截圖或匯出檔，一旦有問題可以快速回復。

### 免費方案適合先解決哪些需求

Cloudflare 有可供入門網站使用的免費方案，多數個人網站、部落格與中小型企業首頁在初期都可先從免費方案開始。依目前官方文件，免費方案可使用權威 DNS、Cache/CDN 與自動 DDoS 防護；WAF 另提供 Free Managed Ruleset，而 Workers 則有獨立的免費額度與用量限制（[方案頁](https://www.cloudflare.com/plans/)、[WAF Managed Rules 文件](https://developers.cloudflare.com/waf/managed-rules/)）。這些功能足以讓小型網站先建立 DNS、快取與基本防護的設定基礎。

判斷是否需要升級到付費方案時，可以從幾個實務問題切入：

1. 網站是否有較細緻的快取與規則需求，例如針對特定路徑客製化 Cache Rules、Image Optimization 或更長的 Log 保留。
2. 資安需求是否升高，例如需要更完整的 WAF 規則集、Bot Management、Rate Limiting 進階規則，或要處理電商網站的高風險流量。
3. 是否需要 SLA 與更快的技術支援回應，這對商業型網站或大型媒體較關鍵。

Cloudflare 的方案內容、費率與限制會不定期調整，具體要開通哪些功能，仍建議在正式決定前對照 [Cloudflare 官方方案頁](https://www.cloudflare.com/plans/) 的最新版本，特別是免費方案在資安、Bot 與快取規則上的額度。SEO 顧問的角度來看，先用免費方案建立 DNS、CDN 與基本防護，再依網站成長階段評估付費升級，通常是比較穩健的節奏。

## 常見問題

### Cloudflare 免費嗎

Cloudflare 提供免費方案，適合入門網站、個人部落格與中小型網站使用，可涵蓋 DNS 代管、Cache/CDN、DDoS 防護與免費受管 WAF 規則集等常見需求。付費方案（Pro、Business、Enterprise）會提供不同程度的規則、效能功能、Bot 管理與支援選項。實際功能、限制、額度與付費內容會隨產品更新調整，建議以 Cloudflare [官方方案頁](https://www.cloudflare.com/plans/) 與 [WAF 方案可用性文件](https://developers.cloudflare.com/waf/managed-rules/)為準。

### Cloudflare 怎麼用

基本流程是先在 Cloudflare 註冊帳戶，接著新增要管理的網域，Cloudflare 會掃描既有的 DNS 紀錄。這時建議先把掃描結果和原本網域註冊商的紀錄清單比對，確認 A、CNAME、MX、TXT 等紀錄都有正確被讀到，再逐筆決定要不要開啟代理。接著選擇要使用的方案，最後到網域註冊商後台，把名稱伺服器改成 Cloudflare 指定的兩組。變更前建議完整保留原本的 DNS 紀錄與名稱伺服器設定，避免切換過程中出現遺漏又難以回復。

### Cloudflare 出問題時為什麼網站也可能無法使用

當網站的 CDN、DNS、SSL、流量入口都交由 Cloudflare 處理，Cloudflare 側如果發生服務異常，就可能同時影響網站的連線、登入或資源載入。Cloudflare 曾公開說明 2025 年 11 月的服務事件及復原過程（[官方事後說明](https://blog.cloudflare.com/18-november-2025-outage/)）。集中管理能降低管理成本，但上游服務中斷時，網站可自行介入的空間會比較有限。

實務上不必為此恐慌，但可以依網站對業務的重要性做規劃：

1. 定期匯出並保留 DNS 紀錄備份。
2. 確認來源主機在沒有 Cloudflare 時仍能被直接存取，並評估這樣做的資安影響。
3. 為關鍵業務加上外部的 Uptime 監控。
4. 事先評估可接受的中斷時間。

對追求極高可用性的網站，也可以評估多層 CDN 或多網域策略，但這通常會伴隨較高的維運與成本，適合在流量規模與商業風險累積到一定程度時再導入。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare Proxy Status](https://developers.cloudflare.com/dns/proxy-status/)：驗證代理適用的 DNS 紀錄、橘色雲與 DNS only 的行為。
- [Cloudflare Cache](https://developers.cloudflare.com/cache/)：驗證 CDN 快取、Cache Rules 與所有方案可用性。
- [Cloudflare DDoS Protection](https://developers.cloudflare.com/ddos-protection/)：驗證 DDoS 防護層級與方案可用性。
- [Cloudflare WAF](https://developers.cloudflare.com/waf/)：驗證 WAF 的請求檢查與 Free Managed Ruleset。
- [Cloudflare 1.1.1.1](https://developers.cloudflare.com/1.1.1.1/)：驗證公共遞迴 DNS 與權威 DNS 的區別。
- [Cloudflare Network Ports](https://developers.cloudflare.com/fundamentals/reference/network-ports/)：驗證一般代理支援的 HTTP/HTTPS 連接埠。
- [Cloudflare Plans](https://www.cloudflare.com/plans/)：核對方案與額度的最新資訊。
