# GA4 導入教學，用 GTM 安裝並完成驗收

[己見室原文](https://jikensitu.com/seo-knowledge/install_ga4_by_gtm/) · 2026-12-13 UTC · [主題參考](../../references/tracking.md)

公司決定導入 GA4，卻常出現兩個狀況。開會時沒人說得清楚要追蹤哪些行為，等到代碼裝好、報表開始有數字，又沒人確定這些數據對不對。導入要先寫下網站數據要回答哪些商業問題，再整理成事件清單，接著建立 GA4 資源，用 GTM 安裝 Google 代碼，最後用即時報表和 DebugView 確認數據有正確進來。照這個順序做，後續報表才能回答「哪個管道帶來詢問」這類問題。

## GA4 是什麼？和舊版 GA 差在哪

GA4(Google Analytics 4)是 Google 的網站與 App 數據分析工具，用來收集使用者從哪裡來、看了哪些頁面、做了哪些動作。GA4 和舊版 GA(Universal Analytics，簡稱 UA)主要差在兩個地方：

| 比較項目 | 舊版 GA(UA) | GA4 |
| --- | --- | --- |
| 資料模型 | 以工作階段和瀏覽量為主，點擊等行為要另外設定成事件 | 所有互動都記成事件，例如頁面瀏覽、捲動、點擊、表單送出 |
| 追蹤範圍 | 以網站為主 | 同一個資源可同時收集網站與 App 的資料串流 |
| 目前狀態 | 已停止處理資料 | 新網站直接導入 |

事件模型的好處，是每一種互動都能帶參數(例如點擊的連結網址、送出的表單名稱)，分析時可以依參數拆解。實務上這也代表追蹤設計要先規劃好，否則事件越加越多，報表反而很難看。

UA 標準資源已在 2023 年 7 月 1 日停止處理資料，持有有效 360 訂單的 360 資源可展延一次，最晚到 2024 年 7 月 1 日停止處理。現在新網站不用考慮從舊版轉移，直接建立 GA4 資源就可以開始收資料。([Google Analytics 說明：通用 Analytics 停止服務](https://support.google.com/analytics/answer/11583528?hl=zh-Hant))

## GA4 導入流程

GA4 導入分成四個階段：規劃追蹤目標 → 建立 GA4 資源 → 用 GTM 安裝 → 驗收並完成基本設定。規劃放在最前面，因為要追蹤哪些事件、哪些事件算重要事件，會影響後面 GTM 要建多少代碼，以及報表能不能回答主管真正關心的問題。

### 步驟 0：先列出要回答的問題與事件清單

開 GA4 帳戶之前，建議先和行銷、業務或老闆一起寫下 3–5 個希望數據回答的商業問題，再把每個問題對應到要追蹤的事件，以及哪些事件要標成重要事件(Key Event，GA4 用來計算轉換成效的事件，舊稱「轉換」)。

以一個 B2B 服務網站為例，追蹤規劃表可以這樣整理：

| 商業問題 | 需要的事件 | 是否標為重要事件 | 收集方式 |
| --- | --- | --- | --- |
| 哪個管道帶來最多詢問？ | 表單送出 `generate_lead` | 是 | GTM 自訂事件 |
| 訪客會不會直接打電話或加 LINE？ | 電話點擊、LINE 按鈕點擊 | 是 | GTM 點擊觸發條件 |
| 哪些文章能把讀者帶到服務頁？ | `page_view`、內部連結點擊 | 否 | GA4 自動收集 `page_view`，用 GTM 另設站內連結點擊事件 |
| 讀者有沒有捲到長文接近底部的位置？ | `scroll` | 否 | 加強型評估，首次達到 90% 捲動深度時觸發 |

規劃時可以用三個條件檢查清單是否可行：

1. 每個事件都能對應到至少一個商業問題，用不到的事件先不加。
2. 重要事件只放真正代表業務成果的動作，例如送出詢問、完成購買，數量控制在少數幾個，報表的轉換數字才有意義。
3. 標記收集方式。GA4 會收集頁面瀏覽。捲動、外連點擊和可辨識的表單互動，可在網站串流開啟[加強型評估](https://support.google.com/analytics/answer/9216061?hl=zh-Hant)。站內按鈕點擊或表單成功送出等自訂條件，可用 GTM 設定。

事件命名可以優先沿用 Google 的建議事件名稱，例如 `generate_lead`、`purchase`，日後接 Google Ads 或電商報表時比較省事。([Google Analytics 說明：建議事件](https://support.google.com/analytics/answer/9267735?hl=zh-Hant))

### 步驟 1：建立 GA4 帳戶、資源與資料串流

GA4 的層級由大到小是帳戶、資源、資料串流。帳戶通常對應公司，資源對應一個網站或品牌，資料串流則是實際收資料的網站或 App。建立流程如下(GA4 介面會不定期更新，以下截圖的選項位置可能和你看到的畫面略有不同，名稱以現行介面為準)：

1. 前往 [Google Analytics](https://analytics.google.com/analytics/web) 登入 Google 帳號，按下「開始評估」；已經有 GA 帳戶的話，到「管理」>「建立」>「帳戶」。
2. 輸入帳戶名稱，一般用公司或品牌名稱，方便日後管理。
3. 下方的「帳戶資料共用設定」可依公司政策勾選，勾選與否不影響 GA4 收集網站資料。

4. 建立資源：輸入資源名稱，並選擇報表時區與幣別。台灣網站建議選台灣時區與新台幣，報表的日期切分和營收數字才會一致。如果不同協作廠商或部門負責不同網站，資源名稱可以用網站或使用單位命名，比較好管理。
5. 填寫商家詳細資料(產業類別、規模)與商家目標，再接受服務條款。商家目標會影響 GA4 預設顯示的報表集合，之後仍可調整。
6. 在「資料收集」選擇平台，只追蹤網站就點「網站」，填入網址與串流名稱。
7. 確認「加強型評估」已開啟。GA4 會收集頁面瀏覽。開啟[加強型評估](https://support.google.com/analytics/answer/9216061?hl=zh-Hant)後，可自動收集捲動、外連點擊、站內搜尋、檔案下載等事件，並可逐項調整設定。

8. 建立完成後，到「管理」>「資料收集和修改」>「資料串流」點進剛建立的網站串流，記下 G- 開頭的「評估 ID」，下一步在 GTM 會用到。

建立完成後，GA4 會顯示安裝說明，提供直接貼程式碼或用網站平台安裝等方式。如果網站已經或打算用 GTM 管理追蹤，就不要再另外貼 GA4 程式碼，直接進入下一步，以免同一個頁面裝了兩次。

### 步驟 2：在 GTM 新增 Google 代碼

GTM(Google Tag Manager)是管理網站追蹤碼的工具，裝好之後，GA4、廣告轉換等代碼都能在 GTM 後台新增和修改，不用每次請工程師改網站程式。還沒安裝 GTM 的話，可以先參考[GTM 安裝教學：電商與自架網站的追蹤碼設定](https://jikensitu.com/seo-knowledge/install-gtm/)完成準備。

在 GTM 安裝 GA4 的步驟如下(GTM 介面已更新，以下截圖仍是舊版「Google Analytics：GA4 設定」的畫面，欄位位置可對照參考)：

1. 進入 GTM 容器，點「代碼」>「新增」，代碼名稱可取為「GA4 – Google 代碼」。
2. 點「代碼設定」，代碼類型選「Google 代碼」。Google 說明目前也提供另一種做法：在「代碼設定」>「Google Analytics」>「Google Analytics」選擇 Google Analytics 目的地代碼，兩者都能載入 GA4，選一種使用即可。

3. 接著在「代碼 ID」填入步驟 1 記下的 G- 開頭評估 ID。

4. 觸發條件選「Initialization – All Pages」(初始化 – 所有網頁，Google 的 GA4 設定說明也稱「初始化 – 所有初始化事件」)，讓 Google 代碼在同意聲明初始化之後、一般網頁瀏覽觸發條件之前載入。若清單裡找不到，可新增「Initialization」(初始化)觸發條件並套用到全部初始化事件，再儲存代碼。([GTM 網頁瀏覽觸發條件](https://support.google.com/tagmanager/answer/7679319?hl=zh-Hant))

5. 先進行步驟 3 的預覽測試，確認代碼正常觸發後，回到 GTM 工作區右上角點「提交」，選擇發布並建立版本，填入版本名稱(例如「新增 GA4 Google 代碼」)後點「發布」。沒有發布的話，新增的代碼只存在工作區，正式網站上的訪客資料不會進到 GA4。

代碼類型與觸發條件的設定方式可參考 [Tag Manager 說明：在 Google 代碼管理工具中設定 Google Analytics](https://support.google.com/tagmanager/answer/9442095?hl=zh-Hant)。想先理解代碼、變數、觸發條件分別負責什麼，可以看[GTM 基礎教學：代碼、變數、觸發條件三大要件](https://jikensitu.com/seo-knowledge/google-tag-manager-base_knowledge/)。

### 步驟 3：驗收數據是否正確進來

驗收分三層檢查：GTM 預覽確認代碼有觸發，GA4 即時報表確認資料有進到資源，DebugView 確認事件與參數內容正確。

GTM 預覽：在 GTM 工作區右上角點「預覽」，輸入網站網址後會開啟 Tag Assistant 並連線到網站。安裝正確的話，剛建立的 Google 代碼會出現在「Tags Fired」之中，如下圖紅框；如果出現在「Tags Not Fired」，回頭檢查觸發條件設定。

即時報表：Tags Fired 只代表代碼在網頁上執行了，GA4 有沒有收到資料，要到 GA4 左側選單的「報表」>「即時」查看。自己用另一個瀏覽器或手機進入網站，即時報表在幾秒到幾分鐘內出現一位使用者和 `page_view` 事件，就代表資料已經進來。

DebugView：開著 GTM 預覽模式瀏覽網站時，GA4 會自動把這台裝置的資料標為偵錯資料。到 GA4「管理」>「資料顯示」>「DebugView」，中間的時間軸會列出最近 60 秒觸發的事件，點進事件可以看到參數，例如 `page_location` 是不是正確網址、表單事件有沒有帶到表單名稱。同時有多台裝置在偵錯時，從左上角的「偵錯裝置」切換。([Google Analytics 說明：使用 DebugView 監控事件](https://support.google.com/analytics/answer/7201382?hl=zh-Hant))

驗收時最常遇到三種狀況，可依下表排查：

| 現象 | 常見原因 | 處理方式 |
| --- | --- | --- |
| 瀏覽量約是預期的兩倍，DebugView 同一頁出現兩次 `page_view` | 網站同時用 GTM 和直接貼的 gtag.js(或 WordPress 外掛)安裝 GA4 | 保留 GTM，移除佈景主題、外掛或網站後台另外安裝的 GA4 代碼 |
| 預覽模式正常，但正式訪客的資料沒進來 | GTM 容器只儲存、沒有提交發布 | 到 GTM 點「提交」並發布版本，在「版本」分頁確認目前上線的是最新版 |
| 即時報表和 DebugView 都沒有資料 | 評估 ID 填錯，或網站有 Cookie 同意機制而測試時未同意分析 Cookie | 核對代碼 ID 和資料串流的評估 ID 是否一致，測試時在同意橫幅選擇同意 |

追蹤規劃表裡的表單、按鈕點擊等事件，可以接著參考[建立 GA4 重要事件：GTM 事件追蹤圖文設定流程](https://jikensitu.com/seo-knowledge/creat_ga4_event/)設定。

## 導入後先完成的基本設定

GA4 開始收資料後，下面四項設定建議在第一週內完成，越晚設定，留在報表裡的不完整資料就越多：

- 延長資料保留期限：到「管理」>「資料收集和修改」>「資料保留」，把事件資料保留期限從預設的 2 個月改成 14 個月，探索報表才能做跨年度比較；標準報表的匯總數據不受這項設定影響。([Google Analytics 說明：資料保留](https://support.google.com/analytics/answer/7667196?hl=zh-Hant))
- 排除內部流量：在網站資料串流的「設定代碼設定」>「顯示更多」>「定義內部流量」建立規則並填入公司 IP，再到「管理」>「資料收集和修改」>「資料篩選器」建立內部流量篩選器並選擇「排除」，先設為「測試」確認有比對到，再改成「有效」；篩選器啟用後排除的資料無法復原。([Google Analytics 說明：排除內部流量](https://support.google.com/analytics/answer/10104470?hl=zh-Hant))
- 連結 Search Console 與 Google Ads：在「管理」>「產品連結」分別連結，GA4 就能顯示自然搜尋查詢字詞與廣告成效，串接與判讀方法可參考[GSC GA4 整合教學](https://jikensitu.com/seo-knowledge/gsc-ga4-integration/)。
- 標記重要事件：到「管理」>「資料顯示」>「事件」，把步驟 0 規劃的表單送出、電話點擊等事件標為重要事件，事件建立方式可參考[GA4 重要事件設定教學](https://jikensitu.com/seo-knowledge/creat_ga4_event/)。

四項設定完成後，可以回到步驟 0 的追蹤規劃表逐列核對：每個商業問題是否都已有對應事件在收資料，重要事件是否出現在報表中。網站之後要改版或更換表單時，也用同一份規劃表檢查追蹤有沒有跟著更新。

## GA4 導入常見問題

### GA4 是免費的嗎？

一般網站使用的 GA4 標準版是免費的。企業如果需要處理更大的資料量，可以另外和 Google 簽約，把資源升級為 Google Analytics 360。升級後，資料收集、報表、保留期限與 BigQuery 匯出的上限都會提高。BigQuery 是 Google 的雲端資料倉儲，可以接收 GA4 的原始事件資料，用來做進階分析。下表列出兩個版本最常拿來比較的三項上限([Google Analytics 官方介紹](https://marketingplatform.google.com/about/analytics/)、[GA4 與 Analytics 360 比較](https://support.google.com/analytics/answer/11202874?hl=en))：

| 項目 | GA4 標準版 | Google Analytics 360 |
| --- | --- | --- |
| 事件資料保留期限 | 最長 14 個月 | 最長 50 個月 |
| BigQuery 每日匯出 | 100 萬個事件 | 數十億個事件 |
| 每個事件的參數數量 | 25 個 | 100 個 |

多數中小企業網站使用標準版就足夠。等到每日事件量、資料保留時間或事件參數的需求超過標準版上限，再評估是否升級 360。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google Analytics 說明：通用 Analytics 停止服務](https://support.google.com/analytics/answer/11583528?hl=zh-Hant)
- [Google Analytics 說明：建議事件](https://support.google.com/analytics/answer/9267735?hl=zh-Hant)
- [Tag Manager 說明：在 Google 代碼管理工具中設定 Google Analytics](https://support.google.com/tagmanager/answer/9442095?hl=zh-Hant)
- [Google Analytics 說明：使用 DebugView 監控事件](https://support.google.com/analytics/answer/7201382?hl=zh-Hant)
- [Google Analytics 說明：資料保留](https://support.google.com/analytics/answer/7667196?hl=zh-Hant)
- [Google Analytics 說明：排除內部流量](https://support.google.com/analytics/answer/10104470?hl=zh-Hant)
- [GA4 加強型評估](https://support.google.com/analytics/answer/9216061?hl=zh-Hant)、[GTM 網頁瀏覽觸發條件](https://support.google.com/tagmanager/answer/7679319?hl=zh-Hant)
