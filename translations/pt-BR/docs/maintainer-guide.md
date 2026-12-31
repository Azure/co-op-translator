# Guia do mantenedor

Esta página resume como a API, a CLI e o site de documentação estão conectados.

## Limite da API pública

A API Python estável é exportada de:

```python
co_op_translator.api
```

A API pública é organizada em auxiliares de tradução de conteúdo, auxiliares de reescrita de caminhos, orquestração de projetos e revisão:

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

`TranslationStateProvider` é o limite de persistência para integrações hospedadas.
É necessário manter os candidatos gerados separados das referências aceitas para que uma
tradução não mesclada não se torne a fonte da verdade.

Ao adicionar novas APIs públicas, atualize:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- os testes de API relevantes em `tests/co_op_translator/`, como `test_api.py` ou `test_review_api.py`

Evite documentar `core` módulos de nível inferior como API estável, a menos que o projeto pretenda oferecer suporte direto a eles.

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

`src/co_op_translator/__main__.py` faz o despacho com base no nome do script:

- `translate` chama `co_op_translator.cli.translate.translate_command`
- `evaluate` chama `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` chama `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` chama `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` ignora `__main__.py` e chama `co_op_translator.mcp.server:main` diretamente.

Ao adicionar ou alterar opções da CLI, atualize:

- o `src/co_op_translator/cli/*.py` comando relevante
- `docs/cli.md`
- os testes relacionados à CLI, se o comportamento mudar

## Servidor MCP

O servidor MCP é implementado em:

```python
co_op_translator.mcp.server
```

O servidor intencionalmente encapsula a API Python pública em vez de chamar `core` módulos de nível inferior. Mantenha esse limite intacto para que clientes MCP, usuários da API Python e da CLI tenham o mesmo comportamento.

Ao adicionar ou alterar ferramentas MCP, atualize:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` se a superfície da API pública mudar

As ferramentas de tradução do repositório podem ser chamadas por modelos via MCP e podem gravar muitos arquivos. Mantenha `dry_run=True` como padrão e exija `confirm_write=True` antes de traduzir projetos sem execução em modo de simulação.

## Fluxo de tradução

O fluxo de alto nível para tradução de projetos é:

1. Analise os argumentos da CLI ou os parâmetros da API.
2. Valide a configuração do LLM com `LLMConfig`.
3. Valide o provedor de imagens configurado quando a tradução de imagens estiver selecionada.
4. Normalize os códigos de idioma.
5. Detecte aliases legados de pastas de idiomas.
6. Estime o volume da tradução.
7. Atualize as seções de idiomas do README/e de cursos, quando aplicável.
8. Delegue a tradução do projeto a `ProjectTranslator`.
9. `ProjectTranslator` delegue o processamento de arquivos a `TranslationManager`.

`TranslationManager` é composto por mixins especializados por tipo de arquivo:

- `ProjectMarkdownTranslationMixin` lida com a leitura de arquivos Markdown, tradução de conteúdo, reescrita de caminhos, metadados, avisos legais e gravações.
- `ProjectNotebookTranslationMixin` lida com a leitura de arquivos de notebook, tradução de células Markdown, reescrita de caminhos, metadados, avisos legais e gravações.
- `ProjectImageTranslationMixin` lida com a descoberta de imagens, a extração de texto/e tradução, a gravação de imagens renderizadas e os metadados.

As APIs de conteúdo de nível inferior ignoram o fluxo de trabalho do projeto:

1. `translate_markdown_content` e `translate_notebook_content` traduzem apenas conteúdo em memória.
2. `translate_image_content` traduz o texto em uma única imagem e retorna um objeto de imagem renderizada.
3. `rewrite_markdown_paths` e `rewrite_notebook_paths` são auxiliares explícitos de pós-processamento. Não realizam tradução nem gravações no projeto.

## Fluxo de revisão

O fluxo determinístico de revisão é:

1. Analise os argumentos da CLI ou os parâmetros da API.
2. Normalize os códigos de idioma solicitados.
3. Crie um ou mais alvos de revisão a partir de `root_dir`, `root_dirs`, ou `groups`.
4. Opcionalmente, limite os arquivos de origem com `--changed-from`.
5. Execute verificações determinísticas de estrutura, atualidade da tradução, integridade do Markdown e caminhos locais de links/e imagens.
6. Imprima a saída em texto ou em Markdown compatível com o GitHub.
7. Encerre com falha quando forem encontrados erros na revisão.

O fluxo de revisão não exige chaves de API e continua disponível para verificações locais ou para CI de consumidores, quando optarem por isso. Este repositório não executa `co-op-review` automaticamente em cada pull request.

## Atualização de dependências fixadas

Após alterar uma dependência em `pyproject.toml`, execute `poetry lock` e gere novamente as duas exportações com `poetry-plugin-export`. Mantenha os hashes SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Mantenha `az-ai-healthcheck[vision]` e `pyjwt[crypto]` em `requirements.txt` se o exportador omitir os nomes adicionais. Execute `python -m pytest tests/test_dependency_manifests.py` para verificar as versões, os hashes e os extras em relação ao arquivo de lock.

Os ambientes de build, documentação e bootstrap do Poetry têm arquivos `requirements-*.in` separados. Para atualizar um deles, execute o comando indicado no cabeçalho correspondente `.txt` com `--upgrade`. O trabalho de fuzzing usa a wheel Linux x86-64 para Python 3.12 em `requirements-fuzz.txt`.

## Site de documentação

O site de documentação é configurado por:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

O diretório `docs/` é a fonte canônica da documentação. Não adicione novos guias para usuários finais fora deste diretório, a menos que o projeto introduza intencionalmente outra superfície de documentação publicada.

Para compilar localmente:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Para visualizar localmente:

```bash
python -m mkdocs serve
```

O site gerado é gravado em `site/`, que é ignorado pelo Git.

## Fluxo de trabalho do GitHub Pages

`.github/workflows/docs.yml` compila o site em pull requests e o publica em pushes para `main`.

O fluxo de trabalho instala:

```bash
pip install --require-hashes -r requirements-docs.txt
```

O fluxo de trabalho da documentação instala apenas as ferramentas de documentação. `mkdocs.yml` aponta `mkdocstrings` para `src/` para que as páginas da API pública possam ser renderizadas a partir da árvore de origem sem instalar todo o conjunto de dependências de execução. Se a documentação futura da API exigir a importação de provedores opcionais de execução durante o build, atualize tanto `.github/workflows/docs.yml` quanto este guia.

## Padrão de qualidade da documentação

Antes de mesclar alterações na documentação, execute:

```bash
python -m mkdocs build --strict
git diff --check
```

Use builds rigorosos para que links quebrados, entradas de navegação inválidas e problemas de renderização da API sejam detectados logo no início.