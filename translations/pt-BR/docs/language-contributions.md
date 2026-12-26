# Contribuindo com melhorias linguísticas

Seu conhecimento de idiomas pode ajudar a melhorar o Co-op Translator. Comece com um exemplo, uma correção sugerida e uma explicação usando o [formulário de feedback sobre a tradução](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Você não precisa escrever código nem pagar por uma execução do modelo.

## De um relato a uma melhoria compartilhada

1. Um colaborador fornece um trecho original, sua tradução e o contexto.
2. Um revisor linguístico verifica o significado, a naturalidade e se a sugestão depende de uma localidade ou curso específico.
3. Uma pessoa mantenedora decide se a correção deve ser feita no curso de origem, em uma instrução linguística compartilhada, na configuração da terminologia ou no código de tradução.
4. Para uma regra compartilhada, uma pessoa mantenedora compara os resultados antes e depois da alteração no exemplo relatado e em exemplos não relacionados. Os colaboradores podem revisar esses resultados sem executar a ferramenta por conta própria.
5. O PR resultante vincula o relato e dá crédito às pessoas que forneceram exemplos e fizeram a revisão. A implantação ou regeneração nos repositórios que usam esse conteúdo é uma etapa separada.

Um relato não altera automaticamente os prompts nem regenera as traduções do curso. Correções específicas de um curso devem permanecer vinculadas ao repositório do curso. Não presuma que uma edição manual será mantida após uma tradução posterior; confirme como esse fluxo funciona.

## Exemplo existente: links Markdown em japonês

O [arquivo de instruções em japonês](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) instrui o modelo a traduzir o texto do link, preservando a sintaxe Markdown e o destino do link. Por exemplo, um link escrito como `[text](../../../docs/URL)` não deve se transformar em `「text」（URL）`.

Este é um exemplo específico de uma regra linguística acompanhada de uma ilustração de resultados corretos e incorretos. Isso não comprova que as instruções do prompt, por si só, garantam Markdown correto.

O [construtor de prompts Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) carrega `templates/language/<language_code>.md` usando um código de idioma em minúsculas e sem espaços no início ou no fim. Se não houver um arquivo, ele usa as instruções comuns. Isso descreve o fluxo de prompts Markdown; não presuma que todos os fluxos de tradução de imagens ou outros conteúdos usem as mesmas instruções.

Os [testes de prompt](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) verificam se as instruções em japonês estão incluídas. Isso valida a montagem do prompt, não a qualidade da tradução.

## O que deve fazer parte de uma regra linguística?

Proponha uma correção específica e repetível, com um exemplo de origem, o comportamento esperado e um contraexemplo em que a regra não deve ser aplicada. Preserve o significado, os marcadores de posição, o código, as URLs e a estrutura do documento. Evite transformar a preferência de estilo de uma pessoa ou a terminologia de um único curso em uma regra universal.

A implementação atual do [glossário](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) protege termos contra tradução. Ela não é um dicionário de terminologia entre os idiomas de origem e de destino. Converse sobre novos comportamentos de terminologia antes de prometê-los aos colaboradores.

## Exemplo da comunidade: um relato sobre o nome de um produto em japonês

Em [relato #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 identificou uma tradução para o japonês que alterou o nome do produto `Co-op Translator` para `Co-op 翻訳`. O relato incluía um link para o documento afetado e uma captura de tela, facilitando a localização do problema.

O colaborador também incluiu um link para um [PR relacionado ao curso](https://github.com/microsoft/AZD-for-beginners/pull/109). Na discussão da issue, a pessoa mantenedora reconheceu o relato e propôs investigar por que o nome havia mudado, incluindo a proteção da terminologia, o comportamento do glossário e o fluxo de tradução.

Isso mostra como um relato breve pode apoiar uma investigação que vá além de uma correção pontual de redação. Não é um resultado verificado de antes/depois nem evidência de que as instruções para links Markdown em japonês acima tenham corrigido esse problema com o nome do produto.

Você pode contribuir da mesma forma: compartilhe o texto original, a tradução atual, a correção sugerida e por que ela é importante. Inclua um link para o documento ou uma captura de tela, se for útil. Você não precisa diagnosticar a causa nem escrever um prompt antes de relatar o problema.

## Validação antes de adotar uma regra

Use as mesmas amostras de origem, revisão do tradutor, provedor/modelo e configurações de geração nas execuções de referência e candidata, alterando apenas a instrução proposta. Registre a alteração real do prompt e os resultados; repita os exemplos quando necessário para distinguir um efeito consistente da variabilidade dos resultados. Inclua a falha relatada, contextos contrastantes e exemplos que já são traduzidos corretamente.

| Amostra | Origem/contexto | Resultado de referência | Resultado candidato | Avaliação do revisor |
| --- | --- | --- | --- | --- |
| Falha relatada | A coletar | Não executado | Não executado | Pendente |
| Contraexemplo | A coletar | Não executado | Não executado | Pendente |
| Exemplo não afetado | A coletar | Não executado | Não executado | Pendente |

Verifique os invariantes estruturais separadamente das avaliações linguísticas. Um teste bem-sucedido de carregamento do prompt não é uma avaliação de qualidade, e uma única frase exata esperada não é a única tradução válida. Se faltarem contexto, execuções do modelo ou revisão linguística, mantenha a proposta pendente em vez de afirmar que o problema foi corrigido.