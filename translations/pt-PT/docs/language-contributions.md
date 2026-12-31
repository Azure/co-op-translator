# Contribuir para melhorias linguísticas

Os seus conhecimentos linguísticos podem ajudar a melhorar o Co-op Translator. Comece com um exemplo, uma correção sugerida e uma explicação através do [formulário de feedback da tradução](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Não precisa de escrever código nem de pagar pela execução de um modelo.

## De um relatório a uma melhoria partilhada

1. Um contribuinte fornece um excerto do texto de origem, a respetiva tradução e contexto.
2. Um revisor linguístico verifica o significado, a naturalidade e se a sugestão depende de uma determinada localidade ou curso.
3. Um responsável pela manutenção decide se a correção deve ser incluída no curso de origem, numa instrução linguística partilhada, na configuração da terminologia ou no código de tradução.
4. No caso de uma regra partilhada, um responsável pela manutenção compara os resultados antes e depois da alteração, tanto no exemplo relatado como em exemplos não relacionados. Os contribuidores podem rever estes resultados sem terem de executar a ferramenta.
5. O PR resultante inclui uma ligação para o relatório e agradece às pessoas que forneceram exemplos e fizeram a revisão. A implementação ou regeneração nos repositórios que consomem estes conteúdos é uma etapa separada.

Um relatório não altera automaticamente os prompts nem regenera as traduções dos cursos. As correções específicas de um curso devem continuar associadas ao repositório do curso. Não parta do princípio de que uma edição manual será mantida numa tradução posterior; confirme o comportamento desse fluxo de trabalho.

## Exemplo existente: ligações Markdown em japonês

O [ficheiro de instruções em japonês](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) indica ao modelo que traduza o texto da ligação, preservando a sintaxe Markdown e o destino da ligação. Por exemplo, uma ligação escrita como `[text](../../../docs/URL)` não pode passar a ser `「text」（URL）`.

Este é um exemplo específico de uma regra linguística, acompanhado de uma ilustração de resultados corretos e incorretos. Não prova que as instruções do prompt, por si só, garantam um Markdown correto.

O [construtor de prompts Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) carrega-as `templates/language/<language_code>.md` utilizando um código de idioma em minúsculas e sem espaços em branco no início ou no fim. Se não existir nenhum ficheiro, utiliza as instruções comuns. Esta descrição diz respeito ao percurso do prompt Markdown; não parta do princípio de que todos os percursos de tradução de imagens ou de outros conteúdos utilizam as mesmas instruções.

Os [testes do prompt](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) verificam se as instruções em japonês estão incluídas. Isto valida a composição do prompt, não a qualidade da tradução.

## O que deve incluir uma regra linguística?

Proponha uma correção específica e repetível, com um exemplo do texto de origem, o comportamento esperado e um contraexemplo em que a regra não se deve aplicar. Preserve o significado, os marcadores de posição, o código, os URLs e a estrutura do documento. Evite transformar a preferência de estilo de uma pessoa ou a terminologia de um curso numa regra universal.

A implementação atual do [glossário](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) protege os termos contra a tradução. Não é um dicionário de terminologia entre o texto de origem e o texto de destino. Discuta qualquer novo comportamento relativo à terminologia antes de o prometer aos contribuidores.

## Exemplo da comunidade: um relatório sobre um nome de produto em japonês

No [relatório #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 identificou uma tradução para japonês que alterou o nome do produto `Co-op Translator` para `Co-op 翻訳`. O relatório incluía uma ligação para o documento afetado e uma captura de ecrã, o que facilitou a localização do problema.

O contribuinte também incluiu uma ligação para um [PR de curso relacionado](https://github.com/microsoft/AZD-for-beginners/pull/109). Na discussão da ocorrência, o responsável pela manutenção reconheceu o relatório e propôs investigar por que motivo o nome tinha sido alterado, incluindo a proteção da terminologia, o comportamento do glossário e o percurso de tradução.

Isto mostra como um pequeno relatório pode apoiar uma investigação para além de uma correção pontual da redação. Não constitui um resultado verificado antes/depois, nem prova de que as instruções para ligações Markdown em japonês acima tenham corrigido este problema com o nome do produto.

Pode contribuir da mesma forma: partilhe o texto original, a tradução atual, a correção sugerida e a razão pela qual é importante. Inclua uma ligação para o documento ou uma captura de ecrã, se for útil. Não precisa de diagnosticar a causa nem de escrever um prompt antes de comunicar o problema.

## Validação antes de adotar uma regra

Utilize as mesmas amostras de origem, a mesma revisão do tradutor e o mesmo fornecedor/modelo e definições de geração nas execuções de referência e candidatas, alterando apenas a instrução proposta. Registe a alteração efetiva do prompt e os resultados; repita os exemplos, se necessário, para distinguir um efeito consistente da variabilidade dos resultados. Inclua a falha relatada, contextos contrastantes e exemplos que já são traduzidos corretamente.

| Amostra | Texto de origem/contexto | Resultado de referência | Resultado candidato | Avaliação do revisor |
| --- | --- | --- | --- | --- |
| Falha relatada | A recolher | Não executado | Não executado | Pendente |
| Contraexemplo | A recolher | Não executado | Não executado | Pendente |
| Exemplo não afetado | A recolher | Não executado | Não executado | Pendente |

Verifique os invariantes estruturais separadamente das avaliações linguísticas. Um teste bem-sucedido de carregamento do prompt não é uma avaliação de qualidade, e uma única frase exata esperada não é a única tradução válida. Se faltarem o contexto, as execuções do modelo ou a revisão linguística, mantenha a proposta pendente em vez de afirmar que o problema está resolvido.