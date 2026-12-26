# 使用 Co-op Translator 搭配 AI 代理程式

翻譯儲存庫文件，並在來源變更時持續更新。
Co-op Translator 技能提供代理程式檢視範圍、預覽
工作、進行翻譯並檢查結果的步驟。

## 適用時機

| 請求 | 使用 Co-op Translator？ |
| --- | --- |
| 將連結的 Markdown 教學文件翻譯成多種語言 | 是：保留儲存庫的目錄結構並檢查輸出結果。 |
| 合併後更新現有翻譯 | 是：偵測缺少或過時的檔案，並略過未變更的翻譯。 |
| 翻譯筆記本，同時保留程式碼儲存格和輸出內容 | 是：使用代理程式輔助的內容 API 或已設定的提供者。 |
| 檢查翻譯是否最新，但不呼叫模型 | 是：執行確定性檢查。 |
| 在聊天中翻譯一句簡短的句子 | 通常不需要工具。 |
| 在資源套件中將應用程式 UI 字串在地化 | 請使用適用於該資源格式的工作流程。 |

沒有固定的文件大小門檻。值得參考的指標包括多個
檔案或語言、需要在翻譯後保留的連結和程式碼，以及重複的
更新。即使是小型儲存庫，也可能受益於同步。

## 安裝技能

套件位於
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
其中包含可攜式外掛程式資訊清單和一項技能。它需要能夠存取
本機檔案和命令的代理程式。套件不包含 Python、模型憑證或
MCP 伺服器。

### Codex 外掛程式

在包含該外掛程式的檢出目錄中，註冊其市集並進行安裝：

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

套件在上游預設分支中開放使用後，也可以透過遠端安裝
來安裝：

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

稀疏路徑會將檢出範圍限制在市集和外掛程式檔案。測試尚未合併至預設
`--ref <branch-or-tag>` 分支的套件時，請加入
。

安裝後，請開啟新的代理程式工作階段。在支援的桌面用戶端中，
儲存庫市集也會在外掛程式瀏覽器中顯示該外掛程式。
如果變更沒有顯示，請依照用戶端的外掛程式文件重新載入用戶端。

### 其他支援 Agent Skills 的用戶端

複製完整的 `plugins/co-op-translator/skills/co-op-translator` 目錄
到用戶端支援的技能位置。請保留 `references/` 與
`SKILL.md`相同。請依照用戶端的安裝說明操作；將技能放在儲存庫中的
某個位置，並不保證用戶端會載入它。

對於使用 MCP 的用戶端，現有的 [MCP 伺服器](mcp.md) 提供相同的
翻譯 API。若想使用工具呼叫而非
本機 Python 命令，請另外設定。

## 請代理程式進行翻譯

使用 Codex 外掛程式時，可明確提出以下首次使用請求：

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex 會將外掛程式技能識別為 `plugin-name:skill-name`。如果您複製的是
獨立技能，其名稱則為 `co-op-translator`。請使用
用戶端技能選擇器中顯示的名稱。

接著試著提出不含產品名稱的請求：

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

此技能允許隱式呼叫。是否選取此技能取決於
宿主環境、請求內容，以及其他可用技能。安裝會讓技能
可供使用，但不保證每次翻譯請求都會選取它。

## 選擇由誰呼叫模型

| 模式 | 運作方式 | 憑證 |
| --- | --- | --- |
| 儲存庫批次作業 | Co-op Translator 會尋找檔案、呼叫提供者、寫入翻譯和新鮮度中繼資料。 | [Azure OpenAI、OpenAI 或 Anthropic](configuration.md) |
| 代理程式輔助內容 | 宿主代理程式翻譯已準備好的 Markdown 或筆記本區塊；Co-op Translator 會重建內容。 | 不需要 Co-op Translator 專用的 LLM 金鑰 |
| 檢查或試執行 | Co-op Translator 會檢查本機檔案或估算工作量。 | 不需要提供者憑證 |

代理程式訂閱不會提供儲存庫批次作業所需的提供者
憑證。代理程式輔助內容不會建立儲存庫同步中繼資料。
代理程式輔助翻譯仍會使用宿主代理程式的模型用量。
儲存庫批次作業會使用已設定提供者的計費額度和配額。檢查和
試執行不會呼叫翻譯模型，但請代理程式執行這些作業
仍會使用該代理程式的額度。
圖像文字翻譯會使用 [已設定的圖像提供者](configuration.md#azure-ai-vision)。請參閱 [API](api.md) 和 [MCP 範例](mcp.md) 以了解確切的介面規格。

一般同步作業會重新翻譯過時的檔案，並可能覆寫已接受的
人工措辭。請檢查差異。能保留已接受編輯內容的整合功能可以
使用選用的 [翻譯狀態提供者](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## 讓使用端儲存庫中的工作流程清楚可見

如果您的儲存庫已使用 Co-op Translator，請在用戶端實際讀取的
代理程式指引中加入簡短說明。例如：

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

這是提供給該儲存庫的路由提示。它不會安裝套件，也不會
在全域註冊技能。

## 安裝前的探索

這些是不同的步驟：

1. **找到專案.** 可搜尋的文件、套件中繼資料、來自
   使用端儲存庫的連結，以及已發布的目錄清單，能讓代理程式有機會
   找到 Co-op Translator。
2. **安裝或啟用整合功能.** 使用者或代理程式透過
   支援的安裝途徑載入技能。
3. **為工作選取技能.** 宿主環境會看到技能的描述，並可針對符合的
   請求選取技能。

僅修改 README 並不能讓每個代理程式都找到並安裝工具。該
儲存庫市集是散布途徑，而非公開目錄清單。
公開目錄的發布需要另外提交並經過審核。請參閱
[外掛程式維護](agent-plugin-maintenance.md) 了解封裝和驗證方式。