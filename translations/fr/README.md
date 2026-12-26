# Co-op Translator

Gardez à jour la documentation GitHub multilingue au fil de l’évolution de vos sources.

Co-op Translator détecte les modifications du contenu source, met à jour les traductions obsolètes et préserve les liens et la structure des fichiers Markdown, des notebooks Jupyter et des images.

**Utiliser un agent IA?** Installez la [compétence Co-op Translator](./docs/agents.md) pour traduire la documentation du dépôt, synchroniser les fichiers modifiés et examiner les résultats. Utilisez-le lorsque plusieurs langues, des documents liés ou des mises à jour récurrentes nécessitent un processus reproductible.

Traduisez des fichiers Markdown et des notebooks avec **Azure OpenAI, OpenAI ou Anthropic**. Par défaut, la traduction des images utilise **GPT-6.1 Terra sur Azure OpenAI**. Il lit et traduit le texte en une seule requête, puis le moteur de rendu existant le place sur l’image d’origine. [Configurez Terra ou choisissez Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Lorsque les identifiants Document Intelligence sont configurés, une réponse d’image Azure OpenAI non valide déclenche une nouvelle tentative pour cette image et cette langue, avec un OCR et une traduction du texte séparés.

> [!WARNING]
> **Mise à niveau depuis la version 0.24.x** — Si aucun fournisseur d’images n’est sélectionné, les traitements d’images envoient désormais l’image complète à Azure OpenAI. Configurez votre déploiement Terra avant la mise à niveau ou définissez `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` pour effectuer un OCR séparé. Pour conserver temporairement l’ancien fournisseur, définissez `azure_computer_vision` explicitement. Microsoft va [retirer Image Analysis 4.0 le 25 septembre 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Les traitements de texte uniquement ne sont pas concernés.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Package Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Conteneur : GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licence : MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Téléchargements mensuels](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Commencer](#get-started)** · **[Voir des dépôts réels](#see-co-op-translator-in-real-repositories)** · **[Lire la documentation](https://azure.github.io/co-op-translator/)**

## Voir le résultat, puis essayer

Découvrez Co-op Translator à l’œuvre dans **AI Agents for Beginners**: la même section du README en anglais et en coréen.

| Anglais | Coréen |
| --- | --- |
| [![README en anglais : Premiers pas](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README en coréen : Premiers pas](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Source anglaise](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Traduction coréenne](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Essayez le petit exemple de traduction](./docs/first-translation.md)**: prévisualisez deux fichiers Markdown sans identifiants, traduisez-les, modifiez la source, puis examinez le diff de traduction et les résultats de la révision.

L’interface CLI met à jour les fichiers modifiés et ignore les traductions inchangées.

**Modifier les traductions manuellement?** Lorsque la source change, les processus CLI et Actions par défaut retraduisent l’intégralité du fichier concerné et peuvent écraser votre formulation. Examinez chaque mise à jour avant de la fusionner. Pour préserver les modifications humaines acceptées au niveau des blocs Markdown, il faut utiliser un fournisseur facultatif d’état de traduction de l’ [API Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Les intégrations Python peuvent choisir un [déploiement Azure distinct pour la récupération Markdown](./docs/api.md#configure-markdown-recovery-models).

## Pourquoi choisir Co-op Translator ?

La traduction n’est pas terminée lorsqu’un modèle renvoie du texte. À l’échelle d’un dépôt, la documentation doit rester complète, facile à parcourir et synchronisée après chaque modification de la source.

| Problème | Comment Co-op Translator aide |
| --- | --- |
| Le contenu source change constamment | Les empreintes des sources et les métadonnées propres à chaque langue permettent de repérer les fichiers obsolètes et d’ignorer les traductions inchangées. |
| Les longs documents ne tiennent pas dans une seule réponse fiable du modèle | Le Markdown est divisé en segments de taille raisonnable, avec de nouvelles tentatives et un nouveau découpage pour les sections qui échouent. |
| Les modèles peuvent modifier la structure Markdown ou les destinations | Les vérifications de structure et la protection fondée sur l’analyse syntaxique préservent les URL, le code et la structure Markdown. |
| Les liens doivent suivre l’arborescence du dépôt traduit | Les liens relatifs vers les fichiers Markdown, les notebooks, les images et les fichiers README sont réécrits pour `translations/<lang>/...`. |
| Un dépôt ne contient pas que du texte | Un même processus peut traiter les fichiers Markdown, les notebooks Jupyter, le texte des images et la révision à l’échelle du dépôt. |

## Découvrez Co-op Translator dans des dépôts réels

Co-op Translator a été utilisé dans des dépôts d’apprentissage open source de Microsoft combinant des leçons, des exemples de code, des liens, des notebooks et des ressources complémentaires.

| Dépôt | Traductions |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Parcourir les traductions](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Parcourir les traductions](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Parcourir les traductions](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Découvrez d’autres dépôts d’apprentissage multilingues de Microsoft</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Commencer

Installez Co-op Translator et prévisualisez le travail sans configurer les identifiants du fournisseur :

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Configurez [les identifiants Azure OpenAI, OpenAI ou Anthropic](./docs/configuration.md), puis lancez la traduction et la vérification déterministe :

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Pour une première exécution, commencez par [Choisissez votre processus](./docs/workflows.md). Compare la traduction locale, l’automatisation Python, GitHub Actions, les conteneurs et l’intégration à un agent ou à un éditeur.

Pour les sites de documentation utilisant un dossier de traduction personnalisé, utilisez
`translate -r docs --translations-dir i18n -l "ko" -md` pour écrire dans
`docs/i18n/ko/`. Consultez la [référence de l’interface CLI](./docs/cli.md#common-examples) pour connaître les règles relatives aux chemins.

Pour traiter de plus grands lots de texte, utilisez `translate -l "ko ja" -md --concurrency 4` pour traiter jusqu’à quatre traductions de fichier et de/langue simultanément. La valeur par défaut est un. Consultez [la concurrence du traitement de texte](./docs/cli.md#text-concurrency) pour connaître sa portée et son utilisation.

Vous souhaitez d’abord créer une demande de tirage pour la traduction ? Suivez le guide [Votre première demande de tirage de traduction du README](./docs/github-actions.md#your-first-readme-translation-pr): choisissez une langue, prévisualisez le travail, puis générez et révisez une traduction du README avant de la fusionner. Aucune configuration de service d’images n’est nécessaire.

## Fonctionnement

1. **Planifier:** analyser le dépôt, normaliser les codes de langue et repérer le contenu source nouveau ou obsolète.
2. **Traduire:** traiter les fichiers Markdown, les cellules de notebook et le texte des images avec les fournisseurs configurés. Les agents hôtes MCP peuvent traduire des segments Markdown et de notebook.
3. **Préserver la structure:** protéger le code et les destinations des URL, puis réécrire les chemins relatifs pour l’arborescence du dépôt traduit.
4. **Suivre et réviser:** enregistrer des métadonnées propres à chaque langue afin que les exécutions suivantes puissent ignorer les fichiers inchangés et signaler les traductions manquantes, obsolètes ou incomplètes sur le plan structurel.

Le contenu traduit reste dans le dépôt, où il peut être révisé, versionné et mis à jour en même temps que la source.

Les fichiers source et les cellules de notebook utilisent désormais SHA-256. Après la mise à niveau, les anciennes métadonnées MD5 marquent une fois les traductions comme obsolètes. Prévisualisez les fichiers concernés avec `translate -l "ko" -md --dry-run` avant de lancer un lot de traductions payant.

Les métadonnées propres à chaque langue suivent l’actualité des traductions ; en savoir plus sur la [gestion des traductions comme artefacts logiciels versionnés](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Choisissez votre interface

| Interface | Idéal pour | Guide |
| --- | --- | --- |
| CLI | Travail dans un dépôt local et scripts | [Référence de l’interface CLI](./docs/cli.md) |
| API Python | Applications et automatisation personnalisée | [API Python](./docs/api.md) |
| Serveur MCP | Processus avec agents et éditeurs, y compris la traduction de segments Markdown et de notebook par un agent hôte | [Serveur MCP](./docs/mcp.md) |
| GitHub Actions | Traduction de dépôts dans l’intégration continue | [GitHub Actions](./docs/github-actions.md) |
| Conteneur | Exécutions CLI isolées ou reproductibles | [Exécution rapide](#container) |

### Conteneur

Exécution rapide dans un conteneur avec Bash ou Zsh :

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Exécution rapide dans un conteneur avec PowerShell :

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Mis en avant par Microsoft

- **La série The Future of AI de Microsoft:** [Favorisez la collaboration mondiale avec Co-op Translator : automatisez la traduction de Markdown et d’images avec Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **À découvrir sur Microsoft:** [Favoriser l’accessibilité multilingue avec Co-op Translator : étude de cas sur Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Maîtriser le multilinguisme : découvrez Co-op Translator avec Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![À découvrir sur Microsoft : Co-op Translator et Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Études de cas et analyses techniques approfondies

### Études de cas

- [Automatiser la traduction de Markdown et d’images avec Co-op Translator : étude de cas Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Traduire les programmes AI and ML for Beginners en moins d’une journée](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Analyses techniques approfondies

- [Repenser la traduction de la documentation : traiter les traductions comme des ressources logicielles versionnées](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Corriger le Markdown endommagé par la traduction IA : renforcer un pipeline de production](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Documentation

- [Site de documentation](https://azure.github.io/co-op-translator/)
- [Choisissez votre processus](./docs/workflows.md)
- [Configuration](./docs/configuration.md)
- [Configuration d’Azure AI](./docs/azure-ai-setup.md)
- [Référence de l’interface CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Serveur MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Modèle de langues pour README](./docs/readme-languages-template.md)
- [Langues prises en charge](./docs/supported-languages.md)
- [Dépannage](./docs/troubleshooting.md)

### Guide spécifique à Microsoft

> [!NOTE]
> Uniquement pour les responsables des dépôts Microsoft « For Beginners ».

- [Mettre à jour la liste « autres cours »](./docs/microsoft-beginners.md)

## Langues prises en charge et clonage

Co-op Translator prend en charge plus de 50 codes de langue et de paramètres régionaux. Développez cette section pour parcourir les fichiers README traduits et découvrir comment cloner le dépôt sans les ressources de traduction.

<details>
<summary>Afficher les langues prises en charge et les instructions de sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgare](../bg/README.md) | [Birman (Myanmar)](../my/README.md) | [Chinois (Simplifié)](../zh-CN/README.md) | [Chinois (Traditionnel, Hong Kong)](../zh-HK/README.md) | [Chinois (Traditionnel, Macao)](../zh-MO/README.md) | [Chinois (Traditionnel, Taïwan)](../zh-TW/README.md) | [Croate](../hr/README.md) | [Tchèque](../cs/README.md) | [Danois](../da/README.md) | [Néerlandais](../nl/README.md) | [Estonien](../et/README.md) | [Finnois](../fi/README.md) | [Français](./README.md) | [Allemand](../de/README.md) | [Grec](../el/README.md) | [Hébreu](../he/README.md) | [Hindi](../hi/README.md) | [Hongrois](../hu/README.md) | [Indonésien](../id/README.md) | [Italien](../it/README.md) | [Japonais](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coréen](../ko/README.md) | [Lituanien](../lt/README.md) | [Malais](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Népalais](../ne/README.md) | [Pidgin nigérian](../pcm/README.md) | [Norvégien](../no/README.md) | [Persan (Farsi)](../fa/README.md) | [Polonais](../pl/README.md) | [Portugais (Brésil)](../pt-BR/README.md) | [Portugais (Portugal)](../pt-PT/README.md) | [Pendjabi (Gurmukhi)](../pa/README.md) | [Roumain](../ro/README.md) | [Russe](../ru/README.md) | [Serbe (Cyrillique)](../sr/README.md) | [Slovaque](../sk/README.md) | [Slovène](../sl/README.md) | [Espagnol](../es/README.md) | [Swahili](../sw/README.md) | [Suédois](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamoul](../ta/README.md) | [Télougou](../te/README.md) | [Thaï](../th/README.md) | [Turc](../tr/README.md) | [Ukrainien](../uk/README.md) | [Ourdou](../ur/README.md) | [Vietnamien](../vi/README.md)

> **Vous préférez cloner localement ??**
>
> Ce dépôt comprend plus de 50 traductions, ce qui augmente considérablement la taille du téléchargement. Pour le cloner sans les traductions, utilisez un paiement épars :
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Vous disposerez ainsi de tout ce dont vous avez besoin pour suivre le cours, avec un téléchargement beaucoup plus rapide.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Contribuer

Vous connaissez une langue et avez remarqué un problème de traduction ? [Faites votre première contribution sans coder](./CONTRIBUTING.md#your-first-contribution-no-coding-required) en partageant un exemple ou en examinant une correction proposée.

Consultez [CONTRIBUTING.md](./CONTRIBUTING.md) pour en savoir plus sur la configuration de l’environnement de développement, les conventions de codage et les consignes relatives aux demandes de tirage.

[![contributeurs de co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Code de conduite

Ce projet a adopté le [Code de conduite Open Source de Microsoft](https://opensource.microsoft.com/codeofconduct/).
Pour en savoir plus, consultez la [FAQ sur le Code de conduite](https://opensource.microsoft.com/codeofconduct/faq/) ou contactez [opencode@microsoft.com](mailto:opencode@microsoft.com) pour toute question ou tout commentaire supplémentaire.

## IA responsable

Microsoft s’engage à aider ses clients à utiliser ses produits d’IA de manière responsable, à partager les enseignements tirés et à établir des partenariats fondés sur la confiance grâce à des outils tels que les Notes de transparence et les évaluations d’impact. Bon nombre de ces ressources sont disponibles à l’adresse [https://aka.ms/RAI](https://aka.ms/RAI).
L’approche de Microsoft en matière d’IA responsable repose sur ses principes d’équité, de fiabilité et de sécurité, de confidentialité et de sûreté, d’inclusivité, de transparence et de responsabilité.

Les modèles de traitement du langage naturel, d’image et de parole à grande échelle — comme ceux utilisés dans cet exemple — peuvent potentiellement se comporter de manière injuste, peu fiable ou offensante, et ainsi causer des préjudices. Veuillez consulter la [Note de transparence du service Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) pour être informé des risques et des limites.

L’approche recommandée pour atténuer ces risques consiste à intégrer à votre architecture un système de sécurité capable de détecter et de prévenir les comportements préjudiciables. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) fournit une couche de protection indépendante, capable de détecter les contenus préjudiciables générés par les utilisateurs ou par l’IA dans les applications et les services. Azure AI Content Safety comprend des API de texte et d’image qui vous permettent de détecter les contenus nuisibles. Nous proposons également un studio interactif Content Safety Studio qui vous permet de consulter, d’explorer et d’essayer des exemples de code pour détecter les contenus préjudiciables dans différentes modalités. La documentation suivante de [démarrage rapide](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) vous guide pour envoyer des requêtes au service.

Un autre aspect à prendre en compte est la performance globale de l’application. Pour les applications multimodales et utilisant plusieurs modèles, la performance signifie que le système fonctionne comme vous et vos utilisateurs l’attendez, notamment en ne générant pas de résultats préjudiciables. Il est important d’évaluer les performances de votre application dans son ensemble à l’aide de [métriques de qualité de génération, de risque et de sécurité](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Vous pouvez évaluer votre application d’IA dans votre environnement de développement à l’aide du [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Que vous disposiez d’un jeu de données de test ou d’un objectif, les générations de votre application d’IA générative sont mesurées quantitativement à l’aide d’évaluateurs intégrés ou personnalisés de votre choix. Pour commencer à évaluer votre système avec le SDK prompt flow, vous pouvez suivre le [guide de démarrage rapide](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Une fois l’évaluation exécutée, vous pouvez [visualiser les résultats dans Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Marques commerciales

Ce projet peut contenir des marques commerciales ou des logos associés à des projets, produits ou services. Toute utilisation autorisée des marques commerciales ou des logos de Microsoft
est soumise aux
[directives de Microsoft relatives aux marques commerciales et à l’image de marque](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
L’utilisation de marques commerciales ou de logos de Microsoft dans des versions modifiées de ce projet ne doit pas prêter à confusion ni laisser entendre que Microsoft en est le sponsor.
Toute utilisation de marques commerciales ou de logos de tiers est soumise aux politiques de ces tiers.

## Obtenir de l’aide

Pour signaler un problème lié au projet, ouvrez un [ticket GitHub](https://github.com/Azure/co-op-translator/issues). Pour toute question sur la création d’applications d’IA, utilisez les canaux communautaires Microsoft Foundry :

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum des développeurs Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)