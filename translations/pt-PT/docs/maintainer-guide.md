# Guia de manutenção

Esta página resume a forma como a API, a CLI e o site de documentação estão ligados.

## Limite da API pública

A API Python estável é exportada de:

```python
co_op_translator.api
```

A API pública está organizada em auxiliares de tradução de conteúdo, auxiliares de reescrita de caminhos, orquestração de projetos e revisão:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` é o limite de persistência para integrações alojadas.
Tem de manter os candidatos gerados separados das linhas de base aceites, para que uma
tradução não integrada não se torne a fonte de verdade.

Ao adicionar novas APIs públicas, atualize:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- os testes relevantes da API em `tests/co_op_translator/`como `test_api.py` ou `test_review_api.py`

Evite documentar módulos de nível inferior `core` como API estável, a menos que o projeto pretenda dar-lhes suporte direto.

## Pontos de entrada da CLI

O pacote define estes scripts do Poetry:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` distribui a execução pelo nome do script:

- `translate` chama `co_op_translator.cli.translate.translate_command`
- `evaluate` chama `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` chama `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` chama `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ignora `__main__.py` e chama `co_op_translator.mcp.server:main` diretamente.

Ao adicionar ou alterar opções da CLI, atualize:

- o respetivo `src/co_op_translator/cli/*.py` comando
- `docs/cli.md`
- os testes relacionados com a CLI, se o comportamento mudar

## Servidor MCP

O servidor MCP está implementado em:

```python
co_op_translator.mcp.server
```

O servidor envolve intencionalmente a API Python pública, em vez de chamar `core` módulos de nível inferior. Mantenha este limite intacto para que os clientes MCP, os utilizadores de Python e a CLI tenham o mesmo comportamento.

Ao adicionar ou alterar ferramentas MCP, atualize:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` se a superfície da API pública for alterada

As ferramentas de tradução do repositório podem ser invocadas por modelos através do MCP e podem escrever em muitos ficheiros. Mantenha `dry_run=True` como predefinição e exija `confirm_write=True` antes de traduzir um projeto sem modo de simulação.

## Fluxo de tradução

O fluxo de tradução de projetos de alto nível é o seguinte:

1. Analisar os argumentos da CLI ou os parâmetros da API.
2. Validar a configuração do LLM com `LLMConfig`.
3. Validar o fornecedor de imagens configurado quando a tradução de imagens estiver selecionada.
4. Normalizar os códigos de idioma.
5. Detetar aliases de pastas de idiomas legadas.
6. Estimar o volume de tradução.
7. secções de idiomas do README/secções de cursos, quando aplicável.
8. Delegar a tradução do projeto a `ProjectTranslator`.
9. `ProjectTranslator` delega o processamento de ficheiros a `TranslationManager`.

`TranslationManager` é composta por mixins especializados por tipo de ficheiro:

- `ProjectMarkdownTranslationMixin` trata da leitura de ficheiros Markdown, da tradução de conteúdo, da reescrita de caminhos, dos metadados, das declarações de exoneração de responsabilidade e da escrita.
- `ProjectNotebookTranslationMixin` trata da leitura de ficheiros de notebook, da tradução de células Markdown, da reescrita de caminhos, dos metadados, das declarações de exoneração de responsabilidade e da escrita.
- `ProjectImageTranslationMixin` trata da descoberta de imagens e da extração de texto/da tradução, da escrita de imagens renderizadas e dos metadados.

As APIs de conteúdo de nível inferior ignoram o fluxo de trabalho do projeto:

1. `translate_markdown_content` e `translate_notebook_content` traduzem apenas conteúdo em memória.
2. `translate_image_content` traduz texto numa única imagem e devolve um objeto de imagem renderizado.
3. `rewrite_markdown_paths` e `rewrite_notebook_paths` são auxiliares explícitos de pós-processamento. Não realizam tradução nem escrita no projeto.

## Fluxo de revisão

O fluxo de revisão determinístico é o seguinte:

1. Analisar os argumentos da CLI ou os parâmetros da API.
2. Normalizar os códigos de idioma pedidos.
3. Criar um ou mais alvos de revisão a partir de `root_dir`, `root_dirs`, ou `groups`.
4. Opcionalmente, limitar os ficheiros de origem com `--changed-from`.
5. ligações/caminhos de imagens.
6. Imprimir a saída em texto ou em Markdown com formatação do GitHub.
7. Terminar com uma falha quando forem encontrados erros na revisão.

O fluxo de revisão não requer chaves de API e continua disponível para verificações locais ou para CI opcional dos consumidores. Este repositório não é executado `co-op-review` automaticamente em cada pedido pull.

## Atualizar dependências fixadas

Depois de alterar uma dependência em `pyproject.toml`, execute `poetry lock` e volte a gerar ambas as exportações com `poetry-plugin-export`. Mantenha os hashes SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Mantenha `az-ai-healthcheck[vision]` e `pyjwt[crypto]` em `requirements.txt` se o exportador omitir os nomes adicionais. Execute `python -m pytest tests/test_dependency_manifests.py` para verificar as versões, os hashes e os extras em relação ao ficheiro de bloqueio.

Os ambientes de compilação, documentação e bootstrap do Poetry têm ficheiros `requirements-*.in` separados. Para atualizar um deles, execute o comando no cabeçalho `.txt` correspondente com `--upgrade`. A tarefa de fuzzing utiliza a wheel Linux x86-64 para Python 3.12 em `requirements-fuzz.txt`.

## Site de documentação

O site de documentação é configurado por:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

O diretório `docs/` é a fonte canónica da documentação. Não adicione novos guias destinados aos utilizadores finais fora deste diretório, a menos que o projeto introduza intencionalmente outra superfície de documentação publicada.

Compilar localmente:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Pré-visualizar localmente:

```bash
python -m mkdocs serve
```

O site gerado é escrito em `site/`, que é ignorado pelo git.

## Fluxo de trabalho do GitHub Pages

`.github/workflows/docs.yml` compila o site nos pedidos pull e implementa-o nas publicações para `main`.

O fluxo de trabalho instala:

```bash
pip install --require-hashes -r requirements-docs.txt
```

O fluxo de trabalho da documentação instala apenas o conjunto de ferramentas de documentação. `mkdocs.yml` aponta `mkdocstrings` para `src/` para que as páginas da API pública possam ser renderizadas a partir da árvore de origem sem instalar o conjunto completo de dependências de execução. Se, no futuro, a documentação da API exigir a importação de fornecedores opcionais de execução durante a compilação, atualize ambos `.github/workflows/docs.yml` e este guia em conjunto.

## Critérios de qualidade da documentação

Antes de integrar alterações à documentação, execute:

```bash
python -m mkdocs build --strict
git diff --check
```

Utilize compilações rigorosas para detetar antecipadamente ligações quebradas, entradas de navegação inválidas e problemas de renderização da API.