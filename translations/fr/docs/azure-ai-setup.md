# Configuration d’Azure AI

Utilisez ce guide pour configurer Azure OpenAI afin de traduire du texte et des images, ou pour ajouter un service OCR distinct.

## Migrer depuis Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 sera retiré le 25 septembre 2028"
    Microsoft a [déprécié Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Les requêtes échoueront après son retrait. Pour conserver temporairement ce fournisseur, définissez explicitement `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` et conservez les identifiants Azure AI Service.

À partir de la version 0.25.0, si le fournisseur n’est pas défini ou est vide, **GPT-6.1 Terra sur Azure OpenAI**. est sélectionné. L’image complète est alors envoyée à la ressource Azure OpenAI configurée, même si des clés OCR distinctes sont présentes. Vérifiez vos exigences en matière de traitement des données et votre déploiement avant la mise à niveau. Cela concerne `translate -img`, les exécutions sans indicateur de type de contenu et les workflows d’API qui traduisent des images. Les exécutions portant uniquement sur du texte ne sont pas concernées.

Choisissez l’une de ces options dans le fichier `.env` de votre projet ou dans l’étape de traduction `env` de GitHub Actions.

| Fournisseur | Définir `CO_OP_TRANSLATOR_VISION_PROVIDER` sur | Points à vérifier |
| --- | --- | --- |
| [GPT-6.1 Terra sur Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (par défaut) | Configurez votre déploiement Terra. Aucune clé ni aucun point de terminaison OCR distinct n’est nécessaire. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Conservez votre modèle de texte. Vérifiez que la ressource associée à `AZURE_AI_SERVICE_ENDPOINT` prend en charge Read et que la clé appartient à cette ressource. |


Le [guide de migration OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) de Microsoft présente Document Intelligence comme une solution de remplacement. Testez le nouveau fournisseur avec une nouvelle image avant de basculer l’ensemble d’un workflow. Les traductions existantes peuvent être réutilisées depuis le cache.

## Prérequis

- Un abonnement Azure.
- L’autorisation de créer ou d’utiliser des ressources Azure AI et des déploiements de modèles.
- L’accès aux ressources Azure nécessaires au fournisseur de votre choix.

## Créer un projet Azure AI

1. Ouvrez [Azure AI Foundry](https://ai.azure.com).
2. Créez ou sélectionnez un projet.
3. Créez ou sélectionnez un hub AI pour le projet.
4. Après la création, ouvrez la vue d’ensemble du projet.

## Déployer un modèle Azure OpenAI

1. Dans le projet, ouvrez **Models + endpoints**.
2. Sélectionnez **Deploy model**.
3. Choisissez `gpt-6.1-terra` pour le workflow d’images par défaut, ou le modèle de texte de votre choix.
4. Déployez le modèle.
5. Notez le point de terminaison, le nom du déploiement, le nom du modèle, la clé API et la version de l’API.

!!! note
    La version de l’API Azure OpenAI est distincte de la version du modèle affichée dans Azure AI Foundry. Choisissez une version d’API prise en charge par votre déploiement.

## Traduire des images avec Azure OpenAI

Lorsque `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, les images utilisent votre déploiement de chat. Avec un autre modèle de texte, les images utilisent par défaut le déploiement nommé `gpt-6.1-terra` sur la même ressource Azure. Définissez `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pour remplacer l’un ou l’autre nom. Pour les jeux d’identifiants numérotés, utilisez le suffixe correspondant, par exemple `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Ce paramètre ne modifie jamais la traduction de texte. Co-op Translator ne provisionne pas les déploiements et ne change pas automatiquement de fournisseur.

Utilisez un déploiement qui prend en charge les images en entrée, les réponses au format JSON object et un niveau de raisonnement faible sur le point de terminaison Azure OpenAI v1 Chat Completions. L’exemple suivant utilise GPT-6.1 Terra. Remplacez le nom du déploiement par celui que vous avez choisi dans Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Exécutez `translate -l ko -img --root-dir ./sample-images --concurrency 1` sur un petit dossier contenant de nouvelles images. Les traductions existantes sont mises en cache par source ; changer uniquement de fournisseur ne les actualise donc pas.

- Ce mode envoie la première image complète à votre déploiement Azure OpenAI configuré. Vous pouvez ignorer la configuration OCR distincte et omettre `AZURE_AI_SERVICE_*`. Conservez la version de l’API pour la configuration Azure OpenAI standard et la vérification de l’état.
- Après les vérifications au démarrage, y compris un test sur une petite image, une requête par image et par langue cible renvoie le texte source, sa traduction et les rectangles. Le recours à un jeu d’identifiants numéroté peut ajouter des requêtes. Chaque déploiement doit prendre en charge les mêmes fonctionnalités.
- Le moteur de rendu laisse inchangé le texte qui n’a pas été modifié. Les rectangles manquants, invalides ou fusionnés, ainsi que les réponses incomplètes, entraînent l’échec du traitement de l’image avant l’enregistrement. Une liste explicitement vide conserve l’original.
- Vérifiez les résultats avant leur publication. Les petits libellés, le texte pivoté, les phrases renvoyées à la ligne et les icônes proches peuvent être mal placés, même si les mots sont corrects.

## Configurer un OCR d’image distinct

La traduction d’images extrait le texte et les polygones en pixels, traduit le texte, puis restitue les lignes traduites dans l’image source. L’image entière n’est pas régénérée.

Pour utiliser un OCR distinct facultatif, utilisez **Document Intelligence Read** avec la version d’API `2024-11-30`. Utilisez une ressource Document Intelligence ou une ressource Foundry/Azure AI Services prenant en charge cette API. Sélectionnez-la avec `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Les identifiants OCR utilisent les mêmes variables `AZURE_AI_SERVICE_*` ci-dessous, y compris les jeux de repli numérotés.

Les images PNG, JPEG et WebP sources sont converties au format PNG pour l’OCR sans modifier la grille de pixels du moteur de rendu. Comme avec le moteur de rendu existant, seule la première image d’une image animée est traduite.

La sélection de Document Intelligence vérifie directement la connectivité à Read.

Dans votre projet Azure AI, trouvez la clé et le point de terminaison Azure AI Services.

![Trouver les informations Azure AI Service](../../../docs/assets/find-azure-ai-info.png)

Notez :

- le point de terminaison Azure AI Service
- la clé API Azure AI Service

## Variables d’environnement

Ajoutez les identifiants à votre fichier `.env` ou aux secrets de CI.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Le modèle de texte reste configurable : Terra n’est qu’un exemple, et non une exigence codée en dur. Pour utiliser Luna, définissez les variables du modèle et du déploiement sur votre déploiement Luna disponible. Le déploiement sélectionné doit prendre en charge une sortie de traduction structurée et produire une sortie par ligne OCR.

Vous pouvez aussi conserver `azure_openai` sélectionné et configurer les mêmes identifiants `AZURE_AI_SERVICE_*` comme solution de repli. Si Azure OpenAI renvoie une réponse d’image invalide ou tronquée, Co-op Translator ne réessaie que pour cette image et cette langue avec Document Intelligence Read, puis traduit les lignes extraites par petits lots. Sans identifiants OCR, l’erreur de la réponse d’origine est signalée.

Commencez par une petite traduction d’images uniquement :

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Les images en échec sont signalées comme telles et entraînent un code de sortie CLI non nul indiquant un échec partiel. Elles ne sont pas remplacées par des copies de l’original qui semblent avoir été traitées avec succès, et seront réessayées lors de l’exécution suivante. Les images traitées avec succès mais sans texte reconnu peuvent tout de même conserver l’original. Les métadonnées d’image créées avant l’enregistrement explicite de l’état de réussite sont retraitées une fois, car les anciennes métadonnées peuvent correspondre à un repli ayant échoué vers l’image d’origine.

Co-op Translator prend également en charge des jeux d’identifiants de repli facultatifs. Dupliquez un jeu complet de variables du fournisseur en utilisant des suffixes tels que `_1` ou `_2`; toutes les variables d’un jeu de repli doivent avoir le même suffixe.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Étapes suivantes

- Revenez à [Configuration](configuration.md) pour définir les variables d’environnement locales ou de CI.
- Consultez la [référence de l’interface CLI](cli.md) pour les commandes de traduction.
- Utilisez [GitHub Actions](github-actions.md) pour automatiser les demandes de tirage de traduction.