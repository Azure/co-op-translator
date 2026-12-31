# Co-op Translator

隨着原始內容演進，讓多語言 GitHub 文件保持最新。

Co-op Translator 會偵測原始內容的變更、更新過時的翻譯，並保留 Markdown、Jupyter notebook 和圖片的連結與結構。

**使用 AI 代理程式?** 安裝 [Co-op Translator 技能](./docs/agents.md) 以翻譯儲存庫文件、同步已變更的檔案，以及檢閱結果。當需要處理多種語言、已連結的文件或定期更新，並希望有可重複使用的工作流程時，請使用此技能。

使用 **Azure OpenAI、OpenAI 或 Anthropic**. 圖片翻譯預設使用 **Azure OpenAI 上的 GPT-6.1 Terra**. 它會在一次請求中讀取並翻譯文字，然後由現有的轉譯器將文字放回原始圖片。 [設定 Terra，或選用 Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

設定好 Document Intelligence 認證後，如果 Azure OpenAI 傳回的圖片回應無效，系統會針對該圖片和語言重試，並分別使用 OCR 和文字翻譯。

> [!WARNING]
> **從 0.24.x 升級** — 如果未選取圖片提供者，圖片翻譯工作現在會將完整圖片傳送至 Azure OpenAI。升級前請設定 Terra 部署，或設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 以分開執行 OCR。若要暫時保留先前的提供者，請明確設定 `azure_computer_vision` 。Microsoft 將於 [2028 年 9 月 25 日停止支援 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)。純文字工作不受影響。

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python 套件](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![容器：GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![授權：MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![每月下載次數](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[快速入門](#get-started)** · **[查看實際儲存庫](#see-co-op-translator-in-real-repositories)** · **[閱讀文件](https://azure.github.io/co-op-translator/)**

## 先看看成果，再試用

查看以下項目中 Co-op Translator 的實際應用： **AI Agents for Beginners**: 同一個 README 章節的英文和韓文版本。

| 英文 | 韓文 |
| --- | --- |
| [![英文 README：開始使用](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![韓文 README：開始使用](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[英文原文](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [韓文翻譯](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[試用簡單的翻譯範例](./docs/first-translation.md)**: 無需認證即可預覽兩個 Markdown 檔案、翻譯檔案、編輯原始內容，並檢視翻譯差異和審核結果。

CLI 會更新已變更的檔案，並略過未變更的翻譯。

**手動編輯翻譯?** 原始內容變更時，預設的 CLI 和 Actions 工作流程會重新翻譯整個受影響的檔案，並可能覆寫你撰寫的內容。合併前請檢閱每次更新。若要在 Markdown 區塊層級保留已接受的人工編輯，需要使用選用的 [Python API 翻譯狀態提供者](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python 整合可選用獨立的 [用於 Markdown 復原的 Azure 部署](./docs/api.md#configure-markdown-recovery-models).

## 為何選用 Co-op Translator？

模型傳回文字後，翻譯工作並未完成。每次原始內容變更後，儲存庫規模的文件都需要保持完整、易於瀏覽並同步更新。

| 問題 | Co-op Translator 的協助方式 |
| --- | --- |
| 原始內容不斷變更 | 原始內容雜湊值和按語言分類的中繼資料可識別過時檔案，並略過未變更的翻譯。 |
| 長篇文件無法在一次可靠的模型回應中處理 | Markdown 會分割成易於處理的區塊，失敗的部分則會重試並重新分塊。 |
| 模型可能會更改 Markdown 結構或連結目的地 | 結構檢查和以剖析器為基礎的保護機制可保留 Markdown URL、程式碼和 Markdown 結構。 |
| 連結必須符合已翻譯的儲存庫目錄樹 | Markdown、notebook、圖片和 README 檔案的相對連結會重新編寫以配合 `translations/<lang>/...`. |
| 儲存庫不只有文字內容 | 一個工作流程即可處理 Markdown、Jupyter notebook、圖片文字和儲存庫層級的檢閱。 |

## 查看實際儲存庫中的 Co-op Translator

Co-op Translator 曾用於 Microsoft 開放原始碼學習儲存庫，這些儲存庫包含課程、程式碼範例、連結、notebook 和支援資產。

| 儲存庫 | 翻譯 |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [瀏覽翻譯](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [瀏覽翻譯](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [瀏覽翻譯](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>探索更多 Microsoft 多語言學習儲存庫</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## 快速入門

安裝 Co-op Translator，並在尚未設定提供者認證的情況下預覽工作：

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

設定 [Azure OpenAI、OpenAI 或 Anthropic 認證](./docs/configuration.md)，然後執行翻譯和確定性檢閱：

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

首次執行時，請從 [選擇工作流程](./docs/workflows.md)開始。此指南會比較本機翻譯、Python 自動化、GitHub Actions、容器，以及代理程式或編輯器整合。

如要為使用自訂翻譯資料夾的文件網站翻譯，請使用
`translate -r docs --translations-dir i18n -l "ko" -md` 將內容寫入
`docs/i18n/ko/`。請參閱 [CLI 參考](./docs/cli.md#common-examples) 了解路徑規則。

如要處理較大的文字批次，請使用 `translate -l "ko ja" -md --concurrency 4` 一次最多處理四個檔案的/語言翻譯。預設值為一。請參閱 [文字並行處理](./docs/cli.md#text-concurrency) 了解適用範圍和用法。

想先建立翻譯提取要求？請按照 [你的第一個 README 翻譯 PR](./docs/github-actions.md#your-first-readme-translation-pr)中的步驟：選擇一種語言、預覽工作，然後產生並檢閱 README 翻譯，再進行合併。無需設定圖片服務。

## 運作方式

1. **規劃:** 掃描儲存庫、標準化語言代碼，並識別新增或過時的原始內容。
2. **翻譯:** 使用已設定的提供者處理 Markdown、notebook 儲存格和圖片文字。MCP 主機代理程式可翻譯 Markdown 和 notebook 區塊。
3. **保留結構:** 保護程式碼和 URL 目的地，然後重新編寫相對路徑以配合已翻譯的儲存庫目錄樹。
4. **追蹤和檢閱:** 儲存按語言分類的中繼資料，讓之後的執行可以略過未變更的檔案，並回報缺少、過時或結構不完整的翻譯。

翻譯內容會保留在儲存庫中，方便檢閱、建立版本，以及隨原始內容一併更新。

原始檔案和 notebook 儲存格現在使用 SHA-256。升級時，舊的 MD5 中繼資料會令翻譯一次性標記為過時。執行付費翻譯批次前，請使用 `translate -l "ko" -md --dry-run` 預覽受影響的檔案。

按語言分類的中繼資料會追蹤翻譯是否最新；進一步了解 [如何將翻譯作為有版本控制的軟件資產管理](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## 選擇介面

| 介面 | 最適合用途 | 指南 |
| --- | --- | --- |
| CLI | 本機儲存庫操作和指令碼 | [CLI 參考](./docs/cli.md) |
| Python API | 應用程式和自訂自動化 | [Python API](./docs/api.md) |
| MCP 伺服器 | 代理程式和編輯器工作流程，包括由主機代理程式翻譯 Markdown 和 notebook 區塊 | [MCP 伺服器](./docs/mcp.md) |
| GitHub Actions | 在 CI 中翻譯儲存庫 | [GitHub Actions](./docs/github-actions.md) |
| 容器 | 隔離式或可重複執行的 CLI 工作 | [快速執行](#container) |

### 容器

使用 Bash 或 Zsh 快速執行容器：

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

使用 PowerShell 快速執行容器：

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## 獲 Microsoft 推介

- **Microsoft「AI 的未來」系列:** [透過 Co-op Translator 解鎖全球協作：使用 Azure AI Foundry 自動翻譯 Markdown 和圖片](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **於 Microsoft 開啟:** [透過 Co-op Translator 提升多語言易用性：Phi-3 Cookbook 個案研究](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [解鎖多語言翻譯新境界：透過 Azure 深入了解 Co-op Translator](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![於 Microsoft 開啟：Co-op Translator 和 Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## 個案研究和工程深入探討

### 個案研究

- [使用 Co-op Translator 自動翻譯 Markdown 和圖片：Phi-3 Cookbook 個案研究](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [不到一天內翻譯 AI 和 ML for Beginners 課程](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### 工程深入探討

- [重新思考文件翻譯：將翻譯視為有版本控制的軟件資產](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [修正 AI 翻譯中的 Markdown 錯誤：強化正式環境的處理流程](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## 文件

- [文件網站](https://azure.github.io/co-op-translator/)
- [選擇工作流程](./docs/workflows.md)
- [設定](./docs/configuration.md)
- [Azure AI 設定](./docs/azure-ai-setup.md)
- [CLI 參考](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP 伺服器](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README 語言範本](./docs/readme-languages-template.md)
- [支援的語言](./docs/supported-languages.md)
- [疑難排解](./docs/troubleshooting.md)

### Microsoft 專用指南

> [!NOTE]
> 僅適用於 Microsoft「For Beginners」儲存庫的維護者。

- [更新「其他課程」清單](./docs/microsoft-beginners.md)

## 支援的語言和複製儲存庫

Co-op Translator 支援 50 多種語言和地區代碼。展開此部分以瀏覽已翻譯的 README 檔案，並了解如何在不複製翻譯資產的情況下複製儲存庫。

<details>
<summary>查看支援的語言和 sparse-checkout 指示</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體（香港）)](./README.md) | [中文 (繁體（澳門）)](../zh-MO/README.md) | [中文 (繁體（台灣）)](../zh-TW/README.md) | [克羅地亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [意大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [尼日利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯語 (波斯文)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛文尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [斯瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [他加祿語 (菲律賓語)](../tl/README.md) | [泰米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製儲存庫?**
>
> 此儲存庫包含 50 多種語言的翻譯，大幅增加了下載大小。如要在不下載翻譯的情況下複製儲存庫，請使用稀疏簽出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 這樣你就能取得完成課程所需的一切，而且下載速度會快得多。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## 參與貢獻

懂得某種語言，並發現翻譯問題？ [無需編寫程式碼，作出你的首次貢獻](./CONTRIBUTING.md#your-first-contribution-no-coding-required) 分享範例或審閱建議的修正。

請參閱 [CONTRIBUTING.md](./CONTRIBUTING.md) 以了解開發環境設定、編碼慣例及提取要求指引。

[![co-op-translator 貢獻者](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## 行為守則

本專案採用 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/).
如需更多資訊，請參閱 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 負責任的 AI

Microsoft 致力協助客戶負責任地使用 AI 產品、分享我們的經驗，並透過透明度說明和影響評估等工具建立互信合作關係。你可以在以下位置找到這些資源： [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft 的負責任 AI 方針以我們的 AI 原則為基礎，涵蓋公平性、可靠性與安全性、私隱與保安、包容性、透明度及問責性。

大型自然語言、圖像及語音模型（例如本範例所用的模型）有可能以不公平、不可靠或冒犯的方式運作，從而造成傷害。請參閱 [Azure OpenAI 服務透明度說明](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) 以了解相關風險和限制。

建議的風險緩解方法，是在你的架構中加入安全系統，以偵測和防止有害行為。 [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) 提供獨立的防護層，可在應用程式和服務中偵測有害的使用者生成及 AI 生成內容。Azure AI Content Safety 包含文字和圖像 API，讓你偵測有害內容。我們亦提供互動式 Content Safety Studio，讓你檢視、探索及試用範例程式碼，以偵測不同模態中的有害內容。以下的 [快速入門文件](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) 會引導你向服務發出要求。

另一個需要考慮的方面是整體應用程式效能。對於多模態及多模型應用程式，我們所指的效能，是系統的表現符合你和使用者的期望，包括不會產生有害輸出。使用 [生成品質、風險及安全指標](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

評估整體應用程式的效能十分重要。你可以在開發環境中使用 [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)評估 AI 應用程式。提供測試資料集或目標後，系統便會透過內置評估器或你選擇的自訂評估器，量化生成式 AI 應用程式的生成結果。如要開始使用 prompt flow SDK 評估系統，請參閱 [快速入門指南](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)。執行評估後，你可以 [在 Azure AI Studio 中將結果視像化](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## 商標

本專案可能包含其他專案、產品或服務的商標或標誌。獲授權使用 Microsoft
商標或標誌時，必須遵守
[Microsoft 商標及品牌指引](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
。在本專案的修改版本中使用 Microsoft 商標或標誌，不得造成混淆，亦不得暗示 Microsoft 提供贊助。
任何第三方商標或標誌的使用，均須遵守相關第三方的政策。

## 取得協助

如遇到專案問題，請開立 [GitHub 問題](https://github.com/Azure/co-op-translator/issues)。如有關於建立 AI 應用程式的問題，請使用 Microsoft Foundry 社群頻道：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry 開發者論壇](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)