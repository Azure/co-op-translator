# Postavljanje Azure AI-ja

Koristite ovaj vodič za konfiguriranje Azure OpenAI-ja za prevođenje teksta i slika ili dodavanje zasebne OCR usluge.

## Migracija s Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 prestaje biti dostupan 25. rujna 2028."
    Microsoft je [zastario Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Zahtjevi neće uspjeti nakon prestanka podrške. Da biste privremeno zadržali ovog pružatelja, izričito postavite `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` i zadržite vjerodajnice Azure AI Servicea.

Od verzije 0.25.0, ako pružatelj nije postavljen ili je prazan, odabire se **GPT-6.1 Terra na Azure OpenAI**. Ovo šalje cijelu sliku konfiguriranom Azure OpenAI resursu, čak i ako su prisutni zasebni OCR ključevi. Prije nadogradnje provjerite zahtjeve za obradu podataka i implementaciju. To utječe na `translate -img`, pokretanja bez oznaka vrste sadržaja i API tijekove rada koji prevode slike. Pokretanja samo s tekstom nisu zahvaćena.

Odaberite jednu od ovih mogućnosti u datoteci `.env` projekta ili u postavci koraka prevođenja `env` u GitHub Actions.

| Pružatelj | Postavite `CO_OP_TRANSLATOR_VISION_PROVIDER` na | Što provjeriti |
| --- | --- | --- |
| [GPT-6.1 Terra na Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (zadano) | Konfigurirajte implementaciju Terra. Zaseban OCR ključ ili krajnja točka nisu potrebni. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Zadržite tekstni model. Provjerite `AZURE_AI_SERVICE_ENDPOINT` podržava li resurs iza Read i pripada li ključ tom resursu. |


Microsoftov [vodič za migraciju OCR-a](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) navodi Document Intelligence kao alternativu. Isprobajte novog pružatelja na novoj slici prije prebacivanja cijelog tijeka rada. Postojeći prijevodi mogu se ponovno upotrijebiti iz predmemorije.

## Preduvjeti

- Pretplata na Azure.
- Dozvola za stvaranje ili korištenje resursa Azure AI-ja i implementacija modela.
- Pristup Azure resursima potrebnima za odabranog pružatelja.

## Stvaranje Azure AI projekta

1. Otvorite [Azure AI Foundry](https://ai.azure.com).
2. Stvorite ili odaberite projekt.
3. Stvorite ili odaberite AI središte za projekt.
4. Nakon stvaranja otvorite pregled projekta.

## Implementacija modela Azure OpenAI

1. U projektu otvorite **Models + endpoints**.
2. Odaberite **Deploy model**.
3. Odaberite `gpt-6.1-terra` za zadani tijek rada sa slikama ili željeni model za tekst.
4. Implementirajte model.
5. Zabilježite krajnju točku, naziv implementacije, naziv modela, API ključ i verziju API-ja.

!!! note
    Verzija API-ja Azure OpenAI odvojena je od verzije modela prikazane u Azure AI Foundryju. Odaberite podržanu verziju API-ja za svoju implementaciju.

## Prevođenje slika uz Azure OpenAI

Kada `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, slike koriste vašu implementaciju za chat. Uz drugi tekstni model, slike prema zadanim postavkama koriste implementaciju naziva `gpt-6.1-terra` Postavite `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` da biste nadjačali bilo koji od tih naziva. Za numerirane skupove vjerodajnica upotrijebite odgovarajući sufiks, kao što je `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Ova postavka nikad ne mijenja prevođenje teksta. Co-op Translator ne stvara implementacije niti automatski mijenja pružatelje.

Upotrijebite implementaciju koja podržava unos slika, odgovore u obliku JSON objekta i nisku razinu napora zaključivanja na krajnjoj točki Azure OpenAI v1 Chat Completions. Sljedeći primjer koristi GPT-6.1 Terra. Zamijenite naziv implementacije nazivom koji ste odabrali u Foundryju.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Pokrenite `translate -l ko -img --root-dir ./sample-images --concurrency 1` na maloj mapi s novim slikama. Postojeći prijevodi predmemoriraju se prema izvoru, pa samo prebacivanje pružatelja neće ih osvježiti.

- Ovaj način šalje cijeli prvi kadar vašoj konfiguriranoj Azure OpenAI implementaciji. Možete preskočiti zasebno OCR postavljanje i izostaviti `AZURE_AI_SERVICE_*`. Zadržite verziju API-ja za standardnu konfiguraciju Azure OpenAI-ja i provjeru ispravnosti.
- Nakon provjera pri pokretanju, uključujući malu probu slike, jedan zahtjev po slici i ciljnom jeziku vraća izvorni tekst, prijevod i pravokutnike. Vraćanje na numerirani skup vjerodajnica može dodati zahtjeve. Svaka implementacija mora podržavati iste mogućnosti.
- Renderer ostavlja nepromijenjeni tekst na mjestu. Nedostajući, nevaljani ili svedeni pravokutnici te nepotpuni odgovori uzrokuju neuspjeh slike prije spremanja. Izričito navedeni prazan popis zadržava izvornik.
- Pregledajte rezultate prije objave. Male oznake, zakrenuti tekst, prelomljene rečenice i obližnje ikone mogu biti pogrešno postavljeni čak i kada su riječi točne.

## Konfiguriranje zasebnog OCR-a za slike

Prevođenje slika izdvaja tekst i poligone u pikselima, prevodi tekst, a zatim iscrtava prevedene retke natrag na izvornu sliku. Ne generira ponovno cijelu sliku.

Za neobavezni zasebni OCR upotrijebite **Document Intelligence Read** s verzijom API-ja `2024-11-30`. Upotrijebite resurs Document Intelligence ili resurs Foundry/Azure AI Services koji podržava ovaj API. Odaberite ga pomoću `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR vjerodajnice koriste iste `AZURE_AI_SERVICE_*` varijable u nastavku, uključujući numerirane rezervne skupove.

Izvorne PNG, JPEG i WebP slike normaliziraju se u PNG za OCR bez promjene mreže piksela renderer-a. Kao i kod postojećeg renderer-a, prevodi se samo prvi kadar animirane slike.

Odabirom Document Intelligence izravno se provjerava povezivost s Read.

U projektu Azure AI pronađite ključ i krajnju točku usluge Azure AI Services.

![Pronalaženje informacija o usluzi Azure AI](../../../docs/assets/find-azure-ai-info.png)

Zabilježite:

- Krajnja točka usluge Azure AI
- API ključ usluge Azure AI

## Varijable okruženja

Dodajte vjerodajnice u svoju `.env` datoteku ili CI tajne.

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

Tekstni model ostaje konfigurabilan: Terra je primjer, a ne fiksni zahtjev. Da biste koristili Luna, postavite varijable modela i implementacije na dostupnu implementaciju Luna. Odabrana implementacija mora podržavati strukturirani izlaz za prijevod i očuvati jedan izlaz po OCR retku.

Možete i dalje zadržati `azure_openai` odabranim i konfigurirati iste `AZURE_AI_SERVICE_*` vjerodajnice kao rezervnu mogućnost. Ako Azure OpenAI vrati nevaljan ili skraćen odgovor slike, Co-op Translator ponavlja samo tu sliku i jezik pomoću Document Intelligence Read i prevodi izdvojene retke u malim skupinama. Bez OCR vjerodajnica prijavljuje se pogreška izvornog odgovora.

Najprije pokrenite malo prevođenje samo slika:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Neuspjele slike prijavljuju se kao neuspjele uz nenulti izlazni kod CLI-ja za djelomični neuspjeh. Ne zamjenjuju se kopijama izvornika koje izgledaju uspješno i pokušavaju se ponovno pri sljedećem pokretanju. Uspješne slike bez prepoznatog teksta i dalje mogu zadržati izvornik. Metapodaci slike stvoreni prije bilježenja izričitog statusa uspjeha obrađuju se ponovno jednom jer stariji metapodaci mogu opisivati neuspjeli povratak na izvornu sliku.

Co-op Translator podržava i neobavezne rezervne skupove vjerodajnica. Duplicirajte cijeli skup pružatelja sa sufiksima kao što su `_1` ili `_2`; sve varijable u rezervnom skupu moraju imati isti sufiks.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Sljedeći koraci

- Vratite se na [Konfiguracija](configuration.md) da biste postavili lokalne varijable okruženja ili varijable okruženja za CI.
- Upotrijebite [CLI Reference](cli.md) za naredbe prevođenja.
- Upotrijebite [GitHub Actions](github-actions.md) za automatizaciju zahtjeva za povlačenje prijevoda.