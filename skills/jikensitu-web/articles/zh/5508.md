# TLS handshake 是什麼？HTTPS 連線建立流程與錯誤排查

[己見室原文](https://jikensitu.com/seo-knowledge/tls-handshake/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

網站突然跳出「您的連線不是私人連線」、Chrome 顯示 `ERR_SSL_VERSION_OR_CIPHER_MISMATCH`，或伺服器日誌出現 TLS handshake failed，很多人會先懷疑憑證過期。實務上，憑證仍在有效期內的故障也很常見，例如憑證鏈不完整、可用的 TLS 版本或加密組合不相容，或 CDN 與原始主機之間的加密設定不一致。

理解瀏覽器連上 HTTPS 網站時的協商階段，有助於由錯誤訊息縮小排查範圍。若 TLS 連線無法建立，Googlebot 便無法取得成功的 HTTP 回應，網站可近用性與索引都可能受影響；可用 Search Console 的 Crawl Stats、網頁索引與網址檢查工具交叉確認實際狀況。

## TLS handshake 如何建立安全連線

TLS handshake 是瀏覽器與伺服器在傳送任何網頁內容之前完成的協商程序。雙方會談定協定版本、可用的加密參數、伺服器身分，以及本次連線用來保護資料的金鑰；完成後，HTTP 標頭與內容才會透過 TLS 保護傳輸。

協定版本協商讓雙方採用相容且安全的規則。TLS 1.3 是目前標準且廣泛使用的版本，TLS 1.2 仍在許多網站部署；TLS 1.0 與 1.1 已不應再啟用。[MDN 的 TLS 說明](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)也指出這些版本的建議方向。加密參數的協商會選擇雙方都支援的安全組合；在 TLS 1.2 及更早版本，cipher suite 會涵蓋金鑰交換、驗證、對稱加密與訊息驗證等演算法，而 TLS 1.3 的 cipher suite 僅指定對稱加密與雜湊，身分驗證與金鑰協商改由其他握手欄位決定。[RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html)對此有完整定義。

憑證驗證處理的是身分問題。伺服器出示由憑證機構簽發的憑證，瀏覽器會檢查簽發鏈是否可信、憑證是否在有效期間，以及憑證的網域名稱是否涵蓋目前連線的主機；撤銷狀態的檢查方式則依瀏覽器與平台政策而異。缺少可信身分驗證時，使用者無法確認加密的對象，會提高中間人攻擊的風險。

金鑰交換讓雙方在公開網路上推導出本次連線專用的對稱金鑰。採用 (EC)DHE 的現代握手可提供前向保密：即使日後伺服器的長期私鑰外洩，先前錄下且已完成的連線通常仍無法據此解密。實際效果仍取決於協商模式與部署設定。

TLS 1.3 的完整握手可在一個來回（1-RTT）完成。使用先前連線取得的 PSK 恢復連線時，客戶端可送出 0-RTT early data；這種資料不具完整前向保密與非重放保證，因此不應用於可能造成重複操作的請求。[RFC 8446 對 0-RTT 的安全限制](https://www.rfc-editor.org/rfc/rfc8446.html#section-2.3)有明確說明。TLS 1.3、session resumption 與 OCSP stapling 能減少部分連線或驗證等待時間，但網站的實際 LCP 仍要以現場資料與完整載入路徑評估。

### TLS handshake 的主要步驟

握手的每一步都在處理特定的安全條件或相容性問題；把階段與錯誤對應起來，能加快定位。

1. **ClientHello**：瀏覽器送出支援的 TLS 版本、cipher suite、一組隨機數，以及 SNI（Server Name Indication，也就是要連的網域名稱）。目前多數瀏覽器不再提供 TLS 1.0／1.1，伺服器也應避免啟用這些舊版協定。SNI 讓同一個 IP 上的多個網站各自出示正確憑證。
2. **ServerHello**：伺服器從客戶端提供的選項中選出協定版本與加密參數後回覆。若雙方沒有可用的共同選項，協商會在建立加密通道前失敗，瀏覽器通常會顯示版本或 cipher 不相容的錯誤。
3. **憑證與憑證鏈驗證**：伺服器送出自己的憑證及必要的中繼憑證，瀏覽器檢查簽章路徑、有效期與網域名稱。漏裝中繼憑證時，部分曾快取中繼憑證的裝置可能看似正常，未快取的用戶端則可能驗證失敗。
4. **金鑰協商**：雙方交換或確認金鑰交換參數，推導出本次連線專用的對稱金鑰。TLS 1.3 可在 ClientHello 先帶入 key share，因而省下一個來回；若伺服器需要不同群組，仍可能回覆 HelloRetryRequest。
5. **加密通道建立**：雙方互送 Finished 訊息，其中會驗證先前握手訊息的 transcript。任何一則握手訊息遭竄改都會導致驗證失敗，握手完成後才開始傳送 HTTP 請求。

SNI 在未啟用 Encrypted Client Hello（ECH）的情況下通常以明文出現在 ClientHello。若虛擬主機預設站台與目標網域對應錯誤，伺服器可能回傳不相符的憑證；表面上的憑證網域錯誤，根因可能是虛擬主機設定。

## TLS handshake failed 時先檢查什麼

排查可由公開可見的憑證狀態開始，再逐步檢查協定與伺服器設定。每排除一層再進入下一層，較容易確認是哪項變更生效。

**第一層：憑證有效期與網域涵蓋範圍。** 可用 [`openssl s_client`](https://docs.openssl.org/3.0/man1/openssl-s_client/) 搭配 `-connect example.com:443 -servername example.com` 查看伺服器實際回傳的憑證，確認 `notAfter` 與 Subject Alternative Name。萬用憑證 `*.example.com` 不涵蓋裸網域 `example.com`。自動續簽的環境還要確認服務已重新載入，否則執行中的 Nginx 或其他 TLS 終止服務仍可能使用舊憑證。

**第二層：憑證鏈是否完整。** 在同一個 `openssl s_client` 輸出中確認 Certificate chain 與驗證結果，並用與目標用戶端相近的受信任 CA bundle 測試。若出現 `verify error:num=20:unable to get local issuer certificate`，可能代表缺少可建立信任鏈的中繼憑證，也可能是測試端 CA bundle 不完整，需兩邊一併確認。伺服器設定應指向含必要中繼憑證的 fullchain 檔案。

**第三層：TLS 版本與 cipher suite。** 以 `openssl s_client -tls1_2` 與 `-tls1_3` 分別測試，記錄協商結果與伺服器 TLS 日誌。只有舊版能連線時，通常表示現代版本未正確啟用或中間設備改寫了協商；兩種測試都失敗時，還可能是 cipher 無交集、SNI、網路或服務端重設，不能只憑結果判定單一原因。

**第四層：伺服器系統時間。** 憑證驗證依賴時間判斷；主機時間落在憑證有效區間之外時，憑證會被視為尚未生效或已過期。容器環境、長時間未校時的虛擬機，或 NTP 服務異常都可能造成問題。用 `date -u` 對照可靠的 UTC 時間來源，確認偏差不會跨過憑證的 `notBefore` 或 `notAfter`。

**第五層：反向代理與中間設備。** Nginx、HAProxy、負載平衡器與 WAF 都可能終止 TLS 後再連往後端，實際上會形成兩段獨立連線。確認 `ssl_certificate` 是否指向完整鏈結檔案；若 Nginx 以 HTTPS 代理到上游，也確認 [`proxy_ssl_server_name on`](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ssl_server_name) 是否讓上游收到正確 SNI，並檢查健康檢查協定。企業 TLS 攔截設備可能替換憑證，應同時從受管理裝置與一般外部網路驗證。

### 不同錯誤訊息代表的優先處理方向

瀏覽器錯誤訊息能提供排查線索，卻不能單獨作為根因判定。將客戶端錯誤與伺服器端的 TLS 日誌對照，在兩者指向相同階段後再調整設定，判讀會更可靠。

| 錯誤訊息 | 可能關聯階段 | 優先確認方向 |
| --- | --- | --- |
| ERR_CERT_AUTHORITY_INVALID、NET::ERR_CERT_AUTHORITY_INVALID | 憑證驗證 | 憑證鏈是否完整、是否使用未受信任的憑證、企業 TLS 攔截是否介入 |
| ERR_CERT_DATE_INVALID | 憑證驗證 | 憑證有效期與用戶端／伺服器系統時間 |
| ERR_CERT_COMMON_NAME_INVALID | 憑證驗證 | SAN 是否涵蓋該網域、虛擬主機與 SNI 對應是否正確 |
| ERR_SSL_VERSION_OR_CIPHER_MISMATCH | 版本或加密參數協商 | 啟用的 TLS 版本與 cipher 設定，以及 CDN 或中間設備的相容性 |
| ERR_CONNECTION_CLOSED、handshake failure alert | 協商或傳輸中斷 | TLS 日誌、網路設備重設、服務重啟與資源限制 |
| Cloudflare 525 | Cloudflare 與原始主機的 TLS 握手 | Origin 是否接受 TLS 連線、443 埠、SNI、憑證與 cipher 相容性 |
| Cloudflare 526 | Cloudflare 驗證原始主機憑證 | Full (strict) 模式下的有效期、簽發者與主機名稱匹配 |

憑證鏈不完整時，TLS 連線可能已建立卻在身分驗證上失敗；版本或 cipher 不相容則可能在憑證驗證之前中斷。`openssl s_client` 的輸出、對應時間點的伺服器錯誤日誌，以及使用相同 SNI 的重測結果，能協助區分兩類問題。

失敗比例也很有判讀價值。所有用戶端都失敗時，優先檢查共用憑證、TLS 終止設定與原始主機可用性；只有特定裝置、地區或時段出錯時，則比對 CDN 節點、負載平衡器實例、舊版用戶端與來源網路。先統計失敗請求的 User-Agent、來源與時間，再回看對應設備日誌，通常比逐台猜測更有效率。

TLS 故障也會影響 Googlebot 取得網頁。Google 的技術需求要求可存取頁面回傳成功的 HTTP 200；修復後可先用網址檢查工具測試代表性網址，再以 Crawl Stats 與網頁索引報表確認可用性問題是否下降。Google 未保證重新抓取、索引或排名恢復的時間，因此應持續觀察。[Google 的可存取性要求](https://developers.google.com/search/docs/essentials/technical)與[爬行錯誤排查指引](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)提供了對應檢查方式。

修好後，可在 Search Console 對少量代表性網址使用網址檢查工具要求重新建立索引；若影響範圍大，更新 sitemap 也能協助 Google 發現網址。重新抓取需時數天到數週，提出要求不保證立即納入搜尋結果。[Google 的重新抓取說明](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)列出了限制與追蹤方式。

## 常見問題

### TLS handshake 失敗和 SSL 錯誤有何不同

SSL 是 TLS 的前身；SSL 3.0 及更早版本已因安全問題遭淘汰，公開網站應使用 TLS 1.2 或 TLS 1.3。不過業界仍常用「SSL 憑證」、`ssl_certificate` 設定名稱與含 SSL 字樣的錯誤代碼泛稱此類問題，因此日常溝通仍會看到「SSL 錯誤」這個說法。

「SSL 錯誤」可能涵蓋憑證過期、憑證鏈缺漏、混合內容、協定不相容或用戶端時間異常，發生階段與處理方式各不相同。排查時先確認連線停在協定協商、憑證驗證或後續 HTTP 載入的哪一段，再以瀏覽器開發者工具、`openssl s_client` 與伺服器日誌驗證，能讓問題描述與後續處置更精準。

### Cloudflare 也會造成 TLS handshake failed 嗎

會。使用 CDN 後，連線分成訪客到 Cloudflare 與 Cloudflare 到原始主機兩段，兩段各自完成 TLS。訪客端憑證正常但網站仍回傳 5xx 時，應另查 Cloudflare 到 Origin 的連線。

Cloudflare 的加密模式決定第二段連線的規則。Flexible 模式由 Cloudflare 以 HTTP 連往 Origin；Full 模式使用 HTTPS 但不驗證 Origin 憑證；Full (strict) 則會驗證 Origin 憑證。Cloudflare 建議可行時使用 Full (strict)。在 Full 或 Full (strict) 模式下，若 Cloudflare 無法與 Origin 完成 TLS 握手，會回傳 525；在 Full (strict) 下無法驗證 Origin 憑證時則回傳 526。[Cloudflare 的 525 說明](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/)、[526 說明](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)與[Full (strict) 設定要求](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/full-strict/)可用來核對條件。

驗證時要把兩段分開測。訪客端可用 `openssl s_client -connect yourdomain.com:443 -servername yourdomain.com` 觀察 Cloudflare 邊緣憑證；在已取得明確 Origin IP 且符合網路存取政策時，再以 `openssl s_client -connect <origin-ip>:443 -servername yourdomain.com` 直接測試原始主機。若網站流量持續經 Cloudflare Proxy，Cloudflare Origin CA 憑證可用於 Origin 與 Cloudflare 之間的驗證；它不是供一般瀏覽器直接信任的公開憑證。

盤點完兩段連線後，可將憑證到期、憑證鏈驗證與 Origin TLS 測試納入監控與部署檢查。每次調整 CDN 加密模式或更換主機後，重測同一組 SNI 與協定條件，能及早發現設定落差。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 8446：TLS 1.3](https://www.rfc-editor.org/rfc/rfc8446.html)：驗證 TLS 1.3 握手、cipher suite 與 0-RTT 的定義及限制。
- [MDN：Transport Layer Security](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)：驗證 TLS 版本與伺服器驗證的基礎說明。
- [OpenSSL s_client 文件](https://docs.openssl.org/3.0/man1/openssl-s_client/)：驗證憑證、SNI 與 TLS 版本測試指令用途。
- [Nginx proxy_ssl_server_name 文件](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_ssl_server_name)：驗證 HTTPS 上游代理的 SNI 設定。
- [Cloudflare 525](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-525/)與[526](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-526/)：驗證 Cloudflare 與 Origin 的 TLS 錯誤條件。
- [Google Search 技術需求](https://developers.google.com/search/docs/essentials/technical)與[爬行錯誤排查](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors)：驗證可用性、爬行與 Search Console 檢查方式。
