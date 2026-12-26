# Traduire, modifier et relire un petit projet

Commencez avec deux courts fichiers Markdown et une langue cible. Vous verrez où les traductions sont écrites, ce qui se passe lorsque la source change et comment vérifier le résultat.

## Résultats enregistrés

L’exemple a été exécuté le 19 septembre 2026 avec Co-op Translator 0.21.0 et Azure OpenAI (`gpt-5-mini`). Les commandes CLI sans modification ont été appelées via Click, `CliRunner` à l’aide du wheel construit et des dépendances Python existantes.

| Étape | Résultat |
| --- | --- |
| Aperçu | Code de sortie 0 ; aucune traduction par modèle demandée |
| Traduction initiale | Code de sortie 0 ; 27,36 secondes |
| Relecture initiale | Code de sortie 0 |
| Modifier README et relire | Code de sortie 1 ; traduction obsolète détectée |
| Mettre à jour la traduction | Code de sortie 0 ; 22,17 secondes |
| Relecture après la mise à jour | Code de sortie 0 ; aucune erreur ni aucun avertissement |
| Guide inchangé | Octets identiques avant et après la mise à jour de README |
| Relancer | Code de sortie 0 ; hachages identiques pour tous les fichiers de traduction |

Il s’agit de mesures issues d’exécutions individuelles, et non de garanties de performance. Le temps de configuration est exclu ; la facturation du fournisseur n’a pas été mesurée. Une exécution sans modification peut tout de même effectuer une vérification de l’état du fournisseur.

Examinez la [traduction initiale](../../../docs/assets/demo/before.txt), [traduction mise à jour](../../../docs/assets/demo/after.txt), [différence complète des traductions](../../../docs/assets/demo/update.diff), [relecture de la traduction obsolète](../../../docs/assets/demo/review-stale.txt), [relecture finale](../../../docs/assets/demo/review-after.txt), ainsi que les [détails de l’exécution](../../../docs/assets/demo/results.json). Une traduction intégrale du fichier peut modifier d’autres formulations, comme le montre la différence enregistrée. Les deux artefacts textuels conservent l’avertissement généré.

La relecture humaine reste importante : la mise à jour enregistrée utilise `[사용 가이드](guide.md)을`; la particule coréenne devrait être `[사용 가이드](guide.md)를`. Les artefacts textuels conservent cette sortie telle quelle au lieu de présenter une traduction modifiée comme une sortie du modèle. La relecture structurelle réussit malgré ce problème de formulation.

## 1. Préparer un petit dossier

Utilisez Python 3.11–3.14 et la [configuration de l’environnement virtuel](configuration.md#local-runtime-setup). L’épinglage ci-dessous reproduit l’exemple enregistré avec la version 0.21.0 ; ce n’est pas la version recommandée pour un nouveau projet. Pour une nouvelle configuration, suivez le guide de configuration. [Flux de travail des agents](agents.md) nécessitent la version 0.22.0 ou ultérieure.

Pour reproduire cet exemple, installez la version enregistrée :

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Téléchargez [README.txt](../../../docs/assets/demo/README.txt) et [guide.txt](../../../docs/assets/demo/guide.txt) dans ce dossier, en les enregistrant sous les noms `README.md` et `guide.md`. Ce sont de petits documents fictifs pour le projet ; aucune installation d’application n’est nécessaire.

Le README contient un bloc de code et un lien vers `guide.md`. Sa dernière phrase est :

```text
Notes are saved locally.
```

Ne conservez que ces deux documents source dans ce dossier. Toutes les commandes suivantes s’exécutent dans `translation-demo` et fonctionnent dans Bash et PowerShell.

## 2. Prévisualiser sans identifiants

```bash
translate -l "ko" -md --dry-run
```

L’aperçu estime le travail de traduction sans appeler de modèle ni écrire de traductions. Les estimations de jetons ne constituent pas un devis de facturation. La première exécution devrait identifier les deux fichiers Markdown comme du nouveau travail.

## 3. Choisir un fournisseur et traduire

Configurez un fournisseur à l’aide du [guide de configuration](configuration.md): Azure OpenAI, OpenAI ou Anthropic. La traduction de texte avec OpenAI et Anthropic ne nécessite pas de compte Azure. Les services d’image ne sont pas nécessaires pour cet exemple.

Si vous utilisez un fichier local `.env` , ajoutez `.env` au fichier `.gitignore`de ce dossier. Les appels de traduction utilisent le compte de votre fournisseur et peuvent entraîner des frais.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Ouvrez `translations/ko/README.md` et `translations/ko/guide.md`. Vérifiez la formulation coréenne, le bloc de code et le lien du README traduit vers le guide traduit. La formulation de la sortie varie selon le modèle.

`co-op-review` vérifie l’actualité, la structure et les liens locaux. Un résultat positif ne certifie pas l’exactitude linguistique. Résolvez les erreurs signalées avant de continuer.

Enregistrez la base de référence réussie avec Git ((configurez d’abord votre identité Git si nécessaire) :):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Modifier la source

Dans `README.md`, remplacez `Notes are saved locally.` par :

```text
Notes are saved locally as Markdown files.
```

Laissez `guide.md` inchangé. Ensuite, exécutez :

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

La relecture devrait signaler que la traduction du README est obsolète et échouer. C’est l’état intermédiaire attendu. L’aperçu devrait identifier du travail à effectuer pour le README modifié.

## 5. Mettre à jour et examiner la différence

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Examinez la différence réelle : par défaut, la CLI retraduit le fichier modifié, le modèle peut donc aussi réviser d’autres formulations dans ce fichier. Le guide inchangé ne devrait présenter aucune différence. La relecture ne devrait plus signaler que le README est obsolète ; examinez tout autre résultat au lieu de l’ignorer.

La préservation au niveau des blocs des modifications Markdown apportées manuellement nécessite un fournisseur d’état de traduction facultatif dans l’ [API Python](api.md). Ces commandes CLI ne l’activent pas.

## 6. Relancer sans modification

Validez la source et la traduction mises à jour :

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Avec des traductions à jour et une configuration inchangée, le traducteur ignore les fichiers. La dernière commande Git ne devrait afficher aucune différence et devrait réussir.

## Étapes suivantes

- [Traduire uniquement un README et ouvrir une pull request](github-actions.md#your-first-readme-translation-pr).
- [Choisir entre la CLI, l’API Python ou MCP](workflows.md).
- [Signaler un problème de traduction sans coder](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).