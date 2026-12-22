# Google Search Console驗證教學，4個方法快速完成驗證程序

[己見室原文](https://jikensitu.com/seo-knowledge/gsc-verification/) · 2026-12-04 UTC · [主題參考](../../references/analytics.md)

接手網站要在 Google Search Console 完成驗證時，先確認自己能否修改網域的 DNS 設定，或只能進入網站後台(CMS)調整網頁。能改 DNS 就可建立涵蓋所有子網域與 http/https 協定的網域資源；只能動 CMS 時，則改用網址前置字元資源，再搭配 HTML 標記、HTML 檔案或 Google 代碼管理工具完成驗證。

## 先確認資源類型：網域資源或網址前置字元資源

打開 Search Console 左上角的資源選單，看要驗證的那一筆怎麼顯示。如果只有網域名稱，例如 example.com，旁邊還標示網域資源，它就涵蓋這個網域底下所有子網域，以及 http、https 開頭的網址。這類資源只能用 DNS 記錄驗證，請直接看網域資源驗證段落。如果顯示的是以 https:// 或 http:// 開頭的完整網址，就屬於網址前置字元資源，只涵蓋該網址開頭底下的頁面。這類資源除了 DNS，還能用 HTML 標記、HTML 檔案與 Google 代碼管理工具驗證，請看網址前置字元資源段落。

## 網域資源驗證：在網域名稱供應商新增 DNS 記錄

1. 先查網域的 nameserver 指向哪個 DNS 服務，例如 Squarespace 或 Cloudflare，再到那個後台新增一筆 TXT 記錄。記錄值貼上 Search Console「設定」擁有權驗證頁提供的驗證碼，開頭為 google-site-verification=。
2. 主機名稱依供應商的格式填寫，多數後台用 @ 代表根網域，部分後台要求留空。填入完整網域時，記錄可能變成 example.com.example.com，Google 會讀不到。
3. 保留原本的 nameserver，以及既有的 A、CNAME、MX、TXT 記錄，只新增這一筆。儲存後回到 Search Console 按「驗證」，通過後也繼續保留這筆 TXT 記錄。

文中截圖來自已停止服務的 Google Domains 後台，網域移到 Squarespace 或其他供應商後，欄位名稱與位置會不同，找到 DNS 記錄設定後照上述欄位填寫即可；新記錄生效需要一段時間，按驗證未通過時，可以稍後再試一次。




## 網址前置字元資源：用 HTML 標記、HTML 檔案或 GTM 驗證

### HTML 標記

網站後台可以編輯原始碼，或能透過 WordPress 外掛(例如 [Header Footer Code Manager](https://tw.wordpress.org/plugins/header-footer-code-manager/))在 <head> 插入程式碼時，建議使用這個方法。

1. 在擁有權驗證頁展開「HTML 標記」，複製 <meta name=”google-site-verification” content=”你的驗證碼” /> 這段程式碼。
2. 把程式碼貼到首頁的 <head> 區段內，位置在 <body> 開始之前。使用主題設定或外掛時，輸出位置要選 head。首頁需要在未登入的狀態下也能開啟。
3. 儲存並清除網站快取，然後用無痕視窗開啟首頁，檢視原始碼並搜尋 google-site-verification。找得到這段標記，再回到 Search Console 按「驗證」。

驗證通過後要保留這段標記。網站改版或更換主題時，記得把標記一起搬過去，標記被移除後，驗證狀態也會跟著失效。

### HTML 檔案

這個方法和上傳 robots.txt、sitemap 的做法類似，適合能用 FTP 或主機檔案管理工具上傳檔案的網站。

1. 在擁有權驗證頁展開「HTML 檔案」，下載驗證檔。這是以 google 開頭的 .html 檔，檔名與內容都要維持原樣。
2. 把檔案上傳到資源網址對應的根目錄。例如資源是 https://www.example.com/，上傳後的檔案網址就是 https://www.example.com/ 加上驗證檔名。
3. 用瀏覽器開啟這個檔案網址，畫面顯示 google-site-verification 字樣後，回到 Search Console 按「驗證」。如果出現 404、登入頁或被轉到其他網址，代表主機、外掛或 CDN 設定擋住了檔案，Google 也會讀不到，需要先調整設定。

驗證通過後，檔案要繼續留在原位。

延伸閱讀：  
[robots.txt建立指南，禁止爬蟲爬取特定連結](https://jikensitu.com/seo-knowledge/robotstxt-introduction/)  
[Sitemap是什麼？免費開源Sitemap產生器完成網站地圖！](https://jikensitu.com/seo-knowledge/how_to_generate_sitemap/)

### Google 代碼管理工具(GTM)

Google 代碼管理工具就是 Google Tag Manager，它用一組容器程式碼集中管理網站上的追蹤代碼。網站已經安裝 GTM 時可以用這個方法，但需要同時符合兩個條件：登入 Search Console 的 Google 帳戶，在該 GTM 容器擁有發布權限；網站上的容器程式碼依 GTM 提供的方式正確安裝。

1. 到 GTM 的「管理」頁開啟使用者管理，確認目前的 Google 帳戶對這個容器有發布權限。只有查看或編輯權限時，請容器管理員把權限調整為發布。
2. 檢查網站原始碼，<script> 那段要放在 <head> 內並盡量靠前，<noscript> 那段要緊接在 <body> 開始標籤之後。如果 noscript 放錯位置，或網站只裝了 script 那段，Search Console 可能偵測不到容器，導致驗證失敗。
3. 核對網站上的容器 ID(格式為 GTM- 開頭)和 GTM 後台一致後，在擁有權驗證頁選「Google 代碼管理工具」，按「驗證」。

驗證通過後要保留容器程式碼。移除 GTM 或更換容器，都會讓這個驗證方式失效。還沒安裝 GTM 的讀者，可以先參考[【Google Tag Manager基礎教學】找對追蹤碼，安裝GTM沒煩惱](https://jikensitu.com/seo-knowledge/install-gtm/)。

## 發現不認識的擁有者時怎麼處理

如果收到 Search Console 通知，發現有不認識的帳號成為擁有者，可以先核對該資源的擁有者清單，網域底下的子路徑資源也要一起看，並分清對方是由他人加入的委派擁有者，還是用自己的驗證權杖完成驗證的已驗證擁有者。接著向同事或網站代管商確認這是不是他們的帳號，同時記下對方使用的驗證方式。

確認是未授權的帳號後，就在 Search Console 移除這位使用者或擁有者。如果對方是已驗證擁有者，還要逐一找出並刪除屬於他的所有驗證權杖，例如網站上的 HTML 檔案、meta 標記或 DNS 記錄，否則對方仍能重新驗證；你自己和其他服務仍在使用的權杖則要保留。移除後再回到清單，確認對方沒有重新驗證。網站使用 WordPress 時，也要另外查核管理員名單，確認沒有不明帳號能透過主題或外掛設定加入驗證碼。

## 常見問題

### 同事或合作廠商只需要查看 Search Console 資料，也要做擁有權驗證嗎？

不需要。由擁有者到「設定」的使用者和權限頁面新增使用者，輸入對方的 Google 帳戶，再選擇權限即可。完整權限可以查看所有資料並執行部分操作，受限權限則以查看多數資料為主。管理其他使用者或調整驗證設定的人，才需要擁有者身分。

### 網站改版、換主機或換 DNS 供應商時，怎麼保住驗證狀態？

搬移前先到擁有權驗證頁，看目前用哪些方法完成驗證，再把對應的權杖一起帶到新環境。meta 標記要放進新主題的 <head>，驗證檔要上傳到新主機的根目錄，GTM 容器程式碼要照原方式安裝。更換 DNS 供應商時，先在新的 DNS 後台加入同一筆 TXT 記錄，再切換 nameserver。也可以同時保留兩種以上的驗證方法，其中一種失效時，資源仍能維持驗證。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Search Console 說明｜驗證網站擁有權](https://support.google.com/webmasters/answer/9008080?hl=zh-Hant)
- [Google Search Console 說明｜管理擁有者、使用者和權限](https://support.google.com/webmasters/answer/7687615?hl=zh-Hant)
