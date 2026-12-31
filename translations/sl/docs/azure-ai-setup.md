# Nastavitev Azure AI

S tem vodičem konfigurirajte Azure OpenAI za prevajanje besedila in slik ali dodajte ločeno storitev OCR.

## Selitev z Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 bo ukinjen 25. septembra 2028"
    Microsoft je [opustil Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Po ukinitvi zahteve ne bodo več uspešne. Če želite tega ponudnika začasno še naprej uporabljati, izrecno nastavite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` in ohranite poverilnice za Azure AI Service.

Od različice 0.25.0 naprej se ob nenastavljenem ali praznem ponudniku uporabi **GPT-6.1 Terra v storitvi Azure OpenAI**. Celotna slika se pošlje v konfigurirani vir Azure OpenAI, tudi če so nastavljeni ločeni ključi OCR. Pred nadgradnjo preverite zahteve glede obdelave podatkov in svojo uvedbo. To vpliva na `translate -img`, izvajanja brez zastavic vrste vsebine in delovne tokove API-ja, ki prevajajo slike. Izvajanja samo z besedilom niso prizadeta.

V datoteki `.env` svojega projekta ali v prevajalnem koraku `env` v GitHub Actions izberite eno od teh možnosti.

| Ponudnik | Nastavite `CO_OP_TRANSLATOR_VISION_PROVIDER` na | Kaj preveriti |
| --- | --- | --- |
| [GPT-6.1 Terra v storitvi Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (privzeto) | Konfigurirajte uvedbo Terra. Ločen ključ ali končna točka OCR ni potrebna. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Ohranite svoj besedilni model. Preverite, ali vir za `AZURE_AI_SERVICE_ENDPOINT` podpira Read in ali ključ pripada temu viru. |


Microsoftov [vodič za selitev OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) navaja Document Intelligence kot alternativo. Pred preklopom celotnega delovnega toka preizkusite novega ponudnika z novo sliko. Obstoječe prevode lahko znova uporabite iz predpomnilnika.

## Predpogoji

- Naročnina na Azure.
- Dovoljenje za ustvarjanje ali uporabo virov Azure AI in uvedb modelov.
- Dostop do virov Azure, ki jih zahteva izbrani ponudnik.

## Ustvarjanje projekta Azure AI

1. Odprite [Azure AI Foundry](https://ai.azure.com).
2. Ustvarite ali izberite projekt.
3. Ustvarite ali izberite središče AI za projekt.
4. Po ustvarjanju odprite pregled projekta.

## Uvedba modela Azure OpenAI

1. V projektu odprite **Models + endpoints**.
2. Izberite **Deploy model**.
3. Za privzeti slikovni potek dela izberite `gpt-6.1-terra` ali pa svoj želeni model za besedilo.
4. Uvedite model.
5. Zabeležite končno točko, ime uvedbe, ime modela, ključ API-ja in različico API-ja.

!!! note
    Različica API-ja Azure OpenAI je ločena od različice modela, prikazane v Azure AI Foundry. Izberite podprto različico API-ja za svojo uvedbo.

## Prevajanje slik z Azure OpenAI

Ko je `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, se za slike uporabi vaša uvedba klepeta. Pri drugem besedilnem modelu se za slike privzeto uporabi uvedba z imenom `gpt-6.1-terra` Nastavite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` za preglasitev enega ali drugega imena. Pri oštevilčenih naborih poverilnic uporabite ustrezno pripono, na primer `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Ta nastavitev nikoli ne spremeni prevajanja besedila. Co-op Translator ne zagotavlja uvedb in ne preklaplja samodejno med ponudniki.

Uporabite uvedbo, ki podpira slikovni vhod, odgovore v obliki JSON object in nizko raven razmišljanja na končni točki Azure OpenAI v1 Chat Completions. V spodnjem primeru je uporabljen GPT-6.1 Terra. Ime uvedbe zamenjajte z imenom, ki ste ga izbrali v Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Zaženite `translate -l ko -img --root-dir ./sample-images --concurrency 1` za majhno mapo z novimi slikami. Obstoječi prevodi se shranijo v predpomnilnik glede na izvor, zato samo preklop ponudnika ne osveži prevodov.

- V tem načinu se celotna prva sličica pošlje v konfigurirano uvedbo Azure OpenAI. Ločeno nastavitev OCR lahko preskočite in izpustite `AZURE_AI_SERVICE_*`. Ohranite različico API-ja za standardno konfiguracijo Azure OpenAI in preverjanje stanja.
- Po preverjanjih ob zagonu, vključno s preizkusom majhne slike, ena zahteva za vsako sliko in ciljni jezik vrne izvorno besedilo, prevod in pravokotnike. Preklop na oštevilčen nabor poverilnic lahko doda zahteve. Vsaka uvedba mora podpirati enake zmogljivosti.
- Izrisovalnik ohrani nespremenjeno besedilo na mestu. Manjkajoči, neveljavni ali združeni pravokotniki ter nepopolni odgovori povzročijo, da slika pred shranjevanjem ne uspe. Izrecno podan prazen seznam ohrani izvirnik.
- Pred objavo preglejte rezultate. Majhne oznake, zasukano besedilo, prelomi stavkov in bližnje ikone so lahko napačno umeščeni, tudi če so besede pravilne.

## Konfiguracija ločenega OCR za slike

Pri prevajanju slik se izluščijo besedilo in poligoni v slikovnih pikah, besedilo se prevede, nato pa se prevedene vrstice izrišejo nazaj na izvorno sliko. Celotna slika se ne ustvari znova.

Za neobvezni ločeni OCR uporabite **Document Intelligence Read** z različico API-ja `2024-11-30`. Uporabite vir Document Intelligence ali vir Foundry/Azure AI Services, ki podpira ta API. Izberite ga z nastavitvijo `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Poverilnice OCR uporabljajo iste `AZURE_AI_SERVICE_*` spremenljivke spodaj, vključno z oštevilčenimi nadomestnimi nabori.

Izvorne slike PNG, JPEG in WebP se za OCR pretvorijo v PNG, pri čemer se mreža slikovnih pik izrisovalnika ne spremeni. Tako kot pri obstoječem izrisovalniku se prevede samo prva sličica animirane slike.

Izbira Document Intelligence neposredno preveri povezljivost z Read.

V projektu Azure AI poiščite ključ in končno točko Azure AI Services.

![Poiščite podatke o storitvi Azure AI](../../../docs/assets/find-azure-ai-info.png)

Zabeležite:

- končno točko Azure AI Service
- ključ API-ja Azure AI Service

## Spremenljivke okolja

Poverilnice dodajte v datoteko `.env` ali skrivnosti CI.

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

Besedilni model je še vedno mogoče konfigurirati: Terra je primer, ne pa trdo kodirana zahteva. Če želite uporabiti Luno, nastavite spremenljivki modela in uvedbe na svojo razpoložljivo uvedbo Luna. Izbrana uvedba mora podpirati strukturiran izhod prevoda in ohraniti po en izhod za vsako vrstico OCR.

Lahko tudi ohranite izbrano možnost `azure_openai` in kot nadomestno možnost konfigurirate iste poverilnice `AZURE_AI_SERVICE_*` . Če Azure OpenAI vrne neveljaven ali skrajšan odgovor za sliko, Co-op Translator znova poskusi obdelati samo to sliko in jezik z Document Intelligence Read ter prevede izluščene vrstice v majhnih paketih. Če poverilnice OCR niso na voljo, se prikaže napaka prvotnega odgovora.

Najprej zaženite majhen prevod, ki vključuje samo slike:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Neuspele slike se prijavijo kot napake, CLI pa se konča z neničelno kodo za delni neuspeh. Ne nadomestijo se z navidezno uspešnimi kopijami izvirnika, ob naslednjem zagonu pa se znova poskusijo obdelati. Uspešne slike, pri katerih ni prepoznanega besedila, lahko še vedno ohranijo izvirnik. Metapodatki slik, ustvarjeni pred uvedbo izrecnega beleženja stanja uspeha, se obdelajo znova, saj lahko starejši metapodatki opisujejo neuspešno nadomestitev z izvirno sliko.

Co-op Translator podpira tudi neobvezne nadomestne nabore poverilnic. Podvojite celoten nabor ponudnika s priponami, kot sta `_1` ali `_2`; vse spremenljivke nadomestnega nabora morajo imeti enako pripono.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Naslednji koraki

- Vrnite se na [konfiguracijo](configuration.md) za nastavitev spremenljivk okolja za lokalno uporabo ali CI.
- Za ukaze za prevajanje uporabite [referenco CLI](cli.md) .
- Za avtomatizacijo zahtevkov za prevajanje uporabite [GitHub Actions](github-actions.md) .