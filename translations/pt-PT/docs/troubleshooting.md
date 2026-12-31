# Resolução de problemas

Utilize esta página quando uma execução de tradução é concluída inesperadamente, falha durante a configuração ou produz resultados que precisam de ser revistos.

## Começar por aqui

1. Comece por executar um comando específico, como `translate -l "ko" -md`.
2. Adicione `-d` para obter registos de depuração na consola.
3. Adicione `-s` para guardar os registos de depuração em `<root-dir>/logs/`.
4. Execute `co-op-review` após a tradução para verificar a atualização, a estrutura e as ligações locais.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Erros de configuração

### Nenhum fornecedor de modelos de linguagem

Erro:

```text
No language model configuration found.
```

Correção:

- Configure o Azure OpenAI, o OpenAI ou o Anthropic.
- Verifique se as variáveis estão no ambiente em que o comando é executado.
- Para utilização local, coloque-as em `.env` na raiz do projeto.

Consulte [Configuração](configuration.md).

### Aviso de descontinuação da análise de imagens

O aviso significa que a tradução de imagens está a utilizar o Azure Vision Image Analysis 4.0. A Microsoft irá descontinuá-lo a 25 de setembro de 2028. As chamadas existentes podem continuar até à descontinuação. [Escolha uma alternativa](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) no seu ambiente local e nos fluxos de trabalho de CI.

### Credenciais do fornecedor de imagens em falta

- Para o Document Intelligence Read, defina `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT`.
- Para o fornecedor predefinido GPT-6.1 Terra, verifique as credenciais e a implementação do Azure OpenAI. Se a implementação estiver em falta, verifique `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` no recurso configurado.
- Para traduzir apenas texto, utilize `-md`, `-nb` ou ambos.

### Chave ou ponto final inválido

Os sintomas podem incluir `401`, erros de permissões redigidos ou erros de acesso ao ponto final.

Correção:

- Confirme que a chave pertence ao mesmo recurso do Azure que o ponto final.
- Confirme que o recurso suporta o fornecedor de imagens selecionado, se estiver a utilizar `-img`.
- Confirme que o nome da implementação do Azure OpenAI e a versão da API correspondem à sua implementação.
- Execute com registos de depuração: `translate -l "ko" -md -d -s`.

## Não foram traduzidos ficheiros

Causas comuns:

- As opções selecionadas não correspondem aos seus ficheiros.
- Já existem ficheiros traduzidos.
- Os ficheiros de origem estão em diretórios excluídos.
- O comando está a ser executado a partir da raiz de projeto errada.

Verificações:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Utilize `--root-dir` quando o comando é executado fora da raiz do projeto.

## Comportamento inesperado das ligações

A reescrita das ligações depende dos tipos de conteúdo selecionados:

- `-nb` incluído: as ligações nos notebooks podem apontar para notebooks traduzidos.
- `-nb` excluído: as ligações nos notebooks podem continuar a apontar para notebooks de origem.
- `-img` incluído: as ligações nas imagens podem apontar para imagens traduzidas.
- `-img` excluído: as ligações nas imagens podem continuar a apontar para imagens de origem.

Execute uma tradução de todo o conteúdo se quiser que todas as ligações internas prefiram os resultados traduzidos:

```bash
translate -l "ko" -md -nb -img
```

Faça uma revisão das ligações após a tradução:

```bash
co-op-review -l "ko"
```

## Problemas de apresentação de Markdown

Se o Markdown traduzido for apresentado incorretamente:

- Verifique se o front matter começa e termina com `---`.
- Verifique se o número de delimitadores de blocos de código corresponde entre os ficheiros de origem e os traduzidos.
- Execute `co-op-review` para detetar problemas comuns de estrutura.
- Volte a traduzir o ficheiro específico se o resultado estiver danificado.

```bash
co-op-review -l "ko" --format github
```

## A ação do GitHub foi executada, mas não foi criado nenhum pedido de pull

Se `peter-evans/create-pull-request` indicar que o ramo não está à frente do ramo base, o fluxo de trabalho não encontrou ficheiros para consolidar.

Causas prováveis:

- A execução da tradução não produziu alterações.
- `.gitignore` exclui `translations/`, `translated_images/`, ou notebooks traduzidos.
- `add-paths` não corresponde aos diretórios de saída gerados.
- A etapa de tradução terminou prematuramente.

Soluções:

1. Confirme que os ficheiros gerados existem em `translations/` ou `translated_images/`.
2. Confirme que `.gitignore` não ignora os resultados gerados.
3. Utilize opções `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Adicione temporariamente opções de depuração ao comando de tradução:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Confirme que as permissões do fluxo de trabalho incluem:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Qualidade da tradução

As traduções automáticas podem precisar de revisão humana. Utilize `evaluate` apenas se quiser pontuação experimental da qualidade e fluxos de trabalho de correção para resultados com baixa confiança.

!!! aviso "Experimental"
    `evaluate` pode utilizar verificações baseadas em regras e em LLM, e o respetivo modelo de pontuação e comportamento dos metadados podem mudar. Não o inclua em verificações CI obrigatórias, a menos que o seu fluxo de trabalho esteja preparado para alterações.

Para verificações CI determinísticas, utilize `co-op-review` em vez disso.