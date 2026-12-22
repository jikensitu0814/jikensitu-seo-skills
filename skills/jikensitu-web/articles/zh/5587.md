# Namecheap Cloudflare 串接教學，安全切換 DNS 與保留網域管理彈性

[己見室原文](https://jikensitu.com/seo-knowledge/namecheap-cloudflare/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網域在 Namecheap 註冊，又想用 Cloudflare 的 CDN、快取或防護功能時，常會卡在一個問題：要把網域轉到 Cloudflare 嗎？多數情況不用。網域可以繼續在 Namecheap 註冊與續費，只把名稱伺服器改成 Cloudflare 提供的那兩組，DNS 就會交給 Cloudflare 管理。整件事最容易出錯的地方在切換前的準備。DNS 記錄漏帶一筆，網站可能還能開，公司信箱卻已經收不到信。

先判斷需求，再盤點記錄、完成設定，最後依服務影響的大小排錯，能把中斷風險降到較低。

## 先判斷你要的是 DNS 代管還是網域轉移

先釐清兩個角色。**網域註冊商**（Registrar）是你購買網域、續費、保存註冊人資料的地方。**DNS 代管**是實際回應「這個網域要連到哪台主機、信要寄到哪裡」的服務。兩者可以放在不同公司，Namecheap 串接 Cloudflare 最常見的做法就是這樣分工：註冊留在 Namecheap，DNS 交給 Cloudflare。

| 比較項目 | 只切換名稱伺服器（DNS 代管） | 轉移註冊商到 Cloudflare |
| --- | --- | --- |
| 網域續費與帳單 | 仍在 Namecheap | 改由 Cloudflare 收費 |
| 需要授權碼、解鎖 | 不需要 | 需要 |
| 60 天轉移限制 | 不受影響 | 受 ICANN 規範限制 |
| 還原難度 | 把名稱伺服器改回原設定即可 | 要再做一次跨註冊商轉移 |
| 名稱伺服器選擇 | 之後可自由改用其他 DNS 服務 | Cloudflare Registrar 的網域必須使用 Cloudflare 名稱伺服器 |

判斷時可以問自己三件事：

1. **目前的需求是什麼？** 只是想用 Cloudflare 的代理、快取、SSL 或 WAF，做 DNS 代管就夠了。
2. **網域快到期了嗎？** 到期日很近時，建議先在 Namecheap 續費，不要同時處理轉移和 DNS 切換。
3. **既有服務穩不穩？** 網站、信箱、表單都正常運作的話，一次只改一件事，出問題時比較容易找出原因。

Cloudflare 官方說明，所有使用 Cloudflare Registrar 的網域都必須使用 Cloudflare 名稱伺服器；日後若要改用其他 DNS 服務，必須把網域轉出。先做 DNS 代管可保留日後調整的彈性。（資料來源：[Cloudflare Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)）

### Namecheap 保留註冊商，Cloudflare 接手 DNS 的適用情境

以下幾種狀況適合先做 DNS 代管：

- **想用 CDN 與快取改善速度**：網站圖片多、海外訪客多，或 Core Web Vitals（Google 衡量頁面載入速度、互動反應與版面穩定度的指標）的 LCP 表現偏弱時，可以透過 Cloudflare 代理快取靜態資源。
- **需要基本的安全防護**：例如擋惡意流量、隱藏主機 IP、使用 Cloudflare 的免費 SSL 憑證。
- **網站搬家或換主機期間**：DNS 放在 Cloudflare，修改記錄後生效通常比較快，介面也方便多人協作。
- **暫時不想處理續費、註冊資料或轉移資格**：例如網域剛註冊不到 60 天、註冊人信箱是離職員工的，或公司的採購流程綁定在 Namecheap 帳單上。

實務上常見的分工是：行銷或 IT 負責人保管 Namecheap 帳號，只處理續費與註冊資料；技術人員或 SEO 顧問在 Cloudflare 裡管理 DNS 記錄和效能設定。兩邊權限分開，任何一方誤操作的影響範圍都比較小。

### 需要轉移網域時，先確認限制與授權資料

確定要把註冊商換成 Cloudflare，才需要處理下面這些項目。依 Cloudflare 與 Namecheap 的官方說明（2026 年 9 月查核）：

1. **時間限制**：網域註冊或上次轉移後須滿 60 天，這是 ICANN 的規定。
2. **網域必須已在 Cloudflare 上啟用**：也就是得先完成本文的 DNS 切換，才能發起轉移。
3. **解除網域鎖**：Namecheap 的做法是在 Domain List 點選網域的 Manage，進入「Sharing & Transfer」分頁，在 Transfer Out 區塊解鎖。
4. **取得授權碼（EPP/Auth Code）**：授權碼會寄到**註冊人（Registrant）信箱**，這個信箱可能和登入 Namecheap 的帳號信箱不同，請先確認自己收得到。
5. **關閉 DNSSEC**：DNSSEC 是用數位簽章驗證 DNS 回應真偽的機制，換 DNS 服務前沒關閉，網域可能無法解析。
6. **費用與時程**：Cloudflare 以成本價收費，多數轉移會從原到期日起延長一年並收取續費。整個流程最長約 10 天，Namecheap 依 ICANN 轉移政策有 5 天可放行網域。
7. **特殊後綴**：.uk、.ch、.es 等國家碼網域的轉移規則不同，部分後綴 Cloudflare 並不支援，要轉移的網域若屬於國家碼，得先確認它在 Cloudflare 的支援清單上。

（資料來源：[Cloudflare：Transfer your domain to Cloudflare](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)、[Namecheap：How do I transfer a domain to another registrar](https://www.namecheap.com/support/knowledgebase/article.aspx/258/84/how-do-i-transfer-a-domain-to-another-registrar/)）

## 切換前先盤點 DNS，避免網站和信箱中斷

名稱伺服器一換，網路上查詢你的網域時就只會問 Cloudflare。原本放在 Namecheap BasicDNS、主機商 cPanel 或其他 DNS 區域（Zone，也就是存放某個網域所有 DNS 記錄的設定區）的記錄，全部不再生效。Namecheap 官方也說明，改成自訂名稱伺服器後，cPanel 裡的 DNS 記錄會失效，必須在 Cloudflare 重新建立。（資料來源：[Namecheap：How to set up DNS records in a Cloudflare account](https://www.namecheap.com/support/knowledgebase/article.aspx/9607/2210/how-to-set-up-dns-records-for-your-domain-in-a-cloudflare-account/)）

切換前請完成這份檢查清單：

1. **找出目前 DNS 真正放在哪裡**：在 Namecheap 網域的 Manage 頁面看 Nameservers 欄位。顯示 Namecheap BasicDNS，記錄就在 Namecheap 的 Advanced DNS；顯示主機商的名稱伺服器，記錄就在主機商的 cPanel 或控制台。
2. **完整匯出或截圖所有記錄**：類型、名稱、值、TTL、優先順序都要留，最好整理成試算表。
3. **標註每筆記錄的用途**：網站、www、寄信、收信、Google Search Console 驗證、廣告或分析工具驗證、第三方 SaaS 等。
4. **確認 DNSSEC 狀態**：已開啟就先關閉，等變更生效後再換名稱伺服器。
5. **挑流量低的時段切換**：避開廣告投放高峰、電商促銷，或 GSC 正在驗證新資源的期間。

Cloudflare 新增網域時會自動掃描現有記錄，但掃描是用常見子網域名稱去猜的，像 `_dmarc`、`selector1._domainkey` 這類名稱不固定的記錄很容易漏掉。掃描結果一定要拿備份逐筆比對，官方文件也要求特別檢查根網域、www 和郵件記錄。（資料來源：[Cloudflare：Full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）

(加入圖片：DNS 切換前盤點示意圖。左側是 Namecheap／cPanel 的 DNS 記錄表，右側是 Cloudflare 掃描結果表，中間以箭頭和打勾、驚嘆號標出逐筆比對結果；表格欄位顯示「類型、名稱、值、用途」，漏掉的 TXT 與 MX 記錄用橘色標示。整體為白底搭配藍色與橘色，風格乾淨，類似顧問報告的資訊圖表)

### 網站解析與代理設定的核對重點

網站相關記錄主要是 A 記錄（網域指向 IPv4 位址）、AAAA 記錄（指向 IPv6 位址）和 CNAME 記錄（網域指向另一個網域名稱）。Cloudflare 上這三種記錄可以選擇**代理（Proxied，橘色雲朵）**或**僅 DNS（DNS only，灰色雲朵）**。開啟代理後，訪客的流量會先經過 Cloudflare 再送到主機，才能用到快取與防護功能。

| 記錄用途 | 目前值要核對什麼 | 切換後確認方式 |
| --- | --- | --- |
| 根網域 `@`（A/AAAA） | 主機商後台的 IP 是否與備份一致，主機換過的話要用新 IP | 開啟 `https://你的網域`，確認出現的是正確網站 |
| `www`（CNAME 或 A） | 指向根網域還是主機商提供的主機名稱 | 開啟 `https://www.你的網域`，確認導向正確版本 |
| 主機控制台、FTP、SSH 子網域 | 通常直接指向主機 IP | 用 DNS 查詢工具確認解析正確，連線測試 |
| SaaS 網站（Shopify、Webflow 等） | 平台指定的 CNAME 目標 | 在平台後台看網域連線狀態 |
| 網域驗證用 CNAME | 驗證服務給的值 | 回到該服務重新驗證 |

代理設定可以參考這幾個原則：

- **一般網站流量**（HTTP/HTTPS）可以開代理。
- **非網頁服務**，例如 FTP、SSH、郵件主機名稱（`mail.你的網域`），請設為僅 DNS。代理只處理網頁流量，這類服務開了會連不上。
- **用來證明網域擁有權的 CNAME** 與 **SaaS 平台託管的網站**，Cloudflare 建議保持僅 DNS。部分平台需要直接看到 DNS 指向才能簽發憑證。
- 同一個主機名稱有多筆 A/AAAA 記錄時，只要其中一筆開了代理，Cloudflare 會把整組都當成代理處理。

（資料來源：[Cloudflare：Proxy status](https://developers.cloudflare.com/dns/proxy-status/)）

### 電子郵件與驗證記錄不可漏掉

網站打不開很快會有人發現，信箱出問題卻常常要等客戶反映才知道。下面這些記錄務必逐筆核對：

| 記錄類型 | 常見用途 | 容易漏掉的原因 |
| --- | --- | --- |
| MX | 指定收信伺服器（Google Workspace、Microsoft 365、Zoho、主機信箱） | 優先順序數值沒帶到，或主機信箱的 MX 指向已失效的 cPanel 網域 |
| TXT（SPF） | 宣告哪些伺服器可以用你的網域寄信 | 多個寄信服務合併在同一筆，複製時被截斷 |
| TXT／CNAME（DKIM） | 郵件數位簽章 | 名稱含有 selector，自動掃描抓不到 |
| TXT（DMARC） | 郵件驗證失敗時的處理政策 | 名稱是 `_dmarc`，常被漏掉 |
| TXT（網域驗證） | Google Search Console、Meta、Microsoft 等擁有權驗證 | 驗證完就被遺忘，切換後資源可能失去驗證 |
| SRV | Microsoft 365 等服務的自動設定、通訊服務 | 格式欄位多（服務、協定、權重、連接埠），手動輸入容易出錯 |

特別要注意兩件事：

- **郵件記錄無法代理**：MX 與 TXT 在 Cloudflare 上一律是僅 DNS。MX 指向的主機名稱（例如 `mail.你的網域`）如果是一筆 A 記錄，這筆 A 記錄也要設為僅 DNS，不然收信會失敗。
- **cPanel 的記錄不會自動跟過來**：使用 Namecheap 主機方案附的信箱時，MX 和 SPF 原本由 cPanel 的 DNS 區域提供，切換後要在 Cloudflare 手動建立一樣的設定。

切換完成後請實際測試：用外部信箱（例如個人 Gmail）寄一封信到公司信箱，再從公司信箱回寄一封，打開郵件原始碼看 SPF、DKIM、DMARC 是否都顯示通過。也要回到 Google Search Console 確認網域資源仍是已驗證狀態。

## Namecheap Cloudflare 設定流程

每個步驟都以動作、必要條件與完成確認整理。介面名稱依 Cloudflare 與 Namecheap 官方文件描述（2026 年 9 月查核）；介面改版後，文字位置可能略有不同。

(加入圖片：Namecheap 與 Cloudflare 串接流程圖。由左至右四個步驟卡片：「Cloudflare 新增網域」→「檢查 DNS 掃描結果」→「複製指定名稱伺服器」→「Namecheap 設定 Custom DNS」，每張卡片下方有小勾選清單；兩個平台以各自代表色區分，Cloudflare 橘色、Namecheap 深橘紅色，背景淺灰，扁平化插圖風格，卡片之間用虛線箭頭連接)

**步驟 1：在 Cloudflare 新增網域**

- **動作**：登入 Cloudflare 儀表板，進入「Domains」，選擇「Onboard a domain」，輸入根網域（例如 `example.com`，不要加 www 或 https），再選擇方案。一般網站可以先用免費方案。
- **必要條件**：已經有 Cloudflare 帳號；已經完成前面的 DNS 備份；網域的 DNSSEC 已關閉。
- **完成確認**：Cloudflare 開始掃描既有 DNS 記錄，並進入記錄檢查畫面。

**步驟 2：檢查掃描出的 DNS 記錄**

- **動作**：把掃描結果和備份試算表逐筆比對。缺的記錄手動新增，值不對的就修正，多出來或已經不用的記錄確認後再刪除。依前面的原則設定每筆記錄的代理狀態。
- **必要條件**：手邊有完整的備份記錄與用途標註。
- **完成確認**：根網域、www、MX、SPF、DKIM、DMARC 和所有驗證記錄都已出現在 Cloudflare，值與備份一致。

**步驟 3：取得 Cloudflare 指定的名稱伺服器**

- **動作**：完成記錄檢查後，Cloudflare 會提供兩組名稱伺服器，格式像 `xxx.ns.cloudflare.com`。請直接複製，不要手動輸入。
- **必要條件**：每個帳號分配到的名稱伺服器可能不同，請以自己帳號畫面上顯示的為準，不要照抄教學或別人的截圖。
- **完成確認**：兩組名稱伺服器已貼到記事本備用，拼字完全正確。

**步驟 4：回到 Namecheap 設定 Custom DNS 並儲存**

- **動作**：登入 Namecheap，進入「Domain List」，點選網域旁的「Manage」。在「Domain」分頁找到 Nameservers 下拉選單，改選 Custom DNS，刪掉原本的名稱伺服器，填入 Cloudflare 提供的兩組，再點確認儲存。
- **必要條件**：名稱伺服器欄位只能留 Cloudflare 的兩組，不要和 Namecheap 或主機商的名稱伺服器混用。
- **完成確認**：頁面顯示已儲存，Nameservers 欄位顯示 Custom DNS 和這兩組 Cloudflare 名稱伺服器。

（資料來源：[Cloudflare：Full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)、[Namecheap：How to set up DNS records in a Cloudflare account](https://www.namecheap.com/support/knowledgebase/article.aspx/9607/2210/how-to-set-up-dns-records-for-your-domain-in-a-cloudflare-account/)、[Namecheap：Managing DNSSEC for domains pointed to Custom DNS](https://www.namecheap.com/support/knowledgebase/article.aspx/9722/2232/managing-dnssec-for-domains-pointed-to-custom-dns/)）

### 回到 Cloudflare 驗證名稱伺服器與 DNS 狀態

名稱伺服器儲存後不會馬上全球生效，中間會有一段**傳播期**（Propagation，各地 DNS 伺服器更新快取的時間）。Cloudflare 表示最長可能需要 24 小時，Namecheap 則提醒部分地區 ISP 的快取可能要 24 到 48 小時才更新。

傳播期間常看到這些狀況：

- **Cloudflare 顯示「Pending Nameserver Update」**：Cloudflare 還沒偵測到名稱伺服器的變更，這是正常的等待狀態。
- **你看到新設定，同事看到舊網站**：各地的 DNS 快取更新時間不同。
- **手機 4G 能開，公司網路打不開（或相反）**：不同 ISP 的 DNS 解析器更新進度不一樣。

建議的驗證做法：

1. 用 [whatsmydns.net](https://www.whatsmydns.net/) 查詢網域的 NS 記錄，看各地是否已經回傳 Cloudflare 的名稱伺服器。
2. 在電腦上執行 `nslookup -type=ns 你的網域` 或 `dig NS 你的網域`，確認查詢結果。
3. 等 Cloudflare 的網域狀態變成 **Active**，並收到啟用通知信。
4. **狀態變成 Active 後再檢查一次**：開啟網站首頁和 www、看 DNS 記錄是否和備份一致、測試寄收信。

判斷有沒有生效，看的是 Cloudflare 的狀態和實際查詢結果。只等「24 小時應該好了」就收工，漏掉的記錄可能要到客戶反映才會發現。超過 48 小時仍是 Pending，通常是名稱伺服器拼錯、多填了舊的名稱伺服器，或 DNSSEC 沒有關閉。（資料來源：[Cloudflare：Full setup](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)）

## 切換完成後，用服務影響排序排錯

己見室協助客戶切換 DNS 時，排錯順序是照「對營收和使用者的影響大小」來排，而不是看到哪裡壞就先修哪裡。傳播期間最怕的是急著改設定：這邊改一筆、那邊又改回來，各地快取裡同時存著好幾個版本，連原本正常的服務也跟著不穩。

(加入圖片：切換後排錯優先順序的倒金字塔圖。由上到下四層：「1 網站可達性」「2 HTTPS 與重新導向」「3 表單與第三方服務」「4 郵件與其他子網域」，上層寬、顏色深紅，往下漸窄、漸變成淺藍；右側附一個小提醒框寫「先比對備份，再修改」。簡潔商務風格，白底)

建議照這個順序檢查：

1. **網站可達性**
   - 檢查項目：根網域、www 是否打得開，內容是否為正確的網站。
   - 常見原因：A 記錄 IP 錯誤、www 記錄漏掉、主機防火牆擋掉了 Cloudflare 的 IP。
   - SEO 影響：網站長時間無法連線，Googlebot 會抓到錯誤，GSC 的「網頁索引」和「檢索統計資料」報表可能出現異常。

1. **HTTPS 與重新導向**
   - 檢查項目：是否出現「ERR_TOO_MANY_REDIRECTS」（重新導向次數過多）、憑證錯誤，以及 http→https、非 www→www 是否只轉一次。
   - 常見原因：Cloudflare 的 SSL/TLS 加密模式設成 Flexible，主機又強制轉 HTTPS，就會形成無限迴圈。Cloudflare 建議改用 Full 或 Full (strict)，並確認主機已安裝 SSL 憑證。
   - SEO 影響：重新導向鏈過長或形成迴圈，會浪費檢索資源，嚴重時頁面無法被索引。

1. **表單或第三方服務**
   - 檢查項目：聯絡表單、結帳金流、會員登入、API、GA4 事件是否正常送出。
   - 常見原因：驗證用 CNAME 被設成代理、第三方服務的 IP 白名單還是舊設定、Cloudflare 安全規則擋掉了回呼（Webhook）請求。
   - 追蹤影響：GA4 的轉換數突然掉到零時，先確認表單送出這個動作本身有沒有成功。

1. **郵件與其他子網域**
   - 檢查項目：寄收信、SPF/DKIM/DMARC 驗證結果，以及 `mail`、`shop`、`blog` 等子網域。
   - 常見原因：MX 或 TXT 記錄漏帶、郵件主機名稱被設成代理。

每個項目都照同一個修正流程處理：

1. **先比對備份**：找出這個服務用到的記錄，對照 Cloudflare 上現在的值。
2. **確認是設定錯還是還在傳播**：用 whatsmydns.net 看各地的解析結果。多數地區已經正確，就繼續等；連 Cloudflare 上的值都錯，才需要修改。
3. **一次只改一筆，並寫下修改紀錄**：記下時間、記錄、舊值、新值，改完等 TTL（記錄的快取時間）過了再驗證。
4. **確認修好再往下一項**：避免同時改好幾個地方，找不出是哪一筆起了作用。

（資料來源：[Cloudflare：ERR_TOO_MANY_REDIRECTS](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)）

## 常見問題

### Namecheap Cloudflare 串接後，網域是不是已經轉移了

沒有。切換名稱伺服器只是把 DNS 的管理位置搬到 Cloudflare，網域的註冊商還是 Namecheap，續費通知與帳單也照舊由 Namecheap 寄出。想確認的話，可以登入 Namecheap 看 Domain List，網域仍列在清單上、可以設定續費，就代表註冊還在 Namecheap。也可以用 WHOIS 查詢工具查網域，「Registrar」欄位顯示的就是目前的註冊商。記得網域到期前仍要在 Namecheap 續費，不然 Cloudflare 上的設定也會跟著失效。

### 切換名稱伺服器後，為什麼網站正常但信箱不能用

最常見的原因是 MX、SPF 的 TXT，或 DKIM、DMARC 等郵件記錄沒有完整帶進 Cloudflare。自動掃描常抓不到名稱不固定的 DKIM 記錄；原本由 cPanel 提供的郵件記錄，切換後也不會再生效。另一個常見狀況是郵件主機名稱（例如 `mail.你的網域`）被設成代理，收信連線會失敗。處理方式是拿切換前的備份逐筆核對，把缺的記錄補上、代理改成僅 DNS，再從外部信箱寄收信測試，並查看郵件原始碼的 SPF、DKIM、DMARC 驗證結果。

### 什麼情況才需要把 Namecheap 網域轉移到 Cloudflare

適合想把續費、帳單和 DNS 集中在同一個平台管理，而且已經確認網域符合轉移資格的人。轉移前要滿足幾個條件：網域註冊或上次轉移滿 60 天、已在 Cloudflare 上啟用、已解除網域鎖並從註冊人信箱收到授權碼，而且 DNSSEC 已關閉。轉移時通常會從原到期日延長一年並收取續費，費用依後綴而定。有兩個風險要先想清楚：Cloudflare Registrar 不支援所有國家碼後綴，而轉移後網域必須使用 Cloudflare 名稱伺服器，日後想換 DNS 服務就得再轉出一次。只是想使用 CDN 或防護功能的話，保留在 Namecheap、只切換 DNS 就夠了。（資料來源：[Cloudflare：Transfer your domain to Cloudflare](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)、[Cloudflare Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)）

---

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudflare Registrar FAQ](https://developers.cloudflare.com/registrar/faq/)：驗證 Cloudflare Registrar 網域必須使用 Cloudflare 名稱伺服器、轉移等待時間與續期規則。
- [Cloudflare：Transfer your domain to Cloudflare](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)：驗證轉移前置條件與 Cloudflare full setup 要求。
- [Cloudflare：Change your nameservers（Full setup）](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)：驗證新增網域、DNS 記錄檢查與名稱伺服器切換流程。
- [Cloudflare：Proxy status](https://developers.cloudflare.com/dns/proxy-status/)：驗證 DNS-only 與 Proxied 的適用範圍。
- [Cloudflare：ERR_TOO_MANY_REDIRECTS](https://developers.cloudflare.com/ssl/troubleshooting/too-many-redirects/)：驗證 Flexible SSL/TLS 與來源站強制 HTTPS 造成的重新導向迴圈。
- [Namecheap：How to set up DNS records in a Cloudflare account](https://www.namecheap.com/support/knowledgebase/article.aspx/9607/2210/how-to-set-up-dns-records-for-your-domain-in-a-cloudflare-account/)：驗證 Namecheap Custom DNS 切換與 DNS 記錄重建注意事項。
