# Trikčių šalinimas

Naudokite šį puslapį, jei vertimo vykdymas netikėtai pavyksta, nepavyksta konfigūruojant arba pateikia išvestį, kurią reikia peržiūrėti.

## Pradėkite čia

1. Pirmiausia paleiskite tikslinę komandą, pvz., `translate -l "ko" -md`.
2. Pridėkite `-d` konsolės derinimo žurnalams.
3. Pridėkite `-s` kad derinimo žurnalai būtų išsaugoti aplanke `<root-dir>/logs/`.
4. Paleiskite `co-op-review` po vertimo, kad patikrintumėte, ar failai atnaujinti, jų struktūrą ir vietines nuorodas.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfigūravimo klaidos

### Nėra kalbos modelio teikėjo

Klaida:

```text
No language model configuration found.
```

Pataisymas:

- Sukonfigūruokite Azure OpenAI, OpenAI arba Anthropic.
- Patikrinkite, ar kintamieji nustatyti aplinkoje, kurioje vykdoma komanda.
- Jei naudojate vietoje, įrašykite juos į `.env` projekto šakniniame kataloge.

Žr. [Konfigūracija](configuration.md).

### Įspėjimas apie Image Analysis paslaugos teikimo nutraukimą

Šis įspėjimas reiškia, kad verčiant vaizdus naudojama Azure Vision Image Analysis 4.0. „Microsoft“ nutrauks jos teikimą 2028 m. rugsėjo 25 d. Esamus iškvietimus galima naudoti iki paslaugos teikimo nutraukimo. [Pasirinkite pakaitalą](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) savo vietinėje aplinkoje ir CI darbo eigose.

### Trūksta vaizdų teikėjo kredencialų

- Naudodami Document Intelligence Read, nustatykite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` ir `AZURE_AI_SERVICE_ENDPOINT`.
- Jei naudojate numatytąjį GPT-6.1 Terra teikėją, patikrinkite Azure OpenAI kredencialus ir diegimą. Jei diegimo nėra, patikrinkite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` sukonfigūruotame ištekliuje.
- Norėdami versti tik tekstą, naudokite `-md`, `-nb` arba abu.

### Neteisingas raktas arba galinis punktas

Požymiai gali būti `401`, užmaskuotos leidimų klaidos arba galinio punkto pasiekiamumo klaidos.

Pataisymas:

- Patikrinkite, ar raktas priklauso tam pačiam Azure ištekliui kaip ir galinis punktas.
- Jei naudojate `-img`.
- Patikrinkite, ar Azure OpenAI diegimo pavadinimas ir API versija atitinka jūsų diegimą.
- Paleiskite įjungę derinimo žurnalus: `translate -l "ko" -md -d -s`.

## Neišverstas nė vienas failas

Dažniausios priežastys:

- Pasirinktos vėliavėlės neatitinka jūsų failų.
- Jau yra išverstų failų.
- Šaltinio failai yra neįtrauktuose kataloguose.
- Komanda vykdoma ne iš projekto šakninio katalogo.

Patikrinimai:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Naudokite `--root-dir` kai komanda vykdoma ne iš projekto šakninio katalogo.

## Netikėtas nuorodų veikimas

Nuorodų perrašymas priklauso nuo pasirinktų turinio tipų:

- `-nb` įtraukti: bloknotų nuorodos gali nukreipti į išverstus bloknotus.
- `-nb` neįtraukti: bloknotų nuorodos gali likti nukreiptos į šaltinio bloknotus.
- `-img` įtraukti: vaizdų nuorodos gali nukreipti į išverstus vaizdus.
- `-img` neįtraukti: vaizdų nuorodos gali likti nukreiptos į šaltinio vaizdus.

Atlikite viso turinio vertimą, jei visos vidinės nuorodos turėtų teikti pirmenybę išverstiems failams:

```bash
translate -l "ko" -md -nb -img
```

Po vertimo peržiūrėkite nuorodas:

```bash
co-op-review -l "ko"
```

## Markdown atvaizdavimo problemos

Jei išverstas Markdown atvaizduojamas neteisingai:

- Patikrinkite, ar priekiniai metaduomenys prasideda ir baigiasi `---`.
- Patikrinkite, ar kodo aptvėrimo ženklų skaičius sutampa šaltinio ir išverstame faile.
- Paleiskite `co-op-review` kad aptiktumėte dažnas struktūros problemas.
- Jei išvestis sugadinta, iš naujo išverskite konkretų failą.

```bash
co-op-review -l "ko" --format github
```

## „GitHub Action“ paleistas, bet pull request nesukurtas

Jei `peter-evans/create-pull-request` praneša, kad šaka nėra pažengusi toliau už bazinę šaką, darbo eiga nerado failų, kuriuos būtų galima įtraukti į patvirtinimą.

Tikėtinos priežastys:

- Vertimo vykdymas nepateikė jokių pakeitimų.
- `.gitignore` neįtraukia `translations/`, `translated_images/`, arba išverstų bloknotų.
- `add-paths` neatitinka sugeneruotų išvesties katalogų.
- Vertimo veiksmas baigėsi anksčiau laiko.

Pataisymai:

1. Patikrinkite, ar sugeneruoti failai yra `translations/` arba `translated_images/`.
2. Patikrinkite, ar `.gitignore` neignoruoja sugeneruotų išvesčių.
3. Naudokite atitinkančias `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Laikinai pridėkite derinimo vėliavėles prie vertimo komandos:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Patikrinkite, ar darbo eigos leidimai apima:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Vertimo kokybė

Mašininį vertimą gali reikėti peržiūrėti žmogui. Naudokite `evaluate` tik jei norite eksperimentinio kokybės vertinimo ir mažo patikimumo atvejų taisymo darbo eigų.

!!! įspėjimas „Eksperimentinė“
    `evaluate` gali naudoti taisyklėmis ir LLM pagrįstas patikras, o jo vertinimo modelis ir metaduomenų veikimas gali keistis. Neįtraukite jo į privalomas CI patikras, nebent jūsų darbo eiga pritaikyta tokiems pakeitimams.

Deterministinėms CI patikroms naudokite `co-op-review` vietoj to.