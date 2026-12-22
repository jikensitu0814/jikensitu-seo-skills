# Cloudways 是什麼？雲端主機代管平台的功能、費用與選擇方式

[己見室原文](https://jikensitu.com/seo-knowledge/cloudways-guide/) · 2026-12-15 UTC · [主題參考](../../references/dns.md)

網站流量成長後，主機問題常會先浮現：文章排名還在，但頁面載入拖到三秒以上、WordPress 更新後白畫面，或備份只剩一份且無法確定能否還原。這時很多人會開始研究是否改用雲端主機，接著就會看到 Cloudways。

Cloudways 是雲端主機代管平台。網站運算資源由底層雲端供應商提供，Cloudways 則提供管理介面，讓使用者在後台處理伺服器設定、備份與監控。[DigitalOcean 在 2022 年完成收購 Cloudways](https://investors.digitalocean.com/news/news-details/2022/DigitalOcean-Completes-Acquisition-of-Cloudways/default.aspx)。建立 WordPress 網站時，可以比較 Flexible 與 Autonomous 兩種產品的架站流程。

Flexible 要選定伺服器，WordPress 才會部署到這台伺服器上。建立新伺服器時，在架設精靈中選擇 WordPress，再從 [DigitalOcean、Vultr、Linode、AWS 與 Google Cloud](https://support.cloudways.com/en/articles/5120648-which-infrastructure-provider-do-i-have-to-choose) 挑選底層雲端供應商、規格與資料中心地區。若已有 Flexible 伺服器，也可以在該伺服器內新增 WordPress 應用。要確認某個機房或規格能否配置，可以到後台查看選定供應商提供的組合。伺服器建好後，環境設定、快取堆疊、SSL、備份與監控都能透過後台管理，像 Nginx、PHP-FPM、MySQL 和 Redis 等伺服器元件由平台提供，Let's Encrypt 憑證可在應用程式設定中安裝。Autonomous 則是另一種以 WordPress 為主的工作方式，[建立時直接選擇方案與應用](https://support.cloudways.com/en/articles/12810396-how-to-add-an-application-to-cloudways-autonomous)，不需要先挑供應商與伺服器規格。需要自己決定機器所在地區與規格的團隊，可以從 Flexible 評估；只想專心經營 WordPress 網站的團隊，則可以從 Autonomous 評估。

以第一次搬站為例，可以先建立新主機上的 WordPress 應用，把網站複製過去後，用測試網址登入 WordPress 後台，確認外掛與頁面正常，再送出一次聯絡表單，確認通知信有收到。若舊站在測試期間仍有訂單或其他更新，切換前先同步新增資料。確認登入、收信及資料都正確後，再把網域的 DNS 指向新主機，等解析生效後用正式網址再測一次。[Cloudways WordPress 搬站與上線檢查](https://support.cloudways.com/en/articles/12866625-complete-wordpress-onboarding-guide-for-cloudways)把方案差異和搬站順序弄清楚之後，就能判斷這筆費用值不值得花、該花在哪一層。

## Cloudways 適合哪些網站與團隊

簡單來說，Cloudways 的價值在於減少伺服器管理時間。費用會涵蓋底層雲端供應商的資源用量與所選的 Cloudways 方案、附加服務；機器仍在選定供應商的資料中心，平台則提供管理介面與支援範圍。

責任範圍可以這樣對照：

| 工作項目 | 自行管理雲端主機（VPS） | 使用 Cloudways 代管 |
| --- | --- | --- |
| 開機、作業系統安裝 | 自己來 | 平台介面點選即完成 |
| Web server、PHP、資料庫調校 | 自己來 | 平台預設堆疊，介面可調參數 |
| 快取設定（Varnish／Redis／Memcached） | 自己安裝設定 | 依方案與應用程式提供快取工具，介面可管理 |
| SSL 憑證申請與續期 | 自己排程處理 | 可在平台申請免費 Let's Encrypt SSL |
| 系統套件與安全性修補 | 自己負責 | 平台處理其管理範圍內的基礎設施與服務 |
| 網站程式碼、外掛、佈景主題 | 自己負責 | 仍然自己負責 |
| 內容與 SEO 設定 | 自己負責 | 仍然自己負責 |

Cloudways 管理的是伺服器與平台層；外掛衝突、主題品質、資料庫查詢索引、圖片壓縮與 robots.txt 設定仍需要網站端處理，並可能影響 Core Web Vitals 與 Google 的抓取效率。

那麼哪些對象比較適合？

- **中小型企業官網與部落格**：流量穩定成長、有 WordPress 基本操作能力，但沒有專職系統管理員。這類網站常遇到共享主機資源不足、TTFB（首位元組時間）偏高；改用有獨立資源的雲端機器可能改善效能，但仍需先量測瓶頸。
- **接案與數位行銷團隊**：手上同時管理多個客戶網站，需要統一後台、staging 與分權限。Cloudways Flexible 可將團隊成員的存取範圍限制在指定伺服器、應用程式與操作權限，適合降低跨客戶誤操作風險。[官方權限說明](https://support.cloudways.com/en/articles/5119753-how-to-create-and-update-team-members)
- **電商網站**：WooCommerce 或 Magento 的資料庫與動態頁面負載通常高於一般部落格，需要依實際流量、RAM、CPU、備份頻率與快取排除規則規劃。
- **技術能力有限但流量在成長的內容站**：文章數量增加後，可從 GSC 的檢索統計資料觀察平均回應時間與伺服器錯誤，再判斷主機層級是否為優先處理方向。

團隊若已有熟悉 Linux 的工程師、Ansible 或 Docker 部署流程，且需要自訂系統套件版本，應把代管加值費與既有維運能力一起比較。

## Cloudways 的核心功能怎麼影響日常維運

功能清單看久了都長得差不多，比較有用的問法是：這個功能在什麼情況下會救到你？

**一鍵部署與 staging 環境**

Cloudways Flexible 可建立 staging 環境，讓網站在隔離環境完成測試後，再選擇同步檔案或資料庫到正式站。外掛大版本更新、佈景主題改版與結構化資料（Schema）調整都適合先在此測試。文章頁調整 Article 或 FAQPage 結構化資料時，應先以 [Rich Results Test](https://search.google.com/test/rich-results) 驗證，再部署到正式站。Cloudways 也建議推送變更前先建立隨需備份；staging 站則應以帳密保護或其他方式避免被公開索引。[官方 staging 操作說明](https://support.cloudways.com/en/articles/5124886-how-to-create-a-staging-environment)

**自動備份與還原**

平台提供自動或隨需備份與一鍵還原。還原前要先確認範圍：伺服器備份還原會讓同一伺服器上的應用程式回到選定時間點；應用程式還原可依可用選項選擇檔案與資料庫範圍。備份與附加服務價格會因方案而異，應直接以 [Cloudways 定價頁](https://www.cloudways.com/en/pricing.php) 與帳戶結帳畫面為準。若網站每天都有新訂單或留言，也要依資料遺失容忍度設定備份頻率。

**伺服器與應用層監控**

後台可查看資源與伺服器監控資料。排查 SEO 問題時，若 GSC 的檢索統計出現 5xx 回應或平均回應時間在特定時段升高，可把時間軸與監控資料比對，分辨爬蟲流量、排程工作或資源不足等可能原因，再決定是否調整設定或升級規格。

**快取堆疊**

Cloudways 提供快取與效能工具；[定價頁](https://www.cloudways.com/en/pricing.php)列出 Object Cache Pro、Redis 快取與 Cloudflare Enterprise 等功能或附加服務，實際可用項目會隨產品、伺服器規格與選購內容而異。快取可能改善 TTFB 與 LCP，但購物車、會員頁與表單等動態頁面需依網站情境排除快取；上線後應實際走一次登入、表單與結帳流程。

**團隊協作權限**

可針對成員設定可存取的伺服器、應用程式與帳單等權限。接案公司可讓外部開發者只處理單一客戶的應用程式，避免共用主帳號密碼。[官方團隊協作說明](https://support.cloudways.com/en/articles/5116153-collaboration-features-on-cloudways-platform)

**安全性相關設定**

Cloudways 的功能頁列出伺服器層防火牆（Imunify360）、Fail2Ban、DoS 防護與 IP／國家封鎖等工具；這些控制可降低部分攻擊風險，網站端仍應維持外掛、佈景主題與密碼的更新與管理。[官方安全功能說明](https://www.cloudways.com/en/features.php)

## 選方案前，先把總成本與限制列出來

Cloudways 採用按用量計費，帳單會隨產品、雲端供應商、伺服器規格、地區、流量與附加服務變動。比價前，建議把下面幾項一起列出來，再與現有主機比較。

**第一層：底層雲端供應商的機器費用**

Cloudways Flexible 的供應商與規格選項不同，不能只用同一個 RAM 數字比價。以 DigitalOcean 為例，官方目前列出的 1 GB／1 Core／25 GB／1 TB 入門方案為 **每月 US$11**；AWS 與 Google Cloud 的價格會依地區與規格變動，建立伺服器前可在後台看到對應配置的價格。[DigitalOcean 方案頁](https://www.cloudways.com/en/managed-digital-ocean-hosting.php) [計費說明](https://support.cloudways.com/en/articles/12157984-understanding-monthly-vs-hourly-billing-on-cloudways)

選供應商時可以這樣判斷：

| 情境 | 較適合的底層供應商方向 |
| --- | --- |
| 一般企業官網、部落格、成本敏感 | 先比較 DigitalOcean、Vultr、Linode 的規格、資料中心與流量額度 |
| 主要客群在特定國家、在意實體距離 | 依目標地區比較可用資料中心 |
| 已有 AWS／GCP 生態系（S3、BigQuery、內網服務） | AWS 或 Google Cloud，整合成本可能較低 |
| 電商、資料庫負載重 | 優先看 RAM、CPU、資料庫與快取設定，而非只看單價 |

**第二層：加值與附加費用**

- **流量計費**：各供應商規則不同。AWS 目前為每 GB **US$0.12**；Google Cloud 為每 GB **US$0.11–0.17**（依地區），DigitalOcean 超額流量為每 GB **US$0.02**。[官方流量費說明](https://support.cloudways.com/en/articles/5119679-bandwidth-charges-of-infrastructure-providers)
- **備份儲存**：備份費用與保留設定屬於帳戶成本，應以 [Cloudways 定價頁](https://www.cloudways.com/en/pricing.php) 與實際結帳資訊核對。
- **Cloudflare Enterprise 附加服務**：1–4 個網域目前為每網域每月 **US$4.99**，網域數增加時單價會下降，超額頻寬為每 GB **US$0.02**。[官方費率](https://support.cloudways.com/en/articles/6009152-how-to-enable-cloudflare-on-your-application)
- **信箱服務**：Cloudways 主機不在自有伺服器上提供信箱代管；Rackspace Email 附加服務目前為每信箱每月 **US$1.5**。[官方信箱說明](https://support.cloudways.com/en/articles/5133515-how-to-use-rackspace-email-add-on)
- **進階支援方案**：目前 Advanced Support 附加服務為每月 **US$100**；其支援內容與其他方案價格應以 [定價頁](https://www.cloudways.com/en/pricing.php) 為準。

**第三層：容易被忽略的隱性成本**

真正影響決策的往往是月費以外的成本。網站搬遷後的驗證時間、DNS 切換期間的風險、SEO 監測（301 導向是否完整、canonical 是否正確、sitemap 是否重新提交），以及日後排查 log 的時間，都應納入估算。Cloudways 的免費遷移資格與活動會調整，申請前應直接確認 [定價頁的遷移條件](https://www.cloudways.com/en/pricing.php)。

估算方式建議用 12 個月為單位：機器月費 × 12 ＋ 備份與流量預估 ＋ 附加服務 ＋ 預估的人力投入時數 × 你的時薪。跟現有方案並排之後，差距通常會比只看月費標價更清楚。

## 實務判斷，何時適合用代管平台，何時自己管理

取捨取決於四個變數。

**變數一：網站規模與流量波動**

流量穩定的網站可先從所需 RAM、CPU、儲存空間與快取設定選擇規格，再依監控資料調整。活動檔期、媒體曝光等造成劇烈尖峰，或架構需要負載平衡與自動擴充時，應確認 Flexible 或 Autonomous 的產品能力是否符合需求，必要時評估自建或更完整的雲端架構。

**變數二：技術人力**

團隊若無法在異常發生時判讀 `error.log`、PHP 記憶體限制或資料庫連線問題，代管平台可降低基礎設施的操作門檻；仍要保留能處理網站程式、外掛與資料庫問題的責任人。已有專責 DevOps 與成熟維運流程的團隊，則可比較自管成本與代管服務範圍。

**變數三：客製化需求**

需要特定 PHP 擴充套件、自訂 Nginx 規則、非標準資料庫版本，或要讓 Node.js、Python 服務與 WordPress 並存時，先將現有設定逐項對照 Cloudways 的支援範圍，再決定是否遷移。

**變數四：故障處理責任**

自行管理時，伺服器故障的復原責任在團隊；使用代管平台時可向平台支援管道求助，但外掛造成的 500 錯誤或程式碼導致的資料庫負載通常仍屬應用層問題，需要網站端處理或依支援方案確認協助範圍。

把四個變數整合成判斷表：

| 你的狀況 | 傾向的選擇 |
| --- | --- |
| 沒有系統管理人力、網站是主要業務通路 | 代管平台 |
| 同時管理多個客戶網站、需要統一後台與分權 | 代管平台 |
| WooCommerce 電商、在意備份與穩定度、團隊偏行銷背景 | 代管平台 |
| 有專職 DevOps、已有 CI/CD 與容器化流程 | 自行管理 |
| 需要大量非標準系統套件或多語言服務並存 | 自行管理 |
| 預算極度受限、網站流量很小、可接受偶發停機 | 先評估共享主機或入門 VPS |

還有一種中間路線：先用代管平台把網站穩定下來，觀察三到六個月的實際資源用量與故障頻率，再決定是否自建。這段期間的監控數據，比規格表更能回答需要多大的機器。

## 常見問題

### Cloudways 是主機商還是雲端服務商

Cloudways 是介於使用者與雲端供應商之間的管理平台。實際提供運算資源與機房的是 DigitalOcean、Vultr、Linode、AWS、Google Cloud 等供應商；Cloudways 提供平台後台、備份、監控與支援功能。

這個結構有兩個實際影響：

1. 資料存放位置取決於選擇的供應商與資料中心；涉及個資或跨境資料規範時，需確認該供應商條款與自身法遵需求。
2. Cloudways 已加入 DigitalOcean，但 Flexible 仍提供其他雲端供應商選項。[官方供應商說明](https://support.cloudways.com/en/articles/5120648-which-infrastructure-provider-do-i-have-to-choose)

### WordPress 網站搬到 Cloudways 前要檢查什麼

搬站的重點在於切換後的驗證。建議依序完成：

1. **完整備份現有網站**：檔案與資料庫各留一份在本機，不要只依賴舊主機的備份。
2. **確認 PHP 與資料庫版本相容性**：列出所有外掛與佈景主題，確認在目標環境的 PHP 版本下可運作。老舊外掛在較新 PHP 版本上出錯，是搬站常見的白畫面原因。
3. **盤點非標準設定**：自訂 .htaccess 規則、cron 排程、寄信設定（SMTP）、CDN 與快取外掛設定都要另外記錄，這些通常不會隨檔案搬過去。
4. **先在暫時網址完整測試**：走一次首頁、文章頁、分類頁、搜尋、表單與結帳流程，並確認暫時網址已避免被搜尋引擎索引。
5. **調整 DNS TTL**：依 DNS 服務商允許的範圍，在切換前一到兩天調短 TTL，減少切換時的快取等待時間。
6. **切換後的 SEO 檢查**：確認 robots.txt 正確、sitemap 可存取並重新提交、canonical 指向正式網址、HTTPS 與 www 導向規則一致、301 導向沒有斷鏈。切換後兩週內持續觀察 GSC 的檢索統計與索引狀態；出現 5xx 或索引異常時應優先排查。
7. **保留舊主機至少一到兩週**：確認新站穩定之前，不要急著關閉舊服務。

### Cloudways 是否一定比自行架站更省錢

不一定，應以總持有成本評估。

同規格 VPS 的直接月費通常低於代管平台，因為少了平台服務費；初期環境建置、快取與安全性設定、每月系統更新與監控、故障排查時間也都是成本。這些工作若需要外包，或會排擠內容與行銷工作，代管平台的加值費可能較有價值。

如果目前使用中高價位共享主機或傳統虛擬主機，改用代管雲端平台可能在接近的月費下取得不同的效能與擴充彈性；是否划算仍取決於實測資源需求與維運成本。

判斷方式是實際列出一年的兩份試算：一份是代管方案的月費、附加服務與預估流量備份費用；另一份是自建的機器費用加上估算的維運時數成本。數字擺在一起後，答案會隨團隊組成而不同。

真正該先做的一步，是在換主機前量測現況：用 GSC 的檢索統計資料看平均回應時間與伺服器錯誤比例，用 PageSpeed Insights 的實機資料（CrUX）看 LCP 與 INP 的實際表現，再對照現有主機的資源使用率。若瓶頸來自伺服器，換平台可能改善效能；若瓶頸來自肥大的外掛、未壓縮圖片或第三方追蹤腳本，應先處理網站端問題。先分辨問題所在，再決定預算投向。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Cloudways Pricing & Plans](https://www.cloudways.com/en/pricing.php)：驗證目前產品、方案、附加服務與部分價格。
- [Cloudways 基礎設施供應商說明](https://support.cloudways.com/en/articles/5120648-which-infrastructure-provider-do-i-have-to-choose)：驗證 Flexible 可選供應商。
- [Cloudways 流量費說明](https://support.cloudways.com/en/articles/5119679-bandwidth-charges-of-infrastructure-providers)：驗證 AWS、Google Cloud 與 DigitalOcean 的超額流量費率。
- [Cloudways Cloudflare Enterprise 說明](https://support.cloudways.com/en/articles/6009152-how-to-enable-cloudflare-on-your-application)：驗證 Cloudflare Enterprise 費率。
- [Cloudways Rackspace Email 說明](https://support.cloudways.com/en/articles/5133515-how-to-use-rackspace-email-add-on)：驗證信箱附加服務費率。
- [Cloudways staging 操作說明](https://support.cloudways.com/en/articles/5124886-how-to-create-a-staging-environment)：驗證 staging 與部署建議。
