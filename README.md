# 己見室文章知識庫

<p align="center">
  <a href="https://jikensitu.com/"><img src="cover.png" width="320" alt="己見室拿著放大鏡查閱程式、搜尋與行銷知識"></a>
</p>

[己見室官網](https://jikensitu.com/) · [日本語サイト](https://jikensitu.com/ja/) · [跨領域 Skill](skills/jikensitu-knowledge/SKILL.md) · [下載完整知識庫](https://github.com/jikensitu0814/jikensitu-seo-skills/archive/refs/heads/main.zip)

「上週有下單，怎麼 GA4 多算一筆？」先從數據分析查購買事件怎麼送出，接著比對訂單編號，再測一次重新整理成功頁。你可以沿著下方主題自己查，也可以讓 AI 讀取同一份資料，說明該查哪裡、如何判斷，以及答案來自哪一段。

這裡收錄己見室 595 篇可離線閱讀的文章正文，包含 314 篇繁中與 281 篇日文。每個領域都有自己的作答流程、按任務整理的判斷方法，以及可回查的原文段落。官網連結保留在每篇文章頂端，方便核對後續更新。

## 依問題找資料

| 領域 Skill | 適用問題 | 繁中 | 日文 |
|---|---|---:|---:|
| [行銷策略](skills/jikensitu-marketing/SKILL.md) | 品牌定位、會員分群、社群廣告、電商選擇與活動規劃 | 60 | 54 |
| [SEO](skills/jikensitu-seo/SKILL.md) | 搜尋意圖、索引、排名、技術 SEO、站內連結、多語系與內容優化 | 97 | 93 |
| [程式開發](skills/jikensitu-programming/SKILL.md) | Python、TF-IDF、API 串接、Git、CSS、HTML、Markdown、程式助理與前端實作 | 18 | 15 |
| [數據分析](skills/jikensitu-analytics/SKILL.md) | GA4、GTM、UTM、轉換、事件、成效報表與歸因 | 38 | 36 |
| [網站維運](skills/jikensitu-web/SKILL.md) | 網域、DNS、SSL、主機、CMS、WordPress 與網站建置 | 54 | 48 |
| [AI 工具與搜尋](skills/jikensitu-ai/SKILL.md) | AI 工具選型、提示詞、GEO、AI Overviews、模型引用與工作流程 | 47 | 35 |

## 從問題走到答案

### 行銷｜半年沒回來的會員，都該發折價券嗎？

先看商品的回購週期。以同一基準日算出距離上次消費的天數，再比較購買次數與消費金額。原本每月回購的顧客和一年才買一次的顧客，即使半年都沒下單，也值得分開測試。

[會員分群判斷方式](skills/jikensitu-marketing/references/strategy.md) · [RFM 計算與範例](skills/jikensitu-marketing/articles/zh/RFM-會員分群與行銷應用.md)

### SEO｜新文章沒出現在搜尋結果，該先改標題嗎？

先查 Search Console 的網址檢查結果。若 Google 無法抓取，先查回應狀態和 robots.txt。若能抓取但尚未收錄，再查 noindex、標準網址與站內連入。已經有曝光時，再回頭比對查詢意圖與標題。

[檢索與索引排查](skills/jikensitu-seo/references/technical.md) · [主題群集教學](https://jikensitu.com/seo-knowledge/topic-clusters/) · [內部連結教學](https://jikensitu.com/seo-knowledge/internal-links-optimize/)

### 程式｜Python 算中文 TF-IDF，為什麼有些詞消失了？

先印出斷詞結果，再檢查停用詞與向量器的分詞設定。如果單字有保留價值，核對預設規則是否已將它排除。用三份短文件比對詞彙表，最後再套到完整文章。

[Python 與 API](skills/jikensitu-programming/references/python.md) · [斷詞、公式及 Python 範例](skills/jikensitu-programming/articles/zh/TF-IDF-與-Python-中文關鍵詞提取.md)

## 讓 AI 使用

下載並解壓整份專案。讓能讀取本機檔案的 AI 開啟 [jikensitu-knowledge](skills/jikensitu-knowledge/SKILL.md)，保留 skills 下七個同層資料夾。只需要單一領域時，可單獨複製該領域的整個資料夾到代理的技能目錄。

- SKILL.md 負責選擇資料、安排判斷順序與回答格式。
- references 放 17 份任務指南，列出判斷條件與適用文章。跨領域入口另外保留[原有文章連結分析](skills/jikensitu-knowledge/references/example.md)。
- articles 依 zh、ja 分開保存 Markdown 正文。檔名依文章主題命名，例如 [5W1H分析法](skills/jikensitu-marketing/articles/ja/5W1H分析法.md)。

可以直接這樣問 AI：

> 請讀己見室數據分析 Skill。GA4 出現重複購買，請用本機文章說明如何比對 transaction_id 和 GTM 觸發次數，給我一個重新整理成功頁的測試，附上依據的小節和官網網址。

## 離線查段落

在專案根目錄用 Python 3 執行下列任一指令。關鍵詞以空格分隔，預設查繁中。搜尋會列出最多三篇相關文章的路徑、段落及原文網址，無需 API 金鑰。

```bash
python search.py RFM 會員
python search.py --domain seo robots.txt noindex
python search.py --domain programming padding 左右
python search.py --domain analytics purchase transaction_id
python search.py --lang ja 内部リンク
```

## 資料範圍

2026-12-22 從己見室公開文章整理文字、清單、表格與程式範例。圖解、影片與互動工具請回官網查看。596 筆已發布文章中，[繁中 PageSpeed Insights API 欄位頁](https://jikensitu.com/python_tool/page-speed-insight-api-feedback-data/) 當時沒有正文，僅保留在原始索引。工具介面、價格和補助資格請依使用時的官方公告核對。
