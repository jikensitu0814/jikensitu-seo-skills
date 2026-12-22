# Bing Webmaster Tools AI Performance 教學，查出哪些網頁被 AI 回答引用，找出值得補寫的問題

[己見室原文](https://jikensitu.com/seo-knowledge/bing-webmaster-tools-ai-performance/) · 2026-12-06 UTC · [主題參考](../../references/ai-search.md)

主管轉來一句「我們哪篇文章被 Copilot 引用？」，打開 GA4 或一般流量報表卻找不到答案，因為 AI 回答把網頁列為來源，讀者不一定會點進網站。Bing Webmaster Tools 的 AI Performance 報告能查到哪些網址出現在 Copilot、Bing AI 摘要及部分合作服務的回答中。這些服務共用一份引用統計，適合從網址清單盤點哪些文章已被 AI 引用，再從 Topics Portfolio 找出其他網站被引用、自家還沒出現的問題。己見室小編依微軟官方說明整理操作順序、各項數字的意思，以及怎麼把機會題轉成補寫計畫。

## 在 Bing Webmaster Tools 開啟 AI Performance 報告

登入可存取該網站資源的帳號後，依下列步驟開啟報告。[Bing Webmaster Tools 設定教學](https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/)

| 步驟 | 操作位置 | 完成時會看到 |
| --- | --- | --- |
| 登入 | 前往 [Bing Webmaster Tools](https://www.bing.com/webmasters/)，用 Microsoft、Google 或 Facebook 帳號登入 | 進入網站列表或儀表板 |
| 選擇網站 | 左上角的網站切換選單，選擇要查詢且已驗證的網站 | 儀表板顯示該網域的搜尋成效 |
| 開啟報告 | 左側選單點選 AI Performance | 出現 Citations & Pages 分頁、引用趨勢圖與日期選擇器 |

在網站切換選單核對資源網址與路徑。如果帳號裡同時有整站和子目錄，查全站引用時選整站，只查某個欄目時才選對應的子目錄。

如果帳號裡還沒有網站，可以用兩種方式新增。網站已經在 Google Search Console 驗證過的話，直接選擇從 Search Console 匯入，授權後勾選要匯入的資源，Bing 會沿用驗證狀態並帶入 Sitemap；手動新增則要輸入網址，再從 XML 驗證檔、HTML meta 標籤或 DNS CNAME 記錄中選一種完成驗證。若 DNS 供應商支援 Domain Connect，也可用 DNS 自動驗證。驗證成功後，網站會出現在切換選單中 ([Bing 新增與驗證網站說明](https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b))。

這份報告涵蓋的範圍包含 Microsoft Copilot、Bing 搜尋結果裡的 AI 摘要，以及微軟所稱的「部分合作服務」(select partner integrations)。數字呈現這些介面的整體引用活動。向主管回報時，可列出被引用的網址；若要指認某一則 Copilot 回答，還需要該則回答顯示的來源 ([Bing Webmaster Blog](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/))。

## 從引用次數查到實際被引用的網址

要回答「哪篇被引用」，在 Citations & Pages 分頁裡依序做三件事：選日期、讀總數、點進檢索詞對照網址。

選定日期範圍後，頁面上方會先出現兩個總覽數字，下方則是檢索詞與頁面清單。先弄清楚這幾個欄位各自回答什麼問題：

| 報告欄位 | 回答的問題 | 判讀界線 |
| --- | --- | --- |
| Total Citations | 選定期間內，本站網頁被列為 AI 回答來源的總次數 | 無法看出網頁在回答中的排列位置 |
| Average Cited Pages | 期間內每天平均有幾個不同的本站網頁被引用 | 微軟說明這個數字不代表排名、權威或網頁扮演的角色 |
| Grounding Queries | AI 為了取得資料而使用的檢索詞，最後引用了本站內容 | 資料是整體引用活動的樣本，微軟仍在持續調整 |
| Pages | 個別網址在期間內的被引用次數 | 反映引用頻率，不代表網頁的重要性或排名 |

上述定義依據 [Bing 官方 AI Performance 公告](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)。

Grounding query 可以翻成「AI 檢索詞」。微軟的定義是 AI 在找資料時所用的詞組；報表會將不同回答中相關的檢索活動彙整成簡短詞組。整理報表時可以據此辨認與文章相關的問題方向，使用者當時輸入的完整提問以及回答原文則無法從這張清單還原。[Bing AI Performance 使用說明](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c)

實際查詢的方式如下：

1. 在日期選擇器挑一段期間，例如最近 30 天，記下 Total Citations 與 Average Cited Pages。
2. 在 Grounding Queries 清單點一個與業務相關的檢索詞，畫面會列出這個詞引用的本站網頁。一個檢索詞可能對應多個網址，同一個網址也可能出現在多個檢索詞下。
3. 從清單複製網址，開啟網頁核對完整路徑，確認是正式網址還是帶參數的版本、舊網址或分類頁。
4. 反過來從 Pages 清單點某個網址，可以看到它被哪些檢索詞引用，回覆「我們哪篇文章被引用」時就能附上具體的問題情境。

以照明網站為例，你可以這樣向主管說明：「我查了這個月的報告，〈書桌照明怎麼選〉出現在引用清單。點進該頁，就能看報告有沒有列出相關的檢索詞。」需要下個月比對時，再匯出 CSV 或 Excel。

資料每日更新且有處理時間，引用量很低的網址可能未列出。[Bing AI Performance 資料與匯出說明](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c)

延伸閱讀｜[Google Search Console 的 AI 成效報告](https://jikensitu.com/seo-knowledge/gsc-ai-impression-report-released/)

## 用 Topics Portfolio 找出本站還沒被引用的問題

Topics Portfolio 會把檢索詞歸成主題，並列出其他網站被引用、本站卻沒有出現的問題。這個分頁目前是 Beta 版，只有在網站資料量足夠時才會出現在 Citations & Pages 旁邊 ([Bing Webmaster Blog, 2026/10/13](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/))。

操作順序如下：

1. 在 AI Performance 頁面點選 Topics Portfolio 分頁。
2. 選擇觀察期間，可選一、二或三個月。
3. 在主題列表找出與網站業務相關的主題，先讀這一列的三個估算值。
4. 點進該主題，對照 Your Grounding Queries 與 Opportunity Queries 兩組清單。

主題列表上的三個數字都是整個主題的概數，描述的是所有網站的狀況：

| 欄位 | 意思 | 用來判斷 |
| --- | --- | --- |
| Topic Size | 期間內所有網站在這個主題下獲得的引用總數概值 | 這個主題在 AI 搜尋中的需求有多大 |
| Sites Cited | 在這個主題出現過的網站數概值 | 競爭有多擁擠 |
| Queries | 主題內不同檢索詞的數量概值 | 主題涵蓋的問題有多廣 |

Topic Size 是全體網站的引用量，要點進主題後才看得到本站自己的引用狀況。進入主題後，Your Grounding Queries 列出本站已經被引用的熱門檢索詞，資料和 Citations & Pages 一致；Opportunity Queries 則列出其他網站被引用、本站沒有出現的熱門檢索詞，引用量以區間呈現，不顯示精確數字。主題列表下方另有 Top Opportunity Queries，彙整所有主題中機會最大的問題。微軟也提醒這些數字是規劃用的方向訊號，主題分類由 AI 產生，偶爾會歸錯類，品牌詞也可能出現在機會清單裡 ([Bing Webmaster Blog](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/))。

完成這一段時，手上應該有兩筆紀錄：一個本站已經出現的檢索詞，以及它對應的網址；一個只有其他網站出現的機會檢索詞，以及它的引用區間。下一步就是判斷這個機會題要怎麼處理。

## 看到 Opportunity Query，該補舊文還是開新題？

判斷方式是把機會題拿回來對照現有頁面，確認讀者想完成的任務能不能在原頁一起處理。以下用一個假設的照明網站來示範。

假設這個網站已經有一篇〈書桌照明怎麼選〉，Your Grounding Queries 裡也看得到相關檢索詞，點選後可確認〈書桌照明怎麼選〉是否出現在該詞的引用清單。Opportunity Queries 裡出現「視訊眼鏡反光」，引用區間不小。

先回頭讀原頁。如果文章已經談到光源角度、色溫和桌燈擺位，只是沒有處理螢幕前戴眼鏡的情境，讀者的任務其實是同一件事：把書桌附近的光調好。這時在原文補一段，說明燈的高度、側光角度與螢幕亮度怎麼搭配，讓反光不落在鏡片上，就足以回答這個問題。

如果讀者需要的是一整套操作，例如視訊時臉部補光、環境光與眼鏡反光要一起調整，還需要擺位示意圖，原頁的篇幅與焦點就容納不下。這種情況另寫一篇有操作示意的新頁，再從〈書桌照明怎麼選〉放內部連結過去，兩篇各自回答一個任務，讀者也能從選燈指南接著找到實際的擺位方法。

有些機會題可以直接略過。例如問題只點名某個他牌型號的設定方式，而本站沒有販售或評測該產品，補寫也無法提供第一手資訊，就把它記成「不處理」並註明原因，下次複查時不必重新判斷。

以〈書桌照明怎麼選〉為例，補上一段眼鏡反光的燈位說明後，記下上線日期。

複查時，修改前後要用相同長度的觀察期。看這個網址的引用次數，以及「視訊眼鏡反光」是否出現在 Your Grounding Queries。檢索詞資料是樣本，光看引用次數的變化，還不足以證明是這次修改造成的。

延伸閱讀｜[用主題群集安排舊文與新頁的分工](https://jikensitu.com/seo-knowledge/topic-clusters/)

## 常見問題

### 看得到引用紀錄，為什麼沒有 Topics Portfolio 分頁？

Topics Portfolio 是 Beta 功能，只有在網站資料量足夠時才會顯示；網站存在感或整體活動不足的主題也會被隱藏，所以規模較小的網站可能只看到少數主題，或完全沒有這個分頁。可以先確認網站切換選單選的是要分析的網站資源。分頁尚未出現時，先在 Citations & Pages 保存每期可見的檢索詞與被引用網址，看哪些頁面持續出現在清單中。等 Topics Portfolio 出現後，再挑選一至三個月的期間比較機會題。[Bing Topics Portfolio 使用說明](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/)

### AI 引用增加，要怎麼確認有沒有帶來訪客？

在 GA4 選擇與 AI Performance 相同的日期範圍，篩選被引用網址的到達網頁路徑，把工作階段預設管道群組設為 AI Assistant，再按工作階段來源查看可辨識的 Copilot 流量。只有 `bing.com` 的來源紀錄也可能來自一般搜尋，單憑網域無法識別 AI 引用。分析時要把三層數字分開看：AI Performance 的引用次數代表內容被列為來源；分析工具的工作階段代表實際有人造訪；已設為關鍵事件的表單送出或購買，則用來觀察這批造訪後續完成的動作。因為引用總數是多個受支援 AI 介面的加總，部分介面也不一定帶出可辨識的引薦來源，所以用「AI 來源工作階段 ÷ 引用總數」算出的數字無法當成某一個介面的點閱率，比較適合觀察同一批到達頁的長期趨勢。[Google Analytics 預設管道群組](https://support.google.com/analytics/answer/9756891?hl=en)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Bing Webmaster Tools 設定教學](https://blogs.bing.com/webmaster/2025/6/Start-Using-Bing-Webmaster-Tools-to-Improve-Your-Site-Visibility/)
- [Bing 新增與驗證網站](https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b)
- [Bing AI Performance 公告](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/)
- [Bing AI Performance 使用說明](https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c)
- [Bing Topics Portfolio 公告](https://blogs.bing.com/webmaster/2026/10/introducing-topics-portfolio-beta-in-ai-performance/)
- [Google Analytics 預設管道群組](https://support.google.com/analytics/answer/9756891?hl=en)
