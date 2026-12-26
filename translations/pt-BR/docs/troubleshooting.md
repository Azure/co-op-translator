# Solução de problemas

Use esta página quando uma execução de tradução for concluída inesperadamente, falhar durante a configuração ou produzir uma saída que precise ser revisada.

## Comece aqui

1. Execute primeiro um comando direcionado, como `translate -l "ko" -md`.
2. Adicione `-d` para gerar logs de depuração no console.
3. Adicione `-s` para salvar os logs de depuração em `<root-dir>/logs/`.
4. Execute `co-op-review` após a tradução para verificar a atualização, a estrutura e os links locais.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Erros de configuração

### Nenhum provedor de modelo de linguagem

Erro:

```text
No language model configuration found.
```

Solução:

- Configure o Azure OpenAI, o OpenAI ou o Anthropic.
- Verifique se as variáveis estão no ambiente em que o comando é executado.
- Para uso local, coloque-as em `.env` na raiz do projeto.

Consulte [Configuração](configuration.md).

### Aviso sobre a descontinuação da análise de imagens

O aviso significa que a tradução de imagens está usando o Azure Vision Image Analysis 4.0. A Microsoft encerrará o suporte em 25 de setembro de 2028. As chamadas existentes poderão continuar até essa data. [Escolha uma alternativa](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) no seu ambiente local e nos fluxos de trabalho de CI.

### Credenciais do provedor de imagens ausentes

- Para o Document Intelligence Read, defina `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` e `AZURE_AI_SERVICE_ENDPOINT`.
- Para o provedor padrão GPT-6.1 Terra, verifique as credenciais do Azure OpenAI e a implantação. Se a implantação estiver ausente, verifique `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` no recurso configurado.
- Para traduzir apenas texto, use `-md`, `-nb` ou ambos.

### Chave ou endpoint inválido

Os sintomas podem incluir `401`, erros de permissão com dados ocultados ou erros de acesso ao endpoint.

Solução:

- Confirme se a chave pertence ao mesmo recurso do Azure que o endpoint.
- Confirme se o recurso oferece suporte ao provedor de imagens selecionado ao usar `-img`.
- Confirme se o nome da implantação do Azure OpenAI e a versão da API correspondem à sua implantação.
- Execute com logs de depuração: `translate -l "ko" -md -d -s`.

## Nenhum arquivo foi traduzido

Causas comuns:

- Os sinalizadores selecionados não correspondem aos seus arquivos.
- Os arquivos traduzidos já existem.
- Os arquivos de origem estão em diretórios excluídos.
- O comando está sendo executado a partir da raiz de projeto errada.

Verificações:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Use `--root-dir` quando o comando for executado fora da raiz do projeto.

## Comportamento inesperado dos links

A reescrita de links depende dos tipos de conteúdo selecionados:

- `-nb` incluído: os links de notebooks podem apontar para notebooks traduzidos.
- `-nb` excluído: os links de notebooks podem continuar apontando para os notebooks de origem.
- `-img` incluído: os links de imagens podem apontar para imagens traduzidas.
- `-img` excluído: os links de imagens podem continuar apontando para as imagens de origem.

Execute uma tradução completa do conteúdo quando todos os links internos devam priorizar as saídas traduzidas:

```bash
translate -l "ko" -md -nb -img
```

Revise os links após a tradução:

```bash
co-op-review -l "ko"
```

## Problemas de renderização do Markdown

Se o Markdown traduzido for renderizado incorretamente:

- Verifique se o frontmatter começa e termina com `---`.
- Verifique se a quantidade de delimitadores de bloco de código é igual nos arquivos de origem e traduzidos.
- Execute `co-op-review` para identificar problemas comuns de estrutura.
- Traduza novamente o arquivo específico se a saída estiver corrompida.

```bash
co-op-review -l "ko" --format github
```

## A GitHub Action foi executada, mas nenhuma solicitação de pull foi criada

Se `peter-evans/create-pull-request` informar que o branch não está à frente do branch base, o fluxo de trabalho não encontrou arquivos para confirmar.

Causas prováveis:

- A execução da tradução não produziu alterações.
- `.gitignore` exclui `translations/`, `translated_images/`ou notebooks traduzidos.
- `add-paths` não corresponde aos diretórios de saída gerados.
- A etapa de tradução foi encerrada antecipadamente.

Soluções:

1. Confirme se os arquivos gerados existem em `translations/` ou `translated_images/`.
2. Confirme se `.gitignore` não ignora as saídas geradas.
3. Use valores correspondentes para `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Adicione temporariamente sinalizadores de depuração ao comando de tradução:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Confirme se as permissões do fluxo de trabalho incluem:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Qualidade da tradução

Traduções automáticas podem precisar de revisão humana. Use `evaluate` somente quando quiser pontuação experimental de qualidade e fluxos de trabalho de reparo para baixa confiança.

!!! warning "Experimental"
    `evaluate` pode usar verificações baseadas em regras e em LLM, e seu modelo de pontuação e comportamento de metadados podem mudar. Não o inclua em etapas obrigatórias de CI, a menos que seu fluxo de trabalho esteja preparado para mudanças.

Para verificações determinísticas de CI, use `co-op-review` no lugar.