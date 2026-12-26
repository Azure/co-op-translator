# Utiliser Co-op Translator avec un agent IA

Traduisez la documentation d’un dépôt, puis maintenez-la à jour au fil des modifications de la source.
La compétence Co-op Translator indique à un agent comment examiner la portée, prévisualiser
le travail, effectuer la traduction et vérifier le résultat.

## Quand l’utiliser

| Demande | Utiliser Co-op Translator ? |
| --- | --- |
| Traduire des leçons Markdown liées dans plusieurs langues | Oui : préservez la structure du dépôt et relisez le résultat. |
| Actualiser les traductions existantes après une fusion | Oui : détectez les fichiers manquants ou obsolètes et ignorez les traductions inchangées. |
| Traduire un notebook tout en conservant les cellules de code et les sorties | Oui : utilisez l’API de contenu assistée par un agent ou un fournisseur configuré. |
| Vérifier l’actualité des traductions sans faire appel à un modèle | Oui : effectuez une vérification déterministe. |
| Traduire une courte phrase dans une conversation | En général, aucun outil n’est nécessaire. |
| Localiser les chaînes de l’interface d’une application dans des bundles de ressources | Utilisez un flux de travail adapté à ce format de ressources. |

Il n’existe pas de seuil fixe de taille des documents. Les principaux indicateurs sont la présence de plusieurs
fichiers ou langues, de liens et de code à préserver lors de la traduction, ainsi que des mises à jour
récurrentes. Même un petit dépôt peut tirer parti de la synchronisation.

## Installer la compétence

Le package se trouve dans
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Il contient un manifeste de plugin portable et une compétence. Il nécessite un agent ayant
accès aux fichiers locaux et aux commandes. Il n’inclut ni Python, ni identifiants de modèle, ni
serveur MCP.

### Plugin Codex

Depuis un clone contenant le plugin, enregistrez sa place de marché et installez-le :

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Une fois le package disponible sur la branche par défaut en amont, une installation distante
peut utiliser :

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Les chemins sparse limitent le clone à la place de marché et aux fichiers du plugin. Ajoutez
`--ref <branch-or-tag>` lorsque vous testez un package avant qu’il n’atteigne la branche par défaut.
branche.

Ouvrez une nouvelle session d’agent après l’installation. Dans un client de bureau compatible,
la place de marché du dépôt donne également accès au plugin dans le navigateur de plugins.
Si les modifications n’apparaissent pas, rechargez le client comme indiqué dans sa documentation sur les plugins.

### Autres clients prenant en charge Agent Skills

Copiez l’intégralité du répertoire `plugins/co-op-translator/skills/co-op-translator` dans un emplacement de compétences pris en charge par votre client. Conservez
avec `references/` et
`SKILL.md`. Suivez les instructions d’installation du client ; placer une compétence
quelque part dans un dépôt ne garantit pas que le client la chargera.

Pour les clients qui utilisent MCP, le serveur [MCP](mcp.md) existant fournit les mêmes
API de traduction. Configurez-le séparément si vous préférez effectuer des appels d’outils plutôt que d’utiliser des commandes Python locales.
commandes Python locales.

## Demander à l’agent de traduire

Pour une première utilisation explicite avec le plugin Codex :

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex préfixe les compétences de plugin par `plugin-name:skill-name`. Si vous avez plutôt copié la compétence
autonome, son nom est `co-op-translator`. Utilisez le nom indiqué dans le sélecteur de compétences de
votre client.

Essayez ensuite une demande sans mentionner le nom du produit :

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

La compétence autorise l’invocation implicite. Sa sélection dépend de l’hôte, de la demande
et des autres compétences disponibles. L’installation rend la compétence disponible ;
elle ne garantit pas sa sélection pour chaque demande de traduction.

## Choisir qui effectue les appels au modèle

| Mode | Fonctionnement | Identifiants |
| --- | --- | --- |
| Traitement par lot du dépôt | Co-op Translator détecte les fichiers, appelle un fournisseur, écrit les traductions et les métadonnées d’actualisation. | [Azure OpenAI, OpenAI ou Anthropic](configuration.md) |
| Contenu assisté par un agent | L’agent hôte traduit des blocs Markdown ou de notebook préparés ; Co-op Translator reconstitue le contenu. | Aucune clé LLM Co-op Translator distincte |
| Vérification ou exécution à blanc | Co-op Translator vérifie les fichiers locaux ou estime le travail à effectuer. | Aucun identifiant de fournisseur |

Un abonnement à un agent ne fournit pas les identifiants de fournisseur nécessaires aux traitements par lot du
dépôt. Le contenu assisté par un agent ne crée pas de métadonnées de synchronisation du dépôt.
La traduction assistée par un agent consomme tout de même l’utilisation du modèle de l’agent hôte.
Les traitements par lot du dépôt utilisent la facturation et le quota du fournisseur configuré. Les vérifications et
les exécutions à blanc ne font aucun appel à un modèle de traduction, mais demander à un agent de les effectuer
consomme tout de même son quota.
La traduction du texte dans les images utilise le [fournisseur d’images configuré](configuration.md#azure-ai-vision). Consultez les [exemples d’API](api.md) et [MCP](mcp.md) pour connaître les contrats exacts.

La synchronisation normale retraduit les fichiers obsolètes et peut remplacer des formulations humaines approuvées. Relisez le diff. Les intégrations qui préservent les modifications approuvées peuvent utiliser le
fournisseur d’état de traduction facultatif
Pour rendre le flux de travail visible dans un dépôt qui l’utilise [Si votre dépôt utilise déjà Co-op Translator, ajoutez une brève instruction aux consignes destinées à l’agent que votre client lit effectivement. Par exemple :](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Rendre le flux de travail visible dans un dépôt qui l’utilise

Si votre dépôt utilise déjà Co-op Translator, ajoutez une brève instruction aux consignes destinées à l’agent que votre client lit effectivement. Par exemple :
voici un exemple :

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Il s’agit d’une indication de routage propre à ce dépôt. Elle n’installe pas le package et
n’enregistre pas la compétence à l’échelle globale.

## Découverte avant l’installation

Il s’agit d’étapes distinctes :

1. **Trouver le projet.** Une documentation consultable, les métadonnées du package, les liens depuis les dépôts qui l’utilisent
   et une fiche publiée dans un répertoire permettent aux agents de découvrir Co-op Translator.
   et une fiche publiée dans un répertoire permettent aux agents de découvrir Co-op Translator.
2. **Installer ou activer l’intégration.** Un utilisateur ou un agent charge la compétence par l’intermédiaire
   d’une méthode d’installation prise en charge.
3. **La sélectionner pour une tâche.** L’hôte voit sa description et peut la choisir pour
   une demande correspondante.

Une simple modification du README ne peut pas faire découvrir et installer un outil par tous les agents. La
place de marché du dépôt est un canal de distribution, pas une fiche publique dans un répertoire.
La publication dans un répertoire public nécessite une soumission et un examen distincts. Consultez la page
[maintenance du plugin](agent-plugin-maintenance.md) pour connaître les étapes de création du package et de validation.