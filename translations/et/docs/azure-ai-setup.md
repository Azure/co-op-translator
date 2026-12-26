# Azure AI häälestamine

Kasuta seda juhendit Azure OpenAI konfigureerimiseks teksti ja piltide tõlkimiseks või eraldi OCR-teenuse lisamiseks.

## Azure Vision Image Analysisest üleminek

!!! warning "Azure Vision Image Analysis 4.0 kasutus lõpeb 25. septembril 2028"
    Microsoft on [tunnistanud Image Analysis 4.0 aegunuks](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Pärast kasutusaja lõppu päringud nurjuvad. Selle teenusepakkuja ajutiseks kasutamiseks määra selgesõnaliselt `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ja kasuta edasi Azure AI Service'i mandaate.

Alates versioonist 0.25.0 valitakse määramata või tühja teenusepakkuja korral **Azure OpenAI teenuses töötav GPT-6.1 Terra**. See saadab kogu pildi sinu konfigureeritud Azure OpenAI ressursile, isegi kui eraldi OCR-võtmed on olemas. Enne versiooni uuendamist kontrolli andmetöötluse nõudeid ja juurutust. See mõjutab `translate -img`sisuta käivitusi, millel pole sisutüübi lippe, ning API töövooge, mis tõlgivad pilte. Ainult teksti sisaldavaid käivitusi see ei mõjuta.

Vali projekti `.env` failis või tõlkimisetapis `env` GitHub Actionsis üks järgmistest valikutest.

| Teenusepakkuja | Määra `CO_OP_TRANSLATOR_VISION_PROVIDER` väärtuseks | Mida kontrollida |
| --- | --- | --- |
| [Azure OpenAI teenuses töötav GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (vaikimisi) | Konfigureeri oma Terra juurutus. Eraldi OCR-võtit ega lõpp-punkti pole vaja. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Jäta tekstimudel samaks. Veendu, et ressursil, mille taga asub `AZURE_AI_SERVICE_ENDPOINT` oleks Read toetatud ja et võti kuuluks sellele ressursile. |


Microsofti [OCR-i üleminekujuhendis](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) on Document Intelligence loetletud alternatiivina. Enne kogu töövoo vahetamist katseta uut teenusepakkujat uue pildiga. Olemasolevaid tõlkeid saab vahemälust taaskasutada.

## Eeltingimused

- Azure'i tellimus.
- Õigus luua või kasutada Azure AI ressursse ja mudelijuurutusi.
- Juurdepääs valitud teenusepakkuja jaoks vajalikele Azure'i ressurssidele.

## Azure AI projekti loomine

1. Ava [Azure AI Foundry](https://ai.azure.com).
2. Loo või vali projekt.
3. Loo või vali projekti jaoks AI-keskus.
4. Pärast loomist ava projekti ülevaade.

## Azure OpenAI mudeli juurutamine

1. Ava projektis **Models + endpoints**.
2. Vali **Deploy model**.
3. Vali `gpt-6.1-terra` vaikimisi pilditöövoo jaoks või teksti jaoks eelistatud mudel.
4. Juuruta mudel.
5. Pane kirja lõpp-punkt, juurutuse nimi, mudeli nimi, API-võti ja API versioon.

!!! note
    Azure OpenAI API versioon erineb Azure AI Foundrys kuvatavast mudeli versioonist. Vali juurutuse jaoks toetatud API versioon.

## Piltide tõlkimine Azure OpenAI abil

Kui `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, kasutatakse piltide jaoks sinu vestlusjuurutust. Kui kasutad muud tekstimudelit, valitakse piltide jaoks vaikimisi sama Azure'i ressursi juurutus nimega `gpt-6.1-terra` Selle nime muutmiseks määra `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` . Nummerdatud mandaadikogumite puhul kasuta vastavat järelliidet, näiteks `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. See säte ei muuda kunagi teksti tõlkimist. Co-op Translator ei loo juurutusi ega vaheta teenusepakkujaid automaatselt.

Kasuta juurutust, mis toetab pildisisendit, JSON-objektina vastuseid ja väikest arutlustuge Azure OpenAI v1 Chat Completionsi lõpp-punktis. Järgmises näites kasutatakse GPT-6.1 Terrat. Asenda juurutuse nimi Foundrys valitud nimega.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Käivita `translate -l ko -img --root-dir ./sample-images --concurrency 1` väikese kaustaga, mis sisaldab uusi pilte. Olemasolevad tõlked salvestatakse allika järgi vahemällu, nii et ainult teenusepakkuja vahetamine neid ei värskenda.

- See režiim saadab kogu esimese kaadri sinu konfigureeritud Azure OpenAI juurutusele. Eraldi OCR-i seadistuse võib vahele jätta ja `AZURE_AI_SERVICE_*`ära määrata. Jäta API versioon standardse Azure OpenAI konfiguratsiooni ja seisundikontrolli jaoks alles.
- Pärast käivituskontrolle, sealhulgas väikese pildipäringu katsetamist, tagastab üks päring iga pildi ja sihtkeele kohta lähtekeelse teksti, tõlke ja ristkülikud. Nummerdatud mandaadikogumile varuvariandina üleminek võib lisada päringuid. Iga juurutus peab toetama samu võimalusi.
- Renderdaja jätab muutmata teksti oma kohale. Puuduvate, vigaste või kokkuvajunud ristkülikute ja mittetäielike vastuste korral pildi salvestamine nurjub. Selgesõnaliselt tühi loend jätab algse pildi alles.
- Enne avaldamist kontrolli tulemusi. Väikesed sildid, pööratud tekst, reavahetustega laused ja lähedal asuvad ikoonid võivad sattuda valesse kohta ka siis, kui sõnad on õiged.

## Eraldi pildi-OCR-i konfigureerimine

Piltide tõlkimisel eraldatakse tekst ja pikslipolügoonid, tõlgitakse tekst ning renderdatakse tõlgitud read tagasi lähtepilti. Kogu pilti uuesti ei genereerita.

Soovi korral eraldi OCR-i kasutamiseks vali **Document Intelligence Read** API versiooniga `2024-11-30`. Kasuta Document Intelligence'i ressurssi või Foundry/Azure AI Servicesi ressurssi, mis seda API-t toetab. Vali see seadega `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR-i mandaadid kasutavad samu `AZURE_AI_SERVICE_*` allpool kirjeldatud muutujaid, sealhulgas nummerdatud varukomplekte.

Lähte-PNG-, JPEG- ja WebP-pildid teisendatakse OCR-i jaoks PNG-vormingusse, muutmata renderdaja pikslivõrgustikku. Nagu olemasoleva renderdajagi puhul, tõlgitakse animeeritud pildist ainult esimene kaader.

Document Intelligence'i valimine kontrollib ühendust otse Readiga.

Leia oma Azure AI projektist Azure AI Servicesi võti ja lõpp-punkt.

![Azure AI teenuse teabe leidmine](../../../docs/assets/find-azure-ai-info.png)

Pane kirja:

- Azure AI Service'i lõpp-punkt
- Azure AI Service'i API-võti

## Keskkonnamuutujad

Lisa mandaadid oma `.env` faili või CI saladustesse.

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

Tekstimudelit saab endiselt konfigureerida: Terra on näide, mitte kõvakodeeritud nõue. Luna kasutamiseks määra mudeli ja juurutuse muutujate väärtuseks sinu käsutuses olev Luna juurutus. Valitud juurutus peab toetama struktureeritud tõlkeväljundit ja tagama ühe väljundi iga OCR-rea kohta.

Võid ka jätta valituks `azure_openai` ja konfigureerida samad `AZURE_AI_SERVICE_*` mandaadid varuvariandina. Kui Azure OpenAI tagastab vigase või kärbitud pildivastuse, proovib Co-op Translator uuesti ainult seda pilti ja keelt, kasutades Document Intelligence Readi, ning tõlgib eraldatud read väikeste partiidena. Ilma OCR-i mandaatideta kuvatakse algse vastuse viga.

Tee kõigepealt väike, ainult pilte sisaldav tõlkeproov:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Tõlkimata jäänud piltidest antakse teada nurjunud piltidena ja CLI väljumiskood näitab osalist nurjumist. Neid ei asendata originaali näiliselt edukate koopiatega ning järgmisel käivitamisel proovitakse neid uuesti. Edukalt töödeldud pildid, millel teksti ei tuvastatud, võivad siiski algse pildi alles jätta. Enne selgesõnalise õnnestumisoleku salvestamist loodud piltide metaandmed töödeldakse üks kord uuesti, sest vanemad metaandmed võivad kirjeldada nurjunud algse pildi varuvarianti.

Co-op Translator toetab ka valikulisi varu-mandaadikogumeid. Tee teenusepakkuja täielikust mandaadikogumist koopia, kasutades järelliiteid, näiteks `_1` või `_2`; varukogumi kõigil muutujatel peab olema sama järelliide.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Järgmised sammud

- Naase lehele [Konfigureerimine](configuration.md) kohalike või CI keskkonnamuutujate seadistamiseks.
- Kasuta [CLI viidet](cli.md) tõlkekäskude jaoks.
- Kasuta [GitHub Actionsit](github-actions.md) tõlke-pull-päringute automatiseerimiseks.