# domain 中文怎麼翻？從領域、網域到網址的差異一次弄懂

[己見室原文](https://jikensitu.com/seo-knowledge/domain-meaning/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

讀英文文件、設定架站後台或翻課本時常會碰到 domain，可是查到的中文翻譯不一樣：有時是「領域」，有時是「網域」，數學課本又寫成「定義域」。domain 沒有一個能套用到所有地方的中文，要看上下文來翻。接下來會先教你怎麼從句子判斷 domain 的意思，再用同一個網址當例子，把網域、URL、IP、DNS 和架站前要確認的事情講清楚。另外，查 domain 的中文意思，和申請用中文字當網址的「中文網域」，是兩件不同的事，最後一題 FAQ 會說明。

## domain 中文意思要看哪一種使用情境？

domain 的中文要看它用在哪個領域。它的核心意思是「某個範圍或管轄區」，到了不同專業就有各自固定的譯名。常見的情境可以先用下表對照：

| 使用情境 | 常見中文 | 英文片語 | 中文例句 |
| --- | --- | --- | --- |
| 一般語境 | 領域、範圍 | domain of knowledge | 這個問題超出他熟悉的領域。 |
| 網路 | 網域、網域名稱 | domain name | 以 example.com 示意公司官網的網域名稱。 |
| 數學 | 定義域 | domain of a function | 這個函數的定義域是所有正實數。 |
| 生物分類 | 域 | the domain Archaea | 古菌是生物分類中的一個域。 |
| 著作權 | 公眾領域 | public domain | 這部作品已進入公眾領域，使用時仍須注意肖像、商標等其他權利。 |

資料來源：[Merriam-Webster：domain](https://www.merriam-webster.com/dictionary/domain)、[NCBI：Archaea](https://www.ncbi.nlm.nih.gov/mesh/68001105)、[美國國會圖書館：著作權與其他權利](https://www.loc.gov/legal/security-copyright-and-privacy/understanding-copyright/)。

在台灣，網路情境多半譯成「網域」，中國大陸則常用「域名」，兩個指的是同一個東西。

### 先看搭配詞，避免把每個 domain 都翻成網域

判斷 domain 的意思，可以照三個步驟來：

1. **找相鄰詞**：domain 前後接的字通常就能透露情境，例如 name、registrar、DNS 指向網路，function、range 指向數學。
2. **確認討論的對象**：句子在講網站、人的專業、函數，還是物種？對象確定後，譯名也跟著確定。
3. **代回整句檢查**：把譯名放回句子讀一遍，意思不通就回頭重新判斷。

套用到幾個常見片語：

- **domain name**：「Point your domain name to the new server.」講的是網站連線設定，翻成「把網域名稱指向新伺服器」。
- **domain knowledge**：「The analyst lacks domain knowledge in healthcare.」講的是人的知識背景，翻成「這位分析師缺乏醫療領域的專業知識」，和網站沒有關係。
- **domain expertise**：「We hired a consultant for her domain expertise.」講的是某個產業的專長，翻成「我們因為她的領域專長而聘請她」。
- **數學函數**：「Find the domain of f(x) = 1/x.」對象是函數，要翻成「求 f(x) = 1/x 的定義域」。

這幾個例子裡，domain knowledge 和 domain expertise 都在講專業領域，和網站位址無關。走完三個步驟還是不確定的話，例如論文裡出現陌生的學科用法，就查該學科的專業詞典或術語資料庫，一般英漢字典的譯名不一定貼合專業語境。

## 網路上的 domain 如何幫你找到網站？

網路上的 domain，指的是 domain name（網域名稱），也就是替網路資源取的、人看得懂的名字。電腦之間連線靠的是 IP 位址，例如 `192.0.2.172`，但這串數字很難記，而且可能改變，所以才需要網域名稱這種好記的名字。

`example.com` 是 [IANA 保留的文件示範網域](https://www.iana.org/help/example-domains)，不能拿來註冊為自己的網站。用它說明瀏覽器查詢網域的流程，大致會發生三件事：

1. **名稱**：你輸入的是網域名稱 `example.com`。
2. **查詢**：電腦先查本機快取，沒有記錄就去問 DNS 伺服器，查出連到這個網域需要的 IP 等資訊。
3. **內容服務**：瀏覽器拿到位址後，向網站主機（web server）要求網頁，主機把內容送回來。

簡單來說，網域負責讓人記得住，DNS 負責查出要連到哪裡，網站主機負責提供內容。三者通常由不同的服務處理，所以「網域買好了」不代表網站已經能打開。

網域和 IP 也不是固定的一對一關係。同一台主機可以同時服務很多網域，大型網站也可能讓同一個網域依地區或負載對應到多個 IP。更換主機時，只要更新 DNS 設定，網域就能改指向新的 IP。DNS 更新後，仍持有舊快取的解析器通常要等 TTL（快取存留時間）到期才重新查詢；因此在快取尚未更新的期間，有人可能看到新站，有人仍看到舊站。（來源：[Cloudflare：DNS TTL](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/)）（來源：[MDN：What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name)）

### 用同一個例子分清網域、URL、IP 與 DNS

以 `https://shop.example.com/products` 為例，可以拆成幾個部分：

- `https`：**通訊協定類型**（scheme），告訴瀏覽器用 HTTPS 要求資源；後面的 `://` 是分隔符。
- `shop.example.com`：**主機名稱**，指出要連到哪台網站伺服器。
- `example.com`：示意一般 `.com` 名稱的**可註冊網域層級**；實際申請、續約時是管理這一層，但 `example.com` 本身是保留範例。`shop.example.com` 是它底下的子網域。
- `/products`：**路徑**，指出網站裡的哪個資源。

完整網址除了網域，還包含協定和路徑，有時也會帶查詢參數（`?q=...`）或錨點（`#...`）。DNS 不在網址字串裡，它是背後負責查詢的系統。四個名詞各自解決的問題如下。（來源：[MDN：What is a URL?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL)）

| 名詞 | 在例子中的樣子 | 解決什麼問題 |
| --- | --- | --- |
| 網域名稱 | `example.com`、`shop.example.com` | 給網站一個人看得懂、記得住的名字 |
| URL（網址） | `https://shop.example.com/products` | 指出某個資源的完整位置：用什麼協定、連哪台主機、看哪一頁 |
| IP 位址 | 例如 `192.0.2.172` | 讓電腦在網路上實際找到要連線的機器 |
| DNS | 不出現在網址裡 | 把網域名稱查成連線需要的 IP 等資訊 |

在 SEO 實務上，這個分別很實用。舉例來說，Google Search Console 的「網域資源」會涵蓋網域底下所有子網域和協定，「網址前置字元資源」只涵蓋符合指定前置字元的網址，範圍可包含特定協定、主機名稱與路徑。網站搬家或改用 https 時，搞清楚改動的是網域、URL 還是 DNS，才知道該去檢查哪些資料。（來源：[Google Search Console：資源類型與涵蓋範圍](https://support.google.com/webmasters/answer/34592?hl=zh-Hant)）

### .com 與 shop 在網域名稱裡代表什麼？

網域名稱用點分成好幾段，要從右往左讀。以 `shop.example.com` 來說：

- **`.com`：頂級網域**（Top-Level Domain，TLD），位在最右邊，代表網域所屬的大類別或國家地區，例如 `.com`、`.org`、`.tw`。
- **`example`：第二層標籤**，位在 `.com` 左邊；一般 `.com` 名稱在這一層申請，這裡的 `example.com` 則是保留的示範名稱。
- **`shop`：子網域標籤**，網域管理者可以在自己管理的名稱左邊加上 `shop`、`blog` 等標籤，建立子網域並指向不同的服務或內容。

`www` 也是一種子網域，只是很常見而已。有些網站同時接受 `www.example.com` 和 `example.com`，有些只用其中一種，網域不一定要有三段才能用。

遇到 `.com.tw` 或 `.co.uk` 這類兩段式後綴時，不能看最後兩段就判定主網域。在 `example.co.uk` 裡，`co.uk` 整段都是開放註冊的後綴，可註冊網域是 `example.co.uk`，不是 `co.uk`。每種後綴的可註冊層級不同，瀏覽器和許多工具會參考 Public Suffix List 這份清單來判斷。（來源：[Public Suffix List](https://publicsuffix.org/)、[MDN：What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name)）

## 要開始架站，先分清註冊網域與網站上線

買到網域之後還不一定看得到網站，因為註冊網域只是取得名稱的使用權，DNS 和網站主機還要另外設定。從名稱到網站上線，基本上要經過五個環節：

1. **名稱可用與註冊**：確認想要的名稱沒有被註冊，再透過註冊商完成註冊。付款前要檢查拼字，送出後通常不能改。
2. **確認帳號管理權**：網域登記在哪個註冊商帳號、登記的持有人是誰，決定了日後誰能續約、修改設定或辦理移轉。
3. **設定 DNS**：把網域指向網站主機，讓別人查詢網域時能找到正確的伺服器。
4. **配置網站服務**：主機端要準備好網站檔案或架站系統，並設定好要回應這個網域的請求，https 憑證也在這個階段處理。
5. **實際開啟檢查**：用不同裝置和網路打開網址，確認 `www` 和不帶 `www` 的版本、http 和 https 都導向你要的網址。

網域通常沒辦法一次買斷。註冊時取得的是一年或多年的使用權，到期前續約可以優先保有這個名稱。以 `.com` 等受 ICANN 相關政策規範的通用頂級網域來說，ICANN 要求註冊商在到期前大約一個月和一週各發出一次提醒給登記的持有人。到期未續約可能導致 DNS 解析中斷，實際中斷時間依註冊商的到期處理安排及政策條件而定，網站和使用同一網域的電子郵件都可能受影響。`.tw` 等國家地區網域則依各自註冊管理機構的規則處理。（來源：[MDN：What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name)、[ICANN：Expired Registration Recovery Policy](https://www.icann.org/resources/pages/errp-2024-02-21-en)）

### 名稱看起來專業，仍要檢查誰能續約與修改設定

假設一家公司委託外包團隊架站，網站順利上線，幾年後要換廠商或自己接手，才發現網域掛在前一家廠商的帳號下，到期通知寄到早就沒人收的信箱。網站能打開，只代表 DNS 和主機目前正常運作，不代表網域管理權在你手上，也不代表有人會記得續約。

接手網站或委託架站時，建議分別確認以下幾件事：

| 檢查項目 | 要確認什麼 | 沒確認可能發生的狀況 |
| --- | --- | --- |
| 註冊帳號 | 網域在哪個註冊商、哪個帳號底下，公司是否有登入權限 | 要續約或移轉時，必須聯絡原帳號持有人 |
| 登記持有人 | 網域持有人登記的是公司還是個人、廠商 | 人員離職或合作結束後，權屬難以釐清 |
| 到期通知 | 到期提醒寄到哪個信箱，是否有人定期查看 | 錯過通知，網域到期後網站和信箱一起停擺 |
| DNS 維護 | DNS 在註冊商還是另一個服務商管理，誰有修改權限 | 換主機或設定網站驗證時，找不到人更新紀錄 |
| 續約責任 | 合約或內部分工是否寫明由誰續約、誰付款 | 每一方都以為是對方負責 |

這幾項要分開確認。網域帳號在公司手上，DNS 卻可能由廠商管理；廠商負責續約，到期通知卻可能寄到公司。在 SEO 上，DNS 中斷會妨礙搜尋引擎爬取，持續無法連線時可能讓頁面移出索引；外部連結仍可能存在，但訪客無法透過它們開啟網站，所以接手網站時，建議把網域控制權和 Search Console、GA4 的權限一起盤點。至於名稱取得好不好，主要影響的是品牌辨識度和使用者是否記得住，不能單憑名稱判定排名高低。（來源：[Google：網路與 DNS 錯誤](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)）

## 常見問題

### email domain 是信箱裡的哪一部分？

以 `user@example.com` 來說，`@` 右邊的 `example.com` 就是電子郵件地址的網域部分，左邊的 `user` 則用來識別這個網域底下的哪一個信箱。郵件服務和網站服務可以共用同一個網域，但兩者的 DNS 設定分開，提供者也不一定相同。例如網站放在 A 主機、信箱用 B 服務商，就要分別確認兩邊的設定。換網站主機時，先確認郵件的 MX 紀錄及其指向主機的 A／AAAA 紀錄沒有跟著改動；若郵件依賴同一主機位址，或未設定 MX 而使用網域本身的位址收信，只改網站位址也可能影響收信。（來源：[RFC 5322 §3.4.1](https://www.rfc-editor.org/rfc/rfc5322#section-3.4.1)、[RFC 5321 §5](https://www.rfc-editor.org/rfc/rfc5321#section-5)）

### 數學的 domain 和 range 怎麼分？

domain 是定義域，指函數允許輸入的值；range 是值域，指函數實際可能輸出的值。以 f(x) = √x 為例，在實數範圍內，根號裡不能放負數，所以定義域是 x ≥ 0。輸出的平方根也不會是負數，所以值域是 f(x) ≥ 0。一個管輸入，一個管輸出。（來源：[OpenStax：Domain and Range](https://openstax.org/books/college-algebra-2e/pages/3-2-domain-and-range)）

### domain 中文翻譯和中文網域是同一件事嗎？

不是同一件事。查「domain 中文」，通常是想知道這個英文單字翻成什麼，答案依情境可能是領域、網域或定義域。中文網域則是用中文字元組成的網域名稱，屬於國際化網域名稱（Internationalized Domain Name，IDN）。瀏覽器處理這類國際化主機名稱時，會先把含中文等非 ASCII 字元的標籤轉成相容的 ASCII 編碼，轉換後的標籤會以 `xn--` 開頭。所以在瀏覽器網址列看到中文，系統背後實際查詢的是這串編碼。（來源：[ICANN：Internationalized Domain Names](https://www.icann.org/resources/pages/idn-2012-02-25-en)）

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Merriam-Webster：domain](https://www.merriam-webster.com/dictionary/domain)
- [NCBI MeSH：Archaea](https://www.ncbi.nlm.nih.gov/mesh/68001105)
- [美國國會圖書館：Understanding Copyright](https://www.loc.gov/legal/security-copyright-and-privacy/understanding-copyright/)
- [MDN：What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name)
- [MDN：What is a URL?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL)
- [IANA：Example Domains](https://www.iana.org/help/example-domains)
- [Google Search Console：新增資源](https://support.google.com/webmasters/answer/34592?hl=zh-Hant)
- [Public Suffix List](https://publicsuffix.org/)
- [ICANN：Expired Registration Recovery Policy](https://www.icann.org/resources/pages/errp-2024-02-21-en)
- [RFC 5322 §3.4.1](https://www.rfc-editor.org/rfc/rfc5322#section-3.4.1)
- [RFC 5321 §5](https://www.rfc-editor.org/rfc/rfc5321#section-5)
- [OpenStax：Domain and Range](https://openstax.org/books/college-algebra-2e/pages/3-2-domain-and-range)
- [ICANN：Internationalized Domain Names](https://www.icann.org/resources/pages/idn-2012-02-25-en)
- [Cloudflare：Time to Live](https://developers.cloudflare.com/dns/manage-dns-records/reference/ttl/)
- [Google：Debug Network and DNS Errors](https://developers.google.com/crawling/docs/troubleshooting/dns-network-errors)
