# Langues prises en charge

Co-op Translator prend en charge les codes de langue suivants pour la traduction de textes, de notebooks et d’images.

Si vous souhaitez ajouter une nouvelle langue, mettez à jour les correspondances de langues et de polices dans `src/co_op_translator/fonts/` et testez la langue avant d’ouvrir une pull request.

| Code de langue | Nom de la langue | Police | Prise en charge du RTL | Problèmes connus |
| --- | --- | --- | --- | --- |
| en | Anglais | NotoSans-Medium.ttf | Non | Non |
| fr | Français | NotoSans-Medium.ttf | Non | Non |
| es | Espagnol | NotoSans-Medium.ttf | Non | Non |
| de | Allemand | NotoSans-Medium.ttf | Non | Non |
| ru | Russe | NotoSans-Medium.ttf | Non | Non |
| ar | Arabe | NotoSansArabic-Medium.ttf | Oui | Non |
| fa | Persan (Farsi) | NotoSansArabic-Medium.ttf | Oui | Non |
| ur | Ourdou | NotoSansArabic-Medium.ttf | Oui | Non |
| zh-CN | Chinois (Simplifié) | NotoSansCJK-Medium.ttc | Non | Non |
| zh-MO | Chinois (Traditionnel, Macao) | NotoSansCJK-Medium.ttc | Non | Non |
| zh-HK | Chinois (Traditionnel, Hong Kong) | NotoSansCJK-Medium.ttc | Non | Non |
| zh-TW | Chinois (Traditionnel, Taïwan) | NotoSansCJK-Medium.ttc | Non | Non |
| ja | Japonais | NotoSansCJK-Medium.ttc | Non | Non |
| ko | Coréen | NotoSansCJK-Medium.ttc | Non | Non |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Non | Non |
| bn | Bengali | NotoSansBengali-Medium.ttf | Non | Non |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Non | Non |
| ne | Népalais | NotoSansDevanagari-Medium.ttf | Non | Non |
| pa | Pendjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Non | Non |
| pt-PT | Portugais (Portugal) | NotoSans-Medium.ttf | Non | Non |
| pt-BR | Portugais (Brésil) | NotoSans-Medium.ttf | Non | Non |
| it | Italien | NotoSans-Medium.ttf | Non | Non |
| lt | Lituanien | NotoSans-Medium.ttf | Non | Non |
| pl | Polonais | NotoSans-Medium.ttf | Non | Non |
| tr | Turc | NotoSans-Medium.ttf | Non | Non |
| el | Grec | NotoSans-Medium.ttf | Non | Non |
| th | Thaï | NotoSansThai-Medium.ttf | Non | Non |
| sv | Suédois | NotoSans-Medium.ttf | Non | Non |
| da | Danois | NotoSans-Medium.ttf | Non | Non |
| no | Norvégien | NotoSans-Medium.ttf | Non | Non |
| fi | Finnois | NotoSans-Medium.ttf | Non | Non |
| nl | Néerlandais | NotoSans-Medium.ttf | Non | Non |
| he | Hébreu | NotoSansHebrew-Medium.ttf | Oui | Non |
| vi | Vietnamien | NotoSans-Medium.ttf | Non | Non |
| id | Indonésien | NotoSans-Medium.ttf | Non | Non |
| ms | Malais | NotoSans-Medium.ttf | Non | Non |
| tl | Tagalog (Filipino) | NotoSans-Medium.ttf | Non | Non |
| sw | Swahili | NotoSans-Medium.ttf | Non | Non |
| hu | Hongrois | NotoSans-Medium.ttf | Non | Non |
| cs | Tchèque | NotoSans-Medium.ttf | Non | Non |
| sk | Slovaque | NotoSans-Medium.ttf | Non | Non |
| ro | Roumain | NotoSans-Medium.ttf | Non | Non |
| bg | Bulgare | NotoSans-Medium.ttf | Non | Non |
| sr | Serbe (Cyrillique) | NotoSans-Medium.ttf | Non | Non |
| hr | Croate | NotoSans-Medium.ttf | Non | Non |
| sl | Slovène | NotoSans-Medium.ttf | Non | Non |
| uk | Ukrainien | NotoSans-Medium.ttf | Non | Non |
| my | Birman (Myanmar) | NotoSansMyanmar-Medium.ttf | Non | Non |
| ta | Tamoul | NotoSansTamil-Medium.ttf | Non | Non |
| et | Estonien | NotoSans-Medium.ttf | Non | Non |
| pcm | Pidgin nigérian | NotoSans-Medium.ttf | Non | Non |
| te | Télougou | NotoSans-Medium.ttf | Non | Non |
| ml | Malayalam | NotoSans-Medium.ttf | Non | Non |
| kn | Kannada | NotoSans-Medium.ttf | Non | Non |
| km | Khmer | NotoSansKhmer-Medium.ttf | Non | Non |

## Langues temporairement non prises en charge

| Code de langue | Nom de la langue | État | Motif |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Temporairement non pris en charge | Les déploiements actuels des modèles ne produisent pas de manière fiable des résultats valides en Meitei Mayek. Cette langue est exclue des `all` traductions, et les demandes explicites échouent avant tout appel à un modèle. La prise en charge sera réévaluée après de futures mises à jour des modèles et rétablie une fois les contrôles de qualité de traduction réussis. |

## Validation de la qualité des écritures

Certaines langues utilisent des écritures que les modèles ne génèrent pas de manière fiable. Un modèle peu performant peut conserver le texte source en anglais, romaniser la langue cible en lettres latines ou utiliser une autre écriture. Pour éviter que ces résultats soient considérés comme des traductions réussies, une langue peut déclarer une `script_quality` politique dans `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Après la traduction de chaque segment, les portions de code, les espaces réservés, les URL, les destinations des liens et les balises HTML sont supprimés, puis les lettres restantes sont classées par bloc Unicode. Le segment est rejeté si moins de `min_required_share` des lettres se trouvent dans `required_blocks`, ou si plus de `max_forbidden_share` se trouvent dans `forbidden_blocks`. Les lettres latines sont autorisées dans la proportion restante afin que les noms de produits, les identifiants et les acronymes puissent rester en écriture latine. Les segments de moins de `min_letters` lettres (20 par défaut) ne sont pas évalués.

Un segment rejeté est soumis une nouvelle fois avec la même invite. Si cette nouvelle tentative échoue également, le fichier échoue avec une erreur `script_quality` au lieu d’être écrit, et l’événement de traduction `block_retry` contient les proportions mesurées. Les tâches Agent Framework appliquent le même contrôle dans `finish_markdown_agent_translation` et déclenchent une erreur `ValueError` qui indique les segments en échec.

Les langues sans bloc `script_quality` ne sont pas concernées.

## Ajouter une langue

Pour ajouter la prise en charge d’une nouvelle langue :

1. Ajoutez le code de langue et le nom d’affichage aux utilitaires de langue.
2. Ajoutez ou associez une police dans `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testez la traduction du Markdown et des images.
4. Ouvrez une pull request avec les correspondances et les notes de validation.