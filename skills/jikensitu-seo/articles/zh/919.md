# nofollow 是什麼？rel 屬性寫法、使用時機與 sponsored、ugc 差異

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-nofollow/) · 2026-12-07 UTC · [主題參考](../../references/links.md)

合作夥伴丟來一句「這篇業配連結要加 nofollow」，你打開文章編輯器準備動手，卻發現連結設定裡還有 sponsored、ugc 可以選，SEO 外掛也有一個 noindex 開關，不知道該勾哪一個。己見室小編把 rel 屬性的寫法、三種連結值各自適用的情境，以及它們和 noindex 的差別整理在一起。讀完後，你能判斷業配、留言和一般引用連結各自該怎麼標記，也會知道 Google 目前只把這些屬性當作參考提示，所以不能拿它們來控制索引或保留權重。

## nofollow 是什麼？

nofollow 是寫在連結 rel 屬性裡的一個值，用來告訴搜尋引擎：網站不為這個目標網址背書，也不希望把排名功勞傳給它。它只影響搜尋引擎怎麼看待這條連結，使用者點擊後照樣能正常開啟頁面。它也不等於 noindex，因為 nofollow 處理的是單一連結，noindex 處理的是整個頁面要不要出現在搜尋結果。

沒有加任何 rel 值的一般連結，SEO 圈俗稱 dofollow，但 HTML 裡沒有 dofollow 這個屬性，不必特別標記。搜尋引擎可以沿著這類連結爬到目標頁，並把 PageRank (Google 用來評估連結價值的演算法之一) 傳過去。Google 對 nofollow 的定義是：你不希望 Google 把你的網站和目標頁面連在一起，也不希望 Google 從你的網站爬取該頁面。([Google 搜尋中心：說明外連連結的用途](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links))

### nofollow 的起源

nofollow 在 2005 年推出，主要是為了對付部落格留言區的垃圾連結。當時有人大量留言並夾帶連結，想藉別人網站的權重提高自己的排名。Google 與 MSN Search、Yahoo! 等主要搜尋引擎共同支持這個屬性，部落格平台也開始自動替使用者留言裡的連結加上 nofollow。([eWeek：搜尋引擎與部落格平台聯手對抗垃圾留言](https://www.eweek.com/enterprise-apps/search-engines-bloggers-team-to-fight-spam/)、[Google 搜尋中心部落格：Evolving “nofollow”](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify))

## nofollow 怎麼設定？HTML 寫法與 CMS 設定

手寫 HTML 時，把 rel 屬性加在 `<a>` 標籤裡，屬性值記得用半形引號：

```
<a href="https://example.com" rel="nofollow">Example Link</a>
```

- `<a>`：超連結標籤，rel 屬性必須寫在這個標籤內，寫在 `<p>` 或其他外層標籤上不會作用。
- `href="https://example.com"`：連結實際指向的網址。
- `rel="nofollow"`：告訴搜尋引擎不為這條連結背書。業配可換成 `rel="sponsored"`，留言可換成 `rel="ugc"`。

從 Word 或 Google Docs 複製程式碼時，直引號可能被自動換成彎引號 `”`。HTML 不會把彎引號視為屬性值的分隔符號，瀏覽器因此可能讀不到有效的 `nofollow` 值。貼進編輯器後，切換到 HTML 檢視確認引號是半形 `"`。

用 WordPress 區塊編輯器時，不必手改程式碼：

1. 選取要加連結的文字，點選工具列的連結按鈕並貼上網址。
2. 展開連結選項中的「進階」(Advanced)，開啟「標示為 nofollow」(Mark as nofollow)。
3. 按鈕區塊和導覽區塊的連結設定不太一樣：按鈕要在側欄「進階」(Advanced) 的「連結關聯」(Link relation) 欄位輸入，導覽連結則在側欄的「內容」分頁找到「Rel 屬性」(Rel attributes)，依連結性質輸入 `nofollow`、`sponsored` 或 `ugc`。([WordPress：Buttons block](https://wordpress.org/documentation/article/buttons-block/)、[Navigation block](https://wordpress.org/documentation/article/navigation-block/))

安裝 Yoast SEO 這類外掛後，連結設定裡還會多出 sponsored 等選項 (勾選 sponsored 會同時加上 sponsored 與 nofollow)，但 Yoast 說明這些設定只在區塊編輯器提供，傳統編輯器裡沒有。其他 CMS 也大多會在連結對話框或 SEO 外掛中提供同類勾選項；找不到時，改用 HTML 模式直接加入 rel 屬性。([WordPress：Link control](https://wordpress.org/documentation/article/link-editing/)、[Yoast：What link settings should I use?](https://yoast.com/help/which-link-settings-should-i-use/))

## 什麼時候該用 nofollow？

只要你不想為某條連結背書，就可以加上 nofollow。不過 Google 對常見情境另有更明確的 rel 值，可以照下面三種情境判斷：

1. 廣告或贊助連結：業配文、聯盟行銷、付費曝光的連結，優先用 `rel="sponsored"`。網站上已經標成 nofollow 的舊業配連結也可以接受，不一定要全部改寫。
2. 使用者產生的內容：留言區、討論區、會員投稿裡的連結，優先用 `rel="ugc"`。長期貢獻高品質內容的作者，可以考慮替他們的連結拿掉 ugc。
3. 你不想背書的外部網站：例如舉負面案例、或連到可信度難以確認的頁面，這類連結不屬於付費也不是使用者內容，就用 nofollow。

Google 的建議是把 nofollow 當作其他值都不適用時的選項。([Google 搜尋中心：說明外連連結的用途](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links))

## nofollow、sponsored、ugc、noindex 差異比較

這四個值都在告訴搜尋引擎怎麼看待你的內容，差別在於作用的對象與標記的原因。前三個寫在連結的 rel 屬性裡，noindex 則透過頁面的 robots meta 標籤或 HTTP 標頭設定，作用於整個頁面。

| 項目 | nofollow | sponsored | ugc | noindex |
| --- | --- | --- | --- | --- |
| 定義 | 不為這條連結背書 | 標示廣告、贊助或付費連結 | 標示使用者產生內容中的連結 | 要求搜尋引擎不要收錄此頁 |
| 比喻 | 「我有個朋友，你不用認識」 | 「我有個朋友，是花錢認識的」 | 「我有個朋友，是別人介紹的」 | 「我有個朋友，你不要認識他」 |
| 對 Google 的提示 | 不希望網站和目標頁產生關聯，也不希望從本站爬取目標頁 | 這是付費或贊助關係，不應視為自然推薦 | 連結由使用者發布，網站未逐一背書 | 頁面不出現在搜尋結果 (Google 需能爬到頁面才讀得到這條規則) |
| 寫法 | `rel="nofollow"` | `rel="sponsored"` | `rel="ugc"` | `<meta name="robots" content="noindex">` |
| 適用時機 | 其他值都不適用、但不想背書的外部連結 | 業配、廣告、聯盟行銷連結 | 留言、討論區、會員投稿 | 感謝頁、站內搜尋結果頁等不希望被收錄的頁面 |

同一個連結可以使用多個 rel 值。依 [HTML 標準](https://html.spec.whatwg.org/multipage/links.html#links-created-by-a-and-area-elements)，用空格分隔，例如 `rel="nofollow ugc"`。Google 搜尋也能辨識逗號寫法。([Google 搜尋中心：說明外連連結的用途](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)) Google 在 2019 年推出 sponsored 和 ugc 時說明，同時加上 nofollow 可以讓尚未支援新屬性的搜尋服務也看懂這條連結的性質。([Google 搜尋中心部落格：Evolving “nofollow”](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify))

## 怎麼檢查網頁連結有沒有 nofollow？

只檢查單一頁面的少數連結時，用瀏覽器內建工具最快。在 Chrome 對連結按右鍵，選「檢查」(Inspect)，開發者工具會跳到對應的 `<a>` 標籤，看 rel 屬性裡有沒有 `nofollow`、`sponsored` 或 `ugc`；沒有這三種值就是未使用這三種 SEO 標記的一般連結，即使 rel 裡還有其他設定，例如 `noopener`。

需要常常瀏覽頁面或檢查合作網站時，可以安裝會標示 nofollow 連結的瀏覽器擴充功能。開啟後，頁面上帶 nofollow 的連結會以外框或顏色標出，不必一條一條點開檢查。

要盤點全站時，例如網站改版後想確認業配連結都標了 sponsored、內部連結沒有誤加 nofollow，就改用 Screaming Frog 這類 SEO 爬蟲工具。擷取完成後，從「Bulk Export > Links > All Outlinks」匯出資料，依來源頁面和 Rel 欄篩選 `nofollow`、`sponsored` 或 `ugc`，檢查有沒有標錯的連結。([Screaming Frog：Outlinks](https://www.screamingfrog.co.uk/seo-spider/user-guide/tabs/#outlinks))

## nofollow 會影響 SEO 嗎？

加了 nofollow 的連結通常不會把排名功勞傳給目標頁，所以業配和留言連結加上正確的 rel 值，可以避免網站被認為在操縱連結。不過，有人會想靠 nofollow 保留權重，也就是在部分連結加 nofollow，讓權重集中到其他頁面，這招行不通。Matt Cutts 在 2009 年曾舉例，計算連結可分配的 PageRank 時，nofollow 連結仍會計入分母，因此標記這些連結不會把那一份權重轉給其他連結。([Matt Cutts：PageRank sculpting](https://www.mattcutts.com/blog/pagerank-sculpting/))

內部連結不建議加 nofollow。對希望搜尋引擎發現的站內頁面，保留一般連結，讓 Google 有清楚的路徑可循。如果是會員登入頁、購物車這類不想被爬取的站內頁面，Google 建議用 robots.txt 的 disallow 規則阻止抓取，不要在站內連結加 nofollow。公開頁面要排除在搜尋結果之外時，則允許爬取並使用 noindex；若頁面包含私人內容，應使用[登入或密碼保護](https://developers.google.com/search/docs/crawling-indexing/robots/intro)。([Google 搜尋中心：說明外連連結的用途](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links))

## Google 怎麼看 nofollow？

Google 在 2019 年 9 月宣布，把 nofollow、sponsored、ugc 都當成提示 (hint)，用來判斷哪些連結要納入或排除，不再當成一定要遵守的指令；在爬取與索引上，nofollow 自 2020 年 3 月 1 日起也改為提示。Google 的說明是，連結裡的錨點文字等資訊可以幫助理解目標頁，也能用來辨識不自然的連結模式，所以 Google 會保留自行判斷的空間。Google 也提醒，原本只靠 nofollow 阻止頁面被收錄的網站，應改用更可靠的封鎖方式，因為目標頁仍可能透過 Sitemap 或其他網站的連結被 Google 爬到並收錄。([Google 搜尋中心部落格：Evolving “nofollow”](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify))

多個值並存是為了讓連結的性質更明確，例如 `rel="nofollow sponsored"` 同時告訴搜尋引擎「不背書」和「這是付費連結」，但它仍然只是提示。疊加 rel 值並不能讓搜尋引擎完全忽略這條連結。

## nofollow 常見錯誤

以下兩個錯誤最常見，而且都會直接影響頁面收錄或站內連結的效果。

### 用 nofollow 擋索引

有人想讓某個頁面不出現在 Google，就在指向它的連結加上 nofollow。但 nofollow 只作用於那一條連結，只要頁面還有其他連結或列在 Sitemap 裡，Google 一樣能找到並收錄它。要讓頁面不被收錄，應在該頁面加上 noindex，而且不能同時用 robots.txt 封鎖該頁的爬取，否則 Google 讀不到 noindex 規則。([Google 搜尋中心：說明外連連結的用途](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links))

### 所有外部連結都加 nofollow

外部連結要不要加 nofollow，依連結的性質判斷。引用政府資料、官方文件、研究報告或可信媒體時，這些連結本來就是你願意推薦給讀者的資料，用一般連結即可。需要調整 rel 值的只有付費連結 (sponsored)、使用者發布的連結 (ugc)，以及你不想背書的連結 (nofollow)。一律加上 nofollow 也不會把權重留在網站內，只會讓搜尋引擎看不出你對外推薦了哪些可信來源。

## 延伸閱讀

- [robots.txt是什麼?應用情境與建置教學，讓搜尋引擎聽你的話！](https://jikensitu.com/seo-knowledge/robotstxt-introduction/)
- [什麼是Canonical？運用標準網址解決重複分頁!](https://jikensitu.com/seo-knowledge/how_to_use_canonical/)
- [SEO是什麼？2026 SEO優化指南，6大排名因素與優化4步驟懶人包](https://jikensitu.com/seo-knowledge/what-is-seo/)

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Google 搜尋中心：說明外連連結的用途](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Google 搜尋中心部落格：Evolving “nofollow”](https://developers.google.com/search/blog/2019/09/evolving-nofollow-new-ways-to-identify)
- [eWeek：搜尋引擎與部落格平台聯手對抗垃圾留言](https://www.eweek.com/enterprise-apps/search-engines-bloggers-team-to-fight-spam/)
- WordPress 文件：[Link control](https://wordpress.org/documentation/article/link-editing/)、[Buttons block](https://wordpress.org/documentation/article/buttons-block/)
- [Yoast：What link settings should I use?](https://yoast.com/help/which-link-settings-should-i-use/)
- [Matt Cutts：PageRank sculpting](https://www.mattcutts.com/blog/pagerank-sculpting/)
