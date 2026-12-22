# APIS是什麼？給非工程師的 API 概念、串接流程與風險入門

[己見室原文](https://jikensitu.com/seo-knowledge/what-are-apis/) · 2026-12-07 UTC · [主題參考](../../references/python.md)

行銷、營運或 SEO 的日常工作常會碰到 API。例如想把 Google Search Console 的數據自動匯進報表、把官網表單名單同步到 CRM，或讓 GA4 收到後台訂單的轉換資料，工程師或外包廠商常會回一句「這個要串 API」。沒有技術背景的人聽到這句話，通常很難判斷要花多少時間、要開哪些權限、壞掉時該找誰。

先用非工程師看得懂的方式掌握 API 的基本概念、一次串接的完整流程與認證、權限的差別，再用企業導入前的問題清單盤點資安和維護風險。和工程師或供應商討論需求時，也會更有方向。

## apis是什麼，用生活情境理解系統如何交換資料

API 的全名是 Application Programming Interface，中文常譯為「應用程式介面」。簡單來說，它是兩套系統之間約定好的溝通方式：一方照規則提出要求，另一方照規則回覆資料或執行動作。

最常用的比喻是餐廳點餐。你（客戶端）不會走進廚房自己炒菜，而是看著菜單向服務生點餐，服務生把單子交給廚房，再把餐點端回來。API 有三個核心概念，都能在這個情境裡找到對應：

| 概念 | 餐廳情境 | 系統情境 |
| --- | --- | --- |
| 請求（Request） | 你向服務生點一份牛肉麵、不要香菜 | 報表工具向 GSC 要「過去 28 天、某網址的點擊與曝光數」 |
| 回應（Response） | 服務生端來餐點，或告訴你今天賣完了 | GSC 回傳數據，或回覆「沒有權限」「查詢格式錯誤」 |
| 規格（Specification） | 菜單上寫了有哪些餐點、怎麼點、加價規則 | API 文件寫明可以查哪些資料、參數格式、次數上限 |

規格是非工程師最容易忽略的一環。API 只能做文件裡寫明的事，對方沒有開放的資料，無論怎麼串都拿不到。在評估專案時，先看 API 文件有沒有提供需要的欄位，比先討論怎麼寫程式實際得多。

放回網站和行銷的場景，常見的例子有：

- **官網表單串 CRM**：訪客送出詢價表單後，網站透過 CRM 的 API 建立一筆新名單，業務不用再手動複製貼上。
- **分析工具串接**：電商後台在訂單完成時，透過 GA4 的 Measurement Protocol 將購買事件送進 GA4。Measurement Protocol 用於補充既有的 gtag、Tag Manager 或 Firebase 自動蒐集，而非完全取代它們（[Google Analytics Measurement Protocol 官方文件](https://developers.google.com/analytics/devguides/collection/protocol/ga4)）。
- **SEO 報表自動化**：用 Search Console API 依查詢字詞與頁面擷取曝光、點擊、CTR，匯進 Looker Studio 或試算表，追蹤 GSC 曝光增加但 CTR 下降這類變化。Search Analytics API 的資料列依點擊排序，且不保證回傳所有資料列，報表設計時要保留這個限制（[Search Console Search Analytics: query](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)）。

這些情境都是一個系統依照對方公布的規格提出請求，再接收回應。搞懂這個結構以後，再看各種串接專案就清楚多了。

## 一次 API 串接通常會經過哪些步驟

API 串接不會只寫一行程式碼就結束。一個能長期穩定運作的串接，通常會走過下面五個階段：

1. **需求確認**：先講清楚要從哪個系統拿什麼資料、送到哪裡、多久更新一次。例如「每天早上 8 點，把前一天 GSC 各頁面的點擊數寫進 Google 試算表」。接著對照 API 文件，確認對方有沒有提供這些欄位、有沒有資料延遲或查詢筆數的限制。
2. **認證**：向服務商申請存取權，取得 API Key 或完成 OAuth 授權，讓對方知道「是誰在要資料、他能拿哪些資料」。
3. **送出請求**：程式依規格組出請求，指定要呼叫的位置、動作和內容。
4. **處理回應**：接收對方回傳的資料，檢查是否成功，再轉成內部系統需要的格式，例如把日期格式統一，或把英文欄位對應到報表欄位。
5. **錯誤監控**：記錄每次呼叫的結果，失敗時自動重試或發通知，避免報表默默停更好幾週都沒人發現。

第三、四步會出現幾個常見術語，看懂它們，讀 API 文件或工程師回報時會輕鬆很多：

| 術語 | 白話解釋 | 例子 |
| --- | --- | --- |
| Endpoint | API 的服務網址，每個網址對應一種功能 | `/sites/{siteUrl}/searchAnalytics/query` 代表查詢搜尋成效 |
| Method | 對資源做的動作，常見有 GET（讀取）、POST（新增或送出）、PUT／PATCH（更新）、DELETE（刪除） | 讀取訂單用 GET，建立 CRM 名單用 POST |
| Payload | 請求或回應夾帶的資料內容，多半是 JSON 格式 | `{"startDate": "2026-09-01", "dimensions": ["page"]}` |
| Status Code | 伺服器回報處理結果的三位數代碼 | 200 成功、401 未認證、429 請求太頻繁 |

HTTP method 的定義可參考 [MDN HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)。

狀態碼是判斷問題出在哪裡最快的線索。實務上常見的狀況和處理方向整理如下：

| 狀態碼 | 意思 | 這時可以先檢查 |
| --- | --- | --- |
| 2xx（如 200、201） | 成功 | 回傳資料是否符合預期，有沒有缺欄位 |
| 400 | 請求格式有誤 | 參數名稱、日期格式、必填欄位 |
| 401 | 未通過認證 | 金鑰或 token 是否過期、是否帶錯 |
| 403 | 身分已知但沒有權限 | 帳號有沒有被加入該資源，例如 GSC 資源的使用者權限 |
| 404 | 找不到資源 | endpoint 路徑或資源 ID 是否正確 |
| 429 | 超過頻率限制 | 降低呼叫頻率、加入間隔與重試機制 |
| 5xx（如 500、503） | 服務端出錯 | 通常是對方的問題，稍後重試並觀察服務狀態 |

4xx 屬於客戶端錯誤，5xx 屬於伺服器端錯誤，這樣分類可以幫你快速判斷該由內部修正，還是等待服務商處理（[MDN HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)）。

### API Key、OAuth 與權限為什麼要分清楚

認證方式決定了誰能用 API、能用到什麼程度。常見的兩種方式用途不太一樣：

| 認證方式 | 運作概念 | 常見用途 | 注意事項 |
| --- | --- | --- | --- |
| API Key | 一組代表專案或應用程式的字串，呼叫時附上 | 接受 API Key 的公開性質或專案層級服務，例如地圖、翻譯 | API Key 不等同於使用者授權；外洩時可能被他人濫用，應加上 API 與應用程式限制 |
| OAuth 2.0 | 使用者登入並同意授權後，應用程式取得有時效的 access token | 需要存取個人或帳戶資料，例如讀取 GSC、GA4、Google 雲端硬碟 | 授權範圍（scope）要設定清楚，並依服務商規則處理 access token 的到期與更新 |

OAuth 的好處是使用者不必把帳號密碼交給第三方工具，而且能指定只開放讀取 Search Console 資料這類有限範圍。OAuth access token 帶有 scope 與有效期等屬性；Search Console API 的一般存取也要求 OAuth 2.0 憑證（[RFC 6749 OAuth 2.0 規格](https://datatracker.ietf.org/doc/html/rfc6749)、[Search Console API 前置條件](https://developers.google.com/webmaster-tools/v1/prereqs)）。

兩種方式都要搭配**最小權限原則**：只給完成任務所需的最小權限和範圍。實際做法可以參考以下清單：

- 報表工具只需要讀數據，就只開唯讀權限，不給管理或刪除權限。
- 為每個應用程式或每位成員分別建立金鑰，出問題時比較好追查，也能單獨停用。
- 替 API Key 設定限制，例如限定可呼叫的 API、來源網域或 IP。
- 金鑰不要寫進網頁原始碼、公開的程式庫或共用文件，改放環境變數或 Secret Manager 這類密鑰管理服務。
- 定期輪替金鑰，刪除不再使用的舊金鑰。

Google Cloud 也建議在正式環境盡量改用 IAM 和短效憑證，減少長期有效金鑰外洩的風險（[Google Cloud：Best practices for managing API keys](https://docs.cloud.google.com/docs/authentication/api-keys-best-practices)）。另外要提醒一點：跟廠商或同事溝通時，任何金鑰和 token 都不該直接貼在 Email、聊天群組或工單裡，應透過權限管理介面或密鑰管理工具交接。

## 企業導入 API 前要先問的問題

大多數 API 專案出狀況，問題都不在第一次串接成功那天，而在上線半年後：資料開始對不起來、帳單突然暴增、負責的工程師離職，或供應商改了規格。己見室在協助品牌做數據追蹤和報表自動化時，會建議在動工前先用一份清單把風險盤點出來：

| 評估面向 | 要先問的問題 | 沒問清楚可能發生的狀況 |
| --- | --- | --- |
| 資料來源 | 資料的正本在哪個系統？更新頻率和延遲多久？欄位定義和內部報表是否一致？ | 新近資料可能仍在處理；GA4 的部分報表或探索也可能出現閾值、抽樣或 other row，直接比對會出現數字差異 |
| 隱私 | 會不會傳送姓名、Email、電話等個資？有沒有取得使用者同意？資料存放在哪個地區？ | 違反隱私法規或平台政策，例如把個資送進不允許的分析工具 |
| 費用與計量 | 依呼叫次數、資料量還是席次計價？免費額度多少？超量怎麼收費？ | 迴圈程式寫錯導致大量呼叫，月底收到意外帳單 |
| 錯誤復原 | 失敗時會不會重試？漏掉的資料能不能補抓？誰會收到告警？ | 串接中斷好幾週沒人發現，報表出現無法補回的斷層 |
| 供應商依賴 | API 版本多久淘汰一次？有沒有提前公告？換供應商時資料能否匯出？ | 舊版 API 停用後功能直接失效，或被單一平台綁住 |
| 維護責任 | 誰擁有帳號和金鑰？誰負責監控與更新？文件寫在哪裡？ | 外包結案或人員離職後，沒人知道金鑰放在哪、程式怎麼改 |

這份清單最好在需求確認階段就和行銷、IT、法務及供應商一起過一遍。資安方面，OWASP 列出的 API 常見風險包括物件層級授權失效、資源消耗無限制，以及 API 資產盤點不當等，許多企業根本不知道自己有多少還在運作的舊串接（[OWASP API Security Top 10 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)）。建議可以從建立一份串接清單開始，記錄每個串接的用途、負責人、使用的憑證、權限範圍和最後檢查日期。這份清單在網站搬家、更換 CRM 或 GA4 重新配置時特別有用，可以避免舊串接在沒人注意的情況下繼續傳送資料。

## API 和資料庫、Webhook 有何不同

許多人會把所有系統自動化都叫做 API，但資料庫、API、Webhook 的角色並不相同。比較時可以看三件事：誰發起、什麼時候傳送、適合什麼情境。

| 項目 | 資料庫 | API | Webhook |
| --- | --- | --- | --- |
| 本質 | 儲存資料的地方 | 對外提供資料或功能的溝通介面 | 事件發生時由來源系統主動發出的通知 |
| 誰發起 | 有權限的內部系統直接讀寫 | 需要資料的一方主動提出請求 | 擁有資料的一方在事件發生時主動推送 |
| 何時傳送 | 查詢或寫入時 | 呼叫方想要時，例如排程每小時一次 | 事件當下，例如訂單成立、表單送出 |
| 適用情境 | 系統內部保存與管理資料 | 定期拉取報表、查詢即時資訊、建立或修改資料 | 需要即時觸發後續動作，例如新訂單通知出貨系統 |
| 生活比喻 | 餐廳的食材倉庫 | 你向服務生點餐 | 餐點好了，店家主動按鈴叫號 |

一般外部合作夥伴不會拿到資料庫的直接存取權，多半是透過 API 取得經過整理和權限控管的資料，這樣也比較安全。

API 和 Webhook 最容易混淆。在取得資料的情境裡，API 通常採拉取模式，由需要資料的一方主動發出請求；Webhook 則由來源系統在新事件發生時推送通知。假設要掌握新訂單，用 API 需要每隔幾分鐘查詢一次；用 Webhook 則能在訂單成立時收到通知。Webhook 適合即時事件通知，也能減少輪詢 API 所需的資源與額度消耗（[GitHub Docs：About webhooks](https://docs.github.com/en/webhooks/about-webhooks)）。實務上兩者常一起使用：Webhook 先通知訂單成立，接收端再呼叫 API 取得完整的訂單明細。

分清楚這三者，和工程師討論需求時就能講得更精準。例如「表單送出後要即時通知業務」適合用 Webhook，「每週彙整 GSC 數據」適合排程呼叫 API，而「分析歷史訂單」可能直接從資料倉儲撈資料最有效率。

## 常見問題

### apis是什麼，API 後面為什麼常有 s

API 是 Application Programming Interface 的縮寫，APIs 只是英文的複數寫法，代表多個 API，例如「Google 提供許多 APIs」。搜尋時打 apis 或 api，指的是同一個概念，意思沒有差別。中文文章通常直接寫 API，不需要特別加 s。

### 不會寫程式可以使用 API 嗎

可以。Zapier、Make、n8n 這類無程式或低程式自動化工具已經把常見服務的 API 包成模組，只要點選觸發條件和動作，就能完成「表單送出後寫入試算表並通知 Slack」這類流程。Looker Studio 的連接器也能讓你不寫程式就拉進 GSC、GA4 的數據。

不過工具只是降低了寫程式的門檻，下面這幾件事還是要自己搞懂：

- 你授權了哪些帳號、開放了哪些權限範圍。
- 資料從哪裡流到哪裡，有沒有經過第三方伺服器，是否包含個資。
- 工具方案的執行次數上限和計費方式。
- 流程失敗時會不會通知你。

具備這些基本判斷，就算不寫程式，也能安全又穩定地使用 API。

### API Key 外洩怎麼辦

發現 API Key 外洩時（例如不小心推上公開的 GitHub，或貼在公開文件裡），請立刻處理：

1. **立即撤銷或輪替金鑰**：在服務商後台停用外洩的金鑰並產生新金鑰。光是把貼出來的內容刪掉並不夠，因為金鑰可能早已被抓走，程式庫的歷史紀錄也可能還查得到。
2. **更新使用中的系統**：把新金鑰換到正式環境的環境變數或密鑰管理服務，確認串接恢復正常。
3. **檢查日誌與用量**：查看金鑰外洩期間有沒有異常呼叫、陌生來源 IP、用量暴增或意外費用。
4. **檢視並收緊權限**：確認金鑰原本的權限是否過大，補上 API 限制、來源限制和用量告警。
5. **依服務商官方指引處理**：各家平台的撤銷流程、帳單異常申訴和通報方式不同，應以服務商的官方安全指引為準；如果外洩牽涉個資，也要同步通知公司的資安或法務負責人。

事後建議把外洩原因記錄下來，並把金鑰掃描工具、密鑰管理和定期輪替納入串接的維護流程，降低再次發生的機率。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Cloud：Best practices for managing API keys](https://docs.cloud.google.com/docs/authentication/api-keys-best-practices)
- [OWASP API Security Top 10 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/)
- [MDN：HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
- [MDN：HTTP request methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)
- [RFC 6749：The OAuth 2.0 Authorization Framework](https://datatracker.ietf.org/doc/html/rfc6749)
- [GitHub Docs：About webhooks](https://docs.github.com/en/webhooks/about-webhooks)
- [Google Analytics Measurement Protocol](https://developers.google.com/analytics/devguides/collection/protocol/ga4)
- [Search Console API](https://developers.google.com/webmaster-tools)
- [Search Console Search Analytics: query](https://developers.google.com/webmaster-tools/v1/searchanalytics/query)
- [Search Console API 前置條件](https://developers.google.com/webmaster-tools/v1/prereqs)
- [Google Analytics：資料儲存與顯示方式](https://support.google.com/analytics/answer/13888627?hl=zh-Hant)
- [Google Analytics：資料品質](https://support.google.com/analytics/answer/12856703?hl=zh-Hant)
