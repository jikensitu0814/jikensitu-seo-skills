# SSL憑證是什麼？HTTPS 加密、類型與選擇重點

[己見室原文](https://jikensitu.com/seo-knowledge/ssl-certificate/) · 2026-12-17 UTC · [主題參考](../../references/dns.md)

HTTPS 連線會使用 SSL/TLS 憑證驗證網站身分。憑證將網域名稱與公開金鑰綁在一起，瀏覽器在 TLS 交握時核對憑證，並與伺服器協商這次連線使用的加密金鑰。憑證過期或與網域不符時，瀏覽器可能顯示安全警告。[MDN 的 TLS 連線說明](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)

選憑證時，先確認主機能否自動續期、由誰查看續期結果，以及是否需要驗證公司或組織身分。網站只需證明網域控制權、主機可自動續期時，可以採用 [Let’s Encrypt 的免費 DV 憑證](https://letsencrypt.org/docs/faq/)。需要在憑證上呈現經驗證的組織資訊時，可選擇 OV 或 EV 付費方案。傳輸的加密強度取決於瀏覽器和伺服器協商採用的 TLS 版本及加密演算法。

## SSL 憑證如何保護網站資料

SSL 憑證是一份數位文件，把網域名稱和一組公開金鑰綁在一起，由受信任的憑證授權單位簽發。瀏覽器連到網站時，會用這份文件確認網站身分，再和伺服器協商出一把加密金鑰，之後傳送的資料就改用加密形式。

名稱上有個容易混淆的地方。SSL（Secure Sockets Layer）是 1990 年代 Netscape 開發的加密協定，後來由 TLS（Transport Layer Security）接替。SSL 2.0、3.0 早就因為安全漏洞被淘汰，現在網站實際用的是 TLS 1.2 或 TLS 1.3。「SSL 憑證」這個叫法用得太久，憑證商、主機商和大部分教學也都沿用，所以一直留了下來。憑證本身和協定版本是分開的，同一張憑證可以搭配 TLS 1.2 或 1.3 使用，要用哪個版本由伺服器設定決定。（資料來源：[RFC 8446 – TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446)）

簡單來說，憑證在一次 HTTPS 連線中負責三件事：

| 功能 | 白話說明 | 沒有它會怎樣 |
| --- | --- | --- |
| 加密（Confidentiality） | 表單、密碼、Cookie 等資料在傳輸過程中變成亂碼 | 同一個 Wi-Fi 下的第三方可能攔截明文資料 |
| 完整性（Integrity） | 資料在傳送途中被竄改會被偵測到 | 網頁可能被植入廣告或惡意程式碼 |
| 身分驗證（Authentication） | 確認伺服器擁有這個網域的合法憑證 | 使用者可能連到偽裝成原網站的伺服器 |

建立加密連線的過程叫做 TLS 握手（TLS Handshake），大致流程如下：

延伸閱讀｜[TLS 握手流程](https://jikensitu.com/seo-knowledge/tls-handshake/)

1. 瀏覽器向伺服器發出連線請求，告知支援的 TLS 版本與加密演算法。
2. 伺服器回傳自己的憑證，以及選定的協定版本與演算法。
3. 瀏覽器檢查憑證：網域是否相符、是否在有效期限內、簽發者是否在信任清單中。
4. 雙方透過金鑰交換機制算出一把只屬於這次連線的工作階段金鑰。
5. 之後的網頁內容、表單資料都用這把金鑰加密傳輸。

TLS 1.3 減少了完整握手所需的往返，且移除了多項舊式加密設計。對 SEO 來說，Google 在 2014 年宣布將 HTTPS 納入排名信號；實務上更直接的影響常是憑證警告造成使用者不願繼續瀏覽。（資料來源：[Google 搜尋中心 – HTTPS as a ranking signal](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)）

## 憑證、HTTPS 與網站信任之間的關係

瀏覽器為什麼相信一張憑證？這要靠公開金鑰、私密金鑰、憑證授權單位和信任鏈一起運作。

**公開金鑰與私密金鑰**是成對產生的。公開金鑰放在憑證裡，任何人都能取得；私密金鑰只存在網站伺服器上，絕對不能外流。在非對稱式密碼運算中，公開金鑰可驗證由對應私密金鑰產生的數位簽章；伺服器在握手時證明自己持有私密金鑰，瀏覽器便能確認它是憑證真正的持有者。私密金鑰一旦外洩，攻擊者可能冒充網站，應立即依 CA 的撤銷程序處理並重新申請憑證。

**憑證授權單位（Certificate Authority，CA）**負責簽發憑證，例如 Let's Encrypt、DigiCert、Sectigo、GlobalSign。CA 在簽發前會確認申請者確實控制這個網域；驗證層級較高的憑證還會查核組織資料，確認後再用 CA 自己的私密金鑰替憑證簽章。

**信任鏈（Chain of Trust）**把這些角色串起來，通常分成三層：

| 層級 | 角色 | 存放位置 |
| --- | --- | --- |
| 根憑證（Root CA） | 信任的起點，由 CA 嚴格保管 | 預先內建在作業系統或瀏覽器的信任清單 |
| 中繼憑證（Intermediate CA） | 由根憑證簽發，實際負責簽發網站憑證 | 需由網站伺服器一併提供 |
| 網站憑證（Leaf / End-entity） | 綁定你的網域與公開金鑰 | 安裝在網站伺服器上 |

瀏覽器拿到網站憑證後會往上追：網站憑證由哪張中繼憑證簽發，中繼憑證又由哪張根憑證簽發，一路追到內建的根憑證就算驗證成功。實務上若伺服器沒有提供完整中繼憑證鏈，某些已快取中繼憑證的環境可能暫時看似正常，其他裝置或 API 用戶端仍可能回報憑證錯誤。以 Let's Encrypt 為例，ACME 用戶端下載的新憑證會連同中繼憑證鏈提供，部署時應一併設定。（資料來源：[Let's Encrypt – Chains of Trust](https://letsencrypt.org/certificates/)）

還有一件事要搞清楚：**HTTPS 只保護傳輸過程，不保證網站內容安全**。釣魚網站同樣可能申請到公開信任的憑證，網址列也會使用 HTTPS。憑證證明的是你連上了這個網域，而且傳輸過程有加密；網站經營者是否可信、網頁有沒有被植入惡意程式、後台是否存在漏洞，仍須依其他安全措施判斷。Chrome 已以中性的網站控制圖示取代鎖頭圖示，並持續將明文 HTTP 標示為不安全，避免使用者把鎖頭解讀成整個網站都可信。（資料來源：[Chromium Blog – An update on the lock icon](https://blog.chromium.org/2023/05/an-update-on-lock-icon.html)）

## SSL 憑證怎麼選才符合網站需求

選憑證時，建議從下面五個項目依序判斷，最後再比價格。

**1. 驗證層級**

| 類型 | 驗證內容 | 簽發速度 | 適合情境 |
| --- | --- | --- | --- |
| DV（Domain Validation） | 只確認申請者控制該網域 | 通常可自動化並快速簽發 | 部落格、形象網站、內容型網站、多數中小企業官網 |
| OV（Organization Validation） | 另外查核公司登記資料 | 通常數個工作天 | 企業官網、需在憑證中顯示組織名稱的 B2B 服務 |
| EV（Extended Validation） | 最嚴格的組織與法律實體審查 | 較長，需補交文件 | 金融、支付，或內部法遵有明確要求的單位 |

DV、OV、EV 的加密協定強度沒有差別，差異在憑證裡記錄的身分資訊與驗證流程。瀏覽器目前不再以網址列的綠色公司名稱凸顯 EV，因此一般網站是否採用 EV，應依交易對象、法遵或採購要求判斷。

**2. 網域數量**

- **單一網域憑證**：保護一個完整網域，例如 `www.example.com`。
- **多網域憑證（SAN / UCC）**：一張憑證涵蓋多個不同網域，例如 `example.com`、`example.com.tw`、`brand-shop.com`，適合同時經營多個品牌站或多國網域的企業。

**3. 萬用字元需求**

萬用字元憑證（Wildcard）寫成 `*.example.com`，可以涵蓋同一層的所有子網域，例如 `blog.example.com`、`shop.example.com`。有兩個限制要注意：它只涵蓋一層，`a.b.example.com` 不在範圍內；另外，以 Let's Encrypt 申請萬用字元憑證必須使用 DNS-01 驗證。子網域經常增加的網站，例如會替每個客戶開子網域的 SaaS 服務，使用萬用字元憑證較省事；若在多台伺服器部署同一把私密金鑰，任一部署點遭入侵時，影響範圍也會擴大。（資料來源：[Let's Encrypt – Challenge Types](https://letsencrypt.org/docs/challenge-types/)）

**4. 部署方式**

- 使用 Cloudflare 等 CDN、Vercel、Netlify 或主機商後台時，憑證通常可以一鍵啟用，也會自動續約。
- 自架伺服器（Nginx、Apache、IIS）可以用 ACME 用戶端（如 Certbot）自動申請和更新。
- 如果經過 CDN 或負載平衡器，要分清楚「訪客到 CDN」和「CDN 到原始伺服器」是兩段連線，兩段都應該加密。

**5. 續約與維運**

這一項最容易被低估。CA/Browser Forum 的 SC-081v3 決議已排定公開信任 TLS 憑證最長效期：2026 年 3 月 15 日起為 200 天、2027 年 3 月 15 日起為 100 天、2029 年 3 月 15 日起為 47 天。人工續約的網站更容易因期限縮短而出錯，選方案時應優先確認是否支援自動化續約。（資料來源：[CA/Browser Forum – Ballot SC081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)）

價格部分，各 CA 和經銷商的定價、多年期方案、保固額度和附加服務差異很大，也常常調整。比較時看同一驗證層級、同一網域涵蓋範圍的條件就好，不必把低價或高價當成判斷安全性的依據。

### 免費憑證與付費憑證要看哪些差異

免費和付費的公開信任憑證可使用相同的現代 TLS 加密技術，瀏覽器對有效憑證的信任機制也相同。兩者真正的差別在於驗證層級、支援服務，以及出問題時由誰負責處理。

| 比較項目 | 免費憑證（如 Let's Encrypt、主機商內建） | 付費憑證（如 DigiCert、Sectigo、GlobalSign） |
| --- | --- | --- |
| 驗證層級 | 多為 DV | DV、OV、EV 皆有 |
| 效期與續約 | 效期短，設計上就是要自動續約 | 受產業規範的效期上限約束，可搭配多年期訂閱 |
| 驗證方式 | ACME 協定自動完成 HTTP、TLS-ALPN 或 DNS 驗證 | 可自動化，也可人工審查組織文件 |
| 技術支援 | 社群論壇、主機商客服 | CA 或經銷商提供客服與安裝協助 |
| 保固 | 無 | 通常附有簽發錯誤的保固額度 |
| 維運責任 | 自動化流程壞掉時需自行排查 | 仍需自行部署，但可取得廠商協助 |

Let's Encrypt 目前 classic 預設 profile 的憑證效期是 90 天，官方已公布縮短時程：2027 年 2 月 10 日起預設改為 64 天，2028 年 2 月 16 日起再縮短為 45 天。用免費憑證的網站幾乎一定要靠自動續約；排程失效、DNS 設定改動，或伺服器搬家後忘了重裝 ACME 用戶端，都可能導致憑證過期。（資料來源：[Let's Encrypt – Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45)）

依情境判斷的話：

- **內容網站、部落格、形象官網**：用 DV 免費憑證就足夠，重點放在確認自動續約穩定運作。
- **電商網站**：DV 憑證就能滿足加密需求。如果金流合作方、資安稽核或企業客戶要求提供組織驗證，再考慮 OV。
- **金融、醫療、政府或大型企業**：通常受法遵或採購規範約束，OV / EV 搭配廠商支援和保固比較符合內部流程要求。
- **沒有專職工程師的中小企業**：主機商或 CDN 內建的自動憑證反而最省事，比自行購買再手動安裝更不容易出錯。

## 憑證上線後，先檢查這些維運風險

憑證裝好、網址列出現 HTTPS 之後，還有不少問題會在上線後幾週甚至幾個月才浮現。己見室在做網站健檢時，會依照下面四個方向逐一排查。

**1. 到期與續約**

- 列出網站用到的所有憑證，包括主網域、子網域、API 端點、CDN 和郵件伺服器，記下各自的到期日。
- 確認自動續約真的有在跑。實際檢查憑證的簽發日期，確認它有定期更新，別只看排程有沒有設定。
- 網站搬家、換主機或改 DNS 之後，要重新確認續約流程仍然有效，這是憑證過期常見的原因。

**2. 憑證鏈完整性**

- 確認伺服器有提供完整的中繼憑證，除了桌機 Chrome，也要用行動裝置和不同瀏覽器實際測試。
- 可以用 SSL Labs 的 SSL Server Test 檢查，報告中若出現「Chain issues: Incomplete」，就代表需要補上中繼憑證。
- 同時確認伺服器已停用 TLS 1.0、1.1，只保留 TLS 1.2 與 1.3。

**3. 網域覆蓋範圍**

- `example.com` 和 `www.example.com` 是否都在憑證涵蓋範圍內？只涵蓋其中一個的話，另一個網址會出現憑證錯誤。
- 新開的子網域（活動頁、測試站、多語系站）有沒有申請憑證？
- HTTP 是否都以 301 轉址到 HTTPS，而且轉址只跳一次，沒有形成 HTTP → HTTPS → www → 最終網址的多段轉址鏈？這也會影響 Google 檢索效率與頁面速度。

**4. 混合內容（Mixed Content）**

混合內容是指 HTTPS 頁面裡還載入 HTTP 資源，例如圖片、JavaScript、CSS 或 iframe。瀏覽器會自動升級部分資源或直接封鎖不安全請求，結果可能是圖片破圖、表單失效或追蹤碼沒觸發；若涉及腳本、iframe 或表單，轉換資料也可能出現缺口。網站從 HTTP 搬到 HTTPS 後，資料庫裡寫死的舊網址是常見來源。（資料來源：[MDN – Mixed content](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content)）

這時可以先檢查：

- 在瀏覽器開發者工具的 Console 搜尋「Mixed Content」警告。
- 用 Screaming Frog 等爬蟲工具掃描全站，篩選 HTTP 資源連結。
- 更新 CMS 資料庫中的舊網址、佈景主題和外掛裡寫死的資源路徑。
- 檢查 canonical、hreflang、XML Sitemap 是否都已改成 HTTPS 網址，並在 Google Search Console 確認 HTTPS 版本的資源已完成驗證。

**建立監控與更新流程**

上面的檢查做一次不夠，憑證效期縮短之後更是如此。建議可以從這幾件事開始：

1. 使用 UptimeRobot、Better Stack 等監控服務，設定在憑證到期前 30 天、14 天、7 天發出通知。
2. 把通知寄到團隊共用信箱或 Slack 頻道，避免負責人離職或休假時沒人收到。
3. 每次改版、換主機、改 DNS 後，把憑證檢查列入上線檢查清單。
4. 每季用 SSL Labs 重新掃描一次，順便確認協定版本和加密套件設定。

## 常見問題

### SSL 和 TLS 有什麼差別

TLS 是 SSL 的後繼協定，現在網站實際使用的都是 TLS，「SSL」只是一直沿用下來的通稱。SSL 2.0、3.0 早已被證實不安全，TLS 1.0 與 1.1 也在 2021 年由 IETF 正式宣告棄用。伺服器建議只啟用 TLS 1.2 和 TLS 1.3，並關閉所有更舊的協定版本。（資料來源：[RFC 8996 – Deprecating TLS 1.0 and TLS 1.1](https://www.rfc-editor.org/rfc/rfc8996)）

### 有 SSL 憑證就不會被駭嗎

不會。SSL 憑證保護的是資料在傳輸途中不被竊聽或竄改，並讓瀏覽器確認網站身分。網站本身的漏洞它防不了，像是 WordPress 外掛沒更新、後台密碼太弱、伺服器權限設定錯誤、SQL Injection 等等，都和憑證無關。完整的防護至少要搭配：

- 定期更新 CMS、外掛、佈景主題與伺服器套件。
- 後台啟用雙重驗證，並依角色限制存取權限。
- 部署 WAF（網站應用程式防火牆）並定期備份。
- 監控異常登入與檔案變動。

### SSL 憑證過期會怎樣

憑證一過期，瀏覽器會跳出全頁警告，例如 Chrome 的「你的連線不是私人連線」，大多數訪客看到就直接離開。API 串接、App 呼叫和金流回呼也可能因為憑證驗證失敗而中斷。Googlebot 遇到持續的連線可用性問題時，無法依需求擷取網站內容，長期可能影響索引與搜尋表現。（資料來源：[Google 搜尋中心 – 排解檢索錯誤](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)）

預防方法是建立到期提醒，並定期確認續約真的成功。每次自動續約後，請核對新憑證的簽發日期與到期日。如果已經過期，就儘快重新申請或手動觸發續約，裝好後再用 SSL Labs 或瀏覽器確認憑證鏈完整、到期日已更新。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 8446 – TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446)：驗證 TLS 的機密性、完整性、身分驗證與握手設計。
- [RFC 8996 – Deprecating TLS 1.0 and TLS 1.1](https://www.rfc-editor.org/rfc/rfc8996)：驗證 TLS 1.0、1.1 已遭 IETF 正式棄用。
- [CA/Browser Forum – Ballot SC081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)：驗證公開信任 TLS 憑證效期縮短時程。
- [Let's Encrypt – Decreasing Certificate Lifetimes to 45 Days](https://letsencrypt.org/2025/12/02/from-90-to-45)：驗證 Let's Encrypt 預設 profile 的 64 天、45 天調整日期。
- [Let's Encrypt – Chains of Trust](https://letsencrypt.org/certificates/)：驗證網站憑證與中繼憑證鏈的部署方式。
- [Let's Encrypt – Challenge Types](https://letsencrypt.org/docs/challenge-types/)：驗證萬用字元憑證的 DNS-01 驗證需求。
- [Google 搜尋中心 – HTTPS as a ranking signal](https://developers.google.com/search/blog/2014/08/https-as-ranking-signal)：驗證 HTTPS 為 Google 公開宣布的排名信號。
- [Google 搜尋中心 – 排解檢索錯誤](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)：驗證網站可用性問題對 Googlebot 檢索的影響。
- [MDN – Mixed content](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content)：驗證瀏覽器處理 HTTP 混合內容的行為與風險。
- [Chromium Blog – An update on the lock icon](https://blog.chromium.org/2023/05/an-update-on-lock-icon.html)：驗證 Chrome 對鎖頭圖示與 HTTP 不安全標示的調整。
