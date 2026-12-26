# Bidra med språkforbedringer

Språkkunnskapene dine kan bidra til å forbedre Co-op Translator. Begynn med et eksempel, en foreslått rettelse og en forklaring ved hjelp av [skjemaet for tilbakemelding på oversettelsen](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Du trenger ikke å skrive kode eller betale for en modellkjøring.

## Fra en rapport til en delt forbedring

1. En bidragsyter oppgir et utdrag av kildeteksten, oversettelsen og konteksten.
2. En språkvurderer kontrollerer betydningen og hvor naturlig teksten er, og om forslaget avhenger av et bestemt språksted eller kurs.
3. En vedlikeholder avgjør om rettelsen hører hjemme i kildekurset, en delt språkinstruksjon, en terminologikonfigurasjon eller oversettelseskode.
4. For en delt regel sammenligner en vedlikeholder resultatene før og etter endringen for det innrapporterte eksemplet og eksempler som ikke er relatert. Bidragsytere kan vurdere disse resultatene uten å kjøre verktøyet selv.
5. Den resulterende PR-en lenker til rapporten og krediterer personene som bidro med eksempler og vurdering. Distribusjon eller ny generering i repositorier som bruker dette, er et separat trinn.

En rapport endrer ikke automatisk ledetekster eller genererer kursoversettelser på nytt. Kursbestemte rettelser bør fortsatt være knyttet til kursrepositoriet. Ikke gå ut fra at en manuell redigering overlever en senere ny oversettelse; bekreft hvordan dette fungerer i den aktuelle arbeidsflyten.

## Eksisterende eksempel: japanske Markdown-lenker

Den [japanske instruksjonsfilen](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) forteller modellen at den skal oversette lenketeksten samtidig som Markdown-syntaksen og lenkemålet bevares. For eksempel må en lenke skrevet som `[text](../../../docs/URL)` ikke bli til `「text」（URL）`.

Dette er et avgrenset eksempel på en språkregel som underbygges av en illustrasjon av riktig og feil resultat. Det er ikke bevis på at instruksjoner i ledeteksten alene garanterer korrekt Markdown.

Den [Markdown-ledetekstbyggeren](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) laster inn `templates/language/<language_code>.md` ved hjelp av en språkkode med små bokstaver og uten innledende eller avsluttende mellomrom. Hvis ingen fil finnes, brukes de felles instruksjonene. Dette beskriver Markdown-ledetekstbanen; ikke gå ut fra at alle bilde- eller andre oversettelsesbaner bruker de samme instruksjonene.

De [ledeteksttestene](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) kontrollerer at de japanske instruksjonene er inkludert. Dette verifiserer sammensetningen av ledeteksten, ikke oversettelseskvaliteten.

## Hva hører hjemme i en språkregel?

Foreslå en avgrenset, repeterbar rettelse med et kildeeksempel, forventet atferd og et moteksempel der regelen ikke skal gjelde. Bevar betydning, plassholdere, kode, URL-er og dokumentstruktur. Unngå å gjøre én persons stilpreferanse eller terminologien i ett kurs om til en universell regel.

Den nåværende [ordlisteimplementeringen](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) beskytter termer mot oversettelse. Den er ikke en terminologiordbok fra kildespråk til målspråk. Diskuter ny terminologiatferd før du lover bidragsytere at den blir innført.

## Eksempel fra fellesskapet: en rapport om et japansk produktnavn

I [rapporten #527](https://github.com/Azure/co-op-translator/issues/527)identifiserte @hyoshioka0128 en japansk oversettelse der produktnavnet var endret `Co-op Translator` til `Co-op 翻訳`. Rapporten inneholdt en lenke til det berørte dokumentet og et skjermbilde, noe som gjorde problemet enkelt å finne.

Bidragsyteren lenket også til en [relatert kurs-PR](https://github.com/microsoft/AZD-for-beginners/pull/109). I diskusjonen av saken anerkjente vedlikeholderen rapporten og foreslo å undersøke hvorfor navnet var endret, blant annet med tanke på terminologibeskyttelse, ordlisteatferd og oversettelsesbanen.

Dette viser hvordan en liten rapport kan støtte en undersøkelse som går utover en enkeltstående formuleringstilpasning. Det er ikke et verifisert før/etter-resultat eller bevis på at instruksjonene om japanske Markdown-lenker ovenfor løste dette problemet med produktnavnet.

Du kan bidra på samme måte: del originalteksten, den gjeldende oversettelsen, den foreslåtte rettelsen og hvorfor den er viktig. Legg ved en lenke til dokumentet eller et skjermbilde hvis det er nyttig. Du trenger ikke å finne årsaken eller skrive en ledetekst før du rapporterer problemet.

## Validering før en regel tas i bruk

Bruk de samme kildeeksemplene, oversetterrevisjonen, leverandør/modellen og genereringsinnstillingene for grunnlinje- og kandidatkjøringer, og endre bare den foreslåtte instruksjonen. Registrer den faktiske endringen i ledeteksten og resultatene; gjenta eksempler ved behov for å skille en konsekvent effekt fra variasjon i resultatene. Ta med den rapporterte feilen, kontrasterende kontekster og eksempler som allerede oversettes riktig.

| Eksempel | Kilde/kontekst | Grunnlinjeresultat | Kandidatresultat | Vurdering fra kontrollør |
| --- | --- | --- | --- | --- |
| Rapportert feil | Må samles inn | Ikke kjørt | Ikke kjørt | Avventer |
| Moteksempel | Må samles inn | Ikke kjørt | Ikke kjørt | Avventer |
| Eksempel som ikke påvirkes | Må samles inn | Ikke kjørt | Ikke kjørt | Avventer |

Kontroller strukturelle invarianter separat fra språklige vurderinger. En vellykket test av innlasting av ledeteksten er ikke en kvalitetsvurdering, og én nøyaktig forventet setning er ikke den eneste gyldige oversettelsen. Hvis kontekst, modellkjøringer eller språkvurdering mangler, skal forslaget fortsatt stå som avventende i stedet for å hevde at problemet er løst.