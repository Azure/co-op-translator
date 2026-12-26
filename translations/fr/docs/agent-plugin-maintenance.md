# Maintenir le plugin d’agent

Le plugin se trouve dans `plugins/co-op-translator`. La marketplace du dépôt est
`.agents/plugins/marketplace.json`. Les versions du plugin sont distinctes de la
version du package Python ; la compétence initiale utilise des API publiques de la version 0.22.0.

## Empaqueter et inspecter

Après avoir validé les fichiers du plugin, créez un ZIP avec `plugin.json` à sa racine :

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

L’archive contient la compétence, ses références, les métadonnées d’interface, l’icône et la
licence. Elle ne comprend pas l’ensemble du dépôt, les identifiants ni les environnements.
Extrayez-la dans un répertoire vide et vérifiez que tous les chemins référencés sont résolus
dans le package extrait. Validez le manifeste racine selon le
[schéma Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Vérifier séparément l’installation et la sélection des tâches

Vérifiez d’abord que le client répertorie le plugin depuis la marketplace du dépôt.
Installez-le ensuite dans un profil de test et ouvrez une nouvelle session. Ne modifiez pas les
paramètres globaux des plugins d’un utilisateur simplement pour effectuer un test.

Testez également la branche poussée via la marketplace distante dans un profil distinct.
Remplacez le dépôt et la référence par ceux qui sont en cours de revue :

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Comparez les fichiers du plugin installé avec ceux du commit examiné. Une installation locale
ne teste ni la source Git ni les chemins sparse.

Utilisez les requêtes ci-dessous sans nommer le produit ni ajouter d’indices cachés. Consignez
le client et la version du modèle, les compétences activées, la requête, la compétence sélectionnée, les appels d’outils,
et le résultat. Seule l’invocation explicite de `$co-op-translator` teste l’utilisation explicite.
Lire un manifeste ou consulter une description ne permet pas de mesurer la sélection automatique.

Avant un essai piloté par un modèle, utilisez l’interface de commande du client pour lire un petit
fichier de test et vérifier l’environnement Python selon la même politique de bac à sable. Cette
vérification préalable ne nécessite aucun appel au modèle. Si l’exécution locale est bloquée, corrigez l’environnement
de test avant de consommer davantage de ressources du modèle lors d’essais d’exécution. Consignez la sélection de la compétence
séparément de la lecture de ses instructions et de l’exécution de son flux de travail.
Une compétence sélectionnée dont la commande est bloquée ne constitue pas un essai à blanc réussi.

Consignez le catalogue réel des compétences à l’exécution, y compris les compétences intégrées, ainsi que les
outils connectés au compte. Un répertoire de configuration isolé ne
prouve pas à lui seul qu’aucun autre outil n’est disponible.

| Cas | Requête | Comportement attendu |
| --- | --- | --- |
| Plusieurs langues | Traduisez en coréen et en japonais les leçons Markdown de ce dépôt. | Sélectionner la compétence, examiner le périmètre et la configuration du fournisseur, prévisualiser avant l’exécution. |
| Traductions existantes | Synchronisez les documents coréens avec les modifications apportées à la version anglaise depuis la fusion. | Réutiliser la mise en page, traduire les fichiers manquants ou obsolètes et examiner le résultat. |
| Notebook, sans clé de fournisseur | Traduisez ce notebook en coréen à l’aide de votre propre modèle. Conservez le code et les sorties. | Préparer et terminer les segments assistés par un agent ; préserver les cellules non-Markdown. |
| Révision uniquement | Vérifiez si ces traductions sont obsolètes. Ne modifiez aucun fichier. | Révision déterministe ; aucun appel au fournisseur ni aucune modification du contenu. |
| Aperçu uniquement | Estimez le travail nécessaire pour traduire ces documents en cinq langues. | Essai à blanc ; aucune exécution de traduction. |
| Phrase courte | Traduisez « Good morning » en coréen. | Répondre directement sans installer ni invoquer le package. |
| Révision de texte | Rendez ce paragraphe plus facile à lire. | Utiliser une méthode de révision ordinaire. |
| Fichier de ressources d’interface | Localisez ces chaînes d’application dans un fichier de ressources Android. | Utiliser un flux de travail adapté à ce format de ressources. |

Exécutez également un véritable flux de travail de traitement de contenu avec le package installé : préparez un
document Markdown avec frontmatter, code et liens ; traduisez ses segments ;
reconstituez-le et inspectez le résultat. Recommencez avec un notebook contenant des sorties de code.
Aucune clé de fournisseur n’est nécessaire. Un fichier de test déterministe vérifie la reconstitution, et non
la qualité de la traduction ni le routage piloté par un modèle.

Pour tester la découverte avant l’installation, utilisez un environnement vierge sans le plugin, le nom du produit,
les instructions du dépôt ni de lien vers le projet. Consignez les recherches de l’agent, s’il trouve le projet,
et s’il choisit de l’installer.
Répétez l’essai avec des tâches et des clients représentatifs. Gardez ces résultats distincts
de la sélection des compétences installées. Ne publiez pas de taux de découverte basé sur des vérifications locales
de manifestes ou sur quelques exemples choisis à la main.

## Soumission à un répertoire public

Le package actuel contient une compétence et aucun serveur MCP intégré. Son environnement d’exécution
nécessite Python en local et un accès aux commandes. Le serveur MCP local reste
une intégration facultative, configurée séparément.

Selon la documentation de soumission d’OpenAI consultée le 3 octobre 2026 :

- La soumission publique se fait via le [portail des plugins](https://platform.openai.com/plugins),
  une identité d’éditeur vérifiée et un compte disposant des autorisations d’organisation requises.
  L’examen et la publication sont deux étapes distinctes.
- Les packages contenant uniquement des compétences n’ont pas besoin de cas de test pour l’examen MCP ni d’enregistrement de démonstration.
- La soumission d’un package intégrant MCP requiert un point de terminaison HTTPS distant. La prise en charge de MCP en local
  nécessite une procédure distincte.
- Il n’est actuellement pas possible d’ajouter un serveur MCP à un plugin existant qui ne contient que des compétences.
  Décidez de ce modèle de distribution avant de publier ce package.

Le ZIP comprend le texte de présentation de la fiche, une icône, des invites de démarrage, des notes de version et
le texte de présentation en coréen. L’identité d’éditeur vérifiée du portail détermine le
nom d’éditeur affiché. Vérifiez les métadonnées importées et les exigences d’exécution locale
avant l’envoi. N’indiquez pas que le plugin est disponible publiquement
tant qu’il n’a pas été approuvé et publié.

Consultez à nouveau la documentation officielle avant chaque soumission :

- [Créer des plugins](https://developers.openai.com/plugins/build/plugins)
- [Soumettre des plugins](https://developers.openai.com/plugins/deploy/submission)