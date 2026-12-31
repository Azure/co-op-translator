# Prevedite, uredite i pregledajte mali projekt

Započnite s dvjema kratkim Markdown datotekama i jednim ciljnim jezikom. Vidjet ćete gdje se zapisuju prijevodi, što se događa kad se izvor promijeni i kako provjeriti rezultat.

## Zabilježeni rezultati

Primjer je pokrenut 19. rujna 2026. uz Co-op Translator 0.21.0 i Azure OpenAI (`gpt-5-mini`). Neizmijenjene naredbe CLI-ja pozvane su putem Clickova `CliRunner` koristeći izgrađeni wheel i postojeće Pythonove ovisnosti.

| Korak | Rezultat |
| --- | --- |
| Pretpregled | Izlazni status 0; nije zatražen prijevod modelom |
| Početni prijevod | Izlazni status 0; 27,36 sekundi |
| Početni pregled | Izlazni status 0 |
| Uredite README i pregledajte | Izlazni status 1; otkriven je zastarjeli prijevod |
| Ažuriranje prijevoda | Izlazni status 0; 22,17 sekundi |
| Pregled nakon ažuriranja | Izlazni status 0; nema pogrešaka ni upozorenja |
| Neizmijenjeni vodič | Identični bajtovi prije i nakon ažuriranja README-ja |
| Ponovno pokretanje | Izlazni status 0; identični sažeci za sve datoteke prijevoda |

Ovo su mjerenja pojedinačnih izvođenja, a ne jamstva performansi. Vrijeme postavljanja nije uključeno; troškovi pružatelja usluge nisu mjereni. Čak i neizmijenjeno pokretanje može provjeriti dostupnost pružatelja usluge.

Pregledajte [početni prijevod](../../../docs/assets/demo/before.txt), [ažurirani prijevod](../../../docs/assets/demo/after.txt), [cjelovitu razliku prijevoda](../../../docs/assets/demo/update.diff), [zastarjeli pregled](../../../docs/assets/demo/review-stale.txt), [završni pregled](../../../docs/assets/demo/review-after.txt), kao i [pojedinosti izvođenja](../../../docs/assets/demo/results.json). Prijevod cijele datoteke može promijeniti i druge formulacije, kao što pokazuje zabilježena razlika. Oba tekstualna artefakta zadržavaju generiranu izjavu o odricanju od odgovornosti.

Ljudski pregled i dalje je važan: zabilježeno ažuriranje upotrebljava `[사용 가이드](guide.md)을`; uz korejsku riječ trebao bi stajati nastavak `[사용 가이드](guide.md)를`. Tekstualni artefakti čuvaju ovaj izlaz, umjesto da uređeni prijevod prikazuju kao izlaz modela. Strukturni pregled prolazi unatoč ovom problemu s formulacijom.

## 1. Pripremite malu mapu

Koristite Python 3.11–3.14 i [postavljanje virtualnog okruženja](configuration.md#local-runtime-setup). Verzija u nastavku reproducira zabilježeni primjer s verzijom 0.21.0; to nije preporučena verzija za novi projekt. Za novo postavljanje slijedite vodič za konfiguraciju. [Tijekovi rada agenata](agents.md) zahtijevaju verziju 0.22.0 ili noviju.

Da biste reproducirali ovaj primjer, instalirajte zabilježenu verziju:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Preuzmite [README.txt](../../../docs/assets/demo/README.txt) i [guide.txt](../../../docs/assets/demo/guide.txt) u ovu mapu i spremite ih kao `README.md` i `guide.md`. To su mali izmišljeni projektni dokumenti; instalacija aplikacije nije potrebna.

README sadrži blok koda i poveznicu na `guide.md`. Njegova završna rečenica glasi:

```text
Notes are saved locally.
```

U ovoj mapi zadržite samo ta dva izvorna dokumenta. Sve naredbe u nastavku pokrenite unutar `translation-demo` i rade u Bashu i PowerShellu.

## 2. Pretpregled bez vjerodajnica

```bash
translate -l "ko" -md --dry-run
```

Pretpregled procjenjuje količinu posla prevođenja bez pozivanja modela ni zapisivanja prijevoda. Procjene tokena nisu ponuda cijene. Prvo pokretanje trebalo bi prepoznati obje Markdown datoteke kao novi posao.

## 3. Odaberite pružatelja usluge i prevedite

Konfigurirajte jednog pružatelja usluge pomoću [vodiča za konfiguraciju](configuration.md): Azure OpenAI, OpenAI ili Anthropic. Za prevođenje teksta putem OpenAI-ja ili Anthropica nije potreban Azure račun. Za ovaj primjer nisu potrebne slikovne usluge.

Ako koristite lokalnu `.env` datoteku, dodajte `.env` u ovu mapu `.gitignore`. Pozivi za prevođenje koriste vaš račun kod pružatelja usluge i mogu uzrokovati troškove.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Otvorite `translations/ko/README.md` i `translations/ko/guide.md`. Provjerite korejski tekst, blok koda i poveznicu iz prevedenog README-ja na prevedeni vodič. Formulacije u izlazu razlikuju se ovisno o modelu.

`co-op-review` provjerava ažurnost, strukturu i lokalne poveznice. Uspješan rezultat ne jamči jezičnu točnost. Prije nastavka riješite sve prijavljene pogreške.

Zabilježite uspješno početno stanje pomoću Gita ((ako je potrebno, najprije konfigurirajte svoj identitet u Gitu)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Promijenite izvor

U `README.md`zamijenite `Notes are saved locally.` s:

```text
Notes are saved locally as Markdown files.
```

Ostavite `guide.md` nepromijenjenim. Zatim pokrenite:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Pregled bi trebao prijaviti da je prijevod README-ja zastario i završiti neuspješno. To je očekivano međustanje. Pretpregled bi trebao prepoznati da treba obraditi izmijenjeni README.

## 5. Ažurirajte i pregledajte razliku

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Pregledajte stvarnu razliku: zadani CLI ponovno prevodi izmijenjenu datoteku, pa model može izmijeniti i druge formulacije u toj datoteci. Neizmijenjeni vodič ne bi trebao imati razlika. Pregled više ne bi trebao prijavljivati da je README zastario; istražite sve druge nalaze umjesto da ih zanemarite.

Očuvanje ljudskih izmjena Markdowna na razini blokova zahtijeva neobaveznog pružatelja stanja prijevoda u [Python API-ju](api.md). Ove naredbe CLI-ja ne omogućuju ga.

## 6. Ponovno pokrenite bez promjena

Pohranite ažurirani izvor i prijevod u Git:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Uz aktualne prijevode i nepromijenjenu konfiguraciju prevoditelj preskače datoteke. Završna naredba Gita ne bi trebala proizvesti razliku i trebala bi završiti uspješno.

## Sljedeći koraci

- [Prevedite samo README i otvorite zahtjev za povlačenje](github-actions.md#your-first-readme-translation-pr).
- [Odaberite CLI, Python API ili MCP](workflows.md).
- [Prijavite problem s prijevodom bez programiranja](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).