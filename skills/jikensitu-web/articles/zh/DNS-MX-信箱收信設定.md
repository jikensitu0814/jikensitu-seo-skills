# DNS MX 是什麼 網域信箱收信設定與查詢指南

[己見室原文](https://jikensitu.com/seo-knowledge/dns-mx-record/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

公司網域信箱突然收不到信、剛換到 Google Workspace 或 Microsoft 365 後舊信箱還在收信、外部客戶回報寄信被退回，這些問題大多要從 DNS MX 記錄查起。MX 設定只有幾個欄位，但少一筆、多一筆，或主機名稱差一個字，都會讓外部郵件送不到正確的地方。

先釐清 MX 如何決定信件去向，再依序處理欄位填寫、新舊郵件服務切換，以及用 nslookup 與外部寄信測試確認設定是否生效。

## DNS MX 如何決定信件要送到哪裡

簡單來說，DNS MX（Mail Exchanger）記錄是網域的收信地址，用來告訴全世界的郵件伺服器：寄到 `@yourdomain.com` 的信應該交給哪一台主機。網站用 A 記錄指向主機 IP，信件則由 MX 記錄指定收信伺服器，兩者可以放在完全不同的服務商。

有人從 Gmail 寄信到 `sales@example.com` 時，背後大致會經過這幾個步驟：

1. **寄件伺服器拆出收件網域**：從收件地址取出 `example.com`。
2. **查詢網域的 MX 記錄**：向 DNS 詢問 `example.com` 有哪些 MX，拿到一組或多組「優先權＋主機名稱」。
3. **依優先權排序**：數字最小的主機先嘗試，連不上就換下一台。
4. **解析主機 IP**：再查這些主機名稱的 A（IPv4）或 AAAA（IPv6）記錄，取得可連線的位址。
5. **以 SMTP 投遞信件**：寄件伺服器透過 SMTP 協定連到收信主機，對方接受後，信件就進入該網域的信箱系統。

RFC 5321 對這段流程有明確規範：寄件端要先查 MX，多筆 MX 時依偏好值（preference）由低到高嘗試。所以 MX 記錄決定的是外部信件進來的路線，跟你在 Outlook 或手機上怎麼收信（IMAP、POP3、Exchange）是兩回事。（來源：[RFC 5321 Section 5.1](https://datatracker.ietf.org/doc/html/rfc5321#section-5.1)）

### MX 優先權數字怎麼看

MX 的優先權（Priority，也叫 Preference）**數字越小越優先**。這點跟一般對分數或權重的直覺相反，設定時很容易搞錯。

| MX 記錄 | 優先權 | 實際角色 |
| --- | --- | --- |
| mx1.example-mail.com | 10 | 主要收信主機，寄件端先連這台 |
| mx2.example-mail.com | 20 | 備援主機，前一台連不上時才嘗試 |
| mx3.example-mail.com | 20 | 與 mx2 同級，寄件端可隨機挑選，用來分流 |

判斷時可以抓三個原則：

- **不同數字代表嘗試順序**：10 比 20 優先，20 比 30 優先。數字的絕對大小沒有意義，只看相對排序，所以 1、5 和 10、50 效果一樣。
- **相同數字代表同級分流**：RFC 5321 建議，偏好值相同時寄件端應隨機選擇，把負載分散到多台主機。
- **數字大不代表權重高**：常見的錯誤是把新服務商設成 50、舊主機留 10，以為新的比較優先，結果信件繼續往舊主機送。

Microsoft 365 的官方說明也直接提到：MX 記錄中數字越低、優先順序越高，例如優先權 0 高於 10。（來源：[Microsoft Learn：Add DNS records to connect your domain](https://learn.microsoft.com/en-us/microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)）

### 沒有或設錯 DNS MX 會發生什麼事

MX 出錯時，最直接的症狀是外部寄來的信收不到。依錯誤類型不同，表現也會不同：

| 錯誤情境 | 常見症狀 | 原因 |
| --- | --- | --- |
| 完全沒有 MX | 退信，或信件卡在寄件端佇列 | 部分寄件端會退而查網域的 A/AAAA 記錄，直接投遞到網站主機，但網站主機通常沒有收信服務 |
| 主機名稱拼錯 | 退信，常見訊息包含 host not found | 寄件端解析不到這台主機 |
| 指向已停用的主機 | 信件延遲數小時到數天後退回 | 主機存在但不回應，寄件端會持續重試 |
| 新舊服務商 MX 並存 | 部分信件進新信箱、部分進舊信箱 | 同優先權被分流，或舊主機優先權較高 |
| 備援主機不接受該網域信件 | 主主機故障時信件被拒收 | 備援主機沒有設定代收這個網域 |

實務上常見的狀況是，網站搬家時整個 DNS 區域換到新代管商，卻只搬了 A 和 CNAME 記錄，MX 漏掉了。網站一切正常，公司信箱卻從搬家當天開始安靜下來，通常要等客戶打電話來問才發現。

排查時要先分清楚兩類問題：

- **收信路由問題**：外部寄進來的信收不到，重點檢查 MX 以及 MX 主機的 A/AAAA 記錄。
- **寄件驗證問題**：你寄出去的信進垃圾郵件或被對方拒收，重點檢查 SPF、DKIM、DMARC，和 MX 關係不大。

如果症狀是自己寄出的信被 Gmail 標成垃圾郵件，花時間改 MX 不會有效果。先確定是哪個方向的信出問題，才能從正確的記錄查起。

## DNS MX 記錄欄位與正確指向方式

設定 MX 之前，先從郵件服務商的後台或官方設定文件取得正確資料，再到網域的 DNS 代管平台新增。各家 DNS 平台的欄位名稱不一樣（Host、Name、主機記錄、Points to、Value 都可能出現），但核心欄位是這五個：

| 欄位 | 用途 | 常見填法 |
| --- | --- | --- |
| Name（名稱／主機） | 這筆 MX 屬於哪個網域或子網域 | 主網域填 `@` 或留空；子網域信箱如 `mail.example.com` 就填 `mail` |
| Type（類型） | 記錄種類 | 選 `MX` |
| Priority（優先權） | 多筆 MX 的嘗試順序 | 依服務商指定，數字越小越優先 |
| Target（目標／值） | 收信主機的完整主機名稱 | 服務商提供的主機名稱，例如 `smtp.google.com` |
| TTL（存活時間） | 解析器可以快取這筆記錄多久，單位是秒 | 依服務商建議或平台預設，常見為 3600 |

以兩家常見服務為例，目前官方文件的設定如下：

- **Google Workspace**：一筆 MX，Name 填 `@` 或留空，優先權 `1`，目標 `smtp.google.com`。2023 年以前開通的帳戶可能還在用 `aspmx` 開頭的舊值，Google 表示收信正常就不需要更改，但網域上其他舊的或錯誤的 MX 要移除。（來源：[Google Workspace 管理員說明：設定 MX 記錄](https://knowledge.workspace.google.com/admin/domains/set-up-mx-records-for-google-workspace?hl=zh-Hant)）
- **Microsoft 365**：目標值依每個網域產生，要從 Microsoft 365 系統管理中心的「新增 DNS 記錄」頁面複製。優先權設為可用的最高優先值（通常是 `0`），TTL 為 `3600`，而且 Exchange Online 只支援低於 6 小時（21,600 秒）的 TTL。（來源：[Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)）

另外要注意，Microsoft 365 的 MX 目標值會帶入你的網域名稱，每個租戶都不一樣，不能照抄別人教學文章裡的範例值。

### MX 目標為何不能直接填 IP 或 CNAME

MX 的 Target 必須填**完整主機名稱**（FQDN），而且這個主機名稱本身要有 A 或 AAAA 記錄，能直接解析出 IP。排查 MX 問題時，這是最先要確認的條件。

**不能填 IP 位址**：MX 記錄的格式規定目標是網域名稱。直接填 `203.0.113.10`，有些 DNS 平台會直接擋下，有些會把它當成名為 `203.0.113.10.example.com` 的主機名稱儲存，結果就是解析不到。RFC 5321 也規定 MX 查詢回傳的應為網域名稱，而不是 IP 位址字面值。如果自架郵件主機只有 IP，正確做法是先建一筆 A 記錄（例如 `mail.example.com → 203.0.113.10`），再讓 MX 指向 `mail.example.com`。（來源：[RFC 5321 Section 5.1](https://datatracker.ietf.org/doc/html/rfc5321#section-5.1)）

**不能指向 CNAME**：RFC 2181 第 10.3 節明確規定，MX 記錄中的目標網域名稱不得是別名（CNAME）。因此 MX 應直接指向具備 A 或 AAAA 記錄的主機名稱；即使某些寄件端對 CNAME 有容錯處理，也不應把這種非標準設定當成可依賴的郵件路由。（來源：[RFC 2181 Section 10.3](https://datatracker.ietf.org/doc/html/rfc2181#section-10.3)）

排查時可以依序檢查：

1. MX 的目標是主機名稱，不是 IP。
2. 查詢這個主機名稱時，回傳的是 A 或 AAAA，不是 CNAME。
3. 主機名稱的拼寫和服務商提供的完全一致，包含子網域層級。
4. 如果 DNS 平台要求在結尾加句點（例如 `smtp.google.com.`），要照平台格式填，避免系統自動補上你的網域名稱。

第 4 點很常被忽略：在部分 DNS 平台上，沒加結尾句點的 `smtp.google.com` 會被存成 `smtp.google.com.example.com`，控制台看起來填對了，對外查詢結果卻完全不同。

### 更換信箱服務時先判斷哪些紀錄要保留

換郵件服務商時，最容易出錯的地方是新舊 MX 混在一起。建議依這個順序處理：

1. **盤點現有 MX**：用 nslookup 或 DNS 控制台列出目前所有 MX，記下主機名稱、優先權與 TTL，當作回復用的備份。
2. **確認新服務商已準備好收信**：先在新平台建立所有使用者帳號與信箱。Microsoft 也提醒要先新增使用者再更新 MX，避免切換期間信件無處可投。
3. **視情況先調低 TTL**：如果現有 MX 的 TTL 很長，可以在切換前一段時間先調短，縮小新舊設定並存的時間。
4. **新增新服務商的 MX**：照官方提供的主機名稱與優先權新增，並完成服務商後台的網域驗證。
5. **處理舊 MX**：Microsoft 365 的做法是移除指向舊服務商的 MX，或把舊記錄的優先順序調到比新記錄低（數字較大）；Google Workspace 則要求移除其他舊的或錯誤的 MX。
6. **外部寄信測試**：從 Gmail、Outlook.com 等外部信箱寄測試信，確認信件進到新信箱。
7. **確認穩定後移除所有舊 MX**：觀察一段時間，舊信箱不再收到新信後，就把舊記錄完整刪除。

有個關鍵原則：**不要混用不同服務商的 MX**。例如 Google 的 `smtp.google.com` 和舊主機商的 `mail.oldhost.com` 同時設成優先權 1，信件就會被隨機分到兩邊，使用者會發現有些信在新信箱、有些在舊信箱，很難追查。Google 和 Microsoft 的備援都由自家基礎架構處理，不需要把另一家服務商加進來當備援。

另外，換郵件服務時通常只需要動 MX，以及郵件相關的 SPF、DKIM、Autodiscover 等記錄。網站的 A、CNAME 和其他服務的 TXT 驗證記錄都要保留。SPF 要修改現有的那一筆，不要另外新增第二筆，Microsoft 也特別提醒網域上只能有一筆 SPF TXT 記錄。（來源：[Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)）

## 如何查詢與驗證 DNS MX 設定

驗證 MX 設定要分三層進行，每一層回答的問題不同：

| 檢查層級 | 要回答的問題 | 使用工具 |
| --- | --- | --- |
| 查詢公開 DNS 回應 | 外界目前實際看到的 MX 是什麼？ | nslookup、線上 DNS 查詢工具 |
| 比對官方資料與控制台 | 查到的值和服務商要求、DNS 平台上的設定一致嗎？ | 郵件服務商後台、DNS 代管平台 |
| 外部寄信測試 | 信件真的能從外部送達正確信箱嗎？ | 外部信箱寄測試信 |

只查到 MX 記錄，並不代表設定正確。控制台可能有填但還沒生效、公開回應可能帶著一筆被遺忘的舊記錄，或 MX 主機名稱正確但服務商那邊還沒啟用網域。三層都通過，才算真正確認。

實務上建議先查公開回應，因為它反映寄件伺服器實際看到的資料。接著拿查詢結果去比對服務商後台顯示的要求值，再對照 DNS 控制台，找出兩邊的差異。最後用外部寄信測試確認整條投遞路線沒有問題。

### 用 nslookup 查詢自己的 DNS MX

Windows 內建的 nslookup 就能查 MX，不需要另外安裝軟體。步驟如下：

1. 按 `Win + R`，輸入 `cmd` 後按 Enter（或開啟 PowerShell）。
2. 輸入 `nslookup` 並按 Enter，進入互動模式。
3. 輸入 `set type=mx`，指定查詢 MX 記錄。
4. 輸入你的網域，例如 `example.com`，按 Enter。
5. 查完輸入 `exit` 離開。

也可以一行完成：

“`nslookup -type=mx example.com`“

如果想跳過本機或公司內部 DNS 的快取，可以在最後指定公開解析器，例如 `nslookup -type=mx example.com 8.8.8.8`。（來源：[Microsoft Learn：nslookup 指令說明](https://learn.microsoft.com/windows-server/administration/windows-commands/nslookup)）

查詢結果大致長這樣：

“`
Non-authoritative answer:
example.com MX preference = 10, mail exchanger = mx1.example-mail.com
example.com MX preference = 20, mail exchanger = mx2.example-mail.com

mx1.example-mail.com internet address = 198.51.100.25
mx2.example-mail.com internet address = 198.51.100.26
“`

看結果時注意這幾個地方：

- **mail exchanger**：收信主機名稱，逐字比對服務商提供的值，包含有沒有多出你的網域後綴。
- **MX preference**：優先權數字，確認主要主機的數字最小，也確認沒有多出不該存在的舊主機。
- **internet address**：MX 主機解析出的 IPv4 位址（IPv6 會顯示為 AAAA 或 IPv6 address）。沒有出現這段不一定代表有錯，可以再用 `nslookup mx1.example-mail.com` 單獨確認主機能不能解析；如果結果顯示這個名稱是 CNAME 的別名，就是前面提到的違規設定。
- **Non-authoritative answer**：代表答案來自解析器的快取，而不是網域的權威 DNS 伺服器。剛改完設定時，這裡看到舊值很正常。

如果結果出現 `can't find example.com: No answer`，表示這個網域目前沒有公開的 MX 記錄，要回 DNS 控制台檢查記錄是否存在、Name 欄位是否填錯網域層級。

### DNS MX 修改後怎麼判斷是否真正生效

MX 改完後，不同地點看到新設定的時間不會一樣。主要受兩個因素影響：

- **舊記錄的 TTL**：各地的解析器在舊記錄 TTL 到期前會繼續使用快取。舊 TTL 設 86400 秒（一天），就可能有解析器在修改後一整天內還回傳舊值。
- **各層快取**：寄件方的郵件伺服器、ISP 解析器、公共 DNS 都有自己的快取，更新時間點不一致。

所以沒有適用所有網域的固定生效時數。Google Workspace 的說明提到新 MX 最長可能需要 72 小時才會被識別，但實際時間要看舊 TTL 和各地快取，很多網域在短時間內就能生效。（來源：[Google Workspace 管理員說明](https://knowledge.workspace.google.com/admin/domains/set-up-mx-records-for-google-workspace?hl=zh-Hant)）

建議用這個流程確認：

1. **比對多個解析器的查詢結果**：分別用 `nslookup -type=mx example.com 8.8.8.8`、`nslookup -type=mx example.com 1.1.1.1` 查詢，也可以指定網域的權威 DNS 伺服器直接查詢。權威伺服器回傳新值，代表設定已正確送出；公共解析器也回傳新值，代表多數寄件端已能看到。
2. **確認服務商後台的驗證狀態**：Google Workspace 和 Microsoft 365 後台都會檢查 MX 是否符合要求，狀態通過才代表服務商那邊也認可這組設定。
3. **從多個外部信箱寄測試信**：用 Gmail、Outlook.com、公司以外的其他信箱各寄一封，確認都送到新信箱。只用同一網域內部互寄可能不會經過外部 MX 查詢，不能拿來判斷。
4. **檢查舊信箱與退信**：觀察舊服務商信箱是否仍有新信進來，以及有沒有收到外部回報的退信。舊信箱持續收到新信，表示還有寄件端在用舊快取，或舊 MX 沒有刪乾淨。
5. **確認沒有殘留異常記錄**：再查一次完整 MX 清單，確認沒有重複、拼錯或指向已停用主機的記錄。

如果權威伺服器回傳的已經是新值，外部測試信卻還是進舊信箱，多半只是快取還沒更新，可以等舊 TTL 過完再測。如果權威伺服器回傳的仍是舊值，就代表 DNS 控制台的修改沒有儲存成功，或你改到的不是網域實際使用的 DNS 代管平台（例如網域的 NS 已經指到 Cloudflare，卻在註冊商後台改記錄）。

## 常見問題

### MX 是什麼

MX 是 Mail Exchanger 的縮寫，是一種 DNS 記錄類型，用來指定網域的收信伺服器。外部郵件伺服器要寄信到 `@yourdomain.com` 時，會先查這個網域的 MX 記錄，找到負責收信的主機名稱，再依優先權連線投遞。

MX 跟一般網址解析的用途不同。瀏覽器開啟 `www.example.com` 時查的是 A、AAAA 或 CNAME 記錄，找的是網站主機；MX 只在寄送電子郵件時使用。因此網站和信箱可以放在不同服務商，網站搬家時也要記得確認 MX 沒被漏掉。

### DNS 設定哪個好

DNS MX 沒有單一最佳設定。正確的設定取決於你實際使用的郵件服務商：用 Google Workspace 就照 Google 的官方值，用 Microsoft 365 就用系統管理中心產生的專屬值，兩者不能互換，也不能疊加。

判斷時可以依序考慮：

- **目前實際在用哪家郵件服務**：MX 只指向正在使用的服務商，已停用的主機要移除。
- **舊服務是否還有用戶在使用**：轉移期間可以暫時保留舊記錄，但要設好優先順序，並安排移除時間。
- **備援需求**：大型雲端郵件服務的備援由服務商處理；自架郵件主機才需要規劃第二台 MX，而且備援主機必須設定為接受你網域的信件。
- **可驗證性**：設定完成後要能透過公開查詢、服務商後台驗證和外部寄信測試確認，無法驗證的設定就不算完成。

### 如何查詢自己的 DNS

Windows 使用者可以開啟命令提示字元，輸入 `nslookup -type=mx 你的網域` 查詢公開的 MX 回應；macOS 與 Linux 可以用 `dig MX 你的網域`。不想用指令的話，也可以使用線上 DNS 查詢工具，輸入網域並選擇 MX 類型。

查到結果後，逐項核對這幾件事：

- **主機名稱**：和郵件服務商提供的值逐字一致，沒有被多加網域後綴。
- **優先權**：主要主機數字最小，沒有新舊服務商混在一起。
- **TTL**：確認快取時間，判斷修改後可能要等多久才會全面更新（`dig` 會直接顯示 TTL，nslookup 可加 `-debug` 參數查看）。

### 什麼是 DNS 查詢紀錄

這個詞容易混用，實際上可能指兩種用途不同的資料：

| 類型 | 內容 | 在哪裡看 | 用途 |
| --- | --- | --- | --- |
| DNS 查詢結果 | 解析器目前回傳的公開設定，例如 MX 主機、優先權、TTL | nslookup、dig、線上查詢工具 | 確認外界現在看到什麼 |
| DNS 變更紀錄 | 誰在什麼時間新增、修改或刪除了哪筆記錄 | DNS 代管平台的稽核紀錄或操作日誌（部分平台才有） | 追查設定是何時、被誰改動的 |

查詢結果只反映當下的狀態，看不出記錄是什麼時候改的。如果信箱從某一天開始收不到信，要找原因，就得到 DNS 代管平台查變更紀錄，對照異常發生的時間點；要確認修正後的設定有沒有生效，則要看公開查詢結果。兩者搭配使用，才能同時知道現在的狀態和問題的來源。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [RFC 5321 Section 5.1](https://datatracker.ietf.org/doc/html/rfc5321#section-5.1)：驗證 MX 查詢、偏好值排序與找不到 MX 時的投遞處理。
- [RFC 2181 Section 10.3](https://datatracker.ietf.org/doc/html/rfc2181#section-10.3)：驗證 MX 目標不得為 CNAME。
- [Google Workspace：設定 MX 記錄](https://knowledge.workspace.google.com/admin/domains/set-up-mx-records-for-google-workspace?hl=zh-Hant)：驗證 Google Workspace 的 MX 設定與辨識時間說明。
- [Microsoft Learn：新增 DNS 記錄以連線網域](https://learn.microsoft.com/en-us/microsoft-365/admin/get-help-with-domains/create-dns-records-at-any-dns-hosting-provider)：驗證 Microsoft 365 的 MX、TTL 與 SPF 設定要求。
- [Microsoft Learn：nslookup](https://learn.microsoft.com/windows-server/administration/windows-commands/nslookup)：驗證 Windows 的 MX 查詢指令。
