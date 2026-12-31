# Configurare Azure AI

Folosiți acest ghid pentru a configura Azure OpenAI pentru traducerea textului și a imaginilor sau pentru a adăuga un serviciu OCR separat.

## Migrarea de la Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 se retrage la 25 septembrie 2028"
    Microsoft a [întrerupt suportul pentru Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Solicitările vor eșua după retragere. Pentru a păstra temporar acest furnizor, setați explicit `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` și păstrați acreditările Azure AI Service.

Începând cu versiunea 0.25.0, un furnizor nesetat sau gol selectează **GPT-6.1 Terra pe Azure OpenAI**. Astfel, imaginea completă este trimisă către resursa Azure OpenAI configurată, chiar dacă sunt prezente chei OCR separate. Verificați cerințele privind gestionarea datelor și implementarea înainte de actualizare. Acest lucru afectează `translate -img`, rulările fără indicatoare de tip de conținut și fluxurile de lucru API care traduc imagini. Rulările care procesează doar text nu sunt afectate.

Alegeți una dintre aceste opțiuni în fișierul `.env` proiectului sau în pasul de traducere `env` din GitHub Actions.

| Furnizor | Setați `CO_OP_TRANSLATOR_VISION_PROVIDER` la | Ce trebuie verificat |
| --- | --- | --- |
| [GPT-6.1 Terra pe Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (implicit) | Configurați implementarea Terra. Nu este necesară o cheie OCR separată sau un endpoint. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Păstrați modelul de text. Verificați dacă resursa din spatele `AZURE_AI_SERVICE_ENDPOINT` acceptă Read și dacă cheia aparține acelei resurse. |


Ghidul de migrare OCR al [Microsoft](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) prezintă Document Intelligence ca alternativă. Testați noul furnizor cu o imagine nouă înainte de a schimba întregul flux de lucru. Traducerile existente pot fi reutilizate din cache.

## Cerințe preliminare

- Un abonament Azure.
- Permisiunea de a crea sau utiliza resurse Azure AI și implementări de modele.
- Acces la resursele Azure necesare pentru furnizorul ales.

## Crearea unui proiect Azure AI

1. Deschideți [Azure AI Foundry](https://ai.azure.com).
2. Creați sau selectați un proiect.
3. Creați sau selectați un hub AI pentru proiect.
4. Deschideți prezentarea generală a proiectului după creare.

## Implementarea unui model Azure OpenAI

1. În proiect, deschideți **Modele + endpointuri**.
2. Selectați **Implementare model**.
3. Alegeți `gpt-6.1-terra` pentru fluxul de lucru implicit cu imagini sau modelul preferat pentru text.
4. Implementați modelul.
5. Notați endpointul, numele implementării, numele modelului, cheia API și versiunea API.

!!! note
    Versiunea API Azure OpenAI este separată de versiunea modelului afișată în Azure AI Foundry. Alegeți o versiune API acceptată de implementarea dvs.

## Traducerea imaginilor cu Azure OpenAI

Când `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, imaginile folosesc implementarea de chat. Dacă utilizați un alt model de text, imaginile folosesc implicit implementarea numită `gpt-6.1-terra` pentru a suprascrie oricare dintre nume. Pentru seturile de acreditări numerotate, folosiți sufixul corespunzător, de exemplu `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` Setați `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Această setare nu modifică niciodată traducerea textului. Co-op Translator nu creează implementări și nu schimbă automat furnizorii.

Folosiți o implementare care acceptă intrări de imagini, răspunsuri în format JSON object și un efort redus de raționare pe endpointul Azure OpenAI v1 Chat Completions. Exemplul următor folosește GPT-6.1 Terra. Înlocuiți numele implementării cu cel ales în Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Rulați `translate -l ko -img --root-dir ./sample-images --concurrency 1` într-un folder mic cu imagini noi. Traducerile existente sunt stocate în cache în funcție de sursă, așadar simpla schimbare a furnizorului nu le actualizează.

- Acest mod trimite primul cadru complet către implementarea Azure OpenAI configurată. Puteți omite configurarea OCR separată și puteți să nu specificați `AZURE_AI_SERVICE_*`. Păstrați versiunea API pentru configurația standard Azure OpenAI și verificarea stării de funcționare.
- După verificările de pornire, inclusiv o probă cu o imagine mică, o solicitare pentru fiecare imagine și limbă țintă returnează textul sursă, traducerea și dreptunghiurile. Revenirea la un set de acreditări numerotat poate adăuga solicitări. Fiecare implementare trebuie să accepte aceleași capabilități.
- Programul de randare păstrează neschimbat textul care nu a fost modificat. Dreptunghiurile lipsă, nevalide sau suprapuse și răspunsurile incomplete duc la eșecul procesării imaginii înainte de salvare. O listă goală explicită păstrează imaginea originală.
- Verificați rezultatele înainte de publicare. Etichetele mici, textul rotit, propozițiile încadrate pe mai multe rânduri și pictogramele apropiate pot fi poziționate greșit chiar dacă textul este corect.

## Configurarea OCR separat pentru imagini

Traducerea imaginilor extrage textul și poligoanele în pixeli, traduce textul, apoi randează liniile traduse înapoi în imaginea sursă. Imaginea nu este regenerată în întregime.

Pentru OCR separat opțional, utilizați **Document Intelligence Read** cu versiunea API `2024-11-30`. Utilizați o resursă Document Intelligence sau o resursă Foundry/Azure AI Services care acceptă acest API. Selectați-o cu `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Acreditările OCR folosesc aceleași `AZURE_AI_SERVICE_*` variabile de mai jos, inclusiv seturile de rezervă numerotate.

Imaginile sursă PNG, JPEG și WebP sunt normalizate la PNG pentru OCR fără a modifica grila de pixeli a programului de randare. La fel ca în cazul programului de randare existent, este tradus doar primul cadru al unei imagini animate.

Selectarea Document Intelligence verifică direct conectivitatea la Read.

În proiectul Azure AI, găsiți cheia și endpointul Azure AI Services.

![Găsiți informațiile despre Azure AI Service](../../../docs/assets/find-azure-ai-info.png)

Notați:

- endpointul Azure AI Service
- cheia API Azure AI Service

## Variabile de mediu

Adăugați acreditările în fișierul `.env` sau în secretele CI.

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

Modelul de text poate fi configurat în continuare: Terra este doar un exemplu, nu o cerință impusă în cod. Pentru a utiliza Luna, setați variabilele modelului și ale implementării la implementarea Luna disponibilă. Implementarea selectată trebuie să accepte rezultate de traducere structurate și să păstreze câte un rezultat pentru fiecare linie OCR.

De asemenea, puteți păstra selectat `azure_openai` și configura aceleași acreditări `AZURE_AI_SERVICE_*` ca variantă de rezervă. Dacă Azure OpenAI returnează un răspuns de imagine nevalid sau trunchiat, Co-op Translator reîncearcă doar procesarea imaginii și a limbii respective cu Document Intelligence Read și traduce liniile extrase în loturi mici. Dacă nu există acreditări OCR, este raportată eroarea răspunsului original.

Efectuați mai întâi o traducere de probă doar cu imagini:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Imaginile procesate cu eșec sunt raportate ca eșecuri, iar codul de ieșire CLI indică eșec parțial printr-o valoare diferită de zero. Acestea nu sunt înlocuite cu copii ale originalului care par reușite și vor fi reîncercate la următoarea rulare. Imaginile procesate cu succes, dar fără text recunoscut, pot păstra originalul. Metadatele imaginilor create înainte de înregistrarea explicită a stării de succes sunt reprocesate o dată, deoarece metadatele mai vechi pot descrie o revenire nereușită la imaginea originală.

Co-op Translator acceptă și seturi opționale de acreditări de rezervă. Duplicați un set complet de acreditări pentru furnizor, folosind sufixe precum `_1` sau `_2`; toate variabilele dintr-un set de rezervă trebuie să aibă același sufix.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Pașii următori

- Reveniți la [Configurare](configuration.md) pentru a configura variabilele de mediu locale sau CI.
- Consultați [Referința CLI](cli.md) pentru comenzile de traducere.
- Utilizați [GitHub Actions](github-actions.md) pentru a automatiza solicitările de extragere pentru traduceri.