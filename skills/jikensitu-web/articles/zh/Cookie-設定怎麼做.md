# Cookie 設定怎麼做？網站權限告知、同意管理與實務檢查

[己見室原文](https://jikensitu.com/seo-knowledge/cookie-consent-settings/) · 2026-12-06 UTC · [主題參考](../../references/web.md)

網站掛了同意通知視窗，卻不確定使用者按下「拒絕」之後，GA4 和廣告像素是否真的停止使用非必要的儲存空間，這是實務上常見的落差。Cookie 設定的重點是讓介面上的選擇和瀏覽器裡實際寫入、傳送的資料一致；以下從定義、盤點、介面設定到瀏覽器實測，依序拆開可執行的步驟。

## Cookie 設定不只是跳出通知視窗

Cookie 是網站寫入使用者瀏覽器的一小段資料，用來記住狀態，例如登入身分、購物車內容、語言偏好，或替訪客標上一組識別碼，讓分析與廣告工具在跨頁、跨次造訪時串接行為。除了 Cookie，localStorage、sessionStorage 與其他裝置識別技術也常納入同一套同意管理，因為它們同樣會在使用者裝置上讀寫資料。

實務上會把 Cookie 分成兩大類。必要 Cookie 是維持網站基本功能所需的項目，像是登入工作階段、購物車、表單防偽（CSRF token）、負載平衡與部分安全防護。非必要 Cookie 則包含分析、廣告再行銷、A/B 測試、個人化推薦、第三方客服與社群嵌入內容。分類時應以功能是否為提供服務所必需為準；分析數據雖然對行銷重要，使用者通常仍可在未啟用分析的情況下完成瀏覽與結帳，因此通常歸在非必要類別。

同意管理（Consent Management）是把使用者的選擇轉成「哪些標籤可載入、哪些資料可寫入」的實際控制。常見問題是介面與行為脫鉤：通知視窗寫著「拒絕非必要 Cookie」，但 GA4 與 Meta Pixel 在頁面載入時已執行，使用者的選擇沒有改變後續行為。這會造成告知內容與實際處理不一致，也會讓數據判讀混入原本未規劃蒐集的流量。

若網站以同意作為蒐集或利用個人資料的依據，同意紀錄應能對應使用者選擇、時間與當時適用的 Cookie 政策版本，以利日後說明或舉證。台灣《個人資料保護法》對蒐集、處理與利用個人資料設有目的、告知及當事人權利等要求；Cookie 是否構成個人資料，以及告知與同意的具體做法，仍須依蒐集目的、實際用途與服務對象判斷。涉及跨境訪客或高風險資料處理時，應由法務或個資專業人員依網站實況確認。[個人資料保護法第 3、5、7、8 條](https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=I0050021)可作為初步檢查依據。

## 建立 Cookie 設定前先盤點追蹤工具

在動手設定介面之前，先做一份追蹤工具清單；清單不完整時，同意管理容易漏掉項目。建議開一份表格，列出網站上所有可能在使用者裝置寫入資料、讀取資料或向外部服務傳送資料的來源。

盤點時依這四個來源逐一檢查：

1. **分析工具**：GA4、Microsoft Clarity、Hotjar、站內搜尋分析、熱區工具。
2. **廣告與轉換追蹤**：Google Ads、Meta Pixel、LINE Tag、TikTok Pixel、聯盟行銷追蹤參數。
3. **客服與互動元件**：線上客服 Widget、聊天機器人、電子報彈窗、預約系統、問卷工具。
4. **嵌入式第三方內容**：YouTube 影片、Google Maps、社群貼文嵌入、字型與 CDN 資源。

第三與第四類最容易被漏掉。嵌入式 YouTube 播放器、地圖與客服 Widget 都可能在頁面載入或互動後建立外部請求、儲存識別資訊；實際行為會隨元件設定與使用者互動而異，因此應一起納入同意控制與瀏覽器實測。若希望在同意前不載入嵌入式內容，先顯示替代區塊，取得對應類別同意後再建立 iframe。

列出清單後，用「目的」與「啟用條件」兩個欄位分類，這份表就是之後設定同意類別與標籤觸發條件的依據：

| 工具 | 類別 | 目的 | 啟用條件 |
| --- | --- | --- | --- |
| 登入 Session | 必要 | 維持登入狀態 | 永遠啟用 |
| CSRF Token | 必要 | 表單安全驗證 | 永遠啟用 |
| GA4 | 分析 | 流量與行為分析 | 使用者同意分析類別 |
| Google Ads / Meta Pixel | 廣告 | 轉換追蹤與再行銷 | 使用者同意廣告類別 |
| 客服 Widget | 功能 | 線上諮詢 | 使用者同意功能類別 |
| YouTube 嵌入 | 功能／行銷 | 影片播放 | 對應同意後才載入 iframe |

要確認清單有沒有漏，可以在乾淨的瀏覽器設定檔開啟網站，打開開發者工具的 Application 面板，查看 Cookies、Local Storage 與 Session Storage，再對照 Network 面板中發往外部網域的請求。清單上沒有、但瀏覽器裡出現的項目，通常來自佈景主題、外掛或歷史遺留標籤，應找出來源後決定歸類、延後載入或移除。

## Cookie 同意介面應如何設計與設定

介面設計的核心是讓「同意」與「拒絕」的難度對等。EDPB Cookie Banner Taskforce 報告指出，需取得同意的 Cookie 預設不得在同意前設定，且多數成員國主管機關認為：Cookie 橫幅提供接受按鈕卻沒有拒絕選項，不符合有效同意要求。[EDPB Cookie Banner Taskforce Report](https://www.edpb.europa.eu/system/files/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf)可作為面向歐盟使用者時的設計參考。實際設定時可以把握幾個原則：

- 第一層同時提供「接受全部」「拒絕全部」「偏好設定」，三者字體大小、按鈕尺寸與對比度保持可辨識。
- 非必要類別的勾選框預設為關閉，不使用預先勾選。
- 關閉通知視窗（按 X 或點擊外部）不應被當作同意。
- 提供可再次開啟設定的入口，例如頁尾固定連結或角落小按鈕，讓使用者調整選擇。
- 通知文字以簡短內容說明蒐集項目與用途，再連到完整的 Cookie 政策頁。

技術端要把使用者的選擇傳給標籤管理工具。以 Google 生態系為例，Consent Mode 的同意類型包括 `ad_storage`、`ad_user_data`、`ad_personalization`、`analytics_storage`、`functionality_storage`、`personalization_storage`、`security_storage`；各類型控制的儲存或用途不同。應先以 `default` 設定網站實際使用類型的初始狀態，再在使用者選擇後以 `update` 更新。進階模式會先載入 Google 代碼；當儲存權限為 `denied` 時，Google 代碼可傳送不含 Cookie 的評估資料。基本模式則會等到使用者與橫幅互動後才載入 Google 代碼。[Google 的 Consent Mode 概覽](https://developers.google.com/tag-platform/security/concepts/consent-mode?hl=zh-tw)與[網站設定指南](https://developers.google.com/tag-platform/security/guides/consent?hl=zh-tw)說明了兩種模式與設定順序。

設定順序建議如下：

1. 在任何 Google 設定、事件或其他需控制的標籤之前，設定對應同意類型的預設狀態；對需要先取得同意的廣告與分析類別，通常先設為 `denied`。
2. 在 GTM 容器中檢查每個標籤的內建與額外同意設定，並確認自訂或第三方標籤也有相符的觸發條件。
3. 使用者在介面上做出選擇後，依採用的實作方式呼叫 `update` 或 GTM 的 `updateConsentState` 更新狀態，並以同意管理平台或網站機制保存選擇。
4. 保存可對應的選項內容、時間戳記與政策版本；Cookie 用途或揭露內容有重大變更時，依法務判斷決定是否重新取得同意。
5. 將所有第三方元件、前端標籤與伺服器端追蹤納入同一份對照表，避免只有 Google 標籤收到同意狀態。

Google 已於 2026 年 6 月 15 日調整已連結 GA4 與 Google Ads 的資料控制：Google Ads Cookie 與 ID 的使用改由 Google Ads 的 Consent Mode 設定控制；GA4 管理介面的 Google Signals 設定及 API 則限於控制 GA4 資料與已登入使用者資訊的關聯，以供行為報表使用。若網站過去把 Google Signals 當成控制 Google Ads Cookie／ID 的主要開關，應依[Google Analytics 資料控制更新說明](https://support.google.com/analytics/answer/17016975?hl=en)重新檢查 Consent Mode 與 Google Ads 連結設定。

網站適用哪些法規、通知文字要寫到什麼程度，以及紀錄保存期間，會因使用者所在地區、業務型態與資料用途而不同。技術設定應依主管機關公告與法務提供的適用結論實作。

## 上線後用瀏覽器實測是否真的有控制

設定完成後仍要以瀏覽器實際跑一遍，才能確認介面選擇是否真的改變標籤與儲存行為。建議依下列順序驗證。

**第一步，用無痕視窗建立乾淨環境。** 開啟無痕或私密視窗（Chrome 為 Ctrl+Shift+N），避免舊的同意 Cookie 影響判斷。每測完一種選項就關掉整個無痕視窗重開，或清除該網站的站台資料後再測，不要只重新整理。

**第二步，在做出任何選擇前檢查初始狀態。** 進站後不要點擊通知視窗，直接打開開發者工具（F12）：

- 到 Application → Cookies、Local Storage、Session Storage，查看是否只有必要項目與同意管理所需的儲存資料。
- 到 Network 面板，依網站實際工具篩選 `collect`、`google-analytics`、`facebook` 或其他第三方網域，確認請求內容與預期模式一致。
- 採用 Consent Mode 進階模式時，Google 請求可能仍會出現；應確認其同意狀態為拒絕，且沒有讀寫受拒絕控制的 Cookie。`gcs`、`gcd` 等 HTTP 參數會隨 Google 服務演進，較適合搭配 [Tag Assistant 的 Consent 驗證流程](https://support.google.com/tagmanager/answer/14218557?hl=en)判讀，不要只依單一參數值下結論。

**第三步，分別測試三種選項。** 拒絕全部、接受全部、只勾選部分類別，各測一輪，記錄每一輪在儲存區與 Network 面板中出現的項目：

| 測試情境 | 預期結果 |
| --- | --- |
| 未互動 | 未出現分析與廣告類的非必要 Cookie；必要 Cookie 或同意管理所需資料依實作而定 |
| 拒絕全部 | 不寫入或讀取被拒絕類別的非必要 Cookie；同意管理可保存拒絕選擇 |
| 接受全部 | 已安裝且對應同意類別的工具可依其設定寫入 Cookie，例如 GA4 可能建立 `_ga` |
| 僅同意分析 | 分析工具可依設定運作；廣告工具的 Cookie 與請求應維持受拒絕狀態 |

**第四步，用標籤偵錯工具交叉確認。** 開啟 GTM 的預覽模式或 Tag Assistant，先檢查最早的 Consent 事件是否設定預設值，再檢查互動後的更新事件。接著從 Tags 或 Consent 分頁確認各標籤是否依同意狀態觸發或調整行為。[Google 的驗證指引](https://support.google.com/tagmanager/answer/14218557?hl=en)建議以 Tag Assistant 檢查預設同意狀態、互動後更新，以及已觸發或受阻擋的標籤。

**第五步，測試同意撤回與跨頁一致性。** 從頁尾入口重新開啟設定，把已同意的類別改成拒絕，確認後續頁面是否沿用新選擇；同時依網站政策與實作確認既有 Cookie 的清除、過期或停止讀取行為。若使用 Google Ads，`ads_data_redaction` 等設定會影響 Google 廣告資料的處理，但不會自動處理所有第三方 Cookie，因此仍須逐一測試。

實務上常見的設定落差包括：通知視窗程式碼載入晚於追蹤碼，導致預設狀態來不及套用；主題或外掛內建的追蹤功能沒有納入同意管理；嵌入式影片與地圖的 iframe 在同意前就渲染；撤回同意後第三方元件仍可讀取舊識別資料；或伺服器端追蹤沒有同步接收同意狀態。遇到資料異常時，可依「標籤載入順序 → 同意狀態傳遞 → 個別標籤設定 → 第三方元件 → 伺服器端追蹤」的順序排查。

## 常見問題

### Cookie 通知可以只有接受按鈕嗎

需先確認網站實際使用的技術與適用法規。若網站只使用維持登入、購物車與表單安全等必要功能，可能以適當告知為主；一旦有分析、廣告再行銷或個人化等非必要用途，是否需要同意、拒絕入口與呈現方式，應依適用法律和訪客所在地判斷。面向歐盟使用者時，EDPB 的 Cookie Banner Taskforce 報告指出，橫幅有接受按鈕卻未提供拒絕選項，通常不符合有效同意的要求。台灣網站若涉及個人資料蒐集與利用，也應依個資法的目的、告知及合法依據要求，請法務或個資專業人員確認實際介面。

### GA4 和廣告標籤要在什麼時候載入

載入時機取決於選擇的同意管理模式與工具用途。基本 Consent Mode 會在使用者與同意橫幅互動前封鎖 Google 代碼，未同意時不會向 Google 傳送資料；進階 Consent Mode 則讓 Google 代碼先載入，並在儲存權限為 `denied` 時傳送不含 Cookie 的評估資料。兩種模式都要求先設定正確的預設同意狀態，再依使用者選擇更新；自訂、第三方與非 Google 標籤仍須各自檢查是否受到相同控制。已連結 GA4 與 Google Ads 的網站，也要依 2026 年 6 月 15 日後的資料控制規則，檢查 Consent Mode 對 Google Ads Cookie／ID 的設定。

### 更新 Cookie 設定後如何確認生效

照這個順序驗證即可：

1. 清除該網站的所有 Cookie 與站台資料，或直接開新的無痕視窗。
2. 進站後先不點擊通知視窗，在 Application 面板確認沒有分析與廣告類非必要儲存資料。
3. 切到 Network 面板，篩選網站實際使用的分析、廣告與第三方服務網域，確認請求和同意狀態一致。
4. 分別以拒絕全部、接受全部、部分同意三種選擇各測一輪；每輪重建乾淨環境，再比對儲存資料與請求。
5. 開啟 GTM 預覽模式或 Tag Assistant，確認預設同意狀態、互動後更新，以及標籤觸發結果一致。
6. 從頁尾入口撤回同意，確認跨頁選擇一致，並依政策測試既有資料的清除、過期或停止讀取行為。
7. 從 GA4 即時報表與後續趨勢觀察變更影響；報表落差也要與 Tag Assistant、瀏覽器實測結果一起判讀，避免只靠單一報表判定設定失敗。

建議把上述驗證流程做成固定檢查清單。每次網站改版、換佈景主題、新增第三方工具或調整廣告標籤時重跑一次；把追蹤工具清單、同意類別對照表與驗證紀錄放在一起維護，資料異常時才能快速判斷是同意設定落差或流量本身變化。

本文提供 Cookie 與同意管理的技術檢查方向，不構成個案法律意見；法規適用、告知內容與保存期間應依實際服務及專業意見確認。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google 同意聲明模式概覽](https://developers.google.com/tag-platform/security/concepts/consent-mode?hl=zh-tw)：驗證同意類型、基本／進階模式、拒絕儲存權限時的代碼行為與 HTTP 參數。
- [Google：在網站上設定同意聲明模式](https://developers.google.com/tag-platform/security/guides/consent?hl=zh-tw)：驗證預設狀態與更新狀態的設定順序。
- [Google：驗證 Consent Mode 實作](https://support.google.com/tagmanager/answer/14218557?hl=en)：驗證 Tag Assistant 的預設、更新與標籤檢查流程。
- [Google Analytics 資料控制更新](https://support.google.com/analytics/answer/17016975?hl=en)：驗證 2026 年 6 月 15 日後 GA4、Google Ads 與 Google Signals 的控制項調整。
- [EDPB Cookie Banner Taskforce Report](https://www.edpb.europa.eu/system/files/2023-01/edpb_20230118_report_cookie_banner_taskforce_en.pdf)：驗證歐盟 Cookie 橫幅的拒絕選項與積極同意原則。
- [全國法規資料庫：個人資料保護法](https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=I0050021)：驗證台灣個資法的當事人權利、目的限制、同意與告知規定。
