# Doprinos poboljšanjima jezika

Vaše poznavanje jezika može pomoći u poboljšanju Co-op Translatora. Započnite primjerom, predloženim ispravkom i objašnjenjem pomoću [obrasca za povratne informacije o prijevodu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Ne morate pisati kod ni plaćati pokretanje modela.

## Od prijave do zajedničkog poboljšanja

1. Suradnik navodi izvorni odlomak, njegov prijevod i kontekst.
2. Jezični recenzent provjerava značenje, prirodnost i ovisi li prijedlog o određenoj lokalizaciji ili tečaju.
3. Održavatelj odlučuje pripada li ispravak izvornom tečaju, zajedničkim jezičnim uputama, konfiguraciji terminologije ili kodu za prijevod.
4. Ako je riječ o zajedničkom pravilu, održavatelj uspoređuje rezultate prije i nakon promjene na prijavljenom primjeru i drugim nepovezanim primjerima. Suradnici mogu pregledati te rezultate bez samostalnog pokretanja alata.
5. Rezultirajući PR povezuje prijavu i odaje priznanje osobama koje su dale primjere i recenzirale ih. Uvođenje promjene ili ponovno generiranje u repozitorijima koji je koriste zaseban je korak.

Prijava ne mijenja automatski upute ni ponovno ne generira prijevode tečaja. Ispravci specifični za tečaj trebali bi ostati povezani s repozitorijem tečaja. Nemojte pretpostaviti da će ručno uređivanje ostati nakon ponovnog prijevoda; provjerite kako to funkcionira u tom radnom tijeku.

## Postojeći primjer: japanske poveznice u Markdownu

Japanska [datoteka s uputama](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) govori modelu da prevede tekst poveznice, a da pritom sačuva sintaksu Markdowna i odredište poveznice. Primjerice, poveznica zapisana kao `[text](../../../docs/URL)` ne smije postati `「text」（URL）`.

Ovo je konkretan primjer jezičnog pravila potkrijepljen prikazom ispravnog i neispravnog rezultata. Nije dokaz da same upute u promptu jamče ispravan Markdown.

Alat za sastavljanje [promptova za Markdown](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) učitava upute `templates/language/<language_code>.md` pomoću jezičnog koda pretvorenog u mala slova i očišćenog od suvišnih razmaka. Ako datoteka ne postoji, upotrebljava zajedničke upute. Ovo se odnosi na putanju prompta za Markdown; nemojte pretpostaviti da se iste upute koriste za svaki drugi put prijevoda, primjerice za slike.

Testovi [promptova](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) provjeravaju jesu li japanske upute uključene. Time se provjerava sastavljanje prompta, a ne kvaliteta prijevoda.

## Što pripada jezičnom pravilu?

Predložite usku, ponovljivu korekciju s primjerom izvornika, očekivanim ponašanjem i protuprimjerom u kojem se pravilo ne smije primijeniti. Sačuvajte značenje, rezervirana mjesta, kod, URL-ove i strukturu dokumenta. Nemojte osobnu stilsku preferenciju ili terminologiju jednog tečaja pretvarati u univerzalno pravilo.

Trenutačna [implementacija pojmovnika](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) štiti pojmove od prevođenja. Nije riječ o terminološkom rječniku izvornog i ciljnog jezika. Prije nego što suradnicima obećate novu funkcionalnost za terminologiju, raspravite o njoj.

## Primjer iz zajednice: prijava o nazivu proizvoda na japanskom

U [prijavi #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 istaknuo je japanski prijevod u kojem je naziv proizvoda promijenjen `Co-op Translator` u `Co-op 翻訳`. Prijava je sadržavala poveznicu na zahvaćeni dokument i snimku zaslona, pa je problem bilo lako pronaći.

Suradnik je također dodao poveznicu na [povezani PR za tečaj](https://github.com/microsoft/AZD-for-beginners/pull/109). U raspravi o prijavi održavatelj je potvrdio da ju je primio i predložio istražiti zašto se naziv promijenio, uključujući zaštitu terminologije, ponašanje pojmovnika i putanju prijevoda.

Ovo pokazuje kako i mala prijava može pomoći u istraživanju koje nadilazi ispravak pojedinačne formulacije. To nije potvrđeni rezultat usporedbe prije/i poslije niti dokaz da su prethodno navedene upute za japanske poveznice u Markdownu riješile problem s nazivom proizvoda.

Možete pridonijeti na isti način: podijelite izvorni tekst, trenutačni prijevod, predloženi ispravak i objašnjenje zašto je važan. Po potrebi dodajte poveznicu na dokument ili snimku zaslona. Ne morate utvrditi uzrok ni napisati prompt prije nego što prijavite problem.

## Provjera prije prihvaćanja pravila

Za početno i probno pokretanje upotrijebite iste uzorke izvornog teksta, verziju prevoditelja, pružatelja/modela i postavke generiranja; promijenite samo predloženu uputu. Zabilježite stvarnu promjenu prompta i rezultate; po potrebi ponovite primjere kako biste razlikovali dosljedan učinak od varijabilnosti rezultata. Uključite prijavljeni problem, usporedne kontekste i primjere koji se već ispravno prevode.

| Uzorak | Izvorni/kontekst | Početni rezultat | Rezultat nakon promjene | Procjena recenzenta |
| --- | --- | --- | --- | --- |
| Prijavljeni problem | Treba prikupiti | Nije pokrenuto | Nije pokrenuto | Na čekanju |
| Protuprimjer | Treba prikupiti | Nije pokrenuto | Nije pokrenuto | Na čekanju |
| Primjer na koji promjena ne utječe | Treba prikupiti | Nije pokrenuto | Nije pokrenuto | Na čekanju |

Strukturne invarijante provjeravajte odvojeno od jezičnih procjena. Uspješan test učitavanja prompta nije procjena kvalitete, a jedna točno određena očekivana rečenica nije jedini valjani prijevod. Ako nedostaju kontekst, pokretanja modela ili jezična recenzija, prijedlog ostavite na čekanju umjesto da tvrdite kako je problem riješen.