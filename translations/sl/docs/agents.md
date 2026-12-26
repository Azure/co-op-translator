# Uporabite Co-op Translator z agentom UI

Prevedite dokumentacijo repozitorija in jo ohranjajte posodobljeno, ko se spremeni izvorna vsebina.
Veščina Co-op Translator agentu poda korake za pregled obsega, predogled
dela, prevod in preverjanje rezultata.

## Kdaj ga uporabiti

| Zahteva | Uporabiti Co-op Translator? |
| --- | --- |
| Prevedite povezane lekcije v Markdownu v več jezikov | Da: ohranite razporeditev repozitorija in preglejte rezultat. |
| Osvežite obstoječe prevode po združitvi | Da: zaznajte manjkajoče ali zastarele datoteke in preskočite nespremenjene prevode. |
| Prevedite beležnico, pri tem pa ohranite celice kode in izhode | Da: uporabite API za vsebino s pomočjo agenta ali konfiguriranega ponudnika. |
| Preverite ažurnost prevodov brez klicev modela | Da: izvedite deterministični pregled. |
| Prevedite en kratek stavek v klepetu | Običajno orodje ni potrebno. |
| Lokalizirajte nize uporabniškega vmesnika aplikacije v svežnjih virov | Za to uporabite potek dela, namenjen tej obliki virov. |

Ni določenega praga velikosti dokumenta. Koristni pokazatelji so več datotek ali
jezikov, povezave in koda, ki se morajo ohraniti pri prevodu, ter ponavljajoče se
posodobitve. Tudi majhen repozitorij ima lahko koristi od sinhronizacije.

## Namestitev veščine

Paket je v
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Vsebuje prenosljiv manifest vtičnika in eno veščino. Potrebuje agenta z
dostopom do lokalnih datotek in ukazov. Ne vključuje Pythona, poverilnic za modele ali
strežnika MCP.

### Vtičnik Codex

V odjavni kopiji, ki vsebuje vtičnik, registrirajte njegovo tržnico in ga namestite:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Ko bo paket na voljo v privzeti veji izvornega repozitorija, ga je mogoče namestiti
na daljavo takole:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Redke poti omejijo odjavno kopijo na datoteke tržnice in vtičnika. Dodajte
`--ref <branch-or-tag>` pri preizkušanju paketa, preden doseže privzeto
vejo.

Po namestitvi odprite novo sejo agenta. V podprtem namiznem odjemalcu je vtičnik na voljo tudi v brskalniku vtičnikov v tržnici repozitorija.
Če spremembe niso vidne, znova naložite odjemalca, kot je opisano v dokumentaciji za njegove vtičnike.
Če spremembe niso vidne, znova naložite odjemalca, kot je opisano v dokumentaciji za njegove vtičnike.

### Drugi odjemalci, ki podpirajo Agent Skills

Kopirajte celoten `plugins/co-op-translator/skills/co-op-translator` imenik
na mesto za veščine, ki ga podpira vaš odjemalec. Ohranite `references/` skupaj z
`SKILL.md`. Upoštevajte navodila odjemalca za namestitev; če veščino postavite
nekam v repozitorij, to še ne zagotavlja, da jo bo odjemalec naložil.

Za odjemalce, ki uporabljajo MCP, obstoječi [strežnik MCP](mcp.md) zagotavlja enake
API-je za prevajanje. Če namesto lokalnih ukazov Python želite klice orodij, ga konfigurirajte posebej.
API-je za prevajanje. Če namesto lokalnih ukazov Python želite klice orodij, ga konfigurirajte posebej.

## Prosite agenta za prevod

Za izrecno prvo uporabo z vtičnikom Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex veščine vtičnikov označi kot `plugin-name:skill-name`. Če ste namesto tega kopirali
samostojno veščino, je njeno ime `co-op-translator`. Uporabite ime, ki ga prikazuje
izbirnik veščin vašega odjemalca.

Nato poskusite brez imena izdelka:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Veščina omogoča implicitni priklic. Ali bo izbrana, je odvisno od gostitelja,
zahteve in drugih razpoložljivih veščin. Namestitev veščino omogoči,
vendar ne zagotavlja, da bo izbrana pri vsaki zahtevi za prevod.

## Izberite, kdo izvede klice modela

| Način | Kaj se zgodi | Poverilnice |
| --- | --- | --- |
| Paketna obdelava repozitorija | Co-op Translator odkrije datoteke, pokliče ponudnika, zapiše prevode in metapodatke o ažurnosti. | [Azure OpenAI, OpenAI ali Anthropic](configuration.md) |
| Vsebina s pomočjo agenta | Gostiteljski agent prevede pripravljene odseke Markdowna ali beležnice; Co-op Translator znova sestavi vsebino. | Ločen ključ LLM za Co-op Translator ni potreben |
| Pregled ali poskusni zagon | Co-op Translator preveri lokalne datoteke ali oceni obseg dela. | Poverilnice ponudnika niso potrebne |

Naročnina na agenta ne zagotavlja poverilnic ponudnika za paketno obdelavo
repozitorija. Vsebina, obdelana s pomočjo agenta, ne ustvari metapodatkov za sinhronizacijo repozitorija.
Prevajanje s pomočjo agenta še vedno porablja kvoto uporabe modela gostiteljskega agenta.
Paketna obdelava repozitorija se obračuna po ceniku in kvoti konfiguriranega ponudnika. Pregledi in
poskusni zagoni ne izvajajo klicev modela za prevajanje, vendar se pri zahtevi agentu, naj jih izvede,
še vedno porablja njegova kvota.
Za prevajanje besedila na slikah se uporablja [konfigurirani ponudnik za slike](configuration.md#azure-ai-vision). Glejte [API](api.md) in [primere MCP](mcp.md) za natančne dogovore.

Običajna sinhronizacija znova prevede zastarele datoteke in lahko prepiše potrjeno
človeško besedilo. Preglejte razlike. Integracije, ki ohranijo potrjene popravke, lahko
uporabijo izbirnega ponudnika [stanja prevodov](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Potek dela naj bo viden v repozitoriju, ki ga uporablja

Če vaš repozitorij že uporablja Co-op Translator, dodajte kratko navodilo v
navodila za agenta, ki jih vaš odjemalec dejansko bere. Na primer:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

To je namig za usmerjanje v tem repozitoriju. Ne namesti paketa in
ne registrira veščine globalno.

## Odkrivanje pred namestitvijo

To so ločeni koraki:

1. **Poiščite projekt.** Dokumentacija, ki jo je mogoče iskati, metapodatki paketa, povezave iz
   repozitorijev, ki ga uporabljajo, in objavljen seznam imenikov agentom omogočajo, da
   naletijo na Co-op Translator.
2. **Namestite ali omogočite integracijo.** Uporabnik ali agent naloži veščino prek
   podprte poti namestitve.
3. **Izberite jo za opravilo.** Gostitelj vidi njen opis in jo lahko izbere za
   ustrezno zahtevo.

Sama sprememba datoteke README ne more zagotoviti, da bo vsak agent odkril in namestil orodje. Tržnica
repozitorija je način distribucije, ne pa javni seznam imenikov.
Objava v javnem imeniku zahteva ločeno oddajo in pregled. Glejte
[vzdrževanje vtičnika](agent-plugin-maintenance.md) za pakiranje in preverjanje.