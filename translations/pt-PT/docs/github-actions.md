# GitHub Actions

Utilize o GitHub Actions quando quiser que um repositório traduza automaticamente a documentação alterada e abra um pedido de pull request com os resultados gerados.

Comece pela configuração padrão `GITHUB_TOKEN` incluindo repositórios de organizações cuja política o permita. Consulte [Configuração da GitHub App](#github-app-setup) quando a sua organização exigir uma identidade de App ou precisar de execuções automáticas de fluxos de trabalho subsequentes.

**Edições manuais:** estes fluxos de trabalho voltam a traduzir por inteiro os ficheiros de origem alterados e podem substituir o texto editado nas respetivas traduções. Reveja cada PR antes de o integrar. Para preservar, ao nível dos blocos Markdown, as edições aceites, é necessária uma integração personalizada com o [fornecedor de estado de tradução da API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## O seu primeiro PR de tradução do README

Comece com um único ficheiro de raiz `README.md` e um idioma de destino. Este fluxo de trabalho traduz apenas Markdown, pelo que não é necessário o Azure AI Vision.

1. Copie [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([ver o modelo no GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) para `.github/workflows/translate-readme.yml` no repositório que pretende traduzir e confirme-o no ramo predefinido desse repositório. O modelo utiliza a ação principal em `Azure/co-op-translator@main`, que instala a CLI a partir da mesma referência de origem. Fixe uma confirmação revista para garantir execuções reproduzíveis.
2. Abra **Actions > Traduzir README > Executar fluxo de trabalho**, escolha um idioma e mantenha a opção **Apenas pré-visualização** selecionada. Reveja a estimativa de tokens na etapa de pré-visualização. A pré-visualização não chama fornecedores de modelos, não grava traduções nem cria um PR.
3. Adicione os segredos de um [fornecedor de texto](#prerequisites)e ative a opção **Permitir que o GitHub Actions crie e aprove pedidos de pull request** em **Definições > Actions > Geral**. O modelo solicita `contents: write` e `pull-requests: write` para a respetiva tarefa; não é necessário alterar as permissões predefinidas de todos os fluxos de trabalho. Se a política da organização bloquear estas permissões ou esta definição, peça a um administrador informações sobre uma [GitHub App](#github-app-setup).
4. Volte a executar o fluxo de trabalho com a opção **Apenas pré-visualização** desmarcada. O fluxo de trabalho faz a pré-visualização, traduz e executa `co-op-review --readme-only`, e só cria ou atualiza um PR de tradução depois de a tradução e a revisão serem concluídas com êxito. O resumo do fluxo de trabalho inclui uma ligação para o PR.
5. Reveja o texto e as alterações aos ficheiros no PR e, em seguida, integre-o quando estiver pronto. O fluxo de trabalho não o integra automaticamente.

O PR contém apenas `translations/<language>/README.md` e o respetivo ficheiro de metadados de idioma. O README de origem permanece inalterado e as ligações para outros documentos continuam a apontar para os documentos de origem. O corpo do PR indica os ficheiros alterados e os resultados da revisão estrutural. Se a tradução ou a revisão falhar, consulte o resumo do fluxo de trabalho e os registos da etapa com falhas; não será criado nenhum PR. Se não houver alterações, não é necessário criar um novo PR.

**Nota sobre organizações e CI:** Uma GitHub App é opcional, não é um requisito por o repositório pertencer a uma organização. Com `GITHUB_TOKEN`, os fluxos de trabalho de pedidos de pull request para abrir, atualizar ou reabrir um PR exigem que um utilizador com acesso de escrita selecione **Aprovar a execução de fluxos de trabalho**. Os fluxos de trabalho de push não são acionados por este token. Para CI subsequente sem supervisão, consulte [Configuração da GitHub App](#github-app-setup) e as [regras de acionamento de fluxos de trabalho do GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Pré-requisitos

Antes de criar o fluxo de trabalho, configure os segredos do serviço de IA necessários para a execução da tradução.

A tradução de texto requer um fornecedor de modelos de linguagem:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, e, opcionalmente, `OPENAI_ORG_ID` e `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, e, opcionalmente, `ANTHROPIC_BASE_URL`

Por predefinição, a tradução de imagens utiliza o GPT-6.1 Terra. [Consulte as etapas de migração](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) antes de atualizar fluxos de trabalho que não incluam `CO_OP_TRANSLATOR_VISION_PROVIDER`Defina o fornecedor na `env` da etapa de tradução para o substituir.

- `azure_document_intelligence` utiliza `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT` os segredos juntamente com o fornecedor de texto.
- `azure_openai` (predefinido) utiliza os segredos do Azure OpenAI indicados acima. Defina `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para uma implementação personalizada do Terra, separada do modelo de conversação.
- `azure_computer_vision` está obsoleto. O Image Analysis 4.0 será descontinuado em 25 de setembro de 2028.

Consulte [Configuração](configuration.md) e [Configuração do Azure AI](azure-ai-setup.md) para obter detalhes da configuração local.

## Configuração padrão

Depois de experimentar o fluxo de trabalho do README, utilize esta configuração para traduzir os ficheiros Markdown de um repositório para vários idiomas. Executa uma revisão de Markdown antes de abrir um PR e não requer o Azure AI Vision.

### Etapa 1: Adicionar segredos do repositório

No repositório de destino, abra **Definições** > **Segredos e variáveis** > **Actions**, e, em seguida, adicione os segredos do fornecedor que o fluxo de trabalho irá utilizar.

![Selecione os segredos de Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Etapa 2: Ativar permissões do fluxo de trabalho

Abra **Definições** > **Actions** > **Geral**.

Em **Permissões do fluxo de trabalho**:

1. ative **Permitir que o GitHub Actions crie e aprove pedidos de pull request**.
2. Guarde a definição.

A tarefa abaixo solicita `contents: write` e `pull-requests: write` explicitamente. Mantenha inalteradas as permissões predefinidas do fluxo de trabalho do repositório. Se a política da organização bloquear a criação de PR, peça a um administrador informações sobre uma [GitHub App](#github-app-setup).

### Etapa 3: Adicionar o fluxo de trabalho

Crie `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

Altere `TARGET_LANGUAGES` para os idiomas de que o projeto necessita. A revisão utiliza a API Python para verificar apenas Markdown, tal como a etapa de tradução. Um erro de tradução ou revisão interrompe a tarefa antes da criação do PR. O fluxo de trabalho não integra o PR automaticamente. Para repositórios grandes, adicione um `paths:` filtro em `on.push` para que o fluxo de trabalho só seja executado quando a documentação for alterada.

### Opcional: blocos de notas e imagens

Para blocos de notas, adicione `-nb` ao comando de tradução e defina `notebook=True` na etapa de revisão. Para texto em imagens, indique o [seletor do fornecedor e os segredos necessários](#prerequisites) na etapa de tradução, adicione `env`ao comando e adicione `-img` à etapa do PR `translated_images/` do passo do PR. `add-paths`Reveja visualmente as imagens traduzidas; a revisão determinística não certifica o texto das imagens nem a precisão linguística.

## Configuração da GitHub App

Utilize uma GitHub App aprovada quando a sua organização exigir uma identidade de App ou quando o PR gerado tiver de acionar CI subsequente sem a etapa de `GITHUB_TOKEN` aprovação. Uma App não contorna a política da organização; os administradores continuam a controlar a respetiva instalação e permissões.

### Etapa 1: Criar ou instalar uma GitHub App

Utilize uma App disponibilizada pela organização, se existir, ou crie uma com acesso de leitura e/escrita a **Contents** e **Pull requests**. Instale-a no repositório de destino com as aprovações organizacionais necessárias.

Registe:

- ID da App
- Conteúdo da chave privada

Guarde-os como segredos do repositório:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Etapa 2: Gerar um token da App

Adicione esta etapa imediatamente antes da etapa existente de pedido de pull request. Para o modelo do README, utilize a mesma condição de sucesso para que as pré-visualizações e as traduções com falhas não solicitem um token da App:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Em seguida, altere apenas a `token` entrada da etapa existente de pedido de pull request para `${{ steps.generate_token.outputs.token }}`. Mantenha inalterados a condição de sucesso, o ramo, o corpo do PR e a `add-paths` . Por predefinição, o token está limitado ao repositório atual. Ao adaptar a configuração padrão em vez do modelo do README, omita a `if` indicada acima: esse fluxo de trabalho utiliza a condição de sucesso predefinida, pelo que a criação do token e do PR só ocorre após a tradução e a revisão serem concluídas com êxito.

Consulte a ação oficial [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) para obter informações sobre a instalação e as permissões do token.

## Limites dos executores

Os executores alojados pelo GitHub têm uma duração máxima para as tarefas. Repositórios grandes ou muitos idiomas de destino podem ultrapassar esse limite.

Para cargas de trabalho de tradução grandes:

- Traduza menos idiomas por execução.
- Utilize sinalizadores de conteúdo como `-md`, `-nb`ou `-img`.
- Utilize um executor autoalojado quando o tamanho do repositório ou a latência do modelo tornar os executores alojados pouco fiáveis.

## Revisão em CI

Utilize `co-op-review` quando um pedido de pull request tiver de validar as traduções geradas sem chamar fornecedores de LLM ou Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` é um comando de revisão determinística em versão beta. As verificações e o esquema de saída podem evoluir, mas foi concebido para ser seguro em CI, pois não grava ficheiros nem chama fornecedores de modelos.