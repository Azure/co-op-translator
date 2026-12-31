# Tõrkeotsing

Kasuta seda lehte, kui tõlkimine õnnestub ootamatult, konfiguratsiooni ajal ebaõnnestub või annab tulemuse, mis vajab ülevaatamist.

## Alustamine

1. Käivita esmalt sihitud käsk, näiteks `translate -l "ko" -md`.
2. Lisa `-d` konsooli silumislogide jaoks.
3. Lisa `-s` silumislogide salvestamiseks asukohta `<root-dir>/logs/`.
4. Käivita `co-op-review` pärast tõlkimist, et kontrollida ajakohasust, struktuuri ja kohalikke linke.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Konfiguratsioonivead

### Keelemudeli pakkuja puudub

Viga:

```text
No language model configuration found.
```

Lahendus:

- Seadista Azure OpenAI, OpenAI või Anthropic.
- Veendu, et muutujad oleksid käsu käivitamise keskkonnas saadaval.
- Kohalikuks kasutamiseks lisa need faili `.env` projekti juurkaustas.

Vaata jaotist [Konfiguratsioon](configuration.md).

### Image Analysisi kasutuselt kõrvaldamise hoiatus

Hoiatus tähendab, et piltide tõlkimisel kasutatakse Azure Vision Image Analysis 4.0 teenust. Microsoft lõpetab selle kasutamise 25. septembril 2028. Olemasolevaid päringuid saab kasutada kuni teenuse kasutuselt kõrvaldamiseni. [Vali asendus](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) oma kohalikus keskkonnas ja CI töövoogudes.

### Pilditeenuse pakkuja mandaadid puuduvad

- Document Intelligence Readi puhul määra `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` ja `AZURE_AI_SERVICE_ENDPOINT`.
- GPT-6.1 Terra vaikepakkuja puhul kontrolli Azure OpenAI mandaate ja juurutust. Kui juurutus puudub, kontrolli seadistatud ressursis `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` .
- Ainult teksti tõlkimiseks kasuta `-md`, `-nb` või mõlemat.

### Vigane võti või lõpp-punkt

Sümptomiteks võivad olla `401`, varjatud õiguste vead või lõpp-punktile juurdepääsu vead.

Lahendus:

- Veendu, et võti kuulub lõpp-punktiga samale Azure’i ressursile.
- Kui kasutad valitud pilditeenuse pakkujat, veendu, et ressurss seda toetab `-img`.
- Veendu, et Azure OpenAI juurutuse nimi ja API versioon vastavad sinu juurutusele.
- Käivita silumislogidega: `translate -l "ko" -md -d -s`.

## Ühtegi faili ei tõlgitud

Levinud põhjused:

- Valitud lipud ei sobi sinu failidega.
- Olemasolevad tõlgitud failid on juba olemas.
- Lähtefailid asuvad välistatud kataloogides.
- Käsk käivitatakse valest projekti juurkaustast.

Kontrolli järgmist:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Kasuta `--root-dir` kui käsk käivitatakse väljaspool projekti juurkausta.

## Ootamatu linkide käitumine

Linkide ümberkirjutamine sõltub valitud sisutüüpidest:

- `-nb` kaasatud: sülearvutite lingid võivad viidata tõlgitud sülearvutitele.
- `-nb` välistatud: sülearvutite lingid võivad jääda viitama lähtesülearvutitele.
- `-img` kaasatud: pildilingid võivad viidata tõlgitud piltidele.
- `-img` välistatud: pildilingid võivad jääda viitama lähtepiltidele.

Kui soovid, et kõik siselingid eelistaksid tõlgitud väljundeid, käivita kogu sisu tõlkimine:

```bash
translate -l "ko" -md -nb -img
```

Vaata lingid pärast tõlkimist üle:

```bash
co-op-review -l "ko"
```

## Markdowni renderdamise probleemid

Kui tõlgitud Markdown renderdatakse valesti:

- Kontrolli, et esiküljeandmed algaksid ja lõpeksid markeriga `---`.
- Kontrolli, et koodiplokkide piirimarkerite arv lähte- ja tõlgitud failides oleks sama.
- Käivita `co-op-review` levinud struktuuriprobleemide leidmiseks.
- Kui väljund on rikutud, tõlgi konkreetne fail uuesti.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action käivitus, kuid pull requesti ei loodud

Kui `peter-evans/create-pull-request` annab teada, et haru pole baasharust ees, ei leidnud töövoog ühtegi sissekandmiseks mõeldud faili.

Tõenäolised põhjused:

- Tõlkimine ei tekitanud muudatusi.
- `.gitignore` välistab `translations/`, `translated_images/`, või tõlgitud sülearvutid.
- `add-paths` ei vasta genereeritud väljundkataloogidele.
- Tõlkimise etapp lõpetati enneaegselt.

Lahendused:

1. Veendu, et genereeritud failid oleksid asukohas `translations/` või `translated_images/`.
2. Veendu, et `.gitignore` ei välistaks genereeritud väljundeid.
3. Kasuta sobivaid `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Lisa ajutiselt tõlkekäsule silumislipud:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Veendu, et töövoo õigused hõlmaksid järgmist:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Tõlkekvaliteet

Masintõlked võivad vajada inimese ülevaatust. Kasuta `evaluate` ainult siis, kui soovid katsetada kvaliteedihindamist ja madala usaldusväärsusega tulemuste parandamise töövooge.

!!! hoiatus "Eksperimentaalne"
    `evaluate` saab kasutada reeglipõhiseid ja LLM-põhiseid kontrolle ning selle hindamismudel ja metaandmete käitumine võivad muutuda. Ära lisa seda nõutavatesse CI-kontrollidesse, kui su töövoog pole muudatusteks valmis.

Deterministlike CI-kontrollide jaoks kasuta `co-op-review` selle asemel.