# repository 中文怎麼翻？從儲存庫的意思到 Git 基本操作

[己見室原文](https://jikensitu.com/seo-knowledge/repository-guide/) · 2026-12-06 UTC · [主題參考](../../references/dev.md)

你可能在 GitHub 頁面看到 Create repository，在技術文件讀到 clone the repository，又在程式架構討論裡碰到 Repository Pattern，同一個英文字放在不同地方，看起來像平台，有時像資料夾，有時又像一層程式設計。其實 repository 的意思要看上下文決定。讀完你可以分清這三種用法，知道 Git 儲存庫比普通資料夾多保存了哪些東西，也能完成第一次建立、修改到同步的操作，並在公開專案前避開把密碼一起上傳的風險。

## repository 是什麼？先看它出現在哪裡

repository 的原意是存放東西的地方。中文常譯為儲存庫、存放處、倉庫或資料庫，技術文件裡最常見的是「儲存庫」，台灣和中國的 Git 教學也常譯成「版本庫」或「倉庫」。哪個譯法合適要看句子在講什麼：一般英文指實體或知識的存放處，Git 情境指版本控制的儲存庫，軟體架構文章談的則是一種資料存取設計。

| 出現情境 | 常見譯法 | 指的是什麼 | 例句 |
| --- | --- | --- | --- |
| 一般英文、學術或機構用語 | 存放處、倉庫、資料庫、典藏庫 | 集中保存物品、文獻或知識的地方 | The library is a repository of local history. |
| Git、GitHub、GitLab 等版本控制 | 儲存庫、版本庫、repo | 專案檔案加上完整修改歷史的集合 | Clone the repository to your computer. |
| 軟體架構、後端程式設計 | Repository 模式、資料存取層 | 把資料庫存取包起來，讓程式像操作集合一樣取用資料的設計 | Use a repository to query user records. |

在 GitHub、終端機指令或 README 裡看到 repository，幾乎都是第二種。程式碼裡的類別名稱叫 UserRepository、OrderRepository，通常是第三種。Martin Fowler 對 Repository 模式的定義是在領域層與資料對應層之間，用類似集合的介面存取領域物件([Martin Fowler](https://martinfowler.com/eaaCatalog/repository.html))，它跟版本控制沒有直接關係。

### Repo、Git 和 GitHub 分別是什麼

repo 是 repository 的簡稱，大家說「開一個 repo」「把 repo clone 下來」就是在講儲存庫。Git 是在你電腦上記錄檔案版本的工具。GitHub 是一個線上平台，可以託管 Git 儲存庫，另外提供 Issue、Pull Request、權限管理等協作功能，GitLab、Bitbucket 也屬於同一類平台。

拿一個小型形象網站來說：專案資料夾裡有 `index.html`、`style.css` 和幾張圖片，你在資料夾裡啟用 Git 後，它就成了一個本機的 Git 儲存庫；接著在 GitHub 建立一個同名 repo，把本機的版本推上去，同事就能從 GitHub 複製同一份儲存庫一起改。三者的關係是：Git 管版本，repository 存放檔案和歷史，GitHub 讓這份儲存庫有一個線上集合點。不用 GitHub 也能用 Git，只是少了線上分享與協作介面。

## Git repository 比一般專案資料夾多了什麼

一般以 `git init` 建立的非裸 Git 儲存庫，除了專案檔案，還多了一個隱藏的 `.git` 資料夾，裡面記錄每次提交的快照、作者、時間、分支和遠端位置。普通資料夾只看得到現在的檔案，Git 儲存庫則能回答「這行字是什麼時候、誰、為什麼改的」，也能把檔案還原到任何一個提交過的版本。執行 `git init` 會在資料夾裡建立這個 `.git` 子目錄，作為儲存庫的骨架([Git 官方文件](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository))。

用一個常見情境說明 commit、branch、merge 的用途。假設網站首頁標題原本是「台北牙醫診所」，行銷同事想改成「台北植牙與矯正專科診所」測試點擊率：

- **commit(提交)**：每改完一個完整段落就存一個帶說明的版本點，例如「首頁 title 改為植牙與矯正」。兩週後 GSC 顯示 CTR 下降、想改回原標題時，先保存尚未提交的修改，用 `git log` 找到舊提交，再用 `git restore --source=<提交代碼> index.html` 把這個檔案還原成那個版本，不用靠記憶或翻備份資料夾。
- **branch(分支)**：新標題還在測試時，可以開一條 `title-test` 分支修改，主分支 `main` 維持線上版本，兩邊互不干擾。
- **merge(合併)**：測試確定要採用新標題後，把 `title-test` 合併回 `main`，修改紀錄也會一起保留。

`git restore` 的 `--source` 參數可以指定要從哪個提交還原檔案([Git 官方文件](https://git-scm.com/docs/git-restore))。對 SEO 工作來說，這套紀錄在網站搬家、大量修改 title 或 meta description 後排名波動時特別有用，你可以直接比對哪一次提交改了什麼，再對照 GSC 的日期變化。

### 本機與遠端儲存庫為什麼要分開看

在這個本機開發流程中，commit 先記錄在自己電腦上的本機儲存庫；遠端儲存庫放在 GitHub 這類伺服器上，是團隊共用的那一份。兩者靠指令同步：`git push` 把本機提交送上遠端，`git fetch` 或 `git pull` 把遠端的新提交拿回本機。

判斷工作有沒有分享出去時，看的是遠端。你在本機 commit 了十次，只要還沒 push，同事和 GitHub 上都看不到。執行 `git status` 時若看到 `Your branch is ahead of 'origin/main' by 2 commits`，就表示與本機目前記錄的 `origin/main` 相比多了兩個提交；先執行 `git fetch` 更新遠端資訊，才能確認最新差異。反過來，同事先推了新提交，你直接 push 會被拒絕，需要先 fetch 並把對方的修改整合進來才能再推([Git 官方文件](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes))。

遠端儲存庫只保存已提交並推送的內容，尚未被追蹤且由 `.gitignore` 排除的檔案，以及還沒提交的修改，不會隨一般 push 上傳，網站資料庫和上傳的媒體檔通常也不放在 Git 裡，所以它能用來分享與保留版本歷史，但不能當成整個網站的完整備份。

## 第一次使用 repository 可以從建立與複製開始

起點不同，第一步就不同：手上已經有一個還沒用 Git 管理的專案資料夾，用 `git init` 把它變成儲存庫；要加入一個 GitHub 上已存在的專案，用 `git clone` 複製下來。一般未加淺層複製等選項的 clone 會建立資料夾、初始化 `.git`、下載歷史並取出預設分支的版本，還會自動把來源設定為名叫 `origin` 的遠端([Git 官方文件](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository))。

第一次在電腦上用 Git，要先設定提交者名稱與 Email，之後每個 commit 都會記下這組資訊([Git 官方文件](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup))：

“`git config --global user.name "你的名字"
git config --global user.email "you@example.com"`“

**情境 A：從既有專案資料夾建立新儲存庫**

1. 進入專案資料夾執行 `git init`，資料夾內會出現隱藏的 `.git`。
2. 執行 `git add index.html style.css` 指定要納入的檔案，再用 `git commit -m "初始版本"` 建立第一個提交。
3. 在 GitHub 建立一個空的 repo，複製它的網址，回到本機設定遠端並推送：

“`git remote add origin https://github.com/帳號/專案名稱.git
git branch -M main
git push -u origin main`“

`git branch -M main` 把本機分支命名為 `main`，讓這個範例統一使用 `main`；GitHub 的預設分支名稱也可由帳號或組織設定調整；`-u` 會記住本機 `main` 對應遠端 `origin/main`，之後直接打 `git push` 即可。

**情境 B：複製既有專案**

執行 `git clone https://github.com/帳號/專案名稱.git`，進入產生的資料夾後就能修改，`origin` 已經自動設定好。

**兩種情境之後的日常循環**

改完檔案後依序執行下面幾步，每一步都有可以確認的結果：

| 動作 | 指令 | 完成後會看到 |
| --- | --- | --- |
| 檢查狀態 | `git status` | 在 Changes not staged for commit 列出已修改但未加入的檔案；Untracked files 代表未追蹤檔案，簡短格式用 `??` 標示 |
| 加入提交範圍 | `git add index.html` | 再跑 `git status`，檔案列在 Changes to be committed 區塊，啟用預設色彩時通常顯示綠字 |
| 建立提交 | `git commit -m "修改首頁標題"` | 顯示提交代碼與變更行數，`git log` 最上方出現這筆紀錄 |
| 同步到遠端 | `git push` | 終端機顯示推送成功，GitHub 頁面出現最新提交訊息 |

`git status` 會把變更分成三類：已加入下次提交的(staged)、已修改但還沒加入的(unstaged)，以及 Git 尚未追蹤、也沒有被 `.gitignore` 排除的檔案(untracked)([Git 官方文件](https://git-scm.com/docs/git-status))。

push 前先檢查兩個基本條件：本機已設定遠端(clone 會自動設定，`git init` 則要自己 `git remote add`)，而且你的帳號對該遠端有寫入權限，只有讀取權限的話可以 clone、pull，但不能 push；成功推送也需要通過身分驗證，並符合遠端分支保護與提交歷史整合等規則([Git 官方文件](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes))。GitHub 已停用以帳號密碼驗證 Git 操作，用 HTTPS 時，在密碼欄位要輸入 Personal Access Token，或改用 SSH 金鑰；搭配 Git Credential Manager 可以讓電腦記住憑證([GitHub Docs](https://docs.github.com/en/get-started/git-basics/about-remote-repositories))。

不想用終端機的話，GitHub Desktop、VS Code 內建的原始碼控制面板，或 SourceTree 等圖形介面工具，背後執行的都是同一套動作，按鈕名稱通常就叫 Commit、Push、Pull。先理解上表四個步驟，換任何工具都能對得上。

### 公開程式碼前先排除密碼與客戶資料

建立 repo 時要選可見性：公開儲存庫網路上任何人都能看到，私人儲存庫只有你和被授權的人能存取，組織的擁有者則能看到組織內所有儲存庫([GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories))。網站專案即使設成私人，協作者、外包廠商和未來加入的成員都看得到完整歷史，所以「私人」只是縮小觀看範圍，密碼和客戶資料一樣不該進 repo。

實務上最容易出事的檔案有幾類：存放資料庫密碼與 API 金鑰的 `.env`、`wp-config.php` 這類設定檔、GA4 或 Search Console 的服務帳戶金鑰 JSON、匯出的客戶名單或訂單 CSV，以及資料庫備份檔。在第一次 `git add` 之前，先在專案根目錄建立 `.gitignore` 排除它們：

“`.env
.env.
wp-config.php
.key
service-account.json
/exports/
.sql`“

接著用 `git status` 確認這些檔案沒有出現在待提交清單中。日常操作也建議用 `git add 檔名` 指定檔案，少用 `git add .` 或 `git commit -a` 一次全加，這樣才看得清楚每次提交了什麼。

`.gitignore` 只對還沒被追蹤的檔案有效。檔案已經提交過，要先用 `git rm --cached 檔名` 取消追蹤，忽略規則才會生效([GitHub Docs](https://docs.github.com/en/get-started/git-basics/ignoring-files))。這一步只能讓之後的提交不再包含它，舊提交裡的內容仍然在歷史紀錄中，只要有人 clone 就拿得到。金鑰或密碼一旦推上遠端，最優先的處理是到對應服務撤銷或更換那組憑證，之後再視需要用 git-filter-repo 改寫歷史；改寫會改變引入敏感資料的提交及其後續受影響提交的代碼，所有協作者的副本與 fork 也要一併清理([GitHub Docs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository))。

## 常見問題

### Repository 一定只能存程式碼嗎

不一定。Git 儲存庫可以放任何文字檔，技術文件、Markdown 文章、網站設定、內容規劃表、設計規範都很常見；GitHub 也提供 Issue 與可連結儲存庫的 Projects 等協作功能。比較不適合直接放進去的是大型二進位檔和敏感資料：GitHub 對超過 50 MiB 的檔案會發出警告、會擋下超過 100 MiB 的檔案，並建議儲存庫大小控制在 1 GB 以內，大型影片、設計原始檔需要版本管理時，可以改用 Git LFS([GitHub Docs](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github))。素材是否能放進公開 repo，也要先確認圖片、字型的授權範圍。

### Repository Pattern 和 Git 儲存庫有關嗎

沒有關係，只是剛好同名。Repository Pattern 是程式架構裡的資料存取抽象，把查詢資料庫的細節包在一層介面後面，讓業務邏輯不用直接寫 SQL；Git 儲存庫則是保存檔案與版本歷史的地方。分辨的方法很簡單：文件在談 clone、commit、push、分支，指的是 Git 儲存庫；在談類別、介面、資料庫查詢、依賴注入，就是 Repository Pattern。

想進一步盤點網站的 SEO、AI Search 或數據追蹤現況，可前往 [己見室 JiKenSitu](https://jikensitu.com/)。

## 引用連結、參考連結

- [Martin Fowler Repository](https://martinfowler.com/eaaCatalog/repository.html)
- [Git-Basics-Getting-a-Git-Repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)
- [git-restore](https://git-scm.com/docs/git-restore)
- [Git-Basics-Working-with-Remotes](https://git-scm.com/book/en/v2/Git-Basics-Working-with-Remotes)
- [Getting-Started-First-Time-Git-Setup](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)
- [git-status](https://git-scm.com/docs/git-status)
- [about-remote-repositories](https://docs.github.com/en/get-started/git-basics/about-remote-repositories)
- [about-repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
- [ignoring-files](https://docs.github.com/en/get-started/git-basics/ignoring-files)
- [removing-sensitive-data-from-a-repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [about-large-files-on-github](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)
