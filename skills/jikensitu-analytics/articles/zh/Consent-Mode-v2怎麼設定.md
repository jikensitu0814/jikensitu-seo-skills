# Consent Mode v2怎麼設定？網站導入、驗證與排錯的完整實務教學

[己見室原文](https://jikensitu.com/seo-knowledge/consent-mode-v2/) · 2026-12-07 UTC · [主題參考](../../references/tracking.md)

網站已經裝好 GA4、Google Ads 追蹤碼，甚至加了一組 Cookie 同意彈窗，但打開 Google Ads 後台看到「請設定 Consent Mode v2」的提示還是會心跳一下：這會不會影響再行銷名單？GA4 的流量會不會突然掉一大截？很多網站主卡在「不知道要改什麼、要不要重做 GTM 設定」的階段，就把導入時程一直往後延。這篇會從角色定義、前置檢查、GTM 四步驟到驗證排錯完整拆解，讓你把 Consent Mode v2 一次接好、不影響現有數據軌道。

## Consent Mode v2 是什麼？Cookie Banner 有何差別

Consent Mode v2 是 Google 用來接收使用者「同意狀態」的一組訊號機制，會把使用者在 Cookie 彈窗上的選擇轉成參數，告訴 GA4、Google Ads 等 Google 標籤：現在可以放多少 Cookie、能不能用來追蹤轉換、能不能做再行銷。它不是 Cookie Banner，也不會取代同意管理平台（CMP），而是站在 CMP 與 Google 標籤之間的翻譯層。

實務上常見的狀況是：網站已經有 Cookie Banner，但同意結果只留在自己的資料庫，沒有轉成 Google 認得的參數，Google Ads 後台就會判斷「未導入」。三者的分工可以用下表比較。

| 元件 | 角色 | 主要工作 |
| --- | --- | --- |
| Cookie Banner | 使用者溝通介面 | 顯示同意選項、蒐集使用者勾選 |
| CMP（同意管理平台） | 同意狀態管理 | 分類 Cookie、儲存偏好、依地區套用規則 |
| Consent Mode v2 | Google 訊號傳遞層 | 將同意結果同步到 GA4、Google Ads 標籤 |

只做 Banner 而沒接 Consent Mode v2，Google 標籤就無法依使用者的同意選擇調整行為；廣告個人化、使用者資料傳送與模型化量測的可用性都可能受影響。

## 設定前要準備什麼？先檢查這 5 件事

導入前先花十分鐘做前置盤點，可以避免中途卡關或改到既有標籤。以下五件事是實務上最常遺漏的：

1. **使用的 CMP 是否為 Google 官方認證**：清單上的 CMP（例如 Cookiebot、OneTrust、Usercentrics、CookieYes）都已支援 Consent Mode v2，非清單內的自製 Banner 需要自己補 API 呼叫。
2. **GTM 是否有發布權限**：多數設定會透過 Google 代碼管理工具（GTM）的「同意設定」與「同意檢查」完成，需要有「發布」層級的權限。
3. **既有 GA4、Google Ads 標籤盤點**：確認再行銷、加強型轉換、Floodlight 等所有 Google 標籤，避免只改了一半導致資料落差。
4. **網站服務的地區**：EEA（歐洲經濟區）、英國、瑞士屬強制範圍，若你也投放歐洲市場，預設同意就必須設為 denied。
5. **理解四個 v2 參數**：
   - `ad_storage`：是否允許廣告相關 Cookie
   - `analytics_storage`：是否允許分析用 Cookie
   - `ad_user_data`：是否允許把使用者資料傳給 Google 廣告
   - `ad_personalization`：是否允許個人化廣告（再行銷）

前兩項在 v1 時代就存在，後兩項是 v2 新增的重點，也是最常被漏掉的訊號來源。

## GTM 要怎麼設定 Consent Mode v2？

不同 CMP 的介面雖然長得不一樣，但邏輯都是同一套：**先設定預設同意狀態，再依使用者選擇更新，最後讓 Google 標籤根據參數決定要不要觸發。** 開始動手前先決定要走哪一種模式。

- **Basic Mode**：Google 標籤在使用者同意前完全不載入，實作單純，但無同意的使用者不會有任何模型化資料。
- **Advanced Mode**：Google 標籤先以 denied 狀態載入，未同意時仍會送出無 Cookie 的匿名 ping，讓 GA4 與 Google Ads 可以進行行為建模。

Advanced Mode 會在預設同意狀態下載入 Google 標籤，拒絕同意時仍傳送無 Cookie 的量測訊號；Basic Mode 則在使用者與 Banner 互動前完全阻擋 Google 標籤。應由法務、隱私與量測需求共同決定，再進 GTM 完成四個步驟。

### CMP 如何收集同意訊號？

先進 CMP 後台把「Google Consent Mode v2 整合」的開關打開，這個選項在 Cookiebot、OneTrust、Usercentrics 等平台通常會獨立列出。接著檢查 Banner 文案是否有「分析」「廣告」「個人化」三類選項可以獨立勾選，並把地區規則設定為 EEA 顯示強制同意、其他地區依內部規範決定。只放彈窗卻沒把使用者的勾選同步到 Google 標籤，等於白裝一場。

### GTM 如何設定預設同意？

在 GTM 建立「同意初始化 – 全部網頁」觸發條件，並使用官方或 CMP 提供的模板設定 default consent。EEA、英國、瑞士請將四個參數全部設為 denied，其他地區可依合規策略決定 granted 或 denied。設定完成後，一定要確認這組 Tag 的觸發順序早於 GA4、Google Ads 等所有 Google 標籤，否則預設值會來不及生效，導致同意前的資料被送出。

### 使用者選擇後如何更新？

使用者點下接受、拒絕或自訂偏好後，CMP 需要呼叫 `gtag('consent', 'update', {...})`，把四個 v2 參數依勾選結果切換為 granted 或 denied。你可以把它想成門禁通行證：GA4 需要 `analytics_storage` 通行，Google Ads 轉換需要 `ad_storage` 與 `ad_user_data`，再行銷則額外需要 `ad_personalization`。任何一張證缺少，對應的標籤就會自動降級或停止收集。

### 發布前如何測試同意情境？

進 GTM 預覽模式，跑過四種情境：全部接受、全部拒絕、只允許分析、只允許廣告。在每一種情境下點開「Consent」分頁，確認四個參數的狀態符合預期，再看 GA4、Google Ads、再行銷標籤的觸發結果是否合理。四種情境都通過後再按下 GTM 的「提交」發布，避免正式站上出現「同意了卻沒收到資料」或「拒絕了還是打了 Cookie」的狀況。

## Consent Mode v2 如何驗證已生效？

發布後不要只看 GA4 有沒有進資料，建議搭配三種工具交叉驗證，才能確認四個參數都有正確傳出。

| 檢查工具 | 看哪裡 | 成功狀態 |
| --- | --- | --- |
| Google Tag Assistant | 點開任一 Google 標籤的 Consent 區塊 | 四個參數依情境顯示 granted 或 denied |
| 瀏覽器 DevTools Network | 過濾 `collect`、`google`、`gtag` 請求，檢查 `gcs`、`gcd` 參數 | 拒絕時 `gcs=G100`、同意時 `gcs=G111`，且有 `gcd` 值 |
| GA4／Google Ads 後台 | GA4 報表「行為模型化」、Google Ads「診斷」頁 | 顯示 Consent Mode 已啟用、有收到 Consent Signal |

Tag Assistant 適合快速看單頁狀態，Network 可以驗證真的送到 Google 的參數值，後台則需要等 24–48 小時才會出現統計數字。三個工具都對得起來，才算完整導入。

## 常見問題

**Q1：導入後 GA4 流量掉了很多是正常的嗎？**
如果選 Basic Mode，未同意的使用者不會被記錄，數字確實會下降；Advanced Mode 則會有模型化流量補齊。掉幅超過 30% 通常代表預設 consent 設錯，或標籤觸發順序有問題，建議回頭檢查 Step 2。

**Q2：需要手動重送已經發生的事件嗎？**
不用。Consent Mode v2 是即時訊號機制，使用者更新同意後，後續事件會自動用新狀態送出。過去在 denied 狀態下沒收到的資料無法補送，這也是預設 consent 設定要謹慎的原因。

**Q3：沒在期限內導入會怎樣？**
針對 EEA 使用者，未導入 Consent Mode v2 的網站無法使用再行銷名單、加強型轉換與新客獲取出價，Google Ads 成效會顯著受影響，也可能收不到部分轉換資料。

**Q4：v2 跟 v1 差在哪？**
v1 只有 `ad_storage`、`analytics_storage` 兩個參數，v2 加上 `ad_user_data`、`ad_personalization`，讓 Google 能分辨「允許收 Cookie」與「允許用於個人化廣告」兩件不同的事，是廣告端合規的必要條件。

導入完成後，建議回頭盤點網站的 GA4 事件、Google Ads 轉換與再行銷名單，確認四個參數都在對的時機切換、模型化流量有正常出現，Consent Mode v2 才算真正上線。若你在檢查 GTM 設定、比對數據落差或規劃隱私與 SEO 整體策略時卡關，[己見室 JiKenSitu](https://jikensitu.com/) 可以協助做完整的技術診斷與追蹤架構優化，讓合規與成效兼顧。

## 引用連結、參考連結

- [Google Tag Platform：Consent mode overview](https://developers.google.com/tag-platform/security/concepts/consent-mode)：用於確認 Basic／Advanced Mode 的資料傳送行為。
- [Google Tag Platform：Set up consent mode on websites](https://developers.google.com/tag-platform/security/guides/consent)：用於確認四個 v2 參數、預設與更新同意狀態的實作。
- [GA4 說明：Behavioral modeling for consent mode](https://support.google.com/analytics/answer/11161109)：用於確認行為模型化的資格與資料門檻。
