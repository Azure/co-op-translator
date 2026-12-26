# Nastavení Azure AI

Tento průvodce vám pomůže nakonfigurovat Azure OpenAI pro překlad textu a obrázků nebo přidat samostatnou službu OCR.

## Migrace z Azure Vision Image Analysis

!!! warning "Služba Azure Vision Image Analysis 4.0 bude ukončena 25. září 2028"
    Microsoft [označil Image Analysis 4.0 za zastaralou](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Po ukončení služby budou požadavky selhávat. Chcete-li tohoto poskytovatele dočasně nadále používat, výslovně nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` a ponechte přihlašovací údaje Azure AI Service.

Od verze 0.25.0 se při nenastaveném nebo prázdném poskytovateli vybere **GPT-6.1 Terra v Azure OpenAI**. Celý obrázek se odešle do nakonfigurovaného prostředku Azure OpenAI, i když jsou nastavené samostatné klíče OCR. Před upgradem si ověřte požadavky na zpracování dat a konfiguraci nasazení. To ovlivňuje `translate -img`, běhy bez příznaků typu obsahu a pracovní postupy API, které překládají obrázky. Běhů obsahujících pouze text se to netýká.

V souboru `.env` svého projektu nebo v kroku překladu `env` v GitHub Actions zvolte jednu z těchto možností.

| Poskytovatel | Nastavte `CO_OP_TRANSLATOR_VISION_PROVIDER` na | Co ověřit |
| --- | --- | --- |
| [GPT-6.1 Terra v Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (výchozí) | Nakonfigurujte nasazení Terra. Není potřeba samostatný klíč ani koncový bod OCR. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Ponechte svůj textový model. Ověřte, že prostředek, za kterým `AZURE_AI_SERVICE_ENDPOINT` se nachází, podporuje Read a že klíč patří k tomuto prostředku. |


Průvodce migrací OCR od Microsoftu [průvodce migrací OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) uvádí Document Intelligence jako alternativu. Před přepnutím celého pracovního postupu otestujte nového poskytovatele s novým obrázkem. Stávající překlady lze znovu použít z mezipaměti.

## Předpoklady

- Předplatné Azure.
- Oprávnění k vytvoření nebo použití prostředků Azure AI a nasazení modelů.
- Přístup k prostředkům Azure potřebným pro vybraného poskytovatele.

## Vytvoření projektu Azure AI

1. Otevřete [Azure AI Foundry](https://ai.azure.com).
2. Vytvořte nebo vyberte projekt.
3. Vytvořte nebo vyberte centrum AI pro projekt.
4. Po vytvoření otevřete přehled projektu.

## Nasazení modelu Azure OpenAI

1. V projektu otevřete **Modely a koncové body**.
2. Vyberte **Nasadit model**.
3. Pro výchozí pracovní postup s obrázky vyberte `gpt-6.1-terra` nebo pro text preferovaný model.
4. Nasaďte model.
5. Poznamenejte si koncový bod, název nasazení, název modelu, klíč API a verzi API.

!!! note
    Verze API Azure OpenAI se liší od verze modelu zobrazené v Azure AI Foundry. Pro své nasazení zvolte podporovanou verzi API.

## Překlad obrázků pomocí Azure OpenAI

Když je `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, obrázky používají nasazení chatu. U jiného textového modelu se obrázky ve výchozím nastavení zpracovávají nasazením s názvem `gpt-6.1-terra` ve stejném prostředku Azure. Nastavením `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` můžete přepsat kterýkoli z těchto názvů. U očíslovaných sad přihlašovacích údajů použijte odpovídající příponu, například `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Toto nastavení nikdy nemění překlad textu. Co-op Translator nezřizuje nasazení ani automaticky nepřepíná poskytovatele.

Použijte nasazení, které podporuje vstup obrázků, odpovědi ve formátu JSON object a nízkou úroveň úsilí při uvažování na koncovém bodu Azure OpenAI v1 Chat Completions. Následující příklad používá GPT-6.1 Terra. Název nasazení nahraďte názvem, který jste zvolili ve Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Spusťte `translate -l ko -img --root-dir ./sample-images --concurrency 1` s malou složkou obsahující nové obrázky. Stávající překlady se ukládají do mezipaměti podle zdroje, takže samotné přepnutí poskytovatele je neobnoví.

- Tento režim odešle celý první snímek do nakonfigurovaného nasazení Azure OpenAI. Můžete vynechat samostatné nastavení OCR a nezadávat `AZURE_AI_SERVICE_*`. Pro standardní konfiguraci Azure OpenAI a kontrolu stavu ponechte verzi API.
- Po úvodních kontrolách, včetně testu na malém obrázku, vrátí jeden požadavek na každý obrázek a cílový jazyk zdrojový text, překlad a obdélníky. Přechod na očíslovanou sadu přihlašovacích údajů může přidat další požadavky. Každé nasazení musí podporovat stejné funkce.
- Vykreslovací modul ponechává nezměněný text na místě. Chybějící, neplatné nebo sloučené obdélníky a neúplné odpovědi způsobí selhání obrázku ještě před uložením. Výslovně zadaný prázdný seznam ponechá původní obrázek.
- Před publikováním výsledky zkontrolujte. Malé popisky, otočený text, zalomené věty a blízké ikony mohou být umístěny nesprávně, i když jsou slova správná.

## Konfigurace samostatného OCR obrázků

Při překladu obrázků se extrahuje text a polygony pixelů, text se přeloží a přeložené řádky se vykreslí zpět do zdrojového obrázku. Celý obrázek se znovu negeneruje.

Chcete-li použít volitelné samostatné OCR, použijte **Document Intelligence Read** s verzí API `2024-11-30`. Použijte prostředek Document Intelligence nebo prostředek Foundry/Azure AI Services, který toto API podporuje. Vyberte jej pomocí `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Přihlašovací údaje OCR používají stejné `AZURE_AI_SERVICE_*` proměnné uvedené níže, včetně očíslovaných záložních sad.

Zdrojové obrázky PNG, JPEG a WebP se pro OCR normalizují do formátu PNG, aniž by se změnila pixelová mřížka vykreslovacího modulu. Stejně jako u stávajícího vykreslovacího modulu se u animovaných obrázků překládá pouze první snímek.

Při výběru Document Intelligence se přímo ověří připojení ke službě Read.

V projektu Azure AI najděte klíč a koncový bod Azure AI Services.

![Vyhledání informací o službě Azure AI](../../../docs/assets/find-azure-ai-info.png)

Poznamenejte si:

- koncový bod Azure AI Service
- klíč API Azure AI Service

## Proměnné prostředí

Přidejte přihlašovací údaje do souboru `.env` nebo do tajných údajů CI.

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

Textový model lze nadále konfigurovat: Terra je příkladem, nikoli pevně zakódovaným požadavkem. Chcete-li použít Luna, nastavte proměnné modelu a nasazení na dostupné nasazení Luna. Vybrané nasazení musí podporovat strukturovaný výstup překladu a zachovat jeden výstup pro každý řádek OCR.

Můžete také ponechat vybranou možnost `azure_openai` a nakonfigurovat stejné přihlašovací údaje `AZURE_AI_SERVICE_*` jako záložní. Pokud Azure OpenAI vrátí neplatnou nebo zkrácenou odpověď k obrázku, Co-op Translator zopakuje zpracování pouze daného obrázku a jazyka pomocí Document Intelligence Read a přeloží extrahované řádky v malých dávkách. Bez přihlašovacích údajů OCR se zobrazí chyba původní odpovědi.

Nejprve spusťte malý překlad obsahující pouze obrázky:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Neúspěšné obrázky se nahlásí jako chyby a CLI skončí s nenulovým kódem částečného selhání. Nenahradí se kopiemi původního obrázku, které by vypadaly jako úspěšné, a při dalším spuštění se zpracují znovu. U úspěšných obrázků, ve kterých nebyl rozpoznán žádný text, lze přesto ponechat původní obrázek. Metadata obrázků vytvořená před zaznamenáváním výslovného stavu úspěchu se zpracují znovu, protože starší metadata mohou popisovat neúspěšný návrat k původnímu obrázku.

Co-op Translator podporuje také volitelné záložní sady přihlašovacích údajů. Zkopírujte úplnou sadu pro poskytovatele a přidejte příponu, například `_1` nebo `_2`; všechny proměnné v záložní sadě musí mít stejnou příponu.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Další kroky

- Vraťte se do části [Konfigurace](configuration.md) a nastavte proměnné prostředí pro místní použití nebo CI.
- V části [Referenční příručka CLI](cli.md) najdete příkazy pro překlad.
- Pomocí [GitHub Actions](github-actions.md) můžete automatizovat žádosti o přijetí změn s překlady.