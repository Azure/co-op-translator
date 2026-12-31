# Bidrag med sproglige forbedringer

Din sprogviden kan hjælpe med at forbedre Co-op Translator. Start med et eksempel, et forslag til rettelse og en forklaring ved hjælp af [formularen til feedback om oversættelser](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Du behøver hverken at skrive kode eller betale for en modelkørsel.

## Fra en rapport til en fælles forbedring

1. En bidragyder indsender et uddrag af kildeteksten, dets oversættelse og kontekst.
2. En sproglig reviewer kontrollerer betydningen, hvor naturlig teksten lyder, og om forslaget afhænger af et bestemt sprogområde eller kursus.
3. En vedligeholder beslutter, om rettelsen hører hjemme i kildekursusmaterialet, en fælles sprogvejledning, en terminologikonfiguration eller oversættelseskoden.
4. For en fælles regel sammenligner en vedligeholder output før og efter ændringen på det indrapporterede eksempel og på uvedkommende eksempler. Bidragydere kan gennemgå disse output uden selv at køre værktøjet.
5. Den resulterende PR linker til rapporten og krediterer dem, der bidrog med eksempler og gennemgang. Udrulning eller generering på ny i de repositories, der bruger materialet, er et separat trin.

En rapport ændrer ikke automatisk prompts eller genererer kursusoversættelser på ny. Kursspecifikke rettelser bør fortsat være knyttet til kursus-repositoryet. Gå ikke ud fra, at en manuel redigering overlever en senere oversættelse; bekræft, hvordan det fungerer i den pågældende arbejdsgang.

## Eksisterende eksempel: japanske Markdown-links

Den [japanske instruktionsfil](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) fortæller modellen, at linkteksten skal oversættes, mens Markdown-syntaksen og linkdestinationen bevares. For eksempel må et link skrevet som `[text](../../../docs/URL)` ikke blive til `「text」（URL）`.

Dette er et konkret eksempel på en sprogregel, der understøttes af en illustration af korrekt og forkert output. Det er ikke bevis for, at promptinstruktioner alene garanterer korrekt Markdown.

Den [Markdown-promptbygger](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) indlæser `templates/language/<language_code>.md` ved hjælp af en sproglig kode med små bogstaver og uden indledende eller afsluttende mellemrum. Hvis der ikke findes nogen fil, bruges de fælles instruktioner. Dette beskriver Markdown-promptforløbet; gå ikke ud fra, at alle billedoversættelser eller andre oversættelsesforløb bruger de samme instruktioner.

De [prompttests](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) kontrollerer, at de japanske instruktioner er inkluderet. Det bekræfter sammensætningen af prompten, ikke oversættelseskvaliteten.

## Hvad hører hjemme i en sprogregel?

Foreslå en afgrænset, gentagelig rettelse med et kildeeksempel, den forventede adfærd og et modeksempel, hvor reglen ikke må gælde. Bevar betydning, pladsholdere, kode, URL'er og dokumentstruktur. Undgå at gøre én persons stilpræference eller ét kursuss terminologi til en universel regel.

Den nuværende [implementering af ordlisten](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) beskytter termer mod oversættelse. Den er ikke en kilde-mål-ordbog for terminologi. Drøft ny terminologiadfærd, før du lover bidragydere, at den bliver tilføjet.

## Eksempel fra fællesskabet: en rapport om et japansk produktnavn

I [rapporten #527](https://github.com/Azure/co-op-translator/issues/527)identificerede @hyoshioka0128 en japansk oversættelse, hvor produktnavnet var blevet ændret `Co-op Translator` til `Co-op 翻訳`. Rapporten indeholdt et link til det berørte dokument og et skærmbillede, så problemet var let at finde.

Bidragyderen linkede også til en [relateret kursus-PR](https://github.com/microsoft/AZD-for-beginners/pull/109). I diskussionen af problemet anerkendte vedligeholderen rapporten og foreslog at undersøge, hvorfor navnet var blevet ændret, herunder beskyttelse af terminologi, ordlistens funktion og oversættelsesforløbet.

Dette viser, hvordan en lille rapport kan understøtte en undersøgelse, der rækker ud over en enkelt formulering. Det er ikke et bekræftet før/efterresultat eller bevis på, at instruktionerne ovenfor om japanske Markdown-links løste dette problem med produktnavnet.

Du kan bidrage på samme måde: Del originalteksten, den aktuelle oversættelse, dit forslag til rettelse og hvorfor det er vigtigt. Tilføj et link til dokumentet eller et skærmbillede, hvis det er nyttigt. Du behøver ikke at finde årsagen eller skrive en prompt, før du indrapporterer problemet.

## Validering, før en regel indføres

Brug de samme kildeteksteksempler, oversætterrevision, udbyder,/model og genereringsindstillinger til baseline- og kandidatkørsler, og ændr kun den foreslåede instruktion. Notér den faktiske promptændring og outputtet; gentag eksempler efter behov for at skelne en konsekvent effekt fra variation i output. Medtag den indrapporterede fejl, kontrasterende kontekster og eksempler, der allerede oversættes korrekt.

| Eksempel | Kilde/kontekst | Baselineoutput | Kandidatoutput | Reviewers vurdering |
| --- | --- | --- | --- | --- |
| Indrapporteret fejl | Skal indsamles | Ikke kørt | Ikke kørt | Afventer |
| Modeksempel | Skal indsamles | Ikke kørt | Ikke kørt | Afventer |
| Eksempel, der ikke påvirkes | Skal indsamles | Ikke kørt | Ikke kørt | Afventer |

Kontrollér strukturelle invariants separat fra sproglige vurderinger. En vellykket test af indlæsning af prompten er ikke en kvalitetsvurdering, og én bestemt forventet sætning er ikke den eneste gyldige oversættelse. Hvis kontekst, modelkørsler eller sproglig gennemgang mangler, skal forslaget fortsat stå som afventende i stedet for at hævde, at problemet er løst.