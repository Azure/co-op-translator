# Tõlgi, muuda ja vaata üle väike projekt

Alusta kahe lühikese Markdown-faili ja ühe sihtkeelega. Näed, kuhu tõlked kirjutatakse, mis juhtub lähtefaili muutmisel ja kuidas tulemust kontrollida.

## Salvestatud tulemused

Näide käivitati 19. septembril 2026 versiooniga Co-op Translator 0.21.0 ja Azure OpenAI (`gpt-5-mini`). Muutmata CLI-käsud käivitati Clicki `CliRunner` abil, kasutades ehitatud wheel-paketti ja olemasolevaid Pythoni sõltuvusi.

| Samm | Tulemus |
| --- | --- |
| Eelvaade | Lõppkood 0; mudeltõlget ei taotletud |
| Esialgne tõlge | Lõppkood 0; 27,36 sekundit |
| Esialgne ülevaatus | Lõppkood 0 |
| Muuda README-d ja vaata üle | Lõppkood 1; tuvastati aegunud tõlge |
| Uuenda tõlget | Lõppkood 0; 22,17 sekundit |
| Ülevaatus pärast uuendamist | Lõppkood 0; vigu ega hoiatusi pole |
| Muutmata juhend | Identsed baidid enne ja pärast README uuendamist |
| Käivita uuesti | Kõigi tõlkefailide räsi on sama |

Need on üksikute käivituste mõõtmistulemused, mitte jõudlusgarantiid. Seadistamisele kulunud aeg ei sisaldu; teenusepakkujale tehtud makseid ei mõõdetud. Muutmata käivitus võib siiski teha teenusepakkuja tervisekontrolli.

Vaata [esialgset tõlget](../../../docs/assets/demo/before.txt), [uuendatud tõlget](../../../docs/assets/demo/after.txt), [kogu tõlke diffi](../../../docs/assets/demo/update.diff), [aegunud tõlke ülevaatust](../../../docs/assets/demo/review-stale.txt), [lõplikku ülevaatust](../../../docs/assets/demo/review-after.txt)ja [käivituse üksikasju](../../../docs/assets/demo/results.json). Kogu faili tõlkimisel võib muutuda ka muu sõnastus, nagu näitab salvestatud diff. Mõlemad tekstiartefaktid säilitavad genereeritud lahtiütluse.

Inimese tehtud ülevaatus on endiselt oluline: salvestatud uuenduses kasutatakse `[사용 가이드](guide.md)을`; koreakeelne partiklit tuleks kasutada kujul `[사용 가이드](guide.md)를`. Tekstiartefaktid säilitavad selle väljundi, mitte ei esita muudetud tõlget mudeli väljundina. Struktuurikontroll läbitakse sellest sõnastusprobleemist hoolimata.

## 1. Valmista ette väike kaust

Kasuta Python 3.11–3.14 ja [virtuaalkeskkonna seadistust](configuration.md#local-runtime-setup). Allolev versioonipiirang võimaldab korrata salvestatud 0.21.0 näidet; uue projekti jaoks pole see soovitatav versioon. Uue seadistuse puhul järgi konfiguratsioonijuhendit. [Agenditöövood](agents.md) vajavad versiooni 0.22.0 või uuemat.

Selle näite kordamiseks installi näites kasutatud versioon:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Laadi alla [README.txt](../../../docs/assets/demo/README.txt) ja [guide.txt](../../../docs/assets/demo/guide.txt) sellesse kausta, salvestades need nimega `README.md` ja `guide.md`. Need on väikesed väljamõeldud projektidokumendid; rakendust pole vaja installida.

README sisaldab koodiplokki ja linki failile `guide.md`. Selle viimane lause on:

```text
Notes are saved locally.
```

Hoia selles kaustas ainult neid kahte lähtedokumenti. Kõik järgmised käsud käivita kaustas `translation-demo` ja need töötavad Bashis ja PowerShellis.

## 2. Eelvaade ilma autentimisandmeteta

```bash
translate -l "ko" -md --dry-run
```

Eelvaade hindab tõlketöö mahtu mudelit kasutamata ja tõlkeid kirjutamata. Tähiste arvul põhinev hinnang ei ole maksumuse kalkulatsioon. Esimene käivitus peaks tuvastama mõlemad Markdown-failid uue tööna.

## 3. Vali teenusepakkuja ja tõlgi

Seadista üks teenusepakkuja, järgides [seadistusjuhendit](configuration.md): Azure OpenAI, OpenAI või Anthropic. OpenAI ja Anthropicuga teksti tõlkimiseks pole Azure'i kontot vaja. Selle näite jaoks pole pilditeenuseid tarvis.

Kui kasutad kohalikku `.env` faili, lisa `.env` selle kausta `.gitignore`. Tõlkepäringud kasutavad sinu teenusepakkuja kontot ja võivad olla tasulised.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Ava `translations/ko/README.md` ja `translations/ko/guide.md`. Kontrolli koreakeelset sõnastust, koodiplokki ja tõlgitud README-st tõlgitud juhendile viivat linki. Väljundi sõnastus sõltub mudelist.

`co-op-review` kontrollib ajakohasust, struktuuri ja kohalikke linke. Läbitud kontroll ei kinnita keelelist täpsust. Enne jätkamist lahenda kõik teatatud vead.

Salvesta edukas lähteolek Gitiga (vajaduse korral seadista esmalt oma Giti identiteet):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Muuda lähtefaili

Failis `README.md`asenda `Notes are saved locally.` järgmisega:

```text
Notes are saved locally as Markdown files.
```

Jäta `guide.md` muutmata. Seejärel käivita:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Ülevaatus peaks teatama, et README tõlge on aegunud, ja lõppema ebaõnnestunult. See on oodatud vaheolek. Eelvaade peaks näitama, et muudetud README vajab tööd.

## 5. Uuenda ja vaata diff üle

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Vaata tegelik diff üle: vaikimisi tõlgib CLI muudetud faili uuesti, seega võib mudel muuta ka selle faili muud sõnastust. Muutmata juhendis ei tohiks diffi olla. Ülevaatus ei tohiks enam teatada README aegumisest; uuri muid leide, mitte ära ignoreeri neid.

Inimese tehtud Markdowni muudatuste plokitasemel säilitamiseks on vaja valikulist tõlkeoleku pakkujat [Pythoni API-s](api.md). Need CLI-käsud seda ei luba.

## 6. Käivita uuesti ilma muudatusteta

Kinnita uuendatud lähtefail ja tõlge:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Kui tõlked on ajakohased ja konfiguratsioon muutmata, jätab tõlkija failid vahele. Viimane Git-käsk ei tohiks näidata diffi ja peaks edukalt lõppema.

## Järgmised sammud

- [Tõlgi ainult README ja ava pull request](github-actions.md#your-first-readme-translation-pr).
- [Vali CLI, Pythoni API või MCP](workflows.md).
- [Teata tõlkeprobleemist ilma koodi kirjutamata](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).