# Prižiūrėkite agento įskiepį

Įskiepis yra `plugins/co-op-translator`. Saugyklos prekyvietė yra
`.agents/plugins/marketplace.json`. Įskiepio versijos nepriklauso nuo
Python paketo versijos; pradiniame įgūdyje naudojamos viešosios API nuo 0.22.0.

## Supakuokite ir patikrinkite

Pateikę įskiepio failus, sukurkite ZIP archyvą su `plugin.json` jo šaknyje:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Archyve yra įgūdis, jo nuorodiniai failai, sąsajos metaduomenys, piktograma ir
licencija. Jame nėra visos saugyklos, kredencialų ar aplinkų.
Išskleiskite archyvą į tuščią katalogą ir patikrinkite, ar visi nurodyti keliai jame egzistuoja.
Išskleisto paketo šakniniame kataloge esantį manifestą patikrinkite pagal
[Agent Plugins schemą](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Atskirai patikrinkite diegimą ir užduoties parinkimą

Pirmiausia įsitikinkite, kad klientas rodo įskiepį iš saugyklos prekyvietės.
Tada įdiekite jį bandomajame profilyje ir pradėkite naują seansą. Nekeiskite naudotojo
visuotinių įskiepių nustatymų vien tam, kad atliktumėte bandymą.

Taip pat išbandykite pateiktą šaką per nuotolinės prekyvietės kelią atskirame
profilyje. Pakeiskite saugyklą ir nuorodą į peržiūrimas reikšmes:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Palyginkite įdiegto įskiepio failus su peržiūrėtu pakeitimu. Diegimas iš vietinės saugyklos
nepatikrina Git šaltinio ar retai naudojamų kelių.

Pateikite toliau nurodytas užklausas neįvardydami produkto ir nepridėdami paslėptų užuominų. Užrašykite
klientą ir modelio versiją, įjungtus įgūdžius, užklausą, pasirinktą įgūdį, įrankių iškvietimus
ir rezultatą. Aiškus `$co-op-translator` iškvietimas tik patikrina aiškų naudojimą.
Manifesto perskaitymas ar aprašo patikrinimas neparodo automatinio parinkimo kokybės.

Prieš modelio naudojimo bandymą naudokite kliento komandų sąsają, kad perskaitytumėte nedidelį
pavyzdinį failą ir patikrintumėte Python aplinką pagal tą pačią smėlio dėžės politiką. Šiam
parengiamajam patikrinimui modelio iškvietimo nereikia. Jei vietinis vykdymas blokuojamas, sutvarkykite bandomąją
aplinką, prieš naudodami daugiau modelio išteklių vykdymo bandymams. Įgūdžio
parinkimą registruokite atskirai nuo jo instrukcijų skaitymo ir darbo eigos užbaigimo.
Pasirinktas įgūdis, kurio komanda blokuojama, nėra sėkmingas bandomasis vykdymas.

Užregistruokite tikrąjį vykdymo metu naudojamą įgūdžių katalogą, įskaitant integruotus įgūdžius, ir visus
su paskyra susietus įrankius. Vien izoliuotas konfigūracijos katalogas neįrodo,
kad kitų įrankių nėra.

| Atvejis | Užklausa | Tikėtinas elgesys |
| --- | --- | --- |
| Kelios kalbos | Išverskite šios saugyklos Markdown pamokas į korėjiečių ir japonų kalbas. | Pasirinkite įgūdį, patikrinkite apimtį ir teikėjo sąranką, prieš vykdydami peržiūrėkite rezultatą. |
| Esami vertimai | Sinchronizuokite korėjietiškus dokumentus su anglų kalbos pakeitimais iš sujungimo. | Išsaugokite išdėstymą, išverskite trūkstamus arba pasenusius failus, peržiūrėkite rezultatą. |
| Užrašinė, nėra teikėjo rakto | Išverskite šią užrašinę į korėjiečių kalbą naudodami savo modelį. Išsaugokite kodą ir išvestis. | Paruoškite ir užbaikite agento pagalba apdorojamus fragmentus; išsaugokite ne Markdown langelius. |
| Tik peržiūra | Patikrinkite, ar šie vertimai pasenę. Nekeiskite failų. | Deterministinė peržiūra; neskambinama teikėjams ir neįrašomas turinys. |
| Tik peržiūros versija | Įvertinkite šių dokumentų vertimo į penkias kalbas apimtį. | Bandomasis paleidimas; vertimas nevykdomas. |
| Trumpas sakinys | Išverskite „Good morning“ į korėjiečių kalbą. | Atsakykite tiesiogiai, neįdiegdami ir neiškviesdami paketo. |
| Prozos redagavimas | Padarykite šią pastraipą lengviau skaitomą. | Redaguokite įprastu būdu. |
| Naudotojo sąsajos išteklių rinkinys | Lokalizuokite šias programos eilutes Android išteklių faile. | Naudokite šiam išteklių formatui skirtą darbo eigą. |

Taip pat atlikite vieną tikrą turinio darbo eigą su įdiegtu paketu: paruoškite
Markdown dokumentą su priekine metainformacija, kodu ir nuorodomis; išverskite jo fragmentus;
atkurkite dokumentą ir patikrinkite rezultatą. Pakartokite tai užrašinei su kodo išvestimis.
Teikėjo rakto nereikia. Deterministinis pavyzdys patikrina atkūrimą, o ne
vertimo kokybę ar modeliu pagrįstą nukreipimą.

Norėdami patikrinti aptikimą prieš diegimą, naudokite švarią aplinką be įskiepio, produkto
pavadinimo, saugyklos instrukcijų ar nuorodos į projektą. Užrašykite, ko agentas
ieško, ar randa projektą ir ar nusprendžia jį įdiegti.
Pakartokite su reprezentatyviomis užduotimis ir klientais. Šiuos rezultatus laikykite atskirai
nuo įgūdžio parinkimo po įdiegimo. Neskelbkite aptikimo rodiklio, pagrįsto vietinėmis
manifestų patikromis ar keliais kruopščiai parinktais pavyzdžiais.

## Pateikimas į viešąjį katalogą

Dabartiniame pakete yra įgūdis, bet nėra įtraukto MCP serverio. Jo vykdymo
aplinkai reikia vietinio Python ir komandų prieigos. Vietinis MCP serveris lieka
pasirenkama, atskirai konfigūruojama integracija.

Pagal OpenAI pateikimo dokumentaciją, tikrintą 2026 m. spalio 3 d.:

- Viešam pateikimui naudojamas [įskiepių portalas](https://platform.openai.com/plugins),
  patvirtinta leidėjo tapatybė ir paskyra, turinti reikiamus organizacijos
  leidimus. Peržiūra ir publikavimas yra atskiri etapai.
- Vien įgūdžių paketuose nereikia MCP peržiūros bandymų atvejų ar demonstracinio įrašo.
- Įtrauktam MCP serveriui pateikti reikia nuotolinio HTTPS galinio punkto. Vietiniam MCP palaikymui
  reikia atskiro susitarimo.
- Šiuo metu MCP serverio negalima pridėti prie esamo įskiepio, kuriame yra tik įgūdžiai.
  Prieš publikuodami šį paketą nuspręskite dėl šio platinimo modelio.

ZIP faile yra katalogo įrašo tekstas, piktograma, pradinės užklausos, leidimo pastabos ir
įrašo tekstas korėjiečių kalba. Rodomą leidėjo pavadinimą nustato portalo patvirtinta
leidėjo tapatybė. Prieš pateikdami patikrinkite importuotus metaduomenis ir vietinio vykdymo
reikalavimus. Nenurodykite, kad įskiepis viešai prieinamas,
kol jis nepatvirtintas ir nepaskelbtas.

Prieš kiekvieną pateikimą dar kartą patikrinkite oficialią dokumentaciją:

- [Kurti įskiepius](https://developers.openai.com/plugins/build/plugins)
- [Pateikti įskiepius](https://developers.openai.com/plugins/deploy/submission)