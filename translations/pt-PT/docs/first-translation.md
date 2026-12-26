# Traduzir, editar e rever um pequeno projeto

Comece com dois ficheiros Markdown curtos e um idioma de destino. Verá onde são escritas as traduções, o que acontece quando a origem muda e como verificar o resultado.

## Resultados registados

O exemplo foi executado em 19 de setembro de 2026 com o Co-op Translator 0.21.0 e o Azure OpenAI (`gpt-5-mini`). Os comandos da CLI sem modificações foram invocados através do `CliRunner` usando a wheel compilada e as dependências Python existentes.

| Etapa | Resultado |
| --- | --- |
| Pré-visualização | Código de saída 0; não foi solicitada nenhuma tradução pelo modelo |
| Tradução inicial | Código de saída 0; 27,36 segundos |
| Revisão inicial | Código de saída 0 |
| Editar README e rever | Código de saída 1; foi detetada uma tradução desatualizada |
| Atualizar tradução | Código de saída 0; 22,17 segundos |
| Revisão após a atualização | Código de saída 0; sem erros ou avisos |
| Guia inalterado | Bytes idênticos antes e depois da atualização do README |
| Executar novamente | Código de saída 0; hashes idênticos para todos os ficheiros de tradução |

Estas são medições de execuções individuais, não garantias de desempenho. O tempo de configuração não está incluído; a faturação do fornecedor não foi medida. Uma execução sem alterações pode ainda efetuar uma verificação do estado do fornecedor.

Inspecione a [tradução inicial](../../../docs/assets/demo/before.txt), [tradução atualizada](../../../docs/assets/demo/after.txt), [diferença completa entre traduções](../../../docs/assets/demo/update.diff), [revisão da tradução desatualizada](../../../docs/assets/demo/review-stale.txt), [revisão final](../../../docs/assets/demo/review-after.txt), e os [detalhes da execução](../../../docs/assets/demo/results.json). A tradução do ficheiro completo pode alterar outras expressões, como mostra a diferença capturada. Ambos os artefactos de texto mantêm a declaração de exoneração de responsabilidade gerada.

A revisão humana continua a ser importante: a atualização capturada usa `[사용 가이드](guide.md)을`; a partícula coreana deveria ser `[사용 가이드](guide.md)를`. Os artefactos de texto mantêm este resultado intacto, em vez de apresentarem uma tradução editada como resultado do modelo. A revisão estrutural é aprovada, apesar deste problema de formulação.

## 1. Prepare uma pasta pequena

Use Python 3.11–3.14 e a [configuração do ambiente virtual](configuration.md#local-runtime-setup). A versão fixada abaixo reproduz o exemplo registado com a versão 0.21.0; não é a versão recomendada para um projeto novo. Para uma nova configuração, siga o guia de configuração. [Os fluxos de trabalho com agentes](agents.md) requerem a versão 0.22.0 ou posterior.

Para reproduzir este exemplo, instale a versão registada:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Transfira [README.txt](../../../docs/assets/demo/README.txt) e [guide.txt](../../../docs/assets/demo/guide.txt) para esta pasta, guardando-os com os nomes `README.md` e `guide.md`. São pequenos documentos fictícios de projeto; não é necessário instalar nenhuma aplicação.

O README inclui um bloco de código e uma ligação para `guide.md`. A frase final é:

```text
Notes are saved locally.
```

Mantenha apenas estes dois documentos de origem nesta pasta. Todos os comandos seguintes são executados dentro de `translation-demo` e funcionam em Bash e PowerShell.

## 2. Pré-visualize sem credenciais

```bash
translate -l "ko" -md --dry-run
```

A pré-visualização estima o trabalho de tradução sem chamar um modelo nem escrever traduções. As estimativas de tokens não são uma previsão de custos. A primeira execução deverá identificar ambos os ficheiros Markdown como trabalho novo.

## 3. Escolha um fornecedor e traduza

Configure um fornecedor usando o [guia de configuração](configuration.md): Azure OpenAI, OpenAI ou Anthropic. A tradução de texto com OpenAI e Anthropic não requer uma conta Azure. Não são necessários serviços de imagem para este exemplo.

Se utilizar um ficheiro local `.env` , adicione `.env` à pasta `.gitignore`. As chamadas de tradução usam a sua conta do fornecedor e podem ter custos associados.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Abra `translations/ko/README.md` e `translations/ko/guide.md`. Verifique a formulação coreana, o bloco de código e a ligação do README traduzido para o guia traduzido. A formulação do resultado varia consoante o modelo.

`co-op-review` verifica a atualidade, a estrutura e as ligações locais. Um resultado aprovado não certifica a precisão linguística. Resolva quaisquer erros comunicados antes de continuar.

Registe a versão de base aprovada com o Git (configure primeiro a sua identidade Git, se necessário):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Altere a origem

Em `README.md`, substitua `Notes are saved locally.` por:

```text
Notes are saved locally as Markdown files.
```

Deixe `guide.md` inalterado. Em seguida, execute:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

A revisão deverá indicar que a tradução do README está desatualizada e terminar sem sucesso. Este é o estado intermédio esperado. A pré-visualização deverá identificar trabalho para o README alterado.

## 5. Atualize e inspecione a diferença

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Inspecione a diferença real: por predefinição, a CLI volta a traduzir o ficheiro alterado, pelo que o modelo também pode rever outras expressões nesse ficheiro. O guia inalterado não deverá apresentar diferenças. A revisão já não deverá indicar que o README está desatualizado; investigue quaisquer outras ocorrências em vez de as ignorar.

A preservação ao nível dos blocos das edições Markdown feitas por pessoas requer um fornecedor opcional de estado de tradução na [API Python](api.md). Este não é ativado por estes comandos da CLI.

## 6. Execute novamente sem alterações

Submeta a origem e a tradução atualizadas:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Com traduções atuais e uma configuração inalterada, o tradutor ignora os ficheiros. O comando Git final não deverá apresentar diferenças e deverá terminar com sucesso.

## Próximos passos

- [Traduza apenas um README e abra um pedido de integração](github-actions.md#your-first-readme-translation-pr).
- [Escolha entre CLI, API Python ou MCP](workflows.md).
- [Comunique um problema de tradução sem programar](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).