# Traduza, edite e revise um projeto pequeno

Comece com dois arquivos Markdown curtos e um idioma de destino. Você verá onde as traduções são gravadas, o que acontece quando a fonte muda e como verificar o resultado.

## Resultados registrados

O exemplo foi executado em 19 de setembro de 2026 com o Co-op Translator 0.21.0 e o Azure OpenAI (`gpt-5-mini`). Os comandos da CLI, sem modificações, foram chamados por meio do Click `CliRunner` usando o wheel compilado e as dependências Python existentes.

| Etapa | Resultado |
| --- | --- |
| Prévia | Código de saída 0; nenhuma tradução por modelo solicitada |
| Tradução inicial | Código de saída 0; 27,36 segundos |
| Revisão inicial | Código de saída 0 |
| Editar o README e revisar | Código de saída 1; tradução desatualizada detectada |
| Atualizar a tradução | Código de saída 0; 22,17 segundos |
| Revisão após a atualização | Código de saída 0; sem erros ou avisos |
| Guia inalterado | Bytes idênticos antes e depois da atualização do README |
| Executar novamente | Código de saída 0; hashes idênticos para todos os arquivos de tradução |

Estas são medições de execuções individuais, não garantias de desempenho. O tempo de configuração não está incluído; a cobrança do provedor não foi medida. Uma execução sem alterações ainda pode verificar a integridade do provedor.

Confira a [tradução inicial](../../../docs/assets/demo/before.txt), [tradução atualizada](../../../docs/assets/demo/after.txt), [diff completo da tradução](../../../docs/assets/demo/update.diff), [revisão da tradução desatualizada](../../../docs/assets/demo/review-stale.txt), [revisão final](../../../docs/assets/demo/review-after.txt), e os [detalhes da execução](../../../docs/assets/demo/results.json). A tradução do arquivo inteiro pode alterar outros trechos, como mostra o diff capturado. Os dois artefatos de texto mantêm o aviso gerado.

A revisão humana ainda é importante: a atualização capturada usa `[사용 가이드](guide.md)을`; a partícula coreana deveria ser `[사용 가이드](guide.md)를`. Os artefatos de texto mantêm essa saída intacta, em vez de apresentar uma tradução editada como saída do modelo. A revisão estrutural é aprovada apesar desse problema de redação.

## 1. Prepare uma pasta pequena

Use Python 3.11–3.14 e a [configuração do ambiente virtual](configuration.md#local-runtime-setup). A versão fixada abaixo reproduz o exemplo registrado com a versão 0.21.0; ela não é a versão recomendada para um projeto novo. Para uma nova configuração, siga o guia de configuração. [Fluxos de trabalho de agentes](agents.md) exigem a versão 0.22.0 ou posterior.

Para reproduzir este exemplo, instale a versão registrada:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Baixe [README.txt](../../../docs/assets/demo/README.txt) e [guide.txt](../../../docs/assets/demo/guide.txt) para esta pasta, salvando-os como `README.md` e `guide.md`. São documentos fictícios pequenos para o projeto; não é necessário instalar nenhum aplicativo.

O README inclui um bloco de código e um link para `guide.md`. A frase final é:

```text
Notes are saved locally.
```

Mantenha apenas esses dois documentos de origem nesta pasta. Todos os comandos a seguir devem ser executados dentro de `translation-demo` e funcionam no Bash e no PowerShell.

## 2. Faça uma prévia sem credenciais

```bash
translate -l "ko" -md --dry-run
```

A prévia estima o trabalho de tradução sem chamar um modelo nem gravar traduções. As estimativas de tokens não são uma cotação de cobrança. A primeira execução deve identificar os dois arquivos Markdown como trabalho novo.

## 3. Escolha um provedor e traduza

Configure um provedor usando o [guia de configuração](configuration.md): Azure OpenAI, OpenAI ou Anthropic. A tradução de texto com OpenAI e Anthropic não exige uma conta do Azure. Os serviços de imagem não são necessários para este exemplo.

Se você usar um arquivo local `.env` adicione `.env` à pasta `.gitignore`. As chamadas de tradução usam sua conta do provedor e podem gerar cobranças.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Abra `translations/ko/README.md` e `translations/ko/guide.md`. Confira a redação em coreano, o bloco de código e o link do README traduzido para o guia traduzido. A redação da saída varia conforme o modelo.

`co-op-review` verifica a atualidade, a estrutura e os links locais. Um resultado aprovado não certifica a precisão linguística. Resolva todos os erros relatados antes de continuar.

Registre a linha de base aprovada com o Git (configure primeiro sua identidade do Git, se necessário):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Altere a fonte

Em `README.md`, substitua `Notes are saved locally.` por:

```text
Notes are saved locally as Markdown files.
```

Deixe `guide.md` inalterado. Em seguida, execute:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

A revisão deve informar que a tradução do README está desatualizada e terminar sem sucesso. Esse é o estado intermediário esperado. A prévia deve identificar trabalho a fazer para o README alterado.

## 5. Atualize e confira o diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Confira o diff real: a CLI padrão traduz novamente o arquivo alterado, então o modelo também pode revisar outros trechos desse arquivo. O guia inalterado não deve apresentar diff. A revisão não deve mais informar que o README está desatualizado; investigue quaisquer outras constatações em vez de ignorá-las.

A preservação em nível de bloco de edições humanas em Markdown exige um provedor opcional de estado de tradução na [API Python](api.md). Ele não é habilitado por esses comandos da CLI.

## 6. Execute novamente sem alterações

Faça commit da fonte e da tradução atualizadas:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Com as traduções atuais e a configuração inalterada, o tradutor ignora os arquivos. O comando final do Git não deve gerar diff e deve terminar com sucesso.

## Próximas etapas

- [Traduza apenas um README e abra um pull request](github-actions.md#your-first-readme-translation-pr).
- [Escolha a CLI, a API Python ou o MCP](workflows.md).
- [Relate um problema de tradução sem programar](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).