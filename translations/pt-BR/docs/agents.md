# Use o Co-op Translator com um agente de IA

Traduza a documentação do repositório e mantenha-a atualizada conforme a fonte muda.
A skill do Co-op Translator fornece a um agente as etapas para inspecionar o escopo, pré-visualizar
o trabalho, traduzir e verificar o resultado.

## Quando usar

| Solicitação | Usar o Co-op Translator? |
| --- | --- |
| Traduzir lições Markdown vinculadas para vários idiomas | Sim: preserve a estrutura do repositório e revise o resultado. |
| Atualizar traduções existentes após uma mesclagem | Sim: detectar arquivos ausentes ou desatualizados e ignorar traduções que não mudaram. |
| Traduzir um notebook preservando as células de código e as saídas | Sim: use a API de conteúdo assistida por agente ou um provedor configurado. |
| Verificar se as traduções estão atualizadas sem fazer chamadas ao modelo | Sim: executar uma revisão determinística. |
| Traduzir uma frase curta no chat | Em geral, não é necessário usar uma ferramenta. |
| Localizar strings da interface do aplicativo em pacotes de recursos | Use um fluxo de trabalho adequado a esse formato de recurso. |

Não há um limite fixo para o tamanho do documento. Os sinais úteis são vários
arquivos ou idiomas, links e código que precisam ser preservados durante a tradução e atualizações
recorrentes. Mesmo um repositório pequeno pode se beneficiar da sincronização.

## Instalar a skill

O pacote está em
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Ele contém um manifesto de plugin portátil e uma skill. É necessário um agente com acesso
a arquivos locais e comandos. Ele não inclui Python, credenciais de modelo nem
um servidor MCP.

### Plugin do Codex

Em um checkout que contenha o plugin, registre o marketplace e instale-o:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Quando o pacote estiver disponível no branch padrão upstream, uma instalação remota
poderá usar:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Os caminhos esparsos limitam o checkout aos arquivos do marketplace e do plugin. Acrescente
`--ref <branch-or-tag>` ao testar um pacote antes de ele chegar ao branch
padrão.

Abra uma nova sessão do agente após a instalação. Em um cliente de desktop compatível,
o marketplace do repositório também mostra o plugin no navegador de plugins.
Se as alterações não aparecerem, recarregue o cliente conforme descrito na documentação dos plugins.

### Outros clientes compatíveis com Agent Skills

Copie o `plugins/co-op-translator/skills/co-op-translator` diretório
completo para um local de skills compatível com seu cliente. Mantenha `references/` junto com
`SKILL.md`. Siga as instruções de instalação do cliente; colocar uma skill
em algum lugar de um repositório não garante que o cliente a carregue.

Para clientes que usam MCP, o [servidor MCP](mcp.md) existente fornece as mesmas
APIs de tradução. Configure-o separadamente se quiser chamadas de ferramentas em vez de
comandos locais do Python.

## Peça ao agente para traduzir

Para um primeiro uso explícito com o plugin do Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

O Codex identifica as skills do plugin como `plugin-name:skill-name`. Se você copiou a
skill independente, o nome dela é `co-op-translator`. Use o nome exibido pelo
seletor de skills do seu cliente.

Em seguida, tente fazer uma solicitação sem mencionar o nome do produto:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

A skill permite invocação implícita. A seleção depende do
host, da solicitação e das outras skills disponíveis. A instalação torna a skill
disponível, mas não garante que ela seja selecionada em todas as solicitações de tradução.

## Escolha quem fará as chamadas ao modelo

| Modo | O que acontece | Credenciais |
| --- | --- | --- |
| Lote do repositório | O Co-op Translator encontra arquivos, chama um provedor, grava traduções e metadados de atualização. | [Azure OpenAI, OpenAI ou Anthropic](configuration.md) |
| Conteúdo assistido por agente | O agente host traduz trechos preparados de Markdown ou notebook; o Co-op Translator reconstrói o conteúdo. | Nenhuma chave de LLM separada do Co-op Translator |
| Revisão ou simulação | O Co-op Translator verifica arquivos locais ou estima o trabalho. | Nenhuma credencial de provedor |

Uma assinatura de agente não fornece credenciais de provedor para lotes do
repositório. O conteúdo assistido por agente não cria metadados de sincronização do repositório.
A tradução assistida por agente ainda consome o uso do modelo do agente host.
Os lotes do repositório usam a cobrança e a cota do provedor configurado. Revisões e
simulações não fazem chamadas a modelos de tradução, embora pedir a um agente para executá-las
ainda consuma a cota desse agente.
A tradução de texto em imagens usa o [provedor de imagens configurado](configuration.md#azure-ai-vision). Consulte os exemplos de [API](api.md) e [MCP](mcp.md) para ver os contratos exatos.

A sincronização normal traduz novamente arquivos desatualizados e pode substituir textos
humanos aprovados. Revise o diff. Integrações que preservam edições aprovadas podem
usar o provedor opcional de [estado da tradução](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Torne o fluxo de trabalho visível em um repositório que o utiliza

Se seu repositório já usa o Co-op Translator, adicione uma instrução breve às
orientações do agente que seu cliente realmente lê. Por exemplo:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Esta é uma dica de direcionamento para esse repositório. Ela não instala o pacote nem
registra a skill globalmente.

## Descoberta antes da instalação

Estas são etapas distintas:

1. **Encontrar o projeto.** Documentação pesquisável, metadados de pacotes, links de
   repositórios que o utilizam e uma listagem de diretório publicada oferecem aos agentes maneiras
   de encontrar o Co-op Translator.
2. **Instalar ou habilitar a integração.** Um usuário ou agente carrega a skill por meio de
   um método de instalação compatível.
3. **Selecioná-la para uma tarefa.** O host vê sua descrição e pode escolhê-la para
   uma solicitação correspondente.

Uma alteração no README, por si só, não permite que todos os agentes descubram e instalem uma ferramenta. O
marketplace do repositório é uma via de distribuição, não uma listagem em diretório público.
A publicação em um diretório público exige um envio e uma revisão separados. Consulte
[a manutenção do plugin](agent-plugin-maintenance.md) para informações sobre empacotamento e validação.