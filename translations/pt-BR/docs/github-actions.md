# GitHub Actions

Use o GitHub Actions quando quiser que um repositório traduza automaticamente a documentação alterada e abra uma pull request com os resultados gerados.

Comece com a configuração `GITHUB_TOKEN` padrão, inclusive para repositórios de organizações onde as políticas permitirem. Consulte [Configuração do GitHub App](#github-app-setup) quando sua organização exigir uma identidade de App ou você precisar de execuções automáticas de workflows subsequentes.

**Edições humanas:** esses workflows traduzem novamente por completo os arquivos de origem alterados e podem sobrescrever o texto editado nas traduções. Revise cada PR antes de mesclar. A preservação, no nível de bloco do Markdown, das edições aceitas exige uma integração personalizada com o [provedor de estado de tradução da API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Sua primeira PR de tradução do README

Comece com um arquivo `README.md` na raiz e um idioma de destino. Este workflow traduz apenas Markdown, então o Azure AI Vision não é necessário.

1. Copie [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([veja o modelo no GitHub](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) para `.github/workflows/translate-readme.yml` o repositório que você quer traduzir e faça commit dele no branch padrão desse repositório. O modelo usa a Action raiz em `Azure/co-op-translator@main`, que instala a CLI a partir da mesma referência de origem. Fixe um commit revisado para obter execuções reproduzíveis.
2. Abra **Actions > Translate README > Run workflow**, escolha um idioma e deixe **Apenas prévia** marcado. Revise a estimativa de tokens na etapa de prévia. A prévia não chama provedores de modelos, não grava traduções nem cria uma PR.
3. Adicione os segredos de um [provedor de texto](#prerequisites)e ative **Permitir que o GitHub Actions crie e aprove pull requests** em **Configurações > Actions > Geral**. O modelo solicita `contents: write` e `pull-requests: write` para o job; não é necessário alterar as permissões padrão de todos os workflows. Se a política da organização bloquear essas permissões ou essa configuração, peça a um administrador informações sobre um [GitHub App](#github-app-setup).
4. Execute o workflow novamente com **Apenas prévia** desmarcado. Ele gera uma prévia, traduz, executa `co-op-review --readme-only`e cria ou atualiza uma PR de tradução somente depois que a tradução e a revisão forem concluídas com sucesso. O resumo do workflow contém um link para a PR.
5. Revise o texto e as alterações nos arquivos da PR e, quando estiver tudo pronto, faça o merge. O workflow não faz o merge automaticamente.

A PR contém apenas `translations/<language>/README.md` e seu arquivo de metadados de idioma. O README de origem permanece inalterado, e os links para outros documentos continuam apontando para os documentos de origem. O corpo da PR lista os arquivos alterados e os resultados da revisão estrutural. Se a tradução ou a revisão falhar, consulte o resumo do workflow e os logs da etapa com falha; nenhuma PR será criada. Se não houver alterações, não será necessário criar uma nova PR.

**Observação sobre organizações e CI:** Um GitHub App é opcional, não é um requisito por ser um repositório de uma organização. Com `GITHUB_TOKEN`, os workflows de pull request para abrir, atualizar ou reabrir uma PR exigem que um usuário com acesso de gravação selecione **Aprovar a execução dos workflows**. Os workflows de push não são acionados por esse token. Para CI subsequente sem intervenção, consulte [Configuração do GitHub App](#github-app-setup) e as [regras de acionamento de workflows do GitHub](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Pré-requisitos

Antes de criar o workflow, configure os segredos dos serviços de IA necessários para a execução da tradução.

A tradução de texto requer um provedor de modelo de linguagem:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`, além de opcionais `OPENAI_ORG_ID` e `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`, além de opcionais `ANTHROPIC_BASE_URL`

Por padrão, a tradução de imagens usa o GPT-6.1 Terra. [Confira as etapas de migração](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) antes de atualizar workflows que não incluem `CO_OP_TRANSLATOR_VISION_PROVIDER`. Defina o provedor na etapa de tradução `env` para substituí-lo.

- `azure_document_intelligence` usa `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT` segredos junto com seu provedor de texto.
- `azure_openai` (padrão) usa os segredos do Azure OpenAI acima. Defina `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para uma implantação personalizada do Terra, separada do modelo de chat.
- `azure_computer_vision` está obsoleto. O Image Analysis 4.0 será descontinuado em 25 de setembro de 2028.

Consulte [Configuração](configuration.md) e [Configuração do Azure AI](azure-ai-setup.md) para detalhes da configuração local.

## Configuração padrão

Depois de testar o workflow do README, use esta configuração para traduzir os arquivos Markdown de um repositório para vários idiomas. Ela executa uma revisão de Markdown antes de abrir uma PR e não requer o Azure AI Vision.

### Etapa 1: adicionar segredos ao repositório

No repositório de destino, abra **Configurações** > **Segredos e variáveis** > **Actions**, e adicione os segredos do provedor que seu workflow usará.

![Selecione os segredos do Actions](../../../docs/assets/github-actions/select-setting-action.png)

### Etapa 2: ativar permissões do workflow

Abra **Configurações** > **Actions** > **Geral**.

Em **Permissões do workflow**:

1. Ative **Permitir que o GitHub Actions crie e aprove pull requests**.
2. Salve a configuração.

O job abaixo solicita explicitamente `contents: write` e `pull-requests: write` . Mantenha inalteradas as permissões padrão de workflow do repositório. Se a política da organização bloquear a criação de PRs, peça a um administrador informações sobre um [GitHub App](#github-app-setup).

### Etapa 3: adicionar o workflow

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

Altere `TARGET_LANGUAGES` para os idiomas necessários ao seu projeto. A revisão usa a API Python para verificar apenas Markdown, assim como a etapa de tradução. Um erro de tradução ou revisão interrompe o job antes da criação da PR. O workflow não faz o merge da PR automaticamente. Para repositórios grandes, adicione um filtro `paths:` em `on.push` para que o workflow seja executado apenas quando a documentação for alterada.

### Opcional: notebooks e imagens

Para notebooks, adicione `-nb` ao comando de tradução e defina `notebook=True` na etapa de revisão. Para texto em imagens, passe o [seletor de provedor e os segredos necessários](#prerequisites) na etapa de tradução `env`, adicione `-img` ao comando e adicione `translated_images/` à etapa da PR `add-paths`. Revise visualmente as imagens traduzidas; a revisão determinística não certifica o texto das imagens nem a precisão linguística.

## Configuração do GitHub App

Use um GitHub App aprovado quando sua organização exigir uma identidade de App ou quando a PR gerada precisar acionar CI subsequente sem a etapa de `GITHUB_TOKEN` . Um App não contorna as políticas da organização; os administradores continuam controlando sua instalação e suas permissões.

### Etapa 1: criar ou instalar um GitHub App

Use um App fornecido pela organização, se houver, ou crie um com acesso de leitura e/gravação a **Contents** e **Pull requests**. Instale-o no repositório de destino com as aprovações da organização necessárias.

Registre:

- ID do App
- Conteúdo da chave privada

Armazene-os como segredos do repositório:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### Etapa 2: gerar um token do App

Adicione esta etapa imediatamente antes da etapa existente de pull request. Para o modelo do README, use a mesma condição de sucesso para que as prévias e as traduções com falha não solicitem um token do App:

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

Em seguida, altere apenas a entrada da etapa existente de pull request `token` para `${{ steps.generate_token.outputs.token }}`. Mantenha inalterados a condição de sucesso, o branch, o corpo da PR e `add-paths` . Por padrão, o token tem escopo restrito ao repositório atual. Ao adaptar a configuração padrão em vez do modelo do README, omita o trecho `if` acima: esse workflow usa a condição de sucesso padrão, então a criação do token e da PR só é executada depois que a tradução e a revisão forem concluídas com sucesso.

Consulte a Action oficial [create-github-app-token](https://github.com/actions/create-github-app-token/tree/v2) para obter informações sobre instalação e permissões do token.

## Limites dos executores

Os executores hospedados pelo GitHub têm uma duração máxima de job. Repositórios grandes ou muitos idiomas de destino podem exceder esse limite.

Para cargas de trabalho de tradução grandes:

- Traduza menos idiomas por execução.
- Use sinalizadores de conteúdo como `-md`, `-nb`ou `-img`.
- Use um executor auto-hospedado quando o tamanho do repositório ou a latência do modelo tornar os executores hospedados pouco confiáveis.

## Revisão em CI

Use `co-op-review` quando uma pull request precisar validar as traduções geradas sem chamar provedores de LLM ou Vision.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` é um comando de revisão determinística em versão beta. Suas verificações e seu esquema de saída podem mudar, mas ele foi projetado para ser seguro em CI porque não grava arquivos nem chama provedores de modelos.