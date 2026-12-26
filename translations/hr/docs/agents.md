# Upotrijebite Co-op Translator s AI agentom

Prevedite dokumentaciju repozitorija, a zatim je održavajte ažurnom kako se izvor mijenja.
Vještina Co-op Translator agentu daje korake za pregled opsega, pretpregled
rada, prevođenje i provjeru rezultata.

## Kada je upotrijebiti

| Zahtjev | Upotrijebiti Co-op Translator? |
| --- | --- |
| Prevesti povezane lekcije u Markdownu na nekoliko jezika | Da: sačuvajte strukturu repozitorija i pregledajte rezultat. |
| Osvježiti postojeće prijevode nakon spajanja promjena | Da: otkrijte datoteke koje nedostaju ili su zastarjele i preskočite nepromijenjene prijevode. |
| Prevesti bilježnicu uz očuvanje ćelija koda i izlaza | Da: upotrijebite API za sadržaj uz pomoć agenta ili konfiguriranog pružatelja usluge. |
| Provjeriti aktualnost prijevoda bez pozivanja modela | Da: pokrenite deterministički pregled. |
| Prevesti jednu kratku rečenicu u chatu | Obično nije potreban nikakav alat. |
| Lokalizirati nizove korisničkog sučelja aplikacije u paketima resursa | Za taj format resursa upotrijebite tijek rada. |

Ne postoji fiksni prag veličine dokumenta. Korisni pokazatelji su više
datoteka ili jezika, poveznice i kod koje treba sačuvati tijekom prevođenja te ponovljena
ažuriranja. Čak i malom repozitoriju može koristiti sinkronizacija.

## Instalirajte vještinu

Paket se nalazi u
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Sadrži prenosivi manifest dodatka i jednu vještinu. Potreban je agent s pristupom
lokalnim datotekama i naredbama. Ne uključuje Python, vjerodajnice za modele ni
MCP poslužitelj.

### Dodatak Codex

Iz odjave koja sadrži dodatak registrirajte njegovo tržište i instalirajte ga:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Kada paket bude dostupan u uzvodnoj zadanoj grani, udaljena instalacija
može upotrijebiti:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Oskudni putovi ograničavaju odjavu na datoteke tržišta i dodatka. Dodajte
`--ref <branch-or-tag>` prilikom testiranja paketa prije nego što dospije u zadanu
granu.

Nakon instalacije otvorite novu sesiju agenta. U podržanom stolnom klijentu
tržište repozitorija prikazuje dodatak i u pregledniku dodataka.
Ako se promjene ne pojave, ponovno učitajte klijent prema uputama u dokumentaciji dodataka.

### Drugi klijenti koji podržavaju Agent Skills

Kopirajte cijeli `plugins/co-op-translator/skills/co-op-translator` direktorij
na mjesto za vještine koje podržava vaš klijent. Zadržite `references/` s
`SKILL.md`. Slijedite upute za instalaciju klijenta; smještanje vještine
negdje u repozitoriju ne jamči da će je klijent učitati.

Za klijente koji upotrebljavaju MCP, postojeći [MCP poslužitelj](mcp.md) pruža iste
API-je za prevođenje. Konfigurirajte ga zasebno ako umjesto lokalnih Python naredbi želite
pozive alata.

## Zatražite od agenta da prevede

Za izričitu prvu upotrebu s dodatkom Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex označava vještine dodatka kao `plugin-name:skill-name`. Ako ste umjesto toga kopirali
samostalnu vještinu, njezin je naziv `co-op-translator`. Upotrijebite naziv koji prikazuje
birač vještina vašeg klijenta.

Zatim pokušajte zatražiti prijevod bez naziva proizvoda:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Vještina dopušta implicitno pozivanje. Hoće li biti odabrana ovisi o
hostu, zahtjevu i drugim dostupnim vještinama. Instalacijom vještina postaje
dostupna; to ne jamči da će biti odabrana za svaki zahtjev za prijevod.

## Odaberite tko će pozivati modele

| Način rada | Što se događa | Vjerodajnice |
| --- | --- | --- |
| Skupna obrada repozitorija | Co-op Translator otkriva datoteke, poziva pružatelja usluge te zapisuje prijevode i metapodatke o aktualnosti. | [Azure OpenAI, OpenAI ili Anthropic](configuration.md) |
| Sadržaj uz pomoć agenta | Agent hosta prevodi pripremljene dijelove Markdowna ili bilježnice; Co-op Translator ponovno sastavlja sadržaj. | Nije potreban zaseban LLM ključ za Co-op Translator |
| Pregled ili probno pokretanje | Co-op Translator provjerava lokalne datoteke ili procjenjuje opseg posla. | Nisu potrebne vjerodajnice pružatelja usluge |

Pretplata na agenta ne osigurava vjerodajnice pružatelja usluge za skupnu obradu
repozitorija. Sadržaj uz pomoć agenta ne stvara metapodatke za sinkronizaciju repozitorija.
Prevođenje uz pomoć agenta i dalje troši korištenje modela agenta hosta.
Skupna obrada repozitorija koristi naplatu i kvotu konfiguriranog pružatelja usluge. Pregledi i
probna pokretanja ne pozivaju modele za prevođenje, no traženje od agenta da ih pokrene
i dalje troši njegovu dodijeljenu kvotu.
Prevođenje teksta na slikama koristi [konfiguriranog pružatelja usluge za slike](configuration.md#azure-ai-vision). Pogledajte [API](api.md) i [primjere za MCP](mcp.md) s točnim ugovorima.

Uobičajena sinkronizacija ponovno prevodi zastarjele datoteke i može prebrisati prihvaćene
ljudske formulacije. Pregledajte razlike. Integracije koje čuvaju prihvaćene izmjene mogu
upotrijebiti neobavezni [pružatelj stanja prijevoda](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Učinite tijek rada vidljivim u repozitoriju koji ga koristi

Ako vaš repozitorij već koristi Co-op Translator, dodajte kratku uputu u
smjernice za agente koje vaš klijent doista čita. Na primjer:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Ovo je naznaka za usmjeravanje u tom repozitoriju. Ne instalira paket niti
globalno registrira vještinu.

## Otkrivanje prije instalacije

To su zasebni koraci:

1. **Pronađite projekt.** Dokumentacija koja se može pretraživati, metapodaci paketa, poveznice iz
   repozitorija koji ga koriste i objavljeni popis direktorija agentima omogućuju
   da naiđu na Co-op Translator.
2. **Instalirajte ili omogućite integraciju.** Korisnik ili agent učitava vještinu putem
   podržanog načina instalacije.
3. **Odaberite je za zadatak.** Host vidi njezin opis i može je odabrati za
   odgovarajući zahtjev.

Sama promjena README datoteke ne može svakom agentu omogućiti da otkrije i instalira alat. Tržište
repozitorija način je distribucije, a ne javni popis direktorija.
Objava u javnom direktoriju zahtijeva zasebnu prijavu i pregled. Pogledajte
[održavanje dodatka](agent-plugin-maintenance.md) za pakiranje i provjeru valjanosti.