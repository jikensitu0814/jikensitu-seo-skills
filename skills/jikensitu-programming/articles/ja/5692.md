# GitHub Copilot Code ReviewにMCPを導入するには？安全に管理できるチームのレビュー手順

[己見室原文](https://jikensitu.com/ja/digital-marketing-ja/github-copilot-code-review-mcp-ja/) · 2026-12-07 UTC · [主題參考](../../references/dev.md)

AIによるコードレビューを導入すると、Copilotは単一ファイルのdiffを素早く判断できても、issueの要件、社内のサービス一覧、アーキテクチャ上の決定を参照する必要があるPRでは、もっともらしくてもチームの文脈に合わない提案をすることがあります。GitHubは2026年7月29日、Copilot code reviewでAgent SkillsとMCPへの対応が一般提供（GA）になったと発表しました。チームのルールをSkillに書き、MCPを通じて外部の知識をレビューに取り込めます。code reviewからのMCPツール呼び出しは読み取り専用に制限されています。[公式発表](https://github.blog/changelog/2026-07-29-copilot-code-review-agent-skills-and-mcp-now-generally-available/)

この記事では、MCPがレビューの流れに与える影響から始め、設定する順序、検証方法、人による確認の仕組みを整理します。導入前に、どの判断を自動化し、どこを人が担うべきか考えるための手引きです。

## MCPはコードレビューに必要な文脈をどう補う？

MCP（Model Context Protocol）は、LLMが外部のツールやデータソースへ標準化された方法で接続するためのオープンなプロトコルです。Copilot code reviewにMCPを設定すると、同じPRをレビューするときにissueの説明、文書システム、サービス一覧、インシデント対応ツールなどから関連情報を取得し、コードの一部分だけに依存しない提案ができます。GitHubの公式説明にも、issue tracking、文書システム、service catalog、incident toolingなどの例が挙げられています。[Copilot code reviewにおけるMCPの説明](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/code-review)

Agent Skillsは別の面を補います。Skillは指示、スクリプト、資料をまとめたフォルダーで、中心となる指示は`SKILL.md`に置き、リポジトリの`.github/skills`の下に配置できます。Copilotが作業に関連するSkillだと判断すると、その指示を作業の文脈に取り込みます。code review用なら`code-review`のように用途が分かるディレクトリ名にすると、利用される可能性が高まります。[GitHubのAgent Skills文書](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

ただし、MCPとSkillで拡張できるからといって、すべての判断をagentに任せられるわけではありません。命名規則、必須テスト、logの形式、Schemaの項目漏れなど、条件が明確で検証でき、失敗しても影響が小さい確認が自動化に向いています。一方、アーキテクチャの選択、業務ロジックが要件に合うか、データの権限設計が安全かといった判断は、人が確認すべきです。agentに任せきりにすると、意味のうえではもっともらしくても、実務では間違った提案になりかねません。GitHubも、CopilotがPRのすべての問題を発見する保証はないため、人のレビューで補うよう明確に注意しています。[Copilot code reviewを検証するための公式の推奨事項](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/code-review)

### チームのルールをSkillにするには？

ルールをSkillにする価値があるかは、三つの問いで判断できます。明確な確認条件にできるか。diffと照らして直接判断できるか。間違ったときに戻しやすいか。この三つに当てはまるルールなら、Skillとして維持する意味があります。

- コードスタイル：命名規則、ファイル構成、コメント形式、importの順序などは、確認しやすい典型的なルールで、reviewerが細部の議論に費やす時間を減らせます。
- テストの基準：新しいhandlerに単体テストがあるか、共通部品を変更した際にsnapshotを更新したか、重要な経路のカバレッジが下限を維持しているかは、PRのファイル一覧と照らせます。
- セキュリティの確認：機密項目をマスクしたか、SQLにパラメータ化されたクエリを使ったか、外部APIにタイムアウトと再試行の上限を設定したかは、明確な条件やpatternで確認できます。

逆に、「アーキテクチャは妥当か」「この抽象化は過剰か」のように、ファイルをまたぐ考察や業務の背景が必要な判断は、Skillに書いても安定した結論を得にくく、システムをよく知るエンジニアに任せるほうがよいでしょう。

## MCPを使うレビュー設定の作り方

MCPによるレビューを設定する前に、リポジトリ単位で三つの点を洗い出します。接続する外部システム、Skillディレクトリの置き方、機密情報の保存場所です。順序を考えずに進めると、PRのレビュー時にtokenがない、Skillが対象外のファイルで誤って呼び出される、といった問題が起こりがちです。

1. Skillディレクトリを作る：リポジトリのルートに`.github/skills/<skill-name>/SKILL.md`を作成します。PRのレビュー用なら`code-review`のように用途を表す名前にします。ファイルには短い見出しと適用条件を書き、たとえば「PRで`/api/`以下のファイルを変更したら、エラー処理とlogを確認する」と記します。
2. MCP serversを設定する：Repository settings → Copilot → MCP serversを開き、JSONで使用するサーバーとツールを設定します。GitHub MCP serverとPlaywright MCP serverは標準で有効です。それ以外のサーバーは自分で設定を追加します。[設定場所とJSON形式](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
3. ツールの権限を絞る：各MCP設定の`tools`欄には、今回のレビューに必要なツールだけを許可します。Copilotは設定済みのツールを毎回の承認なしに自律的に使えるため、GitHubは読み取り専用の特定ツールをallowlistで許可する方法を勧めています。
4. 認証情報を保存する：MCPサーバーに変数、鍵、secretが必要なら、Repository settings → Secrets and variables → AgentsでAgents secretまたはvariableを作り、名前を`COPILOT_MCP_`で始めます。リモートMCPは現時点でOAuth認証に対応しないため、接続先の認証方式が利用できるか確認してください。[認証とsecretのルール](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)
5. レビュー結果を確認する仕組みを作る：PRでreviewerが「この提案にどのSkill／MCPの文脈が使われたか」を記録できるようにします。Copilot code reviewのコメントにはagent skillsやMCPを使ったかが表示されます。実際に呼び出したサーバーとツールは、PRのタイムラインにあるreview session logsで確認できます。[MCPの使用履歴を確認する方法](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)

GitHubの発表によると、Copilot code reviewによるMCPツール呼び出しは読み取り専用で、組み込みのGitHub MCP serverが使う既定のtokenも、現在のリポジトリへの読み取り権限だけを持ちます。これにより、レビュー用ツールが誤ってissueや文書を変更するリスクを抑えられます。ただし、より広い範囲のpersonal access tokenを別途設定するなら、最小権限の原則に沿って、アクセスできるリポジトリとツールを制限してください。

### 読み取り専用ツールで文脈を検証するには？

新しいMCPサーバーを接続するとき、最初からすべてのPRで使わないでください。まずagentを「読み取りと提案」だけに使い、取得した文脈がチームの実際の流れに合うか観察します。

最初にissueとPRの説明を読み、要件番号、受け入れ条件、関連する作業票を正しく引用できるか確認します。その後、社内の文書庫、サービス一覧、デザイン資料へと段階的に広げます。この段階では、データソース自体の信頼性を確かめることが重要です。Confluenceのページが古い、issueの説明が曖昧といった状態なら、agentは誤った情報を根拠にしてしまいます。

検証中も最終的に判断するのは人です。reviewerがagentの引用した外部の文脈を確認し、提案を採用するか決めます。誤報が安定して減り、Skillのルールが十分に明確になってから、そのサーバーを通常のレビュー範囲に含めましょう。

## 人による確認でレビューのリスクを減らすには？

MCPとSkillはレビューを速められますが、品質を決めるのは人による確認の仕組みです。導入前に、次のチェックリストで運用の細部を確認しましょう。

- 追跡可能性：採用したagentの提案は、使ったSkill、MCPの文脈、外部資料の版までたどれるようにします。誤判断の原因を素早く調べられます。
- 出典の表示：Copilotはコメントでagent skillsやMCPの使用を示します。チームのレビュー手順では、reviewerが出典を読んでから返答し、「AIが言ったから」を結論にしないようにします。
- 誤報への対応：labelやissueで誤報例を集めるなど、報告の手順を決めます。定期的にSkillの条件とMCPで取得する範囲を見直し、ルールを改善します。
- 例外のルール：セキュリティ修正、hotfix、データベース移行など、どのファイル、ブランチ、場面でagentの提案を採用しないか明記し、人による確認を中心に据えます。
- マージの責任：agentが何件提案しても、最終的なマージの決定はその領域に責任を持つエンジニアが行い、CODEOWNERSにも明記します。

導入初期は週に一度、agentの提案とreviewerの最終判断を数件のPRで比べ、Skillを改善する材料にするとよいでしょう。重い仕組みにする必要はありません。「agentが動いた」ことを「レビューが済んだ」ことと取り違えないための振り返りです。

## よくある質問

以下はGitHubの公式文書と、チーム運用で一般的な方法に基づく回答です。実際には、各リポジトリの権限設定と社内の方針を優先してください。

### MCPを使ったレビューでコードを直接変更できる？

Copilot code reviewのMCPツール呼び出しは読み取り専用に制限され、組み込みのGitHub MCP serverの既定のtokenにも、現在のリポジトリへの読み取り権限しかありません。そのため、code reviewがこれらのMCPツールを通じてコードを直接変更したり、commitを送ったりすることはありません。実務では、agentに提案や下書きを作らせ、開発者がIDEまたはPR画面で採用やマージを判断するのが安全です。ただし、これはcode reviewのMCPツール呼び出しについての説明です。ほかのCopilot機能や別途設定した連携の権限は、それぞれ確認してください。

### Skillにはどんなルールを置くべき？

Skillには、明確で検証可能、かつそのリポジトリに直接関係するルールが向いています。プロジェクトの命名規則、必須テスト、logの形式、APIのエラー処理、Schemaの項目確認などです。diffと照らして判断できるルールなら、agentも比較的安定した提案をしやすくなります。エンジニアリングの規範全文、会社の文化、チームをまたぐ手順まで一つのSkillに詰め込むのは勧めません。長すぎると焦点がぼやけ、一つのrepoに置いた横断的なルールは維持しにくくなります。原則として、一つのSkillには明確な確認目的を一つ置くと、変更を追いやすく、誤報時にも直すべき`SKILL.md`が分かります。

---

既存の開発工程にAI code reviewを導入したい、またはMCP、Skill、社内ルールを保守しやすいレビュー制度としてまとめたい場合は、[己見室 JiKenSitu](https://jikensitu.com/)でAIワークフローとコンテンツ管理のコンサルティングをご覧ください。「AIが使える」状態から「AIを管理して使える」状態へ、一緒に進めていきましょう。

## 公式資料のリンクはどこで確認できる？

- [Copilot code review：Agent skillsとMCPの一般提供開始（GitHub Changelog、2026-07-29）](https://github.blog/changelog/2026-07-29-copilot-code-review-agent-skills-and-mcp-now-generally-available/)：GAの範囲、読み取り専用のMCP呼び出し、コメントの表示、設定場所を確認する資料。
- [Configure MCP servers for your repository（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/configure-mcp-servers)：設定先、`tools`のallowlist、Agents secret、OAuthの制限、session logs、組み込みのGitHub MCPの権限を確認する資料。
- [About GitHub Copilot code review（GitHub Docs）](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/code-review)：Agent Skills／MCPの利用条件、外部の文脈の範囲、人による確認の必要性を確認する資料。
- [Adding agent skills for GitHub Copilot（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)：`.github/skills`と`SKILL.md`のSkill構成を確認する資料。
