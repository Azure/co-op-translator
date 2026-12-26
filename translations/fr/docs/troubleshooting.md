# Dépannage

Utilisez cette page lorsqu’une exécution de traduction réussit de manière inattendue, échoue pendant la configuration ou produit un résultat à vérifier.

## Pour commencer

1. Commencez par exécuter une commande ciblée, par exemple `translate -l "ko" -md`.
2. Ajoutez `-d` pour obtenir les journaux de débogage dans la console.
3. Ajoutez `-s` pour enregistrer les journaux de débogage dans `<root-dir>/logs/`.
4. Exécutez `co-op-review` après la traduction pour vérifier l’actualité, la structure et les liens locaux.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Erreurs de configuration

### Aucun fournisseur de modèle de langage

Erreur :

```text
No language model configuration found.
```

Correctif :

- Configurez Azure OpenAI, OpenAI ou Anthropic.
- Vérifiez que les variables sont définies dans l’environnement où la commande est exécutée.
- Pour une utilisation locale, placez-les dans `.env` à la racine du projet.

Consultez [Configuration](configuration.md).

### Avertissement concernant l’abandon de l’analyse d’images

Cet avertissement signifie que la traduction des images utilise Azure Vision Image Analysis 4.0. Microsoft cessera de le prendre en charge le 25 septembre 2028. Les appels existants resteront possibles jusqu’à cette date. [Choisissez un remplacement](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) dans votre environnement local et vos workflows CI.

### Identifiants du fournisseur d’images manquants

- Pour Document Intelligence Read, définissez `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` et `AZURE_AI_SERVICE_ENDPOINT`.
- Pour le fournisseur GPT-6.1 Terra par défaut, vérifiez les identifiants Azure OpenAI et le déploiement. Si le déploiement est introuvable, vérifiez `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` sur la ressource configurée.
- Pour traduire uniquement le texte, utilisez `-md`, `-nb` ou les deux.

### Clé ou point de terminaison non valide

Les symptômes peuvent inclure `401`, des erreurs d’autorisation expurgées ou des erreurs d’accès au point de terminaison.

Correctif :

- Vérifiez que la clé appartient à la même ressource Azure que le point de terminaison.
- Vérifiez que la ressource prend en charge le fournisseur d’images sélectionné lorsque vous utilisez `-img`.
- Vérifiez que le nom du déploiement Azure OpenAI et la version de l’API correspondent à votre déploiement.
- Exécutez avec les journaux de débogage : `translate -l "ko" -md -d -s`.

## Aucun fichier n’a été traduit

Causes fréquentes :

- Les options sélectionnées ne correspondent pas à vos fichiers.
- Des fichiers déjà traduits sont présents.
- Les fichiers sources se trouvent dans des répertoires exclus.
- La commande est exécutée depuis la mauvaise racine de projet.

Vérifications :

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Utilisez `--root-dir` lorsque la commande est exécutée en dehors de la racine du projet.

## Comportement inattendu des liens

La réécriture des liens dépend des types de contenu sélectionnés :

- `-nb` inclus : les liens des notebooks peuvent pointer vers les notebooks traduits.
- `-nb` exclu : les liens des notebooks peuvent continuer à pointer vers les notebooks sources.
- `-img` inclus : les liens des images peuvent pointer vers les images traduites.
- `-img` exclu : les liens des images peuvent continuer à pointer vers les images sources.

Effectuez une traduction complète du contenu lorsque tous les liens internes doivent privilégier les versions traduites :

```bash
translate -l "ko" -md -nb -img
```

Vérifiez les liens après la traduction :

```bash
co-op-review -l "ko"
```

## Problèmes de rendu Markdown

Si le rendu du Markdown traduit est incorrect :

- Vérifiez que les métadonnées d’en-tête commencent et se terminent par `---`.
- Vérifiez que le nombre de délimiteurs de blocs de code est identique dans les fichiers source et traduits.
- Exécutez `co-op-review` pour détecter les problèmes de structure courants.
- Retraduisez le fichier concerné si le résultat est corrompu.

```bash
co-op-review -l "ko" --format github
```

## L’action GitHub s’est exécutée, mais aucune demande de fusion n’a été créée

Si `peter-evans/create-pull-request` indique que la branche n’a pas de commits en avance sur la branche de base, le workflow n’a trouvé aucun fichier à valider.

Causes probables :

- L’exécution de la traduction n’a produit aucune modification.
- `.gitignore` exclut `translations/`, `translated_images/`, ou les notebooks traduits.
- `add-paths` ne correspond pas aux répertoires de sortie générés.
- L’étape de traduction s’est terminée prématurément.

Correctifs :

1. Vérifiez que les fichiers générés existent dans `translations/` ou `translated_images/`.
2. Vérifiez que `.gitignore` n’ignore pas les sorties générées.
3. Utilisez des `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Ajoutez temporairement des options de débogage à la commande de traduction :

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Vérifiez que les autorisations du workflow incluent :

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Qualité de la traduction

Les traductions automatiques peuvent nécessiter une vérification humaine. Utilisez `evaluate` uniquement si vous souhaitez un score de qualité expérimental et des workflows de correction des passages peu fiables.

!!! avertissement « Expérimental »
    `evaluate` peut utiliser des vérifications fondées sur des règles et sur des LLM, et son modèle de notation ainsi que son comportement concernant les métadonnées peuvent changer. Évitez de l’inclure dans les contrôles CI obligatoires, sauf si votre workflow est prêt à gérer ces changements.

Pour des vérifications CI déterministes, utilisez `co-op-review` à la place.