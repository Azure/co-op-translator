# Folosește Co-op Translator cu un agent AI

Tradu documentația depozitului, apoi menține-o actualizată pe măsură ce sursa se modifică.
Abilitatea Co-op Translator îi oferă unui agent pașii pentru a analiza domeniul de aplicare, a previzualiza
lucrările, a traduce și a verifica rezultatul.

## Când să-l folosești

| Solicitare | Folosești Co-op Translator? |
| --- | --- |
| Tradu lecții Markdown cu linkuri în mai multe limbi | Da: păstrează structura depozitului și verifică rezultatul. |
| Actualizează traducerile existente după o îmbinare | Da: detectează fișierele lipsă sau învechite și omite traducerile neschimbate. |
| Tradu un notebook păstrând celulele de cod și rezultatele | Da: folosește API-ul de conținut asistat de agent sau un furnizor configurat. |
| Verifică dacă traducerile sunt actualizate fără a apela modele | Da: execută o verificare deterministă. |
| Tradu o propoziție scurtă în chat | De obicei, nu este nevoie de niciun instrument. |
| Localizează șirurile interfeței aplicației din pachetele de resurse | Folosește un flux de lucru pentru formatul respectiv de resurse. |

Nu există un prag fix pentru dimensiunea documentului. Indicatorii utili sunt mai multe
fișiere sau limbi, linkuri și cod care trebuie păstrate în traducere și actualizări
repetate. Chiar și un depozit mic poate beneficia de sincronizare.

## Instalează abilitatea

Pachetul se află în
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Acesta conține un manifest de plugin portabil și o abilitate. Este necesar un agent cu
acces la fișiere locale și la comenzi. Nu include Python, acreditări pentru modele sau
un server MCP.

### Plugin Codex

Dintr-un checkout care conține pluginul, înregistrează marketplace-ul și instalează-l:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

După ce pachetul este disponibil pe ramura implicită din upstream, instalarea la distanță
poate folosi:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Căile sparse limitează checkout-ul la fișierele marketplace-ului și ale pluginului. Adaugă
`--ref <branch-or-tag>` când testezi un pachet înainte ca acesta să ajungă pe ramura implicită
branch.

Deschide o sesiune nouă de agent după instalare. Într-un client desktop compatibil,
marketplace-ul depozitului afișează, de asemenea, pluginul în browserul de pluginuri.
Dacă modificările nu apar, reîncarcă clientul conform instrucțiunilor din documentația pluginurilor.

### Alți clienți care acceptă Agent Skills

Copiază întregul `plugins/co-op-translator/skills/co-op-translator` director
într-o locație pentru abilități acceptată de clientul tău. Păstrează `references/` împreună cu
`SKILL.md`. Urmează instrucțiunile de instalare ale clientului; plasarea unei abilități
undeva într-un depozit nu garantează că va fi încărcată de client.

Pentru clienții care folosesc MCP, cel existent [server MCP](mcp.md) oferă aceleași
API-uri de traducere. Configurează-l separat dacă vrei apeluri de instrumente în loc de
comenzi Python locale.

## Cere agentului să traducă

Pentru o primă utilizare explicită cu pluginul Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex desemnează abilitățile pluginului drept `plugin-name:skill-name`. Dacă ai copiat
abilitatea autonomă, numele ei este `co-op-translator`. Folosește numele afișat de
selectorul de abilități al clientului tău.

Apoi încearcă o solicitare fără numele produsului:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Abilitatea permite invocarea implicită. Selectarea ei depinde de
gazdă, solicitare și celelalte abilități disponibile. Instalarea face abilitatea
disponibilă; nu garantează că va fi selectată pentru fiecare solicitare de traducere.

## Alege cine efectuează apelurile către model

| Mod | Ce se întâmplă | Acreditări |
| --- | --- | --- |
| Procesare în lot a depozitului | Co-op Translator descoperă fișiere, apelează un furnizor, scrie traducerile și metadatele de actualitate. | [Azure OpenAI, OpenAI sau Anthropic](configuration.md) |
| Conținut asistat de agent | Agentul gazdă traduce fragmente Markdown sau notebook-uri pregătite; Co-op Translator reconstruiește conținutul. | Nu este necesară o cheie LLM separată pentru Co-op Translator |
| Verificare sau simulare | Co-op Translator verifică fișierele locale sau estimează volumul de lucru. | Nu sunt necesare acreditări pentru furnizor |

Un abonament pentru agent nu furnizează acreditări pentru furnizor în cazul procesării în lot a
depozitului. Conținutul asistat de agent nu creează metadate de sincronizare a depozitului.
Traducerea asistată de agent consumă în continuare utilizarea modelului agentului gazdă.
Procesarea în lot a depozitului folosește facturarea și cota furnizorului configurat. Verificările și
simulările nu apelează modele de traducere, deși solicitarea adresată unui agent de a le executa
consumă în continuare din limita de utilizare a agentului respectiv.
Traducerea textului din imagini folosește [furnizorul de imagini configurat](configuration.md#azure-ai-vision). Consultă exemplele [API](api.md) și [MCP](mcp.md) pentru contractele exacte.

Sincronizarea obișnuită retraduce fișierele învechite și poate suprascrie formulările umane acceptate.
Verifică diferențele. Integrările care păstrează modificările acceptate pot folosi
opționalul [furnizor de stare a traducerii](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Fă fluxul de lucru vizibil într-un depozit care îl utilizează

Dacă depozitul tău folosește deja Co-op Translator, adaugă o scurtă instrucțiune în
îndrumările pentru agent pe care clientul tău le citește efectiv. De exemplu:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Acesta este un indiciu de rutare pentru depozitul respectiv. Nu instalează pachetul și nu
înregistrează abilitatea la nivel global.

## Descoperirea înainte de instalare

Acestea sunt etape separate:

1. **Găsește proiectul.** Documentația ușor de căutat, metadatele pachetului, linkurile din
   depozitele care îl utilizează și o listare publicată a directoarelor le oferă agenților modalități
   de a descoperi Co-op Translator.
2. **Instalează sau activează integrarea.** Un utilizator sau un agent încarcă abilitatea prin
   o metodă de instalare acceptată.
3. **Selecteaz-o pentru o sarcină.** Gazda îi vede descrierea și o poate alege pentru
   o solicitare potrivită.

O simplă modificare a fișierului README nu poate face ca fiecare agent să descopere și să instaleze un instrument. Marketplace-ul
de depozit este o cale de distribuție, nu o listare publică de directoare.
Publicarea într-un director public necesită o trimitere și o verificare separate. Consultă
[întreținerea pluginului](agent-plugin-maintenance.md) pentru informații despre împachetare și validare.