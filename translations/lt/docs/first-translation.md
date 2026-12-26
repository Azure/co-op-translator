# Išverskite, redaguokite ir peržiūrėkite nedidelį projektą

Pradėkite nuo dviejų trumpų Markdown failų ir vienos tikslinės kalbos. Sužinosite, kur įrašomi vertimai, kas nutinka pasikeitus šaltiniui ir kaip patikrinti rezultatą.

## Užfiksuoti rezultatai

Pavyzdys vykdytas 2026 m. rugsėjo 19 d. naudojant Co-op Translator 0.21.0 ir Azure OpenAI (`gpt-5-mini`). Nepakeistos CLI komandos buvo iškviestos per Click `CliRunner` naudojant sukompiliuotą wheel paketą ir esamas Python priklausomybes.

| Veiksmas | Rezultatas |
| --- | --- |
| Peržiūra | Išeities kodas 0; modelio vertimas neprašytas |
| Pradinis vertimas | Išeities kodas 0; 27,36 sekundės |
| Pradinė peržiūra | Išeities kodas 0 |
| Redaguokite README ir peržiūrėkite | Išeities kodas 1; aptiktas pasenęs vertimas |
| Atnaujinkite vertimą | Išeities kodas 0; 22,17 sekundės |
| Peržiūra po atnaujinimo | Išeities kodas 0; klaidų ar įspėjimų nėra |
| Nepakeistas vadovas | Prieš ir po README atnaujinimo baitai identiški |
| Vykdykite dar kartą | Visų vertimo failų maišos sutampa |

Tai atskirų vykdymų matavimai, o ne našumo garantijos. Sąrankos laikas neįtrauktas; teikėjo sąnaudos nebuvo matuojamos. Vykdant dar kartą be pakeitimų vis tiek gali būti tikrinama teikėjo būsena.

Peržiūrėkite [pradinį vertimą](../../../docs/assets/demo/before.txt), [atnaujintą vertimą](../../../docs/assets/demo/after.txt), [visą vertimų skirtumą](../../../docs/assets/demo/update.diff), [pasenusio vertimo peržiūrą](../../../docs/assets/demo/review-stale.txt), [galutinę peržiūrą](../../../docs/assets/demo/review-after.txt)ir [vykdymo informaciją](../../../docs/assets/demo/results.json). Verčiant visą failą gali pasikeisti ir kitos formuluotės, kaip matyti užfiksuotame skirtume. Abiejuose tekstiniuose artefaktuose paliktas sugeneruotas atsakomybės atsisakymas.

Žmogaus peržiūra vis dar svarbi: užfiksuotame atnaujinime panaudota `[사용 가이드](guide.md)을`; korėjietiška dalelytė turėtų būti `[사용 가이드](guide.md)를`. Tekstiniai artefaktai išsaugo šį rezultatą, o ne pateikia redaguotą vertimą kaip modelio išvestį. Struktūrinė peržiūra sėkminga, nepaisant šios formuluotės problemos.

## 1. Paruoškite nedidelį aplanką

Naudokite Python 3.11–3.14 ir [virtualiosios aplinkos sąrankos instrukcijas](configuration.md#local-runtime-setup). Toliau nurodyta versija leidžia atkartoti užfiksuotą 0.21.0 pavyzdį; tai nėra rekomenduojama versija naujam projektui. Norėdami pradėti naują sąranką, vadovaukitės konfigūravimo vadovu. [Agentų darbo eigos](agents.md) reikalauja 0.22.0 arba naujesnės versijos.

Norėdami atkartoti šį pavyzdį, įdiekite užfiksuotą versiją:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Atsisiųskite [README.txt](../../../docs/assets/demo/README.txt) ir [guide.txt](../../../docs/assets/demo/guide.txt) į šį aplanką, išsaugodami juos kaip `README.md` ir `guide.md`. Tai nedideli išgalvoto projekto dokumentai; diegti jokios programos nereikia.

README faile yra kodo blokas ir nuoroda į `guide.md`. Paskutinis jo sakinys:

```text
Notes are saved locally.
```

Šiame aplanke palikite tik šiuos du šaltinio dokumentus. Visas toliau pateiktas komandas vykdykite aplanke `translation-demo` ; jos veikia Bash ir PowerShell aplinkose.

## 2. Peržiūrėkite neturėdami prisijungimo duomenų

```bash
translate -l "ko" -md --dry-run
```

Peržiūra įvertina vertimo darbų apimtį, nesikreipdama į modelį ir neįrašydama vertimų. Žetonų skaičiaus įverčiai nėra sąskaitos suma. Pirmą kartą vykdant abi Markdown rinkmenos turėtų būti nurodytos kaip nauji darbai.

## 3. Pasirinkite teikėją ir išverskite

Sukonfigūruokite vieną teikėją vadovaudamiesi [konfigūravimo vadovu](configuration.md): Azure OpenAI, OpenAI arba Anthropic. Tekstiniam vertimui naudojant OpenAI ar Anthropic Azure paskyros nereikia. Šiame pavyzdyje vaizdų paslaugų nereikia.

Jei naudojate vietinį `.env` failą, įtraukite `.env` į šio aplanko `.gitignore`. Vertimo užklausoms naudojama jūsų teikėjo paskyra, todėl gali būti taikomi mokesčiai.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Atidarykite `translations/ko/README.md` ir `translations/ko/guide.md`. Patikrinkite korėjietišką formuluotę, kodo bloką ir nuorodą iš išversto README į išverstą vadovą. Išvesties formuluotė priklauso nuo modelio.

`co-op-review` tikrina aktualumą, struktūrą ir vietines nuorodas. Sėkmingas patikrinimas negarantuoja kalbinio tikslumo. Prieš tęsdami ištaisykite visas nurodytas klaidas.

Užfiksuokite sėkmingą pradinę būseną naudodami Git (jei reikia, pirmiausia sukonfigūruokite savo Git tapatybę):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Pakeiskite šaltinį

Faile `README.md`pakeiskite `Notes are saved locally.` į:

```text
Notes are saved locally as Markdown files.
```

Palikite `guide.md` nepakeistą. Tada vykdykite:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Peržiūra turėtų nurodyti, kad README vertimas pasenęs, ir baigtis nesėkmingai. Tai numatyta tarpinė būsena. Peržiūros metu turėtų būti aptiktas pasikeitusio README vertimo darbas.

## 5. Atnaujinkite ir peržiūrėkite skirtumą

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Peržiūrėkite tikrąjį skirtumą: pagal numatytuosius nustatymus CLI iš naujo verčia pakeistą failą, todėl modelis gali pakeisti ir kitas to failo formuluotes. Nepakeisto vadovo skirtumų neturėtų būti. Peržiūra nebeturėtų nurodyti, kad README pasenęs; išnagrinėkite kitus radinius, užuot juos ignoravę.

Norint išsaugoti žmogaus atliktus Markdown pakeitimus blokų lygmeniu, reikia pasirenkamo vertimo būsenos teikėjo, naudojamo su [Python API](api.md). Šios CLI komandos jo neįjungia.

## 6. Vykdykite dar kartą be pakeitimų

Patvirtinkite atnaujintą šaltinį ir vertimą:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Kai vertimai aktualūs, o konfigūracija nepasikeitusi, vertėjas praleidžia failus. Paskutinė Git komanda neturėtų pateikti skirtumų ir turėtų baigtis sėkmingai.

## Tolesni veiksmai

- [Išverskite tik README ir atidarykite užklausą sujungti pakeitimus](github-actions.md#your-first-readme-translation-pr).
- [Pasirinkite CLI, Python API arba MCP](workflows.md).
- [Praneškite apie vertimo problemą nerašydami kodo](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).