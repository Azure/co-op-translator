# Nastavenie Azure AI

Pomocou tejto príručky nakonfigurujete Azure OpenAI na preklad textu a obrázkov alebo pridáte samostatnú službu OCR.

## Migrácia z Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 bude ukončená 25. septembra 2028"
    Spoločnosť Microsoft [zastaráva Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Po ukončení prevádzky budú požiadavky zlyhávať. Ak chcete tohto poskytovateľa dočasne naďalej používať, výslovne nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` a ponechajte poverenia Azure AI Service.

Od verzie 0.25.0 sa pri nenastavenom alebo prázdnom poskytovateľovi vyberie **GPT-6.1 Terra v Azure OpenAI**. Tým sa celý obrázok odošle do nakonfigurovaného zdroja Azure OpenAI, aj keď sú zadané samostatné kľúče OCR. Pred aktualizáciou skontrolujte požiadavky na spracovanie údajov a nasadenie. Ovplyvňuje to `translate -img`, spustenia bez príznakov typu obsahu a pracovné postupy rozhrania API, ktoré prekladajú obrázky. Spustenia iba s textom to neovplyvňuje.

V súbore projektu `.env` alebo v kroku prekladu v `env` službe GitHub Actions vyberte jednu z týchto možností.

| Poskytovateľ | Nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER` na | Čo treba skontrolovať |
| --- | --- | --- |
| [GPT-6.1 Terra v Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (predvolený) | Nakonfigurujte nasadenie Terra. Samostatný kľúč ani koncový bod OCR nie sú potrebné. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Ponechajte svoj textový model. Overte, či zdroj, za ktorým sa nachádza `AZURE_AI_SERVICE_ENDPOINT` podporuje Read a či kľúč patrí tomuto zdroju. |


V [sprievodcovi migráciou OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) od spoločnosti Microsoft sa uvádza Document Intelligence ako alternatíva. Pred prepnutím celého pracovného postupu otestujte nového poskytovateľa s novým obrázkom. Existujúce preklady možno opätovne použiť z vyrovnávacej pamäte.

## Predpoklady

- Predplatné Azure.
- Povolenie na vytváranie alebo používanie zdrojov Azure AI a nasadení modelov.
- Prístup k zdrojom Azure potrebným pre zvoleného poskytovateľa.

## Vytvorenie projektu Azure AI

1. Otvorte [Azure AI Foundry](https://ai.azure.com).
2. Vytvorte alebo vyberte projekt.
3. Vytvorte alebo vyberte centrum AI pre projekt.
4. Po vytvorení otvorte prehľad projektu.

## Nasadenie modelu Azure OpenAI

1. V projekte otvorte **Modely a koncové body**.
2. Vyberte možnosť **Nasadiť model**.
3. Vyberte `gpt-6.1-terra` pre predvolený pracovný postup s obrázkami alebo svoj preferovaný model pre text.
4. Nasaďte model.
5. Poznačte si koncový bod, názov nasadenia, názov modelu, kľúč API a verziu API.

!!! poznámka
    Verzia API Azure OpenAI sa líši od verzie modelu zobrazenej v Azure AI Foundry. Vyberte verziu API podporovanú vaším nasadením.

## Preklad obrázkov pomocou Azure OpenAI

Keď `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, obrázky používajú vaše nasadenie chatu. Pri použití iného textového modelu sa obrázky predvolene spracúvajú nasadením s názvom `gpt-6.1-terra` v tom istom zdroji Azure. Nastavením `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` prepíšete ktorýkoľvek z týchto názvov. Pre očíslované sady poverení použite zodpovedajúcu príponu, napríklad `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Toto nastavenie nikdy nemení preklad textu. Co-op Translator nezriaďuje nasadenia ani automaticky nemení poskytovateľov.

Použite nasadenie, ktoré podporuje vstup obrázkov, odpovede vo formáte objektu JSON a nízku mieru uvažovania na koncovom bode Azure OpenAI v1 Chat Completions. Nasledujúci príklad používa GPT-6.1 Terra. Názov nasadenia nahraďte názvom, ktorý ste vybrali v Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Spustite `translate -l ko -img --root-dir ./sample-images --concurrency 1` pre malý priečinok s novými obrázkami. Existujúce preklady sa ukladajú do vyrovnávacej pamäte podľa zdroja, takže samotná zmena poskytovateľa ich neobnoví.

- Tento režim odošle celý prvý snímok do nakonfigurovaného nasadenia Azure OpenAI. Môžete vynechať samostatné nastavenie OCR aj položku `AZURE_AI_SERVICE_*`. Ponechajte verziu API pre štandardnú konfiguráciu Azure OpenAI a kontrolu stavu.
- Po úvodných kontrolách vrátane skúšobného spracovania malého obrázka vráti jedna požiadavka na každý obrázok a cieľový jazyk zdrojový text, preklad a obdĺžniky. Náhradný prechod na očíslovanú sadu poverení môže zvýšiť počet požiadaviek. Každé nasadenie musí podporovať rovnaké funkcie.
- Vykresľovač ponechá nezmenený text na pôvodnom mieste. Chýbajúce, neplatné alebo zlúčené obdĺžniky a neúplné odpovede spôsobia zlyhanie spracovania obrázka ešte pred uložením. Výslovne uvedený prázdny zoznam zachová originál.
- Pred zverejnením skontrolujte výsledky. Aj keď sú slová správne, drobné štítky, otočený text, zalomené vety a blízke ikony môžu byť umiestnené nesprávne.

## Konfigurácia samostatného OCR obrázkov

Pri preklade obrázka sa extrahuje text a polygóny v pixeloch, text sa preloží a preložené riadky sa vykreslia späť do zdrojového obrázka. Celý obrázok sa nevytvára nanovo.

Ak chcete použiť voliteľné samostatné OCR, použite **Document Intelligence Read** s verziou API `2024-11-30`. Použite zdroj Document Intelligence alebo zdroj Foundry/Azure AI Services, ktorý podporuje toto API. Vyberte ho pomocou `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Poverenia OCR používajú rovnaké `AZURE_AI_SERVICE_*` premenné uvedené nižšie vrátane očíslovaných náhradných sád.

Zdrojové obrázky PNG, JPEG a WebP sa pre OCR skonvertujú do formátu PNG bez zmeny pixelovej mriežky vykresľovača. Rovnako ako pri existujúcom vykresľovači sa z animovaného obrázka prekladá iba prvý snímok.

Výberom Document Intelligence sa priamo overí pripojenie k Read.

V projekte Azure AI vyhľadajte kľúč a koncový bod Azure AI Services.

![Vyhľadanie informácií o službe Azure AI](../../../docs/assets/find-azure-ai-info.png)

Poznačte si:

- koncový bod Azure AI Service
- kľúč API Azure AI Service

## Premenné prostredia

Pridajte poverenia do svojho súboru `.env` alebo do tajných údajov CI.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Textový model možno naďalej konfigurovať: Terra je príklad, nie pevne zakódovaná požiadavka. Ak chcete použiť Luna, nastavte premenné modelu a nasadenia na dostupné nasadenie Luna. Vybrané nasadenie musí podporovať štruktúrovaný výstup prekladu a zachovať jeden výstup pre každý riadok OCR.

Môžete tiež ponechať vybranú možnosť `azure_openai` a nakonfigurovať rovnaké poverenia `AZURE_AI_SERVICE_*` ako náhradné. Ak Azure OpenAI vráti neplatnú alebo skrátenú odpoveď s obrázkom, Co-op Translator zopakuje spracovanie iba daného obrázka a jazyka pomocou Document Intelligence Read a preloží extrahované riadky v malých dávkach. Ak poverenia OCR nie sú k dispozícii, zobrazí sa chyba pôvodnej odpovede.

Najprv spustite preklad iba s obrázkom v malom rozsahu:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Neúspešné obrázky sa nahlásia ako zlyhania a rozhranie CLI vráti nenulový ukončovací kód čiastočného zlyhania. Nenahradia sa kópiami originálu, ktoré by vyzerali ako úspešné, a pri ďalšom spustení sa spracujú znova. Pri úspešne spracovaných obrázkoch, v ktorých sa nerozpoznal žiadny text, sa môže zachovať originál. Metadáta obrázkov vytvorené pred zaznamenávaním výslovného stavu úspechu sa spracujú znova, pretože staršie metadáta môžu označovať neúspešný návrat k pôvodnému obrázku.

Co-op Translator podporuje aj voliteľné náhradné sady poverení. Duplikujte úplnú sadu poskytovateľa s príponami, ako sú `_1` alebo `_2`; všetky premenné v náhradnej sade musia mať rovnakú príponu.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Ďalšie kroky

- Vráťte sa do časti [Konfigurácia](configuration.md) a nastavte premenné prostredia lokálne alebo v CI.
- Pomocou [Referenčnej príručky CLI](cli.md) spúšťajte príkazy prekladu.
- Pomocou [GitHub Actions](github-actions.md) automatizujte požiadavky na stiahnutie s prekladmi.