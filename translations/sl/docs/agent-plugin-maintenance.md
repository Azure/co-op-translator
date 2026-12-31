# Vzdržujte vtičnik agenta

Vtičnik je v `plugins/co-op-translator`. Tržnica repozitorija je
`.agents/plugins/marketplace.json`. Različice vtičnika so ločene od
različice paketa Python; začetna veščina uporablja javne API-je različice 0.22.0.

## Pakiranje in pregled

Ko potrdite datoteke vtičnika, ustvarite ZIP z `plugin.json` v korenu:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arhiv vsebuje veščino, njene reference, metapodatke vmesnika, ikono in
licenco. Ne vključuje celotnega repozitorija, poverilnic ali okolij.
Razširite ga v prazno mapo in preverite, ali se vse navedene poti razrešijo
znotraj razširjenega paketa. Preverite korenski manifest glede na
[shemo Agent Plugins](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Ločeno preverite namestitev in izbiro naloge

Najprej potrdite, da odjemalec prikazuje vtičnik iz tržnice repozitorija.
Nato ga namestite v testni profil in odprite novo sejo. Ne spreminjajte uporabnikovih
globalnih nastavitev vtičnikov zgolj zaradi izvedbe preizkusa.

Preizkusite tudi potisnjeno vejo prek oddaljene poti tržnice v ločenem
profilu. Repozitorij in ref zamenjajte s tistima, ki sta v pregledu:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Nameščene datoteke vtičnika primerjajte s pregledano objavo. Lokalna namestitev
ne preizkuša vira Git ali redkih poti.

Uporabite spodnje zahteve, ne da bi poimenovali izdelek ali dodajali skrite namige. Zabeležite
odjemalca in različico modela, omogočene veščine, zahtevo, izbrano veščino, klice orodij
in izid. Izrecni `$co-op-translator` klic preizkusi samo izrecno uporabo.
Branje manifesta ali preverjanje opisa ne meri samodejne izbire.

Pred preizkusom, ki ga vodi model, z ukaznim vmesnikom odjemalca preberite majhen
testni primer in preverite okolje Python v skladu z enakimi pravilniki peskovnika. Ta
predhodni preizkus ne zahteva klica modela. Če je lokalno izvajanje blokirano, popravite testno
okolje, preden porabite več sredstev modela za preizkuse izvajanja. Izbiro veščine zabeležite
ločeno od branja njenih navodil in dokončanja njenega poteka dela.
Izbrana veščina z blokiranim ukazom ne pomeni uspešnega poskusnega zagona.

Zabeležite dejanski katalog veščin med izvajanjem, vključno z vgrajenimi veščinami, in vsa
orodja, povezana z računom. Sam izoliran konfiguracijski imenik ne
dokazuje, da druga orodja niso na voljo.

| Primer | Zahteva | Pričakovano vedenje |
| --- | --- | --- |
| Več jezikov | Prevedi lekcije Markdown v tem repozitoriju v korejščino in japonščino. | Izberite veščino, preglejte obseg in nastavitev ponudnika ter pred zagonom prikažite predogled. |
| Obstoječi prevodi | Uskladi korejsko dokumentacijo s spremembami v angleški različici, ki izhajajo iz združitve. | Ponovno uporabi postavitev, prevedi manjkajoče ali zastarele datoteke in preglej rezultat. |
| Beležnica brez ključa ponudnika | Prevedi to beležnico v korejščino z lastnim modelom. Ohrani kodo in izhode. | Pripravi in dokončaj dele s pomočjo agenta; ohrani celice, ki niso Markdown. |
| Samo pregled | Preveri, ali so ti prevodi zastareli. Ne spreminjaj datotek. | Deterministični pregled; brez klicev ponudnika ali zapisovanja vsebine. |
| Samo predogled | Oceni obseg prevajanja teh dokumentov v pet jezikov. | Poskusni zagon; brez izvajanja prevoda. |
| Kratek stavek | Prevedi »Dobro jutro« v korejščino. | Odgovori neposredno, ne da bi namestil ali priklical paket. |
| Urejanje besedila | Poskrbi, da bo ta odstavek lažje berljiv. | Uporabi običajno urejanje. |
| Paket virov uporabniškega vmesnika | Lokaliziraj te nize aplikacije v datoteki virov Android. | Uporabi potek dela za to obliko virov. |

Z nameščenim paketom izvedi tudi en dejanski potek dela z vsebino: pripravi
dokument Markdown z naslovnimi metapodatki, kodo in povezavami; prevedi njegove dele;
ga ponovno sestavi in preglej rezultat. Enako ponovi za beležnico z izhodi kode.
Ključ ponudnika ni potreben. Deterministični testni primer preveri ponovno sestavljanje, ne pa
kakovosti prevoda ali usmerjanja na podlagi modela.

Za odkrivanje pred namestitvijo uporabi čisto okolje brez vtičnika, imena izdelka,
navodil repozitorija ali povezave do projekta. Zabeleži, kaj agent
išče, ali najde projekt in ali se odloči za njegovo namestitev.
Ponovi preizkus z reprezentativnimi nalogami in odjemalci. Te rezultate vodi ločeno
od izbire nameščene veščine. Ne objavljaj stopnje odkrivanja na podlagi lokalnega
preverjanja manifestov ali nekaj ročno izbranih primerov.

## Oddaja v javni imenik

Trenutni paket vsebuje veščino in nima priloženega strežnika MCP. Njegovo izvajalno
okolje potrebuje lokalni Python in dostop do ukazov. Lokalni strežnik MCP ostaja
neobvezna, ločeno konfigurirana integracija.

V skladu z dokumentacijo OpenAI za oddajo, pregledano 3. oktobra 2026:

- Za javno oddajo se uporablja [portal za vtičnike](https://platform.openai.com/plugins),
  preverjena identiteta izdajatelja in račun z zahtevanimi dovoljenji organizacije;
  pregled in objava sta ločena koraka.
- Paketi, ki vsebujejo samo veščine, ne potrebujejo testnih primerov za pregled MCP ali predstavitvenega posnetka.
- Za oddajo paketa s priloženim MCP je potrebna oddaljena končna točka HTTPS. Podpora za lokalni MCP
  zahteva ločen dogovor.
- Strežnika MCP trenutno ni mogoče dodati obstoječemu vtičniku, ki vsebuje samo veščine.
  O modelu distribucije se odloči pred objavo tega paketa.

ZIP vključuje besedilo za seznam, ikono, začetne pozive, opombe ob izdaji in
korejsko besedilo za seznam. Preverjena identiteta izdajatelja na portalu določa
prikazano ime izdajatelja. Pred oddajo preveri uvožene metapodatke in zahteve
za lokalno izvajanje. Vtičnika ne označi kot javno dostopnega,
dokler ni odobren in objavljen.

Pred vsako oddajo znova preveri uradno dokumentacijo:

- [Ustvarjanje vtičnikov](https://developers.openai.com/plugins/build/plugins)
- [Oddaja vtičnikov](https://developers.openai.com/plugins/deploy/submission)