# Meta Keyword 是什麼？對SEO有影響嗎？來看看Google怎麼解釋

[己見室原文](https://jikensitu.com/seo-knowledge/what_is_meta_keyword/) · 2026-12-17 UTC · [主題參考](../../references/seo.md)

負責維護網站的人，常會在舊 CMS 後台看到一個要填 meta keyword 的欄位，並好奇該不該填。簡單來說，meta keywords 是寫在網頁 head 區塊、用來列出頁面關鍵字的 meta 標籤，而 Google 早在 2009 年就說明，決定網頁搜尋排名時不會參考它。遇到這個欄位時，新頁面不必再花時間填寫，因為它不會為 Google 排名加分。已填的舊內容依 Google 說明不會因此受罰，但標籤內容公開可見，競爭對手可能從中看出你的關鍵字策略。讀完可以看懂這個標籤在原始碼裡的寫法，對照 Google 官方說明，並判斷心力該轉回內文關鍵字與 meta description。

## **Meta keyword是什麼？他通常會在後台哪裡出現**

### **meta是什麼?**

在說明meta keyword之前，我們要先了解什麼是meta。meta是HTML的一種語法，也是網頁後台的一種標籤語法，通常會出現在網站後台的「原始碼」中。

### **那meta keyword又是什麼？**

meta keyword是meta tag中的一種，通常會出現在網站的head區塊中，這也是一種可以讓網站管理者跟搜尋引擎溝通的「語言」。meta keyword主要呈現的是網站管理者想要讓搜尋引擎知道的關鍵字。

在網站管理者的角度來看，meta keyword是一個可以讓搜尋者更容易找到網站的「關鍵字」，而在搜尋引擎的角度來看，它則是可以讓程式碼更容易去判斷網站內容的一種方法。

### ***Meta keyword 範例***

meta keyword也就是剛剛提到的「meta tag」，也就是像下面這張圖片一樣，通常會被填寫在<head>之中。

再詳細解析的話，可以看到 name=”keywords”及content=”(關鍵字)”的代碼，如果擬人化解釋的話會比較像「這個補充資料的名稱(name)叫做”keywords”，他手上的內容(content)有”人力仲介公司、外勞仲介”等等的資料」。如果今天某個程式或爬蟲想要抓取關鍵字的資料的話，就會去找名叫”keywords”的meta tag，再取擷取後面的content資料即可。

也因為這樣，在所有網頁建置者的共識中，<meta name=”keywords”>所代表的就是這個網站的關鍵字(keywords)。

## **Meta keyword對SEO有幫助嗎？**

以結論來說：現在已經沒有用處了

在過去搜尋引擎還不太成熟的時候，meta keyword是相當重要的，因為搜尋引擎會根據meta keyword來評估網站的排名。但是隨著時間的演進，現在的搜尋引擎已經不再依賴meta keyword來評估網站排名了。反而是網站內容的品質、關鍵字的使用方式、網站的結構等，才是現在搜尋引擎會去評估的指標。

如果想要更加了解Google的說明，可以參考官方文件[Google 決定網站排名時不會參考 keywords 中繼標記](https://developers.google.com/search/blog/2009/09/google-does-not-use-keywords-meta-tag)

延伸閱讀：[SEO是什麼？2025 SEO優化指南，6大排名因素與優化4步驟懶人包](https://jikensitu.com/seo-knowledge/what-is-seo/)

## **那如果仍然使用Meta keyword會被懲罰嗎？**

Google 網頁搜尋不採用 meta keywords 作為排名依據。整理舊頁面時，可以把時間用在改善標題與正文，讓讀者一眼看出頁面能回答哪些問題。

但是可以很確信的是，幾乎所有人都不認為需要特別放置meta keyword，因此如果要說負面影響的話，主要有以下兩點

### **1.被別人知道關鍵字策略**

由於meta keyword是公開的，因此如果你在meta keyword中輸入了你想要的關鍵字，其他競爭對手可能會藉此來知道你的策略。

### **2.單純浪費時間在沒意義的事上**

雖然使用meta keyword不會對網站造成任何負面影響，但也不會有正面的影響。因此，若浪費太多時間在這個不會影響網站的事情上，反而會讓你錯失對於網站優化的其他機會。

## **如何挑選 meta keyword？（現今還有需要嗎？）**

過去在網頁設計、優化中，我們會建議每一頁面建立5~10組 meta keyword，並注意以下原則：

- 挑選與頁面內容高度關聯的關鍵字
- 不可過度重複，避免被懲罰
- 挑選與頁面內容相關的高品質、高搜尋量關鍵字

然而，隨著搜尋引擎演算法的進步，Google 早已不再參考 meta keyword，故現今在進行網站優化時，通常業者已不會再花費時間在 meta keyword 上，而是著重於內文的關鍵字使用及 meta description 等仍有參考的 meta tag。

## **Google 及其他搜尋引擎對 meta keyword 的官方說法**

- Google 官方早在2009年就聲明，Google 不會參考 meta keyword 來決定搜尋排名，並指出即便你在 meta keyword 中填入了不當內容，Google 也不會因此懲罰你，只是這段 meta keyword 對於 Google 而言是毫無意義的。  
  參考資料：[決定網站排名時不會參考 keywords 中繼標記](https://developers.google.com/search/blog/2009/09/google-does-not-use-keywords-meta-tag?hl=zh-tw&utm_source=chatgpt.com)

- 雖然 Bing 不將其當作排名因素，但它曾公開表示：meta keywords 標籤被視為 spam（垃圾）訊號，過度使用或填字不當可能會反而「傷害」網站——也因此即使沒直接懲罰，但仍建議避免使用  
  參考資料：[The Meta Keywords Tag Lives At Bing & Why Only Spammers Should Use It](https://searchengineland.com/the-meta-keywords-tag-lives-at-bing-why-only-spammers-should-use-it-96874?utm_source=chatgpt.com)

看完了上述說明，你對於meta keyword有更深入的了解了嗎？如果你也正在為SEO優化而煩惱，就歡迎追蹤[己見室](https://jikensitu.com/)與[FB粉絲團](https://www.facebook.com/profile.php?id=61564629272818)，讓我們帶你一起衝刺SEO！如果你有任何問題，也歡迎在下方留言，我們都很樂意為你解答。
