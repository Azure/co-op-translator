# Co-op Translator

隨着來源內容演變，讓 GitHub 文件保持多語言版本同步更新。

Co-op Translator 會偵測來源內容的變更、更新過時的譯文，並保留 Markdown、Jupyter 筆記本及圖片的連結與結構。

**使用 AI 代理程式?** 安裝 [Co-op Translator 技能](./docs/agents.md) 以翻譯儲存庫文件、同步變更的檔案及檢查結果。當需要以可重複的工作流程處理多種語言、連結文件或定期更新時，請使用此技能。

使用 **Azure OpenAI、OpenAI 或 Anthropic 翻譯 Markdown 和筆記本**. 圖片翻譯預設使用 **Azure OpenAI 上的 GPT-6.1 Terra**. 它會在一次請求中讀取並翻譯文字，然後由現有的轉譯器將文字放到原始圖片上。 [設定 Terra 或選擇 Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

設定好 Document Intelligence 認證後，如果 Azure OpenAI 傳回無效的圖片回應，系統會針對該圖片及語言重新處理，並分別進行 OCR 和文字翻譯。

> [!WARNING]
> **從 0.24.x 升級** — 若未選擇圖片提供者，圖片翻譯作業現在會將整張圖片傳送至 Azure OpenAI。升級前請先設定 Terra 部署，或設定 `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` 以分別進行 OCR。若要暫時沿用舊有的提供者，請明確設定 `azure_computer_vision` 。Microsoft 將於 [2028 年 9 月 25 日終止 Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options)。純文字作業不受影響。

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python 套件](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![容器：GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![授權：MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![每月下載量](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[開始使用](#get-started)** · **[查看實際儲存庫](#see-co-op-translator-in-real-repositories)** · **[閱讀文件](https://azure.github.io/co-op-translator/)**

## 先看成果，再親自試用

看看 Co-op Translator 如何應用於 **AI Agents for Beginners**: 的同一個 README 章節（英文與韓文）。

| 英文 | 韓文 |
| --- | --- |
| [![英文 README：開始使用](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![韓文 README：開始使用](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[英文來源](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [韓文譯文](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[試用簡單的翻譯範例](./docs/first-translation.md)**: 無需認證即可預覽兩個 Markdown 檔案、進行翻譯、編輯來源，並查看譯文差異及檢查結果。

CLI 會更新有變更的檔案，並略過未變更的譯文。

**手動編輯譯文?** 來源變更時，預設的 CLI 和 Actions 工作流程會重新翻譯整個受影響的檔案，並可能覆蓋你原有的措辭。合併前請檢查每次更新。若要在 Markdown 區塊層級保留已接受的人工編輯，則需要選用 [Python API 翻譯狀態提供者](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python 整合可選擇另外的 [用於 Markdown 復原的 Azure 部署](./docs/api.md#configure-markdown-recovery-models).

## 為何選用 Co-op Translator？

模型傳回文字並不代表翻譯已完成。儲存庫層級的文件必須在每次來源變更後保持完整、易於瀏覽及同步。

| 問題 | Co-op Translator 如何提供協助 |
| --- | --- |
| 來源內容持續變更 | 來源雜湊及依語言區分的中繼資料可識別過時檔案，並略過未變更的譯文。 |
| 長篇文件無法在一次可靠的模型回應中處理 | Markdown 會拆分成易於處理的區塊，並會針對失敗的部分重試及重新分塊。 |
| 模型可能會改動 Markdown 結構或目的地 | 結構檢查和以剖析器為基礎的保護措施會保留 Markdown URL、程式碼及 Markdown 結構。 |
| 連結必須指向已翻譯的儲存庫樹狀結構 | Markdown、筆記本、圖片及 README 檔案的相對連結會重新寫入，以配合 `translations/<lang>/...`. |
| 儲存庫內容不只有文字 | 一個工作流程即可處理 Markdown、Jupyter 筆記本、圖片文字及儲存庫層級檢查。 |

## 查看 Co-op Translator 在實際儲存庫中的應用

Co-op Translator 已應用於 Microsoft 開放原始碼學習儲存庫，這些儲存庫結合了課程、程式碼範例、連結、筆記本及支援素材。

| 儲存庫 | 譯文 |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [瀏覽譯文](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [瀏覽譯文](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [瀏覽譯文](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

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

安裝 Co-op Translator，無需設定提供者認證即可預覽成果：

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

設定 [Azure OpenAI、OpenAI 或 Anthropic 認證](./docs/configuration.md)，然後執行翻譯及確定性檢查：

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

首次執行時，請先從 [選擇工作流程](./docs/workflows.md)開始。此指南會比較本機翻譯、Python 自動化、GitHub Actions、容器，以及代理程式或編輯器整合。

對於使用自訂翻譯資料夾的文件網站，請使用
`translate -r docs --translations-dir i18n -l "ko" -md` 以寫入至
`docs/i18n/ko/`。如需了解路徑規則，請參閱 [CLI 參考](./docs/cli.md#common-examples) 。

若要處理較大的文字批次，請使用 `translate -l "ko ja" -md --concurrency 4` 以同時處理最多四個檔案的/語言翻譯。預設值為一。請參閱 [文字並行處理](./docs/cli.md#text-concurrency) 了解適用範圍及用法。

想先建立翻譯提取要求嗎？請依照 [你的第一個 README 翻譯 PR](./docs/github-actions.md#your-first-readme-translation-pr)：選擇一種語言、預覽成果，然後產生並檢查 README 譯文，再進行合併。無需設定圖片服務。

## 運作方式

1. **規劃:** 掃描儲存庫、正規化語言代碼，並找出新增或過時的來源內容。
2. **翻譯:** 使用已設定的提供者處理 Markdown、筆記本儲存格及圖片文字。MCP 主機代理程式可翻譯 Markdown 和筆記本區塊。
3. **保留結構:** 保護程式碼和 URL 目的地，然後重新寫入相對路徑，以配合已翻譯的儲存庫樹狀結構。
4. **追蹤及檢查:** 儲存依語言區分的中繼資料，讓後續執行可略過未變更的檔案，並回報缺少、過時或結構不完整的譯文。

翻譯內容會保留在儲存庫中，方便檢查、建立版本，以及隨來源更新。

來源檔案和筆記本儲存格現在使用 SHA-256。升級時，舊版 MD5 中繼資料會令譯文一次性標記為過時。執行付費翻譯批次前，請使用 `translate -l "ko" -md --dry-run` 預覽受影響的檔案。

依語言區分的中繼資料會追蹤譯文是否為最新；進一步了解如何 [將翻譯管理為具版本控制的軟件成品](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## 選擇介面

| 介面 | 適用情況 | 指南 |
| --- | --- | --- |
| CLI | 本機儲存庫作業及指令碼 | [CLI 參考](./docs/cli.md) |
| Python API | 應用程式及自訂自動化 | [Python API](./docs/api.md) |
| MCP 伺服器 | 代理程式及編輯器工作流程，包括由主機代理程式翻譯 Markdown 和筆記本區塊 | [MCP 伺服器](./docs/mcp.md) |
| GitHub Actions | 在 CI 中翻譯儲存庫 | [GitHub Actions](./docs/github-actions.md) |
| 容器 | 隔離或可重複執行的 CLI 工作 | [快速執行](#container) |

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

- **Microsoft 的 The Future of AI 系列:** [透過 Co-op Translator 促進全球協作：使用 Azure AI Foundry 自動翻譯 Markdown 和圖片](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **在 Microsoft 開啟:** [透過 Co-op Translator 提升多語言無障礙體驗：Phi-3 Cookbook 個案研究](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [掌握多語言翻譯：透過 Azure 深入了解 Co-op Translator](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![在 Microsoft 開啟：Co-op Translator 和 Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## 個案研究及工程深入探討

### 個案研究

- [使用 Co-op Translator 自動翻譯 Markdown 和圖片：Phi-3 Cookbook 個案研究](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [不到一天內翻譯 AI 和 ML for Beginners 課程](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### 工程深入探討

- [重新思考文件翻譯：將譯文視為具版本控制的軟件資產](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [修正 AI 翻譯中損壞的 Markdown：強化正式環境的處理管道](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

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

## 支援的語言及複製儲存庫

Co-op Translator 支援 50 多種語言及地區設定代碼。展開此部分以瀏覽已翻譯的 README 檔案，並查看如何在不複製翻譯素材的情況下複製儲存庫。

<details>
<summary>查看支援的語言及 sparse-checkout 指示</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯語](../ar/README.md) | [孟加拉語](../bn/README.md) | [保加利亞語](../bg/README.md) | [緬甸語 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](./README.md) | [中文 (繁體，台灣)](../zh-TW/README.md) | [克羅地亞語](../hr/README.md) | [捷克語](../cs/README.md) | [丹麥語](../da/README.md) | [荷蘭語](../nl/README.md) | [愛沙尼亞語](../et/README.md) | [芬蘭語](../fi/README.md) | [法語](../fr/README.md) | [德語](../de/README.md) | [希臘語](../el/README.md) | [希伯來語](../he/README.md) | [印地語](../hi/README.md) | [匈牙利語](../hu/README.md) | [印尼語](../id/README.md) | [意大利語](../it/README.md) | [日語](../ja/README.md) | [卡納達語](../kn/README.md) | [高棉語](../km/README.md) | [韓語](../ko/README.md) | [立陶宛語](../lt/README.md) | [馬來語](../ms/README.md) | [馬拉雅拉姆語](../ml/README.md) | [馬拉地語](../mr/README.md) | [尼泊爾語](../ne/README.md) | [尼日利亞皮欽語](../pcm/README.md) | [挪威語](../no/README.md) | [波斯語 (法爾西語)](../fa/README.md) | [波蘭語](../pl/README.md) | [葡萄牙語 (巴西)](../pt-BR/README.md) | [葡萄牙語 (葡萄牙)](../pt-PT/README.md) | [旁遮普語 (古木基文)](../pa/README.md) | [羅馬尼亞語](../ro/README.md) | [俄語](../ru/README.md) | [塞爾維亞語 (西里爾字母)](../sr/README.md) | [斯洛伐克語](../sk/README.md) | [斯洛文尼亞語](../sl/README.md) | [西班牙語](../es/README.md) | [斯瓦希里語](../sw/README.md) | [瑞典語](../sv/README.md) | [他加祿語 (菲律賓語)](../tl/README.md) | [泰米爾語](../ta/README.md) | [泰盧固語](../te/README.md) | [泰語](../th/README.md) | [土耳其語](../tr/README.md) | [烏克蘭語](../uk/README.md) | [烏爾都語](../ur/README.md) | [越南語](../vi/README.md)

> **想在本機複製？?**
>
> 此存放庫包含 50 多種語言的翻譯，大幅增加了下載大小。如要在不下載翻譯的情況下複製存放庫，請使用稀疏檢出：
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
> 這樣便能以快得多的下載速度，取得完成課程所需的一切內容。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## 參與貢獻

懂得某種語言，並發現翻譯有問題？ [無需編寫程式碼，作出你的首次貢獻](./CONTRIBUTING.md#your-first-contribution-no-coding-required) 分享範例或審閱建議的修正內容。

請參閱 [CONTRIBUTING.md](./CONTRIBUTING.md) 了解開發環境設定、程式碼慣例及提取要求的指引。

[![co-op-translator 貢獻者](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## 行為守則

本專案採用了 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/).
如需更多資訊，請參閱 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/) 或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 以提出其他問題或意見。

## 負責任的 AI

Microsoft 致力協助客戶負責任地使用 AI 產品、分享我們的經驗，並透過透明度說明和影響評估等工具建立以信任為本的合作關係。許多相關資源可在以下位置找到 [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft 的負責任 AI 方針以公平、可靠與安全、私隱與安全性、包容性、透明度及問責制等 AI 原則為基礎。

大型自然語言、影像和語音模型（例如此範例所用的模型）可能會出現不公平、不可靠或冒犯性的行為，從而造成傷害。請參閱 [Azure OpenAI 服務透明度說明](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) 以了解相關風險和限制。

建議採取的風險緩解方法，是在架構中加入安全系統，以偵測及防止有害行為。 [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) 提供獨立的保護層，能夠偵測應用程式和服務中由使用者或 AI 產生的有害內容。Azure AI Content Safety 包含文字和影像 API，讓你偵測有害內容。我們亦提供互動式 Content Safety Studio，讓你檢視、探索及試用用於偵測不同模態有害內容的範例程式碼。以下的 [快速入門文件](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) 會引導你了解如何向服務發出要求。

另一個需要考慮的方面是應用程式的整體效能。對於多模態和多模型應用程式，我們所說的效能，是指系統的運作符合你和使用者的預期，包括不會產生有害輸出。使用以下指標評估整個應用程式的效能十分重要： [生成品質、風險及安全指標](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

你可以在開發環境中使用 [prompt flow SDK](https://microsoft.github.io/promptflow/index.html)評估 AI 應用程式。無論使用測試資料集還是目標，都可以透過內建評估工具或自選的自訂評估工具，對生成式 AI 應用程式的生成結果進行量化測量。如要開始使用 prompt flow SDK 評估系統，請按照 [快速入門指南](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)執行評估後，你可以 [在 Azure AI Studio 中將結果視覺化](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## 商標

本專案可能包含其他專案、產品或服務的商標或標誌。Microsoft 商標或標誌的授權使用須遵守並必須符合
Microsoft 商標或標誌的授權使用須遵守並必須符合
[Microsoft 商標及品牌指引](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
在本專案的修改版本中使用 Microsoft 商標或標誌，不得造成混淆或暗示 Microsoft 對該版本提供贊助。
任何第三方商標或標誌的使用，均須遵守該第三方的政策。

## 取得協助

如遇到專案問題，請開立 [GitHub issue](https://github.com/Azure/co-op-translator/issues)。如有關於建置 AI 應用程式的問題，請使用 Microsoft Foundry 社群頻道：

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry 開發人員論壇](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)