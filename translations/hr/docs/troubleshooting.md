# Otklanjanje poteškoća

Ovu stranicu upotrijebite kada se izvođenje prijevoda neočekivano uspije, ne uspije tijekom konfiguracije ili proizvede izlaz koji treba pregledati.

## Započnite ovdje

1. Najprije pokrenite ciljanu naredbu, kao što je `translate -l "ko" -md`.
2. Dodajte `-d` za zapisnike za otklanjanje pogrešaka u konzoli.
3. Dodajte `-s` za spremanje zapisnika za otklanjanje pogrešaka u `<root-dir>/logs/`.
4. Pokrenite `co-op-review` nakon prevođenja kako biste provjerili ažurnost, strukturu i lokalne poveznice.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Pogreške konfiguracije

### Nema davatelja jezičnog modela

Pogreška:

```text
No language model configuration found.
```

Rješenje:

- Konfigurirajte Azure OpenAI, OpenAI ili Anthropic.
- Provjerite jesu li varijable dostupne u okruženju u kojem se izvršava naredba.
- Za lokalnu upotrebu stavite ih u `.env` u korijenski direktorij projekta.

Pogledajte [Konfiguraciju](configuration.md).

### Upozorenje o povlačenju Image Analysis iz upotrebe

Upozorenje znači da se za prevođenje slika upotrebljava Azure Vision Image Analysis 4.0. Microsoft će ga povući iz upotrebe 25. rujna 2028. Postojeće pozive moguće je nastaviti upotrebljavati do tada. [Odaberite zamjenu](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) u lokalnom okruženju i CI tijekovima rada.

### Nedostaju vjerodajnice davatelja obrade slika

- Za Document Intelligence Read postavite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` i `AZURE_AI_SERVICE_ENDPOINT`.
- Za zadani davatelj GPT-6.1 Terra provjerite vjerodajnice za Azure OpenAI i implementaciju. Ako implementacija nedostaje, provjerite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` na konfiguriranom resursu.
- Za prevođenje samo teksta upotrijebite `-md`, `-nb` ili oboje.

### Nevažeći ključ ili krajnja točka

Simptomi mogu uključivati `401`, redigirane pogreške dopuštenja ili pogreške pristupa krajnjoj točki.

Rješenje:

- Provjerite pripada li ključ istom resursu Azure kao i krajnja točka.
- Provjerite podržava li resurs odabranog davatelja obrade slika kada upotrebljavate `-img`.
- Provjerite podudaraju li se naziv implementacije Azure OpenAI i verzija API-ja s vašom implementacijom.
- Pokrenite naredbu sa zapisnicima za otklanjanje pogrešaka: `translate -l "ko" -md -d -s`.

## Nijedna datoteka nije prevedena

Česti uzroci:

- Odabrane zastavice ne odgovaraju vašim datotekama.
- Prevedene datoteke već postoje.
- Izvorne datoteke nalaze se u isključenim direktorijima.
- Naredba se pokreće iz pogrešnog korijenskog direktorija projekta.

Provjere:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Upotrijebite `--root-dir` kada se naredba pokreće izvan korijenskog direktorija projekta.

## Neočekivano ponašanje poveznica

Prepisivanje poveznica ovisi o odabranim vrstama sadržaja:

- `-nb` uključeno: poveznice bilježnica mogu voditi do prevedenih bilježnica.
- `-nb` isključeno: poveznice bilježnica mogu i dalje voditi do izvornih bilježnica.
- `-img` uključeno: poveznice slika mogu voditi do prevedenih slika.
- `-img` isključeno: poveznice slika mogu i dalje voditi do izvornih slika.

Pokrenite prevođenje cijelog sadržaja ako želite da sve interne poveznice daju prednost prevedenim izlaznim datotekama:

```bash
translate -l "ko" -md -nb -img
```

Nakon prevođenja pregledajte poveznice:

```bash
co-op-review -l "ko"
```

## Problemi s prikazom Markdowna

Ako se prevedeni Markdown ne prikazuje ispravno:

- Provjerite počinju li i završavaju li metapodaci zaglavlja s `---`.
- Provjerite podudara li se broj blokova koda omeđenih ogradama u izvornim i prevedenim datotekama.
- Pokrenite `co-op-review` kako biste otkrili česte probleme sa strukturom.
- Ponovno prevedite određenu datoteku ako je izlaz oštećen.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action se pokrenuo, ali zahtjev za povlačenje nije izrađen

Ako `peter-evans/create-pull-request` prijavi da grana nije ispred osnovne grane, tijek rada nije pronašao datoteke za predaju.

Vjerojatni uzroci:

- Izvođenje prijevoda nije proizvelo promjene.
- `.gitignore` isključuje `translations/`, `translated_images/`, odnosno prevedene bilježnice.
- `add-paths` ne odgovara generiranim izlaznim direktorijima.
- Korak prevođenja prerano je završio.

Rješenja:

1. Provjerite postoje li generirane datoteke u `translations/` ili `translated_images/`.
2. Provjerite `.gitignore` ne zanemaruje generirane izlazne datoteke.
3. Upotrijebite odgovarajuće `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Privremeno dodajte zastavice za otklanjanje pogrešaka naredbi za prevođenje:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Provjerite obuhvaćaju li dopuštenja tijeka rada sljedeće:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kvaliteta prijevoda

Strojni prijevodi možda zahtijevaju ljudski pregled. Upotrijebite `evaluate` samo ako želite eksperimentalno ocjenjivanje kvalitete i tijekove rada za ispravke prijevoda s niskom razinom pouzdanosti.

!!! Upozorenje "Eksperimentalno"
    `evaluate` može upotrebljavati provjere temeljene na pravilima i LLM-u, a njegov model bodovanja i ponašanje metapodataka mogu se promijeniti. Nemojte ga uključivati u obavezne CI provjere osim ako je vaš tijek rada pripremljen za promjene.

Za determinističke CI provjere upotrijebite `co-op-review` umjesto toga.