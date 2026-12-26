# 使用 Co-op Translator 與 AI 代理

翻譯儲存庫文件，並在來源變更時保持內容更新。
Co-op Translator 技能會提供代理檢查範圍、預覽
工作、進行翻譯及檢查結果的步驟。

## 何時使用

| 請求 | 使用 Co-op Translator？ |
| --- | --- |
| 將連結的 Markdown 教學文件翻譯成多種語言 | 是：保留儲存庫的目錄結構並檢查輸出內容。 |
| 合併後更新現有翻譯 | 是：偵測缺漏或過時的檔案，並略過未變更的翻譯。 |
| 翻譯筆記本，同時保留程式碼儲存格和輸出內容 | 是：使用代理輔助內容 API 或已設定的提供者。 |
| 檢查翻譯是否為最新版本，而不呼叫模型 | 是：執行確定性檢查。 |
| 在聊天中翻譯一句短句 | 通常無需使用工具。 |
| 將資源套件中的應用程式 UI 字串本地化 | 使用適用於該資源格式的工作流程。 |

文件大小沒有固定門檻。實用的判斷訊號包括多個
檔案或語言、必須在翻譯後保留的連結和程式碼，以及重複
更新。小型儲存庫也可能受惠於同步。

## 安裝技能

套件位於
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
套件包含可攜式外掛程式資訊清單和一項技能。它需要代理具備
本機檔案和命令存取權限。套件不包含 Python、模型憑證或
MCP 伺服器。

### Codex 外掛程式

在包含該外掛程式的工作副本中，註冊其市集並安裝：

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

套件在上游預設分支中提供後，便可以遠端安裝：
可使用：

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

稀疏路徑會將工作副本限制在市集和外掛程式檔案。測試尚未到達預設
`--ref <branch-or-tag>` 分支的套件時，請加入
分支。

安裝後開啟新的代理工作階段。在支援的桌面用戶端中，
儲存庫市集也會在外掛程式瀏覽器中顯示該外掛程式。
如果變更沒有顯示，請按照用戶端外掛程式文件所述重新載入用戶端。

### 其他支援 Agent Skills 的用戶端

將完整的 `plugins/co-op-translator/skills/co-op-translator` 目錄
複製到用戶端支援的技能位置。請將 `references/` 與
`SKILL.md`放在一起。請按照用戶端的安裝指示操作；將技能放在
儲存庫的某個位置，並不保證用戶端會載入該技能。

對於使用 MCP 的用戶端，現有的 [MCP 伺服器](mcp.md) 提供相同的
翻譯 API。如果想使用工具呼叫而非
本機 Python 命令，請另外進行設定。

## 要求代理進行翻譯

首次使用 Codex 外掛程式時，可以明確提出以下要求：

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex 會將外掛程式技能標示為 `plugin-name:skill-name`。如果你複製的是
獨立技能，其名稱則為 `co-op-translator`。請使用
用戶端技能選擇器顯示的名稱。

然後試試不提產品名稱的請求：

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

此技能允許隱式呼叫。是否選取此技能，取決於
主機、請求及其他可用技能。安裝後技能便可使用；但不保證每次翻譯請求
都會選取該技能。

## 選擇由誰呼叫模型

| 模式 | 運作方式 | 憑證 |
| --- | --- | --- |
| 儲存庫批次處理 | Co-op Translator 會尋找檔案、呼叫提供者、寫入翻譯和新鮮度中繼資料。 | [Azure OpenAI、OpenAI 或 Anthropic](configuration.md) |
| 代理輔助內容 | 主機代理會翻譯已準備好的 Markdown 或筆記本區塊；Co-op Translator 會重建內容。 | 無需另外提供 Co-op Translator 的 LLM 金鑰 |
| 檢查或試執行 | Co-op Translator 會檢查本機檔案或估算工作量。 | 無需提供者憑證 |

代理訂閱不會提供儲存庫
批次處理所需的提供者憑證。代理輔助內容不會建立儲存庫同步中繼資料。
代理輔助翻譯仍會消耗主機代理的模型用量。
儲存庫批次處理會使用已設定提供者的計費額度和配額。檢查和
試執行不會呼叫翻譯模型，不過要求代理執行這些操作
仍會使用該代理的可用額度。
圖像文字翻譯會使用 [已設定的圖像提供者](configuration.md#azure-ai-vision)。請參閱 [API](api.md) 和 [MCP 範例](mcp.md) 以了解確切的規格。

一般同步會重新翻譯過時的檔案，並可能覆寫已接受的
人工措辭。請檢查差異。能保留已接受編輯內容的整合方式可以使用可選的
翻譯狀態提供者 [。](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 在使用該工具的儲存庫中讓工作流程清晰可見

如果你的儲存庫已使用 Co-op Translator，請在用戶端實際讀取的代理指引中
加入簡短指示。例如：

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

這是供該儲存庫使用的路由提示。它不會安裝套件，也不會在全域
註冊技能。

## 安裝前的探索

這些是不同的步驟：

1. **尋找專案.** 可供搜尋的文件、套件中繼資料、來自
   使用該工具的儲存庫的連結，以及已發布的目錄列表，都能讓代理有機會
   發現 Co-op Translator。
2. **安裝或啟用整合.** 使用者或代理透過
   受支援的安裝途徑載入技能。
3. **為工作選取技能.** 主機會讀取技能描述，並可為符合條件的
   請求選取該技能。

單憑 README 的變更，無法讓每個代理都發現並安裝工具。
儲存庫市集是一種發佈途徑，不是公開目錄列表。
公開目錄的發佈需要另外提交申請並接受審核。請參閱
[外掛程式維護](agent-plugin-maintenance.md) 以了解套件封裝和驗證。