# GA4 事件是什麼？4 種事件類型、後台建立步驟與設為重要事件

[己見室原文](https://jikensitu.com/seo-knowledge/creat_ga4_event/) · 2026-12-11 UTC · [主題參考](../../references/tracking.md)

想知道有多少人看了某個頁面、送出了表單，打開 GA4 後卻只看到 page_view、scroll、user_engagement 這些英文事件名稱，很容易不知道該從哪裡著手。先弄清楚 GA4 事件由哪些部分組成、四種事件類型各自怎麼來，再實際在後台不改程式碼建立自訂事件並標為重要事件，最後到報表確認數據有沒有正確進來，就能判斷哪些互動 GA4 已經自動記錄，哪些需要另外設定。

## GA4 事件是什麼？

事件是 GA4 記錄使用者互動的基本單位。開啟頁面、捲動、點擊外部連結、下載檔案、送出表單，都可以依網站的追蹤設定，以「事件名稱 + 參數」的形式記錄。事件名稱說明發生了什麼事，參數則記錄這件事的細節。

以點擊外部連結為例，開啟加強型評估後，GA4 會記下一個名為 `click` 的事件，並附上 `link_url` (點擊的目標網址)、`link_domain` (目標網域)、`outbound` (是否為外連) 等參數。事件名稱讓你知道「有人點了外連」，參數讓你知道「點去哪裡」。兩者分工清楚之後，設定事件條件時才知道要比對的是名稱還是參數。

實務上常見的狀況是：自己加上的參數在 DebugView 看得到，到了標準報表卻找不到。如果既有維度沒有提供這項資料，請資源層級「編輯者」以上的人到「管理 > 資料顯示 > 自訂定義」，建立以「事件」為範圍的自訂維度。傳送自訂參數並建立維度後，約 24 到 48 小時可將它加到報表或探索中。範圍與事件參數儲存後就無法修改，建立前最好確認參數名稱拼字正確。([Google Analytics 說明：建立以事件為範圍的自訂維度](https://support.google.com/analytics/answer/14239696?hl=zh-Hant))

### GA4 的 4 種事件類型

GA4 依照收集方式把事件分成四類。越前面的類型越不需要設定，能用現成事件解決的需求，就不必另外建立自訂事件。([Google Analytics 說明：關於事件](https://support.google.com/analytics/answer/9322688?hl=zh-Hant))

| 事件類型 | 事件名稱例子 | 怎麼啟用 | 適合用來追蹤 |
| --- | --- | --- | --- |
| 自動收集事件 | `page_view`、`session_start`、`first_visit` | 安裝 GA4 代碼後自動收集 | 基本流量、工作階段、新使用者 |
| 加強型評估事件 | `scroll`、`click`(外連)、`file_download`、`form_submit`、`video_start` | 在「管理 > 資料收集和修改 > 資料串流」開啟「加強型評估」 | 捲動深度、外連點擊、檔案下載、表單互動、啟用 JS API 的 YouTube 內嵌影片播放 |
| 建議事件 | `generate_lead`、`sign_up`、`purchase` | 由網站自行送出，名稱與參數依 Google 預先定義的規格 | 名單蒐集、註冊、電商購買等常見商業行為 |
| 自訂事件 | 例如 `utm_article_view`、`cta_click` | 自行命名，用 GA4 後台、GTM 或程式碼建立 | 前三類都沒有涵蓋的特定互動 |

加強型評估的 `scroll` 只在使用者第一次捲動到頁面 90% 深度時觸發；`click` 只記錄帶離目前網域的連結，已設定跨網域評估的網域不算在內。如果你想追蹤 50% 捲動深度，或站內某個按鈕的點擊，就需要用自訂事件補上。([Google Analytics 說明：加強型評估事件](https://support.google.com/analytics/answer/9216061?hl=zh-Hant))

自訂事件的觸發次數可以在事件報表查看。若要分析自訂參數的值，可建立對應的自訂維度，再加到報表或探索中。建議事件的名稱與參數有標準規格，能填入 GA4 提供的相關維度與指標。需求剛好符合建議事件時，優先沿用它的名稱，例如用 `generate_lead` 記錄成功取得潛在客戶資料。([Google Analytics 說明：自訂事件](https://support.google.com/analytics/answer/12229021?hl=zh-Hant) · [Google for Developers：建議事件](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?hl=zh-tw))

## 在 GA4 後台建立自訂事件的 3 個步驟

GA4 後台的建立事件功能不需要修改網站程式碼，做法是以既有事件為基礎、加上條件，產生一個新事件。例如從所有 `page_view` 中，把瀏覽特定頁面的那幾次挑出來，另外命名成一個事件。設定入口在「管理 > 資料顯示 > 事件」。若找不到「建立」按鈕，請確認目前資源的有效權限，或請有資源層級「編輯者」權限的人協助建立。([Google Analytics 說明：建立或修改重要事件](https://support.google.com/analytics/answer/12844695?hl=zh-Hant) · [存取權角色](https://support.google.com/analytics/answer/9305587?hl=zh-Hant) · [重新命名及產生新事件](https://support.google.com/analytics/answer/10085872?hl=zh-Hant))

### 步驟 1：新增事件並設定相符條件

到「管理 > 資料顯示 > 事件」，在「自訂設定」區塊點選「自訂事件」並選擇資料串流，再點「建立」，就會進入自訂事件的設定畫面。填好新事件的「事件名稱」和「相符條件」後，按「儲存」。如果只是要用 `page_view` 加一個網址建立事件，也可以在同一頁點「+ 建立事件」，於「選擇建立事件的方式」選「不使用程式碼建立」，從下拉選單選 `page_view` 並填入網址，再按「建立」。下圖是舊版相符條件介面，欄位名稱和位置可能與現行版不同。

相符條件可以想成 GTM 的觸發條件：GA4 收到符合條件的事件時，就會額外記錄一次你的新事件。條件由「參數、運算子、值」組成，例如「`event_name` 等於 `page_view`」，多個條件需要同時成立才會觸發。

事件名稱建議使用英文小寫與底線，例如 `utm_article_view`。GA4 的事件名稱會區分大小寫，`Article_View` 與 `article_view` 會被當成兩個不同事件，統一小寫能避免報表中出現重複的事件。自訂事件應避開 `page_view`、`scroll` 等保留名稱。若要追蹤符合 Google 定義的名單取得行為，可沿用建議事件 `generate_lead`。([Google Analytics 說明：事件命名規則](https://support.google.com/analytics/answer/13316687?hl=zh-Hant))

### 步驟 2：用 DebugView 找到要用的參數

相符條件要填哪個參數，可以到「管理 > 資料顯示 > DebugView」查看網站實際送出的事件。DebugView 只會顯示開啟除錯模式的瀏覽器資料，開啟方式有兩種：

- 用 [Tag Assistant](https://tagassistant.google.com/) 輸入網址並連線到網站，GA4 會把這次瀏覽視為除錯流量。
- 若要對使用該 Google 代碼的所有裝置啟用除錯，可在 gtag.js 的 `config` 指令或 GTM 的 Google 代碼中加入 `debug_mode`，設為 `true`。測試完成後請移除整個參數，設為 `false` 仍會保留除錯模式。如果資源已啟用開發人員流量排除篩選器，請用 Tag Assistant 測試單一裝置，以免正式訪客資料被永久排除。([Google Analytics 說明：篩除開發人員流量](https://support.google.com/analytics/answer/13296662?hl=zh-Hant))

([Google Analytics 說明：DebugView](https://support.google.com/analytics/answer/7201382?hl=zh-Hant))

DebugView 中間的時間軸會依序列出 GA4 收到的事件。點選任一事件，右側會展開它帶有的參數與值，例如 `page_view` 會帶 `page_location` (頁面網址)、`page_title` (頁面標題)。如果你熟悉 [GTM 的變數](https://jikensitu.com/seo-knowledge/google-tag-manager-base_knowledge/)，可以把參數值想成觸發條件用來比對的變數值。從這裡挑出要比對的參數與值，就是步驟 1 的相符條件。

以己見室文章頁為例，若要追蹤〈UTM 使用教學〉這一頁被瀏覽的次數，可以這樣設定：

- 事件名稱：`utm_article_view`
- 條件一：參數 `event_name`，運算子「等於」，值 `page_view`
- 條件二：參數 `page_location`，運算子「等於」，值 `https://jikensitu.com/seo-knowledge/how_to_use_utm/`

條件一用來限定只計算頁面瀏覽。同一頁面上的 `scroll`、`user_engagement` 等事件也可能帶著相同的 `page_location`，只設網址時，計數可能包含這些其他事件。GA4 預設的 `page_location` 包含 `?utm_source=` 這類查詢字串，省略 `#` 及其後面的片段。若廣告或電子報帶參數進站，而你希望同一頁的各種來源都納入事件，可將運算子改成「包含」，比對「網域 + 完整路徑」，並用 DebugView 測試有無查詢參數的版本。([Google for Developers：評估網頁瀏覽](https://developers.google.com/analytics/devguides/collection/ga4/views?hl=zh-tw))

同樣的做法也能用在表單或購物流程：如果網站只會在送出成功後顯示專用感謝頁，可把網址條件換成該頁來計算到達次數。若需要計算實際訂單，宜以網站送出的 `purchase` 事件及交易 ID 為準，避免把重新整理的感謝頁算成另一筆訂單。([Google Analytics 說明：用交易 ID 減少重複計算](https://support.google.com/analytics/answer/12313109?hl=zh-Hant))

### 步驟 3：把事件標為重要事件

GA4 在 2024 年 3 月把原本的「轉換」改名為「重要事件」(Key events)，原本的資料仍可當作重要事件資料查看。連結 Google Ads 後，可以依 GA4 重要事件建立廣告轉換，用於評估廣告成效與最佳化出價。([Google 官方部落格：Evolving Google Analytics for more insightful measurement](https://blog.google/products/marketingplatform/analytics/evolving-google-analytics-for-more-insightful-measurement/) · [Google Analytics 說明：轉換與重要事件](https://support.google.com/analytics/answer/13965727?hl=zh-Hant))

標示方式依事件是否已經收到資料而不同：

- 事件已出現在「管理 > 資料顯示 > 事件」的「近期事件」分頁：點事件名稱旁的星號，就會標為重要事件。
- 剛建立、還沒出現在近期事件的事件：在同一個「事件」頁面點「+ 建立事件」，輸入與步驟 1 完全相同的事件名稱 (大小寫也要一致)，開啟「標示為重要事件」旁的切換按鈕，再按「建立」。用「+ 建立事件」新建事件時，也可以在建立當下直接開啟這個切換按鈕。

若要用星號標示已收到的事件，請使用資源層級的「編輯者」以上帳號。新事件可由「行銷人員」以上帳號在建立時預先標示。標準資源最多可自行標示 30 個重要事件。下方截圖是舊版「轉換」介面，現行介面使用上述的星號與「標示為重要事件」切換按鈕。([Google Analytics 說明：將事件標示為重要事件](https://support.google.com/analytics/answer/13128484?hl=zh-Hant))

設定完成後，可以回到 DebugView 實際瀏覽一次目標頁面，確認事件有沒有出現，並帶有重要事件的標示。

## 在哪裡查看事件數據？

事件數據分成三個地方看，用途各不相同：

- 即時報表：用來確認事件有沒有觸發。到「報表 > 即時」，找「按事件名稱列出的事件計數」資訊卡，可以看到過去 30 分鐘內收到的事件。實際操作一次觸發條件，幾分鐘內就能看到新事件的名稱。
- 事件報表：用來看長期數據。到「報表 > 參與 > 事件」，可以看到各事件的「事件計數」(觸發次數)、「使用者總數」(觸發過該事件的不重複使用者)與「每位活躍使用者的事件計數」。
- 事件詳細資料：在事件報表中點選事件名稱，可查看事件計數等趨勢。若要依自訂參數拆解數據，請把對應的自訂維度加入詳細報表或探索。

剛建立的事件，在即時報表看得到，事件報表卻還沒有資料，通常是處理時間的關係。Google 的事件報表說明指出，事件數據在觸發後最多約需 24 小時才會顯示。這段期間可以先用即時報表或 DebugView 驗證設定。([Google Analytics 說明：事件報表](https://support.google.com/analytics/answer/12926615?hl=zh-Hant))

如果你的網站遇到事件報表找不到「事件」選單的狀況，可能是報表集合被調整過。具備編輯者以上權限的帳號，可以在報表庫中把它重新加回左側導覽。

## 該在 GA4 後台還是 GTM 設定事件？

兩者的差別在於能不能抓到新的互動。GA4 後台的建立事件只能從既有事件改條件，可用的參數僅限 GA4 已經收到的資料。像「點擊頁面上某個特定按鈕」這類互動，原本就沒有事件可以拿來改，後台無法直接產生，這時就要用 GTM，透過點擊元素、CSS 選擇器等更多樣的變數建立觸發條件。

| 情境 | 建議設定位置 | 原因 |
| --- | --- | --- |
| 特定頁面瀏覽、感謝頁到達 | GA4 後台 | 以 `page_view` 加網址條件即可完成，步驟少，新手容易上手 |
| 把既有事件改名或拆出子事件 | GA4 後台 | 只需調整相符條件 |
| 特定按鈕點擊、站內連結點擊 | GTM | 需要新的觸發條件與點擊變數 |
| 自訂捲動深度、元素曝光 | GTM | 加強型評估只記錄 90% 捲動，其他深度需另設觸發 |

己見室實際操作時的建議是：選定一個主要的事件管理位置。同一類事件分散在 GA4 後台和 GTM 兩邊設定，日後數字對不上時，常會不知道該去哪一邊修正，甚至出現同一互動被重複計算的情況。若團隊已經用 GTM 管理大部分代碼，事件也集中在 GTM 建立會比較好維護；只有少量頁面瀏覽類型的追蹤需求時，用 GA4 後台就足夠。

需要用 GTM 建立點擊追蹤，可以接著看[【GTM 事件建立教學】4 步驟完成 GTM 事件及 GA4 轉換追蹤](https://jikensitu.com/seo-knowledge/gtm-event-create/)，從代碼、觸發條件到 GA4 事件一次設定完成。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Analytics 說明：關於事件](https://support.google.com/analytics/answer/9322688?hl=zh-Hant)、[加強型評估事件](https://support.google.com/analytics/answer/9216061?hl=zh-Hant)、[自訂維度與指標](https://support.google.com/analytics/answer/14239696?hl=zh-Hant)
- [Google Analytics 說明：建立及修改事件](https://support.google.com/analytics/answer/12844695?hl=zh-Hant)、[存取權角色](https://support.google.com/analytics/answer/9305587?hl=zh-Hant)、[DebugView](https://support.google.com/analytics/answer/7201382?hl=zh-Hant)
- [Google Analytics 說明：將事件標示為重要事件](https://support.google.com/analytics/answer/13128484?hl=zh-Hant)、[事件和重要事件](https://support.google.com/analytics/answer/13965727?hl=zh-Hant)、[Google 官方部落格：Evolving Google Analytics for more insightful measurement](https://blog.google/products/marketingplatform/analytics/evolving-google-analytics-for-more-insightful-measurement/)
- [Google Analytics 說明：事件報表](https://support.google.com/analytics/answer/12926615?hl=zh-Hant)
- [Google Analytics 說明：自訂事件](https://support.google.com/analytics/answer/12229021?hl=zh-Hant) · [事件命名規則](https://support.google.com/analytics/answer/13316687?hl=zh-Hant) · [重新命名及產生新事件](https://support.google.com/analytics/answer/10085872?hl=zh-Hant) · [篩除開發人員流量](https://support.google.com/analytics/answer/13296662?hl=zh-Hant)
- [Google for Developers：建議事件](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?hl=zh-tw) · [評估網頁瀏覽](https://developers.google.com/analytics/devguides/collection/ga4/views?hl=zh-tw)
- [Google Analytics 說明：用交易 ID 減少重複計算](https://support.google.com/analytics/answer/12313109?hl=zh-Hant)
