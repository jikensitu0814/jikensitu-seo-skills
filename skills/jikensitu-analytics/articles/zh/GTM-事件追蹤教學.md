# GTM 事件追蹤教學，設定 GA4 事件代碼與觸發條件

[己見室原文](https://jikensitu.com/seo-knowledge/gtm-event-create/) · 2026-12-13 UTC · [主題參考](../../references/tracking.md)

你在網站上放了「聯絡我們」按鈕，想知道每個月有多少人點擊，打開 GA4 卻找不到這個事件。這是因為 GA4 不會自動記錄每一個按鈕，你要先在 Google Tag Manager (GTM) 設定好事件。讀完這篇，你可以在 GTM 建立 GA4 事件代碼和觸發條件，並用預覽模式確認資料有送到 GA4。同樣的做法也能用在連結點擊、表單送出和 dataLayer 自訂事件，讓按鈕點擊這類互動變成可以在 GA4 報表中分析的數據。

## GTM 事件追蹤的 4 個步驟

開始之前，網站要先裝好 GTM，容器中也要設定好 GA4 的 Google 代碼，事件代碼才有地方送資料。還沒完成的話，可以先看 [Google Tag Manager 圖文安裝教學](https://jikensitu.com/seo-knowledge/install-gtm/)。如果還不熟代碼、變數和觸發條件的關係，可以先看 [GTM 是什麼？代碼、變數、觸發條件三大要件](https://jikensitu.com/seo-knowledge/google-tag-manager-base_knowledge/)。

設定時有一個原則要先記住：同一個事件只在一個地方設定。GA4 後台可以從收到的事件衍生新事件。若網站還沒收集你要的按鈕點擊，可用 GTM 加入點擊偵測，再將事件送到 GA4。如果網站同時用 gtag 程式碼、外掛或 GA4 後台送出同名事件，GTM 又再送一次，報表數字就會重複計算。

下面以「點擊作者名稱連結」為例，追蹤有多少人點了文章下方的「己見室」作者連結。整個流程分成 4 個步驟：建立代碼、設定觸發條件、驗證事件、在 GA4 標為重要事件。

### 步驟 1：建立 GA4 事件代碼

代碼 (Tag) 負責把資料送到 GA4。在 GTM 左側選單點「代碼」>「新增」，再按下面的順序填寫：

1. 代碼名稱：取一個好辨認的名稱，例如「GA4 事件 – 點擊作者名稱」。代碼變多以後，可以直接從名稱看出事件類型和用途。
2. 代碼類型：點「代碼設定」，選「Google Analytics：GA4 事件」。
3. 評估 ID：填入 GA4 網站資料串流的評估 ID (格式為 G-XXXXXXX)。若已在 GTM 把同一個評估 ID 存成變數，也可直接選用該變數。這個欄位決定資料送到哪一個 GA4 網站資料串流。如果不確定當初怎麼設定，可以回頭參考 [Google Tag Manager 安裝步驟教學](https://jikensitu.com/seo-knowledge/install-gtm/)的代碼設定段落。
4. 事件名稱：填入之後在 GA4 報表中看到的名稱，建議用英文小寫加底線，例如 `writer_name`。GA4 的事件名稱有大小寫之分，`Writer_Name` 和 `writer_name` 會被當成兩個不同的事件，所以團隊要統一命名規則。

如果你要追蹤的動作在 GA4 有對應的建議事件，例如 `generate_lead`、`add_to_cart`，優先用建議事件的名稱。GA4 的「事件」報表可查看已收集的自訂事件及次數；若要依自訂參數拆解，可先註冊自訂維度，再用探索或自訂報表分析。([GA4 自訂事件](https://support.google.com/analytics/answer/12229021?hl=zh-Hant))([About the Google Analytics 4 Event tag](https://support.google.com/tagmanager/answer/13034206)、[About events](https://support.google.com/analytics/answer/9322688))

### 步驟 2：設定觸發條件與變數

建立代碼以後，接著設定觸發條件 (Trigger)，告訴 GTM 在什麼情況下送出這個事件。觸發條件通常要搭配變數 (Variable) 一起設定，用點擊的文字、網址這類資料鎖定你要追蹤的那一個按鈕。

#### 建立點擊觸發條件

在代碼設定畫面下方的「觸發條件」區塊點「新增」，再按右上角的「+」建立新的觸發條件。

觸發條件類型選「Click – All Elements」(點擊 – 所有元素)，再把觸發範圍改成「部分點擊」，設定判斷條件。「所有元素」會記錄頁面上任何元素的點擊，包括按鈕、圖片和區塊。「Just Links」(僅連結)只追蹤有 `<a>` 標籤的超連結，適合目標本身就是連結的情境。以下圖為例，觸發條件設定成使用者點擊特定連結文字時送出事件。([Click trigger](https://support.google.com/tagmanager/answer/7679320))

#### 用預覽模式找出要用的變數

到這一步，GTM 還不知道要用什麼資料判斷點擊的是不是作者連結，所以要指定變數。變數就像問卷上的姓名欄，觸發條件只在欄位內容符合時才觸發，例如姓名欄寫的是「小華」。概念可以複習 [Google Tag Manager 基礎教學 – 變數及實際應用](https://jikensitu.com/seo-knowledge/google-tag-manager-base_knowledge/)。

點擊類變數預設沒有開啟，要先啟用。進入 GTM 的「變數」>「內建變數」>「設定」，勾選 Click Text、Click URL、Click Element、Click Classes 和 Click ID。啟用以後，使用者點擊元素時，GTM 會自動帶入這些變數的值。([Enable built-in variables](https://support.google.com/tagmanager/answer/7182738))

接著點 GTM 右上角的「預覽」，輸入要測試的網址，就會進入代碼測試模式。這個模式會顯示代碼有沒有觸發，也會列出每個動作帶有哪些變數和數值。

畫面會開出兩個視窗：一個是剛才輸入的測試頁面，在啟用偵錯信號時，Tag Assistant 會在網址中加入偵錯參數，右下角會出現 Tag Assistant；另一個是 GTM 偵錯後台。在測試頁面點一下要追蹤的按鈕，偵錯後台左側就會多出一筆動作紀錄，例如捲動 (scroll) 或點擊 (click)。選紅框中的「Click」，再點右側的「Variables」，就能看到這次點擊帶了哪些變數和數值。

變數依追蹤目標挑選，挑能和其他元素區分開來的那一個。以己見室文章的作者名稱連結為例，同一頁可能有很多連結，只用文字可能撞到同名連結，所以這裡用「Click Text」和「Click URL」兩個變數一起鎖定，並記下它們的數值。

回到觸發條件畫面，在條件欄位選對應的變數，右邊的值填入預覽模式看到的數值。要加第二個條件時，點旁邊的「+」。最後幫觸發條件命名並儲存，就完成了這組設定：使用者點擊的文字是「己見室」，而且連結網址是 `https://jikensitu.com/author/jikensitu/` 時，事件才會觸發。

### 步驟 3：驗證事件

設定完成後先不要發布，在預覽模式中確認事件會觸發、參數正確，也確認 GA4 有收到資料。可以按下面的順序用三個工具檢查：

1. GTM 預覽模式：在測試頁面點擊目標按鈕，回到偵錯後台選那筆「Click」，看剛建立的代碼是否出現在「Tags Fired」中。如果代碼出現在「Tags Not Fired」，點進去看哪一個觸發條件沒有符合。([Preview and debug containers](https://support.google.com/tagmanager/answer/6107056))

2. GA4 DebugView：用 GTM 預覽模式開啟的瀏覽器分頁會自動進入偵錯模式。在 GA4 進入「管理」>「資料顯示」>「DebugView」，就能看到事件名稱，點開事件可以確認參數名稱和數值是否正確。同時有多台裝置在偵錯時，用左上角的裝置選單切換到你正在測試的裝置。如果網站有 Cookie 同意機制，訪客拒絕分析 Cookie 時，DebugView 也看不到事件。測試時記得在橫幅上按同意。([Monitor events in DebugView](https://support.google.com/analytics/answer/7201382))

3. GA4 即時報表：確認無誤並發布容器以後，到「報表」>「即時」查看事件數量的卡片。正式訪客的點擊會在這裡出現，可以確認發布後的版本也正常運作。

範例中的事件名稱是 `writer_name`，GA4 收到的事件也會叫 `writer_name`。下方截圖的事件名稱拼成 `writter_name`，那是早期測試時的設定，實際建立時請用 `writer_name`。

檢查時可以逐項確認：代碼是否在預期的點擊觸發，而且只觸發一次；參數值是否是預期的文字或網址；DebugView 中是否出現同名事件。有一項不符合時，回到步驟 1、2 檢查事件名稱、評估 ID 和觸發條件。另外 [DataLayer Checker](https://chromewebstore.google.com/detail/datalayer-checker/ffljdddodmkedhkcjhpmdajhjdbkogke) 這個瀏覽器擴充工具可以直接查看網頁的 dataLayer 內容，在後面設定 dataLayer 自訂事件時很好用。

### 步驟 4：在 GA4 標為重要事件

GA4 已經把原本的「轉換」改名為「重要事件」(Key events)。把事件標為重要事件以後，這個事件就能在報表中當作成效指標，例如計算詢問表單或聯絡點擊的數量。依事件是否已經出現在 GA4，有兩種做法：

- 事件已經出現在 GA4：進入「管理」>「資料顯示」>「事件」，在「近期事件」分頁或右側搜尋找到 `writer_name`，點旁邊的星號圖示，就會標為重要事件。這個做法需要 GA4 資源的「編輯者」以上權限。
- 事件還沒出現在列表：在同一個「事件」頁面點「+ 建立事件」，輸入跟 GTM 完全相同的事件名稱，打開「標示為重要事件」的切換鈕，選好預設價值與計算方式後建立。這個做法需要「行銷人員」以上權限。

標為重要事件只會影響之後收到的資料，不會回頭改變歷史數據。即時報表很快就會顯示，標準報表最多可能要 24 小時。下方截圖是舊版介面，選單名稱是「轉換」，目前的 GA4 介面請依上面的路徑操作。([Mark events as key events](https://support.google.com/analytics/answer/13128484))

## 3 種常見追蹤情境

學會上面 4 個步驟以後，追蹤其他互動時，大多只要換觸發條件和判斷用的變數。設定前可以先看 GA4 的「加強型評估」(Enhanced measurement)，路徑是「管理」>「資料串流」，點進網站串流查看。加強型評估預設會自動收集外連點擊 (`click`) 和表單互動 (`form_start`、`form_submit`)。如果自動收集的資料已經夠用，就不用在 GTM 重複設定。要用 GTM 做更精細的追蹤時，請取不同的事件名稱，避免和自動事件混在一起。([Enhanced event measurement](https://support.google.com/analytics/answer/9216061))

### 連結點擊

追蹤 LINE 官方帳號、電話撥打、外部合作網站這類連結時，觸發條件類型選「Click – Just Links」(點擊 – 僅連結)，再用 Click URL 設定條件，例如 Click URL 包含 `line.me` 或開頭是 `tel:`。「Just Links」(僅連結)會抓到使用者點擊位置最近的 `<a>` 連結，就算使用者點到的是連結裡的圖示或文字，GTM 一樣會判斷為點擊該連結。用網址判斷也比較穩定，按鈕文字改版時不必跟著改條件。

### 表單送出

表單追蹤要判斷的是表單有沒有成功送出，而不是使用者有沒有按下送出鈕，否則漏填欄位、驗證失敗的點擊也會被計算進去。可以依網站的表單運作方式選擇判斷依據：

| 表單送出後的畫面 | 觸發條件做法 | 說明 |
| --- | --- | --- |
| 跳轉到感謝頁 | 「網頁瀏覽」觸發條件，Page Path 等於感謝頁路徑，例如 `/thank-you/` | 適合只在成功送出後才可到達的感謝頁，測試時也要確認直接開啟或重新整理不會把同一筆提交算兩次 |
| 原頁顯示成功訊息 | 「元素可見度」觸發條件，以成功訊息的 CSS 選擇器或 ID 判斷 | 適合沒有感謝頁的表單，要確認成功訊息只在送出成功時出現 |
| AJAX 表單 (不換頁、不重新整理) | 請工程師或表單外掛在送出成功後推送 dataLayer 事件，再用自訂事件觸發 | GTM 內建的「表單提交」觸發條件常偵測不到 AJAX 表單，建議改用成功事件 |

表單事件建議用 GA4 建議事件 `generate_lead` 命名，再到 GA4 標為重要事件。

### 自訂事件

加入購物車、影片播放到特定段落、會員登入這類動作，GTM 光靠點擊或網址很難判斷，需要由網站程式在動作完成時主動通知 GTM。這種情況要用 dataLayer 推送自訂事件，設定方式在下一節說明。

## 進階：自訂參數與 dataLayer

有時候光知道事件發生了還不夠，你可能還想知道使用者點了哪個連結、加入了哪個商品分類。這時就要把更多資訊傳到 GA4，常見做法有兩種：一種是在 GA4 事件代碼中加入自訂參數，另一種是透過 dataLayer 從網站程式推送事件和資料。

### 加入自訂參數

在 GA4 事件代碼的「事件參數」區塊點「新增參數」，左邊填參數名稱，例如 `link_text`，右邊填數值，可以點積木圖示選變數，例如 `{{Click Text}}`。這樣每次觸發事件時，GA4 都會一起收到使用者點擊的連結文字。

參數送到 GA4 以後，要先註冊為自訂維度才會出現在報表中。進入「管理」>「資料顯示」>「自訂定義」>「建立自訂維度」，範圍選「事件」，事件參數填入跟 GTM 完全相同的參數名稱。自訂維度只會套用到建立之後收到的資料，所以最好在事件上線前一起建好。標準資源最多可以建立 50 個事件範圍的自訂維度。([Custom dimensions and metrics](https://support.google.com/analytics/answer/14240153))

這種做法適合用頁面上現成的資訊當參數。如果是購物車這類資料不在畫面上、要由網站程式提供的事件，就要改用 dataLayer。

### 用 dataLayer 推送自訂事件

dataLayer 是網頁上的一個資料暫存區，網站程式把事件名稱和資料放進去，GTM 讀到後就能觸發代碼。以加入購物車為例，請工程師在使用者成功加入購物車時執行下面的程式碼：

```
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  'event': 'add_to_cart'
});
```

接著在 GTM 完成兩項設定：

1. 建立觸發條件：類型選「自訂事件」，事件名稱填 `add_to_cart`，大小寫要和程式碼中的 `event` 值完全相同。
2. 設定 GA4 事件代碼：依步驟 1 建立 GA4 事件代碼，事件名稱填 `add_to_cart`，觸發條件選剛建好的自訂事件觸發條件。

儲存後用預覽模式操作一次加入購物車，偵錯後台左側會出現 `add_to_cart` 這筆事件，確認代碼出現在 Tags Fired 即可。如果要一起傳商品資料，可以在同一次 push 中加入欄位，再到 GTM 建立「資料層變數」讀取這些欄位，當作事件參數使用。`add_to_cart` 是 GA4 的電子商務建議事件，要讓電子商務報表顯示商品明細，還要依 GA4 規格傳送 `items` 等參數。([Custom event trigger](https://support.google.com/tagmanager/answer/7679219)、[The data layer](https://developers.google.com/tag-platform/tag-manager/datalayer)、[Recommended events](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtm))

## 常見錯誤與排查方法

GTM 事件追蹤出問題時，通常會反映在數字異常或事件沒出現。可以依照下表對照症狀找出原因：

| 常見錯誤 | 說明 | 排查方法 |
| --- | --- | --- |
| 事件重複 | 事件重複會讓數據膨脹，看起來不準確 | 檢查是否有兩個代碼使用相同的事件名稱和觸發條件，並在預覽模式確認一次點擊只觸發一個代碼 |
| 網站同時用 gtag 與 GTM 安裝 GA4 | 原始碼中的 gtag.js 和 GTM 中的 Google 代碼都在送資料，網頁瀏覽和事件都會重複計算 | 查看網頁原始碼和 WordPress 外掛設定，只保留其中一種安裝方式。用 GTM 管理事件時，移除網站上直接寫入的 gtag 程式碼 ([Troubleshoot tag setup](https://support.google.com/analytics/answer/9311124)) |
| 事件未觸發 | 觸發條件設定錯誤，或設定完成後沒有儲存、發布 | 在預覽模式查看代碼是否在 Tags Not Fired，點開確認哪一個條件不符合，修正後重新發布容器 |
| 傳遞的參數值錯誤 | 參數值錯誤會影響 GA4 報表的內容 | 在 DebugView 點開事件核對參數名稱和數值，確認變數已在內建變數中啟用 |
| 數據異常 | 可能來自事件重複、沒有觸發或參數值錯誤 | 依序檢查代碼、觸發條件和參數值，再比對 GA4 即時報表的數量是否符合測試次數 |

## 常見問題

### 表單追蹤要注意什麼？

最常見的問題是表單送出後馬上跳轉頁面，代碼還沒觸發就離開了，或是 AJAX 表單根本沒觸發 GTM 內建的表單提交條件。建議改用感謝頁、成功訊息或表單成功後推送的 dataLayer 事件判斷，完整做法請參考「3 種常見追蹤情境」中的表單送出段落。

### GTM 設定的事件多久會出現在 GA4 報表？

發布容器後，GA4 即時報表通常幾分鐘內就會出現事件。標準報表和探索報表的資料可能在 24 到 48 小時內持續更新，所以剛上線時以即時報表和 DebugView 確認資料有收到即可。新註冊的自訂維度和重要事件都只會套用到之後收到的資料。([Data freshness](https://support.google.com/analytics/answer/11198161))

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- GTM 代碼與觸發條件：[About the Google Analytics 4 Event tag](https://support.google.com/tagmanager/answer/13034206)、[Click trigger](https://support.google.com/tagmanager/answer/7679320)、[Enable built-in variables](https://support.google.com/tagmanager/answer/7182738)、[Preview and debug containers](https://support.google.com/tagmanager/answer/6107056)、[Custom event trigger](https://support.google.com/tagmanager/answer/7679219)、[The data layer](https://developers.google.com/tag-platform/tag-manager/datalayer)
- GA4 事件與報表：[About events](https://support.google.com/analytics/answer/9322688)、[Recommended events](https://developers.google.com/analytics/devguides/collection/ga4/reference/events?client_type=gtm)、[Enhanced event measurement](https://support.google.com/analytics/answer/9216061)、[Monitor events in DebugView](https://support.google.com/analytics/answer/7201382)、[Mark events as key events](https://support.google.com/analytics/answer/13128484)、[Custom dimensions and metrics](https://support.google.com/analytics/answer/14240153)、[Data freshness](https://support.google.com/analytics/answer/11198161)、[Troubleshoot tag setup](https://support.google.com/analytics/answer/9311124)
- [GA4 自訂事件](https://support.google.com/analytics/answer/12229021?hl=zh-Hant)
