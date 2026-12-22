# DNS TXT 是什麼？用途、設定方式與查詢重點一次看懂

[己見室原文](https://jikensitu.com/seo-knowledge/dns-txt-record/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

要驗證 Google Search Console 網域資源、串接企業信箱，或申請 SSL 憑證時，服務商常會請你到 DNS 新增一筆 TXT 記錄。多數人照著貼上一串字就結束，可是一旦驗證失敗、寄出的信被當成垃圾信，或不小心蓋掉原本的設定，就得弄懂 TXT 記錄怎麼運作。設定前先確認記錄的名稱、內容、共存規則與對外查詢結果，能降低後續排錯的成本。

## DNS TXT 是用來公開發布網域驗證與安全資訊的文字記錄

DNS TXT 記錄是 DNS 的一種記錄類型，用來把一段文字綁定在某個網域或子網域上。外部服務只要查詢這個名稱，就能讀到這段文字，再判斷網域是否已完成驗證，或該套用哪些政策。

它和 A 記錄、CNAME 記錄的分工不同。A 記錄負責把網域指向 IP 位址，CNAME 負責把一個名稱設為另一個名稱的別名，這兩種記錄決定訪客連到哪台主機。TXT 記錄不負責把網站指向 IP，新增或刪除 TXT 通常也不會改變網站開在哪裡。

實務上最常用到 TXT 記錄的有兩類需求：

- **網域所有權驗證**：證明你能管理這個網域，例如 Google Search Console 的網域資源驗證。
- **電子郵件安全**：發布 SPF、DKIM、DMARC 等寄信驗證資訊，降低網域被冒名寄信的風險。

TXT 記錄的格式最早定義在 DNS 基礎規範 RFC 1035，後來各種驗證與郵件協定再各自規定 TXT 內容該怎麼寫。（資料來源：[RFC 1035](https://www.rfc-editor.org/rfc/rfc1035)）

### DNS TXT 的值、名稱與 TTL 分別代表什麼

在 DNS 管理平台新增記錄時，通常會看到四個欄位。各平台的欄位名稱略有差異，意思大致相同：

| 欄位 | 常見名稱 | 代表意義 | 填寫重點 |
| --- | --- | --- | --- |
| 名稱 | Name、Host、主機名稱 | 記錄要掛在哪個網域或子網域 | 根網域常以 `@` 或留空表示；子網域例如 `_dmarc` |
| 類型 | Type | 記錄種類 | 選擇 `TXT` |
| 內容值 | Value、Content、TXT Data | 要發布的文字 | 服務商提供的驗證字串要原樣貼上 |
| TTL | Time to Live | 其他 DNS 伺服器可快取這筆記錄多久（秒） | 沒有特別需求可用平台預設值 |

內容值最容易出錯。服務商提供的驗證字串通常是一串英數混合的代碼，例如 `google-site-verification=xxxx`。複製時請整串貼上，不要增減空白、自行換行或只貼等號後面的部分。有些平台會自動幫你加上前後引號，有些需要手動加，照平台介面的預設行為處理即可，不必自己多加一層。

名稱欄位也要注意：有些 DNS 平台會自動在名稱後面補上主網域。假設服務商要求的名稱是 `_dmarc.example.com`，平台可能只需要填 `_dmarc`。若把完整網域貼進去，實際建立出來的可能變成 `_dmarc.example.com.example.com`。

長度方面，DNS 規範中 TXT 記錄的每一段字串（character-string）最多 255 個位元組。像 DKIM 公開金鑰這種較長的內容，會拆成多段字串放在同一筆記錄裡，接收端讀取時再把各段接起來。SPF 與 DKIM 的規範都寫明，多段字串要直接串接，中間不加空白。許多 DNS 平台會自動拆分過長的內容，你貼上完整字串就好。如果平台要求手動分段，要確認每段斷開的位置沒有多出空白或漏掉字元。（資料來源：[RFC 1035](https://www.rfc-editor.org/rfc/rfc1035)、[RFC 7208 第 3.3 節](https://www.rfc-editor.org/rfc/rfc7208#section-3.3)、[RFC 6376 第 3.6.2.2 節](https://www.rfc-editor.org/rfc/rfc6376#section-3.6.2.2)）

### DNS TXT 為什麼可以被公開查詢

TXT 記錄要能公開查詢，驗證機制才運作得起來。收件的郵件伺服器必須查得到你的 SPF、DKIM 公開金鑰與 DMARC 政策，才能判斷一封信是否真的由你的網域授權寄出。Search Console、憑證機構等第三方服務，也要能從外部讀到驗證字串，才能確認你握有網域的管理權。

公開可查只代表任何人都能讀取，修改記錄仍然只有登入 DNS 管理平台的人才做得到。DNS 帳號本身的安全才是保護重點，建議開啟兩步驟驗證，並定期檢查有哪些人擁有管理權限。

也因為人人都讀得到，TXT 裡不應放任何敏感資料，包括：

- 帳號密碼、API Token、私密金鑰
- 員工姓名、電話、個人 Email 等個資
- 內部系統位址、尚未公開的專案代號

DKIM 放在 TXT 裡的是公開金鑰，本來就設計成可以公開；對應的私密金鑰則留在寄信伺服器上，絕對不能寫進 DNS。

## DNS TXT 最常用在網域驗證與電子郵件防護

TXT 的用途雖然多，一般網站管理者遇到的需求大多屬於網域驗證和寄信驗證這兩類。不同服務要求的名稱與內容值差異很大，設定前先確認這次要完成哪一種驗證，才不會把記錄放錯位置：

| 需求類型 | 常見情境 | 名稱通常放在 | 內容值樣貌 | 設定後是否保留 |
| --- | --- | --- | --- | --- |
| 平台驗證 | Search Console、雲端服務、SaaS 工具綁定網域 | 多為根網域 | 服務商產生的驗證代碼 | 多數服務要求持續保留 |
| 憑證驗證 | SSL/TLS 憑證採 DNS 方式驗證 | 特定前綴，如 `_acme-challenge` | 每次申請產生的一次性值 | 驗證完成後通常可移除舊值 |
| 寄信驗證 | 企業信箱、電子報、交易通知信 | 根網域（SPF）、`selector._domainkey`（DKIM）、`_dmarc`（DMARC） | 以 `v=spf1`、`v=DKIM1`、`v=DMARC1` 開頭的政策或金鑰 | 長期保留，並隨寄信服務調整 |

實務上常見的狀況是：行銷團隊導入新的電子報平台，平台要求新增 SPF 與 DKIM。負責人直接照平台說明再新增一筆 SPF，結果原本企業信箱的 SPF 被覆蓋，或同時出現兩筆 SPF，公司寄出的信開始進垃圾信匣。設定前先分清需求類型，就能避開這類問題。

### 用 TXT 驗證網域擁有權時該怎麼做

各服務的驗證介面不同，流程大致相同：

1. **在服務端取得驗證值**：進入服務的網域驗證頁面，選擇 DNS 或 TXT 驗證方式，複製系統提供的驗證字串。
2. **登入實際管理 DNS 的平台**：這個平台可能是網域註冊商、Cloudflare 這類 DNS 代管服務，或主機商後台。
3. **新增 TXT 記錄**：類型選 TXT，名稱依服務商指示填寫（根網域通常填 `@` 或留空），內容值貼上剛才複製的字串。
4. **儲存記錄**：確認平台顯示已儲存，沒有停在草稿或未套用的狀態。
5. **回到服務頁面按下驗證**：若暫時失敗，稍候再試，不必重新產生驗證值。

以 Google Search Console 的網域資源為例，官方說明是在 DNS 供應商新增 TXT 記錄後回到 Search Console 按「驗證」。Google 也提醒，DNS 供應商可能需要一段時間才會開始提供新記錄；驗證成功後這筆 TXT 也要留著，刪除後驗證狀態可能失效。

主機名稱與內容值請完全依服務商指示填寫。驗證字串由服務端產生並比對，任何一個字元不同都會驗證失敗，不要為了整齊而自行修改大小寫、刪除前綴或加上說明文字。（資料來源：[Google Search Console 說明：驗證網站擁有權](https://support.google.com/webmasters/answer/9008080?hl=zh-Hant)）

### SPF、DKIM 與 DMARC 如何透過 DNS TXT 保護寄信網域

SPF、DKIM、DMARC 是三種電子郵件驗證機制，都把設定發布在 DNS 的 TXT 記錄中。TXT 只是存放它們的記錄類型，三者各有分工：

| 機制 | 負責什麼 | TXT 放在哪裡 | 內容範例 |
| --- | --- | --- | --- |
| SPF | 宣告哪些伺服器或服務獲授權以此網域寄信 | 寄信網域本身，例如 `example.com` | `v=spf1 include:_spf.google.com ~all` |
| DKIM | 發布公開金鑰，讓收件端驗證信件的數位簽章 | `選擇器._domainkey.example.com` | `v=DKIM1; k=rsa; p=MIGf...` |
| DMARC | 規定 SPF／DKIM 驗證未通過時收件端該怎麼處理，並可指定報告寄送位置 | `_dmarc.example.com` | `v=DMARC1; p=none; rua=mailto:report@example.com` |

簡單來說，SPF 列出誰可以代表你寄信；DKIM 在信件上加數位簽章，確保內容沒被竄改、確實來自你的網域；DMARC 則告訴收件端，冒名的信該放行、隔離還是拒收。

DMARC 的 `p=` 政策有三種值：`none` 表示不要求收件端採取特定處置，`quarantine` 表示把未通過的信視為可疑（例如放進垃圾信匣），`reject` 表示直接拒收。建議可以從 `p=none` 開始，搭配報告觀察一段時間，確認所有正常寄信來源都能通過驗證後，再逐步收緊到 `quarantine` 或 `reject`，以免誤擋自家的電子報或系統通知信。

三者搭配使用效果最好。只設 SPF 的話，信件轉寄時容易驗證失敗；只設 DKIM 則缺少失敗時的處理政策。DKIM 規範也提到，同一個選擇器名稱下只應有一筆金鑰記錄，同一名稱發布多筆時結果無法預期。（資料來源：[RFC 7208 SPF](https://www.rfc-editor.org/rfc/rfc7208)、[RFC 6376 DKIM 第 3.6.2 節](https://www.rfc-editor.org/rfc/rfc6376#section-3.6.2.1)、[RFC 7489 DMARC 第 6.1 節](https://www.rfc-editor.org/rfc/rfc7489#section-6.1)）

### 哪些情境還會要求新增 DNS TXT

除了 Search Console 和寄信驗證，下列情境也經常用到 TXT：

- **網站管理與分析工具**：搜尋引擎的網站管理工具、SEO 相關平台在綁定網域時，常提供 TXT 作為驗證方式之一。它的優點是不必更動網站程式碼，網站改版或換主機後驗證也不會跟著消失。
- **雲端服務與 SaaS 平台**：企業信箱、協作平台、客服系統、雲端儲存等服務把自訂網域綁到帳號時，會要求用 TXT 證明網域控制權，避免他人冒用你的網域。
- **SSL/TLS 憑證驗證**：憑證機構可以用 DNS 方式確認申請者能控制網域。以 Let's Encrypt 的 DNS-01 驗證為例，要在 `_acme-challenge.你的網域` 建立 TXT 記錄。申請萬用字元憑證（Wildcard）必須使用這種方式，同一名稱也可以暫時存在多筆值。Let's Encrypt 建議清掉過期的舊值，以免 DNS 回應過大導致驗證失敗。

這些情境中，TXT 做的事情只有兩種：證明你握有網域的控制權，或把服務需要的設定公開給外部讀取。只要看懂服務商要求的名稱與內容值屬於哪一種，就能判斷這筆記錄該長期保留，還是驗證完就能清掉。（資料來源：[Let's Encrypt：Challenge Types](https://letsencrypt.org/docs/challenge-types/)）

## 新增 DNS TXT 前，先判斷記錄應放在哪裡與能否共存

TXT 設定出錯，多半是一開始就判斷錯了，貼上字串這一步反而很少出問題。動手之前，建議依序確認三件事：

1. **找出實際管理 DNS 的平台**：網域在 A 註冊商購買，不代表 DNS 也在 A 管理。如果網域的名稱伺服器（NS）已指向 Cloudflare 或主機商，就只有在該平台新增的記錄才會生效。這時可以先查詢網域的 NS 記錄，或看註冊商後台的名稱伺服器設定。
2. **確認記錄要放在哪個名稱**：服務要求的是根網域（`example.com`）、指定子網域（例如 `mail.example.com`），還是特殊前綴（例如 `_dmarc`、`selector._domainkey`、`_acme-challenge`）？放錯名稱時記錄照樣建立得起來，服務端卻查不到。
3. **檢查是否已有同用途的記錄**：先列出該名稱下現有的 TXT。如果已經有 SPF、DMARC，或同一個 DKIM 選擇器的記錄，就要在原記錄上修改或整合，避免新增第二筆造成衝突，或誤刪別的服務正在使用的驗證值。

網站搬家或更換 DNS 代管時，這一步特別重要。實務上常見的狀況是：切換名稱伺服器時只搬了 A、CNAME、MX 記錄，漏掉 TXT，結果 Search Console 驗證失效、寄信驗證失敗，隔了幾天才發現 GSC 資料權限異常或信件退回。搬遷前把舊平台的 TXT 完整匯出比對，能省下不少事後排查的時間。

### 多筆 TXT 記錄可以共存，但 SPF 需要特別檢查

同一個網域下同時存在多筆 TXT 記錄很正常。例如根網域可能同時有 Search Console 驗證值、某個 SaaS 平台的驗證值，以及 SPF；`_dmarc` 子網域另有 DMARC 政策，各 DKIM 選擇器也各自掛著金鑰。只要內容值不同，這些記錄可以並存，互不干擾。

SPF 則是例外。SPF 規範要求同一個網域只能發布一筆 SPF 政策（以 `v=spf1` 開頭的 TXT）。收件端查到兩筆以上時，會回傳 `permerror`（永久錯誤），等於整個 SPF 驗證失效，並可能連帶影響 DMARC 判定。

新增寄信服務時，正確做法是把新服務的授權來源合併進既有的 SPF 記錄：

| 狀況 | 錯誤做法 | 正確做法 |
| --- | --- | --- |
| 已使用 Google Workspace，要新增電子報平台 | 另建一筆 `v=spf1 include:電子報平台 ~all` | 修改原記錄為 `v=spf1 include:_spf.google.com include:電子報平台 ~all` |
| 更換寄信服務 | 新增新服務的 SPF，舊記錄留著 | 在同一筆 SPF 中移除舊服務、加入新服務 |

合併時還要留意 SPF 的 DNS 查詢次數上限。`include`、`a`、`mx`、`exists`、`redirect` 等機制合計不能超過 10 次 DNS 查詢，超過同樣會得到 `permerror`。寄信服務很多的企業，建議定期盤點，把已停用的服務移出 SPF。（資料來源：[RFC 7208 第 3.2 節與第 4.6.4 節](https://www.rfc-editor.org/rfc/rfc7208#section-3.2)）

### 設定後沒有立即驗證成功時，先檢查這四件事

TXT 建好卻驗證不過時，建議依下列順序排查，並且先別急著重複新增記錄：

1. **名稱與內容值是否完全一致**：逐字比對服務商提供的值，看有沒有多出空白、少了前綴，或引號被重複加上。名稱欄位也要確認平台沒有自動補上主網域，造成 `example.com.example.com` 這種重複。
2. **是否儲存在正確的 DNS 管理平台**：確認網域目前的名稱伺服器指向哪裡。記錄如果建在沒有啟用的平台（例如註冊商後台，NS 卻已指向 Cloudflare），外部永遠查不到。
3. **TTL 與快取是否還沒更新**：修改既有記錄時，舊值可能還留在各地 DNS 伺服器的快取裡，要等原 TTL 到期才會更新。新增的記錄通常較快被查到，但各平台的發布速度不一。Google 的說明提到，供應商系統可能需要兩到三天才開始提供手動新增的記錄。
4. **服務端查詢的位置是否正確**：確認服務要查的是根網域、`www` 子網域，還是帶前綴的名稱。例如 Search Console 的網址前置字元資源和網域資源驗證方式不同；DKIM 的選擇器名稱也要和寄信平台設定的一致。

排查期間不要反覆建立相同的記錄。重複的驗證值通常不會加快生效，反而讓 DNS 管理介面變得混亂；如果重複的是 SPF 或 DKIM，還會直接造成驗證錯誤。確認記錄正確後，耐心等快取更新再回服務端重試即可。

### 如何查詢 DNS TXT 是否已對外生效

記錄是否生效，要從外部查詢才準，DNS 管理平台的後台畫面只能證明你存了這筆資料。常用的查詢方式有三種：

**線上 DNS 查詢工具**：例如 Google Admin Toolbox 的 Dig 工具。輸入網域並選擇 TXT 類型，就能看到公開 DNS 回應的結果，適合不熟悉命令列的人。

**Windows 使用 nslookup**：開啟命令提示字元或 PowerShell，輸入：

“`nslookup -type=TXT example.com`“

也可以先輸入 `nslookup` 進入互動模式，再輸入 `set type=TXT`，接著輸入要查詢的名稱。查 DMARC 時，名稱要換成 `_dmarc.example.com`。

**macOS 或 Linux 使用 dig**：

“`dig TXT example.com +short
dig TXT _dmarc.example.com +short
dig TXT selector._domainkey.example.com +short`“

`+short` 會只列出記錄內容，比較好閱讀。

查到結果後，建議比對三個重點：

- **名稱**：查詢的名稱是否就是服務商要求的位置。
- **內容值**：回應中的字串是否和服務商提供的完全一致。長內容被拆成多段引號顯示時，把各段接起來比對。
- **筆數**：根網域是否出現兩筆以 `v=spf1` 開頭的記錄，或同一個 DKIM 選擇器下是否有多筆金鑰。

外部查得到正確內容後，再回服務平台按驗證，就能少掉不少猜測和重試。（資料來源：[Microsoft Learn：nslookup set type](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup-set-type)、[Google Admin Toolbox Dig](https://toolbox.googleapps.com/apps/dig/)）

## 常見問題

### DNS TXT 與 CNAME 有什麼不同

TXT 用來發布文字與驗證資料，例如驗證代碼、SPF 政策、DKIM 公開金鑰；CNAME 則把一個網域名稱設為另一個名稱的別名，查詢時會被導向目標名稱。有些服務會讓你擇一，例如 DKIM 可能提供 TXT 形式的公開金鑰，也可能要求用 CNAME 指向服務商代管的金鑰。請依服務商的要求選擇記錄類型，不要自行互換。另外，同一個名稱設了 CNAME 後，通常不能再掛其他記錄類型，也就是無法再加 TXT，這點在規劃子網域時要特別留意。

### DNS TXT 記錄會影響網站速度嗎

TXT 記錄主要給驗證與政策查詢使用，不負責把網站指向 IP。瀏覽器載入網頁時會查詢 A、AAAA 或 CNAME 記錄，不會去讀 TXT，所以 TXT 通常不是影響網站載入速度的直接因素。如果網站速度或 Core Web Vitals 表現不佳，建議優先檢查圖片大小、伺服器回應時間、第三方腳本與快取設定，這些項目對速度的影響明顯得多。

### TXT 記錄設定後要等多久才會生效

生效時間受 DNS 平台的發布速度、TTL 設定、各地 DNS 伺服器的快取，以及服務端多久重新查詢一次影響。新增記錄可能幾分鐘內就查得到，也可能要等上數小時；Google Search Console 的說明甚至提到，部分供應商可能需要兩到三天。修改既有記錄時，舊值會留在快取中直到原 TTL 到期。建議先用 nslookup、dig 或線上查詢工具確認外部已看到正確內容，再回服務平台重試驗證。

### DNS TXT 可以放任何文字嗎

技術上，TXT 記錄可以承載一般文字或機器可讀的資料，但 DNS 記錄任何人都查得到，所以只應放服務商要求的驗證值、公開政策（如 SPF、DMARC）或本來就可公開的設定（如 DKIM 公開金鑰）。帳號密碼、API 金鑰、私密金鑰或個人資料都不能放進 TXT。也不建議在 TXT 裡寫備註或說明文字，這類內容對驗證沒有幫助，還可能讓外部人員看到內部資訊。需要記錄每筆 TXT 的用途時，可以另建一份內部 DNS 管理清單，註明服務名稱、建立日期與負責人，之後盤點或搬家時會輕鬆很多。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035)
- [RFC 7208 SPF](https://www.rfc-editor.org/rfc/rfc7208)
- [RFC 6376 DKIM](https://www.rfc-editor.org/rfc/rfc6376)
- [RFC 7489 DMARC](https://www.rfc-editor.org/rfc/rfc7489)
- [Google Search Console 說明：驗證網站擁有權](https://support.google.com/webmasters/answer/9008080?hl=zh-Hant)
- [Let's Encrypt：Challenge Types](https://letsencrypt.org/docs/challenge-types/)
- [Microsoft Learn：nslookup set type](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup-set-type)
- [Google Admin Toolbox Dig](https://toolbox.googleapps.com/apps/dig/)
