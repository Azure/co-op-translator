# Lingue supportate

Co-op Translator supporta i seguenti codici lingua per i risultati della traduzione di testi, notebook e immagini.

Per aggiungere una nuova lingua, aggiorna le mappature delle lingue e dei caratteri in `src/co_op_translator/fonts/` e verifica la lingua prima di aprire una pull request.

| Codice lingua | Nome della lingua | Carattere | Supporto RTL | Problemi noti |
| --- | --- | --- | --- | --- |
| en | Inglese | NotoSans-Medium.ttf | No | No |
| fr | Francese | NotoSans-Medium.ttf | No | No |
| es | Spagnolo | NotoSans-Medium.ttf | No | No |
| de | Tedesco | NotoSans-Medium.ttf | No | No |
| ru | Russo | NotoSans-Medium.ttf | No | No |
| ar | Arabo | NotoSansArabic-Medium.ttf | Sì | No |
| fa | Persiano (Farsi) | NotoSansArabic-Medium.ttf | Sì | No |
| ur | Urdu | NotoSansArabic-Medium.ttf | Sì | No |
| zh-CN | Cinese (Semplificato) | NotoSansCJK-Medium.ttc | No | No |
| zh-MO | Cinese (Tradizionale, Macao) | NotoSansCJK-Medium.ttc | No | No |
| zh-HK | Cinese (Tradizionale, Hong Kong) | NotoSansCJK-Medium.ttc | No | No |
| zh-TW | Cinese (Tradizionale, Taiwan) | NotoSansCJK-Medium.ttc | No | No |
| ja | Giapponese | NotoSansCJK-Medium.ttc | No | No |
| ko | Coreano | NotoSansCJK-Medium.ttc | No | No |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | No | No |
| bn | Bengalese | NotoSansBengali-Medium.ttf | No | No |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | No | No |
| ne | Nepalese | NotoSansDevanagari-Medium.ttf | No | No |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | No | No |
| pt-PT | Portoghese (Portogallo) | NotoSans-Medium.ttf | No | No |
| pt-BR | Portoghese (Brasile) | NotoSans-Medium.ttf | No | No |
| it | Italiano | NotoSans-Medium.ttf | No | No |
| lt | Lituano | NotoSans-Medium.ttf | No | No |
| pl | Polacco | NotoSans-Medium.ttf | No | No |
| tr | Turco | NotoSans-Medium.ttf | No | No |
| el | Greco | NotoSans-Medium.ttf | No | No |
| th | Thailandese | NotoSansThai-Medium.ttf | No | No |
| sv | Svedese | NotoSans-Medium.ttf | No | No |
| da | Danese | NotoSans-Medium.ttf | No | No |
| no | Norvegese | NotoSans-Medium.ttf | No | No |
| fi | Finlandese | NotoSans-Medium.ttf | No | No |
| nl | Olandese | NotoSans-Medium.ttf | No | No |
| he | Ebraico | NotoSansHebrew-Medium.ttf | Sì | No |
| vi | Vietnamita | NotoSans-Medium.ttf | No | No |
| id | Indonesiano | NotoSans-Medium.ttf | No | No |
| ms | Malese | NotoSans-Medium.ttf | No | No |
| tl | Tagalog (Filippino) | NotoSans-Medium.ttf | No | No |
| sw | Swahili | NotoSans-Medium.ttf | No | No |
| hu | Ungherese | NotoSans-Medium.ttf | No | No |
| cs | Ceco | NotoSans-Medium.ttf | No | No |
| sk | Slovacco | NotoSans-Medium.ttf | No | No |
| ro | Rumeno | NotoSans-Medium.ttf | No | No |
| bg | Bulgaro | NotoSans-Medium.ttf | No | No |
| sr | Serbo (Cirillico) | NotoSans-Medium.ttf | No | No |
| hr | Croato | NotoSans-Medium.ttf | No | No |
| sl | Sloveno | NotoSans-Medium.ttf | No | No |
| uk | Ucraino | NotoSans-Medium.ttf | No | No |
| my | Birmano (Birmano) | NotoSansMyanmar-Medium.ttf | No | No |
| ta | Tamil | NotoSansTamil-Medium.ttf | No | No |
| et | Estone | NotoSans-Medium.ttf | No | No |
| pcm | Pidgin nigeriano | NotoSans-Medium.ttf | No | No |
| te | Telugu | NotoSans-Medium.ttf | No | No |
| ml | Malayalam | NotoSans-Medium.ttf | No | No |
| kn | Kannada | NotoSans-Medium.ttf | No | No |
| km | Khmer | NotoSansKhmer-Medium.ttf | No | No |

## Lingue temporaneamente non supportate

| Codice lingua | Nome della lingua | Stato | Motivo |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Temporaneamente non supportata | Le distribuzioni attuali dei modelli non producono in modo affidabile risultati validi in Meitei Mayek. È escluso dalle `all` traduzioni e le richieste esplicite vengono rifiutate prima di qualsiasi chiamata al modello. Il supporto verrà rivalutato dopo futuri aggiornamenti dei modelli e ripristinato una volta superati i controlli di qualità della traduzione. |

## Convalida della qualità della scrittura

Alcune lingue utilizzano sistemi di scrittura che i modelli non generano in modo affidabile. Un modello debole potrebbe lasciare invariato il testo sorgente inglese, traslitterare la lingua di destinazione usando lettere latine o ricorrere a un sistema di scrittura diverso. Per evitare che tali risultati vengano salvati come traduzioni riuscite, una lingua può dichiarare una `script_quality` policy in `src/co_op_translator/fonts/font_language_mappings.yml`:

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

Dopo la traduzione di ogni segmento, vengono rimossi gli intervalli di codice, i segnaposto, gli URL, le destinazioni dei link e i tag HTML; le lettere rimanenti vengono classificate in base al blocco Unicode. Il segmento viene rifiutato quando meno di `min_required_share` delle lettere rientrano in `required_blocks`, oppure quando più di `max_forbidden_share` rientrano in `forbidden_blocks`. Le lettere latine sono consentite fino alla quota rimanente, così che nomi di prodotti, identificatori e acronimi possano mantenere la scrittura latina. I segmenti con meno di `min_letters` lettere (20 per impostazione predefinita) non vengono valutati.

Un segmento rifiutato viene ritentato una volta con lo stesso prompt. Se anche il nuovo tentativo non riesce, il file genera un errore `script_quality` invece di essere salvato e l'evento di traduzione `block_retry` include le quote misurate. I processi Agent Framework applicano lo stesso controllo in `finish_markdown_agent_translation` e generano un errore `ValueError` che indica i segmenti non riusciti.

Le lingue senza un blocco `script_quality` non sono interessate.

## Aggiungere una lingua

Per aggiungere il supporto per una nuova lingua:

1. Aggiungi il codice della lingua e il nome visualizzato alle utilità delle lingue.
2. Aggiungi o associa un carattere in `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Verifica i risultati della traduzione di Markdown e delle immagini.
4. Apri una pull request con la mappatura e le note di convalida.