# Odpravljanje težav

To stran uporabite, kadar se prevajanje nepričakovano uspešno zaključi, odpove med konfiguracijo ali ustvari izhod, ki ga je treba pregledati.

## Začnite tukaj

1. Najprej zaženite ciljno usmerjen ukaz, na primer `translate -l "ko" -md`.
2. Dodajte `-d` za razhroščevalne dnevnike v konzoli.
3. Dodajte `-s` za shranjevanje razhroščevalnih dnevnikov v `<root-dir>/logs/`.
4. Po prevajanju zaženite `co-op-review` in preverite ažurnost, strukturo ter lokalne povezave.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Napake konfiguracije

### Ni ponudnika jezikovnega modela

Napaka:

```text
No language model configuration found.
```

Popravek:

- Konfigurirajte Azure OpenAI, OpenAI ali Anthropic.
- Preverite, ali so spremenljivke v okolju, v katerem se izvaja ukaz.
- Za lokalno uporabo jih dodajte v `.env` v korenski mapi projekta.

Oglejte si [Konfiguracija](configuration.md).

### Opozorilo o ukinitvi analize slik

Opozorilo pomeni, da prevajanje slik uporablja Azure Vision Image Analysis 4.0. Microsoft ga bo ukinil 25. septembra 2028. Obstoječe klice bo mogoče uporabljati do ukinitve. [Izberite nadomestno rešitev](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) v lokalnem okolju in potekih dela CI.

### Manjkajo poverilnice ponudnika slik

- Za Document Intelligence Read nastavite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` in `AZURE_AI_SERVICE_ENDPOINT`.
- Za privzetega ponudnika GPT-6.1 Terra preverite poverilnice in uvedbo za Azure OpenAI. Če uvedba manjka, preverite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` v konfiguriranem viru.
- Če želite prevajati samo besedilo, uporabite `-md`, `-nb` ali oboje.

### Neveljaven ključ ali končna točka

Med simptomi so lahko `401`, redigirane napake glede dovoljenj ali napake pri dostopu do končne točke.

Popravek:

- Preverite, ali ključ pripada istemu viru Azure kot končna točka.
- Pri uporabi preverite, ali vir podpira izbranega ponudnika slik `-img`.
- Preverite, ali se ime uvedbe Azure OpenAI in različica API-ja ujemata z vašo uvedbo.
- Zaženite z razhroščevalnimi dnevniki: `translate -l "ko" -md -d -s`.

## Nobena datoteka ni bila prevedena

Pogosti vzroki:

- Izbrane zastavice se ne ujemajo z vašimi datotekami.
- Prevedene datoteke že obstajajo.
- Izvorne datoteke so v izključenih imenikih.
- Ukaz se izvaja iz napačne korenske mape projekta.

Preverjanja:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Uporabite `--root-dir` če ukaz zaženete zunaj korenske mape projekta.

## Nepričakovano delovanje povezav

Prepisovanje povezav je odvisno od izbranih vrst vsebine:

- `-nb` vključeno: povezave v zvezkih lahko kažejo na prevedene zvezke.
- `-nb` izključeno: povezave v zvezkih lahko še naprej kažejo na izvorne zvezke.
- `-img` vključeno: povezave do slik lahko kažejo na prevedene slike.
- `-img` izključeno: povezave do slik lahko še naprej kažejo na izvorne slike.

Če želite, da imajo vse notranje povezave prednostno usmeritev na prevedene izhode, zaženite prevajanje celotne vsebine:

```bash
translate -l "ko" -md -nb -img
```

Po prevajanju preglejte povezave:

```bash
co-op-review -l "ko"
```

## Težave z upodabljanjem Markdowna

Če se prevedeni Markdown ne upodobi pravilno:

- Preverite, ali se začetna in končna oznaka začetnih metapodatkov ujemata z `---`.
- Preverite, ali se število oznak blokov kode ujema med izvorno in prevedeno datoteko.
- Zaženite `co-op-review` da odkrijete pogoste težave s strukturo.
- Če je bil izhod poškodovan, znova prevedite zadevno datoteko.

```bash
co-op-review -l "ko" --format github
```

## Dejanje GitHub se je izvedlo, vendar zahteva za pridružitev ni bila ustvarjena

Če `peter-evans/create-pull-request` poroča, da veja nima sprememb glede na osnovno vejo, potek dela ni našel datotek za potrditev.

Verjetni vzroki:

- Prevajanje ni ustvarilo nobenih sprememb.
- `.gitignore` izključuje `translations/`, `translated_images/`, ali prevedene zvezke.
- `add-paths` se ne ujema z ustvarjenimi izhodnimi imeniki.
- Korak prevajanja se je predčasno končal.

Popravki:

1. Preverite, ali ustvarjene datoteke obstajajo v `translations/` ali `translated_images/`.
2. Preverite, ali `.gitignore` ne prezre ustvarjenih izhodov.
3. Uporabite ustrezne `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Začasno dodajte razhroščevalne zastavice ukazu za prevajanje:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Preverite, ali dovoljenja poteka dela vključujejo:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kakovost prevoda

Strojne prevode bo morda treba pregledati. Uporabite `evaluate` samo, če želite eksperimentalno ocenjevanje kakovosti in poteke dela za popravljanje rezultatov z nizko stopnjo zaupanja.

!!! opozorilo "Eksperimentalno"
    `evaluate` lahko uporablja preverjanja na podlagi pravil in jezikovnih modelov, njegov model ocenjevanja in delovanje metapodatkov pa se lahko spremenita. Ne vključujte ga v obvezne kontrolne točke CI, razen če je vaš potek dela pripravljen na spremembe.

Za deterministična preverjanja CI uporabite `co-op-review` namesto tega.