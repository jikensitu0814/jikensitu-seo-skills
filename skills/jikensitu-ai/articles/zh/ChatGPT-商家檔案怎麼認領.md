# ChatGPT 商家檔案怎麼認領？台灣商家的資格、驗證步驟與成效判讀

[己見室原文](https://jikensitu.com/latest-news/chatgpt-business-profile-taiwan/) · 2026-12-06 UTC · [主題參考](../../references/ai-search.md)

顧客直接問 ChatGPT 某個品牌有沒有分店、哪款商品比較適合自己時，回答可能附上商家檔案。台灣商家碰到這種情況，通常會先想知道 ChatGPT 上的商家檔案能不能自己管理，以及顧客看到的官網、簡介和退貨政策是不是最新版本。符合資格的電商和線上服務可認領或新增檔案，也能設定 Business Agent。販售商品的商家還可接上商品資料。實體門市以認領既有分店為主。先判斷自家的商家型態，就能知道從哪個驗證步驟開始。

## 台灣商家可以認領 ChatGPT 商家檔案嗎？

符合資格的台灣商家可以申請認領。台灣列在 OpenAI 的 [ChatGPT 支援地區清單](https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories)，認領資格還取決於商家型態、所在地與可用的驗證方式。電商和線上服務可查詢既有檔案或確認是否有新增選項。實體店和餐廳則先搜尋既有分店，再查看該筆資料提供哪些認領與驗證選項。 [OpenAI 商家設定指南](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

先分清楚兩個名詞。Business Hub 是商家登入後使用的管理後台，用來認領、驗證、編輯資料和查看成效；商家檔案是使用者在 ChatGPT 回答中點開後看到的公開資料頁。在 Business Hub 改的內容，經過審核後才會出現在商家檔案上。

| 商家型態 | 可以怎麼做 | 判斷重點 |
| --- | --- | --- |
| 有官網的電商、線上服務 | 認領既有檔案，或在 Business Hub 提供新增與驗證選項時新增 | 符合資格者可設定 Business Agent。販售商品的商家可另接商品 Feed |
| 實體店、餐廳 | 搜尋並認領既有分店 | 部分美國以外的既有名單可用商務電話或網站網域驗證；一般無法新增本地店家 |
| 同時經營官網與門市 | 比對線上檔案與各門市的既有檔案 | 同一位管理員可管理多份檔案。不同品牌各有檔案，門市需依各自的認領流程處理 |

這套功能在短期內有過一次範圍調整。OpenAI 於 2026/11/10 以 beta 形式推出 Businesses in ChatGPT，當時 Business Agent 只開放給符合資格的美國電商與線上服務；2026/11/19 開放符合資格的美國以外電商與線上服務認領檔案並發布 Agent。這次更新涵蓋電商與線上服務，實體門市維持依既有分店檔案申請認領。 [OpenAI 發布公告](https://openai.com/index/introducing-businesses-chatgpt/)

## 在 Business Hub 搜尋、認領並完成驗證

認領要由商家所有者或獲授權的代表操作。如果由代理商或行銷人員執行，先確認對方能使用檔案提供的驗證管道，例如商務電話、商務信箱、網域 DNS 或有權限連結的 Shopify 商店。若畫面要求所有者親自驗證，就由所有者登入自己的 ChatGPT 帳號完成。

1. 登入網頁版 ChatGPT，開啟 [Business Hub](https://chatgpt.com/business-hub)。用來登入的 ChatGPT 帳號之後會負責管理這個檔案，建議使用公司能長期控管的帳號。
2. 用店名搜尋，並以官網網址比對搜尋結果。實體店要再比對城市和地址，確認搜到的是自己要管理的那間分店。
3. 確認由哪個 ChatGPT 帳號管理這個檔案。認領成功後，已授權的管理員可在 Admins > Add member 按對方的 ChatGPT 帳號信箱邀請同事或代理商。
4. 從畫面提供的方式中選一種驗證：
   - 商務電話：從畫面提供的簡訊或自動語音來電選項取得驗證碼，再輸入系統傳送到檔案登記電話的驗證碼。
   - 商務信箱：輸入寄到商家信箱的驗證碼。
   - 網站網域：把 ChatGPT 顯示的 TXT 記錄加到網域的 DNS 設定，再按「Verify domain」。DNS TXT 記錄是放在網域設定裡的一段文字，用來證明你能管理這個網域，通常在網域註冊商或 Cloudflare 等 DNS 服務的後台新增。
   - Shopify：在 Shopify 後台的 ChatGPT 應用程式連結商店，或在 Business Hub 依序選擇「Shopify store」和「Connect Shopify」，使用有權限連結商店的帳號完成驗證。
5. 提交後，OpenAI 會審核認領申請，並用電子郵件通知結果或要求補件。審核期間可以在 Business Hub 查看進度，有需要時可選「Cancel claim」。 [OpenAI 認領與驗證步驟](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

同名商家很多的時候，用地址和城市比對正確分店。如果用店名搜不到，改用顧客習慣的公開名稱再搜一次。符合資格的線上商家如果看到新增選項，可以輸入官網網址並依畫面驗證。若實體門市仍找不到，先保留搜尋結果。若檔案顯示「Contact support」，依畫面提供商家名稱、官網、地址與檔案連結，讓客服辨認正確的分店。 [OpenAI 查找商家說明](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

成功認領和 Persona 驗證要查的事情不同。認領時的電話、信箱、網域或 Shopify 驗證，用來確認你和這家商家有關；部分功能或資料修改還需要所有者完成 Persona 身分驗證，可能會要求商業登記資料、代表權證明或政府核發的身分證件，而且只能透過安全流程上傳。如果一開始用其他方式完成認領驗證，之後可從 Business 分頁開啟商家檔案，在總覽找到「Complete verification with Persona」。如果用 Persona 新增檔案，通過審核後會自動刊出。檔案上的藍勾代表 OpenAI 已確認這個檔案由經過驗證的所有者或授權代表管理。 [OpenAI Persona 驗證說明](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

## 認領後怎麼更新商品資料與開啟 Business Agent？

認領完成後，先把公開欄位和官網現有內容逐一比對。可以編輯的欄位包括官網網址、商家簡介、分類、標誌、封面照片，以及配送或退貨政策。己見室小編建議，先統一官網、商家簡介和政策的版本，再處理商品資料與 Agent，後面兩者才不會引用到舊內容。

有販售商品的商家可接入商品資料，更新價格與庫存。符合資格的電商與線上服務也可另外設定 Business Agent，回答顧客對商品或服務的問題。

### 用 Shopify 型錄或商品 Feed 更新價格與庫存

商品 Feed 是一份列出所有商品的結構化檔案，每一列是一個商品或規格，內含價格、庫存、網址等欄位，讓 ChatGPT 讀到最新的商品資訊。依開店方式不同，接入的做法也不同：

| 開店方式 | 接入做法 | 更新方式 |
| --- | --- | --- |
| Shopify 商店 | 在 Business Hub 連結商店後使用既有 Shopify 型錄 | 在 Shopify 更新商品資料。若 Business Hub 提供「View products」，可比對同一市場的商品規格 |
| 其他電商平台或自架站 | 依 OpenAI 產品 Feed 規格上傳 CSV，或提供託管 Feed 網址 | 託管網址必須直接開啟 Feed 檔案本身 |

以 OpenAI 規格裡的 350 mL 藍色陶瓷馬克杯為例，以下是每列必填欄位中的四個。 [OpenAI 產品 Feed 規格](https://developers.openai.com/commerce/specs/file-upload/products)

| 欄位 | 範例值 | 核對重點 |
| --- | --- | --- |
| `item_id` | `MUG-350-BLUE` | 每個商品或規格都要有唯一且固定不變的識別碼，換季或改價時不要更換 |
| `url` | 商品詳細頁網址，盡量預選藍色規格 | 使用可公開開啟的固定網址，並確認頁面對應同一個商品規格 |
| `price` | `18.00 USD` | 依整合允許的幣別填寫商品售價，金額後空一格，再填三個大寫字母的 ISO 4217 幣別代碼 |
| `availability` | `in_stock` | 只能填 `in_stock`、`out_of_stock`、`pre_order`、`backorder`、`unknown` 其中一個，空白或填錯會讓整列被拒絕 |

標題、描述、品牌、賣家名稱、圖片網址、`target_countries` 和 `store_country` 也是必填欄位。CSV 儲存格裡如果有逗號、引號或換行，要用引號括起來，原本的引號要重複寫兩次。

上傳成功表示 OpenAI 已收到檔案。如果畫面提供上傳紀錄，先確認檔案處理是否完成。若部分商品缺漏或價格仍過時，到 Issues 分頁查看並修正有標示的列，再比對同一市場的商品規格。Agent 需另行發布，商品是否出現在回答中則由 ChatGPT 決定。 [OpenAI 商品資料接入說明](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

台灣商家可以依資格申請認領，但自行上傳商品 Feed 時，標準 OpenAI 格式目前以美國為目標市場，`target_countries` 和 `store_country` 在標準上傳時皆以美國為準。幣別、商品網址和尺寸制度也無法改變目標市場。若希望用商品 Feed 涵蓋其他市場，需先由 OpenAI 確認整合可用的國家與幣別。公開的標準規格沒有列出台灣或新台幣適用的整合。 [OpenAI 商品 Feed 市場規格](https://developers.openai.com/commerce/specs/file-upload/products#geo-tagging)

延伸閱讀｜[Product Schema 的價格與庫存欄位](https://jikensitu.com/seo-knowledge/product-schema/)

### 用顧客問題預覽 Business Agent

Business Agent 是代表品牌回答顧客問題的 AI 對話助手，開放給有官網且符合資格的電商與線上服務，包含美國以外的商家。在 Business 分頁開啟已認領的檔案，若畫面提供建立 Agent 的選項，就能檢查它會使用哪些資料、以常見問題預覽回答，並依提示完成驗證。修正回答後，可自行決定是否按 Publish。顧客只能與已發布的 Agent 對話。 [OpenAI Agent 設定指南](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

預覽時可以用「特價商品可以退貨嗎？」這類容易出錯的問題測試，並逐項比對：

- 回覆內容：是否和官網退貨政策的條文一致。
- 適用例外：如果特價品、客製品或拆封商品另有規定，回覆有沒有提到。
- 政策連結：附上的連結是否指向官網目前的退貨政策頁。

回答有偏差時，先修正商家檔案的公開資料或 Agent 的回覆指引，再用同一個問題重新預覽，直到結果正確才發布。

顧客會在另一個標示清楚的品牌對話裡主動和 Agent 互動。Agent 可以介紹商品和政策並附上官網連結，但無法替顧客下單、預約或查詢訂單，這些動作仍在你的網站上完成。依 [Business Agents Policy](https://openai.com/policies/business-agents-policy/)，Agent 必須表明自己是代表商家的 AI，不得編造商品、價格、庫存、評價或保證，與顧客問題有關的費用、條件與限制也要說明。另外，商家驗證通過不代表一定能使用 Agent，OpenAI 可以拒絕開通或延後某些類別。發布條件以[官方認領指南](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)與該政策為準。

## Business Hub 的提及、網站點擊與探索主題怎麼看？

Business Hub 的 Insights 會提供彙整後的成效數據，其中可用下面三個指標來判讀([官方 Insights 說明](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)):

| 指標 | 計算方式 | 怎麼使用 |
| --- | --- | --- |
| 提及 | 線上商家以 ChatGPT 回答引用官網為準。實體店以 ChatGPT 顯示該分店的結果為準，顧客未點開檔案或網站也會計入 | 觀察官網被引用或分店出現在回答中的頻率 |
| 網站點擊 | 使用者從 ChatGPT 點進官網的次數 | 判斷曝光是否帶來實際造訪 |
| 探索主題 | 提到或引用你的回答中，彙整出的共同主題分類 | 找出需要補充商品或政策資料的問題類型 |

探索主題是回答內容彙整後的分類，適合用來整理顧客關注的議題。商家看不到個別提問或對話，包括顧客和 Agent 的對話，報表也沒有個別使用者的購買意圖資料。

比較成效時，固定使用同一個檔案和相同長度的日期區間。能切換 7 天和 28 天時，本期和上期要用同一種區間長度記錄。假設 28 天內網站點擊增加，可在 GA4 的流量開發報表用工作階段來源比對同期被歸因到 ChatGPT 的造訪，以及已設定的登入、表單或購買事件。Business Hub 紀錄點擊，GA4 紀錄網站工作階段和事件，兩邊可各自用來看趨勢。 [Google Analytics 流量開發報表](https://support.google.com/analytics/answer/12923437?co=GENIE.Platform%3DDesktop&department=product+and+engineering)如果提及增加但點擊沒有跟著增加，可以對照探索主題，確認是不是某類問題的回答缺少能引導讀者點進官網的商品頁或政策頁。 [Google Analytics 流量開發報表](https://support.google.com/analytics/answer/12923437?co=GENIE.Platform%3DDesktop&department=product+and+engineering)

Insights 會在對話或互動量達到報表門檻後顯示，OpenAI 的公開說明未列出具體門檻。欄位空白時，資料可能仍在收集、活動量尚未達標，或該檔案目前未提供這項報表。先看指標旁的提示並完成要求的網站確認或驗證。如果網站資料已核對，數字仍未顯示，可提供檔案網址、指標、日期區間和畫面訊息給 OpenAI Support。 [OpenAI Insights 說明](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

延伸閱讀｜[用 GA4 設定表單送出的重要事件](https://jikensitu.com/seo-knowledge/creat_ga4_event/)

## 常見問題

### ChatGPT 商家檔案和 ChatGPT Business 各用在哪裡？

ChatGPT 商家檔案在 Business Hub 管理，提供給一般使用者在 ChatGPT 查詢品牌、門市和商品時參考。ChatGPT Business 是付費方案，前身是 ChatGPT Team，提供組織內部共用的協作工作空間，用途和商家檔案不同([ChatGPT Business 常見問題](https://help.openai.com/en/articles/8542115-chatgpt-business-general-faq))。認領商家檔案不需要訂閱 ChatGPT Business 或 Enterprise。

### 需要開 ChatGPT 廣告帳戶才能認領嗎？

不需要。符合資格的商家可以直接認領，不必有廣告帳戶或 ChatGPT Enterprise 合約。廣告與 Business Agent 都是選用功能。如果商家另有投放廣告的資格，可把 Agent 設為 ChatGPT 廣告的導流目的地。ChatGPT 的一般回答維持獨立。 [OpenAI 發布公告](https://openai.com/index/introducing-businesses-chatgpt/) [OpenAI 官方常見問題](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)

### 修改後的商家資料何時會在 ChatGPT 更新？

修改後的資料要先通過 OpenAI 審核才會刊出，刊出後還需要一段時間才會反映在商家檔案和 ChatGPT 回答中。官方沒有公布固定天數，可以在 Business Hub 查看該欄位目前的狀態：顯示「Awaiting verification」表示你還有驗證步驟沒完成；顯示「Reviewing your change…」表示正在審查。刊出後，分別確認公開檔案頁和 ChatGPT 回答是否已更新。等待一段時間仍然錯誤的話，聯絡 OpenAI Support，提供檔案連結、有誤的欄位，以及含時區的發生時間；驗證碼不要提供給客服([OpenAI 官方常見問題](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt))。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [ChatGPT and OpenAI API supported countries and territories](https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories)
- [Setting up your business on ChatGPT](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt)
- [Introducing Businesses in ChatGPT](https://openai.com/index/introducing-businesses-chatgpt/)
- [ChatGPT Business Hub](https://chatgpt.com/business-hub)
- [Product feed schema](https://developers.openai.com/commerce/specs/file-upload/products)
- [Business Agents Policy](https://openai.com/policies/business-agents-policy/)
- [ChatGPT Business: General FAQ](https://help.openai.com/en/articles/8542115-chatgpt-business-general-faq)
- [GA4 Traffic acquisition report](https://support.google.com/analytics/answer/12923437?co=GENIE.Platform%3DDesktop&department=product+and+engineering)
