# 使用 Co-op Translator 配合 AI 代理程式

翻譯儲存庫文件，並在來源變更時保持文件更新。
Co-op Translator 技能會提供步驟，讓代理程式檢視範圍、預覽
工作、進行翻譯，並檢查結果。

## 適用時機

| 要求 | 使用 Co-op Translator？ |
| --- | --- |
| 將連結的 Markdown 教材翻譯成多種語言 | 是：保留儲存庫版面，並檢閱輸出內容。 |
| 合併後更新現有翻譯 | 是：偵測遺漏或過時的檔案，並略過未變更的翻譯。 |
| 翻譯筆記本，同時保留程式碼儲存格和輸出內容 | 是：使用代理程式輔助內容 API 或已設定的提供者。 |
| 檢查翻譯是否最新，而不呼叫模型 | 是：執行確定性檢閱。 |
| 在聊天中翻譯一句短句 | 通常不需要工具。 |
| 本地化資源套件中的應用程式 UI 字串 | 請使用適用於該資源格式的工作流程。 |

文件大小沒有固定門檻。值得留意的訊號包括多個
檔案或語言、翻譯時必須保留的連結和程式碼，以及重複
更新。即使是小型儲存庫，也能受惠於同步。

## 安裝技能

套件位於
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
套件包含可攜式外掛程式資訊清單和一項技能。它需要具備本機檔案及
命令存取權限的代理程式。套件不會附帶 Python、模型憑證或
MCP 伺服器。

### Codex 外掛程式

在包含該外掛程式的簽出目錄中，註冊其市集並安裝：

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

套件在上游預設分支中提供後，便可透過遠端安裝
安裝：

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

稀疏路徑會將簽出範圍限制在市集和外掛程式檔案。測試尚未正式推出的套件時，請加入
`--ref <branch-or-tag>` 以便在套件尚未進入預設
分支前進行測試。

安裝後，請開啟新的代理程式工作階段。在支援的桌面用戶端中，
儲存庫市集也會在外掛程式瀏覽器中顯示該外掛程式。
如果變更沒有顯示，請按照外掛程式文件所述重新載入用戶端。

### 其他支援 Agent Skills 的用戶端

複製整個 `plugins/co-op-translator/skills/co-op-translator` 目錄
到用戶端支援的技能位置。請將 `references/` 與
`SKILL.md`一同放置。請按照用戶端的安裝指示操作；將技能放在
儲存庫的某處，並不保證用戶端會載入它。

對於使用 MCP 的用戶端，現有的 [MCP 伺服器](mcp.md) 提供相同的
翻譯 API。如果想使用工具呼叫而非本機 Python 命令，請另行設定。
。

## 要求代理程式翻譯

首次明確使用 Codex 外掛程式時：

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex 會將外掛程式技能名稱定為 `plugin-name:skill-name`。如果你複製的是
獨立技能，其名稱則為 `co-op-translator`。請使用
用戶端技能選擇器中顯示的名稱。

然後試試不提及產品名稱的要求：

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

此技能允許隱式呼叫。是否選用取決於
主機、要求和其他可用技能。安裝後技能便可使用；
但不保證每次翻譯要求都會選用它。

## 選擇由誰呼叫模型

| 模式 | 運作方式 | 憑證 |
| --- | --- | --- |
| 儲存庫批次處理 | Co-op Translator 會尋找檔案、呼叫提供者、寫入翻譯和新鮮度中繼資料。 | [Azure OpenAI、OpenAI 或 Anthropic](configuration.md) |
| 代理程式輔助內容 | 主機代理程式翻譯已準備好的 Markdown 或筆記本區塊；Co-op Translator 會重組內容。 | 無需另外提供 Co-op Translator LLM 金鑰 |
| 檢閱或試執行 | Co-op Translator 會檢查本機檔案或估算工作量。 | 無需提供者憑證 |

代理程式訂閱不會為儲存庫批次處理提供者憑證。
代理程式輔助內容不會建立儲存庫同步中繼資料。
代理程式輔助翻譯仍會佔用主機代理程式的模型用量。
儲存庫批次處理會使用已設定提供者的收費和配額。檢閱和
試執行不會呼叫翻譯模型，但要求代理程式執行這些操作
仍會使用該代理程式的用量額度。
圖片文字翻譯會使用 [已設定的圖片提供者](configuration.md#azure-ai-vision)。請參閱 [API](api.md) 和 [MCP 範例](mcp.md) 以了解確切的介面規格。

一般同步會重新翻譯過時檔案，並可能覆寫已接受的人工措辭。
請檢閱差異。能保留已接受修改的整合可選用
可選的 [翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 讓使用中的儲存庫清楚呈現工作流程

如果你的儲存庫已使用 Co-op Translator，請在用戶端實際讀取的代理程式指引中
加入簡短指示。例如：

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

這是供該儲存庫使用的路由提示。它不會安裝套件，也不會
在全域註冊技能。

## 安裝前的探索

以下是不同步驟：

1. **尋找專案.** 可搜尋的文件、套件中繼資料、來自
   使用儲存庫的連結，以及已發布的目錄清單，都能讓代理程式有機會
   找到 Co-op Translator。
2. **安裝或啟用整合.** 使用者或代理程式會透過
   受支援的安裝途徑載入技能。
3. **為工作選用技能.** 主機會查看技能描述，並可為
   相符的要求選用它。

單靠 README 的變更，無法讓每個代理程式都找到並安裝工具。
儲存庫市集是發佈途徑，而非公開目錄清單。
在公開目錄刊登需要另外提交並經過審核。請參閱
[外掛程式維護](agent-plugin-maintenance.md) 以了解套件製作和驗證。