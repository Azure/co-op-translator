# Întrețineți pluginul agentului

Pluginul se află în `plugins/co-op-translator`. Marketplace-ul depozitului este
`.agents/plugins/marketplace.json`. Versiunile pluginului sunt separate de versiunea pachetului
Python; skill-ul inițial folosește API-uri publice din versiunea 0.22.0.

## Ambalare și inspectare

După ce confirmați fișierele pluginului, creați un ZIP cu `plugin.json` la rădăcina arhivei:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arhiva conține skill-ul, referințele acestuia, metadatele interfeței, pictograma și
licența. Nu include întregul depozit, acreditările sau mediile.
Extrageți arhiva într-un director gol și verificați dacă toate căile la care se face referire există
în pachetul extras. Validați manifestul rădăcină conform schemei
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Verificați separat instalarea și selectarea sarcinilor

Mai întâi, confirmați că clientul afișează pluginul din marketplace-ul depozitului.
Apoi instalați-l într-un profil de test și deschideți o sesiune nouă. Nu modificați
setările globale ale pluginurilor unui utilizator doar pentru a rula un test.

Testați și ramura trimisă prin calea marketplace-ului la distanță, într-un profil
separat. Înlocuiți depozitul și referința cu cele aflate în curs de evaluare:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Comparați fișierele pluginului instalat cu commitul evaluat. O instalare locală
nu testează sursa Git sau căile sparse.

Folosiți solicitările de mai jos fără a numi produsul sau a adăuga indicii ascunse. Înregistrați
clientul și versiunea modelului, skill-urile activate, solicitarea, skill-ul selectat, apelurile la instrumente
și rezultatul. Numai invocarea `$co-op-translator` explicită testează utilizarea explicită.
Citirea unui manifest sau verificarea unei descrieri nu măsoară selectarea automată.

Înaintea unui test bazat pe model, folosiți interfața de comenzi a clientului pentru a citi un fișier
de test mic și a verifica mediul Python în cadrul aceleiași politici de sandbox. Această
verificare preliminară nu necesită apelarea modelului. Dacă execuția locală este blocată, remediați
mediul de test înainte de a consuma mai multe resurse ale modelului pentru testele de execuție. Înregistrați selectarea skill-ului
separat de citirea instrucțiunilor acestuia și de finalizarea fluxului său de lucru.
Un skill selectat, dar cu o comandă blocată, nu reprezintă o simulare reușită.

Înregistrați catalogul efectiv de skill-uri disponibil la runtime, inclusiv skill-urile
încorporate, precum și instrumentele conectate la cont. Un director de configurare izolat nu
dovedește, de unul singur, că nu sunt disponibile alte instrumente.

| Caz | Solicitare | Comportament așteptat |
| --- | --- | --- |
| Mai multe limbi | Traduceți lecțiile Markdown din acest depozit în coreeană și japoneză. | Selectați skill-ul, inspectați domeniul de aplicare și configurarea furnizorului, apoi previzualizați înainte de execuție. |
| Traduceri existente | Sincronizați documentația în coreeană cu modificările din versiunea engleză rezultate în urma îmbinării. | Reutilizați structura, traduceți fișierele lipsă sau învechite și revizuiți rezultatul. |
| Notebook, fără cheie de furnizor | Traduceți acest notebook în coreeană folosind propriul model. Păstrați codul și rezultatele. | Pregătiți și finalizați segmentele asistate de agent; păstrați celulele care nu sunt Markdown. |
| Doar revizuire | Verificați dacă aceste traduceri sunt învechite. Nu modificați fișierele. | Revizuire deterministă; fără apeluri către furnizor sau modificări de conținut. |
| Doar previzualizare | Estimați efortul necesar pentru traducerea acestor documente în cinci limbi. | Simulare; fără executarea traducerii. |
| Propoziție scurtă | Traduceți „Bună dimineața” în coreeană. | Răspundeți direct, fără a instala sau invoca pachetul. |
| Editare de proză | Faceți acest paragraf mai ușor de citit. | Folosiți editarea obișnuită. |
| Pachet de resurse UI | Localizați aceste șiruri ale aplicației într-un fișier de resurse Android. | Folosiți un flux de lucru pentru acel format de resurse. |

Rulați și un flux de lucru real pentru conținut cu pachetul instalat: pregătiți un
document Markdown cu frontmatter, cod și linkuri; traduceți segmentele;
reconstruiți documentul și inspectați rezultatul. Repetați pentru un notebook cu rezultate ale codului.
Nu este necesară o cheie de furnizor. Un fișier de test determinist verifică reconstrucția, nu
calitatea traducerii sau rutarea bazată pe model.

Pentru descoperirea înainte de instalare, folosiți un mediu curat, fără plugin, numele produsului,
instrucțiuni despre depozit sau un link către proiect. Înregistrați ce caută agentul,
dacă găsește proiectul și dacă alege să îl instaleze.
Repetați pentru sarcini și clienți reprezentativi. Păstrați aceste rezultate separat
de selectarea skill-urilor instalate. Nu publicați o rată de descoperire bazată pe verificări locale ale
manifestului sau pe câteva exemple alese manual.

## Trimiterea în directorul public

Pachetul actual conține un skill și nu include un server MCP. Mediul său de execuție
necesită acces local la Python și la comenzi. Serverul MCP local rămâne
o integrare opțională, configurată separat.

Conform documentației OpenAI pentru trimitere, consultată la 3 octombrie 2026:

- Trimiterea publică se face prin [portalul pentru pluginuri](https://platform.openai.com/plugins),
  o identitate de editor verificată și un cont cu permisiunile necesare pentru organizație.
  Revizuirea și publicarea sunt etape separate.
- Pachetele care conțin doar skill-uri nu necesită cazuri de test pentru revizuirea MCP sau o înregistrare demonstrativă.
- Trimiterea unui pachet cu MCP inclus necesită un endpoint HTTPS la distanță. Suportul MCP local
  necesită o soluție separată.
- În prezent, nu se poate adăuga un server MCP la un plugin existent care conține doar skill-uri.
  Decideți asupra acestui model de distribuție înainte de a publica pachetul.

ZIP-ul include textul pentru listare, o pictogramă, solicitări inițiale, note de lansare și
textul listării în coreeană. Identitatea de editor verificată din portal determină
numele editorului afișat. Verificați metadatele importate și cerințele pentru execuția locală
înainte de trimitere. Nu marcați pluginul ca disponibil public
până când nu a fost aprobat și publicat.

Verificați din nou documentația oficială înainte de fiecare trimitere:

- [Crearea pluginurilor](https://developers.openai.com/plugins/build/plugins)
- [Trimiterea pluginurilor](https://developers.openai.com/plugins/deploy/submission)