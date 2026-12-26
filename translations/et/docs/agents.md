# Kasuta Co-op Translatorit tehisintellekti agendiga

Tõlgi hoidla dokumentatsioon ja hoia see ajakohasena, kui lähtetekst muutub.
Co-op Translatori oskus annab agendile juhised ulatuse uurimiseks ja töö eelvaateks,
tõlkimiseks ja tulemuse kontrollimiseks.

## Millal seda kasutada

| Päring | Kas kasutada Co-op Translatorit? |
| --- | --- |
| Tõlgi lingitud Markdowni õppetunnid mitmesse keelde | Jah: säilita hoidla paigutus ja vaata tulemus üle. |
| Värskenda olemasolevaid tõlkeid pärast ühendamist | Jah: tuvasta puuduvad või aegunud failid ning jäta muutmata tõlked vahele. |
| Tõlgi märkmik, säilitades koodilahtrid ja väljundid | Jah: kasuta agendi abil töötavat sisu-API-t või konfigureeritud teenusepakkujat. |
| Kontrolli tõlgete ajakohasust ilma mudelipäringuteta | Jah: käivita deterministlik ülevaatus. |
| Tõlgi vestluses üks lühike lause | Tavaliselt pole tööriista vaja. |
| Lokaliseeri rakenduse kasutajaliidese stringid ressursipakettides | Kasuta selle ressursivormingu jaoks mõeldud töövoogu. |

Fikseeritud dokumendimahu lävendit pole. Kasulikud märgid on mitu
faili või keelt, tõlkimisel säilitatavad lingid ja kood ning korduvad
uuendused. Sünkroonimisest võib kasu olla ka väikesel hoidlal.

## Paigalda oskus

Pakett asub
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
See sisaldab kaasaskantavat plugina manifesti ja üht oskust. Selle kasutamiseks on vaja agenti, kellel on
juurdepääs kohalikele failidele ja käskudele. See ei sisalda Pythonit, mudeli mandaate ega
MCP-serverit.

### Codexi plugin

Kui plugin on väljavõttes, registreeri selle marketplace ja installi:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Kui pakett on saadaval upstreami vaikeharus, saab selle paigaldada ka kaugelt
järgmiselt:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Hõredad teed piiravad väljavõtte marketplace'i ja plugina failidega. Lisa
`--ref <branch-or-tag>` paketi testimisel enne selle jõudmist vaike-
harusse.

Pärast installimist ava uus agendiseanss. Toetatud töölauakliendis
kuvab hoidla marketplace plugina ka pluginate sirvijas.
Kui muudatusi ei kuvata, laadi klient uuesti, nagu plugina dokumentatsioonis kirjeldatud.

### Teised Agent Skillsi toetavad kliendid

Kopeeri kogu `plugins/co-op-translator/skills/co-op-translator` kataloog
kliendi toetatud oskuste asukohta. Säilita `references/` koos
`SKILL.md`. Kasuta kliendi paigaldusjuhiseid; oskuse panemine
kuhugi hoidlasse ei taga, et klient selle laadib.

MCP-d kasutavate klientide jaoks pakub olemasolev [MCP-server](mcp.md) samu
tõlke-API-sid. Kui soovid kohalike Pythoni käskude asemel tööriistakutseid,
konfigureeri see eraldi.

## Palu agendil tõlkida

Esimesel kasutuskorral Codexi pluginaga ütle selgesõnaliselt:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codexi plugin määratleb pluginaoskuste nimeks `plugin-name:skill-name`. Kui kopeerisid
selle asemel iseseisva oskuse, on selle nimi `co-op-translator`. Kasuta kliendi
oskustevalijas kuvatavat nime.

Seejärel proovi päringut ilma toote nimeta:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Oskus toetab kaudset käivitamist. Kas see valitakse, sõltub
hostist, päringust ja muudest saadaolevatest oskustest. Paigaldamine muudab oskuse
kättesaadavaks, kuid ei taga selle valimist iga tõlkepäringu puhul.

## Vali, kes teeb mudelipäringud

| Režiim | Mis toimub | Mandaadid |
| --- | --- | --- |
| Hoidla hulgitöötlus | Co-op Translator tuvastab failid, kasutab teenusepakkujat, kirjutab tõlked ja ajakohasuse metaandmed. | [Azure OpenAI, OpenAI või Anthropic](configuration.md) |
| Agendi abiga sisu | Host-agent tõlgib ettevalmistatud Markdowni või märkmiku tükke; Co-op Translator paneb sisu uuesti kokku. | Co-op Translatori eraldi LLM-võtit pole vaja |
| Ülevaatus või kuivkäivitus | Co-op Translator kontrollib kohalikke faile või hindab töö mahtu. | Teenusepakkuja mandaate pole vaja |

Agendi tellimus ei anna teenusepakkuja mandaate hoidla
hulgitöötluseks. Agendi abiga sisu ei loo hoidla sünkroonimise metaandmeid.
Agendi abiga tõlkimine kasutab siiski host-agendi mudelikvooti.
Hoidla hulgitöötlus kasutab konfigureeritud teenusepakkuja arveldust ja kvooti. Ülevaatus ja
kuivkäivitused ei tee tõlkemudeli päringuid, kuigi kui palud agendil need käivitada,
kulub ikkagi selle agendi kasutuslimiit.
Pilditeksti tõlkimisel kasutatakse [konfigureeritud pilditeenuse pakkujat](configuration.md#azure-ai-vision). Vaata [API-t](api.md) ja [MCP näiteid](mcp.md) täpsete liideste kohta.

Tavapärase sünkroonimise käigus tõlgitakse aegunud failid uuesti ja võidakse üle kirjutada kinnitatud
inimeste sõnastus. Vaata muudatuste võrdlust. Integratsioonid, mis säilitavad kinnitatud muudatused, võivad
kasutada valikulist [tõlkeoleku pakkujat](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Muuda töövoog kasutavas hoidlas nähtavaks

Kui sinu hoidla kasutab juba Co-op Translatorit, lisa agendi juhistesse lühike juhis,
mida sinu klient tegelikult loeb. Näiteks:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

See on selle hoidla suunamisvihje. See ei paigalda paketti ega
registreeri oskust globaalselt.

## Avastamine enne paigaldamist

Need on eraldi sammud:

1. **Leia projekt.** Otsinguga leitav dokumentatsioon, paketi metaandmed ja lingid
   seda kasutavatest hoidlatest ning avaldatud kataloogiloend annavad agentidele võimaluse
   Co-op Translatoriga kokku puutuda.
2. **Paigalda või luba integratsioon.** Kasutaja või agent laadib oskuse
   toetatud paigaldusviisi kaudu.
3. **Vali see ülesande jaoks.** Host näeb selle kirjeldust ja saab selle valida
   sobiva päringu jaoks.

Üks README muudatus ei saa panna iga agenti tööriista avastama ja paigaldama. Hoidla
marketplace on levitamistee, mitte avalik kataloogiloend.
Avalikku kataloogi avaldamine nõuab eraldi esitamist ja ülevaatust. Vaata
[plugina hooldust](agent-plugin-maintenance.md) pakendamise ja valideerimise kohta.