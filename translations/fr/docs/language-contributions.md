# Contribuer à l’amélioration des langues

Vos connaissances linguistiques peuvent contribuer à améliorer Co-op Translator. Commencez par un exemple, une correction suggérée et une explication à l’aide du [formulaire de commentaires sur la traduction](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Vous n’avez pas besoin d’écrire du code ni de payer pour une exécution du modèle.

## D’un signalement à une amélioration partagée

1. Une personne contributrice fournit un extrait source, sa traduction et son contexte.
2. Une personne chargée de la révision linguistique vérifie le sens, le naturel de la formulation et si la suggestion dépend d’une région ou d’un cours particulier.
3. Une personne chargée de la maintenance décide si la correction doit être intégrée au cours source, à une instruction linguistique partagée, à la configuration terminologique ou au code de traduction.
4. Pour une règle partagée, la personne chargée de la maintenance compare les résultats avant et après la modification sur l’exemple signalé et sur des exemples sans rapport. Les personnes contributrices peuvent examiner ces résultats sans exécuter l’outil elles-mêmes.
5. La PR qui en résulte renvoie au signalement et crédite les personnes qui ont fourni des exemples et effectué la révision. Le déploiement ou la régénération dans les dépôts qui consomment ces ressources est une étape distincte.

Un signalement ne modifie pas automatiquement les prompts et ne régénère pas les traductions des cours. Les corrections propres à un cours doivent rester liées au dépôt de ce cours. Ne partez pas du principe qu’une modification manuelle sera conservée lors d’une traduction ultérieure ; vérifiez le comportement dans le processus concerné.

## Exemple existant : liens Markdown en japonais

Le [fichier d’instructions en japonais](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) demande au modèle de traduire le texte des liens tout en préservant la syntaxe Markdown et la destination du lien. Par exemple, un lien écrit sous la forme `[text](../../../docs/URL)` ne doit pas devenir `「text」（URL）`.

Il s’agit d’un exemple ciblé de règle linguistique étayée par une illustration d’un résultat correct et d’un résultat incorrect. Cela ne prouve pas que les instructions du prompt suffisent à garantir la validité du Markdown.

Le [constructeur de prompts Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) charge les instructions `templates/language/<language_code>.md` à partir d’un code de langue mis en minuscules et débarrassé des espaces superflus. Si aucun fichier n’existe, il utilise les instructions communes. Cela décrit le chemin des prompts Markdown ; ne partez pas du principe que les instructions sont les mêmes pour les images ou d’autres voies de traduction.

Les [tests des prompts](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) vérifient que les instructions en japonais sont incluses. Cela valide l’assemblage du prompt, pas la qualité de la traduction.

## Que doit contenir une règle linguistique ?

Proposez une correction ciblée et reproductible, accompagnée d’un exemple source, du comportement attendu et d’un contre-exemple auquel la règle ne doit pas s’appliquer. Préservez le sens, les espaces réservés, le code, les URL et la structure du document. Évitez de transformer la préférence stylistique d’une personne ou la terminologie d’un seul cours en règle universelle.

L’implémentation actuelle du [glossaire](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) protège certains termes contre la traduction. Il ne s’agit pas d’un dictionnaire terminologique source-cible. Discutez de tout nouveau comportement terminologique avant de le promettre aux personnes contributrices.

## Exemple communautaire : un signalement concernant un nom de produit en japonais

Dans le [signalement #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 a relevé une traduction japonaise qui avait modifié le nom du produit `Co-op Translator` en `Co-op 翻訳`. Le signalement incluait un lien vers le document concerné et une capture d’écran, ce qui permettait de repérer facilement le problème.

La personne contributrice a également fourni un lien vers une [PR liée au cours](https://github.com/microsoft/AZD-for-beginners/pull/109). Dans la discussion de l’issue, la personne chargée de la maintenance a reconnu le signalement et proposé d’examiner pourquoi le nom avait été modifié, notamment en étudiant la protection terminologique, le comportement du glossaire et le chemin de traduction.

Cela montre comment un petit signalement peut contribuer à une enquête allant au-delà d’une correction de formulation isolée. Il ne s’agit pas d’un résultat vérifié avant/après ni d’une preuve que les instructions japonaises relatives aux liens Markdown ci-dessus ont corrigé ce problème de nom de produit.

Vous pouvez contribuer de la même manière : partagez le texte original, la traduction actuelle, la correction suggérée et les raisons de son importance. Ajoutez un lien vers le document ou une capture d’écran si cela peut aider. Vous n’avez pas besoin de diagnostiquer la cause ni de rédiger un prompt avant de faire le signalement.

## Validation avant l’adoption d’une règle

Utilisez les mêmes exemples sources, la même révision du traducteur et le même fournisseur/de modèle et les mêmes paramètres de génération pour les exécutions de référence et candidates ; ne modifiez que l’instruction proposée. Consignez la modification réelle du prompt et les résultats ; répétez les exemples si nécessaire pour distinguer un effet constant de la variabilité des résultats. Incluez l’échec signalé, des contextes contrastés et des exemples déjà correctement traduits.

| Échantillon | Source/contexte | Résultat de référence | Résultat candidat | Évaluation de la personne chargée de la révision |
| --- | --- | --- | --- | --- |
| Échec signalé | À recueillir | Non exécuté | Non exécuté | En attente |
| Contre-exemple | À recueillir | Non exécuté | Non exécuté | En attente |
| Exemple non affecté | À recueillir | Non exécuté | Non exécuté | En attente |

Vérifiez les invariants structurels séparément des évaluations linguistiques. Un test de chargement réussi du prompt ne constitue pas une évaluation de la qualité, et une seule phrase attendue exactement n’est pas l’unique traduction valable. Si le contexte, les exécutions du modèle ou la révision linguistique font défaut, laissez la proposition en attente au lieu d’affirmer que le problème est résolu.