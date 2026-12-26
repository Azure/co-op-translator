# Utilizar o Co-op Translator com um agente de IA

Traduza a documentação do repositório e mantenha-a atualizada à medida que a origem muda.
A competência do Co-op Translator fornece a um agente as etapas para inspecionar o âmbito, pré-visualizar
o trabalho, traduzir e verificar o resultado.

## Quando utilizar

| Pedido | Utilizar o Co-op Translator? |
| --- | --- |
| Traduzir lições Markdown com ligações para vários idiomas | Sim: preserve a estrutura do repositório e reveja o resultado. |
| Atualizar as traduções existentes após uma integração | Sim: detete ficheiros em falta ou desatualizados e ignore as traduções que não foram alteradas. |
| Traduzir um notebook mantendo as células de código e os resultados | Sim: utilize a API de conteúdo assistida por agente ou um fornecedor configurado. |
| Verificar se as traduções estão atualizadas sem efetuar chamadas ao modelo | Sim: execute uma revisão determinística. |
| Traduzir uma frase curta numa conversa | Normalmente, não é necessária nenhuma ferramenta. |
| Localizar strings da interface da aplicação em pacotes de recursos | Utilize um fluxo de trabalho para esse formato de recurso. |

Não existe um limite fixo para o tamanho dos documentos. Os sinais úteis são vários
ficheiros ou idiomas, ligações e código que têm de sobreviver à tradução, e atualizações
repetidas. Mesmo um repositório pequeno pode beneficiar da sincronização.

## Instalar a competência

O pacote está em
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Contém um manifesto de plug-in portátil e uma competência. Requer um agente com
acesso a ficheiros locais e a comandos. Não inclui Python, credenciais de modelos nem
um servidor MCP.

### Plug-in do Codex

A partir de um checkout que contenha o plug-in, registe o marketplace e instale-o:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Assim que o pacote estiver disponível no ramo predefinido da origem, uma instalação remota
pode utilizar:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Os caminhos sparse limitam o checkout aos ficheiros do marketplace e do plug-in. Acrescente
`--ref <branch-or-tag>` ao testar um pacote antes de este chegar ao ramo
predefinido.

Inicie uma nova sessão do agente após a instalação. Num cliente de ambiente de trabalho compatível,
o marketplace do repositório também disponibiliza o plug-in no navegador de plug-ins.
Se as alterações não aparecerem, recarregue o cliente conforme descrito na documentação dos plug-ins.

### Outros clientes compatíveis com Agent Skills

Copie o diretório `plugins/co-op-translator/skills/co-op-translator` completo
para uma localização de competências suportada pelo seu cliente. Mantenha `references/` junto de
`SKILL.md`. Siga as instruções de instalação do cliente; colocar uma competência
em algum local de um repositório não garante que o cliente a carregue.

Para clientes que utilizam MCP, o [servidor MCP existente](mcp.md) fornece as mesmas
APIs de tradução. Configure-o separadamente se pretender chamadas a ferramentas em vez de
comandos Python locais.

## Peça ao agente para traduzir

Para uma primeira utilização explícita com o plug-in do Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

O Codex identifica as competências do plug-in como `plugin-name:skill-name`. Se copiou a competência
autónoma, o respetivo nome é `co-op-translator`. Utilize o nome apresentado pelo seletor de competências do
seu cliente.

Depois, experimente um pedido sem o nome do produto:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

A competência permite a invocação implícita. A sua seleção depende do
anfitrião, do pedido e das outras competências disponíveis. A instalação torna a competência
disponível; não garante que seja selecionada em todos os pedidos de tradução.

## Escolha quem efetua as chamadas ao modelo

| Modo | O que acontece | Credenciais |
| --- | --- | --- |
| Lote do repositório | O Co-op Translator deteta ficheiros, chama um fornecedor e escreve traduções e metadados de atualização. | [Azure OpenAI, OpenAI ou Anthropic](configuration.md) |
| Conteúdo assistido por agente | O agente anfitrião traduz blocos preparados de Markdown ou de notebooks; o Co-op Translator reconstrói o conteúdo. | Não é necessária uma chave LLM separada do Co-op Translator |
| Revisão ou execução de teste | O Co-op Translator verifica ficheiros locais ou estima o trabalho. | Não são necessárias credenciais de fornecedor |

Uma subscrição de agente não fornece credenciais de fornecedor para lotes do
repositório. O conteúdo assistido por agente não cria metadados de sincronização do repositório.
A tradução assistida por agente continua a consumir a utilização do modelo do agente anfitrião.
Os lotes do repositório utilizam a faturação e a quota do fornecedor configurado. As revisões e
execuções de teste não efetuam chamadas a modelos de tradução, embora pedir a um agente que as execute
continue a consumir a quota desse agente.
A tradução de texto em imagens utiliza o [fornecedor de imagens configurado](configuration.md#azure-ai-vision). Consulte os exemplos de [API](api.md) e [MCP](mcp.md) para conhecer os contratos exatos.

A sincronização normal volta a traduzir ficheiros desatualizados e pode substituir texto
humano aceite. Reveja as diferenças. As integrações que preservam as edições aceites podem
utilizar o fornecedor opcional do [estado da tradução](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Tornar o fluxo de trabalho visível num repositório que o utiliza

Se o seu repositório já utiliza o Co-op Translator, acrescente uma instrução breve às
orientações do agente que o seu cliente efetivamente lê. Por exemplo:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Esta é uma indicação de encaminhamento para esse repositório. Não instala o pacote nem
regista a competência globalmente.

## Descoberta antes da instalação

Estas são etapas distintas:

1. **Encontrar o projeto.** A documentação pesquisável, os metadados do pacote, as ligações de
   repositórios que o utilizam e uma listagem publicada de diretórios dão aos agentes formas
   de encontrar o Co-op Translator.
2. **Instalar ou ativar a integração.** Um utilizador ou agente carrega a competência através de
   um método de instalação suportado.
3. **Selecioná-la para uma tarefa.** O anfitrião vê a descrição e pode selecioná-la para
   um pedido correspondente.

Uma alteração ao README, por si só, não permite que todos os agentes descubram e instalem uma ferramenta. O
marketplace do repositório é um canal de distribuição, não uma listagem pública de diretórios.
A publicação num diretório público requer uma submissão e revisão separadas. Consulte
[manutenção do plug-in](agent-plugin-maintenance.md) para obter informações sobre o empacotamento e a validação.