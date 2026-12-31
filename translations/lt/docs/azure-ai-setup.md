# Azure AI sąranka

Naudokite šį vadovą, kad sukonfigūruotumėte Azure OpenAI tekstui ir vaizdams versti arba pridėtumėte atskirą OCR paslaugą.

## Perėjimas nuo Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 veikimas bus nutrauktas 2028 m. rugsėjo 25 d."
    Microsoft [nebepalaiko Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Nutraukus veikimą užklausos nebebus apdorojamos. Jei norite laikinai toliau naudoti šį teikėją, aiškiai nustatykite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ir toliau naudokite Azure AI Service kredencialus.

Nuo 0.25.0 versijos, jei teikėjas nenurodytas arba jo reikšmė tuščia, pasirenkamas **GPT-6.1 Terra per Azure OpenAI**. Visas vaizdas siunčiamas į jūsų sukonfigūruotą Azure OpenAI išteklių, net jei yra atskiri OCR raktai. Prieš atnaujindami patikrinkite duomenų tvarkymo reikalavimus ir diegimą. Tai turi įtakos `translate -img`, vykdymams be turinio tipo vėliavėlių ir API darbo eigoms, kuriomis verčiami vaizdai. Tik tekstui skirtiems vykdymams tai įtakos neturi.

projekto `.env` failo arba vertimo veiksmo `env` „GitHub Actions“ konfigūracijoje.

| Teikėjas | Nustatykite `CO_OP_TRANSLATOR_VISION_PROVIDER` į | Ką patikrinti |
| --- | --- | --- |
| [GPT-6.1 Terra per Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (numatytoji reikšmė) | Sukonfigūruokite Terra diegimą. Atskiras OCR raktas ar galinis punktas nereikalingas. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Palikite savo teksto modelį. Patikrinkite, ar išteklius, kuriame veikia `AZURE_AI_SERVICE_ENDPOINT` palaiko Read ir ar raktas priklauso tam ištekliui. |


„Microsoft“ [OCR perkėlimo vadove](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) Document Intelligence nurodoma kaip alternatyva. Prieš pakeisdami visą darbo eigą, išbandykite naują teikėją su nauju vaizdu. Esamus vertimus galima pakartotinai naudoti iš podėlio.

## Būtinosios sąlygos

- Azure prenumerata.
- Leidimas kurti arba naudoti Azure AI išteklius ir modelių diegimus.
- Prieiga prie Azure išteklių, reikalingų jūsų pasirinktam teikėjui.

## Sukurkite Azure AI projektą

1. Atidarykite [Azure AI Foundry](https://ai.azure.com).
2. Sukurkite arba pasirinkite projektą.
3. Sukurkite arba pasirinkite projektui skirtą AI telkinį.
4. Sukūrę projektą atidarykite jo apžvalgą.

## Įdiekite Azure OpenAI modelį

1. Projekte atidarykite **Models + endpoints**.
2. Pasirinkite **Deploy model**.
3. Pasirinkite `gpt-6.1-terra` numatytajai vaizdų darbo eigai arba pageidaujamą teksto modelį.
4. Įdiekite modelį.
5. Užsirašykite galinį punktą, diegimo pavadinimą, modelio pavadinimą, API raktą ir API versiją.

!!! note
    Azure OpenAI API versija skiriasi nuo Azure AI Foundry rodomos modelio versijos. Pasirinkite jūsų diegimui palaikomą API versiją.

## Verskite vaizdus naudodami Azure OpenAI

Kai `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, vaizdams naudojamas jūsų pokalbių diegimas. Naudojant kitą teksto modelį, vaizdams pagal numatytuosius nustatymus naudojamas diegimas, pavadintas `gpt-6.1-terra` Nustatykite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` kad pakeistumėte bet kurį pavadinimą. Numeruotoms kredencialų grupėms naudokite atitinkamą priesagą, pvz., `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Šis nustatymas niekada nekeičia teksto vertimo. Co-op Translator automatiškai nesukuria diegimų ir nekeičia teikėjų.

Naudokite diegimą, kuris Azure OpenAI v1 Chat Completions galiniame punkte palaiko vaizdo įvestį, JSON objektų atsakymus ir nedidelį samprotavimo lygį. Toliau pateiktame pavyzdyje naudojamas GPT-6.1 Terra. Pakeiskite diegimo pavadinimą Foundry pasirinktu pavadinimu.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Paleiskite `translate -l ko -img --root-dir ./sample-images --concurrency 1` su nedideliu aplanku, kuriame yra naujų vaizdų. Esami vertimai podėliuojami pagal šaltinį, todėl vien pakeitus teikėją jie neatnaujinami.

- Šiuo režimu visas pirmasis kadras siunčiamas į jūsų sukonfigūruotą Azure OpenAI diegimą. Galite praleisti atskirą OCR sąranką ir nenurodyti `AZURE_AI_SERVICE_*`. Standartinei Azure OpenAI konfigūracijai ir būklės patikrai palikite API versiją.
- Atlikus paleisties patikras, įskaitant nedidelį vaizdo bandymą, kiekvienam vaizdui ir tikslinei kalbai pateikiama viena užklausa, grąžinanti šaltinio tekstą, vertimą ir stačiakampius. Grįžtant prie numeruotos kredencialų grupės gali būti siunčiama daugiau užklausų. Kiekvienas diegimas turi palaikyti tas pačias galimybes.
- Atvaizduoklis palieka nepakeistą tekstą pradinėje vietoje. Jei stačiakampių trūksta, jie negalioja arba yra sujungti, arba atsakymas nepilnas, vaizdo išsaugoti nepavyksta. Aiškiai nurodytas tuščias sąrašas palieka originalą.
- Prieš publikuodami patikrinkite rezultatus. Net jei žodžiai teisingi, mažos etiketės, pasuktas tekstas, į kelias eilutes perskeltos frazės ir netoliese esančios piktogramos gali būti netinkamai išdėstytos.

## Sukonfigūruokite atskirą vaizdų OCR

Verčiant vaizdus ištraukiamas tekstas ir pikselių daugiakampiai, tekstas išverčiamas, tada išverstos eilutės atvaizduojamos šaltinio vaizde. Visas vaizdas iš naujo negeneruojamas.

Jei pasirenkate atskirą OCR, naudokite **Document Intelligence Read** su API versija `2024-11-30`. Naudokite Document Intelligence išteklių arba Foundry/Azure AI Services išteklių, palaikantį šią API. Pasirinkite jį naudodami `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR kredencialams naudojami tie patys `AZURE_AI_SERVICE_*` toliau nurodyti kintamieji, įskaitant numeruotas atsargines grupes.

Šaltinio PNG, JPEG ir WebP vaizdai OCR tikslais normalizuojami į PNG, nekeičiant atvaizduoklio pikselių tinklelio. Kaip ir esamas atvaizduoklis, iš animuoto vaizdo išverčia tik pirmąjį kadrą.

Pasirinkus Document Intelligence, tiesiogiai patikrinamas ryšys su Read.

Azure AI projekte raskite Azure AI Services raktą ir galinį punktą.

![Raskite Azure AI paslaugos informaciją](../../../docs/assets/find-azure-ai-info.png)

Užsirašykite:

- Azure AI Service galinį punktą
- Azure AI Service API raktą

## Aplinkos kintamieji

Pridėkite kredencialus prie savo `.env` failo arba CI slaptųjų duomenų.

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

Teksto modelį vis dar galima konfigūruoti: Terra yra tik pavyzdys, o ne privalomas modelis. Jei norite naudoti Luna, nustatykite modelio ir diegimo kintamuosius į jūsų turimą Luna diegimą. Pasirinktas diegimas turi palaikyti struktūrizuotą vertimo išvestį ir pateikti po vieną išvestį kiekvienai OCR eilutei.

Taip pat galite palikti pasirinktą `azure_openai` ir sukonfigūruoti tuos pačius `AZURE_AI_SERVICE_*` kredencialus kaip atsarginį variantą. Jei Azure OpenAI grąžina netinkamą arba sutrumpintą vaizdo atsakymą, Co-op Translator bando išversti tik tą vaizdą ir kalbą naudodamas Document Intelligence Read ir mažomis grupėmis išverčia ištrauktas eilutes. Jei OCR kredencialų nėra, pranešama apie pradinę atsakymo klaidą.

Pirmiausia išverskite nedidelį kiekį tik vaizdų:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Apie vaizdus, kurių nepavyko apdoroti, pranešama kaip apie nesėkmes, o CLI grąžina ne nulinį dalinės nesėkmės kodą. Jie nepakeičiami sėkmingomis atrodančiomis originalo kopijomis ir iš naujo apdorojami kitą kartą paleidus. Sėkmingai apdorotuose vaizduose, kuriuose neatpažintas joks tekstas, vis tiek gali būti paliktas originalas. Vaizdo metaduomenys, sukurti prieš įrašant aiškią sėkmės būseną, apdorojami iš naujo vieną kartą, nes senesni metaduomenys gali nurodyti nesėkmingą originalo atsarginį variantą.

Co-op Translator taip pat palaiko pasirenkamas atsargines kredencialų grupes. Nukopijuokite visą teikėjo kredencialų rinkinį ir pridėkite priesagą, pvz., `_1` arba `_2`; visų atsarginės grupės kintamųjų priesaga turi būti vienoda.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Tolesni veiksmai

- Grįžkite į [konfigūraciją](configuration.md) ir nustatykite aplinkos kintamuosius vietinėje aplinkoje arba CI.
- Naudokite [CLI nuorodą](cli.md) vertimo komandoms.
- Naudokite [GitHub Actions](github-actions.md) vertimo užklausų ištraukoms automatizuoti.