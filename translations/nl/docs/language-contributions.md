# Bijdragen aan taalverbeteringen

Je taalkennis kan Co-op Translator helpen verbeteren. Begin met een voorbeeld, een voorgestelde correctie en een toelichting via het [feedbackformulier voor vertalingen](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Je hoeft geen code te schrijven of te betalen voor een modeluitvoering.

## Van een melding naar een gedeelde verbetering

1. Een bijdrager levert een brontekstfragment, de vertaling ervan en context aan.
2. Een taalreviewer controleert de betekenis, natuurlijkheid en of de suggestie afhankelijk is van een bepaalde regio of cursus.
3. Een maintainer beslist of de oplossing thuishoort in de broncursus, een gedeelde taalinstructie, de terminologieconfiguratie of de vertaalcode.
4. Bij een gedeelde regel vergelijkt een maintainer de uitvoer vóór en na de wijziging op het gemelde voorbeeld en op niet-gerelateerde voorbeelden. Bijdragers kunnen deze uitvoer beoordelen zonder de tool zelf uit te voeren.
5. De resulterende PR verwijst naar de melding en vermeldt de mensen die voorbeelden en feedback hebben geleverd. Implementatie of opnieuw genereren in repositories die hiervan gebruikmaken, is een aparte stap.

Een melding wijzigt niet automatisch prompts en genereert geen cursusvertalingen opnieuw. Cursusgebonden correcties moeten gekoppeld blijven aan de cursusrepository. Ga er niet van uit dat een handmatige bewerking behouden blijft bij een latere vertaling; controleer hoe die workflow werkt.

## Bestaand voorbeeld: Japanse Markdown-links

Het [Japanse instructiebestand](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) draagt het model op de linktekst te vertalen en de Markdown-syntaxis en de linkbestemming te behouden. Een link die bijvoorbeeld zo is geschreven als `[text](../../../docs/URL)` mag niet veranderen in `「text」（URL）`.

Dit is een gericht voorbeeld van een taalregel die wordt ondersteund door een illustratie van correcte en onjuiste uitvoer. Het bewijst niet dat promptinstructies alleen correcte Markdown garanderen.

De [Markdown-promptbouwer](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) laadt `templates/language/<language_code>.md` op basis van een taalcode die naar kleine letters is omgezet en waarvan de witruimte aan begin en einde is verwijderd. Als er geen bestand bestaat, worden de algemene instructies gebruikt. Dit beschrijft het Markdown-promptpad; ga er niet van uit dat elke afbeeldings- of andere vertaalroute dezelfde instructies gebruikt.

De [prompttests](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) controleren of de Japanse instructies zijn opgenomen. Daarmee wordt de promptopbouw geverifieerd, niet de vertaalkwaliteit.

## Wat hoort er thuis in een taalregel?

Stel een beperkte, herhaalbare correctie voor met een bronvoorbeeld, het verwachte gedrag en een tegenvoorbeeld waarop de regel niet van toepassing mag zijn. Behoud de betekenis, placeholders, code, URL's en documentstructuur. Maak van de stijlvoorkeur van één persoon of de terminologie van één cursus geen universele regel.

De huidige [woordenlijstimplementatie](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) beschermt termen tegen vertaling. Het is geen terminologiewoordenboek van bron- naar doeltaal. Bespreek nieuw terminologiegedrag voordat je dit aan bijdragers toezegt.

## Voorbeeld uit de gemeenschap: een melding over een Japanse productnaam

In de [melding #527](https://github.com/Azure/co-op-translator/issues/527)identificeerde @hyoshioka0128 een Japanse vertaling waarin de productnaam was veranderd `Co-op Translator` in `Co-op 翻訳`. De melding bevatte een link naar het betreffende document en een schermafbeelding, waardoor het probleem gemakkelijk te vinden was.

De bijdrager plaatste ook een link naar een [gerelateerde cursus-PR](https://github.com/microsoft/AZD-for-beginners/pull/109). In de issuebespreking erkende de maintainer de melding en stelde voor te onderzoeken waarom de naam was veranderd, met aandacht voor terminologiebescherming, het gedrag van de woordenlijst en het vertaalpad.

Dit laat zien hoe een kleine melding kan bijdragen aan onderzoek dat verder gaat dan een afzonderlijke woordkeuzecorrectie. Het is geen geverifieerd resultaat van vóór/en na, en ook geen bewijs dat de bovenstaande Japanse Markdown-linkinstructies dit probleem met de productnaam hebben opgelost.

Je kunt op dezelfde manier bijdragen: deel de oorspronkelijke tekst, de huidige vertaling, de voorgestelde correctie en waarom die ertoe doet. Voeg zo nodig een documentlink of schermafbeelding toe. Je hoeft de oorzaak niet vast te stellen of eerst een prompt te schrijven voordat je het probleem meldt.

## Validatie voordat je een regel overneemt

Gebruik voor de basis- en kandidaatuitvoeringen dezelfde bronvoorbeelden, versie van de vertaler, provider,/model en generatie-instellingen, en wijzig alleen de voorgestelde instructie. Leg de daadwerkelijke promptwijziging en de uitvoer vast; herhaal voorbeelden waar nodig om een consistent effect te onderscheiden van variatie in de uitvoer. Neem de gemelde fout, contrasterende contexten en voorbeelden die al correct worden vertaald op.

| Voorbeeld | Bron/context | Basisuitvoer | Kandidaatuitvoer | Beoordeling door reviewer |
| --- | --- | --- | --- | --- |
| Gemelde fout | Nog te verzamelen | Niet uitgevoerd | Niet uitgevoerd | In afwachting |
| Tegenvoorbeeld | Nog te verzamelen | Niet uitgevoerd | Niet uitgevoerd | In afwachting |
| Voorbeeld zonder wijzigingen | Nog te verzamelen | Niet uitgevoerd | Niet uitgevoerd | In afwachting |

Controleer structurele invarianten los van taalkundige beoordelingen. Een geslaagde test voor het laden van prompts is geen kwaliteitsevaluatie, en één exact verwachte zin is niet de enige geldige vertaling. Als context, modeluitvoeringen of taalreview ontbreken, laat het voorstel dan in afwachting in plaats van te beweren dat het probleem is opgelost.