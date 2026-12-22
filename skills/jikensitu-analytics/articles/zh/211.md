# GTM 設定教學，從代碼、觸發條件、變數到 GA4 預覽發布

[己見室原文](https://jikensitu.com/seo-knowledge/google-tag-manager-base_knowledge/) · 2026-12-12 UTC · [主題參考](../../references/tracking.md)

GTM 已經裝到網站上，打開後台卻看到代碼、觸發條件、變數三個選單，不知道該先設哪一個，也擔心一按發布就影響正式網站。己見室小編以 GA4 為例，從這三個元件各自負責什麼講起，接著建立第一組 Google 代碼，再用預覽模式確認代碼在正確時機觸發後發布。還沒安裝 GTM 的話，可以先看 [Google Tag Manager 圖文安裝教學](https://jikensitu.com/seo-knowledge/install-gtm/)，裝好之後再回來設定。

## GTM 是什麼？

GTM 的全名是 Google Tag Manager，中文介面叫「Google 代碼管理工具」，用來在同一個後台管理網站上的各種追蹤碼，例如 GA4、Google Ads 轉換追蹤、Meta Pixel 和 Hotjar。除了管理追蹤碼，GTM 也能插入自訂 HTML、設定事件追蹤，網站加上新工具時不用每次都請工程師改原始碼。想先了解 GTM 的用途、和 GA 的差別，可以閱讀[GTM 是什麼？一次搞懂 Google Tag Manager 用途、GA 差異與設定 5 步驟](https://jikensitu.com/seo-knowledge/what-is-gtm/)；還沒安裝的話，可以參考 [Google Tag Manager 圖文安裝教學](https://jikensitu.com/seo-knowledge/install-gtm/)。

## GTM 的三個元件：代碼、觸發條件、變數

GTM 的每一組設定都由三個元件組成：代碼 (Tag) 決定要做什麼，觸發條件 (Trigger) 決定什麼時候做，變數 (Variable) 負責提供執行時要用的資料。舉例來說，「使用者點擊聯絡我們按鈕時，把點擊網址傳給 GA4」這組設定裡，傳送 GA4 事件是代碼，按鈕被點擊是觸發條件，點擊網址則由變數取得。

### 代碼 (Tag)：要執行的指令

代碼是 GTM 要在網站上執行的指令。常見的代碼有 GA4 追蹤碼、Google Ads 轉換追蹤碼、Meta Pixel 追蹤碼，常見用途包括：

- 安裝各種行銷工具的追蹤碼
- 設定 GA4 事件，例如追蹤按鈕點擊或表單送出
- 插入結構化資料，延伸閱讀：[結構化資料 (Structured Data) 可以幫助 SEO？讓 AI 與搜尋引擎理解你的網站！](https://jikensitu.com/seo-knowledge/what-is-schema/)
- 安裝自訂 HTML，不用進網站後台就能在頁面加上 JavaScript 程式或視覺元素

以 GA4 為例，建立第一個代碼的步驟如下：

1. 到 GA4 的「管理」，在「資料收集和修改」下點「資料串流」並選擇網站串流，從「串流詳細資料」複製以 G- 開頭的評估 ID，例如 `G-XXXXXXXXXX`；這一步需要資源的編輯者以上權限，可參考 [GA4 評估 ID 說明](https://support.google.com/analytics/answer/9539598?hl=zh-Hant)。
2. 回到 GTM，在左側選單點「代碼 > 新增」，再點「代碼設定」並選擇「Google 代碼」。
3. 在「代碼 ID」欄位貼上剛才複製的評估 ID。ID 必須和 GA4 資料串流中的 ID 完全一致，少一碼或貼到其他資源的 ID，資料就會送到錯的地方或送不出去。
4. 點下方「觸發條件」，選擇「Initialization – All Pages」(初始化 – 所有網頁，Google 的 GA4 設定說明也稱「初始化 – 所有初始化事件」)，讓 Google 代碼在同意聲明初始化之後、一般網頁瀏覽觸發條件之前載入；只想在部分頁面啟動時，改選「部分初始化事件」再設定篩選條件。
5. 替代碼命名，例如「GA4 – Google 代碼」，再按「儲存」。

儲存後設定還只在工作區草稿中，必須經過後面的預覽與發布，網站才會真正開始執行。Google 代碼的設定方式可參考 [在代碼管理工具中設定 Google Analytics](https://support.google.com/tagmanager/answer/9442095?hl=zh-Hant)及 [GA4 設定驗證說明](https://developers.google.com/analytics/devguides/collection/ga4/troubleshoot?hl=zh-tw)。

### 觸發條件 (Trigger)：代碼啟動的時機

設好代碼後，GTM 知道要執行什麼，但還不知道何時執行，觸發條件就是用來控制代碼啟動時機的設定。一個代碼可以搭配一個或多個觸發條件，同一個觸發條件也能給多個代碼共用。常用的觸發條件有四種：

| 觸發條件類型 | 啟動時機 | 常見用途 |
| --- | --- | --- |
| All Pages (所有網頁，網頁瀏覽) | 使用者載入任一頁面時 | 啟動一般全站代碼，GA4 Google 代碼依上方步驟選用初始化觸發條件 |
| 點擊：All Elements (所有元素)/Just Links (僅連結) | 使用者點擊頁面元素或連結時 | 追蹤「聯絡我們」按鈕、電話連結、外部連結 |
| 表單提交 | 使用者送出表單時 | 追蹤詢價表單、訂閱表單的送出次數 |
| 自訂事件 | 網站透過 dataLayer 推送指定事件名稱時 | 追蹤購買、加入購物車等需要網站程式配合的行為 |

實務上常見的狀況是，一般全站代碼可用「All Pages」(所有網頁)，只想在特定頁面啟動的代碼則加上篩選條件，例如在購物車頁面才顯示彈出廣告時，把觸發條件設為「網頁瀏覽」並限定 Page URL 包含 `/cart`。點擊和表單提交在網站結構特殊時可能抓不到，這時可以改用自訂事件，由網站程式主動通知 GTM。完整類型可參考 Google 的[觸發條件類型說明](https://support.google.com/tagmanager/topic/7679108?hl=zh-Hant)。

### 變數 (Variable)：記住並提供資料

變數很接近「欄位」的概念，負責儲存資料，讓代碼和觸發條件在執行時拿到需要的值。用問卷來比喻會比較好理解：一張問卷上有「姓名」「性別」「年齡」三個空格，請三個人填寫後會得到下面的資料：

| 姓名 | 性別 | 年齡 |
| --- | --- | --- |
| 小明 | 男性 | 18 |
| 小王 | 男性 | 22 |
| 小華 | 女性 | 16 |

在 GTM 裡，「姓名」「性別」「年齡」就是變數，每次查詢時會依當下的填寫者回傳不同的資料。GTM 的變數分成兩類：

- 內建變數：GTM 已經準備好，只要到「變數 > 設定」勾選啟用即可使用，例如 Click URL (被點擊的連結網址)、Click Text (被點擊的文字)、Page URL (目前頁面網址)。設定點擊觸發條件前，先啟用 Click 相關的內建變數，篩選條件裡才選得到這些欄位。
- 自訂變數：內建變數沒有的資料，可以在「使用者定義的變數」中新增，例如讀取 dataLayer 裡的訂單金額 (資料層變數)、固定的評估 ID (常數)，或抓取頁面上特定元素的文字。

變數的種類與設定方式可參考 [Google 代碼管理工具的變數說明](https://support.google.com/tagmanager/answer/7683056?hl=zh-Hant)。

## 還沒安裝 GTM？先完成帳戶、容器與安裝

安裝 GTM 要先到 [Google 代碼管理工具](https://tagmanager.google.com/)建立帳戶與容器，依容器的安裝畫面將程式碼放在全站 `<head>` 前段；使用舊版兩段式程式碼時，第二段放在 `<body>` 開頭，WordPress 網站也可以透過 [Site Kit 外掛](https://tw.wordpress.org/plugins/google-site-kit/)完成安裝。每個步驟的畫面、程式碼的放置位置和安裝後的驗證方式，都整理在 [Google Tag Manager 圖文安裝教學，找對追蹤碼，安裝 GTM 沒煩惱](https://jikensitu.com/seo-knowledge/install-gtm/)。

## GTM 常見應用：串接 GA4、Google Ads 與 Meta Pixel

GA4 可以直接把 Google 代碼貼進網站原始碼安裝，不一定要透過 GTM。用 GTM 的好處在於集中管理：GTM 容器裝好之後，GA4、Google Ads、Meta Pixel 等追蹤碼都能在同一個後台新增、修改和停用，每次更動都有版本紀錄，也能先預覽再發布。網站追蹤工具越多、行銷人員越常需要自己調整設定，越適合用 GTM 管理。

### 串接 GA4 與廣告平台追蹤碼

在 GTM 中，GA4 使用「Google 代碼」，Google Ads 有內建的「Google Ads 轉換追蹤」代碼範本，Meta Pixel 則可以從「社群範本庫」(Community Template Gallery) 匯入範本，再填入 Meta 事件管理工具中的像素 ID。串接廣告平台後，就能把網站上的轉換和受眾資料傳回廣告平台，作為投放優化與再行銷的依據。GA4 的完整串接步驟可參考：

- [【GA4 安裝教學】利用 GTM 輕鬆植入 GA4 追蹤碼！](https://jikensitu.com/seo-knowledge/install_ga4_by_gtm/)

### 用 GTM 設定 GA4 事件

想追蹤網站使用者的點擊、表單送出、購買等行為時，可以在 GTM 中建立「Google Analytics:GA4 事件」代碼，搭配對應的觸發條件，把事件送進 GA4。這類設定通常不用修改網站程式碼，對經常調整追蹤項目的行銷人員特別方便。事件命名、參數設定及標記為重要事件的完整流程，可以參考：

- [【GTM 事件建立教學】4 步驟完成 GTM 事件及 GA4 轉換追蹤](https://jikensitu.com/seo-knowledge/gtm-event-create/)

## 預覽、除錯與發布

GTM 裡新增或修改的代碼、觸發條件和變數，都會先存在工作區草稿，發布前網站訪客看不到任何變化。發布前先用預覽模式確認代碼會在正確時機觸發，可以避免把錯誤的設定直接推上正式網站。

用預覽模式測試的步驟：

1. 在 GTM 工作區右上角點「預覽」，會在新分頁開啟 Tag Assistant。
2. 輸入要測試的網站網址，點「連線」，網站會在新視窗開啟並顯示已連結。
3. 在網站視窗中實際操作，例如瀏覽頁面、點擊按鈕或送出表單。
4. 回到 Tag Assistant 分頁，左側會依序列出每個事件，點選事件後檢查「Tags Fired」(已觸發代碼) 中是否出現剛才設定的代碼；出現在「Tags Not Fired」時，回頭檢查觸發條件的篩選設定與變數值。

預覽畫面只有開啟預覽模式的瀏覽器看得到，一般訪客不受影響，詳細操作可參考 [Google 代碼管理工具的預覽與偵錯說明](https://support.google.com/tagmanager/answer/6107056?hl=zh-Hant)。如果設定的是 GA4 代碼，可以同時打開 GA4 的「管理 > 資料顯示 > DebugView」，確認預覽中觸發的事件和參數有正確送進 GA4，操作方式可參考 [GA4 DebugView 說明](https://support.google.com/analytics/answer/7201382?hl=zh-Hant)。

確認無誤後，依下列步驟發布：

1. 點右上角的「提交」，選擇「發佈及建立版本」。
2. 檢查「工作區變更」清單，確認這次要上線的代碼、觸發條件與變數都正確。
3. 填寫版本名稱和版本說明，例如名稱寫「GA4 Google 代碼初次設定」，說明寫清楚這次新增了哪些代碼與觸發條件，之後回頭查問題時才看得出每個版本改了什麼。
4. 點「發布」。

發布後如果發現數據異常或網站功能出錯，可以到「版本」頁面找到上一個正常的版本，在「動作」選單選擇「發布」，就能讓網站回到該版本的設定；若想以舊版為基礎繼續修改，則選「設為最新版本」，舊版內容會取代目前的草稿。發布與版本還原的完整說明可參考 [Google 代碼管理工具的發布說明](https://support.google.com/tagmanager/answer/6107163?hl=zh-Hant)。

## 資料層 (dataLayer) 是什麼？

dataLayer 是網站和 GTM 之間傳遞資料的 JavaScript 陣列。網站把事件和相關資料放進 dataLayer，GTM 再透過觸發條件與變數讀取這些資料，傳給 GA4 或廣告平台。

舉例來說，使用者在網站上買了一瓶水，你想把商品名稱、價格和數量傳給 GA4 與廣告平台，就可以請工程師在購買完成時，把這筆資料推送到 dataLayer，並註明這是一筆購買事件：

```
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: 'purchase',
  ecommerce: {
    transaction_id: 'T1001',
    currency: 'TWD',
    value: 30,
    items: [{
      item_name: '礦泉水',
      price: 30,
      quantity: 1
    }]
  }
});
```

接著在 GTM 建立事件名稱為 `purchase` 的自訂事件觸發條件，再用資料層變數讀取 `ecommerce.value` 等欄位，交給 GA4 事件代碼送出。dataLayer 的用法可參考 [Google 代碼管理工具的資料層說明](https://developers.google.com/tag-platform/tag-manager/datalayer?hl=zh-tw)，GA4 電子商務事件的欄位格式則可參考 [GA4 電子商務評估說明](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce?hl=zh-tw)。

## GTM 常見問題

### GTM 和 GA4 差在哪？

GTM 負責管理和部署網站上的代碼，GA4 負責收集與分析數據。兩者可以獨立使用：GA4 能直接把 Google 代碼貼進網站安裝，GTM 也能用來管理 GA4 以外的追蹤碼。網站需要同時管理多個追蹤碼或經常新增事件時，用 GTM 部署 GA4 會比較好維護。

### GTM 安裝失敗怎麼辦？

可以用 [Tag Assistant](https://tagassistant.google.com/) 輸入網站網址連線，畫面會顯示網站上偵測到的容器 ID；找不到容器時，檢查容器安裝碼是否完整放在 `<head>` 前段；使用舊版兩段式程式碼時，再核對 `<body>` 開頭的第二段。程式碼放置位置與安裝驗證的詳細步驟，可以參考 [Google Tag Manager 圖文安裝教學](https://jikensitu.com/seo-knowledge/install-gtm/)。

### GTM 有什麼使用小技巧？

善用版本管理：每次發布都填寫清楚的版本名稱與說明，出問題時就能到「版本」頁面快速找回上一個正常版本並重新發布。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [在代碼管理工具中設定 Google Analytics](https://support.google.com/tagmanager/answer/9442095?hl=zh-Hant)、[觸發條件類型](https://support.google.com/tagmanager/topic/7679108?hl=zh-Hant)、[網頁瀏覽觸發條件](https://support.google.com/tagmanager/answer/7679319?hl=zh-Hant)、[點擊觸發條件](https://support.google.com/tagmanager/answer/7679320?hl=zh-Hant)、[變數簡介](https://support.google.com/tagmanager/answer/7683056?hl=zh-Hant)
- [預覽與偵錯容器](https://support.google.com/tagmanager/answer/6107056?hl=zh-Hant)、[發布與版本](https://support.google.com/tagmanager/answer/6107163?hl=zh-Hant)
- [GA4 評估 ID](https://support.google.com/analytics/answer/9539598?hl=zh-Hant)、[GA4 DebugView](https://support.google.com/analytics/answer/7201382?hl=zh-Hant)、[驗證 Google Analytics 設定](https://developers.google.com/analytics/devguides/collection/ga4/troubleshoot?hl=zh-tw)
- [資料層 (dataLayer)](https://developers.google.com/tag-platform/tag-manager/datalayer?hl=zh-tw)、[GA4 電子商務評估](https://developers.google.com/analytics/devguides/collection/ga4/ecommerce?hl=zh-tw)
