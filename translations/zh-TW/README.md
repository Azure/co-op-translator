# Co-op Translator

隨著原始內容演進，持續更新 GitHub 文件的多語言版本。

Co-op Translator 會偵測原始內容的變更、更新過時的翻譯，並保留 Markdown、Jupyter notebook 和圖片的連結與結構。

**使用 AI 代理程式?** 安裝 [Co-op Translator 技能](./docs/agents.md) 以翻譯儲存庫文件、同步變更的檔案並檢視結果。當需要處理多種語言、互相連結的文件或定期更新時，可使用這套可重複執行的工作流程。

使用以下服務翻譯 Markdown 和 notebook： **Azure OpenAI、OpenAI 或 Anthropic**. 圖片翻譯預設使用 **Azure OpenAI 上的 GPT-6.1 Terra**. 它會在單一請求中讀取並翻譯文字，接著由現有的轉譯器將文字放回原始圖片。 [設定 Terra，或選擇 Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

設定 Document Intelligence 認證後，若 Azure OpenAI 傳回無效的圖片回應，系統會針對該圖片和語言，分別使用 OCR 和文字翻譯重新處理。

> [!WARNING]
> **從 0.24.x 升級** — 如果未選取圖片提供者，圖片處理作業現在會將完整圖片傳送至 Azure OpenAI。升級前請先設定 Terra 部署，或設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 以分別執行 OCR。若要暫時沿用先前的提供者，請明確設定 `azure_computer_vision` 。Microsoft 將於 [2028 年 9 月 25 日淘汰 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)。純文字處理作業不受影響。

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python 套件](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![容器：GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![授權：MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![每月下載次數](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[開始使用](#get-started)** · **[查看實際儲存庫](#see-co-op-translator-in-real-repositories)** · **[閱讀文件](https://azure.github.io/co-op-translator/)**

## 查看成果，然後試用

查看 Co-op Translator 在 **AI Agents for Beginners**: 中如何將同一個 README 區段呈現為英文和韓文。

| 英文 | 韓文 |
| --- | --- |
| [![英文 README：入門指南](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![韓文 README：入門指南](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[英文原文](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [韓文翻譯](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[試用簡易翻譯範例](./docs/first-translation.md)**: 無需認證即可預覽兩個 Markdown 檔案、進行翻譯、編輯原始內容，並檢視翻譯差異和審查結果。

CLI 會更新變更的檔案，並略過未變更的翻譯。

**手動編輯翻譯?** 原始內容變更時，預設的 CLI 和 Actions 工作流程會重新翻譯受影響的整個檔案，可能覆寫您撰寫的內容。合併前請檢視每次更新。若要在 Markdown 區塊層級保留已接受的人工編輯，則需要選用的 [Python API 翻譯狀態提供者](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python 整合可選擇獨立的 [用於 Markdown 復原的 Azure 部署](./docs/api.md#configure-markdown-recovery-models).

## 為什麼選擇 Co-op Translator？

模型傳回文字並不代表翻譯已完成。儲存庫規模的文件需要在每次原始內容變更後，持續保持完整、易於瀏覽並同步更新。

| 問題 | Co-op Translator 如何提供協助 |
| --- | --- |
| 原始內容持續變動 | 原始內容雜湊和依語言區分的中繼資料可識別過時檔案，並略過未變更的翻譯。 |
| 長文件無法在單次可靠的模型回應中處理 | Markdown 會拆分成易於處理的區塊，並針對失敗的區段重試及重新分塊。 |
| 模型可能會變更 Markdown 結構或連結目的地 | 結構檢查和以剖析器為基礎的保護機制可保留 Markdown URL、程式碼和結構。 |
| 連結必須對應至翻譯後的儲存庫樹狀結構 | 系統會為 Markdown、notebook、圖片和 README 檔案改寫相對連結，讓它們對應至 `translations/<lang>/...`. |
| 儲存庫的內容不只有散文 | 單一工作流程即可處理 Markdown、Jupyter notebook、圖片文字及儲存庫層級的審查。 |

## 查看 Co-op Translator 在實際儲存庫中的應用

Co-op Translator 已用於 Microsoft 開放原始碼學習儲存庫，這些儲存庫包含課程、程式碼範例、連結、notebook 和支援資產。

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

## 開始使用

安裝 Co-op Translator，無需設定提供者認證即可預覽作業：

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

設定 [Azure OpenAI、OpenAI 或 Anthropic 認證](./docs/configuration.md)，然後執行翻譯和確定性審查：

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

首次執行時，請從 [選擇工作流程](./docs/workflows.md)開始。此指南會比較本機翻譯、Python 自動化、GitHub Actions、容器，以及代理程式或編輯器整合。

若文件網站使用自訂翻譯資料夾，請使用
`translate -r docs --translations-dir i18n -l "ko" -md` 寫入至
`docs/i18n/ko/`。請參閱 [CLI 參考](./docs/cli.md#common-examples) 以了解路徑規則。

若要處理較大量的文字批次，請使用 `translate -l "ko ja" -md --concurrency 4` 一次最多處理四個檔案的/語言翻譯。預設值為一。請參閱 [文字並行處理](./docs/cli.md#text-concurrency) 以了解範圍和用法。

想先建立翻譯提取要求嗎？請依照 [您的第一個 README 翻譯提取要求](./docs/github-actions.md#your-first-readme-translation-pr)操作：選擇一種語言、預覽作業，接著產生並檢視 README 翻譯，再進行合併。無需設定圖片服務。

## 運作方式

1. **規劃:** 掃描儲存庫、標準化語言代碼，並找出新增或過時的原始內容。
2. **翻譯:** 使用已設定的提供者處理 Markdown、notebook 儲存格和圖片文字。MCP 主機代理程式可翻譯 Markdown 和 notebook 區塊。
3. **保留結構:** 保護程式碼和 URL 目的地，然後改寫相對路徑，使其對應至翻譯後的儲存庫樹狀結構。
4. **追蹤與審查:** 儲存依語言區分的中繼資料，讓後續執行可略過未變更的檔案，並回報缺少、過時或結構不完整的翻譯。

翻譯內容會保留在儲存庫中，可供審查、版本控管，並隨原始內容一同更新。

現在會使用 SHA-256 計算原始檔案和 notebook 儲存格的雜湊值。升級時，舊版 MD5 中繼資料會使翻譯標記為過時一次。執行付費翻譯批次前，請先使用 `translate -l "ko" -md --dry-run` 預覽受影響的檔案。

依語言區分的中繼資料會追蹤翻譯的新舊狀態；深入了解 [如何將翻譯管理為具版本控管的軟體資產](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## 選擇介面

| 介面 | 適用情境 | 指南 |
| --- | --- | --- |
| CLI | 本機儲存庫作業和指令碼 | [CLI 參考](./docs/cli.md) |
| Python API | 應用程式和自訂自動化 | [Python API](./docs/api.md) |
| MCP 伺服器 | 代理程式和編輯器工作流程，包括由主機代理程式翻譯 Markdown 和 notebook 區塊 | [MCP 伺服器](./docs/mcp.md) |
| GitHub Actions | 在 CI 中翻譯儲存庫 | [GitHub Actions](./docs/github-actions.md) |
| 容器 | 隔離或可重複執行的 CLI 作業 | [快速執行](#container) |

### 容器

使用 Bash 或 Zsh 快速執行容器：

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

使用 PowerShell 快速執行容器：

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft 專題報導

- **Microsoft 的 The Future of AI 系列:** [透過 Co-op Translator 開啟全球協作：使用 Azure AI Foundry 自動翻譯 Markdown 和圖片](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **在 Microsoft 上開啟:** [透過 Co-op Translator 提升多語言可及性：Phi-3 Cookbook 個案研究](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [精通多語言：使用 Azure 深入了解 Co-op Translator](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![在 Microsoft 上開啟：Co-op Translator 和 Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## 案例研究與工程深入探討

### 案例研究

- [使用 Co-op Translator 自動翻譯 Markdown 和圖片：Phi-3 Cookbook 案例研究](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [不到一天內翻譯 AI 和 ML for Beginners 課程](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### 工程深入探討

- [重新思考文件翻譯：將翻譯視為具版本控管的軟體資產](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [修正 AI 翻譯中的 Markdown 斷鏈：強化正式環境管線](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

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

### Microsoft 專屬指南

> [!NOTE]
> 僅適用於 Microsoft「For Beginners」儲存庫的維護者。

- [更新「其他課程」清單](./docs/microsoft-beginners.md)

## 支援的語言與複製儲存庫

Co-op Translator 支援 50 多種語言和地區設定代碼。展開此區段以瀏覽已翻譯的 README 檔案，並了解如何在不下載翻譯資產的情況下複製儲存庫。

<details>
<summary>檢視支援的語言和 sparse-checkout 指示</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](../zh-MO/README.md) | [中文 (繁體，台灣)](./README.md) | [克羅埃西亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [義大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [奈及利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (波斯文)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛維尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [史瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [塔加拉族文 (菲律賓文)](../tl/README.md) | [坦米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏都文](../ur/README.md) | [越南文](../vi/README.md)

> **偏好在本機複製?**
>
> 此存放庫包含 50 多種語言的翻譯，會大幅增加下載大小。若要在不下載翻譯的情況下複製存放庫，請使用 sparse checkout：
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
> 如此一來，您就能以更快的下載速度取得完成課程所需的一切。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## 貢獻

懂得某種語言，並發現翻譯有問題嗎？ [無須編寫程式碼即可做出您的第一次貢獻](./CONTRIBUTING.md#your-first-contribution-no-coding-required) ，分享範例或審查建議的修正內容。

請參閱 [CONTRIBUTING.md](./CONTRIBUTING.md) 以瞭解開發環境設定、程式碼慣例及提取要求指南。

[![co-op-translator 貢獻者](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## 行為準則

本專案採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/).
如需詳細資訊，請參閱 [行為準則常見問題](https://opensource.microsoft.com/codeofconduct/faq/) 或透過以下電子郵件聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 負責任的 AI

Microsoft 致力於協助客戶負責任地使用我們的 AI 產品、分享我們的經驗，並透過透明度說明和影響評估等工具建立以信任為基礎的合作關係。許多相關資源都可以在 [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft 的負責任 AI 方針以公平性、可靠性與安全性、隱私權與安全性、包容性、透明度及問責制等 AI 原則為基礎。

大型自然語言、影像和語音模型（例如此範例中使用的模型）可能會以不公平、不可靠或冒犯人的方式運作，進而造成傷害。請參閱 [Azure OpenAI 服務透明度說明](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) 以瞭解相關風險與限制。

建議採取的風險緩解方式，是在架構中加入安全系統，以偵測並防止有害行為。 [Azure AI 內容安全](https://learn.microsoft.com/azure/ai-services/content-safety/overview) 提供獨立的保護層，可在應用程式和服務中偵測有害的使用者產生內容及 AI 產生內容。Azure AI 內容安全包含文字和影像 API，可協助您偵測有害內容。我們也提供互動式內容安全工作室，讓您檢視、探索及試用範例程式碼，以偵測不同模態中的有害內容。以下的 [快速入門文件](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) 將引導您向服務提出要求。

另一個需要考量的面向是整體應用程式效能。對於多模態和多模型應用程式，我們認為效能是指系統的運作符合您和使用者的預期，包括不產生有害輸出。使用以下項目評估整體應用程式的效能非常重要： [生成品質、風險與安全性指標](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

您可以在開發環境中使用 [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)評估 AI 應用程式。無論是使用測試資料集或指定目標，都可以透過內建評估器或您選擇的自訂評估器，量化衡量生成式 AI 應用程式的生成結果。若要開始使用 prompt flow SDK 評估系統，請參閱 [快速入門指南](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)。執行評估後，您可以 [在 Azure AI Studio 中將結果視覺化](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## 商標

本專案可能包含專案、產品或服務的商標或標誌。經授權使用 Microsoft
商標或標誌時，必須遵守
[Microsoft 商標與品牌指南](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
使用本專案的修改版本中的 Microsoft 商標或標誌時，不得造成混淆或暗示 Microsoft 提供贊助。
任何第三方商標或標誌的使用，均受該第三方政策約束。

## 取得協助

若有專案相關問題，請建立 [GitHub 問題](https://github.com/Azure/co-op-translator/issues)。若有關於建置 AI 應用程式的問題，請使用 Microsoft Foundry 社群管道：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry 開發人員論壇](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)