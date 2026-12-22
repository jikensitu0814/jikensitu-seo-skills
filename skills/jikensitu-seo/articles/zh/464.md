# Sitemap是什麼？免費開源Sitemap產生器完成網站地圖！

[己見室原文](https://jikensitu.com/seo-knowledge/how_to_generate_sitemap/) · 2026-12-18 UTC · [主題參考](../../references/technical.md)

想找 Sitemap 產生器，可以先從網站的架設方式判斷起手式。使用 WordPress 等 CMS 或網路開店平台時，系統通常已內建 Sitemap 功能，或能透過 Yoast 這類外掛自動產生並隨內容更新，這時要做的是找出現有的 Sitemap 網址並沿用。自行架設、沒有自動產生功能的網站，才需要用工具做出 XML 檔。例如在 XML Sitemaps Generator 輸入網址，它會模擬爬蟲掃描全站並產出 XML 型 Sitemap，免費版可爬取 500 個網址。網址更多時，也可以改用己見室以 Python 與 Google Colab 做成的爬取工具，產出後再上傳到網站後台。

不論走哪一條路，完成後都先在瀏覽器直接開啟 Sitemap 網址，確認檔案能正常讀取，再到 Google Search Console 的「Sitemap」報告提交，並查看是否回報錯誤。提交能讓 Google 知道網站地圖的位置，頁面是否收錄仍要另外檢查。先了解 Sitemap 對爬蟲的作用，後面挑選工具與決定要放哪些網址時會更有方向。

## Sitemap是什麼?對爬蟲有幫助嗎

我們在[為何網站沒出現在Google搜尋結果?](https://jikensitu.com/seo-knowledge/why_website_not_in_serp/)以及[如何優化網站連結效益？](https://jikensitu.com/seo-knowledge/link_optimize/)提到Google索引網站的流程之一，是需要爬蟲可以藉由網站內的<a href=””>連結，才可以發現頁面並檢索。這是爬蟲主要的爬取手段沒錯，但如果要推薦對爬蟲更友善的做法，在一個頁面中一口氣提供所有的網址，換作是人的角度來看，也會是非常方便的做法吧！

Sitemap 集中列出你希望搜尋引擎找到的網址，能幫助爬蟲**發現站內連結尚未涵蓋的頁面**。要讓讀者也找得到這些頁面，還要**從相關文章補上內部連結**。你可以參考[Google官方資訊](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview?hl=zh-tw)，依網站規模與內部連結情況評估是否需要 Sitemap。

## Sitemap可相容那些格式？

Sitemap主要以三種格式存在，分別是”XML”、”RSS、mRSS”、”txt”。然而事實上我們不太需要太深入思考我們需要裡用哪一種格式，除了極少數會自行將網址羅列出來，以”txt”方式成呈現，絕大部分的外掛、線上產出程式會以”XML”的形式產出。

我們唯一需要留意的，則是有沒有正確上傳至網站後台，以及提交至Google Search Console後有沒有被回報錯誤即可。

## Sitemap裡面寫了什麼？

常見的Sitemap中基本上都只會有頁面網址而已，然而事實上Google也還可以擷取更多不同種的網址，企業可根據自身需求加裝以下類型的sitemap。

### ◆ 影片Sitemap

為了對應短影片及YouTube的興盛，Google針對網站內嵌入的影片做了加強，在Sitemap中增加<video:title> “影片名稱”、<video:content_loc>”影片鑲嵌的網址”等必要資訊，爬蟲除了在一般頁面中尋找影片時，也可以從Sitemap中尋找到哪個頁面含有特定影片。

然而這項功能需要的資料較多，建置上比較麻煩，目前除了myvideo這類的影音平台之外，幾乎沒有看到哪間企業為了幾個影片，而花心力另外新增資料。

### ◆ 圖片Sitemap

圖片Sitemap則非常適合各企建置，尤其是圖片、商品眾多的網站特別適合，只需要在Sitemap中新增<image:loc>”圖片網址”便可以完成。  
另外，如果你的網站是CSR(客戶端渲染)或是利用Javascript渲染網站內容，建立圖片Sitemap也可以幫助Google了解你的頁面中含有那些圖片

★TIP：所謂的「CSR(客戶端渲染)或是利用Javascript渲染網站」，也就是關閉瀏覽器的Javascript功能時，網站內容無法正常出現的網站。Google雖然聲明仍然可以爬取頁面內容，但仍需要花費較多運算資源的關係，在SEO上仍然少部分缺點存在。

### ◆ 新聞Sitemap

如果你是新聞類型的網站，新聞Sitemap則應該可以幫助到你，在Sitemap中新增<news:news>專屬標記，則可以讓Google知道頁面屬於最近的新聞。  
然而需要注意，Google特別聲明在新聞發佈的兩天後，需要在Sitemap移除該網址，因此對於系統建置上會有更高的要求。

## 如何產出Sitemap

### ◆ XML Sitemaps Generator

XML Sitemaps Generator可以說是最耳熟能詳的Sitemap建置工具，只需要在頁面中輸入網址，該工具則會派一個爬蟲，模擬Google爬取你的網站並生成一個XML型Sitemap。  
然而該工具在免費版中僅能爬取500個網址，因此對於更大型的網站則需要付費或另尋其他方法。

工具連結：<https://www.xml-sitemaps.com/>

### ◆ 安裝CMS、電商平台可相容外掛

如果你是利用市面上有名的網路開店平台，通常都會內建Sitemap產生器，或是另外開啟外掛即可。而如果你是使用CMS內容管理系統，例如Wordpress則建議可以下載Yoast等等的外掛，除了生產Sitemap之外，自動更新也減去你的大半工作時間。

### ◆ 利用Python爬蟲產生 By已見室

作為一個研究員，把手邊的木棒組成一個小工具也是合情合理的！

己見室利用python的模組及Google colab的特性，成功做出可以在線上爬取全站的連結並產出XML型sitemap。各位只需要修改紅框內的網址，並點擊上圖的播放按鈕變可成功運行。

詳細操作步驟及注意須知，請見[【python與SEO】Scrapy模組應用，簡易生成Sitemap](https://jikensitu.com/python_tool/generate_sitemap_by_python/)

## 提交Sitemap至Google Search Console

產出 Sitemap 並上傳到網站之後，可以依照下面的順序提交到 Google Search Console，讓 Google 知道網站的 Sitemap 放在哪裡。Sitemap 的作用是協助 Google 探索網址，提交成功代表 Google 讀得到這份清單，個別頁面有沒有被編入索引，還要另外用網址檢查確認。

延伸閱讀｜[Search Console 網站驗證](https://jikensitu.com/seo-knowledge/gsc-verification/)

1. **先開 Sitemap 網址確認可讀。** 上傳後在瀏覽器直接開啟完整網址，例如 `https://你的網域/sitemap.xml`，確認畫面顯示的是 XML 內容，沒有出現 404、登入頁或被轉到其他網址。如果是指向多份子地圖的 Sitemap 索引檔，再點開其中一份子地圖，確認它也能正常讀取。
2. **到對應的 Search Console 資源提交。** 登入 Google Search Console，切換到這個網站的資源，確認 Sitemap 所在的網域與 http/https 都屬於目前資源的範圍。接著在左側選單點選「Sitemap」報表，輸入剛才確認過的 Sitemap 網址並提交。
3. **狀態顯示成功時，用網址檢查查單頁。** 成功表示 Google 已擷取這份 Sitemap，報表也會列出最近一次讀取的時間。想知道某個重要頁面是否已被編入索引，在 Search Console 上方的「網址檢查」輸入該頁網址，查看它的索引狀態。
4. **顯示無法擷取時，先核對網址和資源。** 對照提交的網址與步驟 1 實際開啟的網址，逐一比對拼寫、http/https、www 與網域是否一致，再確認目前選的 Search Console 資源涵蓋這個 Sitemap 位置。修正後重新提交，回到「Sitemap」報表追蹤狀態。

[Google 的 Sitemap 建置與提交說明](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap?hl=zh-tw)

看完了這麼多，我想你對網站連結優化已經有了一定的了解，如果喜歡我的文章，或是未來想要了解更多關於SEO的消息，請關注我的網站，我會努力將各種知識分享給各位:)

延伸閱讀：[テクニカルSEOとは？コンテンツSEOとの違いや施策を解説](https://owned.co.jp/column/seo/technical-seo/)

[forminator_form id=”450″]
