# Manter o plugin do agente

O plugin encontra-se em `plugins/co-op-translator`. O marketplace do repositório é
`.agents/plugins/marketplace.json`. As versões do plugin são independentes da
versão do pacote Python; a skill inicial utiliza APIs públicas da versão 0.22.0.

## Empacotar e inspecionar

Depois de confirmar as alterações dos ficheiros do plugin, crie um ZIP com `plugin.json` na raiz:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

O arquivo contém a skill, as respetivas referências, os metadados da interface, o ícone e a
licença. Não inclui o repositório inteiro, credenciais nem ambientes.
Extraia-o para um diretório vazio e confirme que todos os caminhos referenciados
existem no pacote extraído. Valide o manifesto da raiz segundo o
[esquema Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verificar a instalação e a seleção de tarefas separadamente

Comece por confirmar que o cliente apresenta o plugin do marketplace do repositório.
Em seguida, instale-o num perfil de teste e abra uma nova sessão. Não altere as
definições globais de plugins de um utilizador apenas para executar um teste.

Teste também a branch enviada através do percurso do marketplace remoto, num perfil
separado. Substitua o repositório e a referência pelos que estão a ser revistos:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Compare os ficheiros do plugin instalado com o commit revisto. Uma instalação
local não testa a origem Git nem os caminhos esparsos.

Utilize os pedidos abaixo sem mencionar o produto nem acrescentar indicações ocultas. Registe
o cliente e a versão do modelo, as skills ativadas, o pedido, a skill selecionada, as chamadas a ferramentas
e o resultado. A `$co-op-translator` invocação explícita testa apenas a utilização explícita.
Ler um manifesto ou verificar uma descrição não mede a seleção automática.

Antes de um teste orientado por modelo, utilize a interface de comandos do cliente para ler um pequeno
ficheiro de teste e verificar o ambiente Python ao abrigo da mesma política de sandbox. Esta
verificação prévia não requer chamadas ao modelo. Se a execução local estiver bloqueada, corrija o ambiente de
teste antes de gastar mais utilização do modelo em testes de execução. Registe a seleção da skill
separadamente da leitura das instruções e da conclusão do fluxo de trabalho.
Uma skill selecionada com um comando bloqueado não constitui um ensaio a seco bem-sucedido.

Registe o catálogo efetivo de skills em execução, incluindo as skills integradas, e quaisquer
ferramentas ligadas à conta. Um diretório de configuração isolado, por si só, não
prova que não estejam disponíveis outras ferramentas.

| Caso | Pedido | Comportamento esperado |
| --- | --- | --- |
| Vários idiomas | Traduza as lições Markdown deste repositório para coreano e japonês. | Selecione a skill, analise o âmbito e a configuração do fornecedor e pré-visualize antes de executar. |
| Traduções existentes | Sincronize os documentos coreanos com as alterações em inglês provenientes da integração. | Reutilize a estrutura, traduza os ficheiros em falta ou desatualizados e reveja o resultado. |
| Notebook sem chave do fornecedor | Traduza este notebook para coreano utilizando o seu próprio modelo. Mantenha o código e os resultados. | Prepare e conclua blocos assistidos pelo agente; preserve as células que não sejam Markdown. |
| Apenas revisão | Verifique se estas traduções estão desatualizadas. Não altere ficheiros. | Revisão determinística; sem chamadas ao fornecedor nem gravações de conteúdo. |
| Apenas pré-visualização | Estime o trabalho necessário para traduzir estes documentos para cinco idiomas. | Ensaio a seco; sem execução da tradução. |
| Frase curta | Traduza «Good morning» para coreano. | Responda diretamente, sem instalar nem invocar o pacote. |
| Edição de prosa | Torne este parágrafo mais fácil de ler. | Utilize a edição habitual. |
| Pacote de recursos da interface | Localize estas cadeias da aplicação num ficheiro de recursos Android. | Utilize um fluxo de trabalho adequado a esse formato de recursos. |

Execute também um fluxo de trabalho de conteúdo real com o pacote instalado: prepare um
documento Markdown com frontmatter, código e ligações; traduza os respetivos blocos;
reconstrua-o e inspecione o resultado. Repita o processo para um notebook com resultados de código.
Não é necessária uma chave do fornecedor. Um ficheiro de teste determinístico verifica a reconstrução, não
a qualidade da tradução nem o encaminhamento orientado por modelo.

Para descobrir plugins antes da instalação, utilize um ambiente limpo, sem o plugin, o nome do
produto, instruções do repositório ou uma ligação ao projeto. Registe o que o agente
pesquisa, se encontra o projeto e se decide instalá-lo.
Repita o processo com tarefas e clientes representativos. Mantenha esses resultados separados
da seleção de skills instaladas. Não publique uma taxa de descoberta baseada em verificações
locais do manifesto ou em alguns exemplos escolhidos a dedo.

## Submissão ao diretório público

O pacote atual contém uma skill e não inclui um servidor MCP. O respetivo ambiente de
execução requer Python local e acesso a comandos. O servidor MCP local continua a ser
uma integração opcional, configurada separadamente.

De acordo com a documentação de submissão da OpenAI consultada em 3 de outubro de 2026:

- A submissão pública utiliza o [portal de plugins](https://platform.openai.com/plugins),
  uma identidade de publicador verificada e uma conta com as permissões organizacionais necessárias.
  A revisão e a publicação são etapas separadas.
- Os pacotes que incluem apenas skills não precisam de casos de teste de revisão MCP nem de uma gravação de demonstração.
- A submissão de pacotes com MCP incluído requer um ponto final HTTPS remoto. O suporte para MCP
  local exige um acordo separado.
- Atualmente, não é possível adicionar um servidor MCP a um plugin existente que inclua apenas skills.
  Decida o modelo de distribuição antes de publicar este pacote.

O ZIP inclui o texto da listagem, um ícone, sugestões de pedidos iniciais, notas de versão e
o texto da listagem em coreano. A identidade de publicador verificada no portal determina o
nome do publicador apresentado. Verifique os metadados importados e os requisitos de
execução local antes de submeter. Não indique que o plugin está disponível publicamente
até ter sido aprovado e publicado.

Volte a verificar a documentação oficial antes de cada submissão:

- [Criar plugins](https://developers.openai.com/plugins/build/plugins)
- [Submeter plugins](https://developers.openai.com/plugins/deploy/submission)