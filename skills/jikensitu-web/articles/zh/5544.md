# cPanel 入門教學，從登入到網站管理該先做哪些設定？

[己見室原文](https://jikensitu.com/seo-knowledge/cpanel-tutorial/) · 2026-12-07 UTC · [主題參考](../../references/dns.md)

剛買好虛擬主機，收到一封寫著 cPanel 帳號、密碼和一串網址的通知信，登入後卻看到幾十個圖示，網域、檔案、資料庫、信箱、SSL 全擠在同一頁，不知道該從哪裡開始。這時要先分清楚 cPanel 管的範圍，再找到正確的登入入口，然後依網站需求挑要做的設定，不需要一次把所有功能都打開。

下面的操作以 cPanel 官方文件的功能名稱為準。不同主機商可以隱藏、改名或額外加裝工具，你看到的畫面和圖示可能跟範例不同，找不到某個功能時，可以先用首頁搜尋功能名稱，再確認主機方案是否開放，以及目前版本是否已更換入口。

## cPanel 管理什麼？先分清楚主機與網站後台

簡單來說，cPanel 是主機帳號的圖形化管理介面。主機商把一台 Linux 伺服器切成多個帳號，每個帳號拿到一組 cPanel，讓你不用輸入指令也能管理自己那一份空間。cPanel & WHM 是裝在 Linux 伺服器上的軟體，官方支援的作業系統包括 AlmaLinux、CloudLinux 與 Ubuntu 等發行版（[cPanel 系統需求](https://docs.cpanel.net/installation-guide/system-requirements/)）。一般租用共享主機的使用者不需要處理安裝，只要知道 cPanel 管的是「主機帳號裡的資源」就夠了。

cPanel 常用的管理項目如下：

| 用途 | 常見功能名稱 | 你可以在這裡做什麼 |
| --- | --- | --- |
| 網域 | Domains、Zone Editor、Redirects | 新增網域、設定網域對應的目錄、編輯 DNS 記錄、設定轉址 |
| 網站檔案 | File Manager | 上傳、編輯、刪除伺服器上的檔案 |
| 資料庫 | Manage My Databases、Database Wizard、phpMyAdmin | 建立 MySQL／MariaDB 資料庫與使用者、匯入匯出資料 |
| 信箱 | Email Accounts、Webmail、Email Routing | 建立網域信箱、設定容量、登入網頁版收發信 |
| 憑證與安全 | SSL/TLS Certificates、SSL/TLS Status、SSL/TLS | 查看與申請 HTTPS 憑證 |
| 備份 | Backup、Backup Wizard | 下載完整或部分備份 |

cPanel 官方文件也提到，主機商可以在 WHM 的 Feature Manager 開關這些介面，所以同樣是 cPanel，不同方案能用的功能可能不一樣（[Getting Started in cPanel](https://docs.cpanel.net/cpanel/the-cpanel-interface/getting-started-in-cpanel/)）。

新手最常搞混的是 cPanel、WHM 和 WordPress 後台。三者的差別如下：

| 介面 | 操作對象 | 誰會用到 | 常見入口 |
| --- | --- | --- | --- |
| WHM（WebHost Manager） | 依權限管理伺服器與 cPanel 帳號；經銷商通常僅限獲授權範圍 | 主機商、經銷商、自己管 VPS／獨立主機的管理員 | 通常是連接埠 2087 |
| cPanel | 單一主機帳號的網域、檔案、資料庫、信箱、憑證 | 租用主機的網站擁有者 | 通常是連接埠 2083 |
| WordPress 後台 | 單一網站的文章、頁面、外掛、佈景主題 | 網站管理員、編輯 | 網站網址加上 `/wp-admin` | （[cPanel／WHM 登入方式](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)） |

如果你要發文章、改選單或裝 SEO 外掛，請進 WordPress 後台。如果要新增網域、建立信箱、處理 HTTPS 憑證或下載整站備份，就進 cPanel。調整 PHP 全域模組、更新 cPanel 本身這類伺服器層級的設定，則屬於 WHM 的權限，共享主機使用者通常碰不到。

## 如何找到自己的 cPanel 登入入口？

cPanel 的登入入口以主機商給你的資訊為準，請不要自己猜網址。以下三個步驟依序完成：

**1. 確認主機商提供的正式入口**

- **動作**：打開開通主機時收到的通知信，或登入主機商的客戶中心，找「cPanel 登入」「控制台」之類的按鈕或網址。許多主機商的客戶中心會提供一鍵登入。
- **必要條件**：你能登入主機商的客戶中心，或手上有開通通知信。
- **完成確認**：你拿到一個由主機商提供的 cPanel 登入網址，或能從客戶中心直接進入 cPanel。

**2. 使用主機帳密登入**

- **動作**：在 cPanel 登入頁輸入主機帳號（cPanel username）與密碼。
- **必要條件**：這組帳密是主機商發給你的 cPanel 帳密。WordPress 管理員與 cPanel 使用不同的帳號系統，請使用對應服務的帳密。
- **完成確認**：成功進入 cPanel 首頁，看到檔案、資料庫、網域、信箱等功能分類。

**3. 核對登入後的帳號與網域**

- **動作**：在 cPanel 首頁的側欄或資訊區塊，確認目前登入的使用者名稱與主要網域（Primary Domain）。
- **必要條件**：你知道這次要管理的是哪個網站。手上有多個主機帳號時，這一步特別重要。
- **完成確認**：目前使用者與主機商提供的帳號一致；如果要管理的是附加網域，還要到 Domains 確認該網域列在此帳號下，不必與 Primary Domain 相同。（[Domains](https://docs.cpanel.net/cpanel/domains/domains/)）

**替代入口：HTTPS 主機名稱加連接埠**

如果主機商的文件寫明可以直接連線，cPanel 官方說明的格式是在瀏覽器輸入伺服器的網域或主機名稱，後面加上加密連線用的連接埠 2083，例如 `https://example.com:2083`（[How to Log in to Your Server or Account](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)）。不少主機商會提供專屬的伺服器主機名稱（例如 `server123.主機商網域`），這種入口通常和憑證比較吻合，請以主機商文件寫的路徑為準。

**遇到憑證警告怎麼辦？**

瀏覽器顯示「您的連線不是私人連線」這類警告時，請先停下來，不要略過警告就輸入密碼。這時可以先檢查兩件事：網址是否和主機商提供的入口一字不差，以及是否誤用了別的網域或 IP。如果確認入口正確卻仍出現警告，請聯絡主機商，詢問應該使用哪個主機名稱登入。

**連線失敗時的分辨方式**

| 現象 | 較可能的原因 | 這時可以先檢查 |
| --- | --- | --- |
| 頁面打不開、逾時 | 網址或連接埠錯誤，或所在網路擋住 2083 連接埠 | 對照主機商文件的網址；換手機網路試試看，公司網路常會擋非標準連接埠 |
| 能看到登入頁但顯示帳密錯誤 | 用了 WordPress 帳密，或密碼已被重設 | 從客戶中心重設 cPanel 密碼，或改用一鍵登入 |
| 登入幾次後被鎖 | 多次輸錯觸發主機的防暴力破解機制 | 等待一段時間或聯絡主機商解鎖，不要繼續嘗試 |

## cPanel 常用設定怎麼做？依網站需求找到入口

以下依任務整理，請挑目前需要的項目處理，不必從頭到尾全部改完。如果你要動的是已經上線的網站，建議先完成第一項備份確認，其他項目再依需求進行。

### 修改之前先確認備份能不能還原

手上有備份檔，不代表網站出問題時救得回來。修改前要先確認兩件事：備份涵蓋你需要的資料，而且你知道誰、用什麼方式能把它還原。

**1. 找到備份工具**

- **動作**：在 cPanel 的 Files 分類找到 Backup 或 Backup Wizard。部分主機商會改用自己的備份工具（例如 [JetBackup](https://docs.jetbackup.com/v5.4/userpanel/) 等第三方外掛），名稱會不同。
- **必要條件**：主機方案有開放備份介面。主機商可以在 WHM 關閉這個功能（[Backup for cPanel](https://docs.cpanel.net/cpanel/files/backup-for-cpanel/)）。
- **完成確認**：使用原生 Backup 時，能打開頁面並看到完整備份（Full Backup）與部分備份（Partial Backups）；第三方工具則確認有對應網站與可用備份日期。

**2. 確認備份涵蓋網站檔案與資料庫**

cPanel 的部分備份分為家目錄（Home Directory）、資料庫、郵件轉寄器與郵件過濾器。網站檔案通常在家目錄裡，WordPress 這類網站的文章與設定則存在資料庫，兩者都要有才算完整。

- **動作**：下載一份家目錄備份，並針對網站使用的資料庫各下載一份。
- **必要條件**：你知道網站用的是哪個資料庫。WordPress 可從 `wp-config.php` 中的 `DB_NAME` 確認（[WordPress 安裝設定](https://developer.wordpress.org/advanced-administration/before-install/howto-install/)）。
- **完成確認**：電腦裡有 `.tar.gz` 格式的家目錄備份與對應的資料庫備份檔，且檔案大小合理，不是 0 KB；另檢查備份內確實含有網站目錄，避免遺漏被排除的檔案。

**3. 確認還原方式**

cPanel 官方文件寫明，完整備份無法在 cPanel 內自動還原，這個功能只在 WHM 提供，需要整個帳號還原時要聯絡主機商。部分備份（家目錄、資料庫、轉寄器、過濾器）則可以在 Backup 介面的 Restore 區塊上傳還原（[Backup for cPanel](https://docs.cpanel.net/cpanel/files/backup-for-cpanel/)）。

- **動作**：向主機商確認四件事：主機是否有自動備份、保留幾天、出事時由誰執行還原，以及還原是否另外收費。
- **必要條件**：你清楚自己的方案是共享主機，還是有 WHM 權限的 VPS。
- **完成確認**：你能回答「網站壞掉時，要用哪份備份、由誰、透過哪個介面還原」。

| 狀態 | 代表什麼 | 適合繼續修改嗎？ |
| --- | --- | --- |
| 只有備份檔 | 資料可能還在，但不確定能不能順利還原 | 小幅度、可手動改回的設定可以進行 |
| 有權限且測試過可還原 | 你知道還原流程，也實際跑過一次 | 適合進行網域、轉址、搬站等影響較大的修改 |

如果你要更改的是已上線、有流量的網站，例如改網址結構或搬到新網域，建議先在測試環境（staging，網站的複本）試一次，或請主機商協助做一次還原演練。

### 設定網域與 HTTPS 後要檢查實際網址

讓一個網域在 cPanel 上正常運作，其實是三件不同的工作：

| 工作 | 在哪裡做 | 做完代表什麼 |
| --- | --- | --- |
| 在主機新增網域 | cPanel 的 Domains | 主機知道這個網域的檔案放在哪個目錄 |
| DNS 指向主機 | DNS 的權威管理處（可能是 cPanel 的 Zone Editor、網域註冊商或 Cloudflare 等服務） | 訪客輸入網址時會被帶到這台主機 |
| 申請 HTTPS 憑證 | cPanel 的 SSL/TLS Certificates／SSL/TLS Status（AutoSSL）或其他憑證服務 | 瀏覽器能用加密連線開啟網站 |

DNS（網域名稱系統）負責把網址轉換成主機的 IP 位址。權威管理處就是網域目前實際使用的 DNS 服務，可在網域註冊商後台查看 Nameserver 設定。如果使用 Cloudflare 的一般完整 DNS 設定、Nameserver 指向 Cloudflare，就要在 [Cloudflare 的權威 DNS](https://developers.cloudflare.com/dns/zone-setups/full-setup/) 修改；只改 cPanel 的 Zone Editor 不會更新公開查詢結果。cPanel 也無法更新或續約網域註冊，這部分要找主機商或網域註冊商（[Domains](https://docs.cpanel.net/cpanel/domains/domains/)）。

**1. 新增網域並確認文件根目錄**

- **動作**：進入 Domains，點 Create a New Domain，輸入網域，並確認文件根目錄（Document Root，存放這個網域網站檔案的資料夾）。
- **必要條件**：你擁有這個網域，且主機方案還有可新增的網域額度。
- **完成確認**：在 Domains 列表中看到新網域，點文件根目錄的路徑可以開啟 File Manager 中對應的資料夾。（[Domains](https://docs.cpanel.net/cpanel/domains/domains/)）

**2. 確認 DNS 已指向主機**

- **動作**：在權威管理處把 A 記錄指向主機商提供的 IP，或把 Nameserver 改成主機商的。
- **必要條件**：你有權威管理處的登入權限；若要更換 Nameserver，先將現有 MX、TXT 等必要記錄移到新 DNS，避免郵件與其他服務中斷。
- **完成確認**：用瀏覽器開啟網址時，看到的是這台主機上的內容（可以先在文件根目錄放一個測試頁）。DNS 變更需要時間生效，期間可能有時新有時舊的情況。

**3. 用 AutoSSL 申請憑證（主機有提供時）**

AutoSSL 是 cPanel 自動申請與續約網域驗證型憑證的功能，目前預設供應者是 Let’s Encrypt，並支援萬用字元網域；是否開放此功能由主機商設定（[Manage AutoSSL](https://docs.cpanel.net/whm/ssl-tls/manage-autossl/)）。

- **動作**：在 Security 分類查看 SSL/TLS Certificates 的 Status 分頁，或舊版的 SSL/TLS Status。若畫面有 Run AutoSSL，可立即執行；v134 起的統一介面也可在 Wizard 選網域、點 Continue，再選 Let’s Encrypt Certificate，依驗證提示完成申請（[新版與舊版操作](https://support.cpanel.net/hc/en-us/articles/360052304014-Impediment-COMPLETELY-EXCLUDED-This-website-is-completely-excluded-from-AutoSSL)、[Run AutoSSL 顯示條件](https://support.cpanel.net/hc/en-us/articles/35810307713303-How-can-I-include-and-exclude-domains-for-AutoSSL)）。
- **必要條件**：主機有開啟 AutoSSL，且能通過網域控制權驗證。一般網站先確認 DNS 指向正確主機、驗證路徑可連線；申請萬用字元憑證（`*.example.com`）須透過 DNS 驗證，cPanel 的 Let’s Encrypt 外掛要求 DNS 位於本機或其 DNS cluster，不能直接用第三方 DNS 代管完成這項萬用字元驗證（[Let’s Encrypt Plugin](https://docs.cpanel.net/knowledge-base/third-party/the-lets-encrypt-plugin/)）。
- **完成確認**：Status 顯示有效憑證、到期日，且涵蓋實際使用的網域名稱（[SSL/TLS Status](https://docs.cpanel.net/cpanel/security/ssl-tls-status/)）。

**4. 檢查瀏覽器實際連線結果**

不要只看網址列有沒有鎖頭，各瀏覽器的圖示這幾年改過好幾次。實際要檢查的是：

- 分別輸入 `http://example.com`、`http://www.example.com`、`https://example.com`、`https://www.example.com`，確認四種都能開啟，並落在你指定的同一個版本。
- 點網址列左側的網站資訊圖示查看憑證，確認憑證涵蓋的名稱包含所有會接收 HTTPS 連線的網址；若有 www 與無 www 兩種網址都要轉址，兩者都需有效憑證。
- 確認憑證有效後，再到 Domains 開啟 Force HTTPS Redirect，讓 HTTP 訪客自動轉到 HTTPS。官方文件註明主要網域必須先有有效憑證，才能開啟這個選項（[Domains](https://docs.cpanel.net/cpanel/domains/domains/)）。

### 管理網站檔案與資料庫時先辨認正確站點

在 cPanel 動檔案前，最重要的是先確認你要改的是哪個網站。

| 工具 | 適合做什麼 | 新手容易出錯的地方 |
| --- | --- | --- |
| File Manager | 上傳靜態頁、修改單一檔案、查看目錄結構 | 在錯的資料夾上傳，覆蓋到既有網站 |
| WP Toolkit 或主機提供的安裝器（如 Softaculous） | 安裝並管理 WordPress | 安裝路徑選到已經有網站的目錄 |
| Manage My Databases、Database Wizard、phpMyAdmin | 建立資料庫與使用者、匯入匯出資料 | 建好資料庫卻忘了把使用者加進去並給權限 |

cPanel 官方的 WordPress 安裝說明指向 WP Toolkit，入口在 Domains 分類下（[How to Install WordPress With cPanel](https://docs.cpanel.net/knowledge-base/third-party/how-to-install-wordpress-with-cpanel/)）。有些主機商會停用 WP Toolkit，改提供 [Softaculous](https://www.softaculous.com/apps/blogs/WordPress) 等第三方安裝器，請以你主機上實際出現的工具為準。

**1. 確認網域的文件根目錄**

- **動作**：到 Domains 查看要處理的網域對應哪個資料夾。主要網域常見的是 `public_html`，但附加網域可能是 `public_html/另一個網域` 或家目錄下的其他資料夾，不能一律當成 `public_html`。
- **必要條件**：網域已經加入 cPanel。
- **完成確認**：你能說出「這個網域的檔案放在 /home/帳號/某個資料夾」。（[Domains](https://docs.cpanel.net/cpanel/domains/domains/)）

**2. 檢查目錄裡是否已有網站**

- **動作**：用 File Manager 開啟該資料夾，看看有沒有 `index.php`、`wp-config.php`、`wp-content` 等檔案。如果使用 WP Toolkit，也可以用它的 Scan 功能找出不是透過 WP Toolkit 安裝的 WordPress 網站（[WP Toolkit](https://docs.plesk.com/en-US/obsidian/administrator-guide/website-management/wp-toolkit.73391/)）。
- **必要條件**：File Manager 有開放。
- **完成確認**：資料夾是空的（或只有預設頁），才往下安裝或上傳；如果裡面已經有網站，請先完成前面的備份確認，再決定要不要換新安裝位置。

**3. 上傳檔案或使用安裝工具**

- **動作**：靜態網站直接在文件根目錄上傳檔案；WordPress 透過 WP Toolkit 或主機安裝器安裝，安裝路徑選擇剛才確認過的目錄。
- **必要條件**：主機空間足夠，且目標目錄沒有會被覆蓋的既有網站。
- **完成確認**：用正確網址開啟可以看到新網站，其他網域的網站也照常運作，原有資料沒有被覆蓋。

**需要手動部署時：資料庫與使用者的關係**

如果是手動搬站或自己架設程式，cPanel 的資料庫有三個要素：資料庫本身、資料庫使用者，以及把使用者加進資料庫並授予權限。只建了資料庫和使用者卻沒有把兩者連起來，網站就會出現「無法建立資料庫連線」這類錯誤。Database Wizard 會引導你一次完成這三步，新手用它比較不會漏掉。完成後，把資料庫名稱、使用者、密碼與資料庫主機位置填進網站的設定檔（WordPress 是 `wp-config.php`），用網址開啟能正常讀取內容，就代表連線成功。（[Database Wizard](https://docs.cpanel.net/cpanel/databases/database-wizard/)）

### 建立網站信箱後確認配額與收發信

**1. 建立信箱帳號**

- **動作**：進入 Email 分類的 Email Accounts，點 Create，帳號多於一個網域時先選網域，再輸入使用者名稱（@ 前面的部分）。
- **必要條件**：方案還有可建立的信箱數量。Email Accounts 頁面會顯示可用額度，∞ 代表不限，額度由主機商設定（[Email Accounts](https://docs.cpanel.net/cpanel/email/email-accounts/)）。
- **完成確認**：帳號出現在 Email Accounts 列表中。

**2. 設定密碼與容量**

- **動作**：在建立畫面設定強密碼，或用 Generate 產生；也可以選擇寄送設定密碼的連結到另一個信箱。容量（Storage Space）可填入自訂大小限制信箱容量，或選 Unlimited（[Create an Email Account](https://docs.cpanel.net/cpanel/email/create-an-email-account/)）。
- **必要條件**：你大概知道這個信箱的用途，例如客服信箱收附件多，通知用信箱則很少存信。
- **完成確認**：列表中看得到該帳號的已分配容量。

容量建議設定合理上限。在一般單機共享主機上，信件和網站檔案使用同一個 cPanel 帳號的磁碟空間，累積過多信件可能影響網站上傳或備份。Unlimited 只是不限制單一信箱容量；cPanel 帳號配額與實際磁碟空間仍會限制收信，應同時檢查信箱和主機帳號的用量（[cPanel 信箱與帳號配額](https://support.cpanel.net/hc/en-us/articles/15790503253783-Mailbox-is-full-Blocks-limit-exceeded-Inode-limit-exceeded)）。

**3. 登入 Webmail 測試收發**

- **動作**：在 Email Accounts 列表點該帳號的 Check Email，開啟 Webmail，寄一封信到你的個人信箱，再從個人信箱回信。
- **必要條件**：網域的 DNS 已經生效。
- **完成確認**：雙向都收得到，且寄出的信沒有被丟進對方的垃圾信件匣。如果要在手機或 Outlook 收信，可以從 Connect Devices 查看設定資料。（[Email Accounts](https://docs.cpanel.net/cpanel/email/email-accounts/)）

**採用外部郵件服務或收不到信時**

如果你的網域信箱用的是 Google Workspace、Microsoft 365 等外部服務，cPanel 這邊有兩處要對齊：DNS 的 MX 記錄（指定由哪台郵件伺服器收信）要指向外部服務，Email Routing 也要確認為 Remote Mail Exchanger（可由自動偵測選出，或手動設定），否則主機可能把寄給自己網域的信留在本機，造成網站寄出的通知信送不到外部信箱。只使用 cPanel 信箱、而且收發正常的話，不需要更動這些設定。（[Email Routing](https://docs.cpanel.net/cpanel/email/email-routing/)）

### 舊網址轉址要檢查最後到達的頁面

轉址適用於換網域、調整網址結構或合併頁面，也可用來將多個可存取網址統一到偏好的版本。

**1. 先找出目前由誰控制轉址**

轉址可能同時設在好幾層：WordPress 外掛（如 [Redirection](https://wordpress.org/plugins/redirection/)、[Rank Math](https://rankmath.com/kb/setting-up-redirections/)）、CDN（如 [Cloudflare 的 Redirect Rules](https://developers.cloudflare.com/rules/url-forwarding/)）、`.htaccess`，以及 cPanel 的 Redirects。新增規則前，先確認舊網址目前是否已經有轉址、由哪一層處理，否則很容易兩層互相打架，形成迴圈或連續跳轉。

**2. 在 cPanel 設定轉址**

- **動作**：在 Domains 分類進入 Redirects，選擇類型、網域、來源路徑與目標網址，再設定 www 的處理方式後新增。
- **必要條件**：目標網址要寫完整協定（例如 `https://`）；已存在的轉址規則無法編輯，要刪除後重建（[Redirects](https://docs.cpanel.net/cpanel/domains/redirects/)）。
- **完成確認**：規則出現在下方的轉址列表中。

設定時有幾個選項要留意：

| 選項 | 用途 | 使用時機 |
| --- | --- | --- |
| Permanent (301) | 永久移動 | 換網域、網址結構永久調整 |
| Temporary (302) | 暫時移動 | 活動頁、維護期間的暫時導向 |
| All Public Domains | 套用到帳號內所有公開網域 | 範圍很大，選了之後無法設定 www 選項，確定要全部轉才使用 |
| Wild Card Redirect | 把目錄下每個檔案轉到新位置的同名檔案 | 新舊網站路徑完全一致時才適用，路徑有變動就會轉到不存在的頁面 |

Google 也說明，永久性的伺服器端轉址是向搜尋引擎表示網址已永久移動最明確的方式（[Google 搜尋中心：重新導向與 Google 搜尋](https://developers.google.com/search/docs/crawling-indexing/301-redirects)）。不過轉址只是幫搜尋引擎理解新舊網址的對應，設定後的排名仍會受內容、內部連結與搬遷過程影響。

cPanel 會把轉址規則寫在 `.htaccess` 檔案的最下方，官方文件提醒 WordPress 等第三方程式可能會讓這些規則失效。WordPress 網站若發現轉址沒反應，改用 WordPress 端的轉址外掛，或手動把規則放到 WordPress 區塊之前比較穩定。HTTP 轉 HTTPS 則建議用 Domains 的 Force HTTPS Redirect，不要在 Redirects 另外設定（[Redirects](https://docs.cpanel.net/cpanel/domains/redirects/)）。

**3. 測試最後到達的頁面**

- 用無痕視窗開啟舊網址，確認最後停在內容相對應的新頁面，不是全部被導回首頁。瀏覽器會快取轉址結果，所以測試時建議用無痕模式。
- 打開瀏覽器開發者工具的 Network 分頁，或用線上的 HTTP 標頭檢查工具，看狀態碼是否為你設定的 301 或 302，以及中間跳了幾次。最好一次就到位。
- 同時測試有 www、沒有 www、http 與 https 四種組合，確認沒有出現「重新導向次數過多」的錯誤。

## cPanel 有這個按鈕，就代表現在該開啟嗎？

cPanel 的功能清單很長，但功能多不代表每一個都要打開。實務上，比較穩妥的判斷順序是：

1. **先確認問題**：你想解決的是什麼？網站慢、收不到信、舊網址 404，還是只是看到一個沒用過的按鈕？
2. **找到實際控制位置**：同一件事可能由 cPanel、WordPress、CDN 或 DNS 服務控制，先確認目前是哪一層在處理。
3. **確認權限與復原方式**：這個設定改壞了，你知道怎麼改回來嗎？需要先備份哪些檔案？
4. **做最小修改並驗證**：一次只改一個地方，改完立刻用前面各段的方式檢查結果。

以下兩個常見情境可以幫你判斷：

| 情境 | 看到的按鈕 | 先問自己 |
| --- | --- | --- |
| 舊網址沒轉到新頁面 | cPanel 的 Redirects | WordPress 外掛或 Cloudflare 是否已經有轉址規則？再加一層，可能讓網址跳兩三次，甚至形成迴圈。 |
| 網站開啟很慢 | cPanel 的 Optimize Website | 慢的原因是什麼？這個功能透過 Apache 的 mod_deflate 壓縮文字類內容，圖片本身已壓縮，再壓沒有幫助，PHP 輸出也要另外設定才會壓縮（[Optimize Website](https://docs.cpanel.net/cpanel/software/optimize-website/)）。如果瓶頸是未壓縮的大圖、過多外掛或主機資源不足，開這個選項改善有限。 |

cPanel 只是一個管理介面，面板上有備份按鈕，不等於主機商有可靠的備份保留與還原流程；有 SSL 功能，也不等於整台主機的資安設定都做好了；介面順暢，也看不出主機的實際效能。

如果你還在挑選主機，比較方案時建議看這幾項，並確認 cPanel 以外的服務條件：

- **資源規格**：磁碟空間、CPU 與記憶體上限、可建立的網域與信箱數量。
- **備份責任**：主機商是否自動備份、保留天數、還原是否收費、由誰執行。
- **客服範圍**：遇到憑證、DNS、郵件問題時，客服是否協助處理，回應管道與時間。

## 常見問題

### 主機費用包含 cPanel，還要另外付授權費嗎？

租用已含 cPanel 的共享主機時，授權費通常已算在主機月費或年費裡，由主機商向 cPanel 支付，你不需要另外購買。要留意的是方案條款：續約價是否和首年優惠不同、可建立的網域與帳號數量，以及主機商是否因為 cPanel 調價而調整費用。

自行租用 VPS 或獨立主機並自己安裝 cPanel 時，如果方案未附授權，就要另外購買。官方商店依可管理的帳號數分級，自 2025 年 12 月 16 日起的雲端授權月費為 Solo（1 個帳號）29.99 美元、Admin（最多 5 個）35.99 美元、Pro（最多 30 個）53.99 美元、Premier（100 個以上）69.99 美元，超過 100 個帳號每個另計 0.49 美元（[2026 cPanel Store License Pricing](https://support.cpanel.net/hc/en-us/articles/30117774089879-2026-cPanel-Store-License-Pricing)）。透過主機商或經銷商購買的價格可能不同。

### cPanel 可以切換成繁體中文嗎？

切換語言的位置在 Preferences 分類的 Account Preferences，從 Language 選單選擇後點 Save Changes。cPanel 官方文件目前列出的語言只有英文、德文、印尼文、日文、葡萄牙文、俄文、西班牙文與土耳其文，沒有中文，舊版語系也已列為棄用（[Account Preferences](https://docs.cpanel.net/cpanel/preferences/account-preferences/)）。如果你的主機介面還能選中文，那是該主機目前的環境設定，日後升級可能就不再提供；主機商也可以關閉這個設定頁，找不到時可請主機商確認版本入口與功能是否開放。

### 一般主機使用者可以自己升級 cPanel 嗎？

共享主機的使用者不能，也不需要自己升級 cPanel。cPanel 的版本更新在 WHM 的 Update Preferences 設定，屬於伺服器管理員的權限，由主機商負責維護與升級。想知道目前的版本或更新排程，直接詢問主機商即可。WordPress 後台的「更新」只會升級 WordPress 核心、外掛與佈景主題，和 cPanel 系統版本無關。

如果你租的是自主管理的 VPS 或獨立主機，且具備系統管理權限，通常由你負責升級；代管方案則先依合約確認維護責任，僅有經銷商 WHM 權限也未必能執行升級。WHM 提供 LTS、STABLE、RELEASE、CURRENT、EDGE 等更新層級：新安裝預設是 RELEASE，EDGE 只適合測試環境。官方也註明主要版本升級後無法降級（[Update Preferences](https://docs.cpanel.net/whm/server-configuration/update-preferences/)）。升級前還要確認作業系統仍在支援範圍內，例如 cPanel & WHM 134 版起不再支援 Rocky Linux，136 版起停止支援 Ubuntu 22.04（[cPanel Deprecation Plan](https://docs.cpanel.net/knowledge-base/cpanel-product/cpanel-deprecation-plan/)）。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [cPanel 系統需求](https://docs.cpanel.net/installation-guide/system-requirements/)
- [Getting Started in cPanel](https://docs.cpanel.net/cpanel/the-cpanel-interface/getting-started-in-cpanel/)
- [How to Log in to Your Server or Account](https://docs.cpanel.net/knowledge-base/accounts/how-to-log-in-to-your-server-or-account/)
- [Domains](https://docs.cpanel.net/cpanel/domains/domains/)
- [JetBackup](https://docs.jetbackup.com/v5.4/userpanel/)
- [Backup for cPanel](https://docs.cpanel.net/cpanel/files/backup-for-cpanel/)
- [WordPress 安裝設定](https://developer.wordpress.org/advanced-administration/before-install/howto-install/)
- [Cloudflare 的權威 DNS](https://developers.cloudflare.com/dns/zone-setups/full-setup/)
- [Manage AutoSSL](https://docs.cpanel.net/whm/ssl-tls/manage-autossl/)
- [新版與舊版操作](https://support.cpanel.net/hc/en-us/articles/360052304014-Impediment-COMPLETELY-EXCLUDED-This-website-is-completely-excluded-from-AutoSSL)
- [Run AutoSSL 顯示條件](https://support.cpanel.net/hc/en-us/articles/35810307713303-How-can-I-include-and-exclude-domains-for-AutoSSL)
- [Let’s Encrypt Plugin](https://docs.cpanel.net/knowledge-base/third-party/the-lets-encrypt-plugin/)
- [SSL/TLS Status](https://docs.cpanel.net/cpanel/security/ssl-tls-status/)
- [How to Install WordPress With cPanel](https://docs.cpanel.net/knowledge-base/third-party/how-to-install-wordpress-with-cpanel/)
- [Softaculous](https://www.softaculous.com/apps/blogs/WordPress)
- [WP Toolkit](https://docs.plesk.com/en-US/obsidian/administrator-guide/website-management/wp-toolkit.73391/)
- [Database Wizard](https://docs.cpanel.net/cpanel/databases/database-wizard/)
- [Email Accounts](https://docs.cpanel.net/cpanel/email/email-accounts/)
- [Create an Email Account](https://docs.cpanel.net/cpanel/email/create-an-email-account/)
- [cPanel 信箱與帳號配額](https://support.cpanel.net/hc/en-us/articles/15790503253783-Mailbox-is-full-Blocks-limit-exceeded-Inode-limit-exceeded)
- [Email Routing](https://docs.cpanel.net/cpanel/email/email-routing/)
- [Redirection](https://wordpress.org/plugins/redirection/)
- [Rank Math](https://rankmath.com/kb/setting-up-redirections/)
- [Cloudflare 的 Redirect Rules](https://developers.cloudflare.com/rules/url-forwarding/)
- [Redirects](https://docs.cpanel.net/cpanel/domains/redirects/)
- [Google 搜尋中心：重新導向與 Google 搜尋](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [Optimize Website](https://docs.cpanel.net/cpanel/software/optimize-website/)
- [2026 cPanel Store License Pricing](https://support.cpanel.net/hc/en-us/articles/30117774089879-2026-cPanel-Store-License-Pricing)
- [Account Preferences](https://docs.cpanel.net/cpanel/preferences/account-preferences/)
- [Update Preferences](https://docs.cpanel.net/whm/server-configuration/update-preferences/)
- [cPanel Deprecation Plan](https://docs.cpanel.net/knowledge-base/cpanel-product/cpanel-deprecation-plan/)
