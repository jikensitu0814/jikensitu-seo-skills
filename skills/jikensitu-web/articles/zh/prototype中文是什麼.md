# prototype中文是什麼？原型的意思與網站設計怎麼用它驗證

[己見室原文](https://jikensitu.com/seo-knowledge/prototype-meaning/) · 2026-12-07 UTC · [主題參考](../../references/web.md)

開會時有人說「這個功能先做個 prototype」，接下來大家可能各做各的：有人去畫版面草圖，有人做成可以點的畫面，也有工程師直接開始寫程式。prototype 中文通常譯為「原型」，但在不同工作領域指的東西不一樣。己見室小編以網站與產品設計為主，整理原型的意思、它和 Wireframe 怎麼分，以及原型要做到什麼程度，才能回答團隊現在想釐清的問題。

## prototype中文意思如何隨使用情境改變

prototype 最常見的中文是「原型」，也有人譯成「雛型」或「樣機」。它的共同點是正式版本完成前先做出來、拿來檢驗想法的模型。做到什麼程度、檢驗什麼，就看所在領域：工程與製造說的 prototype 多半是量產前的樣機，網站或介面設計說的 prototype 則常指用來呈現外觀、操作行為或使用流程的模型（[Merriam-Webster](https://www.merriam-webster.com/dictionary/prototype)、[Nielsen Norman Group](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/)）。

| 你聽到 prototype 的場合 | 通常指什麼 | 常見形式 |
| --- | --- | --- |
| 網站、App、介面設計 | 用來驗證版面、互動或流程的設計模型 | 紙本草圖、串連好的線框畫面、Figma 可點擊原型 |
| 實體產品、硬體、工程 | 量產前用來測試結構、功能或製程的樣機 | 3D 列印外殼、手工樣品、工程樣機 |
| 程式語言文件（如 JavaScript） | 語言內建的物件與繼承機制 | 程式碼、API 說明 |

原型不一定要能點擊，也不一定要有完整功能。一疊紙本畫面，由一個人在旁邊依使用者的動作換頁，同樣算原型。如果你在語言學或認知心理學的資料裡看到 prototype，它指的是某個類別裡的「典型成員」，和設計稿無關（[Merriam-Webster](https://www.merriam-webster.com/dictionary/prototype)）。後面的內容都以網站設計為主。

### JavaScript 文件裡的 prototype 也指設計稿嗎

不是同一件事。如果上下文出現物件（object）、繼承（inheritance）、`__proto__`、`Object.prototype` 或原型鏈（prototype chain），講的就是 JavaScript 的語言機制。依 MDN 的說明，JavaScript 物件會透過內部的原型連結形成原型鏈，原型可以是另一個物件或 `null`；這個連結不等於物件有一個名為 `prototype` 的一般屬性。在物件上找不到某個屬性時，程式會沿著原型鏈往上找，直到找到屬性或抵達 `null`（[MDN：Object prototypes](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Advanced_JavaScript_objects/Object_prototypes)）。

“`javascript
const myObject = {};
Object.getPrototypeOf(myObject) === Object.prototype; // true`“

看到這類程式碼時，請閱讀 JavaScript 文件，不要用設計流程去理解。

## 網站設計的 Prototype 與 Wireframe 差在哪

簡單來說，Wireframe（線框圖）回答「畫面上要放什麼、怎麼排」，Prototype（原型）回答「使用者操作起來順不順、流程走不走得通」。Oxford Learner's Dictionaries 對 wireframe 的定義是呈現網頁或網站結構的基本圖像，標示有哪些資訊、怎麼排列、使用者怎麼找到資訊，但不呈現最終外觀（[Oxford Learner's Dictionaries](https://www.oxfordlearnersdictionaries.com/definition/english/wireframe)）。原型則被視為一個候選設計方案，用來觀察使用者實際怎麼操作（[Nielsen Norman Group](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/)）。

用同一個「服務詢價表單」來比較：

| 比較項目 | Wireframe | Prototype |
| --- | --- | --- |
| 主要回答的問題 | 詢價頁要放哪些欄位、說明文字和按鈕，位置怎麼排 | 使用者能不能從服務頁找到詢價入口、填完表單並看懂送出後的狀態 |
| 互動程度 | 通常是靜態畫面 | 可點擊，或由真人模擬畫面切換 |
| 呈現方式 | 灰階方框、文字標示、版面區塊 | 單張或串成流程的多張畫面，可以是低保真或高保真 |
| 適合的任務 | 討論資訊架構、內容優先順序、版面配置 | 測試流程、互動行為、操作卡點 |

兩者不是互斥的檔案種類。把幾張線框畫面加上點擊連結串起來，就是一個低保真原型。很多專案確實是先畫線框再做原型，但順序不是固定規則；如果版面早已確定、只想測一個互動，可以直接做原型。

## 原型要做到多精細，先決定這次要驗證什麼

原型的完成程度應該由「這輪要回答的問題」決定，和看起來多精美無關。Nielsen Norman Group 把保真度（fidelity）拆成三個面向：互動性、視覺和內容，每個面向可以各自調高或調低（[Nielsen Norman Group](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/)）。換句話說，視覺相似度和功能完整度是兩件事。畫面做得像正式網站，不代表流程已經驗證；反過來，粗糙的灰階畫面只要流程串得起來，也能測出使用者在哪裡卡住。

| 想驗證的問題 | 建議做法 | 取捨 |
| --- | --- | --- |
| 使用者能不能理解並走完流程 | 低保真原型：紙本或線框串連 | 製作快、好修改，受測者也比較敢提出批評；但不適合測細部視覺與真實動態回饋 |
| 細部互動是否清楚，例如選單展開、錯誤提示、按鈕狀態 | 互動保真度較高的原型：做出要測試的狀態與回饋，視覺與內容依測試需要補齊 | 使用者行為較接近真實情境；製作與修改成本較高 |
| 某個做法技術上能不能實作 | 最小技術實驗：只做能確認限制的那一小段 | 用來確認實作限制，例如第三方表單能否串接 CRM；單純驗證資料串接時可不做畫面 |

NN/g 也提到，低保真原型比較容易在測試之間或測試當中修改，設計者也比較不會對作品產生感情而捨不得改；高保真原型的回應時間較接近真實，適合測試特定元件和完整工作流程（[Nielsen Norman Group](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/)）。技術實驗通常由工程師判斷是否需要，設計或行銷人員不一定要自己做程式原型。

### 先驗證一條關鍵流程，再決定要不要補完整畫面

以下是一個假設案例：一家顧問公司想在官網新增線上預約諮詢。動手做原型前，先把這輪的測試範圍寫清楚：

- **使用者要完成的任務**：從服務介紹頁進入，選擇諮詢項目與時段，留下聯絡資料並完成預約。
- **需要觀察的阻礙**：找不找得到預約入口、看不看得懂諮詢項目的差異、表單欄位會不會讓人猶豫、送出後知不知道下一步。
- **本輪不測試的範圍**：首頁視覺、品牌配色、行動版動畫、付款流程。

接著只挑完成這個任務需要的畫面：服務頁的預約入口、選擇項目與時段頁、聯絡資料表單、預約完成頁，四到五張就夠。表單要哪些欄位、要拆成一步還是三步都還沒定的時候，先把整站視覺做到精緻，等測試發現流程要改，之前花在視覺細節上的時間大多要重做。比較好的順序是先確定流程，再決定哪些畫面值得補上完整設計。

### 原型能順利點完，還有哪些問題沒有被證明

只模擬畫面、未串接後端的原型能從頭點到尾，只能顯示這條模擬流程在畫面設計上走得通，不能據此證明正式網站的資料儲存、權限、效能、無障礙與錯誤處理已經符合需求。以這種預約原型來說，至少有幾件事不能只靠點擊畫面確認：

- **表單送出失敗**：可以在原型裡模擬網路中斷、欄位格式錯誤或時段已被預約時的提示，測試使用者是否理解；實際錯誤能否被偵測、資料會不會保留，仍要在實作後驗證。
- **真實資料處理**：預約資料是否正確寫入後台或 CRM、通知信是否寄出。
- **時段同步**：原型裡的可預約時段是寫死的假資料，正式版要和行事曆即時同步。

交接時，把原型中屬於模擬的部分（假時段、假的送出成功畫面）和待驗證項目直接標註在檔案或說明文件裡，工程師才不會把模擬的成功畫面當成已確認的規格。

## 如何用簡單原型取得能改進設計的回饋

想取得能改設計的回饋，重點是觀察使用者實際怎麼操作。只問「喜不喜歡」通常只能得到偏好與感受，難以定位流程哪一步出了問題；看著對方操作，才知道他在哪個畫面停下、點錯哪個按鈕。NN/g 也把觀察使用者操作原型列為測試設計假設最直接的方法（[Nielsen Norman Group](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/)）。延續前面的預約案例，可以照這個順序進行：

1. **界定任務**：寫一句不提示操作方式的任務說明，例如「你想預約一次 SEO 健檢諮詢，請試著完成預約」，避免說出「點右上角的按鈕」這類答案。
2. **製作最低限度原型**：只做完成任務需要的畫面。紙筆就能測流程；需要可點擊時，可以用 Figma 的 Prototype 功能把畫面用連結串起來，設定起始點後就能在 Presentation view 播放，也可以分享連結讓受測者在手機上操作。依 Figma 官方說明，原型功能所有方案與團隊都能使用，擁有編輯權限才能建立原型，擁有檢視權限的人可以播放（[Figma Help Center](https://help.figma.com/hc/en-us/articles/360040314193-Guide-to-prototyping-in-Figma)）。
3. **請使用者操作**：請受測者邊做邊說出自己在想什麼，主持人盡量不插手，卡住時先觀察多久、做了哪些嘗試。
4. **記錄卡點**：記下停住的位置和實際行為，和使用者的口頭評論分開記。
5. **修改並再測**：針對卡點修改原型，再找新的受測者走同一個任務，確認問題是否消失。

### 怎麼把操作卡點交給設計師與工程師

紀錄格式要讓團隊分得清「看到什麼」和「猜測為什麼」。使用者說「這個表單好麻煩」是一句感受，不能直接寫成「欄位太多」這個已證實原因。下面是一個假設示例：

| 欄位 | 假設示例內容 |
| --- | --- |
| 預期任務 | 從服務頁完成 SEO 健檢諮詢預約 |
| 實際停住的位置 | 選擇諮詢項目頁 |
| 觀察到的行為 | 在「基礎健檢」與「技術診斷」之間來回點了三次，停留一段時間後回到上一頁重看服務說明 |
| 使用者說法 | 「我不確定自己要選哪一個」 |
| 待確認原因 | 可能是兩個項目的說明太相近，或缺少適用情境描述；尚未證實 |
| 修改方式 | 在每個項目下加一句適用情境 |
| 修改後再測結果 | 待下一輪測試填寫 |

交接時一起附上原型版本（例如檔案名稱或版本日期）和未實作範圍，例如「時段為假資料、送出成功畫面為模擬」。這樣設計師知道哪些流程已經測過，工程師也知道哪些技術條件還要另外討論。

## 常見問題

### Prototype 怎麼唸，proto type 是另一個字嗎

prototype 主重音在第一音節。[Oxford Learner's Dictionaries](https://www.oxfordlearnersdictionaries.com/definition/english/prototype) 的英式音標為 /ˈprəʊtətaɪp/；[Merriam-Webster](https://www.merriam-webster.com/dictionary/prototype) 的美式標音為 ˈprō-tə-ˌtīp，兩個字典頁面都提供音檔。一般拼寫是連在一起的 prototype。在查找設計名詞時，proto type 多半是將 prototype 拆開輸入；標準拼寫仍是 prototype，沒有另立一種名為 proto type 的設計方法。

### Prototype 可以怎麼放進英文句子

以下兩句為己見室小編自行撰寫的例句：

- 例句：We tested the product prototype with five users last week.（我們上週請五位使用者測試了產品原型。）
- 例句：The designer built a clickable prototype of the new booking page.（設計師為新的預約頁面做了一個可點擊的原型。）

prototype 也可以當動詞用，例如 prototype a feature，意思是為某個功能製作原型（[Merriam-Webster](https://www.merriam-webster.com/dictionary/prototype)）。

### 每次改網站都需要先做 Prototype 嗎

不需要。要不要做原型，看這次改動有多少不確定性、影響範圍有多大：

| 改動類型 | 是否建議做原型 | 原因 |
| --- | --- | --- |
| 修正錯字、更新價格文字、替換圖片 | 通常不必 | 結果明確，直接修改後檢查即可 |
| 調整單一按鈕文案或位置 | 視情況 | 已有流量時，用 A/B 測試或上線後觀察數據可能更直接 |
| 改版多步驟流程，例如結帳、預約、會員註冊 | 建議 | 涉及多個畫面與決策點，上線後才發現問題的修改成本較高 |

原型是用來釐清還沒確定的問題。如果已經有可以直接測試、成本又更低的方式，例如在正式網站上做小範圍測試，也可以選那個方式。省略原型不代表沒有風險，流程上線後仍要追蹤完成率與使用者回饋，確認改動沒有造成新的卡點。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Merriam-Webster：prototype](https://www.merriam-webster.com/dictionary/prototype)
- [Oxford Learner's Dictionaries：prototype](https://www.oxfordlearnersdictionaries.com/definition/english/prototype)、[wireframe](https://www.oxfordlearnersdictionaries.com/definition/english/wireframe)
- [MDN：Object prototypes](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Advanced_JavaScript_objects/Object_prototypes)
- [Nielsen Norman Group：UX Prototypes: Low Fidelity vs. High Fidelity](https://www.nngroup.com/articles/ux-prototype-hi-lo-fidelity/)
- [Figma Help Center：Guide to prototyping in Figma](https://help.figma.com/hc/en-us/articles/360040314193-Guide-to-prototyping-in-Figma)
