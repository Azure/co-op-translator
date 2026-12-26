# Co-op Translator

Panatilihing napapanahon ang multilingual na dokumentasyon sa GitHub habang nagbabago ang iyong source.

Tinutukoy ng Co-op Translator ang binagong nilalaman ng source, ina-update ang mga lumang salin, at pinananatili ang mga link at istruktura ng Markdown, Jupyter notebook, at mga larawan.

**Paggamit ng AI agent?** I-install ang [skill ng Co-op Translator](./docs/agents.md) upang magsalin ng dokumentasyon ng repository, mag-sync ng mga binagong file, at suriin ang mga resulta. Gamitin ito kapag kailangan ng paulit-ulit na workflow para sa maraming wika, naka-link na dokumento, o regular na pag-update.

Magsalin ng Markdown at notebook gamit ang **Azure OpenAI, OpenAI, o Anthropic**. Bilang default, gumagamit ang pagsasalin ng larawan ng **GPT-6.1 Terra sa Azure OpenAI**. Binabasa at isinasalin nito ang teksto sa iisang kahilingan, at pagkatapos ay inilalagay ito ng kasalukuyang renderer sa orihinal na larawan. [I-configure ang Terra o piliin ang Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Kapag na-configure na ang mga kredensyal ng Document Intelligence, muling susubukan ang isang hindi wastong tugon ng larawan mula sa Azure OpenAI para sa larawang iyon at wikang iyon, gamit ang magkahiwalay na OCR at pagsasalin ng teksto.

> [!WARNING]
> **Pag-upgrade mula sa 0.24.x** — Kapag walang napiling provider ng larawan, ipinapadala na ngayon sa Azure OpenAI ang buong larawan sa mga pagtakbo ng pagsasalin ng larawan. I-configure ang iyong deployment ng Terra bago mag-upgrade, o itakda ang `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` para sa magkahiwalay na OCR. Para pansamantalang panatilihin ang dating provider, tahasang itakda ang `azure_computer_vision` Magreretiro ang Microsoft sa [Image Analysis 4.0 sa Setyembre 25, 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Hindi naaapektuhan ang mga pagtakbo para sa teksto lamang.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python package](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Container: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lisensya: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Mga download kada buwan](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Magsimula](#get-started)** · **[Tingnan ang mga aktuwal na repository](#see-co-op-translator-in-real-repositories)** · **[Basahin ang dokumentasyon](https://azure.github.io/co-op-translator/)**

## Tingnan ang resulta, pagkatapos ay subukan ito

Tingnan kung paano ginagamit ang Co-op Translator sa **AI Agents for Beginners**: sa iisang seksyon ng README sa English at Korean.

| English | Korean |
| --- | --- |
| [![README sa English: Pagsisimula](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README sa Korean: Pagsisimula](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Source sa English](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Salin sa Korean](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Subukan ang maliit na halimbawa ng pagsasalin](./docs/first-translation.md)**: silipin ang dalawang Markdown file nang walang kredensyal, isalin ang mga ito, i-edit ang source, at suriin ang pagkakaiba ng salin at mga resulta ng pagsusuri.

Ina-update ng CLI ang mga binagong file at nilalaktawan ang mga saling hindi nagbago.

**Mano-manong pag-edit ng mga salin?** Kapag nagbago ang source, muling isinasalin ng default na CLI at mga workflow ng Actions ang buong apektadong file, at maaari nitong mapalitan ang iyong pananalita. Suriin ang bawat pag-update bago ito pagsamahin. Para mapanatili ang mga tinanggap na pag-edit ng tao sa antas ng Markdown block, kailangan ng opsyonal na [provider ng estado ng pagsasalin para sa Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Maaaring pumili ang mga integrasyon ng Python ng hiwalay na [Azure deployment para sa pagbawi ng Markdown](./docs/api.md#configure-markdown-recovery-models).

## Bakit Co-op Translator?

Hindi nagtatapos ang pagsasalin kapag nagbalik ng teksto ang isang modelo. Kailangang manatiling kumpleto, madaling i-navigate, at naka-sync ang dokumentasyon sa antas ng repository pagkatapos ng bawat pagbabago sa source.

| Suliranin | Paano ito tinutugunan ng Co-op Translator |
| --- | --- |
| Patuloy na nagbabago ang nilalaman ng source | Tinutukoy ng mga hash ng source at metadata na nakatakda sa bawat wika ang mga lumang file at nilalaktawan ang mga saling hindi nagbago. |
| Hindi kasya sa iisang maaasahang tugon ng modelo ang mahahabang dokumento | Hinahati ang Markdown sa mga bahaging kayang pangasiwaan, at muling sinusubukan o muling hinahati ang mga nabigong seksyon. |
| Maaaring baguhin ng mga modelo ang istruktura ng Markdown o mga destinasyon ng link | Pinananatili ng mga pagsusuri sa istruktura at proteksiyong batay sa parser ang mga URL, code, at istruktura ng Markdown. |
| Dapat tumugma ang mga link sa isinaling puno ng repository | Muling isinusulat ang mga relatibong link para sa Markdown, notebook, larawan, at README upang tumugma sa `translations/<lang>/...`. |
| Higit pa sa prosa ang laman ng isang repository | Kayang pangasiwaan ng iisang workflow ang Markdown, Jupyter notebook, teksto sa larawan, at pagsusuri sa antas ng repository. |

## Tingnan ang Co-op Translator sa mga aktuwal na repository

Ginamit na ang Co-op Translator sa mga open-source na repository ng Microsoft para sa pagkatuto, na pinagsasama ang mga aralin, sample code, link, notebook, at mga suportang asset.

| Repository | Mga salin |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Tingnan ang mga salin](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Tingnan ang mga salin](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Tingnan ang mga salin](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Tumuklas pa ng mga multilingual na repository ng Microsoft para sa pagkatuto</summary>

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

## Magsimula

I-install ang Co-op Translator at silipin ang gawain nang hindi kino-configure ang mga kredensyal ng provider:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

I-configure ang [mga kredensyal ng Azure OpenAI, OpenAI, o Anthropic](./docs/configuration.md), pagkatapos ay patakbuhin ang pagsasalin at deterministikong pagsusuri:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Para sa unang pagtakbo, magsimula sa [Piliin ang iyong workflow](./docs/workflows.md). Inihahambing nito ang lokal na pagsasalin, automation sa Python, GitHub Actions, mga container, at integrasyon sa agent o editor.

Para sa mga site ng dokumentasyon na may custom na folder para sa mga salin, gamitin ang
`translate -r docs --translations-dir i18n -l "ko" -md` upang magsulat sa
`docs/i18n/ko/`. Tingnan ang [sanggunian ng CLI](./docs/cli.md#common-examples) para sa mga panuntunan sa path.

Para sa mas malalaking batch ng teksto, gamitin ang `translate -l "ko ja" -md --concurrency 4` upang iproseso nang sabay-sabay ang hanggang apat na pagsasalin ng file at/wika. Ang default ay isa. Tingnan ang [pagkasabay ng teksto](./docs/cli.md#text-concurrency) para sa saklaw at paggamit.

Gusto mo bang gumawa muna ng pull request para sa salin? Sundin ang [Unang pull request mo para sa pagsasalin ng README](./docs/github-actions.md#your-first-readme-translation-pr): pumili ng isang wika, silipin ang gawain, pagkatapos ay gumawa at suriin ang salin ng README bago ito pagsamahin. Hindi kailangang mag-setup ng serbisyo para sa larawan.

## Paano ito gumagana

1. **Magplano:** suriin ang repository, gawing pare-pareho ang mga code ng wika, at tukuyin ang bago o lipas nang nilalaman ng source.
2. **Magsalin:** iproseso ang Markdown, mga cell ng notebook, at teksto sa larawan gamit ang mga naka-configure na provider. Kayang magsalin ng mga host agent ng MCP ng mga bahagi ng Markdown at notebook.
3. **Panatilihin ang istruktura:** protektahan ang code at mga destinasyon ng URL, pagkatapos ay muling isulat ang mga relatibong path para sa isinaling puno ng repository.
4. **Subaybayan at suriin:** mag-save ng metadata na nakatakda sa bawat wika upang malaktawan ng mga susunod na pagtakbo ang mga file na hindi nagbago at maiulat ang mga nawawala, luma, o hindi kumpleto ang istruktura na salin.

Nananatili sa repository ang isinaling nilalaman, kung saan maaari itong suriin, lagyan ng bersyon, at i-update kasabay ng source.

SHA-256 na ngayon ang ginagamit para sa mga source file at cell ng notebook. Sa pag-upgrade, mamarkahan nang isang beses bilang luma ng mas lumang MD5 metadata ang mga salin. Silipin ang mga apektadong file gamit ang `translate -l "ko" -md --dry-run` bago magpatakbo ng may-bayad na batch ng pagsasalin.

Sinusubaybayan ng metadata na nakatakda sa bawat wika kung napapanahon ang mga salin; magbasa pa tungkol sa [pamamahala sa mga salin bilang mga software artifact na may bersyon](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Piliin ang iyong interface

| Interface | Pinakamainam para sa | Gabay |
| --- | --- | --- |
| CLI | Gawain sa lokal na repository at mga script | [Sanggunian ng CLI](./docs/cli.md) |
| Python API | Mga application at custom na automation | [Python API](./docs/api.md) |
| MCP server | Mga workflow ng agent at editor, kabilang ang pagsasalin ng mga bahagi ng Markdown at notebook ng host agent | [MCP server](./docs/mcp.md) |
| GitHub Actions | Pagsasalin ng repository sa CI | [GitHub Actions](./docs/github-actions.md) |
| Container | Nakahiwalay o nauulit na pagtakbo ng CLI | [Mabilisang pagpapatakbo](#container) |

### Container

Mabilisang pagpapatakbo ng container gamit ang Bash o Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Mabilisang pagpapatakbo ng container gamit ang PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Itinatampok ng Microsoft

- **Seryeng The Future of AI ng Microsoft:** [Buksan ang Pandaigdigang Pakikipagtulungan gamit ang Co-op Translator: I-automate ang mga Pagsasalin ng Markdown at Larawan gamit ang Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Buksan sa Microsoft:** [Pagpapalawak sa Multilingual na Accessibility gamit ang Co-op Translator: Isang Pag-aaral ng Kaso sa Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Pagkamit ng Husay sa Maraming Wika: Tuklasin ang Co-op Translator gamit ang Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Buksan sa Microsoft: Co-op Translator at Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Mga case study at malalalim na pagsusuri sa engineering

### Mga case study

- [I-automate ang mga Pagsasalin ng Markdown at Larawan gamit ang Co-op Translator: Case Study ng Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Pagsasalin sa mga Kurikulum ng AI at ML for Beginners sa Wala Pang Isang Araw](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Malalalim na pagsusuri sa engineering

- [Muling Pag-iisip sa Pagsasalin ng Dokumentasyon: Ituring ang mga Salin bilang mga Software Asset na may Bersyon](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Pag-aayos sa Sirang Markdown sa Pagsasalin ng AI: Pagpapatibay sa Pipeline para sa Produksiyon](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentasyon

- [Site ng dokumentasyon](https://azure.github.io/co-op-translator/)
- [Piliin ang iyong workflow](./docs/workflows.md)
- [Configuration](./docs/configuration.md)
- [Pag-setup ng Azure AI](./docs/azure-ai-setup.md)
- [Sanggunian ng CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP server](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Template ng mga wika sa README](./docs/readme-languages-template.md)
- [Mga sinusuportahang wika](./docs/supported-languages.md)
- [Pag-troubleshoot](./docs/troubleshooting.md)

### Gabay na partikular sa Microsoft

> [!NOTE]
> Para lamang sa mga tagapangasiwa ng mga repository ng Microsoft na “For Beginners”.

- [Pag-update sa listahan ng “iba pang kurso”](./docs/microsoft-beginners.md)

## Mga sinusuportahang wika at pag-clone

Sinusuportahan ng Co-op Translator ang mahigit 50 code ng wika at rehiyon. Palawakin ang seksyong ito upang tingnan ang mga isinaling README file at alamin kung paano i-clone ang repository nang walang mga asset para sa pagsasalin.

<details>
<summary>Tingnan ang mga sinusuportahang wika at tagubilin para sa sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaro](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Tsino (Pinasimple)](../zh-CN/README.md) | [Tsino (Tradisyonal, Hong Kong)](../zh-HK/README.md) | [Tsino (Tradisyonal, Macau)](../zh-MO/README.md) | [Tsino (Tradisyonal, Taiwan)](../zh-TW/README.md) | [Kroato](../hr/README.md) | [Tseko](../cs/README.md) | [Danish](../da/README.md) | [Olandes](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [Pranses](../fr/README.md) | [Aleman](../de/README.md) | [Griyego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italyano](../it/README.md) | [Hapon](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreano](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuges (Brazil)](../pt-BR/README.md) | [Portuges (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Ruso](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Espanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](./README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turko](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Mas piliing mag-clone nang lokal?**
>
> May mga salin sa mahigit 50 wika ang repositoryong ito, kaya malaki ang nadaragdag sa laki ng ida-download. Para mag-clone nang walang mga salin, gamitin ang sparse checkout:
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
> Makukuha mo rito ang lahat ng kailangan para matapos ang kurso, at mas mabilis itong i-download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Mag-ambag

May alam ka bang wika at may napansin kang problema sa salin? [Gawin ang una mong kontribusyon nang hindi nagko-code](./CONTRIBUTING.md#your-first-contribution-no-coding-required) sa pamamagitan ng pagbabahagi ng halimbawa o pagrerepaso ng mungkahing pagwawasto.

Tingnan ang [CONTRIBUTING.md](./CONTRIBUTING.md) para sa pag-setup ng development, mga kumbensyon sa pag-code, at gabay sa mga pull request.

[![mga nag-ambag sa co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kodigo ng Pag-uugali

Pinagtibay ng proyektong ito ang [Kodigo ng Pag-uugali para sa Open Source ng Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para sa higit pang impormasyon, tingnan ang [Mga Madalas Itanong tungkol sa Kodigo ng Pag-uugali](https://opensource.microsoft.com/codeofconduct/faq/) o makipag-ugnayan sa [opencode@microsoft.com](mailto:opencode@microsoft.com) kung mayroon ka pang mga tanong o komento.

## Responsableng AI

Nagsisikap ang Microsoft na tulungan ang mga customer nito na gamitin nang responsable ang mga produkto nitong AI, ibahagi ang mga natutuhan nito, at bumuo ng mga ugnayang nakabatay sa tiwala sa pamamagitan ng mga tool gaya ng Transparency Notes at Impact Assessments. Makikita ang marami sa mga mapagkukunang ito sa [https://aka.ms/RAI](https://aka.ms/RAI).
Nakabatay ang pamamaraan ng Microsoft sa responsableng AI sa mga prinsipyo nito para sa AI: pagiging patas, pagiging maaasahan at kaligtasan, pagkapribado at seguridad, pagiging inklusibo, transparency, at pananagutan.

Posibleng kumilos sa paraang hindi patas, hindi maaasahan, o nakasasakit ang malalaking modelo ng natural na wika, larawan, at pananalita—gaya ng mga ginamit sa halimbawang ito—at magdulot ng pinsala. Sumangguni sa [Transparency note ng serbisyong Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) upang malaman ang mga panganib at limitasyon.

Ang inirerekomendang paraan para mabawasan ang mga panganib na ito ay magsama ng sistema para sa kaligtasan sa iyong arkitektura na kayang tumukoy at pumigil sa mapaminsalang gawi. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) nagbibigay ng hiwalay na patong ng proteksyon na kayang tumukoy ng mapaminsalang content na ginawa ng mga user at ng AI sa mga application at serbisyo. May mga API para sa teksto at larawan ang Azure AI Content Safety na nagbibigay-daan sa pagtukoy ng mapaminsalang materyal. Mayroon din kaming interactive na Content Safety Studio na magagamit mo para tingnan, galugarin, at subukan ang halimbawang code sa pagtukoy ng mapaminsalang content sa iba't ibang modalidad. Ang sumusunod na [dokumentasyon para sa mabilisang pagsisimula](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) ay gagabay sa iyo sa pagpapadala ng mga kahilingan sa serbisyo.

Isa pang dapat isaalang-alang ang pangkalahatang performance ng application. Sa mga application na gumagamit ng maraming modality at modelo, nangangahulugan ang performance na gumagana ang sistema ayon sa inaasahan mo at ng iyong mga user, kabilang ang hindi pagbuo ng mga mapaminsalang output. Mahalagang suriin ang performance ng iyong buong application gamit ang [mga sukatan ng kalidad ng pagbuo at panganib at kaligtasan](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Masusuri mo ang iyong AI application sa kapaligiran mo para sa development gamit ang [prompt flow SDK](https://microsoft.github.io/promptflow/index.html). Gamit ang isang test dataset o target, masusukat nang kwantitatibo ang mga output na ginagawa ng iyong generative AI application sa pamamagitan ng mga built-in na evaluator o ng mga custom na evaluator na pipiliin mo. Para makapagsimula sa paggamit ng prompt flow sdk sa pagsusuri ng iyong sistema, sundin ang [gabay sa mabilisang pagsisimula](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Pagkatapos mong magpatakbo ng pagsusuri, maaari mong [ilarawan sa biswal ang mga resulta sa Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Mga trademark

Maaaring maglaman ang proyektong ito ng mga trademark o logo para sa mga proyekto, produkto, o serbisyo. Ang awtorisadong paggamit sa mga trademark o logo ng Microsoft
ay napapailalim sa at dapat sumunod sa
[Mga Alituntunin ng Microsoft para sa Trademark at Brand](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Hindi dapat magdulot ng kalituhan o magpahiwatig ng pag-sponsor ng Microsoft ang paggamit sa mga trademark o logo ng Microsoft sa mga binagong bersyon ng proyektong ito.
Ang anumang paggamit sa mga trademark o logo ng ibang partido ay napapailalim sa mga patakaran ng mga partidong iyon.

## Paghingi ng tulong

Para sa mga problema sa proyekto, magbukas ng [isyu sa GitHub](https://github.com/Azure/co-op-translator/issues). Para sa mga tanong tungkol sa pagbuo ng mga AI application, gamitin ang mga channel ng komunidad ng Microsoft Foundry:

[![Discord ng Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum ng mga Developer ng Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)