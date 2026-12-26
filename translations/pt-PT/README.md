# Co-op Translator

Mantenha a documentação multilingue do GitHub atualizada à medida que o código-fonte evolui.

O Co-op Translator deteta alterações no conteúdo de origem, atualiza traduções desatualizadas e preserva as ligações e a estrutura de ficheiros Markdown, notebooks Jupyter e imagens.

**Utilizar um agente de IA?** Instale a [competência Co-op Translator](./docs/agents.md) para traduzir a documentação do repositório, sincronizar ficheiros alterados e rever os resultados. Utilize-a quando forem necessários vários idiomas, documentos com ligações ou atualizações recorrentes num fluxo de trabalho repetível.

Traduza ficheiros Markdown e notebooks com **Azure OpenAI, OpenAI ou Anthropic**. A tradução de imagens utiliza por predefinição **GPT-6.1 Terra no Azure OpenAI**. Lê e traduz o texto num único pedido e, em seguida, o processador existente coloca-o na imagem original. [Configure o Terra ou escolha Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Com as credenciais do Document Intelligence configuradas, uma resposta inválida do Azure OpenAI para uma imagem é repetida para essa imagem e idioma, utilizando OCR e tradução de texto separados.

> [!WARNING]
> **Atualização a partir da versão 0.24.x** — Sem um fornecedor de imagens selecionado, as operações com imagens enviam agora a imagem completa para o Azure OpenAI. Configure a sua implementação do Terra antes de atualizar ou defina `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` para utilizar OCR separado. Para manter temporariamente o fornecedor anterior, defina `azure_computer_vision` explicitamente. A Microsoft irá [descontinuar o Image Analysis 4.0 em 25 de setembro de 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). As operações apenas com texto não são afetadas.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pacote Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Contentor: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licença: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Transferências mensais](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Começar](#get-started)** · **[Ver repositórios reais](#see-co-op-translator-in-real-repositories)** · **[Ler a documentação](https://azure.github.io/co-op-translator/)**

## Veja o resultado e experimente

Veja o Co-op Translator em utilização em **Agentes de IA para Principiantes**: a mesma secção do README em inglês e coreano.

| Inglês | Coreano |
| --- | --- |
| [![README em inglês: Introdução](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README em coreano: Introdução](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Origem em inglês](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Tradução em coreano](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Experimente o pequeno exemplo de tradução](./docs/first-translation.md)**: pré-visualize dois ficheiros Markdown sem credenciais, traduza-os, edite o código-fonte e examine as diferenças da tradução e os resultados da revisão.

A CLI atualiza os ficheiros alterados e ignora as traduções que não foram alteradas.

**Editar traduções manualmente?** Quando o código-fonte é alterado, os fluxos de trabalho predefinidos da CLI e do Actions voltam a traduzir o ficheiro afetado na totalidade e podem substituir o seu texto. Reveja cada atualização antes de a integrar. Para preservar as edições humanas aceites ao nível dos blocos Markdown, é necessário um fornecedor de estado de tradução opcional [para a API Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

As integrações Python podem escolher uma implementação separada do [Azure para recuperação de Markdown](./docs/api.md#configure-markdown-recovery-models).

## Porquê o Co-op Translator?

A tradução não fica concluída quando um modelo devolve texto. A documentação de um repositório tem de permanecer completa, fácil de percorrer e sincronizada após cada alteração ao código-fonte.

| Problema | Como ajuda o Co-op Translator |
| --- | --- |
| O conteúdo de origem está sempre a mudar | Os hashes de origem e os metadados específicos do idioma identificam ficheiros desatualizados e permitem ignorar traduções inalteradas. |
| Os documentos extensos não cabem numa única resposta fiável do modelo | O Markdown é dividido em segmentos geríveis, com novas tentativas e nova divisão em segmentos para secções com falhas. |
| Os modelos podem alterar a estrutura ou os destinos do Markdown | As verificações estruturais e a proteção baseada em analisadores preservam os URLs, o código e a estrutura do Markdown. |
| As ligações têm de corresponder à árvore do repositório traduzido | As ligações relativas para ficheiros Markdown, notebooks, imagens e ficheiros README são reescritas para `translations/<lang>/...`. |
| Um repositório contém mais do que prosa | Um único fluxo de trabalho pode processar Markdown, notebooks Jupyter, texto em imagens e a revisão ao nível do repositório. |

## Veja o Co-op Translator em repositórios reais

O Co-op Translator tem sido utilizado em repositórios de aprendizagem de código aberto da Microsoft que combinam lições, exemplos de código, ligações, notebooks e recursos de apoio.

| Repositório | Traduções |
| --- | --- |
| [Agentes de IA para Principiantes](https://github.com/microsoft/ai-agents-for-beginners) | [Explorar traduções](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners) | [Explorar traduções](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP para principiantes](https://github.com/microsoft/mcp-for-beginners) | [Explorar traduções](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Explore mais repositórios multilingues de aprendizagem da Microsoft</summary>

- [LangChain4j para principiantes](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD para principiantes](https://github.com/microsoft/AZD-for-beginners)
- [IA de periferia para principiantes](https://github.com/microsoft/edgeai-for-beginners)
- [Criar agentes de IA, do zero à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [Exemplo de servidor MCP e PostgreSQL - Análise de vendas a retalho](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [IA generativa para principiantes com .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [IA generativa para principiantes com Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Aprendizagem automática para principiantes](https://aka.ms/ml-beginners)
- [Ciência de dados para principiantes](https://aka.ms/datascience-beginners)
- [IA para principiantes](https://aka.ms/ai-beginners)
- [Cibersegurança para principiantes](https://github.com/microsoft/Security-101)
- [Desenvolvimento Web para principiantes](https://aka.ms/webdev-beginners)
- [IoT para principiantes](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Começar

Instale o Co-op Translator e pré-visualize o trabalho sem configurar credenciais de fornecedores:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configure [as credenciais do Azure OpenAI, OpenAI ou Anthropic](./docs/configuration.md), e execute a tradução e a revisão determinística:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Para a primeira execução, comece por [Escolher o fluxo de trabalho](./docs/workflows.md). Compara a tradução local, a automatização com Python, o GitHub Actions, os contentores e a integração com agentes ou editores.

Para sites de documentação com uma pasta de tradução personalizada, utilize
`translate -r docs --translations-dir i18n -l "ko" -md` para escrever em
`docs/i18n/ko/`. Consulte a [referência da CLI](./docs/cli.md#common-examples) para conhecer as regras dos caminhos.

Para lotes de texto maiores, utilize `translate -l "ko ja" -md --concurrency 4` para processar até quatro traduções de ficheiros e/idiomas em simultâneo. A predefinição é um. Consulte a [simultaneidade de texto](./docs/cli.md#text-concurrency) para obter informações sobre o âmbito e a utilização.

Quer primeiro um pedido de integração de tradução? Siga [O seu primeiro pedido de integração de tradução de um README](./docs/github-actions.md#your-first-readme-translation-pr): escolha um idioma, pré-visualize o trabalho e, em seguida, gere e reveja uma tradução do README antes de a integrar. Não é necessária qualquer configuração de serviço de imagens.

## Como funciona

1. **Planear:** analisar o repositório, normalizar os códigos de idioma e identificar conteúdo de origem novo ou desatualizado.
2. **Traduzir:** processar Markdown, células de notebooks e texto em imagens com os fornecedores configurados. Os agentes anfitriões MCP podem traduzir Markdown e segmentos de notebooks.
3. **Preservar a estrutura:** proteger o código e os destinos dos URLs e, em seguida, reescrever os caminhos relativos para a árvore do repositório traduzido.
4. **Acompanhar e rever:** guardar metadados específicos do idioma para que as execuções seguintes possam ignorar ficheiros inalterados e indicar traduções em falta, desatualizadas ou estruturalmente incompletas.

O conteúdo traduzido permanece no repositório, onde pode ser revisto, sujeito a controlo de versões e atualizado juntamente com o código-fonte.

Os ficheiros de origem e as células dos notebooks utilizam agora SHA-256. Ao atualizar, os metadados MD5 mais antigos assinalam as traduções como desatualizadas uma vez. Pré-visualize os ficheiros afetados com `translate -l "ko" -md --dry-run` antes de executar um lote de tradução pago.

Os metadados específicos do idioma acompanham a atualidade das traduções; saiba mais sobre [a gestão das traduções como artefactos de software sujeitos a controlo de versões](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Escolha a interface

| Interface | Mais adequado para | Guia |
| --- | --- | --- |
| CLI | Trabalho e scripts em repositórios locais | [Referência da CLI](./docs/cli.md) |
| API Python | Aplicações e automatização personalizada | [API Python](./docs/api.md) |
| Servidor MCP | Fluxos de trabalho com agentes e editores, incluindo a tradução de Markdown e segmentos de notebooks por agentes anfitriões | [Servidor MCP](./docs/mcp.md) |
| GitHub Actions | Tradução de repositórios em CI | [GitHub Actions](./docs/github-actions.md) |
| Contentor | Execuções isoladas ou repetíveis da CLI | [Execução rápida](#container) |

### Contentor

Execução rápida do contentor com Bash ou Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Execução rápida do contentor com PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Destaque da Microsoft

- **Série da Microsoft O Futuro da IA:** [Desbloqueie a colaboração global com o Co-op Translator: automatize traduções de Markdown e imagens com o Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Ver na Microsoft:** [Tornar a acessibilidade multilingue uma realidade com o Co-op Translator: um estudo de caso sobre o Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Domine as traduções multilingues: descubra o Co-op Translator com o Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Ver na Microsoft: Co-op Translator e Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Estudos de caso e análises aprofundadas de engenharia

### Estudos de caso

- [Automatizar traduções de Markdown e imagens com o Co-op Translator: estudo de caso do Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Traduzir os currículos de IA e aprendizagem automática para principiantes em menos de um dia](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Análises aprofundadas de engenharia

- [Repensar a tradução da documentação: tratar as traduções como recursos de software sujeitos a controlo de versões](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Corrigir Markdown danificado na tradução por IA: reforçar um pipeline de produção](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentação

- [Site da documentação](https://azure.github.io/co-op-translator/)
- [Escolher o fluxo de trabalho](./docs/workflows.md)
- [Configuração](./docs/configuration.md)
- [Configuração do Azure AI](./docs/azure-ai-setup.md)
- [Referência da CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Servidor MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Modelo de idiomas do README](./docs/readme-languages-template.md)
- [Idiomas suportados](./docs/supported-languages.md)
- [Resolução de problemas](./docs/troubleshooting.md)

### Guia específico da Microsoft

> [!NOTE]
> Apenas para responsáveis pela manutenção dos repositórios Microsoft “For Beginners”.

- [Atualizar a lista de «outros cursos»](./docs/microsoft-beginners.md)

## Idiomas suportados e clonagem

O Co-op Translator suporta mais de 50 códigos de idioma e localidade. Expanda esta secção para explorar os ficheiros README traduzidos e saber como clonar o repositório sem os recursos de tradução.

<details>
<summary>Ver idiomas suportados e instruções para sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalês](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Dinamarquês](../da/README.md) | [Neerlandês](../nl/README.md) | [Estónio](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Português (Brasil)](../pt-BR/README.md) | [Português (Portugal)](./README.md) | [Panjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente?**
>
> Este repositório inclui traduções para mais de 50 idiomas, o que aumenta significativamente o tamanho da transferência. Para clonar sem as traduções, utilize o sparse checkout:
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
> Assim, obtém tudo o que precisa para concluir o curso, com uma transferência muito mais rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Contribuir

Conhece algum idioma e detetou um problema de tradução? [Faça a sua primeira contribuição sem programar](./CONTRIBUTING.md#your-first-contribution-no-coding-required) partilhando um exemplo ou revendo uma correção sugerida.

Consulte [CONTRIBUTING.md](./CONTRIBUTING.md) para obter instruções de configuração do ambiente de desenvolvimento, convenções de programação e orientações sobre pedidos de pull.

[![contribuidores do co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Código de Conduta

Este projeto adotou o [Código de Conduta Open Source da Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para obter mais informações, consulte as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/) ou contacte [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras perguntas ou comentários.

## IA responsável

A Microsoft está empenhada em ajudar os nossos clientes a utilizar os nossos produtos de IA de forma responsável, a partilhar o que aprendemos e a criar parcerias baseadas na confiança através de ferramentas como as Notas de transparência e as Avaliações de impacto. Pode encontrar muitos destes recursos em [https://aka.ms/RAI](https://aka.ms/RAI).
A abordagem da Microsoft à IA responsável assenta nos nossos princípios de IA: equidade, fiabilidade e segurança, privacidade e segurança, inclusão, transparência e responsabilização.

Os modelos de linguagem natural, imagem e voz em grande escala — como os utilizados neste exemplo — podem comportar-se de formas injustas, pouco fiáveis ou ofensivas, causando assim danos. Consulte a [Nota de transparência do serviço Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) para se informar sobre os riscos e as limitações.

A abordagem recomendada para mitigar estes riscos consiste em incluir na sua arquitetura um sistema de segurança capaz de detetar e impedir comportamentos prejudiciais. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) disponibiliza uma camada independente de proteção, capaz de detetar conteúdos prejudiciais gerados por utilizadores e por IA em aplicações e serviços. O Azure AI Content Safety inclui APIs de texto e imagem que permitem detetar material prejudicial. Também disponibilizamos um Content Safety Studio interativo, onde pode ver, explorar e experimentar código de exemplo para detetar conteúdos prejudiciais em diferentes modalidades. A seguinte [documentação de início rápido](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) orienta-o na realização de pedidos ao serviço.

Outro aspeto a ter em conta é o desempenho global da aplicação. Nas aplicações multimodais e com vários modelos, consideramos que o desempenho significa que o sistema funciona conforme esperado por si e pelos seus utilizadores, incluindo não gerar resultados prejudiciais. É importante avaliar o desempenho global da aplicação utilizando [métricas de qualidade de geração, risco e segurança](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Pode avaliar a sua aplicação de IA no ambiente de desenvolvimento utilizando o [SDK do prompt flow](https://microsoft.github.io/promptflow/index.html). Quer utilize um conjunto de dados de teste ou um objetivo, as gerações da sua aplicação de IA generativa são avaliadas quantitativamente com avaliadores incorporados ou avaliadores personalizados à sua escolha. Para começar a avaliar o seu sistema com o SDK do prompt flow, pode seguir o [guia de início rápido](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Depois de executar uma avaliação, pode [visualizar os resultados no Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Marcas comerciais

Este projeto pode incluir marcas comerciais ou logótipos de projetos, produtos ou serviços. A utilização autorizada das marcas comerciais ou dos logótipos da Microsoft
está sujeita às
[Diretrizes de marcas e identidade da Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
A utilização de marcas comerciais ou logótipos da Microsoft em versões modificadas deste projeto não pode causar confusão nem sugerir o patrocínio da Microsoft.
A utilização de marcas comerciais ou logótipos de terceiros está sujeita às políticas desses terceiros.

## Obter ajuda

Se tiver problemas com o projeto, abra um [problema no GitHub](https://github.com/Azure/co-op-translator/issues). Para perguntas sobre a criação de aplicações de IA, utilize os canais da comunidade Microsoft Foundry:

[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Fórum de programadores do Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)