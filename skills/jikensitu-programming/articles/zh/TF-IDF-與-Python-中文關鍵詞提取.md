# tf idf 是什麼？從公式手算到用 Python 提取中文關鍵詞

[己見室原文](https://jikensitu.com/seo-knowledge/tf-idf/) · 2026-12-07 UTC · [主題參考](../../references/python.md)

盤點網站文章時，常會發現「網站」「SEO」「內容」這類詞在每篇都出現很多次，但光看它們很難分辨每篇文章各自在講什麼。TF-IDF 處理的就是這個問題：它同時看一個詞在單篇文章裡出現多少次，以及這個詞在整批文件中有多普遍，藉此找出比較能區分各篇文件的詞。把詞頻與語料庫分布分開看，再用同一組公式檢查權重，能更清楚判斷哪些詞可作為主題線索，以及中文斷詞會如何影響結果。

## tf idf 是什麼？重要性取決於一篇文件和整個語料庫

TF-IDF 的全名是 Term Frequency-Inverse Document Frequency，中文常譯為「詞頻-逆文件頻率」。它是一種統計方法，用來替文件中的每個詞計算權重：詞在這篇文件裡出現得越頻繁，權重越高；這個詞在整批文件中越常見，權重就越低。它只是在計算詞出現的次數和分布，模型並不懂詞的意思，因此高權重只能作為這個詞在這批文件裡具有區辨力的線索 ([scikit-learn 文字特徵擷取說明](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting))。

這個計算會用到幾個單位，弄清楚它們分別在數什麼，公式就不難懂：

| 名詞 | 白話定義 | 計數單位 |
| --- | --- | --- |
| 詞(term) | 斷詞後的最小分析單位，例如「關鍵字」「轉址」 | 一個詞 |
| 文件(document) | 一個分析對象，例如一篇文章、一段商品描述 | 一份文件 |
| 語料庫(corpus) | 這次拿來比較的所有文件 | 整批文件，文件總數記為 N |
| TF(詞頻) | 某個詞在「某一份文件」裡出現的頻率 | 在單篇文件內計算次數 |
| DF(文件頻率) | 有出現這個詞的文件數 | 以文件為單位計數 |

DF 最容易算錯。DF 只問「這份文件有沒有出現這個詞」，所以同一篇文章出現「關鍵字」10 次，對 DF 的貢獻仍然只有 1；重複出現只會拉高這篇文章的 TF。IDF(逆文件頻率)則是把 DF 反過來看：出現在越少文件的詞，IDF 越高；幾乎每份文件都有的詞，IDF 會趨近最低值。

TF 和 IDF 相乘後，在這篇文件中常出現、在其他文件中相對少見的詞，通常較容易得到高分；最終排序仍由詞頻與 IDF 共同決定。例如一批 SEO 文章裡，「網站」可能每篇都有，乘上很低的 IDF 後分數不高；「轉址」只集中出現在網站搬家那篇，就容易成為那篇的高權重詞。

實務上常見的用途有三種：

- **網站文章分類**：把每篇文章轉成 TF-IDF 向量後交給分類器，或用相似度把主題接近的文章分在同一群，適合盤點大量舊文。
- **關鍵詞提取**：取每篇文章權重最高的幾個詞，快速看出各篇的主題線索，例如找出哪幾篇其實都在寫同一個主題。
- **文件檢索**：把查詢詞和文件都轉成向量，依相似度排序，這是傳統資訊檢索的基礎做法之一。

TF-IDF 的高權重只代表這個詞在統計上比較有區辨力，和這個詞在事實上重不重要是兩回事。搜尋引擎也沒有公開把 TF-IDF 當作固定的排名分數。Google 說明它的排名系統會參考許多因素與訊號，判斷內容與查詢的相關性時也不只看關鍵字([Google 搜尋運作方式](https://developers.google.com/search/docs/fundamentals/how-search-works))。

## tf idf 公式怎麼算？用三份短文件一步步驗算

這一節用沒有平滑處理、以總詞數計算 TF 的教學版本，三個公式如下：

- TF(t, d) = 詞 t 在文件 d 的出現次數 ÷ 文件 d 的總詞數
- IDF(t) = ln(N ÷ DF(t))，ln 是自然對數，N 是文件總數
- TF-IDF(t, d) = TF(t, d) × IDF(t)

TF-IDF 有很多種變形公式，這只是其中一種，用它來看懂計算邏輯最直觀。下面三份文件都已斷好詞，數值先用完整精度計算，最後四捨五入到小數第 4 位：

- 文件 D1：關鍵字 / 研究 / 網站 / 關鍵字 / 流量(5 個詞)
- 文件 D2：網站 / 速度 / 優化 / 關鍵字(4 個詞)
- 文件 D3：網站 / 搬家 / 轉址 / 網站(4 個詞)

**計算文件總數 N 與 DF。** 這個語料庫一共有 3 份文件，所以 N = 3。「關鍵字」出現在 D1、D2，DF = 2，D1 裡出現 2 次也只算 1 份文件。「網站」三份都有，DF = 3。另外拿只出現在 D3 的「搬家」當對照，DF = 1。

**用 DF 算出 IDF。** IDF 只跟語料庫有關，同一個詞在三份文件裡共用同一個 IDF：

- IDF(關鍵字) = ln(3 ÷ 2) = ln(1.5) ≈ 0.4055
- IDF(網站) = ln(3 ÷ 3) = ln(1) = 0
- IDF(搬家) = ln(3 ÷ 1) = ln(3) ≈ 1.0986

**計算各文件的 TF，再乘上 IDF。** TF 要用該詞在這份文件的次數除以這份文件的總詞數：

| 詞 | 文件 | 出現次數 | 文件總詞數 | DF | TF | IDF | TF-IDF |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 關鍵字 | D1 | 2 | 5 | 2 | 2 ÷ 5 = 0.4000 | 0.4055 | 0.4 × 0.405465 ≈ 0.1622 |
| 關鍵字 | D2 | 1 | 4 | 2 | 1 ÷ 4 = 0.2500 | 0.4055 | 0.25 × 0.405465 ≈ 0.1014 |
| 關鍵字 | D3 | 0 | 4 | 2 | 0 ÷ 4 = 0 | 0.4055 | 0 |
| 網站 | D1 | 1 | 5 | 3 | 1 ÷ 5 = 0.2000 | 0 | 0 |
| 網站 | D2 | 1 | 4 | 3 | 1 ÷ 4 = 0.2500 | 0 | 0 |
| 網站 | D3 | 2 | 4 | 3 | 2 ÷ 4 = 0.5000 | 0 | 0 |
| 搬家 | D3 | 1 | 4 | 1 | 1 ÷ 4 = 0.2500 | 1.0986 | 0.25 × 1.098612 ≈ 0.2747 |

從表格可以讀出三件事。D3 裡「網站」的 TF 是 0.5，是全表最高，但它三份文件都有，IDF 是 0，最後分數也是 0。「關鍵字」在 D1 出現 2 次，又只出現在三份中的兩份，所以 D1 的分數 0.1622 高於 D2 的 0.1014。「搬家」在 D3 只出現 1 次，但其他文件都沒有，分數 0.2747 是全表最高，D3 寫的是網站搬家，這個詞剛好能代表它。

所有文件都出現的詞會被歸零，只發生在這個 ln(N/DF) 的未平滑版本。換成下一段介紹的 scikit-learn 預設公式，同一個詞仍會得到正數。

### 為什麼手算和 scikit-learn 的分數可能不同

手算結果和工具輸出對不起來，通常是兩邊採用的公式設定不同。TF、IDF 和最後的向量處理都有好幾種選擇：

| 環節 | 常見版本 | 對分數的影響 |
| --- | --- | --- |
| TF | 原始出現次數、相對頻率(次數 ÷ 總詞數)、對數縮放(1 + ln(次數)) | 原始次數會讓長文件的詞分數偏高；對數縮放會減緩重複出現帶來的加分 |
| IDF | 未平滑 ln(N/DF)、平滑後再加一 | 平滑可避免除以零，加一則讓常見詞保有最低權重 |
| 正規化 | 不處理、L1、L2 | L2 會把每份非零文件向量的長度縮放為 1，得到相對權重；各分數相加不必等於 1 |

scikit-learn 的 `TfidfVectorizer` 預設 `smooth_idf=True`，IDF 公式為 idf(t) = ln((1 + N) ÷ (1 + DF)) + 1；TF 採原始出現次數(`sublinear_tf=False`)；最後再做 L2 正規化(`norm='l2'`)，也就是把每份文件的向量除以它所有分數平方和的平方根([scikit-learn 文字特徵擷取說明](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting)、[TfidfVectorizer API](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html))。

把前面的例子套進預設公式，「網站」的 IDF 變成 ln((1 + 3) ÷ (1 + 3)) + 1 = 0 + 1 = 1，「關鍵字」則是 ln(4 ÷ 3) + 1 ≈ 1.2877。所有文件都出現的詞，其 IDF 仍為 1；最終 TF-IDF 還要乘上 TF 並做正規化，若出現次數很多，仍可能排在前面。

也因此，不同設定算出的分數不能直接比大小。要比較兩批結果，必須確認 TF 版本、IDF 公式、正規化方式和語料庫都相同；只要其中一項改變，0.16 和 0.42 之間的差距就沒有比較意義。

## 用 Python 提取中文關鍵詞，從斷詞到查看權重

英文的詞之間有空格，中文沒有，所以中文文件要先斷詞，`TfidfVectorizer` 才知道要算哪些詞。下面的範例用 jieba 斷詞，再交給 scikit-learn 計算權重，先準備 Python 3 與可安裝套件的環境，再執行範例。先安裝兩個套件：

`pip install jieba scikit-learn`

```python
import re

import jieba
from sklearn.feature_extraction.text import TfidfVectorizer

docs = [
"網站搬家前要整理舊網址並設定301轉址，避免網站流量流失。",
"關鍵字研究可以找出讀者的搜尋問題，再依關鍵字規劃文章主題。",
"圖片壓縮與延遲載入能改善網站速度，讓頁面更快顯示。",
]

## 小型停用詞清單，只排除這個範例中沒有區辨力的虛詞

stopwords = {"的", "要", "並", "再", "依", "與", "能", "讓", "更", "可以", "前"}

def tokenize(text):
    words = jieba.lcut(text)
    return [
    w for w in words
    if w.strip() # 去掉空白
    and re.search(r"\w", w) # 去掉純標點
    and w not in stopwords
    ]

vectorizer = TfidfVectorizer(
tokenizer=tokenize, # 改用 jieba 斷詞
token_pattern=None, # 已指定 tokenizer，明確停用預設的正則斷詞
lowercase=False,
norm="l2",
smooth_idf=True,
sublinear_tf=False,
)

X = vectorizer.fit_transform(docs) # 列 = 文件，欄 = 詞彙
terms = vectorizer.get_feature_names_out() # 每一欄對應的詞

print("矩陣大小(文件數, 詞彙數)：", X.shape)

for i, row in enumerate(X.toarray()):
    top_idx = row.argsort()[::-1][:3]
    top_terms = [(terms[j], round(row[j], 4)) for j in top_idx if row[j] > 0]
    print(f"文件 {i + 1} 最高權重詞：", top_terms)
```

`fit_transform` 會先在三份文件上建立詞彙表並計算每個詞的 IDF，再把文件轉成矩陣。矩陣的每一列是一份文件，每一欄是一個詞，`get_feature_names_out()` 回傳的順序就是欄的順序，所以 `terms[j]` 就是第 j 欄代表的詞。迴圈對每一列由大到小排序，取前三名，就是各篇的最高權重詞。

設定參數時有幾點要留意：

- **tokenizer 與 token_pattern**：`TfidfVectorizer` 預設的 `token_pattern` 是 `r"(?u)\b\w\w+\b"`，它只認 2 個字元以上、以空白或標點分隔的片段，沒有斷詞的中文整句會被當成一個詞。換成 jieba 的 `tokenize` 後把 `token_pattern` 設為 `None`，可以清楚表示不使用正則斷詞，也能避免執行時出現參數未使用的警告。
- **停用詞**：停用詞是分析時要排除、本身沒有區辨力的詞。範例只放一份看得到的小清單，處理自己的網站時，可以依產業用語增減；也可以用 `jieba.load_userdict()` 載入自訂詞典，讓品牌名稱、產品名稱或「延遲載入」這類專業詞不被切開([jieba GitHub](https://github.com/fxsjy/jieba))。
- **與手算的差異**：這裡的 TF 是原始次數，IDF 是平滑後加一的版本，最後再做 L2 正規化，所以數值不會等於前一節的 0.1622 或 0.2747，但「集中出現在單篇的詞分數較高」這個邏輯相同。若想對照手算，可設定 `smooth_idf=False`、`norm=None`，但 scikit-learn 的未平滑公式仍會加 1，TF 也還是原始次數，數值不會和手算完全一樣。

jieba 的詞典與 scikit-learn 版本更新後，斷出來的詞和同分詞的排序都可能改變，所以每個人跑出的詞彙數與排名不一定和別人完全一樣。需要重現結果時，記下兩個套件的版本與使用的自訂詞典。

### 新文章要沿用同一個詞彙表與 IDF，分數才有比較基礎

建立好的 vectorizer 已經記住了詞彙表和每個詞的 IDF。新增文章時，用 `transform` 套用同一組設定，就能和原本的文件放在同一個基準下比較：

```python
new_doc = ["網站改版後要檢查轉址設定與頁面速度。"]
X_new = vectorizer.transform(new_doc)
```

如果每篇文章都各自重新 `fit`，每次的詞彙表、欄位順序和 IDF 都不同，同一個詞在兩次計算中的 0.3 不代表同一件事，數字放在一起也無法比較。做文章分類時也一樣，vectorizer 只能在訓練資料上 `fit`，測試資料只做 `transform`。如果把測試資料也拿去算 IDF，測試集的資訊就會混進訓練過程，這種情況稱為資料洩漏，可能讓評估結果過度樂觀 ([scikit-learn：資料洩漏](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage))。

用 `transform` 處理新文件時，要檢查三種狀況：

- **未知詞**：新文章裡不在原本詞彙表中的詞會被直接忽略，不會產生新欄位。新文章大量出現新主題時，要把參考文件集補齊後重新 `fit`，再重算所有文件。
- **空文件**：斷詞、清除停用詞後一個詞都不剩，或所有詞都是未知詞時，這一列會全部是 0，無法取出高權重詞。用 `fit` 建立詞彙表時，如果所有文件都沒有留下任何詞，scikit-learn 則會直接報錯，指出詞彙表為空。
- **斷詞結果變動**：更換 jieba 版本、詞典或停用詞清單後，同一篇文章斷出來的詞可能不同，這時要用新設定重新 `fit` 整批文件，不要和舊結果混在一起比。

## tf idf 能幫忙找線索，但不能直接判斷文章品質

TF-IDF 算得快，結果也容易解釋，很適合拿來做第一輪盤點；但它在計算上有幾個限制，知道限制後，比較能判斷什麼時候需要搭配其他方法：

| 限制 | 會發生的狀況 | 可以考慮的處理方向 |
| --- | --- | --- |
| 詞袋模型不看詞序與同義語意 | 詞袋模型是把文件當成一袋詞、只數次數的表示法，「狗咬人」和「人咬狗」的向量一樣；「搜尋引擎優化」和「SEO」也會被當成兩個不同的詞 | 先用斷詞詞典固定詞界，再在前處理把同義詞映射成同一詞；或加入 `ngram_range` 保留部分詞序，需要比對語意時評估語意向量 |
| 語料庫影響 IDF | 只用 SEO 文章當語料時，「關鍵字」到處都是而被壓低；混入其他產業的文章後，它又可能被拉高 | 依分析目的選擇參考文件集，例如比較同類文章就用同一個分類的文章，並固定這批語料 |
| 長文或多主題文件 | 一篇長文同時寫網站搬家、圖片優化和 GA4，最高權重詞可能只反映其中一個段落 | 依 H2 或段落拆成多份文件再計算，或改用 `sublinear_tf=True` 減緩重複詞的影響 |
| 罕見錯字也會拿高分 | 「轉址」誤打成「轉止」，只出現一次，DF 很低，反而可能排進前幾名 | 計算前先清理錯字，或用 `min_df` 排除只出現在極少數文件的詞 |

做文件檢索時，也可以評估 BM25。BM25 是基於機率相關性框架發展的排序函數，也會運用詞頻與類似 IDF 的權重，會讓詞頻的加分逐漸飽和，並依文件長度調整分數([Robertson & Zaragoza, The Probabilistic Relevance Framework: BM25 and Beyond](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf))。BM25 或語意向量能不能做得更好，要依任務和資料實際測試，不同資料的結果可能不一樣。

### 拿來分析SEO內容時，別把高分詞變成必須重複的次數

在網站文章盤點中，TF-IDF 很適合用來找線索。舉例來說，把部落格所有文章轉成向量後，可以檢查哪些文章的高權重詞幾乎一樣，這可作為檢查主題重疊的線索；是否影響排名，還要查看同一查詢是否由多個網址競爭，以及各頁的搜尋意圖與成效；也可以依相似度分群，看看每個主題底下有哪些文章，還缺哪些子題。比較同一主題的兩篇文章時，高權重詞的差異也能看出用語是否一致，例如一篇寫「轉址」，另一篇寫「重新導向」。

但高分詞不能拿來當成「每個關鍵字要出現幾次」的標準。採用前面手算的相對詞頻版本時，TF 越高，代表這個詞在文件裡出現的比例越高，但沒有任何公開資料顯示某個關鍵字密度能保證 Google 排名。Google 的垃圾內容政策把在網頁上堆砌關鍵字或數字、試圖操縱排名的做法列為關鍵字填充([Google 搜尋垃圾內容政策](https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing))，Google 也建議內容以幫助讀者為優先([建立實用可靠且以使用者為優先的內容](https://developers.google.com/search/docs/fundamentals/creating-helpful-content))。

己見室小編建議可以從讀者的問題開始：先確認文章有沒有回答讀者真正想問的事，例如步驟是否完整、條件與例外是否交代清楚。內容確認完整後，再用 TF-IDF 檢查有沒有漏掉該主題常見的重要概念，或是不同文章之間的主題是否重疊。依這個順序修改，詞權重是用來找出缺口的參考，不必回頭逐一調整每個詞的出現次數。

## 常見問題

### 只有一篇文章，可以用 tf idf 找關鍵詞嗎

如果語料庫只有這一篇，又採用未平滑的 ln(N/DF)，N 和每個詞的 DF 都是 1，ln(1/1) = 0，所有詞的 TF-IDF 都會變成 0。改用 scikit-learn 預設的平滑公式，每個詞的 IDF 都會是 ln(2/2) + 1 = 1，工具確實會回傳分數，但這時排序完全由詞頻決定，因為沒有其他文件可以比較，分數無法反映詞的區辨力。

要從單篇文章找出有區辨力的詞，可以準備一批參考語料，例如同一網站的其他文章或同主題的文件，先用這批語料 `fit` 建立詞彙表與 IDF，再用 `transform` 處理這篇文章，讓 IDF 來自外部文件的分布。

### TF-IDF 可以計算兩篇文章有多相似嗎

可以，前提是兩篇文章都用同一個已 `fit` 的 vectorizer 轉成向量，也就是共用同一個詞彙表與 IDF，接著用 cosine similarity(餘弦相似度)比較兩個向量的方向。scikit-learn 的 `sklearn.metrics.pairwise.cosine_similarity` 可以直接計算；向量已經 L2 正規化時，兩者內積就等於餘弦相似度([scikit-learn cosine_similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html))。

這個相似度只反映兩篇文章用了多少相同的詞、權重分布是否接近。兩篇文章相似度很高，可以作為檢查主題重疊的線索，但不能據此證明抄襲或語意相同；換句話改寫的文章分數可能很低，而兩篇立場相反、用詞相近的文章分數也可能很高。

### TF-IDF 和語意向量有什麼不同

TF-IDF 是根據詞彙重疊來表示文件，語意向量(embedding)則是由語言模型根據上下文，把文字轉成能表示語意的數值向量。例如 [Sentence Transformers](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html) 可在本機載入模型產生向量與比較相似度。兩者在下面幾點有明顯差異：

| 比較面向 | TF-IDF | 語意向量 |
| --- | --- | --- |
| 可解釋性 | 每一欄對應一個詞，可以直接看出是哪些詞讓分數變高 | 每一維沒有直接對應的詞，比較難說明分數的來源 |
| 同義詞處理 | 用詞不同就視為不同，需要靠詞典統一 | 能捕捉部分同義或換句話說的關係，但也可能把字面相近、意思不同的內容判為接近，結果受模型與訓練資料影響 |
| 成本 | 不需要預訓練語言模型，以詞頻與 IDF 建立稀疏向量；資源需求受文件量與詞彙量影響 | 需執行語意模型，可在本機部署或呼叫 API；成本受模型大小、向量維度與資料量影響 |

需要精確比對詞彙、看出是哪些詞造成差異，或資料量大、預算有限時，TF-IDF 依然很實用；需要比對語意、處理大量換句話說的查詢時，可以評估語意向量。檢索系統也常把兩者混合使用，用關鍵詞比對確保找到詞彙相符的文件，再用語意向量補上用詞不同但語意相關的結果，實際效果仍要用自己的資料測試。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [scikit-learn：文字特徵擷取](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting)
- [scikit-learn：TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
- [jieba 官方專案](https://github.com/fxsjy/jieba)
- [scikit-learn：資料洩漏](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage)
- [Robertson 與 Zaragoza：BM25](https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf)
- [scikit-learn：cosine_similarity](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html)
- [Sentence Transformers：語意相似度](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html)
- [Google：搜尋運作方式](https://developers.google.com/search/docs/fundamentals/how-search-works)
- [Google：關鍵字填充政策](https://developers.google.com/search/docs/essentials/spam-policies#keyword-stuffing)
- [Google：以使用者為優先的內容](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
