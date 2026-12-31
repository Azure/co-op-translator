# Prevedite, uredite in preglejte majhen projekt

Začnite z dvema kratkima datotekama Markdown in enim ciljnim jezikom. Videli boste, kam se shranijo prevodi, kaj se zgodi, ko se izvirnik spremeni, in kako preveriti rezultat.

## Zabeleženi rezultati

Primer je bil izveden 19. septembra 2026 s programom Co-op Translator 0.21.0 in Azure OpenAI (`gpt-5-mini`). Nespremenjeni ukazi CLI so bili izvedeni prek Clickovega `CliRunner` z uporabo zgrajenega paketa wheel in obstoječih odvisnosti Pythona.

| Korak | Rezultat |
| --- | --- |
| Predogled | Izhodna koda 0; prevod z modelom ni bil zahtevan |
| Začetni prevod | Izhodna koda 0; 27,36 sekunde |
| Začetni pregled | Izhodna koda 0 |
| Urejanje README in pregled | Izhodna koda 1; zaznan zastarel prevod |
| Posodobitev prevoda | Izhodna koda 0; 22,17 sekunde |
| Pregled po posodobitvi | Izhodna koda 0; brez napak ali opozoril |
| Nespremenjeni vodnik | Enaki bajti pred posodobitvijo README in po njej |
| Ponovni zagon | Izhodna koda 0; enaki zgoščeni odtisi vseh datotek s prevodi |

To so meritve posameznih zagonov, ne zagotovila zmogljivosti. Čas nastavitve ni vključen; stroški ponudnika niso bili izmerjeni. Tudi pri nespremenjenem zagonu se lahko še vedno preveri dosegljivost ponudnika.

Oglejte si [začetni prevod](../../../docs/assets/demo/before.txt), [posodobljeni prevod](../../../docs/assets/demo/after.txt), [celoten diff prevoda](../../../docs/assets/demo/update.diff), [zastareli pregled](../../../docs/assets/demo/review-stale.txt), [končni pregled](../../../docs/assets/demo/review-after.txt), in [podrobnosti zagona](../../../docs/assets/demo/results.json). Prevod celotne datoteke lahko spremeni tudi drugo besedilo, kot je razvidno iz zajetega diff-a. Oba besedilna artefakta ohranita ustvarjeno izjavo o omejitvi odgovornosti.

Človeški pregled je še vedno pomemben: v zajeti posodobitvi je uporabljeno `[사용 가이드](guide.md)을`; v korejščini bi moral biti uporabljen členek `[사용 가이드](guide.md)를`. Besedilna artefakta ohranita ta izhod, namesto da bi urejeni prevod predstavljala kot rezultat modela. Strukturni pregled je uspešen kljub tej težavi z besedilom.

## 1. Pripravite majhno mapo

Uporabite Python 3.11–3.14 in [nastavitev navideznega okolja](configuration.md#local-runtime-setup). Spodaj navedena različica reproducira zabeleženi primer z različico 0.21.0; ni priporočena različica za nov projekt. Za novo namestitev upoštevajte vodnik za konfiguracijo. [Poteki dela z agenti](agents.md) zahtevajo različico 0.22.0 ali novejšo.

Če želite reproducirati ta primer, namestite zabeleženo različico:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

Prenesite [README.txt](../../../docs/assets/demo/README.txt) in [guide.txt](../../../docs/assets/demo/guide.txt) v to mapo ter ju shranite kot `README.md` in `guide.md`. To sta majhna izmišljena projektna dokumenta; namestitev aplikacije ni potrebna.

Datoteka README vsebuje blok kode in povezavo do `guide.md`. Njen zadnji stavek je:

```text
Notes are saved locally.
```

V tej mapi naj bosta samo ta dva izvorna dokumenta. Vse naslednje ukaze zaženite v mapi `translation-demo` ; delujejo v Bashu in PowerShellu.

## 2. Predogled brez poverilnic

```bash
translate -l "ko" -md --dry-run
```

Predogled oceni obseg prevajalskega dela, ne da bi poklical model ali zapisal prevode. Ocene števila žetonov niso ponudba za obračun. Prvi zagon bi moral obe datoteki Markdown prepoznati kot novo delo.

## 3. Izberite ponudnika in prevedite

Konfigurirajte enega od ponudnikov po navodilih v [vodniku za konfiguracijo](configuration.md): Azure OpenAI, OpenAI ali Anthropic. Za prevajanje besedila z OpenAI ali Anthropic ne potrebujete računa Azure. Za ta primer slikovne storitve niso potrebne.

Če uporabljate lokalno datoteko `.env` , dodajte `.env` v to mapo `.gitignore`. Klici za prevajanje uporabljajo vaš račun pri ponudniku in lahko povzročijo stroške.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Odprite `translations/ko/README.md` in `translations/ko/guide.md`. Preverite korejsko besedilo, blok kode in povezavo iz prevedene datoteke README do prevedenega vodnika. Besedilo izhoda se razlikuje glede na model.

`co-op-review` preverja aktualnost, strukturo in lokalne povezave. Uspešen rezultat ne potrjuje jezikovne pravilnosti. Pred nadaljevanjem odpravite vse prijavljene napake.

Z Gitom zabeležite uspešno izhodiščno stanje (po potrebi najprej konfigurirajte svojo identiteto Git):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Spremenite izvorno datoteko

V datoteki `README.md`zamenjajte `Notes are saved locally.` z naslednjim:

```text
Notes are saved locally as Markdown files.
```

Pustite `guide.md` nespremenjeno. Nato zaženite:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

Pregled bi moral javiti, da je prevod README zastarel, in se končati neuspešno. To je pričakovano vmesno stanje. Predogled bi moral zaznati delo za spremenjeno datoteko README.

## 5. Posodobite in preglejte diff

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Preglejte dejanski diff: privzeti CLI znova prevede spremenjeno datoteko, zato lahko model spremeni tudi drugo besedilo v tej datoteki. Nespremenjeni vodnik ne bi smel imeti diff-a. Pregled ne bi smel več javljati, da je README zastarel; morebitne druge ugotovitve raziščite, namesto da jih prezrete.

Ohranjanje človekovih sprememb v Markdownu na ravni blokov zahteva izbirnega ponudnika stanja prevajanja v [Python API-ju](api.md). Ti ukazi CLI ga ne omogočajo.

## 6. Znova zaženite brez sprememb

Potrdite posodobljeni izvor in prevod:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Ko so prevodi aktualni in konfiguracija nespremenjena, prevajalnik preskoči datoteke. Zadnji ukaz Git ne bi smel prikazati nobenega diff-a in bi se moral uspešno končati.

## Naslednji koraki

- [Prevedite samo datoteko README in odprite zahtevek za vključitev sprememb](github-actions.md#your-first-readme-translation-pr).
- [Izberite CLI, Python API ali MCP](workflows.md).
- [Prijavite težavo s prevodom brez programiranja](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).