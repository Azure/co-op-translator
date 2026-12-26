# Limbi acceptate

Co-op Translator acceptă următoarele coduri de limbă pentru traducerea textului, a notebookurilor și a imaginilor.

Dacă doriți să adăugați o limbă nouă, actualizați mapările limbilor și fonturilor din `src/co_op_translator/fonts/` și testați limba înainte de a deschide o solicitare de extragere.

| Codul limbii | Numele limbii | Font | Suport RTL | Probleme cunoscute |
| --- | --- | --- | --- | --- |
| en | Engleză | NotoSans-Medium.ttf | Nu | Nu |
| fr | Franceză | NotoSans-Medium.ttf | Nu | Nu |
| es | Spaniolă | NotoSans-Medium.ttf | Nu | Nu |
| de | Germană | NotoSans-Medium.ttf | Nu | Nu |
| ru | Rusă | NotoSans-Medium.ttf | Nu | Nu |
| ar | Arabă | NotoSansArabic-Medium.ttf | Da | Nu |
| fa | Persană (Farsi) | NotoSansArabic-Medium.ttf | Da | Nu |
| ur | Urdu | NotoSansArabic-Medium.ttf | Da | Nu |
| zh-CN | Chineză (Simplificată) | NotoSansCJK-Medium.ttc | Nu | Nu |
| zh-MO | Chineză (Tradițională, Macao) | NotoSansCJK-Medium.ttc | Nu | Nu |
| zh-HK | Chineză (Tradițională, Hong Kong) | NotoSansCJK-Medium.ttc | Nu | Nu |
| zh-TW | Chineză (Tradițională, Taiwan) | NotoSansCJK-Medium.ttc | Nu | Nu |
| ja | Japoneză | NotoSansCJK-Medium.ttc | Nu | Nu |
| ko | Coreeană | NotoSansCJK-Medium.ttc | Nu | Nu |
| hi | Hindi | NotoSansDevanagari-Medium.ttf | Nu | Nu |
| bn | Bengaleză | NotoSansBengali-Medium.ttf | Nu | Nu |
| mr | Marathi | NotoSansDevanagari-Medium.ttf | Nu | Nu |
| ne | Nepaleză | NotoSansDevanagari-Medium.ttf | Nu | Nu |
| pa | Punjabi (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Nu | Nu |
| pt-PT | Portugheză (Portugalia) | NotoSans-Medium.ttf | Nu | Nu |
| pt-BR | Portugheză (Brazilia) | NotoSans-Medium.ttf | Nu | Nu |
| it | Italiană | NotoSans-Medium.ttf | Nu | Nu |
| lt | Lituaniană | NotoSans-Medium.ttf | Nu | Nu |
| pl | Poloneză | NotoSans-Medium.ttf | Nu | Nu |
| tr | Turcă | NotoSans-Medium.ttf | Nu | Nu |
| el | Greacă | NotoSans-Medium.ttf | Nu | Nu |
| th | Thailandeză | NotoSansThai-Medium.ttf | Nu | Nu |
| sv | Suedeză | NotoSans-Medium.ttf | Nu | Nu |
| da | Daneză | NotoSans-Medium.ttf | Nu | Nu |
| no | Norvegiană | NotoSans-Medium.ttf | Nu | Nu |
| fi | Finlandeză | NotoSans-Medium.ttf | Nu | Nu |
| nl | Neerlandeză | NotoSans-Medium.ttf | Nu | Nu |
| he | Ebraică | NotoSansHebrew-Medium.ttf | Da | Nu |
| vi | Vietnameză | NotoSans-Medium.ttf | Nu | Nu |
| id | Indoneziană | NotoSans-Medium.ttf | Nu | Nu |
| ms | Malaeză | NotoSans-Medium.ttf | Nu | Nu |
| tl | Tagalog (Filipineză) | NotoSans-Medium.ttf | Nu | Nu |
| sw | Swahili | NotoSans-Medium.ttf | Nu | Nu |
| hu | Maghiară | NotoSans-Medium.ttf | Nu | Nu |
| cs | Cehă | NotoSans-Medium.ttf | Nu | Nu |
| sk | Slovacă | NotoSans-Medium.ttf | Nu | Nu |
| ro | Română | NotoSans-Medium.ttf | Nu | Nu |
| bg | Bulgară | NotoSans-Medium.ttf | Nu | Nu |
| sr | Sârbă (Chirilică) | NotoSans-Medium.ttf | Nu | Nu |
| hr | Croată | NotoSans-Medium.ttf | Nu | Nu |
| sl | Slovenă | NotoSans-Medium.ttf | Nu | Nu |
| uk | Ucraineană | NotoSans-Medium.ttf | Nu | Nu |
| my | Birmană (Myanmar) | NotoSansMyanmar-Medium.ttf | Nu | Nu |
| ta | Tamilă | NotoSansTamil-Medium.ttf | Nu | Nu |
| et | Estonă | NotoSans-Medium.ttf | Nu | Nu |
| pcm | Pidgin nigerian | NotoSans-Medium.ttf | Nu | Nu |
| te | Telugu | NotoSans-Medium.ttf | Nu | Nu |
| ml | Malayalam | NotoSans-Medium.ttf | Nu | Nu |
| kn | Kannada | NotoSans-Medium.ttf | Nu | Nu |
| km | Khmeră | NotoSansKhmer-Medium.ttf | Nu | Nu |

## Limbi cu suport suspendat temporar

| Codul limbii | Numele limbii | Stare | Motiv |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Suport suspendat temporar | Implementările actuale ale modelelor nu produc în mod fiabil rezultate Meitei Mayek valide. Este exclusă din `all` traduceri, iar solicitările explicite eșuează înainte de orice apel către model. Suportul va fi reevaluat după actualizări viitoare ale modelelor și restabilit după trecerea verificărilor calității traducerii. |

## Validarea calității sistemelor de scriere

Unele limbi sunt scrise în sisteme de scriere pe care modelele nu le generează în mod fiabil. Un model slab poate lăsa textul sursă în engleză, poate translitera limba țintă cu litere latine sau poate recurge la un alt sistem de scriere. Pentru a împiedica salvarea unor astfel de rezultate ca traduceri reușite, o limbă poate declara o `script_quality` politică în `src/co_op_translator/fonts/font_language_mappings.yml`:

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

După traducerea fiecărui segment, intervalele de cod, substituenții, adresele URL, destinațiile linkurilor și etichetele HTML sunt eliminate, iar literele rămase sunt clasificate în funcție de blocul Unicode. Segmentul este respins atunci când mai puțin de `min_required_share` din litere se încadrează în `required_blocks`sau mai mult de `max_forbidden_share` se încadrează în `forbidden_blocks`Literele latine sunt permise până la proporția rămasă, astfel încât numele produselor, identificatorii și acronimele să poată rămâne scrise cu alfabet latin. Segmentele cu mai puțin de `min_letters` litere (implicit 20) nu sunt evaluate.

Un segment respins este reîncercat o dată cu același prompt. Dacă și reîncercarea eșuează, procesarea fișierului eșuează cu o `script_quality` eroare, în loc să scrie fișierul, iar evenimentul de traducere `block_retry` include proporțiile măsurate. Sarcinile Agent Framework aplică aceeași verificare în `finish_markdown_agent_translation` și generează o `ValueError` care indică segmentele ce au eșuat.

Limbile fără un bloc `script_quality` nu sunt afectate.

## Adăugarea unei limbi

Pentru a adăuga suport pentru o limbă nouă:

1. Adăugați codul limbii și numele afișat în utilitarele pentru limbi.
2. Adăugați sau asociați un font în `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Testați rezultatul traducerii Markdown și a imaginilor.
4. Deschideți o solicitare de extragere cu maparea și notele de validare.