# Cloudflare Origin CA 是什麼？從設定到驗證的實作指南

[己見室原文](https://jikensitu.com/seo-knowledge/cloudflare-origin-ca/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站接上 Cloudflare 後，瀏覽器網址列出現鎖頭，很多人就以為 HTTPS 已經設定完成。不過鎖頭只能證明「使用者到 Cloudflare」這一段有加密，Cloudflare 再連回你的主機時，流量可能還是明文 HTTP，或者用的是沒有經過驗證的自簽憑證。Cloudflare Origin CA 處理的就是這一段。本文會說明它的用途和適用情境，一步步帶你建立、安裝憑證，並檢查來源站是否真的受到保護。

實務上常見的狀況是：網站搬到新主機後出現 526 錯誤、SSL 模式一改就轉址迴圈，或者直接輸入主機 IP 還能繞過 Cloudflare 打開網站。這些問題大多和來源端憑證、加密模式或代理設定有關。只要照順序檢查，通常都能找到原因。

## Cloudflare Origin CA 如何保護來源伺服器

Cloudflare Origin CA 是 Cloudflare 自己營運的憑證簽發機構（CA，負責簽發數位憑證的單位）。它發出的憑證安裝在來源伺服器上，用來加密 Cloudflare 邊緣節點（分布在全球、直接接收使用者請求的機房）和來源伺服器之間的流量。

網站流量經過 Cloudflare 時，連線其實分成兩段：

| 連線區段 | 使用的憑證 | 由誰驗證 |
| --- | --- | --- |
| 使用者瀏覽器 → Cloudflare 邊緣節點 | Cloudflare 的邊緣憑證，例如 Universal SSL | 瀏覽器 |
| Cloudflare 邊緣節點 → 來源伺服器 | 安裝在來源站上的憑證，可以用 Origin CA | Cloudflare |

Origin CA 憑證只負責第二段，所以 DNS 記錄一定要啟用 Proxy（橘色雲朵），讓流量先經過 Cloudflare。瀏覽器不信任 Origin CA 的根憑證，如果暫停 Cloudflare 或關掉 Proxy，使用者直接連到來源站就會看到不受信任的警告。它無法取代瀏覽器直接信任的公開憑證。Cloudflare 官方文件也寫明，Origin CA 憑證只能搭配 Proxy 記錄，並建議使用 Full (strict) 模式。（資料來源：[Cloudflare origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)）

### 適合使用 Origin CA 的情境與不適合的情況

判斷要不要用 Origin CA，重點是網站流量會不會長期、完整地經過 Cloudflare Proxy。

**適合使用的情境：**

- **網站已經全面代理到 Cloudflare**：例如企業官網、WordPress 部落格或電商前台，所有對外主機名稱都開了橘色雲朵，而且短期內不打算關閉。
- **想減少來源端憑證的更新工作**：主機商不支援 Let's Encrypt 自動續期，或者手動換憑證常常忘記、導致網站出錯，改用長效的 Origin CA 可以大幅減少維運負擔。
- **來源站有多個子網域**：一張 Origin CA 憑證最多可以列 200 個主機名稱（SAN），也支援 `*.example.com` 這類萬用字元，適合子網域很多的網站。
- **想從 Flexible 升級到 Full (strict)**：原本來源站沒有 HTTPS，想用最少的成本讓 Cloudflare 到來源站這一段也加密並通過驗證。

**不適合或需要改用公開憑證的情況：**

- **有使用者或系統會直接連到來源主機**：例如 API 讓合作夥伴直連主機 IP 或另一個沒有代理的子網域。
- **可能停用 Proxy**：排查問題時習慣切成灰色雲朵、打算搬離 Cloudflare，或者部分記錄因為郵件、FTP 等服務必須維持 DNS only。
- **同一台主機還有其他 CDN 或負載平衡器要驗證憑證**：這些服務不一定信任 Cloudflare 的私有根憑證。
- **要用 IP 位址當作憑證名稱**：Origin CA 不支援把 IP 放進 SAN。

如果你的網站遇到「有時要切灰雲測試」的狀況，建議在來源站保留一張公開信任憑證（例如 Let's Encrypt），或者在切換前先評估使用者會不會看到警告。

### Origin CA 與公開憑證的差別

Origin CA 可以開到 15 年，是因為它只給 Cloudflare 驗證、使用範圍很窄。公開憑證要讓所有瀏覽器都信任，規範自然嚴格得多。

| 比較項目 | Cloudflare Origin CA 憑證 | 公開信任憑證（例如 Let's Encrypt、商業 CA） |
| --- | --- | --- |
| 信任對象 | 只有 Cloudflare 會信任 | 主流瀏覽器與作業系統都信任 |
| 保護的流量範圍 | Cloudflare 邊緣節點到來源站 | 任何用戶端到安裝憑證的主機 |
| 有效期限 | 建立時可選，最長 15 年 | 依 CA/Browser Forum 規範逐年縮短，2026 年 3 月 15 日起最長 200 天，2027 年降到 100 天，2029 年降到 47 天 |
| 管理方式 | 在 Cloudflare 控制台、API 或 Kubernetes issuer 建立，到期前很少需要處理 | 通常要靠 ACME 自動續期，或者定期手動更換 |
| 停用 Proxy 後 | 瀏覽器顯示不受信任 | 仍然正常 |
| 成本 | 免費 | Let's Encrypt 免費，商業憑證依等級收費 |

公開憑證的效期越來越短，對沒有自動化續期的網站來說，Origin CA 的長效期確實能省下不少時間。不過效期長也代表私鑰外洩後的影響時間長。建議不需要 15 年時可以選短一點的效期，並把憑證到期日寫進維運紀錄。（資料來源：[CA/Browser Forum Ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)、[Cloudflare origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)）

## 建立與安裝 Cloudflare Origin CA 的操作流程

下面每個步驟都分成「動作、必要條件、完成確認」三部分。每一步都確認完成再往下，出問題時比較容易找到是哪一步卡住。

> **操作前提醒：私鑰只能安全存放在來源伺服器上。** 不要貼到聊天軟體、Email、共用文件或 Git 版本庫。私鑰外洩後，對方就能冒充你的來源站和 Cloudflare 建立加密連線。

### 先確認網域與代理設定

**動作：** 登入 Cloudflare，檢查網域狀態和 DNS 記錄的代理設定。

**必要條件：**

1. 有一個 Cloudflare 帳戶，而且你對該網域有 SSL/TLS 設定權限與 API Access；Cloudflare 目前要求具備 API Access 才能建立或撤銷 Origin CA 憑證。
2. 網域已經加入 Cloudflare，狀態顯示 Active（名稱伺服器已經指向 Cloudflare）。
3. 你有來源主機的管理權限，例如 SSH、cPanel、Plesk 或雲端主機控制台，可以上傳憑證並重新載入網頁服務。
4. 在 DNS → Records 裡，網站要用的 A、AAAA 或 CNAME 記錄都是 Proxied（橘色雲朵）。

**完成確認：** 網站流量會經過 Cloudflare。可以用瀏覽器開發者工具或 `curl -I https://你的網域` 查看回應標頭，出現 `server: cloudflare` 和 `cf-ray` 就代表請求有經過代理。如果有某個子網域是灰色雲朵，要先判斷它是否適合使用 Origin CA，再往下設定。

### 在控制台產生憑證與私鑰

**動作：** 進入該網域的 **SSL/TLS → Origin Server**，點選 **Create Certificate** 建立憑證。

**必要條件與設定選項：**

1. **私鑰與 CSR 的產生方式**
   - 讓 Cloudflare 產生私鑰和 CSR（憑證簽署請求，內含公鑰與網域資訊的申請檔）：適合大多數網站，可以選 RSA (2048) 或 ECC 金鑰。舊主機或舊版控制台相容性比較好的是 RSA，ECC 則檔案小、握手效率較好。
   - 使用自己的 CSR：適合公司規定私鑰不能離開自家伺服器，或者要搭配 HSM 等金鑰管理設備的情境。先在主機上用 OpenSSL 產生私鑰和 CSR，再把 CSR 內容貼進控制台。
2. **主機名稱**：預設會帶入 `example.com` 和 `.example.com`。萬用字元只涵蓋一層，如果有 `api.shop.example.com` 這種兩層子網域，要另外加上 `.shop.example.com`。
3. **有效期限**：依控制台當下提供的選項選擇，最長可設為 15 年；Cloudflare 不會主動寄送 Origin CA 到期通知，因此不論選哪個期限，都要把到期日納入監控或憑證清冊。
4. **金鑰格式**：一般 Nginx、Apache 選 PEM。Windows IIS 等環境可能需要 PKCS#7，或者自行轉成 PFX。

**完成確認：** 畫面會顯示 Origin Certificate 和 Private Key 兩段內容。請分別存成兩個檔案，例如 `origin.pem` 和 `origin.key`，然後直接放到來源主機的受保護目錄。由 Cloudflare 產生的私鑰，離開這個畫面後就無法再查看，漏存了只能撤銷再重建一張。（資料來源：[Cloudflare origin CA](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)）

### 將憑證部署到來源伺服器

**動作：** 依照主機環境把私鑰、來源憑證和必要的鏈結資料放到正確位置，再重新載入網頁服務。

**必要條件：** 來源主機要開放 443 port，而且網頁伺服器已經啟用 SSL/TLS 模組。部分伺服器或設備會要求上傳 Cloudflare 的根憑證（Cloudflare Origin RSA 或 Origin ECC root，要和金鑰類型一致），可以在 Cloudflare 的 Origin CA 文件頁面下載。

每種主機介面的欄位名稱不太一樣，常見環境的做法如下：

| 環境 | 私鑰放在 | 憑證放在 | 鏈結資料 |
| --- | --- | --- | --- |
| Nginx | `ssl_certificate_key` 指向 `origin.key` | `ssl_certificate` 指向 `origin.pem` | 通常不用另外設定 |
| Apache | `SSLCertificateKeyFile` | `SSLCertificateFile` | 伺服器要求時，用 `SSLCertificateChainFile` 或合併成一個檔案 |
| cPanel | SSL/TLS → Manage SSL sites 的 Private Key 欄位 | Certificate (CRT) 欄位 | Certificate Authority Bundle 欄位，可以填 Cloudflare 根憑證 |
| Plesk | SSL/TLS Certificates 上傳或貼上私鑰 | 貼上憑證 | CA certificate 欄位 |
| Windows IIS | 先用 OpenSSL 把憑證和私鑰合併成 PFX 再匯入 | 同左 | 需要時把根憑證匯入中繼憑證存放區 |

以 Nginx 為例，設定大致如下：

“`nginx
server {
listen 443 ssl;
server_name example.com www.example.com;

ssl_certificate /etc/ssl/cloudflare/origin.pem;
ssl_certificate_key /etc/ssl/cloudflare/origin.key;
}
“`

儲存後建議這樣做：

1. 執行 `nginx -t`（Apache 用 `apachectl configtest`）檢查語法。
2. 用 `chmod 600` 把私鑰權限限制成只有必要的系統帳號能讀取。
3. 重新載入服務：`systemctl reload nginx` 或 `systemctl reload apache2`。
4. 如果用 cPanel、Plesk 這類面板，按下安裝或套用後，面板通常會自動重新載入。

**完成確認：** 服務重新載入沒有報錯，而且經由 Cloudflare 開啟 `https://你的網域` 時頁面正常。這時 SSL 模式還沒改，所以這一步只確認伺服器能正常提供 HTTPS。

### 啟用 Full strict 並檢查結果

**動作：** 到 **SSL/TLS → Overview**，把加密模式設為 **Full (strict)**。

**必要條件：** 前一步的憑證已經正確部署，而且憑證的主機名稱涵蓋所有經過代理的網域。

各模式的差別如下：

| 模式 | Cloudflare 到來源站 | 會不會驗證來源憑證 |
| --- | --- | --- |
| Flexible | HTTP | 不會 |
| Full | HTTPS | 不驗證是否有效，自簽憑證也能通過 |
| Full (strict) | HTTPS | 會驗證，Origin CA 或公開信任憑證才能通過 |

Full (strict) 會檢查來源憑證是否有效、主機名稱是否相符，Cloudflare 本身信任 Origin CA 的根憑證，所以 Origin CA 憑證可以通過。如果切換後出現 **526 Invalid SSL Certificate**，可以先檢查這三件事：憑證有沒有涵蓋該主機名稱、伺服器載入的是不是新憑證（舊的自簽憑證可能還留在設定裡）、虛擬主機設定是否對應到正確的網域。

**轉址迴圈的提醒：** HTTPS 強制轉址只要在一個地方設定就好。常見的重複位置有：Cloudflare 的 Always Use HTTPS 或 Redirect Rules、來源站 `.htaccess` 或 Nginx 的 `return 301`、WordPress 外掛或主機面板的強制 HTTPS 開關。原本用 Flexible 時，來源站收到的是 HTTP，如果來源站又強制轉 HTTPS，就會一直來回轉址，出現 ERR_TOO_MANY_REDIRECTS。改成 Full (strict) 可以解決這種迴圈，但轉址規則設在太多地方還是會增加排錯難度，也可能多出不必要的轉址跳轉，影響爬蟲抓取效率。選定 Cloudflare 或來源站其中一處作為唯一的 HTTPS 強制入口，並移除其他重複規則即可。

**完成確認：** 用無痕視窗開啟首頁、內頁和 `http://` 開頭的網址，應該都只經過一次 301 轉址就到 HTTPS 頁面，而且沒有 526 或轉址錯誤。也可以用 `curl -IL http://example.com` 看完整的轉址鏈。（資料來源：[Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)）

## 別只看憑證是否安裝成功

網站能開、網址列有鎖頭，只代表使用者到 Cloudflare 這段有加密。來源保護是否到位，還要看另外三件事：

| 檢查項目 | 怎麼檢查 | 理想結果 |
| --- | --- | --- |
| 代理狀態 | DNS → Records 裡每一筆網站記錄的雲朵顏色 | 對外網站記錄都是 Proxied |
| 加密模式 | SSL/TLS → Overview | Full (strict)，而且沒有被 Configuration Rules 針對特定路徑降級 |
| 來源站能否直接存取 | 從外部網路執行 `curl --resolve example.com:443:來源IP https://example.com/` | 被拒絕、逾時，或者回傳非網站內容 |

第三項最常被忽略。如果來源 IP 已經外流，例如舊的 DNS 歷史紀錄、沒有代理的 `mail` 或 `ftp` 子網域、網站寄出的通知信標頭，攻擊者就能直接連到主機，繞過 Cloudflare 的 WAF（網頁應用程式防火牆）、速率限制和 Bot 防護。

這時可以先做兩件事：

1. **防火牆只允許 Cloudflare 的 IP 段連入 80/443**。Cloudflare 會公開 IP 清單，要定期更新。
2. **進一步驗證請求真的來自 Cloudflare**，也就是下一節要介紹的 Authenticated Origin Pull。

從 SEO 角度來看，來源站能被直連還可能出現重複內容的問題：搜尋引擎如果抓到主機 IP 或臨時網域版本，會多出一組相同內容的網址。來源站最好擋掉非預期的 Host，或者讓它們回傳錯誤，不要正常顯示網站內容。（資料來源：[Cloudflare IP ranges](https://www.cloudflare.com/ips/)）

### 需要限制來源站直連時啟用 Authenticated Origin Pull

Authenticated Origin Pull（AOP）是一種雙向 TLS（mTLS）驗證。Cloudflare 連回來源站時會出示一張用戶端憑證，來源伺服器確認這張憑證有效後才接受連線。沒有這張憑證的請求，就算打對 IP 和 Host，也會在 TLS 握手階段被拒絕，攻擊者繞過 WAF 直連來源站的風險因此大幅降低。

兩者分工不同，可以一起使用：

| 功能 | 誰出示憑證 | 誰負責驗證 | 解決的問題 |
| --- | --- | --- | --- |
| Origin CA | 來源伺服器 | Cloudflare | 確認 Cloudflare 連到的是你的主機，並加密這段流量 |
| Authenticated Origin Pull | Cloudflare | 來源伺服器 | 確認連進來源站的請求來自 Cloudflare |

AOP 有全域、Zone 層級和 Per-hostname 三種設定。全域版本用的是 Cloudflare 共用的憑證，只能證明請求來自 Cloudflare 網路，其他 Cloudflare 客戶的流量理論上也會帶著同一張憑證。安全要求比較高時，建議改用 Zone 層級或 Per-hostname，上傳自己帳戶專用的憑證。

啟用順序很重要，順序錯了網站可能直接中斷：

1. 確認 SSL/TLS 模式至少是 Full，建議 Full (strict)。
2. 在 **SSL/TLS → Origin Server → Authenticated Origin Pulls** 上傳 Zone 層級的用戶端憑證（只能上傳葉憑證，不能上傳根 CA）。
3. 把對應的 CA 憑證放到來源伺服器。
4. 先用寬鬆模式測試：Nginx 設 `ssl_verify_client optional;`，Apache 設好 `SSLCACertificateFile`。
5. 在控制台開啟 Zone 層級的 AOP。
6. 確認網站正常後改成強制驗證：Nginx 改 `ssl_verify_client on;`，Apache 設 `SSLVerifyClient require`。

**完成確認：** 經由 Cloudflare 開啟網站正常，直接對來源 IP 發送 HTTPS 請求則被拒絕。如果來源站是透過 Cloudflare Tunnel 連線，就不適用 AOP，因為 Tunnel 是由來源端主動向外建立連線，本來就不需要對外開放入站連接埠。（資料來源：[Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)、[Zone-level AOP 設定](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/zone-level/)）

### Kubernetes 環境如何減少手動憑證管理

如果網站服務跑在 Kubernetes 上，Ingress 或服務數量一多，手動在控制台建憑證再貼進 Secret 很容易出錯。這時可以搭配 cert-manager（Kubernetes 上常用的憑證自動化工具）和 Cloudflare 官方的 **origin-ca-issuer**，讓叢集自己申請、續期 Origin CA 憑證。

運作流程大致如下：

1. 在叢集安裝 cert-manager 和 origin-ca-issuer。
2. 建立 Cloudflare API Token，權限設為 **Zone / SSL and Certificates / Edit**，存成 Kubernetes Secret。舊的 Origin CA Service Key（`v1.0-` 開頭）已經在 2026 年 3 月 19 日停止支援，新環境請直接用 API Token。
3. 建立 `OriginIssuer` 或 `ClusterOriginIssuer` 資源，指定驗證資訊和請求類型，例如 OriginECC。
4. 建立 `Certificate` 資源，設定主機名稱、效期和提前續期的時間。
5. cert-manager 產生 CertificateRequest，origin-ca-issuer 呼叫 Cloudflare API 簽發憑證，並把憑證和私鑰寫進指定的 Secret，Ingress 直接引用這個 Secret。

這種做法適合已經在叢集內用 cert-manager 管理憑證、服務會頻繁新增或變動的團隊，憑證可以跟著 GitOps 流程一起版本化，也不必擔心有人忘了續期。一般用虛擬主機或單一 VPS 架站的網站不需要導入這套架構，照前面的控制台流程建立一張長效憑證就夠了。（資料來源：[cloudflare/origin-ca-issuer](https://github.com/cloudflare/origin-ca-issuer)）

## 常見問題

### Cloudflare 的 origin 是什麼

Origin（來源站）是實際提供網站內容的主機，可能是虛擬主機、VPS、雲端主機、負載平衡器或 Kubernetes Ingress。網域開啟 Proxy 後，使用者先連到 Cloudflare，Cloudflare 再向 origin 取得內容，並在中間處理快取、WAF 和效能優化。Origin CA 保護的就是「Cloudflare 到 origin」這一段。想確認自己的 origin 在哪裡，可以看 DNS 記錄中橘色雲朵那筆 A 或 CNAME 指向的位址。

### 如何取得 Cloudflare Origin CA 憑證

最簡單的方式是在控制台進入網域的 **SSL/TLS → Origin Server → Create Certificate** 建立。需要批次管理或整合自動化流程時，可以用 Cloudflare API 的 Origin CA 端點（支援列出、建立、查詢、撤銷），或者透過 curl、Terraform 等命令列與基礎架構工具呼叫 API。Kubernetes 環境則可以用 origin-ca-issuer。不管用哪種方式，建立後都要把憑證和私鑰部署到來源站、重新載入服務，再把加密模式設為 Full (strict)，保護才會生效。

### 為什麼 Origin CA 根憑證不受瀏覽器信任

這是刻意的設計。Origin CA 是 Cloudflare 的私有 CA，憑證只給 Cloudflare 和你的來源站之間驗證用，所以它的根憑證不會放進瀏覽器或作業系統的信任清單。也因為這樣，就算 Origin CA 私鑰外洩，對方也沒辦法拿它在瀏覽器上冒充你的網站，Cloudflare 才能提供最長 15 年的效期。反過來說，只要瀏覽器繞過 Cloudflare 直接連到來源站，例如 DNS 切成灰色雲朵、暫停 Cloudflare 或直接輸入主機 IP，就一定會出現「連線不是私人連線」之類的不受信任警告。如果某個主機名稱需要讓使用者直連，請改裝公開信任憑證。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare Origin CA 文件](https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/)：驗證 Origin CA 的建立、部署、Full (strict) 設定、私鑰顯示限制、SAN／萬用字元與 Proxy 限制。
- [Cloudflare SSL/TLS encryption modes](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/)：驗證訪客、Cloudflare 與來源站的兩段連線，以及 Full (strict) 的適用方式。
- [Cloudflare Authenticated Origin Pulls](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/)：驗證 AOP 的用途、Full／Full (strict) 前置條件、Tunnel 不相容性與三種設定層級。
- [Cloudflare zone-level AOP 設定](https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/zone-level/)：驗證 Zone 層級 AOP 使用自有憑證及其設定前置條件。
- [Cloudflare IP ranges](https://www.cloudflare.com/ips/)：驗證來源防火牆允許 Cloudflare 網路連入時應使用官方 IP 清單。
- [CA/Browser Forum Ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)：驗證公開信任 TLS 憑證效期縮短時程。
- [Cloudflare origin-ca-issuer](https://github.com/cloudflare/origin-ca-issuer)：驗證 Kubernetes cert-manager 的 Origin CA issuer、自動輪替與 API Token 遷移資訊。
