# Bidra med språkliga förbättringar

Dina språkkunskaper kan hjälpa till att förbättra Co-op Translator. Börja med ett exempel, ett föreslaget rättningsförslag och en förklaring via [formuläret för översättningsfeedback](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml). Du behöver inte skriva kod eller betala för en modellkörning.

## Från rapport till gemensam förbättring

1. En bidragsgivare tillhandahåller ett källtextutdrag, dess översättning och sammanhang.
2. En språkgranskare kontrollerar betydelse, naturlighet och om förslaget är beroende av en viss lokal eller kurs.
3. En underhållsansvarig avgör om korrigeringen hör hemma i källkursen, en gemensam språkinstruktion, en terminologikonfiguration eller översättningskod.
4. För en gemensam regel jämför en underhållsansvarig resultat före och efter ändringen på det rapporterade exemplet och orelaterade exempel. Bidragsgivare kan granska dessa resultat utan att själva köra verktyget.
5. Den resulterande PR:en länkar till rapporten och ger erkännande till personerna som bidrog med exempel och granskning. Driftsättning eller återskapande i kodförråd som använder det är ett separat steg.

En rapport ändrar inte automatiskt prompter eller återskapar kursöversättningar. Kursspecifika korrigeringar bör förbli kopplade till kursens kodförråd. Utgå inte från att en manuell ändring överlever en senare nyöversättning; bekräfta hur det fungerar i det aktuella arbetsflödet.

## Befintligt exempel: japanska Markdown-länkar

Den [japanska instruktionsfilen](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) instruerar modellen att översätta länktexten och samtidigt bevara Markdown-syntaxen och länkens mål. Till exempel får en länk som skrivs som `[text](../../../docs/URL)` inte bli `「text」（URL）`.

Det här är ett avgränsat exempel på en språkregel som stöds av en illustration av korrekt och felaktig utdata. Det är inte ett bevis på att promptinstruktioner ensamma garanterar korrekt Markdown.

Den [Markdown-promptbyggaren](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) läser in `templates/language/<language_code>.md` med en språkkod som gjorts till gemener och trimmats. Om ingen fil finns används de gemensamma instruktionerna. Detta beskriver Markdown-promptens väg; utgå inte från att alla bild- eller andra översättningsvägar använder samma instruktioner.

De [prompttesterna](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) kontrollerar att de japanska instruktionerna ingår. Det verifierar sammanställningen av prompten, inte översättningskvaliteten.

## Vad hör hemma i en språkregel?

Föreslå en avgränsad, repeterbar korrigering med ett källexempel, förväntat beteende och ett motexempel där regeln inte ska tillämpas. Bevara betydelse, platshållare, kod, webbadresser och dokumentstruktur. Gör inte en persons stilpreferens eller en kurs terminologi till en universell regel.

Den aktuella [ordlisteimplementeringen](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) skyddar termer från att översättas. Det är inte en terminologiordlista från källspråk till målspråk. Diskutera nytt terminologibeteende innan du lovar det till bidragsgivare.

## Gemenskapsexempel: rapport om ett japanskt produktnamn

I [rapporten #527](https://github.com/Azure/co-op-translator/issues/527), identifierade @hyoshioka0128 en japansk översättning där produktnamnet hade ändrats `Co-op Translator` till `Co-op 翻訳`. Rapporten innehöll en länk till det berörda dokumentet och en skärmbild, vilket gjorde problemet lätt att hitta.

Bidragsgivaren länkade också till en [relaterad kurs-PR](https://github.com/microsoft/AZD-for-beginners/pull/109). I ärendediskussionen bekräftade den underhållsansvarige rapporten och föreslog att undersöka varför namnet ändrats, bland annat terminologiskydd, ordlistans beteende och översättningsvägen.

Detta visar hur en liten rapport kan bidra till en undersökning som går utöver en enskild ordalydelsekorrigering. Det är inte ett verifierat/före- och efterresultat eller bevis för att instruktionerna ovan om japanska Markdown-länkar åtgärdade problemet med produktnamnet.

Du kan bidra på samma sätt: dela originaltexten, den aktuella översättningen, det föreslagna rättningsförslaget och varför det spelar roll. Lägg till en dokumentlänk eller skärmbild när det är användbart. Du behöver inte diagnostisera orsaken eller skriva en prompt innan du rapporterar problemet.

## Validering innan en regel införs

Använd samma källprov, översättarversion och leverantör/modell och genereringsinställningar för baslinje- och kandidatkörningar, och ändra endast den föreslagna instruktionen. Dokumentera den faktiska promptändringen och resultaten; upprepa exemplen vid behov för att skilja en konsekvent effekt från variation i resultaten. Ta med det rapporterade felet, kontrasterande sammanhang och exempel som redan översätts korrekt.

| Exempel | Källtext/sammanhang | Baslinjeresultat | Kandidatresultat | Granskarens bedömning |
| --- | --- | --- | --- | --- |
| Rapporterat fel | Att samla in | Inte körd | Inte körd | Väntar |
| Motexempel | Att samla in | Inte körd | Inte körd | Väntar |
| Opåverkat exempel | Att samla in | Inte körd | Inte körd | Väntar |

Kontrollera strukturella invariabler separat från språkliga bedömningar. Ett godkänt test av promptinläsning är inte en kvalitetsutvärdering, och en enda exakt förväntad mening är inte den enda giltiga översättningen. Om sammanhang, modellkörningar eller språkgranskning saknas ska förslaget förbli väntande i stället för att hävda att problemet är löst.