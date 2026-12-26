# Configuração do Azure AI

Utilize este guia para configurar o Azure OpenAI para a tradução de texto e imagens ou para adicionar um serviço OCR separado.

## Migrar do Azure Vision Image Analysis

!!! warning "O Azure Vision Image Analysis 4.0 será descontinuado em 25 de setembro de 2028"
    A Microsoft [descontinuou o Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Os pedidos falharão após a descontinuação. Para manter temporariamente este fornecedor, defina explicitamente `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` e mantenha as credenciais do Azure AI Service.

A partir da versão 0.25.0, se não estiver definido ou estiver vazio, o fornecedor seleciona **GPT-6.1 Terra no Azure OpenAI**. Isto envia a imagem completa para o recurso Azure OpenAI configurado, mesmo que existam chaves OCR separadas. Antes de atualizar, verifique os seus requisitos de tratamento de dados e a implementação. Isto afeta `translate -img`, as execuções sem sinalizadores de tipo de conteúdo e os fluxos de trabalho da API que traduzem imagens. As execuções apenas de texto não são afetadas.

Escolha uma destas opções no ficheiro `.env` do seu projeto ou na etapa de tradução `env` no GitHub Actions.

| Fornecedor | Defina `CO_OP_TRANSLATOR_VISION_PROVIDER` como | O que verificar |
| --- | --- | --- |
| [GPT-6.1 Terra no Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (predefinição) | Configure a implementação do Terra. Não é necessária uma chave ou um ponto final OCR separado. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Mantenha o seu modelo de texto. Verifique se o recurso associado a `AZURE_AI_SERVICE_ENDPOINT` suporta Read e se a chave pertence a esse recurso. |


O guia de migração OCR da [Microsoft](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) indica o Document Intelligence como alternativa. Teste o novo fornecedor com uma imagem nova antes de mudar um fluxo de trabalho completo. É possível reutilizar as traduções existentes a partir da cache.

## Pré-requisitos

- Uma subscrição do Azure.
- Permissão para criar ou utilizar recursos do Azure AI e implementações de modelos.
- Acesso aos recursos do Azure necessários para o fornecedor escolhido.

## Criar um projeto do Azure AI

1. Abra o [Azure AI Foundry](https://ai.azure.com).
2. Crie ou selecione um projeto.
3. Crie ou selecione um hub de IA para o projeto.
4. Após a criação, abra a vista geral do projeto.

## Implementar um modelo do Azure OpenAI

1. No projeto, abra **Models + endpoints**.
2. Selecione **Deploy model**.
3. Escolha `gpt-6.1-terra` para o fluxo de trabalho de imagens predefinido ou o modelo de texto da sua preferência.
4. Implemente o modelo.
5. Registe o ponto final, o nome da implementação, o nome do modelo, a chave da API e a versão da API.

!!! note
    A versão da API do Azure OpenAI é independente da versão do modelo apresentada no Azure AI Foundry. Escolha uma versão da API suportada pela sua implementação.

## Traduzir imagens com o Azure OpenAI

Quando `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`está selecionado, as imagens utilizam a sua implementação de chat. Com outro modelo de texto, as imagens utilizam por predefinição a implementação denominada `gpt-6.1-terra` no mesmo recurso do Azure. Defina `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` para substituir qualquer um dos nomes. Para conjuntos numerados de credenciais, utilize o sufixo correspondente, como `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Esta definição nunca altera a tradução de texto. O Co-op Translator não aprovisiona implementações nem muda automaticamente de fornecedor.

Utilize uma implementação que suporte entrada de imagens, respostas de objetos JSON e baixo esforço de raciocínio no ponto final Azure OpenAI v1 Chat Completions. O exemplo seguinte utiliza o GPT-6.1 Terra. Substitua o nome da implementação pelo nome que escolheu no Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Execute `translate -l ko -img --root-dir ./sample-images --concurrency 1` numa pasta pequena com imagens novas. As traduções existentes são colocadas em cache por origem, pelo que mudar apenas de fornecedor não as atualiza.

- Este modo envia o primeiro fotograma completo para a implementação do Azure OpenAI configurada. Pode ignorar a configuração OCR separada e omitir `AZURE_AI_SERVICE_*`. Mantenha a versão da API para a configuração e a verificação de estado padrão do Azure OpenAI.
- Após as verificações de arranque, incluindo um teste com uma imagem pequena, um pedido por imagem e idioma de destino devolve o texto de origem, a tradução e os retângulos. A alternativa para um conjunto numerado de credenciais pode acrescentar pedidos. Cada implementação tem de suportar as mesmas capacidades.
- O processador mantém no lugar o texto que não foi alterado. Retângulos em falta, inválidos ou reduzidos, bem como respostas incompletas, fazem com que a imagem falhe antes de ser guardada. Uma lista explicitamente vazia mantém o original.
- Inspecione os resultados antes de os publicar. Etiquetas pequenas, texto rodado, frases quebradas em várias linhas e ícones próximos podem ficar mal posicionados, mesmo quando as palavras estão corretas.

## Configurar OCR de imagens separado

A tradução de imagens extrai o texto e os polígonos em píxeis, traduz o texto e, em seguida, volta a desenhar as linhas traduzidas na imagem de origem. Não regenera a imagem inteira.

Para utilizar OCR separado opcional, use **Document Intelligence Read** com a versão da API `2024-11-30`. Utilize um recurso Document Intelligence ou um recurso Foundry/Azure AI Services que suporte esta API. Selecione-o com `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. As credenciais OCR utilizam as mesmas `AZURE_AI_SERVICE_*` variáveis abaixo, incluindo conjuntos de recurso numerados.

As imagens de origem PNG, JPEG e WebP são normalizadas para PNG para OCR, sem alterar a grelha de píxeis do processador. Tal como no processador existente, apenas é traduzido o primeiro fotograma de uma imagem animada.

A seleção de Document Intelligence verifica diretamente a ligação a Read.

No seu projeto Azure AI, localize a chave e o ponto final do Azure AI Services.

![Localizar informações do serviço Azure AI](../../../docs/assets/find-azure-ai-info.png)

Registe:

- Ponto final do Azure AI Service
- Chave da API do Azure AI Service

## Variáveis de ambiente

Adicione as credenciais ao seu ficheiro `.env` ou aos segredos de CI.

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

O modelo de texto continua a ser configurável: Terra é apenas um exemplo, não um requisito codificado. Para utilizar Luna, defina as variáveis do modelo e da implementação para uma implementação Luna disponível. A implementação selecionada tem de suportar resultados de tradução estruturados e preservar uma saída por linha OCR.

Também pode manter `azure_openai` selecionado e configurar as mesmas credenciais `AZURE_AI_SERVICE_*` como alternativa. Se o Azure OpenAI devolver uma resposta de imagem inválida ou truncada, o Co-op Translator tenta novamente apenas essa imagem e idioma com o Document Intelligence Read e traduz as linhas extraídas em pequenos lotes. Sem credenciais OCR, é apresentado o erro da resposta original.

Comece por executar uma pequena tradução apenas de imagens:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

As imagens com falhas são comunicadas como falhas, com um código de saída CLI diferente de zero para falhas parciais. Não são substituídas por cópias do original que pareçam ter sido processadas com êxito e são novamente tentadas na execução seguinte. As imagens processadas com êxito sem texto reconhecido podem ainda manter o original. Os metadados de imagem criados antes de o estado de sucesso explícito ser registado são novamente processados uma vez, uma vez que os metadados antigos podem descrever uma alternativa que falhou e manteve a imagem original.

O Co-op Translator também suporta conjuntos opcionais de credenciais de recurso. Duplique um conjunto completo de fornecedor com sufixos como `_1` ou `_2`; todas as variáveis de um conjunto de recurso têm de partilhar o mesmo sufixo.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Próximos passos

- Regresse a [Configuração](configuration.md) para configurar variáveis de ambiente locais ou de CI.
- Consulte a [Referência da CLI](cli.md) para ver os comandos de tradução.
- Utilize [GitHub Actions](github-actions.md) para automatizar pedidos pull de tradução.