# Contribuir para o Co-op Translator

## A sua primeira contribuição: não é necessário programar

Conhece uma língua e detetou um problema de tradução? Pode ajudar sem instalar o Python, configurar uma API ou escrever um prompt.

Abra um [relatório de feedback sobre a tradução](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) e partilhe:

1. Que língua está a rever?
2. Onde encontrou o problema? Inclua uma ligação para o documento e a secção.
3. O que dizem o texto original e a tradução atual?
4. O que alteraria e porquê? Se não tiver a certeza, descreva o que é confuso.

Também pode rever a sugestão de outra pessoa: explique se preserva o significado, forneça contexto e mencione diferenças regionais ou terminológicas. Um pequeno exemplo é suficiente para começar. Utilize excertos públicos e não inclua credenciais nem documentos privados.

Para uma correção de redação específica de um curso, utilize o processo de contribuição desse curso. Para comportamentos recorrentes da tradução, problemas de estrutura ou uma regra linguística reutilizável, comunique-os aqui e inclua uma ligação para qualquer questão relacionada com o curso, em vez de copiar toda a discussão. Se não tiver a certeza, diga-o; os responsáveis pela manutenção podem ajudar a determinar o âmbito.

Consulte [Contribuir com melhorias linguísticas](docs/language-contributions.md) para ver um relatório da comunidade japonesa e o exemplo existente de regra linguística. Comunicar e rever exemplos são contribuições valiosas, mesmo que não submeta uma alteração de código. Os responsáveis pela manutenção devem reconhecer quem comunica e revê problemas ao descrever as correções resultantes.

## Acordo de contribuição para pull requests

Este projeto aceita contribuições e sugestões. A maioria das contribuições exige que aceite um
Acordo de Licença de Contribuidor (CLA) declarando que tem o direito de nos conceder, e que efetivamente nos concede,
os direitos de utilização da sua contribuição. Para obter mais informações, visite https://cla.opensource.microsoft.com.

Quando submeter uma pull request, um bot CLA determinará automaticamente se precisa de fornecer
um CLA e assinalará a PR adequadamente (por exemplo, uma verificação de estado ou um comentário). Basta seguir as instruções
fornecidas pelo bot. Só terá de o fazer uma vez em todos os repositórios que utilizam o nosso CLA.

## Configurar o ambiente de desenvolvimento

Para configurar o ambiente de desenvolvimento deste projeto, recomendamos a utilização do Poetry para gerir as dependências. Utilizamos `pyproject.toml` para gerir as dependências do projeto e, por isso, deve utilizar o Poetry para as instalar.

### Criar um ambiente virtual

#### Com pip

```bash
python -m venv .venv
```

#### Com Poetry

O Poetry cria e gere o ambiente virtual do projeto quando as dependências são instaladas:

```bash
poetry install
```

### Ativar o ambiente virtual

#### Tanto para pip como para Poetry

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Com Poetry

```bash
poetry shell
```

### Instalar o pacote e os pacotes necessários

#### Com Poetry (a partir de pyproject.toml)

```bash
poetry install
```

### Testes manuais

Antes de submeter uma PR, é importante testar a funcionalidade de tradução com documentação real:

1. Crie um diretório de teste no diretório raiz:
    ```bash
    mkdir test_docs
    ```

2. Copie para o diretório de teste alguns documentos Markdown e imagens que queira traduzir. Por exemplo:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Instale o pacote localmente:
    ```bash
    pip install -e .
    ```

4. Execute o Co-op Translator nos seus documentos de teste:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Verifique os ficheiros traduzidos em `test_docs/translations` e `test_docs/translated_images` para confirmar:
   - A qualidade da tradução
   - Os comentários de metadados estão corretos
   - A estrutura original de Markdown foi preservada
   - As ligações e as imagens funcionam corretamente

Estes testes manuais ajudam a garantir que as suas alterações funcionam bem em situações reais.

### Variáveis de ambiente

1. Crie um `.env` ficheiro no diretório raiz, copiando o ficheiro fornecido `.env.template` .
1. Preencha as variáveis de ambiente conforme indicado.

> [!TIP]
>
> ### Opções adicionais para o ambiente de desenvolvimento
>
> Além de executar o projeto localmente, também pode utilizar o GitHub Codespaces ou os VS Code Dev Containers como configuração alternativa do ambiente de desenvolvimento.
>
> #### GitHub Codespaces
>
> Pode executar estes exemplos virtualmente através do GitHub Codespaces, sem necessidade de configurações ou preparações adicionais.
>
> O botão abrirá uma instância do VS Code baseada na Web no seu browser:
>
> 1. Abra o modelo (isto pode demorar vários minutos):
>
>     [![Abrir no GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### Executar localmente com VS Code Dev Containers
>
> ⚠️ Esta opção só funciona se o Docker Desktop tiver atribuídos pelo menos 16 GB de RAM. Se tiver menos de 16 GB de RAM, pode experimentar a opção [GitHub Codespaces](#github-codespaces) ou [configurá-lo localmente](#development-environment-setup).
>
> Uma opção relacionada é o VS Code Dev Containers, que abrirá o projeto no seu VS Code local através da [extensão Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Inicie o Docker Desktop (instale-o se ainda não estiver instalado)
> 2. Abra o projeto:
>
>    [![Abrir em Dev Containers](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Estilo do código

Utilizamos o [Black](https://github.com/psf/black) como formatador de código Python para manter um estilo de código consistente em todo o projeto. O Black é um formatador de código rigoroso que reformata automaticamente o código Python para o adaptar ao estilo de código Black.

Para módulos de reexportação de pacotes, como `__init__.py`, prefira importações explícitas e uma lista `__all__` explícita em vez de importações com carateres universais.

#### Configuração

A configuração do Black está especificada no nosso `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Instalar o Black

Pode instalar o Black com Poetry ((recomendado)) ou pip:

##### Com Poetry

O Black é instalado automaticamente quando configura o ambiente de desenvolvimento:
```bash
poetry install
```

##### Com pip

Se estiver a utilizar pip, pode instalar o Black diretamente:
```bash
pip install black
```

#### Utilizar o Black

##### Com Poetry

1. Formatar todos os ficheiros Python do projeto:
    ```bash
    poetry run black .
    ```

2. Formatar um ficheiro ou diretório específico:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### Com pip

1. Formatar todos os ficheiros Python do projeto:
    ```bash
    black .
    ```

2. Formatar um ficheiro ou diretório específico:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Recomendamos que configure o seu editor para formatar automaticamente o código com o Black ao guardar. A maioria dos editores modernos permite fazê-lo através de extensões ou plug-ins.

## Executar o Co-op Translator

Para executar o Co-op Translator com Poetry no seu ambiente, siga estes passos:

1. Navegue até ao diretório onde pretende realizar testes de tradução ou crie uma pasta temporária para esse fim.

2. Execute o seguinte comando. Substitua `-l ko` pelo código da língua para a qual pretende traduzir. A opção `-d` indica o modo de depuração.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Certifique-se de que o seu ambiente Poetry está ativado (poetry shell) antes de executar o comando.

## Contribuir com uma nova língua

Aceitamos contribuições que acrescentem suporte para novas línguas. Antes de abrir uma PR, conclua os passos abaixo para facilitar a revisão.

1. Adicionar a língua ao mapeamento de tipos de letra
   - Edite `src/co_op_translator/fonts/font_language_mappings.yml`
   - Adicione uma entrada com:
     - `code`: código de língua semelhante ao ISO (por exemplo, `vi`)
     - `name`: nome apresentado de forma intuitiva
     - `font`: um tipo de letra incluído em `src/co_op_translator/fonts/` que suporte o sistema de escrita
     - `rtl`: `true` se for da direita para a esquerda; caso contrário, `false`

2. Incluir os ficheiros de tipos de letra necessários (se necessário)
   - Se for necessário um novo tipo de letra, confirme a compatibilidade da licença com a distribuição de código aberto
   - Adicione o ficheiro do tipo de letra a `src/co_op_translator/fonts/`

3. Verificação local
   - Execute traduções para uma pequena amostra (Markdown, imagens e blocos de notas, conforme adequado)
   - Confirme que a saída é apresentada corretamente, incluindo os tipos de letra e qualquer disposição RTL, se aplicável

4. Atualizar a documentação
   - Certifique-se de que a língua aparece em `docs/supported-languages.md`
   - Não são necessárias alterações a `docs/readme-languages-template.md` , uma vez que é gerado a partir da lista de línguas suportadas

5. Abrir uma PR
   - Descreva a língua adicionada e quaisquer considerações relativas à licença/do tipo de letra
   - Se possível, anexe capturas de ecrã das saídas apresentadas

Exemplo de entrada YAML:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Testar a nova língua

Pode testar a nova língua executando o seguinte comando:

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

## Responsáveis pela manutenção

### Mensagem de commit e estratégia de integração

Para garantir consistência e clareza no histórico de commits do nosso projeto, seguimos um formato específico para as mensagens de commit **da mensagem de commit final** ao utilizar a estratégia **Squash and Merge** .

Quando uma pull request ((PR)) é integrada, os commits individuais são condensados num único commit. A mensagem do commit final deve seguir o formato abaixo para manter um histórico claro e consistente.

#### Formato da mensagem de commit (para squash and merge)

Utilizamos o seguinte formato para as mensagens de commit:

```bash
<type>: <description> (#<PR number>)
```

- **tipo**: Indica a categoria do commit. Utilizamos os seguintes tipos:
  - `Docs`: Para atualizações da documentação.
  - `Build`: Para alterações relacionadas com o sistema de compilação ou dependências, incluindo atualizações de ficheiros de configuração, fluxos de trabalho de CI ou do Dockerfile.
  - `Core`: Para alterações à funcionalidade principal ou às funcionalidades do projeto, especialmente às que envolvem ficheiros no diretório `src/co_op_translator/core` .

- **descrição**: Um resumo conciso da alteração.
- **número da PR**: O número da pull request associada ao commit.

**Exemplos**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Atualmente, os prefixos **`Docs`**, **`Core`**, e **`Build`** são adicionados automaticamente aos títulos das PR com base nas etiquetas aplicadas ao código-fonte alterado. Desde que seja aplicada a etiqueta correta, normalmente não precisa de atualizar manualmente o título da PR. Basta verificar se está tudo correto e se o prefixo foi gerado adequadamente.

#### Estratégia de integração

Utilizamos **Squash and Merge** como estratégia predefinida para as pull requests. Esta estratégia garante que as mensagens de commit seguem o nosso formato, mesmo que os commits individuais não o façam.

**Motivos**:

- Um histórico do projeto claro e linear.
- Consistência nas mensagens de commit.
- Menos ruído causado por commits menores (por exemplo, «corrigir erro tipográfico»).

Ao integrar, certifique-se de que a mensagem do commit final segue o formato de mensagem de commit descrito acima.

**Exemplo de Squash and Merge**
Se uma PR contiver os seguintes commits:

- `fix typo`
- `update README`
- `adjust formatting`

Devem ser condensados num único commit:
`Docs: Improve documentation clarity and formatting (#65)`

### Processo de lançamento

Esta secção descreve a forma mais simples de os responsáveis pela manutenção publicarem uma nova versão do Co-op Translator.

#### 1. Atualizar a versão em `pyproject.toml`

1. Determine o número da próxima versão (seguimos o versionamento semântico: `MAJOR.MINOR.PATCH`).
2. Edite `pyproject.toml` e atualize o campo `version` em `[tool.poetry]`.
3. Abra uma pull request dedicada que altere apenas a versão (e quaisquer ficheiros de metadados de bloqueio atualizados automaticamente/, se existirem).
4. Após a revisão, utilize **Squash and Merge** e certifique-se de que a mensagem do commit final segue o formato descrito acima.

#### 2. Criar uma versão no GitHub

Antes da primeira publicação fiável a partir deste repositório, configure a publicação fiável do PyPI para o projeto, para que o fluxo de trabalho do GitHub Actions possa trocar a identidade OIDC do GitHub por uma publicação no PyPI. Isto substitui os tokens de API associados ao repositório no fluxo de trabalho de publicação.

1. Aceda à página do repositório no GitHub e abra **Releases** → **Criar uma nova versão**.
2. Crie uma nova etiqueta (por exemplo, `v0.13.0`) a partir do ramo `main` .
3. Defina o título da versão como a mesma versão (por exemplo, `v0.13.0`).
4. Clique em **Generate release notes** para preencher automaticamente o registo de alterações.
5. Se quiser, edite o texto (por exemplo, para destacar as novas línguas suportadas ou alterações importantes).
6. Publique a versão.
7. Confirme que o fluxo de trabalho de publicação no PyPI é concluído com êxito e que o novo pacote aparece na página do projeto.