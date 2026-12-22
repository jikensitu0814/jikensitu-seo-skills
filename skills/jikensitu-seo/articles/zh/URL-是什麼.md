# URL 是什麼？網址的組成、與網域的差別及 SEO 友善網址寫法

[己見室原文](https://jikensitu.com/seo-knowledge/what-is-url/) · 2026-12-17 UTC · [主題參考](../../references/technical.md)

要把商品頁貼給客戶時，你可能會在網址列看到一長串字。這時常見的問題是：該複製到哪一段？後面的 `?` 和 `#` 可以刪掉嗎？網址和網域又差在哪？看懂 URL 的結構後，就能分辨哪一段是網站名稱、哪一段指向頁面，哪一段只是追蹤參數或頁內位置。己見室小編也整理了網站建置時替網址命名的原則，讓網址容易閱讀、分享，也方便搜尋引擎理解頁面。

## URL 是什麼？

URL 是 Uniform Resource Locator 的縮寫，中文譯為「統一資源定位器」，也就是一般說的網址。它就像網路上的地址，瀏覽器靠它找到某個網頁、圖片或檔案放在哪台伺服器，以及要用什麼方式連過去([MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL))。

網址和網域常被混著說，但兩者涵蓋的範圍不同。以 `https://www.example.com/blog/post` 為例，完整的一串是網址，`www.example.com` 是網域，用來指出要連到哪個網站的伺服器([MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL))。網域只是網址的一部分，代表網站本身；同一個網域底下會有很多網址，各自靠 `/blog/post` 這類路徑指向不同頁面。超連結則是頁面上可以點擊的文字或圖片，點擊時會前往連結所指定的網址。三者在寫文章、設定網站與檢查 SEO 數據時都會碰到，可以對照下表，依「指的是什麼」分辨名稱，再看「什麼時候用到」找到對應的工作情境：

| 名稱 | 指的是什麼 | 範例 | 什麼時候用到 |
| --- | --- | --- | --- |
| 網址(URL) | 指向某個頁面、圖片或檔案的完整位址，包含協定、網域與路徑 | `https://www.example.com/blog/post` | 分享特定頁面、用 Google Search Console 檢查單頁的索引狀態、設定網址轉址 |
| 網域 | 網址中代表網站本身的部分，指出要連到哪台伺服器 | `www.example.com` | 註冊網站名稱、在 Google Search Console 新增網站資源、網站搬家更換網域 |
| 超連結 | 頁面上可點擊的文字或圖片，點擊後前往指定的網址 | `<a href="https://www.example.com/blog/post">閱讀 SEO 入門文章</a>`，畫面上顯示的錨文字是「閱讀 SEO 入門文章」 | 撰寫內文時安排內部連結、規劃其他網站連回的外部連結、檢查錨文字是否清楚描述目標頁面 |

## URL 由哪些部分組成？

以 `https://www.example.com/blog/post?id=10#top` 為例，一個網址可以拆成五個部分：

| 網址結構 | 範例 | 用途 |
| --- | --- | --- |
| 協定 | https | 決定瀏覽器用什麼方式連線 |
| 網域名稱 | www.example.com | 指向網站所在的伺服器 |
| 路徑 | /blog/post | 指向網站裡的某個頁面或檔案 |
| 查詢參數 | ?id=10 | 傳給伺服器的額外條件，例如商品編號、篩選或追蹤來源 |
| 錨點 | #top | 跳到同一頁的特定位置，不會送到伺服器 |

複製網址分享給別人時，協定、網域與路徑通常要完整保留。查詢參數要看用途，如果它決定顯示哪一個商品就必須保留，如果只是 `utm_source` 這類追蹤來源，刪掉後頁面通常不受影響。錨點只影響開啟後停在頁面哪個位置。

### 協定(https)

協定是瀏覽器和伺服器之間的連線方式，寫在網址最前面，後面接 `://`。常見的協定有：

- **HTTP(HyperText Transfer Protocol)**：網頁傳輸的基礎協定，傳輸過程不加密，資料在中途有被攔截或竄改的風險。
- **HTTPS(HyperText Transfer Protocol Secure)**：加密版的 HTTP，資料在傳輸時會先加密，可以保護帳號密碼、付款資訊等內容。現在多數瀏覽器會把 HTTP 網站標示為不安全，網站建置時建議全站使用 HTTPS。
- **FTP(File Transfer Protocol)**：檔案傳輸協定，用來把檔案上傳到伺服器，或從伺服器下載檔案，多半是網站管理或工程人員在使用。

### 網域名稱

網域名稱用來指向網站的主機，讓瀏覽器知道要連到哪個網站。以 `www.example.com` 為例，網域從右到左依序是頂級網域、第二級網域和子網域：

| 結構 | 範例 |
| --- | --- |
| 子網域 | www |
| 第二級網域 | example |
| 頂級網域 | com |

- **子網域**：用來區分網站的不同功能或站點，例如 `blog.example.com`、`shop.example.com`。
- **第二級網域**：通常是網站或品牌名稱，也是讀者辨認網站最主要的部分。
- **頂級網域**：網域系統中的最高層級，常見的有 `.com`、`.org`、`.net`。`.gov` 限符合資格的美國政府機構註冊，`.org` 開放一般人註冊。`.tw`、`.jp` 則分別是臺灣與日本的國碼頂級網域。([.gov 註冊資格](https://get.gov/domains/eligibility/) · [IANA 頂級網域資料庫](https://www.iana.org/domains/root/db))

### 路徑、查詢參數與錨點

路徑接在網域後面，以 `/` 分層，指向網站內的頁面或檔案，可以把它想成資料夾與子資料夾。例如 `/blog/post` 表示 blog 分類下的 post 頁面。現在多數網站的路徑由系統產生，不一定對應伺服器上真實的資料夾，所以網址結尾常常不會出現 `.html` 這類副檔名。

Slug 是路徑的最後一段，用來識別單一頁面，例如 `/blog/what-is-url` 裡的 `what-is-url`。WordPress 等 CMS 可以在文章編輯頁直接修改 Slug。Google 建議盡量用讀者看得懂的字詞取代長串 ID，字詞之間用連字號 `-` 分隔，因為連字號能清楚標出字詞邊界，所以建議避免使用底線 `_`。中文等非 ASCII 字元放進網址時會經過百分比編碼([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/url-structure))。文章上線後再修改 Slug 會產生新網址，舊網址要設定 301 轉址，讓舊連結的讀者與搜尋引擎都能抵達新頁面。

查詢參數從 `?` 開始，以「名稱=值」的形式傳資料給伺服器，多個參數用 `&` 連接，例如 `?color=red&size=m` 代表篩選紅色、M 號的商品。錨點從 `#` 開始，指向同一頁裡的某個位置，例如 `#faq` 打開後會直接捲到常見問題區塊，錨點本身不會送到伺服器([MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL))。

延伸閱讀｜[UTM 追蹤參數與 GA4 報表用法](https://jikensitu.com/seo-knowledge/how_to_use_utm/)

## 絕對 URL 和相對 URL 差在哪？

絕對 URL 寫出協定、網域和路徑，例如 `https://www.example.com/blog/post`，不管放在哪裡都能找到同一個頁面。相對 URL 省略協定、網域等資訊，由瀏覽器依基準網址補齊。例如 `/blog/post` 會從網站根目錄解析，`post` 則從目前頁面所在的目錄解析。([MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL))

這兩種寫法在網站建置時各有適合的地方：

| 情境 | 適合的寫法 | 原因 |
| --- | --- | --- |
| 站內連結、圖片引用 | 相對 URL 或絕對 URL 皆可 | 相對 URL 較短，換網域時不必逐一修改 |
| 連到其他網站 | 絕對 URL | 沒有網域就無法指向別的網站 |
| canonical 標籤 | 絕對 URL | Google 建議在 `rel="canonical"` 使用包含協定與網域的絕對網址([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)) |
| XML Sitemap | 絕對 URL | Sitemap 要列出包含協定與網域的完整網址，Google 會嘗試依照清單內指定的完整網址抓取([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)) |

搬站或改網域時最容易看出差異。站內連結和圖片若寫成相對 URL，搬到新網域後會自動接上新網域。若寫死成舊網域的絕對 URL，每個點擊都會先連回舊網站，舊網站關閉或 301 轉址沒設好時，就會出現破圖或 404。實務上搬站前可以先用爬蟲工具掃一次全站，列出仍寫著舊網域的連結與圖片，再批次替換。

## SEO 友善的網址怎麼寫？

網址會顯示在搜尋結果上，也會跟著連結被分享到社群、通訊軟體與其他網站。清楚的網址讓使用者點擊前就大致知道頁面內容，也幫助搜尋引擎理解頁面主題。Google 建議網址使用簡單、具描述性的單字，避免冗長的 ID 編號([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/url-structure))。設計網址時可以掌握以下六個原則。

延伸閱讀｜[URL Slug 命名與改網址的檢查流程](https://jikensitu.com/seo-knowledge/url-slug-optimization/)

### 保持簡潔

路徑層數越少、字串越短，網址越容易閱讀、記憶和分享。例如 `/blog/what-is-url` 比 `/category/2024/05/article/seo/what-is-url-structure-guide` 更好辨認，貼到訊息或文件裡也不容易被截斷。

### 刪除多餘的字

和保持簡潔的概念相同，網址中與內容無關的字可以拿掉，例如助詞、重複的分類名、自動產生的流水號，或使用者看不懂的數字。網址越少不必要的部分，複雜度越低。

### 使用小寫字母

Google 會區分網址路徑的大小寫，部分伺服器也會把 `/Apple` 和 `/apple` 當成兩個頁面。同一份內容就可能出現兩個網址，形成重複頁面([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/url-structure))。為新頁面統一使用小寫路徑，可以減少這類問題，也避免使用者手動輸入時打錯。

### 用連字號分隔單字

Google 建議英文單字之間用連字號 `-` 分隔，讓使用者和搜尋引擎更容易辨認字詞的邊界([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/url-structure))。例如 `/apple-store` 比 `/applestore` 好讀，也比底線寫法 `/apple_store` 更符合建議。

### 使用描述性的詞語

網址最好讓人一看就知道頁面在講什麼。可以用頁面的主要主題、產品或服務名稱命名，讓網址成為頁面內容的簡化版。例如介紹 URL 的文章用 `/what-is-url`，比 `/post?id=1032` 更能傳達頁面主題。

### 網址保留字元與中文網址的編碼

`&`、`?`、`#`、`=` 在網址中各有用途，`?` 開始查詢參數、`&` 連接參數、`#` 代表錨點。若把它們放進頁面名稱，瀏覽器和伺服器可能讀錯網址。空格同樣容易造成問題，用連字號取代即可。

中文網址在瀏覽器網址列看起來正常，但複製貼到其他地方時，中文字可能會顯示為百分比編碼字串。例如「網址」兩個字會變成 `%E7%B6%B2%E5%9D%80`，整串連結會變長。Google 建議在連結中把非 ASCII 字元寫成百分比編碼，命名時可搭配讀者熟悉的語言或其音譯([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/url-structure))。如果連結經常貼到訊息、文件或社群，可以用短一些的英文單字、拼音或意譯作為頁面名稱(slug)，方便讀者辨認。

## 怎麼取得網頁或圖片的 URL？

不同裝置複製網址的方式略有不同：

- **電腦版網頁**：點一下瀏覽器上方的網址列，整串網址會被全選，按 `Ctrl + C`(Mac 為 `Command + C`)複製即可。
- **手機瀏覽器**：點瀏覽器的分享按鈕，選擇複製連結；或長按網址列，選擇複製。
- **電腦版圖片**：在圖片上按右鍵，選擇「複製圖片網址」(Chrome 的 Copy image address)，得到的是圖片檔本身的 URL。
- **手機圖片**：長按圖片，在選單中選擇複製圖片網址或連結。如果選單只有儲存或拷貝圖片，複製到的是圖片檔案，可以改選在新分頁開啟圖片，再從網址列複製圖片網址。

複製網頁網址後，可以對照前面的結構表，確認 `?` 後面的參數是不是頁面內容需要的，再決定要不要刪除，分享出去的連結會更乾淨。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [MDN：What is a URL?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_URL)
- [Google Search Central：網址結構最佳做法](https://developers.google.com/search/docs/crawling-indexing/url-structure)
- [Google Search Central：合併重複網址(canonical)](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google Search Central：建立並提交 Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [.gov 註冊資格](https://get.gov/domains/eligibility/) · [IANA 頂級網域資料庫](https://www.iana.org/domains/root/db)
