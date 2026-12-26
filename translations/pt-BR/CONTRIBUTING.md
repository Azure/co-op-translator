# Contribuindo com o Co-op Translator

## Sua primeira contribuição: não é preciso programar

Você conhece um idioma e percebeu um problema de tradução? Você pode ajudar sem instalar Python, configurar uma API ou escrever um prompt.

Abra um [relatório de feedback sobre a tradução](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) e compartilhe:

1. Qual idioma você está revisando?
2. Onde encontrou o problema? Inclua o link do documento e a seção.
3. O que dizem o texto original e a tradução atual?
4. O que você mudaria e por quê? Se não tiver certeza, descreva o que está confuso.

Você também pode revisar a sugestão de outra pessoa: explique se ela preserva o significado, forneça contexto e mencione diferenças regionais ou terminológicas. Um pequeno exemplo já é suficiente para começar. Use trechos públicos e não inclua credenciais nem documentos privados.

Para uma correção de texto específica de um curso, use o processo de contribuição desse curso. Para comportamentos recorrentes de tradução, estrutura incorreta ou uma regra de idioma reutilizável, relate o problema aqui e inclua um link para qualquer issue relacionada ao curso, em vez de copiar toda a discussão. Se não tiver certeza, diga isso; os mantenedores podem ajudar a determinar o escopo.

Consulte [Como contribuir com melhorias de idioma](docs/language-contributions.md) para ver um relato da comunidade japonesa e o exemplo existente de regra de idioma. Relatar e revisar exemplos são contribuições valiosas, mesmo que você não envie uma alteração de código. Ao descrever as correções resultantes, os mantenedores devem reconhecer quem relatou e quem revisou.

## Acordo de contribuição para pull requests

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que você aceite um
Contrato de Licença de Contribuição (CLA) declarando que você tem o direito de nos conceder, e de fato nos concede,
os direitos de usar sua contribuição. Para saber mais, acesse https://cla.opensource.microsoft.com.

Quando você enviar um pull request, um bot de CLA determinará automaticamente se você precisa fornecer
um CLA e identificará o PR adequadamente (por exemplo, verificação de status, comentário). Basta seguir as instruções
fornecidas pelo bot. Você só precisará fazer isso uma vez para todos os repositórios que usam nosso CLA.

## Configuração do ambiente de desenvolvimento

Para configurar o ambiente de desenvolvimento deste projeto, recomendamos usar o Poetry para gerenciar as dependências. Usamos `pyproject.toml` para gerenciar as dependências do projeto e, portanto, você deve usar o Poetry para instalá-las.

### Criar um ambiente virtual

#### Usando pip

```bash
python -m venv .venv
```

#### Usando Poetry

O Poetry cria e gerencia o ambiente virtual do projeto quando as dependências são instaladas:

```bash
poetry install
```

### Ativar o ambiente virtual

#### Para pip e Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Usando Poetry

```bash
poetry shell
```

### Instalação do pacote e dos pacotes necessários

#### Usando Poetry (de pyproject.toml)

```bash
poetry install
```

### Testes manuais

Antes de enviar um PR, é importante testar a funcionalidade de tradução com documentação real:

1. Crie um diretório de teste no diretório raiz:
    ```bash
    mkdir test_docs
    ```

2. Copie para o diretório de teste alguns documentos Markdown e imagens que você queira traduzir. Por exemplo:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Instale o pacote localmente:
    ```bash
    pip install -e .
    ```

4. Execute o Co-op Translator nos documentos de teste:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Verifique os arquivos traduzidos em `test_docs/translations` e `test_docs/translated_images` para confirmar:
   - A qualidade da tradução
   - Os comentários de metadados estão corretos
   - A estrutura original do Markdown foi preservada
   - Os links e as imagens estão funcionando corretamente

Esses testes manuais ajudam a garantir que suas alterações funcionem bem em cenários reais.

### Variáveis de ambiente

1. Crie um arquivo `.env` no diretório raiz copiando o arquivo fornecido `.env.template` .
1. Preencha as variáveis de ambiente conforme as instruções.

> [!TIP]
>
> ### Outras opções de ambiente de desenvolvimento
>
> Além de executar o projeto localmente, você também pode usar o GitHub Codespaces ou os VS Code Dev Containers como uma configuração alternativa de ambiente de desenvolvimento.
>
> #### GitHub Codespaces
>
> Você pode executar estes exemplos virtualmente usando o GitHub Codespaces; não é necessária nenhuma configuração ou instalação adicional.
>
> O botão abrirá uma instância do VS Code baseada na Web no seu navegador:
>
> 1. Abra o modelo (isso pode levar vários minutos):
>
>     [![Abrir no GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Execução local usando VS Code Dev Containers
>
> ⚠️ Esta opção só funcionará se o Docker Desktop tiver pelo menos 16 GB de RAM alocados. Se você tiver menos de 16 GB de RAM, pode tentar a opção [do GitHub Codespaces](#github-codespaces) ou [configurá-lo localmente](#development-environment-setup).
>
> Uma opção relacionada é o VS Code Dev Containers, que abrirá o projeto no VS Code local usando a extensão [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Inicie o Docker Desktop (instale-o se ainda não estiver instalado)
> 2. Abra o projeto:
>
>    [![Abrir em Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Estilo de código

Usamos [Black](https://github.com/psf/black) como formatador de código Python para manter um estilo consistente em todo o projeto. O Black é um formatador de código rigoroso que reformata automaticamente o código Python para seguir o estilo de código Black.

Para módulos de reexportação de pacotes, como `__init__.py`, prefira importações explícitas e uma lista explícita de `__all__` em vez de importações com curinga.

#### Configuração

A configuração do Black está especificada em nosso `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalação do Black

Você pode instalar o Black usando o Poetry (recomendado) ou o pip:

##### Usando Poetry

O Black é instalado automaticamente quando você configura o ambiente de desenvolvimento:
```bash
poetry install
```

##### Usando pip

Se você estiver usando pip, poderá instalar o Black diretamente:
```bash
pip install black
```

#### Usando Black

##### Com Poetry

1. Formate todos os arquivos Python do projeto:
    ```bash
    poetry run black .
    ```

2. Formate um arquivo ou diretório específico:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Com pip

1. Formate todos os arquivos Python do projeto:
    ```bash
    black .
    ```

2. Formate um arquivo ou diretório específico:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Recomendamos configurar seu editor para formatar automaticamente o código com Black ao salvar. A maioria dos editores modernos oferece esse recurso por meio de extensões ou plugins.

## Executando o Co-op Translator

Para executar o Co-op Translator usando Poetry no seu ambiente, siga estas etapas:

1. Acesse o diretório onde deseja realizar testes de tradução ou crie uma pasta temporária para testar.

2. Execute o comando a seguir. Substitua `-l ko` pelo código do idioma para o qual deseja traduzir. A opção `-d` indica o modo de depuração.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Verifique se o ambiente Poetry está ativado (poetry shell) antes de executar o comando.

## Contribua com um novo idioma

Aceitamos contribuições que adicionem suporte a novos idiomas. Antes de abrir um PR, conclua as etapas abaixo para facilitar a revisão.

1. Adicione o idioma ao mapeamento de fontes
   - Edite `src/co_op_translator/fonts/font_language_mappings.yml`
   - Adicione uma entrada com:
     - `code`: código de idioma semelhante ao ISO (por exemplo, `vi`)
     - `name`: nome de exibição amigável
     - `font`: uma fonte incluída em `src/co_op_translator/fonts/` que ofereça suporte ao sistema de escrita
     - `rtl`: `true` se for da direita para a esquerda; caso contrário, `false`

2. Inclua os arquivos de fonte necessários (se necessário)
   - Se uma nova fonte for necessária, verifique se a licença permite a distribuição de código aberto
   - Adicione o arquivo da fonte a `src/co_op_translator/fonts/`

3. Verificação local
   - Execute traduções para uma pequena amostra (Markdown, imagens e notebooks, conforme apropriado)
   - Verifique se a saída é renderizada corretamente, incluindo as fontes e qualquer layout RTL, se aplicável

4. Atualize a documentação
   - Verifique se o idioma aparece em `docs/supported-languages.md`
   - Não é necessário alterar `docs/readme-languages-template.md` ; ele é gerado a partir da lista de idiomas com suporte

5. Abra um PR
   - Descreva o idioma adicionado e quaisquer considerações sobre o/licenciamento da fonte
   - Anexe capturas de tela das saídas renderizadas, se possível

Exemplo de entrada YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Teste o novo idioma

Você pode testar o novo idioma executando o seguinte comando:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Mantenedores

### Mensagem de commit e estratégia de merge

Para garantir consistência e clareza no histórico de commits do projeto, seguimos um formato específico para mensagens de commit **para a mensagem do commit final** ao usar a estratégia **Squash and Merge** .

Quando um pull request (PR) é integrado, os commits individuais são combinados em um único commit. A mensagem do commit final deve seguir o formato abaixo para manter um histórico limpo e consistente.

#### Formato da mensagem de commit (para squash and merge)

Usamos o seguinte formato para as mensagens de commit:

```bash
<type>: <description> (#<PR number>)
```

- **tipo**: Especifica a categoria do commit. Usamos os seguintes tipos:
  - `Docs`: para atualizações da documentação.
  - `Build`: para alterações relacionadas ao sistema de build ou às dependências, incluindo atualizações de arquivos de configuração, fluxos de trabalho de CI ou do Dockerfile.
  - `Core`: para modificações na funcionalidade principal ou nos recursos do projeto, especialmente as que envolvem arquivos no diretório `src/co_op_translator/core` .

- **descrição**: Um resumo conciso da alteração.
- **número do PR**: O número do pull request associado ao commit.

**Exemplos**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Atualmente, os prefixos **`Docs`**, **`Core`**, e **`Build`** são adicionados automaticamente aos títulos dos PRs com base nos rótulos aplicados ao código-fonte modificado. Se o rótulo correto for aplicado, normalmente você não precisa atualizar manualmente o título do PR. Basta verificar se está tudo correto e se o prefixo foi gerado adequadamente.

#### Estratégia de merge

Usamos **Squash and Merge** como estratégia padrão para pull requests. Essa estratégia garante que as mensagens de commit sigam nosso formato, mesmo que os commits individuais não sigam.

**Motivos**:

- Um histórico de projeto limpo e linear.
- Consistência nas mensagens de commit.
- Menos ruído causado por commits pequenos (por exemplo, "corrigir erro de digitação").

Ao fazer o merge, verifique se a mensagem do commit final segue o formato de mensagem de commit descrito acima.

**Exemplo de Squash and Merge**
Se um PR contiver os seguintes commits:

- `fix typo`
- `update README`
- `adjust formatting`

Eles devem ser combinados em:
`Docs: Improve documentation clarity and formatting (#65)`

### Processo de lançamento

Esta seção descreve a maneira mais simples para os mantenedores publicarem uma nova versão do Co-op Translator.

#### 1. Atualize a versão em `pyproject.toml`

1. Defina o próximo número de versão (seguimos o versionamento semântico: `MAJOR.MINOR.PATCH`).
2. Edite `pyproject.toml` e atualize o campo `version` em `[tool.poetry]`.
3. Abra um pull request específico que altere somente a versão (e quaisquer arquivos de metadados de lock atualizados automaticamente/se houver).
4. Após a revisão, use **Squash and Merge** e verifique se a mensagem do commit final segue o formato descrito acima.

#### 2. Crie uma versão do GitHub

Antes da primeira publicação confiável deste repositório, configure o Trusted Publishing do PyPI para o projeto, para que o fluxo de trabalho do GitHub Actions possa trocar a identidade OIDC do GitHub por uma publicação no PyPI. Isso substitui os tokens de API específicos do repositório no fluxo de trabalho de publicação.

1. Acesse a página do repositório no GitHub e abra **Releases** → **Criar uma nova versão**.
2. Crie uma nova tag (por exemplo, `v0.13.0`) a partir do branch `main` .
3. Defina o título da versão como o mesmo número de versão (por exemplo, `v0.13.0`).
4. Clique em **Generate release notes** para preencher automaticamente o changelog.
5. Opcionalmente, edite o texto (por exemplo, para destacar os novos idiomas com suporte ou alterações importantes).
6. Publique a versão.
7. Confirme se o fluxo de trabalho de publicação no PyPI foi concluído com sucesso e se o novo pacote aparece na página do projeto.