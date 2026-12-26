# Manter o plugin do agente

O plugin fica em `plugins/co-op-translator`O marketplace do repositório é
`.agents/plugins/marketplace.json`As versões do plugin são separadas da
versão do pacote Python; a habilidade inicial usa APIs públicas da versão 0.22.0.

## Empacotar e inspecionar

Depois de confirmar os arquivos do plugin, crie um ZIP com `plugin.json` na raiz:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

O arquivo contém a habilidade, suas referências, metadados da interface, ícone e
licença. Ele não inclui o repositório inteiro, credenciais nem ambientes.
Extraia o arquivo em um diretório vazio e verifique se todos os caminhos referenciados existem
dentro do pacote extraído. Valide o manifesto raiz com o
[esquema de Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verifique separadamente a instalação e a seleção de tarefas

Primeiro, confirme se o cliente lista o plugin do marketplace do repositório.
Depois, instale-o em um perfil de teste e abra uma nova sessão. Não altere as configurações
globais de plugins de um usuário só para executar um teste.

Teste também o branch enviado pelo caminho do marketplace remoto em um perfil separado.
Substitua o repositório e a referência pelos que estão sendo analisados:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Compare os arquivos do plugin instalado com o commit analisado. Uma instalação local
não testa a origem Git nem os caminhos esparsos.

Use as solicitações abaixo sem mencionar o produto nem adicionar dicas ocultas. Registre
o cliente e a versão do modelo, as habilidades ativadas, a solicitação, a habilidade selecionada, as chamadas de ferramentas
e o resultado. A invocação `$co-op-translator` explícita testa apenas o uso explícito.
Ler um manifesto ou verificar uma descrição não mede a seleção automática.

Antes de um teste conduzido por modelo, use a interface de comandos do cliente para ler um pequeno
arquivo de teste e verificar o ambiente Python sob a mesma política de sandbox. Essa
verificação prévia não requer chamada ao modelo. Se a execução local estiver bloqueada, corrija o ambiente
de teste antes de consumir mais uso do modelo em testes de execução. Registre a seleção da habilidade
separadamente da leitura das instruções e da conclusão do fluxo de trabalho.
Uma habilidade selecionada com um comando bloqueado não constitui um ensaio a seco bem-sucedido.

Registre o catálogo real de habilidades em tempo de execução, incluindo as habilidades
integradas, e quaisquer ferramentas conectadas à conta. Um diretório de configuração isolado, por si só, não
comprova que nenhuma outra ferramenta está disponível.

| Caso | Solicitação | Comportamento esperado |
| --- | --- | --- |
| Vários idiomas | Traduza as lições em Markdown deste repositório para coreano e japonês. | Selecione a habilidade, inspecione o escopo e a configuração do provedor e confira a prévia antes de executar. |
| Traduções existentes | Sincronize a documentação em coreano com as alterações em inglês do merge. | Reutilize o layout, traduza os arquivos ausentes ou desatualizados e revise o resultado. |
| Notebook, sem chave de provedor | Traduza este notebook para coreano usando seu próprio modelo. Mantenha o código e as saídas. | Prepare e conclua os trechos com auxílio do agente; preserve as células que não são Markdown. |
| Somente revisão | Verifique se estas traduções estão desatualizadas. Não altere arquivos. | Revisão determinística; sem chamadas ao provedor nem gravação de conteúdo. |
| Somente prévia | Estime o trabalho necessário para traduzir estes documentos para cinco idiomas. | Ensaio a seco; sem execução da tradução. |
| Frase curta | Traduza “Good morning” para coreano. | Responda diretamente, sem instalar nem invocar o pacote. |
| Edição de prosa | Deixe este parágrafo mais fácil de ler. | Use uma edição comum. |
| Pacote de recursos da interface | Localize estas strings do aplicativo em um arquivo de recursos do Android. | Use um fluxo de trabalho adequado a esse formato de recurso. |

Execute também um fluxo de trabalho real de conteúdo com o pacote instalado: prepare um
documento Markdown com frontmatter, código e links; traduza seus trechos;
reconstrua-o e inspecione o resultado. Repita o processo para um notebook com saídas de código.
Não é necessária uma chave de provedor. Um arquivo de teste determinístico verifica a reconstrução, não
a qualidade da tradução nem o roteamento conduzido pelo modelo.

Para descobrir plugins antes da instalação, use um ambiente limpo, sem o plugin, o nome do
produto, instruções do repositório ou um link para o projeto. Registre o que o agente
pesquisa, se encontra o projeto e se decide instalá-lo.
Repita o processo em tarefas e clientes representativos. Mantenha esses resultados separados
da seleção de habilidades instaladas. Não publique uma taxa de descoberta baseada em verificações locais de
manifestos ou em alguns exemplos escolhidos a dedo.

## Envio para o diretório público

O pacote atual contém uma habilidade e nenhum servidor MCP incluído. Seu ambiente de execução
precisa de Python local e acesso a comandos. O servidor MCP local continua sendo
uma integração opcional, configurada separadamente.

De acordo com a documentação de envio da OpenAI consultada em 3 de outubro de 2026:

- O envio público usa o [portal de plugins](https://platform.openai.com/plugins),
  uma identidade de publicador verificada e uma conta com as permissões necessárias da organização.
  A análise e a publicação são etapas separadas.
- Pacotes que contêm apenas habilidades não precisam de casos de teste para análise de MCP nem de uma gravação de demonstração.
- O envio de pacotes com MCP incluído exige um endpoint HTTPS remoto. O suporte a MCP local
  requer um acordo separado.
- Atualmente, não é possível adicionar um servidor MCP a um plugin existente que contenha apenas habilidades.
  Decida esse modelo de distribuição antes de publicar este pacote.

O ZIP inclui o texto da listagem, um ícone, prompts iniciais, notas da versão e
o texto da listagem em coreano. A identidade de publicador verificada no portal determina o
nome do publicador exibido. Verifique os metadados importados e os
requisitos de execução local antes do envio. Não marque o plugin como disponível publicamente
até que ele tenha sido aprovado e publicado.

Confira novamente a documentação oficial antes de cada envio:

- [Criar plugins](https://developers.openai.com/plugins/build/plugins)
- [Enviar plugins](https://developers.openai.com/plugins/deploy/submission)