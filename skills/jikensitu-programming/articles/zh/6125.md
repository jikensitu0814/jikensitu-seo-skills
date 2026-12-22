# rgb色碼怎麼查？常用顏色對照、HEX 轉換與網頁取色方法

[己見室原文](https://jikensitu.com/seo-knowledge/rgb-color-codes/) · 2026-12-13 UTC · [主題參考](../../references/frontend.md)

設計稿上寫著 `#1E90FF`，工程師卻問你要 RGB 數值；或者你看到一張圖片的配色很喜歡，想把同一個顏色用在網站按鈕和社群素材上。這兩種情況其實都在處理 rgb色碼的查找、換算和取樣。下面整理了可以直接查用的常用色對照表，說明 RGB 與 HEX 怎麼互轉、透明度要怎麼寫，也提供幾種可信任的取色方式，以及套用到網頁前要確認的對比和輸出條件。

## 常用 rgb色碼與 HEX 對照表

下表的 CSS 英文名稱和數值依 W3C 的 [CSS Color Module Level 4 具名顏色清單](https://www.w3.org/TR/css-color-4/#named-colors)列出。在 CSS 裡直接寫英文名稱，瀏覽器就會解讀成同一組 RGB 數值。中文名稱只是方便查找的標籤，日常說的「綠色」「深藍」可能對應好幾種色碼，交付時請以數值為準。

| 中文名稱 | CSS 英文名稱 | R | G | B | HEX |
| --- | --- | --- | --- | --- | --- |
| 黑 | black | 0 | 0 | 0 | #000000 |
| 白 | white | 255 | 255 | 255 | #FFFFFF |
| 紅 | red | 255 | 0 | 0 | #FF0000 |
| 綠光原色(亮綠) | lime | 0 | 255 | 0 | #00FF00 |
| 綠 | green | 0 | 128 | 0 | #008000 |
| 深綠 | darkgreen | 0 | 100 | 0 | #006400 |
| 藍 | blue | 0 | 0 | 255 | #0000FF |
| 深藍(海軍藍) | navy | 0 | 0 | 128 | #000080 |
| 深藍 | darkblue | 0 | 0 | 139 | #00008B |
| 黃 | yellow | 255 | 255 | 0 | #FFFF00 |
| 青 | cyan / aqua | 0 | 255 | 255 | #00FFFF |
| 洋紅 | magenta / fuchsia | 255 | 0 | 255 | #FF00FF |
| 灰 | gray / grey | 128 | 128 | 128 | #808080 |
| 銀 | silver | 192 | 192 | 192 | #C0C0C0 |
| 橘 | orange | 255 | 165 | 0 | #FFA500 |
| 紫 | purple | 128 | 0 | 128 | #800080 |
| 栗色 | maroon | 128 | 0 | 0 | #800000 |
| 藍綠 | teal | 0 | 128 | 128 | #008080 |

最容易搞混的是綠色。CSS 的 `green` 是 `#008000`，綠色通道只有 128，看起來偏暗；紅綠藍三原色裡的純綠光是 `lime`，也就是 `#00FF00`。如果有人說「主色用綠色」，最好直接問他要的是哪一組數值。深藍也一樣，`navy` 與 `darkblue` 是兩個不同的顏色。

## 看懂 rgb色碼的三個數值與 HEX 寫法

RGB 是用紅(Red)、綠(Green)、藍(Blue)三種光疊加來描述顏色的方式，屬於加色法。三道光都關掉是黑色，三道都開到最亮就是白色。網頁和多數設計工具常用 8 位元通道，每個通道從 0 到 255，總共 256 個等級，三個通道組合起來有 256³ = 16,777,216 組數值。這是編碼能寫出的組合數，和人眼能分辨多少種顏色是兩回事，相鄰的兩組數值在螢幕上常常看不出差別。

0 到 255 是 8 位元整數的慣用範圍，並非所有 RGB 寫法的唯一規格。在 CSS 裡，`rgb()` 的通道可以寫成 0 到 255 之間的數字，也可以寫成 0% 到 100% 的百分比。依 [W3C 的 rgb() 規範](https://www.w3.org/TR/css-color-4/#rgb-functions)，100% 對應 255，因此 `rgb(74% 33% 85%)` 對應 `rgb(188.7 84.15 216.75)`，取最接近的 8 位元整數時約為 `rgb(189 84 217)`，經過相對色彩計算後，通道也可能出現 127.5 這種小數。影像軟體處理 10 位元或 16 位元檔案時，每個通道的等級數也會比 256 多。

HEX 是把同樣三個通道改用十六進位寫，格式是 `#RRGGBB`，每兩位代表一個通道。以 `#1E90FF` 為例，`1E` 是紅色通道，十進位是 30；`90` 是綠色通道，十進位是 144；`FF` 是藍色通道，十進位是 255。所以 `#1E90FF` 和 `rgb(30 144 255)` 是同一個顏色，也就是 CSS 的 `dodgerblue`。

### RGB 與 HEX 互轉怎麼算，透明度又放在哪裡

十進位轉十六進位時，把通道數值除以 16，商是第一位，餘數是第二位。十六進位的 10 到 15 依序寫成 A 到 F。用同一組 `rgb(30 144 255)` 來算：

| 通道 | 十進位 | ÷16 的商與餘數 | 兩位十六進位 |
| --- | --- | --- | --- |
| R | 30 | 商 1、餘 14(E) | 1E |
| G | 144 | 商 9、餘 0 | 90 |
| B | 255 | 商 15(F)、餘 15(F) | FF |

把三組依序接起來就是 `#1E90FF`。小於 16 的數值要在前面補 0，例如 10 要寫成 `0A`，不能只寫 `A`。反向換算時，把第一位乘以 16 再加上第二位：`1E` = 1 × 16 + 14 = 30，`90` = 9 × 16 + 0 = 144，`FF` = 15 × 16 + 15 = 255。

CSS 的 `rgb()` 與 HEX 色碼都使用 sRGB。以 dodgerblue 為例，完全不透明的背景色可以寫成 `background-color: #1E90FF;`、`background-color: rgb(30 144 255);` 或舊式的 `background-color: rgb(30, 144, 255);`，三種寫法會顯示同一個顏色。

要讓同一個藍色呈現 50% 不透明，可以在 `rgb()` 的斜線後加上 alpha 值，寫成 `background-color: rgb(30 144 255 / 0.5);`。若用 HEX，可在色碼尾端加上 `80`，寫成 `background-color: #1E90FF80;`，得到約 50.2% 不透明的近似效果。([MDN 的 CSS 色彩值說明](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Color_values))

透明度(alpha)和顏色通道是兩套刻度。`rgb()` 斜線後面的 alpha 寫成 0 到 1 的數字或 0% 到 100%，0 是完全透明，1 是完全不透明，省略時預設為不透明。HEX 則把 alpha 當成第四個通道，寫成 `#RRGGBBAA`，最後兩位一樣是 00 到 FF。50% 換算成 255 × 0.5 = 127.5，四捨五入取 128，也就是 `80`，所以 `#1E90FF80` 的實際 alpha 值約為 128 ÷ 255 ≈ 0.502，也就是約 50.2% 不透明。`rgba()` 是 `rgb()` 的別名，兩者效果相同。

一般的 `#RRGGBB` 一律是不透明色。如果你要的是去背後的透明效果，必須寫出 alpha 值或使用 `transparent`。把背景色設成白色 `#FFFFFF` 只會讓區塊在白底頁面上看起來像透明，放到其他底色上就會露出一塊白色。

## 從圖片取色到套用網頁，先確認你要的是哪一個顏色

從圖片取色時，最常出錯的地方是點到的像素並不是你想要的那個顏色。比較穩當的流程如下：

1. **用原圖或高解析度圖取樣。** 盡量用原始檔或未經縮放的圖片。在可放大檢視的工具裡，把畫面放大到看得見單一像素，再點選色塊中央面積最大、顏色最平均的位置，避開邊緣和文字筆畫。取完後在色塊不同位置多點幾次，數值一致或只差 1 到 2，就表示取樣穩定。
2. **讀取並複製 RGB 或 HEX。** 依你要貼上的地方選擇格式，網頁 CSS 用 HEX 或 `rgb()` 都可以。複製後記下取樣來源與位置，並確認數值是 6 位 HEX 或三個完整的通道值，沒有漏掉字元。
3. **套用後在實際畫面核對。** 把色碼貼進 CSS 或設計工具後，和原圖並排比對，再用同一個取色工具點一次套用結果。在相同色彩空間、沒有疊色或濾鏡的色塊中央，新取到的數值和你貼上的數值相同，可以確認該位置的顯示值一致。如果肉眼看起來不同但數值一致，差異多半來自周圍顏色或螢幕顯示，下一節會說明。

常見的取色工具可以依使用情境挑選：

| 工具 | 適合情境 | 可用功能 |
| --- | --- | --- |
| [HTML Color Codes 色彩選擇器](https://htmlcolorcodes.com/color-picker/) | 手動挑色、找相近色與配色 | 調整顏色並輸出 HEX、RGB、HSL，也能產生同色系的深淺色與配色組合 |
| [HTML Color Codes 圖片取色](https://htmlcolorcodes.com/image-color-picker/) | 從參考圖找出主要配色 | 上傳圖片後擷取主要顏色並產生色盤，可輸出 HEX、RGB、HSL、OKLCH |
| [Chrome 開發人員工具](https://developer.chrome.com/docs/devtools/css/color) | 檢查網頁上已經套用的顏色 | 在 Styles 面板點顏色方塊開啟選色器，用滴管(快捷鍵 C)在螢幕上取樣，並可在 HEX、RGB、HSL 等格式間切換 |
| [PowerToys Color Picker](https://learn.microsoft.com/en-us/windows/powertoys/color-picker)(Windows) | 從任何視窗或圖片檢視器取色 | 預設按 Win+Shift+C 啟動，滾輪向上可放大檢視，點選後顏色會以預設的 HEX 格式複製到剪貼簿 |

[HTML Color Codes 圖片取色頁](https://htmlcolorcodes.com/image-color-picker/)未交代圖片是否只在瀏覽器端處理。如果要取色的是未公開的設計稿或客戶素材，用 PowerToys 或 Chrome 開發人員工具這類在本機操作的方式會比較安心。[Chrome 滴管](https://developer.chrome.com/docs/devtools/css/color)只在 sRGB 範圍內取樣，超出色域時會裁切；[PowerToys](https://learn.microsoft.com/en-us/windows/powertoys/color-picker)目前也不支援廣色域(WCG)與 HDR 格式。處理這類素材時，應回到支援來源色彩空間的原始設計或影像軟體讀取數值。

### 截圖取到的數字為什麼不一定是品牌原色

圖片上的單一像素是經過多道處理後的結果，和設計師當初設定的色碼可能有落差。常見的原因有這幾種：

- **漸層與陰影**：同一個色塊從上到下可能有好幾組數值，點到哪裡就得到哪個中間色。
- **半透明疊色**：半透明的色層會和底下的背景混合，截圖取到的是混合後的顏色，換一個背景就會變。
- **壓縮**：JPG 等有損壓縮會讓相鄰像素的數值漂移，色塊邊緣也可能出現雜色。
- **抗鋸齒**：文字和圖形邊緣會用過渡色讓線條看起來平滑，筆畫細的文字特別難取到正確的字色。
- **色彩管理**：圖片內嵌的色彩描述檔、螢幕設定或截圖工具的轉換，都可能讓同一張圖在不同環境下取到不同數值。

如果你的目標是還原品牌主色，最可靠的依據是品牌設計規範、原始設計檔，或網站 CSS 裡實際寫的色碼。網站上的顏色可以用 Chrome 開發人員工具直接查看元素的 `color` 或 `background-color`，比對截圖取色可靠得多。圖片取色比較適合用來找相近的參考色，或核對不同素材是否大致一致。某一個像素取到的數值只代表那一個點，不能當作整個品牌的正式色碼。

## 網頁配色別只看 rgb色碼，還要確認對比與輸出用途

同一組色碼放在不同背景、不同字級上，閱讀起來可能差很多，所以只看色塊好不好看並不足以判斷能不能用。W3C 的 [WCAG 2.2 成功準則 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 在 AA 等級要求一般文字與背景的對比至少 4.5:1；大字的門檻是 3:1，大字指至少 18pt(約 24px)，或 14pt(約 18.67px)以上的粗體。比值必須達到門檻，4.499:1 不會進位成 4.5:1。商標文字、純裝飾文字和停用中的按鈕文字不在要求範圍內。

用實際情境來看，灰色 `#808080` 放在白底上的對比約 3.95:1，拿來做 32px 的網站大標題可以達到大字的 3:1，但用在 16px 的段落內文就不到 4.5:1，內文改用 `#767676`(對比約 4.54:1)或更深的灰才符合 AA。按鈕要分開看：按鈕上的文字和按鈕底色之間，一樣適用上面的文字門檻；按鈕本身的邊框或底色要讓人看得出這是一個按鈕時，依 [成功準則 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)，與相鄰顏色至少要有 3:1。追求更高的 AAA 等級時，依[成功準則 1.4.6](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html)，一般文字要 7:1，大字要 4.5:1。

檢查時可以用 [HTML Color Codes 的對比檢查工具](https://htmlcolorcodes.com/contrast-checker/)輸入前景色和背景色。也可以在 Chrome 開發人員工具的選色器裡展開 Contrast ratio 區塊，不過它預設使用 APCA 演算法，要對照 WCAG 2 的比值，需要在 Settings > Preferences > Elements 取消勾選 APCA。

輸出用途也會影響色碼該怎麼給。RGB 是螢幕發光的加色模式，印刷則用青、洋紅、黃、黑四色油墨的 CMYK 減色模式。兩者能呈現的顏色範圍(色域)不同，螢幕上很鮮豔的亮藍、亮綠，常常超出印刷能印出的範圍。RGB 轉 CMYK 的結果取決於使用的 ICC 色彩描述檔，以及紙張、印刷機、油墨等輸出條件。線上轉換工具給出的 CMYK 數字只是某一組條件下的換算，不能保證印出來和螢幕一致。品牌色要同時用在網站和印刷品時，比較穩當的做法是分別訂出螢幕用的 HEX/RGB 和印刷用的 CMYK 或特別色，並和印刷廠確認使用的描述檔與打樣結果([Adobe 色彩模式](https://helpx.adobe.com/photoshop/using/color-modes.html)、[色彩描述檔](https://helpx.adobe.com/photoshop/using/working-with-color-profiles.html))。

## 常見問題

### #FFF 和 #FFFFFF 是相同顏色嗎

是相同的顏色。CSS 的三位 HEX 簡寫會把每一位數字重複一次展開成六位，所以 `#FFF` 就是 `#FFFFFF`，`#F0C` 則是 `#FF00CC`。只有三個通道各自由兩個相同字元組成時才能縮寫，例如 `#3366CC` 可以寫成 `#36C`。`#1E90FF` 的 `1E` 和 `90` 兩組字元都不相同，沒辦法縮寫；如果直接取前三位寫成 `#1E9`，會被展開成 `#11EE99`，變成完全不同的綠色。帶透明度的 `#RRGGBBAA` 也有四位簡寫 `#RGBA`，規則相同，例如 `#0008` 等於 `#00000088`。

### 可以只用顏色名稱代替 rgb色碼嗎

可以，但只限 CSS 規範定義過的英文色名，例如 `red`、`navy`、`dodgerblue`，大小寫不影響。瀏覽器會把這些名稱解讀成固定的 RGB 數值，效果和寫出色碼相同。中文名稱或自創的名稱，例如「天空藍」「品牌綠」，不是有效的 CSS 色值，寫進 CSS 會被瀏覽器忽略。設計和開發之間交付顏色時，比較好的做法是一起寫清楚格式和數值，例如「HEX `#1E90FF`、sRGB、不透明」，有透明度就附上 alpha 值，需要印刷時另外提供 CMYK 和使用的 ICC 描述檔，各端才能做出一致的顏色。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [W3C CSS 具名顏色](https://www.w3.org/TR/css-color-4/#named-colors)
- [W3C rgb() 規範](https://www.w3.org/TR/css-color-4/#rgb-functions)
- [HTML Color Codes 色彩選擇器](https://htmlcolorcodes.com/color-picker/)
- [HTML Color Codes 圖片取色](https://htmlcolorcodes.com/image-color-picker/)
- [Chrome DevTools 色彩工具](https://developer.chrome.com/docs/devtools/css/color)
- [Microsoft PowerToys Color Picker](https://learn.microsoft.com/en-us/windows/powertoys/color-picker)
- [WCAG 1.4.3 文字對比](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [WCAG 1.4.11 非文字對比](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)
- [WCAG 1.4.6 增強對比](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html)
- [HTML Color Codes 對比工具](https://htmlcolorcodes.com/contrast-checker/)
- [Adobe 色彩模式](https://helpx.adobe.com/photoshop/using/color-modes.html)
- [Adobe 色彩描述檔](https://helpx.adobe.com/photoshop/using/working-with-color-profiles.html)
