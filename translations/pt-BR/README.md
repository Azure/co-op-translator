# Co-op Translator

Mantenha a documentação multilíngue do GitHub atualizada à medida que seu conteúdo de origem evolui.

O Co-op Translator detecta alterações no conteúdo de origem, atualiza traduções desatualizadas e preserva os links e a estrutura de Markdown, notebooks do Jupyter e imagens.

**Usando um agente de IA?** Instale a [skill do Co-op Translator](./docs/agents.md) para traduzir a documentação do repositório, sincronizar arquivos alterados e revisar os resultados. Use-a quando vários idiomas, documentos vinculados ou atualizações recorrentes exigirem um fluxo de trabalho repetível.

Traduza Markdown e notebooks com **Azure OpenAI, OpenAI ou Anthropic**. Por padrão, a tradução de imagens usa **GPT-6.1 Terra no Azure OpenAI**. Ele lê e traduz o texto em uma única solicitação; em seguida, o renderizador existente o posiciona na imagem original. [Configure o Terra ou escolha o Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Com as credenciais do Document Intelligence configuradas, uma resposta inválida do Azure OpenAI para uma imagem é processada novamente para essa imagem e idioma, usando OCR e tradução de texto separados.

> [!WARNING]
> **Atualização da versão 0.24.x** — Quando nenhum provedor de imagens é selecionado, as execuções de tradução de imagens agora enviam a imagem inteira ao Azure OpenAI. Configure sua implantação do Terra antes de atualizar ou defina `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` para usar OCR separado. Para manter temporariamente o provedor anterior, defina `azure_computer_vision` explicitamente. A Microsoft vai [encerrar o Image Analysis 4.0 em 25 de setembro de 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). As execuções somente de texto não são afetadas.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pacote Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Contêiner: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licença: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Downloads mensais](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Primeiros passos](#get-started)** · **[Veja repositórios reais](#see-co-op-translator-in-real-repositories)** · **[Leia a documentação](https://azure.github.io/co-op-translator/)**

## Veja o resultado e experimente

Veja o Co-op Translator em uso em **Agentes de IA para iniciantes**: a mesma seção do README em inglês e coreano.

| Inglês | Coreano |
| --- | --- |
| [![README em inglês: Introdução](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README em coreano: Introdução](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Fonte em inglês](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Tradução para coreano](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Experimente o pequeno exemplo de tradução](./docs/first-translation.md)**: visualize dois arquivos Markdown sem credenciais, traduza-os, edite a fonte e confira as diferenças na tradução e os resultados da revisão.

A CLI atualiza os arquivos alterados e ignora as traduções que não foram modificadas.

**Edição manual de traduções?** Quando a fonte muda, os fluxos de trabalho padrão da CLI e do Actions traduzem novamente o arquivo afetado por inteiro e podem sobrescrever seu texto. Revise cada atualização antes de fazer o merge. Para preservar edições humanas aceitas no nível de blocos Markdown, é necessário um provedor opcional de [estado de tradução da API Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

As integrações Python podem escolher um [deployment do Azure separado para recuperação de Markdown](./docs/api.md#configure-markdown-recovery-models).

## Por que usar o Co-op Translator?

A tradução não termina quando um modelo retorna o texto. A documentação de um repositório precisa permanecer completa, fácil de navegar e sincronizada após cada alteração na fonte.

| Problema | Como o Co-op Translator ajuda |
| --- | --- |
| O conteúdo de origem muda continuamente | Hashes da fonte e metadados específicos por idioma identificam arquivos desatualizados e ignoram traduções inalteradas. |
| Documentos longos não cabem em uma única resposta confiável do modelo | O Markdown é dividido em partes gerenciáveis, com novas tentativas e divisão em partes menores para as seções que falharem. |
| Os modelos podem alterar a estrutura ou os destinos do Markdown | Verificações de estrutura e proteção baseada em analisador preservam URLs, código e estrutura do Markdown. |
| Os links precisam acompanhar a árvore do repositório traduzido | Os links relativos de Markdown, notebooks, imagens e arquivos README são reescritos para `translations/<lang>/...`. |
| Um repositório contém mais do que prosa | Um único fluxo de trabalho pode lidar com Markdown, notebooks do Jupyter, texto em imagens e revisão no nível do repositório. |

## Veja o Co-op Translator em repositórios reais

O Co-op Translator já foi usado em repositórios de aprendizado de código aberto da Microsoft que combinam lições, exemplos de código, links, notebooks e recursos complementares.

| Repositório | Traduções |
| --- | --- |
| [Agentes de IA para iniciantes](https://github.com/microsoft/ai-agents-for-beginners) | [Explorar traduções](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [IA generativa para iniciantes](https://github.com/microsoft/generative-ai-for-beginners) | [Explorar traduções](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP para iniciantes](https://github.com/microsoft/mcp-for-beginners) | [Explorar traduções](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Explore mais repositórios multilíngues de aprendizado da Microsoft</summary>

- [LangChain4j para iniciantes](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD para iniciantes](https://github.com/microsoft/AZD-for-beginners)
- [IA de borda para iniciantes](https://github.com/microsoft/edgeai-for-beginners)
- [Criando agentes de IA do zero à produção](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [Exemplo de servidor MCP e PostgreSQL: análise de vendas no varejo](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [IA generativa para iniciantes usando .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [IA generativa para iniciantes usando Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Aprendizado de máquina para iniciantes](https://aka.ms/ml-beginners)
- [Ciência de dados para iniciantes](https://aka.ms/datascience-beginners)
- [IA para iniciantes](https://aka.ms/ai-beginners)
- [Cibersegurança para iniciantes](https://github.com/microsoft/Security-101)
- [Desenvolvimento Web para iniciantes](https://aka.ms/webdev-beginners)
- [IoT para iniciantes](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Primeiros passos

Instale o Co-op Translator e visualize o trabalho sem configurar credenciais de provedores:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configure [as credenciais do Azure OpenAI, OpenAI ou Anthropic](./docs/configuration.md), depois execute a tradução e a revisão determinística:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Para uma primeira execução, comece por [Escolha seu fluxo de trabalho](./docs/workflows.md). Ele compara a tradução local, a automação com Python, o GitHub Actions, os contêineres e a integração com agentes ou editores.

Para sites de documentação com uma pasta de tradução personalizada, use
`translate -r docs --translations-dir i18n -l "ko" -md` para gravar em
`docs/i18n/ko/`. Consulte a [referência da CLI](./docs/cli.md#common-examples) para ver as regras de caminho.

Para lotes maiores de texto, use `translate -l "ko ja" -md --concurrency 4` para processar até quatro traduções de arquivos por/idioma de cada vez. O padrão é um. Consulte [concorrência de texto](./docs/cli.md#text-concurrency) para ver o escopo e o uso.

Quer começar com uma solicitação de pull de tradução? Siga [Sua primeira PR de tradução do README](./docs/github-actions.md#your-first-readme-translation-pr): escolha um idioma, visualize o trabalho e gere e revise uma tradução do README antes de fazer o merge. Não é necessário configurar um serviço de imagens.

## Como funciona

1. **Planejar:** analise o repositório, normalize os códigos de idioma e identifique conteúdo de origem novo ou desatualizado.
2. **Traduzir:** processe Markdown, células de notebooks e texto em imagens com os provedores configurados. Agentes de host MCP podem traduzir trechos de Markdown e notebooks.
3. **Preservar a estrutura:** proteja o código e os destinos das URLs; em seguida, reescreva os caminhos relativos para a árvore do repositório traduzido.
4. **Acompanhar e revisar:** salve metadados específicos por idioma para que execuções posteriores possam ignorar arquivos inalterados e informar traduções ausentes, desatualizadas ou estruturalmente incompletas.

O conteúdo traduzido permanece no repositório, onde pode ser revisado, versionado e atualizado junto com a fonte.

Os arquivos de origem e as células dos notebooks agora usam SHA-256. Ao atualizar, os metadados MD5 antigos marcam as traduções como desatualizadas uma vez. Visualize os arquivos afetados com `translate -l "ko" -md --dry-run` antes de executar um lote de tradução pago.

Os metadados específicos por idioma acompanham a atualização das traduções; saiba mais sobre [como gerenciar traduções como artefatos de software versionados](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Escolha sua interface

| Interface | Ideal para | Guia |
| --- | --- | --- |
| CLI | Trabalho e scripts em repositórios locais | [Referência da CLI](./docs/cli.md) |
| API Python | Aplicativos e automação personalizada | [API Python](./docs/api.md) |
| Servidor MCP | Fluxos de trabalho com agentes e editores, incluindo tradução de trechos de Markdown e notebooks por agentes de host | [Servidor MCP](./docs/mcp.md) |
| GitHub Actions | Tradução de repositório em CI | [GitHub Actions](./docs/github-actions.md) |
| Contêiner | Execuções isoladas ou repetíveis da CLI | [Execução rápida](#container) |

### Contêiner

Execução rápida do contêiner com Bash ou Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Execução rápida do contêiner com PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Destaque da Microsoft

- **Série O futuro da IA da Microsoft:** [Desbloqueie a colaboração global com o Co-op Translator: automatize traduções de Markdown e imagens usando o Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Destaque da Microsoft:** [Ampliando a acessibilidade multilíngue com o Co-op Translator: um estudo de caso do Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Desbloqueando o domínio multilíngue: conheça o Co-op Translator com o Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Destaque da Microsoft: Co-op Translator e Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Estudos de caso e análises aprofundadas de engenharia

### Estudos de caso

- [Automatize traduções de Markdown e imagens com o Co-op Translator: estudo de caso do Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Tradução dos currículos de IA e aprendizado de máquina para iniciantes em menos de um dia](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Análises aprofundadas de engenharia

- [Repensando a tradução de documentação: tratando traduções como ativos de software versionados](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Corrigindo Markdown corrompido em traduções por IA: fortalecendo um pipeline de produção](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentação

- [Site da documentação](https://azure.github.io/co-op-translator/)
- [Escolha seu fluxo de trabalho](./docs/workflows.md)
- [Configuração](./docs/configuration.md)
- [Configuração do Azure AI](./docs/azure-ai-setup.md)
- [Referência da CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Servidor MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Modelo de idiomas do README](./docs/readme-languages-template.md)
- [Idiomas com suporte](./docs/supported-languages.md)
- [Solução de problemas](./docs/troubleshooting.md)

### Guia específico da Microsoft

> [!NOTE]
> Somente para mantenedores dos repositórios “For Beginners” da Microsoft.

- [Atualizar a lista “outros cursos”](./docs/microsoft-beginners.md)

## Idiomas com suporte e clonagem

O Co-op Translator oferece suporte a mais de 50 códigos de idioma e localidade. Expanda esta seção para explorar os arquivos README traduzidos e saber como clonar o repositório sem os recursos de tradução.

<details>
<summary>Ver idiomas com suporte e instruções de sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Tcheco](../cs/README.md) | [Dinamarquês](../da/README.md) | [Holandês](../nl/README.md) | [Estoniano](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polonês](../pl/README.md) | [Português (Brasil)](./README.md) | [Português (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente?**
>
> Este repositório inclui traduções para mais de 50 idiomas, o que aumenta significativamente o tamanho do download. Para clonar sem as traduções, use o checkout esparso:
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
> Assim, você terá tudo de que precisa para concluir o curso com um download muito mais rápido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Como contribuir

Você conhece algum idioma e percebeu um problema de tradução? [Faça sua primeira contribuição sem programar](./CONTRIBUTING.md#your-first-contribution-no-coding-required) compartilhando um exemplo ou revisando uma correção sugerida.

Consulte [CONTRIBUTING.md](./CONTRIBUTING.md) para saber como configurar o ambiente de desenvolvimento, conhecer as convenções de código e obter orientações sobre pull requests.

[![colaboradores do co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Código de Conduta

Este projeto adotou o [Código de Conduta de Código Aberto da Microsoft](https://opensource.microsoft.com/codeofconduct/).
Para saber mais, consulte as [Perguntas frequentes sobre o Código de Conduta](https://opensource.microsoft.com/codeofconduct/faq/) ou entre em contato com [opencode@microsoft.com](mailto:opencode@microsoft.com) se tiver outras dúvidas ou comentários.

## IA responsável

A Microsoft está comprometida em ajudar os clientes a usar nossos produtos de IA de forma responsável, compartilhar nossos aprendizados e construir parcerias baseadas na confiança por meio de ferramentas como Notas de Transparência e Avaliações de Impacto. Muitos desses recursos podem ser encontrados em [https://aka.ms/RAI](https://aka.ms/RAI).
A abordagem da Microsoft para uma IA responsável se baseia em nossos princípios de IA: imparcialidade, confiabilidade e segurança, privacidade e proteção, inclusão, transparência e responsabilização.

Modelos de linguagem natural, imagem e fala em grande escala — como os usados neste exemplo — podem se comportar de maneiras injustas, pouco confiáveis ou ofensivas, causando danos. Consulte a [Nota de transparência do Azure OpenAI Service](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) para se informar sobre os riscos e as limitações.

A abordagem recomendada para mitigar esses riscos é incluir na arquitetura um sistema de segurança capaz de detectar e impedir comportamentos prejudiciais. [O Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) oferece uma camada independente de proteção, capaz de detectar conteúdo prejudicial gerado por usuários e por IA em aplicativos e serviços. O Azure AI Content Safety inclui APIs de texto e imagem que permitem detectar material prejudicial. Também oferecemos o Content Safety Studio interativo, que permite visualizar, explorar e experimentar códigos de exemplo para detectar conteúdo prejudicial em diferentes modalidades. A seguinte [documentação de início rápido](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) orienta você sobre como fazer solicitações ao serviço.

Outro aspecto a considerar é o desempenho geral do aplicativo. Em aplicativos multimodais e com vários modelos, consideramos que o desempenho significa que o sistema funciona conforme esperado por você e pelos usuários, inclusive sem gerar resultados prejudiciais. É importante avaliar o desempenho geral do seu aplicativo usando [métricas de qualidade de geração, risco e segurança](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Você pode avaliar seu aplicativo de IA no ambiente de desenvolvimento usando o [SDK do prompt flow](https://microsoft.github.io/promptflow/index.html). Com um conjunto de dados de teste ou um objetivo, as gerações do seu aplicativo de IA generativa são avaliadas quantitativamente com avaliadores integrados ou avaliadores personalizados de sua escolha. Para começar a usar o SDK do prompt flow para avaliar seu sistema, siga o [guia de início rápido](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Depois de executar uma avaliação, você pode [visualizar os resultados no Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Marcas registradas

Este projeto pode conter marcas registradas ou logotipos de projetos, produtos ou serviços. O uso autorizado de marcas registradas ou logotipos da Microsoft
está sujeito às
[Diretrizes de Marca e Marcas Registradas da Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
O uso de marcas registradas ou logotipos da Microsoft em versões modificadas deste projeto não deve causar confusão nem sugerir o patrocínio da Microsoft.
Qualquer uso de marcas registradas ou logotipos de terceiros está sujeito às políticas desses terceiros.

## Obter ajuda

Para relatar problemas no projeto, abra uma [issue no GitHub](https://github.com/Azure/co-op-translator/issues). Para dúvidas sobre como criar aplicativos de IA, use os canais da comunidade do Microsoft Foundry:

[![Discord do Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Fórum de Desenvolvedores do Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)