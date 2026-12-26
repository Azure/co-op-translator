# Traduceți, editați și revizuiți un proiect mic

Începeți cu două fișiere Markdown scurte și o limbă țintă. Veți vedea unde sunt scrise traducerile, ce se întâmplă când se modifică sursa și cum să verificați rezultatul.

## Rezultate înregistrate

Exemplul a fost rulat pe 19 septembrie 2026 cu Co-op Translator 0.21.0 și Azure OpenAI (`gpt-5-mini`). Comenzile CLI nemodificate au fost invocate prin Click's `CliRunner` folosind pachetul wheel compilat și dependențele Python existente.

| Pas | Rezultat |
| --- | --- |
| Previzualizare | Cod de ieșire 0; nu s-a solicitat traducerea de către model |
| Traducerea inițială | Cod de ieșire 0; 27,36 secunde |
| Revizuirea inițială | Cod de ieșire 0 |
| Editarea README și revizuirea | Cod de ieșire 1; a fost detectată o traducere învechită |
| Actualizarea traducerii | Cod de ieșire 0; 22,17 secunde |
| Revizuirea după actualizare | Cod de ieșire 0; fără erori sau avertismente |
| Ghid nemodificat | Octeți identici înainte și după actualizarea README |
| Rulare din nou | Cod de ieșire 0; hashuri identice pentru toate fișierele de traducere |

Acestea sunt măsurători pentru rulări individuale, nu garanții de performanță. Timpul de configurare este exclus; costurile facturate de furnizor nu au fost măsurate. O rulare fără modificări poate efectua în continuare o verificare a disponibilității furnizorului.

Examinați [traducerea inițială](../../../docs/assets/demo/before.txt), [traducerea actualizată](../../../docs/assets/demo/after.txt), [diferența completă dintre traduceri](../../../docs/assets/demo/update.diff), [revizuirea pentru traducerea învechită](../../../docs/assets/demo/review-stale.txt), [revizuirea finală](../../../docs/assets/demo/review-after.txt)și [detaliile rulării](../../../docs/assets/demo/results.json). Traducerea întregului fișier poate modifica și alte formulări, după cum arată diferența înregistrată. Ambele artefacte text păstrează declarația de exonerare generată.

Revizuirea de către oameni rămâne importantă: actualizarea înregistrată folosește `[사용 가이드](guide.md)을`; particula coreeană ar trebui să fie `[사용 가이드](guide.md)를`. Artefactele text păstrează acest rezultat intact, în loc să prezinte o traducere editată ca rezultat al modelului. Revizuirea structurală este reușită, în ciuda acestei probleme de formulare.

## 1. Pregătiți un dosar mic

Folosiți Python 3.11–3.14 și [configurarea mediului virtual](configuration.md#local-runtime-setup). Versiunea fixată mai jos reproduce exemplul înregistrat cu 0.21.0; aceasta nu este versiunea recomandată pentru un proiect nou. Pentru o configurare nouă, urmați ghidul de configurare. [Fluxurile de lucru cu agenți](agents.md) necesită versiunea 0.22.0 sau o versiune ulterioară.

Pentru a reproduce acest exemplu, instalați versiunea înregistrată:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Descărcați [README.txt](../../../docs/assets/demo/README.txt) și [guide.txt](../../../docs/assets/demo/guide.txt) în acest dosar, salvându-le ca `README.md` și `guide.md`. Sunt documente fictive simple pentru un proiect; nu este necesară instalarea unei aplicații.

README include un bloc de cod și o legătură către `guide.md`. Ultima sa propoziție este:

```text
Notes are saved locally.
```

Păstrați numai aceste două documente sursă în acest dosar. Toate comenzile următoare se execută în `translation-demo` și funcționează în Bash și PowerShell.

## 2. Previzualizare fără acreditări

```bash
translate -l "ko" -md --dry-run
```

Previzualizarea estimează volumul de lucru pentru traducere fără să apeleze un model sau să scrie traduceri. Estimările de tokeni nu reprezintă o ofertă de preț. Prima rulare ar trebui să identifice ambele fișiere Markdown ca lucrări noi.

## 3. Alegeți un furnizor și traduceți

Configurați un furnizor folosind [ghidul de configurare](configuration.md): Azure OpenAI, OpenAI sau Anthropic. Traducerea textului cu OpenAI și Anthropic nu necesită un cont Azure. Pentru acest exemplu nu sunt necesare servicii de imagini.

Dacă folosiți un fișier local `.env` , adăugați `.env` în acest dosar, la `.gitignore`. Apelurile de traducere folosesc contul dvs. de furnizor și pot genera costuri.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Deschideți `translations/ko/README.md` și `translations/ko/guide.md`. Verificați formularea în coreeană, blocul de cod și legătura din README tradus către ghidul tradus. Formularea rezultatului variază în funcție de model.

`co-op-review` verifică actualitatea, structura și legăturile locale. Un rezultat reușit nu certifică acuratețea lingvistică. Rezolvați erorile raportate înainte de a continua.

Înregistrați starea de bază reușită cu Git (configurați mai întâi identitatea Git dacă este necesar):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Modificați sursa

În `README.md`, înlocuiți `Notes are saved locally.` cu:

```text
Notes are saved locally as Markdown files.
```

Lăsați `guide.md` nemodificat. Apoi rulați:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Revizuirea ar trebui să raporteze că traducerea README este învechită și să se încheie fără succes. Aceasta este starea intermediară așteptată. Previzualizarea ar trebui să identifice lucrări de efectuat pentru README-ul modificat.

## 5. Actualizați și examinați diferențele

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Examinați diferențele reale: în mod implicit, CLI retranslatază fișierul modificat, așadar modelul poate revizui și alte formulări din acel fișier. Ghidul nemodificat nu ar trebui să aibă diferențe. Revizuirea nu ar mai trebui să raporteze README-ul ca învechit; investigați orice alte constatări, în loc să le ignorați.

Păstrarea la nivel de bloc a modificărilor Markdown făcute de oameni necesită un furnizor opțional de stare a traducerii în [API-ul Python](api.md). Acesta nu este activat de aceste comenzi CLI.

## 6. Rulați din nou fără modificări

Confirmați sursa și traducerea actualizate:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Dacă traducerile sunt actuale și configurația nu s-a modificat, instrumentul de traducere omite fișierele. Ultima comandă Git nu ar trebui să afișeze diferențe și ar trebui să se încheie cu succes.

## Pașii următori

- [Traduceți doar un README și deschideți o cerere de integrare](github-actions.md#your-first-readme-translation-pr).
- [Alegeți CLI, API-ul Python sau MCP](workflows.md).
- [Raportați o problemă de traducere fără să scrieți cod](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).