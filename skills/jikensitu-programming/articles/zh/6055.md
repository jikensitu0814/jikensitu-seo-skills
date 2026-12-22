# padding中文是什麼？看懂內距、Margin 差異與 CSS 設定

[己見室原文](https://jikensitu.com/seo-knowledge/css-padding/) · 2026-12-07 UTC · [主題參考](../../references/frontend.md)

在開發者工具或頁面編輯器的樣式面板看到 Padding，旁邊有四個數字欄位，卻不知道該填哪一格、填多少？padding 的中文翻譯會跟著領域改變，例如資料處理裡常譯成「填充」。在網頁 CSS 裡，它指的是元素的「內距」，也有人寫成「內邊距」，負責控制內容和元素邊緣之間的留白。

接下來用一張文字卡片當例子，帶你找出空白在哪裡、看懂 padding 的寫法，最後處理加了內距後卡片突然變寬的問題。

## padding中文在 CSS 中代表哪一段空間？

簡單來說，padding 就是內容和邊框（border）之間的內部空間。卡片文字離卡片邊緣太近時，要調整的通常就是它。padding 長在元素內部；採用預設背景裁切設定時，元素的背景色會一路鋪到 padding 範圍。margin 則是邊框外面的空間，不會帶著元素的背景（[MDN：padding](https://developer.mozilla.org/en-US/docs/Web/CSS/padding)）。

CSS 盒模型由內到外分成四層，用一張白底文字卡片來對照；下表採用預設的 `background-clip: border-box`，背景會鋪在邊框下方。若改成 `content-box`，背景就只留在內容區（[W3C：CSS Box Model](https://www.w3.org/TR/css-box-3/)、[MDN：background-clip](https://developer.mozilla.org/en-US/docs/Web/CSS/background-clip)）：

| 層級 | 位置 | 在文字卡片上的用途 | 會不會顯示元素背景 |
| --- | --- | --- | --- |
| content | 最內層，放文字、圖片 | 卡片標題與內文本身 | 會 |
| padding（內距） | content 與 border 之間 | 讓文字不要貼著卡片邊緣 | 會 |
| border（邊框） | padding 外圍 | 卡片的框線，可以設成 0 | 背景鋪在邊框下方；不透明邊框會遮住背景 |
| margin（外距） | border 外面 | 拉開這張卡片和其他元件的距離 | 不會，是透明的 |

很多卡片沒有畫框線，但內距一樣存在。沒有 border 且使用預設背景裁切設定時，背景色的邊緣就是卡片的視覺邊界，padding 照樣決定文字離這條邊界多遠。所以就算設計稿上看不到框線，文字太貼邊時還是改 padding。

## padding 的數值怎麼寫才不會弄錯方向？

padding 簡寫最容易出錯的是方向。先記住一個原則：值的數量決定套用方式，四個值時從上方開始順時針排列。下面都用同一張卡片 `.card` 示範，數字刻意取好算的整數。

### 用一到四個值設定上下左右

`padding` 是簡寫屬性，可以填一到四個值，對應方式如下（[MDN：padding](https://developer.mozilla.org/en-US/docs/Web/CSS/padding)）：

| 寫法 | 值的數量 | 對應方式 | 卡片實際內距 |
| --- | --- | --- | --- |
| `padding: 16px;` | 1 個 | 四邊相同 | 上右下左都是 16px |
| `padding: 16px 24px;` | 2 個 | 上下｜左右 | 上下 16px，左右 24px |
| `padding: 8px 24px 16px;` | 3 個 | 上｜左右｜下 | 上 8px，左右 24px，下 16px |
| `padding: 8px 16px 24px 32px;` | 4 個 | 上｜右｜下｜左（順時針） | 上 8、右 16、下 24、左 32 |

拿四個值的寫法逐邊拆開：

“`css
.card {
padding: 8px 16px 24px 32px;
/ 上 8px：內容區到上邊框內緣的內距
右 16px：內容區到右邊框內緣的內距
下 24px：內容區到下邊框內緣的內距
左 32px：內容區到左邊框內緣的內距 /
}`“

記不住順序時，從 12 點鐘方向開始順時針轉一圈：上、右、下、左。三個值的寫法裡，中間那個值同時管左右兩邊。

只想改其中一邊，可以用單邊屬性 `padding-top`、`padding-right`、`padding-bottom`、`padding-left`。例如卡片左側要加一條色塊裝飾，文字需要多讓一點空間：

“`css
.card {
padding: 16px;
padding-left: 40px; / 只覆寫左邊，其他三邊維持 16px /
}`“

這裡要注意宣告順序。CSS 同一條規則裡，針對同一屬性的有效宣告，在 `!important` 優先性相同時，後寫的會蓋掉先寫的。上面先寫簡寫、再寫 `padding-left`，結果是左 40px、其他 16px。如果把順序反過來，後面的 `padding: 16px` 會把左邊也重設回 16px，單邊設定就像沒寫一樣（[MDN：CSS cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascade/Cascade)）。

### px、rem 與百分比怎麼選？

三種單位差在數值「跟著誰變」，可以依需求這樣選：

| 單位 | 參照對象 | 適合的需求 | 卡片範例 |
| --- | --- | --- | --- |
| px | 固定長度 | 間距要精準一致，不隨字級變化 | `padding: 16px;` |
| rem | 根元素（html）的字級 | 根元素字級變大時，留白跟著等比放大 | 根字級 16px 時，`padding: 1.5rem;` ＝ 24px |
| % | 包含區塊的行內方向尺寸 | 留白要隨容器寬度伸縮 | 容器寬 600px 時，`padding: 5%;` ＝ 30px |

px 最直覺，適合按鈕、標籤這類需要固定比例的小元件。rem 的好處是內距能跟著根元素字級縮放。若根字級沿用瀏覽器預設值或相對字級設定，使用者調大預設字級時，內距也能跟著放大；若 `html` 字級被固定為 px，則不一定如此。設定 padding 時，rem 以根元素字級計算，em 則以元素自身字級計算（[MDN：CSS values and units](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Values_and_units)）。

百分比最容易誤解。它不看元素自己的寬或高，參照的是包含區塊（containing block，通常是父層容器）在行內方向的尺寸；中文、英文這類水平書寫的網頁，行內方向就是寬度（[MDN：padding](https://developer.mozilla.org/en-US/docs/Web/CSS/padding)）。所以在水平書寫的前提下，卡片放在 600px 寬的容器裡，`padding-top: 5%` 算出來是 600 × 5% ＝ 30px，上下內距也是用父層寬度計算，跟卡片多高無關。

## 想調整留白，該改 Padding 還是 Margin？

判斷方式可以先問一個問題：這段空白要放在元素裡面，還是元素之間？

- **內容離自身邊緣太近**：例如卡片文字貼著卡片邊、按鈕文字貼著按鈕邊，改 padding。
- **兩個元件靠得太近**：例如兩張卡片幾乎黏在一起、標題和下方區塊擠在一起，改 margin（或父層的 gap）。

兩者在畫面上都是空白，用途卻不同。padding 屬於元素本身，在預設背景裁切設定下，背景色會延伸到那裡；margin 在元素外面，一律透明。給有底色的卡片加 padding，若外框尺寸沒有被固定，色塊可能變大；margin 主要調整元素外部的距離。若卡片使用 `width: auto` 填滿容器，增加左右 margin 也可能壓縮卡片寬度（[MDN：CSS 盒模型](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Box_model)）。

按鈕更明顯。對可互動且未被遮擋的按鈕，padding 算在可點擊範圍內；按鈕尺寸由內容撐開時，加大 padding 通常能增加點擊範圍。若已固定寬高並使用 `border-box`，增加 padding 可能只會壓縮內容區，這時還要一起調整寬高。margin 在按鈕外圍，不屬於按鈕本身的點擊區域。按鈕太小不好按時，可以先增加 padding，再確認實際外框尺寸。反過來，兩個按鈕靠太近容易誤觸時，該拉開的是兩者之間的 margin 或 gap。所有間距都用 padding 解決的話，背景範圍和點擊範圍都會跟著變，版面很快就會亂掉（[MDN：button 尺寸與間距](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button#size_and_proximity)、[MDN：box-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing)）。

### 先找出空白屬於哪個元素，再修改數值

實務上常見的狀況是：數值改了好幾輪，空白還是不對，原因出在一開始就改錯元素。己見室建議先用瀏覽器開發者工具找出空白屬於誰，再決定要改內距還是外距。

以 Chrome 為例，在元素上按右鍵選「檢查」，滑鼠移到 Elements 面板的節點上，頁面會用不同顏色標出各層：content 為藍色、padding 為綠色、margin 為橘色。Styles 分頁的 Box Model 圖也會列出每一邊的數值；若沒看到圖，可以點選 Styles 工具列的 Show sidebar 按鈕（[Chrome DevTools：檢查與修改 CSS](https://developer.chrome.com/docs/devtools/css)）。

| 情境 | 這時可以先檢查 | 通常改哪裡 |
| --- | --- | --- |
| 卡片文字貼邊 | 卡片元素的綠色 padding 範圍是否接近 0 | 卡片的 padding |
| 兩張卡片太近 | 卡片之間有沒有橘色 margin，或父層是否設定 gap | 卡片的 margin 或父層的 gap |
| 按鈕文字周圍太窄 | 按鈕元素本身（不是外層容器）的 padding | 按鈕的 padding |

一個常見的反例：只有一張卡片的文字貼邊，卻去改外層容器的 padding。父層內距一變大，裡面所有卡片、標題、按鈕都會一起往內縮，整組內容位移，貼邊的問題可能還在，因為貼邊的是卡片自己的內距。所以先在開發者工具確認綠色區塊屬於哪個元素，再對那個元素調值。

留白調得好可以改善閱讀體驗，但它只是頁面體驗的一部分，不會單靠內距數值決定搜尋排名（[Google Search Central：頁面體驗](https://developers.google.com/search/docs/appearance/page-experience)）。

## 加了 Padding 後，卡片為什麼變寬？

卡片明明設了 `width: 300px`，加了 padding 之後卻撐破容器，原因通常是 `box-sizing`。`box-sizing` 的 CSS 初始值是 `content-box`，`width` 只管內容區，padding 和 border 會再往外加；改成 `border-box` 後，`width` 會把 padding 和 border 一起算進去（[MDN：box-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing)）。

以一般區塊卡片、沒有其他樣式覆寫或 flex 縮減的情況，用同一組數字手算：

“`css
.card {
width: 300px;
padding: 16px 24px; / 左右各 24px /
border: 2px solid #ddd; / 左右各 2px /
}`“

| box-sizing | 外框實際寬度 | 內容區寬度 |
| --- | --- | --- |
| content-box（預設） | 300 + 24 × 2 + 2 × 2 ＝ 352px | 300px |
| border-box | 300px | 300 − 24 × 2 − 2 × 2 ＝ 248px |

同樣寫著 300px，預設情況下卡片實際占了 352px。只看 `width` 判斷元素占多少空間很容易誤判，要看開發者工具盒模型圖或 Computed 面板裡的實際尺寸。

這是第二個常見誤判：卡片撐破版面時，很多人第一反應是把 padding 縮小，結果文字又貼邊了。建議先檢查元素的 `box-sizing`，很多專案會在全域樣式統一設定：

“`css
, ::before, *::after {
box-sizing: border-box;
}`“

`border-box` 也有邊界。內容區最小只會縮到 0，不會變成負數（[MDN：box-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing)）。如果 `width: 40px` 卻設了左右各 24px 的 padding，光內距加起來就有 48px，元素實際還是會比 40px 寬。內容裡有不能斷行的長網址、固定寬度的圖片時，也可能照樣溢出。這時要回頭檢查寬度設定是否合理、內距是否過大，以及內容本身的斷行和尺寸。

## 常見問題

### Padding 可以設定負數嗎？

不行。padding 的值只接受零或正數，負值不符合語法（[MDN：padding](https://developer.mozilla.org/en-US/docs/Web/CSS/padding)）。寫成 `padding: -10px;` 時，瀏覽器會把這行宣告當作無效直接忽略，元素維持原本的內距，不會出現「負的內距」把內容往外推。

如果目的是讓內容靠近或重疊，先確認實際需要的是哪種布局：把原本的 padding 調小、改用 gap、調整對齊方式，或是用定位做重疊。margin 雖然可以設負值，但會改變元素之間的排列，可能讓元素蓋住旁邊的內容，不宜當成負 padding 的通用替代。

### 為什麼文字加了上下 Padding，行距看起來沒有變大？

這發生在維持 `display: inline` 的不可置換元素上，例如預設樣式下的 `span`、`strong`、`em`。它們的上下內距會讓背景色往上下延伸，但它們以 `line-height` 參與行框高度計算，上下 padding 不參與；整行高度還會受同一行其他元素及垂直對齊方式影響，所以上下行的距離不變，背景甚至可能蓋到相鄰的行（[W3C CSS 2.1：10.6.1 Inline, non-replaced elements](https://www.w3.org/TR/CSS21/visudet.html#inline-non-replaced)）。

想讓上下內距真的撐開空間，可以先檢查元素的 `display`，改成 `inline-block` 後上下 padding 就會占位；只想拉開行距的話，調整 `line-height`。這個規則只限不可置換的行內元素，維持區塊顯示的 `div`、`p`，以及 `img` 這類可置換元素不適用。

### 不會寫 CSS，也能調整 Padding 嗎？

可以。常見的視覺編輯器都有內距和外距欄位：

- **Elementor**：選取元素後進入 Advanced 分頁，在 Layout 區塊可以看到 Margin 和 Padding，單位可選 PX、EM、REM 或 %（[Elementor Help：Advanced tab](https://elementor.com/help/advanced-tab/)）。
- **Divi**：開啟元素設定，切到 Design 分頁的 Spacing 選項群組，裡面分成 Margin 和 Padding（[Divi 說明：Using Divi Spacing Options](https://help.elegantthemes.com/en/articles/8671186-using-divi-spacing-options)）。

調整時注意三件事。第一，Padding 是內距、Margin 是外距，別填錯欄位。第二，欄位旁的鎖鏈圖示會讓多個邊連動，要單獨改一邊時先解除連結。第三，桌機、平板、手機可以分開設定，在桌機改完記得切到手機預覽，確認小螢幕上的留白沒有過大或過窄（[Elementor：響應式尺寸控制](https://developers.elementor.com/docs/editor-controls/responsive-control.html)、[Divi：Spacing Options](https://help.elegantthemes.com/en/articles/8671186-using-divi-spacing-options)）。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [MDN：padding](https://developer.mozilla.org/en-US/docs/Web/CSS/padding)
- [W3C：CSS Box Model Module Level 3](https://www.w3.org/TR/css-box-3/)
- [MDN：background-clip](https://developer.mozilla.org/en-US/docs/Web/CSS/background-clip)
- [MDN：CSS cascade](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascade/Cascade)
- [MDN：CSS values and units](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Values_and_units)
- [MDN：CSS 盒模型](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Styling_basics/Box_model)
- [MDN：button 尺寸與間距](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button#size_and_proximity)
- [Chrome DevTools：檢查與修改 CSS](https://developer.chrome.com/docs/devtools/css)
- [Google Search Central：頁面體驗](https://developers.google.com/search/docs/appearance/page-experience)
- [MDN：box-sizing](https://developer.mozilla.org/en-US/docs/Web/CSS/box-sizing)
- [W3C：行內元素與行框計算](https://www.w3.org/TR/CSS21/visudet.html#inline-non-replaced)
- [Elementor：Advanced tab](https://elementor.com/help/advanced-tab/)
- [Divi：Spacing Options](https://help.elegantthemes.com/en/articles/8671186-using-divi-spacing-options)
- [Elementor：響應式尺寸控制](https://developers.elementor.com/docs/editor-controls/responsive-control.html)
