# Naudokite Co-op Translator su DI agentu

Išverskite saugyklos dokumentaciją, tada atnaujinkite vertimus keičiantis šaltinio tekstui.
Co-op Translator įgūdis pateikia agentui veiksmus, kaip įvertinti apimtį ir peržiūrėti
darbą, jį išversti ir patikrinti rezultatą.

## Kada naudoti

| Užklausa | Naudoti Co-op Translator? |
| --- | --- |
| Išversti susietas Markdown pamokas į kelias kalbas | Taip: išsaugokite saugyklos struktūrą ir peržiūrėkite rezultatą. |
| Atnaujinti esamus vertimus po sujungimo | Taip: aptikite trūkstamus arba pasenusius failus ir praleiskite nepakitusius vertimus. |
| Išversti užrašinę išsaugant kodo langelius ir jų išvestis | Taip: naudokite agento pagalbinę turinio API arba sukonfigūruotą teikėją. |
| Patikrinti vertimų aktualumą nekviečiant modelio | Taip: atlikite deterministinę peržiūrą. |
| Pokalbyje išversti vieną trumpą sakinį | Paprastai tam įrankio nereikia. |
| Lokalizuoti programos naudotojo sąsajos eilutes išteklių rinkiniuose | Tam naudokite atitinkamo išteklių formato darbo eigą. |

Nėra nustatytos dokumento dydžio ribos. Naudingi požymiai – keli
failai ar kalbos, nuorodos ir kodas, kuriuos būtina išsaugoti verčiant, bei pasikartojantys
atnaujinimai. Net ir nedidelei saugyklai gali būti naudinga sinchronizacija.

## Įdiekite įgūdį

Paketas yra
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Jame yra perkeliamas papildinio manifestas ir vienas įgūdis. Reikalingas agentas, turintis
prieigą prie vietinių failų ir komandų. Jame nėra Python, modelio kredencialų ar
MCP serverio.

### Codex papildinys

Iš darbo kopijos, kurioje yra papildinys, užregistruokite prekyvietę ir įdiekite:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Kai paketas bus pasiekiamas aukštesnio lygio saugyklos numatytojoje šakoje, nuotoliniam diegimui
galima naudoti:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Atrankinio išsiregistravimo keliai apriboja darbo kopiją iki prekyvietės ir papildinio failų. Pridėkite
`--ref <branch-or-tag>` testuodami paketą, kol jis dar nepasiekė numatytosios
šakos.

Įdiegę pradėkite naują agento seansą. Palaikomoje darbalaukio kliento programoje
saugyklos prekyvietėje papildinys taip pat rodomas papildinių naršyklėje.
Jei pakeitimai nerodomi, iš naujo įkelkite kliento programą, kaip nurodyta jos papildinių dokumentacijoje.

### Kitos klientų programos, palaikančios Agent Skills

Nukopijuokite visą `plugins/co-op-translator/skills/co-op-translator` katalogą
į jūsų kliento programos palaikomą įgūdžių vietą. Laikykite `references/` kartu su
`SKILL.md`. Vadovaukitės kliento programos diegimo instrukcijomis; įgūdžio įkėlimas
kur nors į saugyklą negarantuoja, kad kliento programa jį įkels.

Klientams, naudojantiems MCP, esamas [MCP serveris](mcp.md) teikia tas pačias
vertimo API. Jei vietoj vietinių Python komandų norite iškviesti įrankius, sukonfigūruokite jį atskirai.
vietines Python komandas.

## Paprašykite agento išversti

Aiškiai pirmą kartą naudodami Codex papildinį, pateikite užklausą:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex papildinio įgūdžius nurodo kaip `plugin-name:skill-name`. Jei nukopijavote
atskirą įgūdį, jo pavadinimas yra `co-op-translator`. Naudokite pavadinimą, kurį rodo
jūsų kliento programos įgūdžių parinkiklis.

Tada išbandykite užklausą nenurodydami produkto pavadinimo:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Įgūdį galima iškviesti ir netiesiogiai. Ar jis bus pasirinktas, priklauso nuo
pagrindinės programos, užklausos ir kitų pasiekiamų įgūdžių. Įdiegus įgūdis tampa
pasiekiamas, tačiau tai negarantuoja, kad jis bus pasirinktas kiekvienai vertimo užklausai.

## Pasirinkite, kas iškvies modelį

| Režimas | Kas vyksta | Kredencialai |
| --- | --- | --- |
| Saugyklos paketinis vertimas | Co-op Translator aptinka failus, iškviečia teikėją, įrašo vertimus ir aktualumo metaduomenis. | [Azure OpenAI, OpenAI arba Anthropic](configuration.md) |
| Turinys verčiamas padedant agentui | Pagrindinis agentas išverčia paruoštus Markdown arba užrašinės fragmentus; Co-op Translator atkuria turinį. | Atskiro Co-op Translator LLM rakto nereikia |
| Peržiūra arba bandomasis vykdymas | Co-op Translator tikrina vietinius failus arba įvertina darbo apimtį. | Teikėjo kredencialų nereikia |

Agento prenumerata nesuteikia teikėjo kredencialų saugyklos
paketiniam vertimui. Verčiant turinį padedant agentui nesukuriami saugyklos sinchronizavimo metaduomenys.
Verčiant padedant agentui vis tiek naudojami pagrindinio agento modelio ištekliai.
Saugyklos paketiniam vertimui taikomi sukonfigūruoto teikėjo mokesčiai ir kvotos. Peržiūra ir
bandomasis vykdymas neatlieka vertimo modelio užklausų, tačiau jei paprašysite agento juos atlikti,
vis tiek bus naudojama jo kvota.
Vaizdų teksto vertimui naudojamas [sukonfigūruotas vaizdų teikėjas](configuration.md#azure-ai-vision). Žr. [API](api.md) ir [MCP pavyzdžius](mcp.md) tikslioms sąsajų specifikacijoms.

Įprastai sinchronizuojant iš naujo verčiami pasenę failai, todėl gali būti perrašytas patvirtintas
žmogaus parengtas tekstas. Peržiūrėkite pakeitimus. Integracijos, išsaugančios patvirtintus taisymus, gali
naudoti pasirinktinį [vertimų būsenos teikėją](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Aprašykite darbo eigą ją naudojančioje saugykloje

Jei jūsų saugykla jau naudoja Co-op Translator, įtraukite trumpą instrukciją į
agento gaires, kurias skaito jūsų kliento programa. Pavyzdžiui:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Tai tik nurodymas, kaip nukreipti užklausas šioje saugykloje. Jis neįdiegia paketo ir
neužregistruoja įgūdžio visuotinai.

## Įrankio aptikimas prieš diegimą

Tai atskiri veiksmai:

1. **Raskite projektą.** Paieškai pritaikyta dokumentacija, paketo metaduomenys, nuorodos iš
   projektą naudojančių saugyklų ir paskelbtas katalogų sąrašas suteikia agentams galimybę
   aptikti Co-op Translator.
2. **Įdiekite arba įjunkite integraciją.** Naudotojas arba agentas įkelia įgūdį naudodamas
   palaikomą diegimo būdą.
3. **Pasirinkite jį užduočiai.** Pagrindinė programa mato jo aprašą ir gali pasirinkti jį
   atitinkamai užklausai.

Vien README pakeitimas neužtikrina, kad kiekvienas agentas aptiks ir įdiegs įrankį. Saugyklos
prekyvietė yra platinimo būdas, o ne viešas katalogų sąrašas.
Norint paskelbti viešame kataloge, reikia pateikti atskirą paraišką ir pereiti peržiūrą. Žr.
[papildinio priežiūrą](agent-plugin-maintenance.md) dėl paketo kūrimo ir tikrinimo.