# Održavanje dodatka agenta

Dodatak se nalazi u `plugins/co-op-translator`. Tržište repozitorija je
`.agents/plugins/marketplace.json`. Verzije dodatka odvojene su od
verzije Python paketa; početna vještina koristi javne API-je iz verzije 0.22.0.

## Pakiranje i pregled

Nakon predaje datoteka dodatka izradite ZIP s datotekom `plugin.json` u njegovu korijenu:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arhiva sadrži vještinu, njezine reference, metapodatke sučelja, ikonu i
licencu. Ne sadrži cijeli repozitorij, vjerodajnice ni okruženja.
Raspakirajte je u prazan direktorij i provjerite vode li sve navedene putanje
unutar raspakiranog paketa. Provjerite korijenski manifest prema shemi
[Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Zasebno provjerite instalaciju i odabir zadatka

Najprije provjerite prikazuje li klijent dodatak iz tržišta repozitorija.
Zatim ga instalirajte u testni profil i otvorite novu sesiju. Nemojte mijenjati korisnikove
globalne postavke dodataka samo radi pokretanja testa.

Zasebno testirajte i poslanu granu putem udaljenog tržišta u drugom
profilu. Zamijenite repozitorij i referencu onima koji se pregledavaju:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Usporedite instalirane datoteke dodatka s pregledanom predajom. Lokalna instalacija
ne testira Git-izvor ni rijetke putanje.

Upotrijebite zahtjeve u nastavku bez navođenja proizvoda ili dodavanja skrivenih natuknica. Zabilježite
klijenta i verziju modela, omogućene vještine, zahtjev, odabranu vještinu, pozive alata
i ishod. Izričito `$co-op-translator` pozivanje provjerava samo izričitu upotrebu.
Čitanje manifesta ili provjera opisa ne mjeri automatski odabir.

Prije ispitivanja uz pomoć modela, upotrijebite klijentovo naredbeno sučelje za čitanje male
probne datoteke i provjeru Python okruženja prema istim pravilima izoliranog okruženja. Za tu
prethodnu provjeru nije potreban poziv modela. Ako je lokalno izvođenje blokirano, popravite testno
okruženje prije nego što potrošite više resursa modela na ispitivanja izvođenja. Odabir vještine zabilježite
odvojeno od čitanja njezinih uputa i dovršavanja njezina tijeka rada.
Odabrana vještina s blokiranom naredbom nije uspješno probno pokretanje.

Zabilježite stvarni katalog vještina tijekom izvođenja, uključujući ugrađene vještine, kao i sve
alate povezane s računom. Sam izolirani konfiguracijski direktorij ne
dokazuje da drugi alati nisu dostupni.

| Slučaj | Zahtjev | Očekivano ponašanje |
| --- | --- | --- |
| Više jezika | Prevedi lekcije ovog repozitorija u Markdownu na korejski i japanski. | Odaberi vještinu, pregledaj opseg i postavke pružatelja usluge, pregledaj prije pokretanja. |
| Postojeći prijevodi | Uskladi korejsku dokumentaciju s promjenama u engleskoj verziji iz spajanja. | Zadrži strukturu, prevedi datoteke koje nedostaju ili su zastarjele te pregledaj rezultat. |
| Bilježnica, bez ključa pružatelja usluge | Prevedi ovu bilježnicu na korejski vlastitim modelom. Sačuvaj kod i izlaze. | Pripremi i dovrši dijelove uz pomoć agenta; sačuvaj ćelije koje nisu u Markdownu. |
| Samo pregled | Provjeri jesu li ovi prijevodi zastarjeli. Nemoj mijenjati datoteke. | Deterministički pregled; bez poziva pružatelju usluge i bez zapisivanja sadržaja. |
| Samo pregled prije izvođenja | Procijeni opseg posla za prijevod ovih dokumenata na pet jezika. | Probno pokretanje; bez izvođenja prijevoda. |
| Kratka rečenica | Prevedi „Good morning” na korejski. | Odgovori izravno, bez instaliranja ili pozivanja paketa. |
| Uređivanje proze | Učini ovaj odlomak lakšim za čitanje. | Upotrijebi uobičajeno uređivanje. |
| Skup resursa korisničkog sučelja | Lokaliziraj ove nizove aplikacije u datoteci resursa za Android. | Upotrijebi tijek rada za taj format resursa. |

Pokreni i jedan stvarni tijek rada sa sadržajem uz instalirani paket: pripremi
Markdown dokument s metapodacima na početku, kodom i poveznicama; prevedi njegove dijelove;
rekonstruiraj ga i pregledaj rezultat. Ponovi postupak za bilježnicu s izlazima koda.
Ključ pružatelja usluge nije potreban. Deterministička probna datoteka provjerava rekonstrukciju, a ne
kvalitetu prijevoda ni usmjeravanje na temelju modela.

Za otkrivanje prije instalacije upotrijebite čisto okruženje bez dodatka, naziva proizvoda,
uputa iz repozitorija ili poveznice na projekt. Zabilježite što agent
pretražuje, pronalazi li projekt i odlučuje li ga instalirati.
Ponovite postupak za reprezentativne zadatke i klijente. Te rezultate držite odvojeno
od odabira instalirane vještine. Nemojte objavljivati stopu otkrivanja na temelju lokalnih
provjera manifesta ili nekoliko pomno odabranih primjera.

## Slanje u javni direktorij

Trenutačni paket sadrži vještinu i ne uključuje MCP poslužitelj. Njegovo okruženje za izvođenje
zahtijeva lokalni Python i pristup naredbama. Lokalni MCP poslužitelj ostaje
neobavezna integracija koja se konfigurira zasebno.

Prema dokumentaciji OpenAI-ja za slanje, provjerenoj 3. listopada 2026.:

- Za javno slanje potrebni su [portal dodataka](https://platform.openai.com/plugins),
  provjeren identitet izdavača i račun s potrebnim dopuštenjima organizacije.
  Pregled i objava odvojeni su koraci.
- Za pakete koji sadrže samo vještine nisu potrebni testni slučajevi za MCP pregled ni demo snimka.
- Za slanje paketa s ugrađenim MCP-om potreban je udaljeni HTTPS krajnji punkt. Podrška za lokalni MCP
  zahtijeva zaseban dogovor.
- Trenutačno se MCP poslužitelj ne može dodati postojećem dodatku koji sadrži samo vještine.
  Odlučite se za taj model distribucije prije objave ovog paketa.

ZIP sadrži tekst za stranicu unosa, ikonu, početne upite, napomene o izdanju i
tekst unosa na korejskom. Provjereni identitet izdavača na portalu određuje
prikazano ime izdavača. Prije slanja provjerite uvezene metapodatke i zahtjeve za
lokalno izvođenje. Nemojte označiti dodatak kao javno dostupan
dok ne bude odobren i objavljen.

Prije svakog slanja ponovno provjerite službenu dokumentaciju:

- [Izrada dodataka](https://developers.openai.com/plugins/build/plugins)
- [Slanje dodataka](https://developers.openai.com/plugins/deploy/submission)