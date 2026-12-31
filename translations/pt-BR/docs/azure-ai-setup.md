# Configuração do Azure AI

Use este guia para configurar o Azure OpenAI para tradução de texto e imagens ou adicionar um serviço de OCR separado.

## Migração do Azure Vision Image Analysis

!!! warning "O Azure Vision Image Analysis 4.0 será desativado em 25 de setembro de 2028"
    A Microsoft [descontinuou o Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). As solicitações falharão após a desativação. Para manter temporariamente esse provedor, defina explicitamente `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` e mantenha as credenciais do Azure AI Service.

A partir da versão 0.25.0, se o provedor não estiver definido ou estiver vazio, será selecionado **GPT-6.1 Terra no Azure OpenAI**. Isso envia a imagem inteira para o recurso do Azure OpenAI configurado, mesmo que haja chaves separadas de OCR. Verifique os requisitos de tratamento de dados e a implantação antes de atualizar. Isso afeta `translate -img`, execuções sem sinalizadores de tipo de conteúdo e fluxos de trabalho de API que traduzem imagens. As execuções somente de texto não são afetadas.

Escolha uma destas opções no arquivo `.env` do seu projeto ou na etapa de tradução `env` no GitHub Actions.

| Provedor | Defina `CO_OP_TRANSLATOR_VISION_PROVIDER` como | O que verificar |
| --- | --- | --- |
| [GPT-6.1 Terra no Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (padrão) | Configure sua implantação do Terra. Não é necessária uma chave ou um endpoint de OCR separado. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Mantenha seu modelo de texto. Verifique se o recurso associado a `AZURE_AI_SERVICE_ENDPOINT` oferece suporte ao Read e se a chave pertence a esse recurso. |


O [guia de migração de OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) da Microsoft lista o Document Intelligence como uma alternativa. Teste o novo provedor com uma imagem nova antes de mudar um fluxo de trabalho inteiro. As traduções existentes podem ser reutilizadas do cache.

## Pré-requisitos

- Uma assinatura do Azure.
- Permissão para criar ou usar recursos do Azure AI e implantações de modelos.
- Acesso aos recursos do Azure necessários para o provedor escolhido.

## Criar um projeto do Azure AI

1. Abra [Azure AI Foundry](https://ai.azure.com).
2. Crie ou selecione um projeto.
3. Crie ou selecione um hub de IA para o projeto.
4. Após a criação, abra a visão geral do projeto.

## Implantar um modelo do Azure OpenAI

1. No projeto, abra **Modelos + endpoints**.
2. Selecione **Implantar modelo**.
3. Escolha `gpt-6.1-terra` para o fluxo de trabalho de imagem padrão ou seu modelo preferido para texto.
4. Implante o modelo.
5. Anote o endpoint, o nome da implantação, o nome do modelo, a chave de API e a versão da API.

!!! note
    A versão da API do Azure OpenAI é diferente da versão do modelo exibida no Azure AI Foundry. Escolha uma versão da API compatível com sua implantação.

## Traduzir imagens com o Azure OpenAI

Quando `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, as imagens usam sua implantação de chat. Com outro modelo de texto, as imagens usam por padrão a implantação chamada `gpt-6.1-terra` no mesmo recurso do Azure. Defina `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para substituir qualquer um desses nomes. Para conjuntos numerados de credenciais, use o sufixo correspondente, como `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Essa configuração nunca altera a tradução de texto. O Co-op Translator não provisiona implantações nem troca de provedor automaticamente.

Use uma implantação compatível com entrada de imagens, respostas em objetos JSON e baixo esforço de raciocínio no endpoint Azure OpenAI v1 Chat Completions. O exemplo a seguir usa GPT-6.1 Terra. Substitua o nome da implantação pelo nome escolhido no Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Execute `translate -l ko -img --root-dir ./sample-images --concurrency 1` em uma pasta pequena com imagens novas. As traduções existentes são armazenadas em cache por origem; portanto, apenas trocar de provedor não as atualiza.

- Este modo envia o primeiro quadro inteiro para a implantação do Azure OpenAI configurada. Você pode ignorar a configuração de OCR separada e omitir `AZURE_AI_SERVICE_*`. Mantenha a versão da API para a configuração padrão do Azure OpenAI e a verificação de integridade.
- Após as verificações de inicialização, incluindo uma pequena sondagem de imagem, uma solicitação por imagem e idioma de destino retorna o texto de origem, a tradução e os retângulos. O fallback para um conjunto numerado de credenciais pode adicionar solicitações. Cada implantação deve oferecer suporte aos mesmos recursos.
- O renderizador mantém no lugar o texto que não foi alterado. Retângulos ausentes, inválidos ou mesclados, bem como respostas incompletas, fazem a imagem falhar antes de ser salva. Uma lista explicitamente vazia mantém o original.
- Inspecione os resultados antes de publicar. Rótulos pequenos, texto girado, frases quebradas em várias linhas e ícones próximos podem ficar fora do lugar, mesmo quando as palavras estão corretas.

## Configurar OCR de imagem separado

A tradução de imagens extrai o texto e os polígonos em pixels, traduz o texto e, em seguida, renderiza as linhas traduzidas de volta na imagem de origem. Ela não recria a imagem inteira.

Para usar OCR separado opcionalmente, use **Document Intelligence Read** com a versão da API `2024-11-30`. Use um recurso do Document Intelligence ou um recurso do Foundry/Azure AI Services compatível com essa API. Selecione-o com `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. As credenciais de OCR usam as mesmas variáveis `AZURE_AI_SERVICE_*` abaixo, incluindo conjuntos numerados de fallback.

Imagens PNG, JPEG e WebP de origem são normalizadas para PNG para OCR, sem alterar a grade de pixels do renderizador. Como no renderizador existente, somente o primeiro quadro de uma imagem animada é traduzido.

A seleção do Document Intelligence verifica diretamente a conectividade com o Read.

No seu projeto do Azure AI, localize a chave e o endpoint do Azure AI Services.

![Localizar informações do Azure AI Service](../../../docs/assets/find-azure-ai-info.png)

Anote:

- Endpoint do Azure AI Service
- Chave de API do Azure AI Service

## Variáveis de ambiente

Adicione as credenciais ao arquivo `.env` ou aos segredos de CI.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

O modelo de texto continua configurável: Terra é um exemplo, não um requisito fixo. Para usar Luna, defina as variáveis de modelo e implantação para uma implantação Luna disponível. A implantação selecionada deve oferecer suporte a resultados de tradução estruturados e preservar uma saída por linha de OCR.

Você também pode manter `azure_openai` selecionado e configurar as mesmas credenciais de `AZURE_AI_SERVICE_*` como fallback. Se o Azure OpenAI retornar uma resposta de imagem inválida ou truncada, o Co-op Translator tentará novamente somente essa imagem e idioma com o Document Intelligence Read e traduzirá as linhas extraídas em pequenos lotes. Sem credenciais de OCR, o erro da resposta original será informado.

Primeiro, execute uma pequena tradução somente de imagens:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

As imagens com falha são informadas como falhas, com um código de saída diferente de zero para falha parcial na CLI. Elas não são substituídas por cópias do original que aparentem ter sido traduzidas e serão tentadas novamente na próxima execução. Imagens processadas com sucesso, mas sem texto reconhecido, ainda podem manter o original. Os metadados de imagem criados antes do registro explícito do status de sucesso são processados novamente uma vez, pois metadados antigos podem descrever um fallback que manteve a imagem original após uma falha.

O Co-op Translator também oferece suporte a conjuntos opcionais de credenciais de fallback. Duplique um conjunto completo de provedor usando sufixos como `_1` ou `_2`; todas as variáveis de um conjunto de fallback devem ter o mesmo sufixo.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Próximas etapas

- Volte para [Configuração](configuration.md) para configurar variáveis de ambiente locais ou de CI.
- Use a [Referência da CLI](cli.md) para ver os comandos de tradução.
- Use o [GitHub Actions](github-actions.md) para automatizar solicitações pull de tradução.