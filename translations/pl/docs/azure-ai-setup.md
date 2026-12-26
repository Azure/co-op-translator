# Konfiguracja Azure AI

Skorzystaj z tego przewodnika, aby skonfigurować Azure OpenAI do tłumaczenia tekstu i obrazów lub dodać osobną usługę OCR.

## Migracja z Azure Vision Image Analysis

!!! warning "Usługa Azure Vision Image Analysis 4.0 zostanie wycofana 25 września 2028 r."
    Firma Microsoft [wycofała Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Po wycofaniu żądania będą kończyć się niepowodzeniem. Aby tymczasowo nadal korzystać z tego dostawcy, jawnie ustaw `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` i zachowaj dane logowania do Azure AI Service.

Od wersji 0.25.0 nieustawiony lub pusty dostawca wybiera **GPT-6.1 Terra w Azure OpenAI**. Powoduje to wysłanie całego obrazu do skonfigurowanego zasobu Azure OpenAI, nawet jeśli podano osobne klucze OCR. Przed aktualizacją sprawdź wymagania dotyczące obsługi danych i konfigurację wdrożenia. Dotyczy to `translate -img`, uruchomień bez flag określających typ zawartości oraz przepływów pracy API, które tłumaczą obrazy. Uruchomienia dotyczące wyłącznie tekstu nie są objęte tą zmianą.

Wybierz jedną z tych opcji w pliku `.env` projektu lub w kroku tłumaczenia `env` w GitHub Actions.

| Dostawca | Ustaw `CO_OP_TRANSLATOR_VISION_PROVIDER` na | Co sprawdzić |
| --- | --- | --- |
| [GPT-6.1 Terra w Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (domyślnie) | Skonfiguruj wdrożenie Terra. Nie jest potrzebny osobny klucz OCR ani punkt końcowy. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Zachowaj swój model tekstowy. Sprawdź, czy zasób używany przez `AZURE_AI_SERVICE_ENDPOINT` obsługuje Read i czy klucz należy do tego zasobu. |


Przewodnik migracji OCR firmy Microsoft — [przewodnik migracji OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) — wymienia Document Intelligence jako alternatywę. Przed przełączeniem całego przepływu pracy przetestuj nowego dostawcę na świeżym obrazie. Istniejące tłumaczenia można ponownie wykorzystać z pamięci podręcznej.

## Wymagania wstępne

- Subskrypcja Azure.
- Uprawnienia do tworzenia zasobów Azure AI i wdrożeń modeli lub korzystania z nich.
- Dostęp do zasobów Azure wymaganych przez wybranego dostawcę.

## Utwórz projekt Azure AI

1. Otwórz [Azure AI Foundry](https://ai.azure.com).
2. Utwórz projekt lub wybierz istniejący.
3. Utwórz centrum AI dla projektu lub wybierz istniejące.
4. Po utworzeniu otwórz przegląd projektu.

## Wdróż model Azure OpenAI

1. W projekcie otwórz **Modele i punkty końcowe**.
2. Wybierz **Wdróż model**.
3. Wybierz `gpt-6.1-terra` dla domyślnego przepływu pracy obsługującego obrazy albo preferowany model do tekstu.
4. Wdróż model.
5. Zapisz punkt końcowy, nazwę wdrożenia, nazwę modelu, klucz API i wersję API.

!!! note
    Wersja API Azure OpenAI jest niezależna od wersji modelu wyświetlanej w Azure AI Foundry. Wybierz wersję API obsługiwaną przez wdrożenie.

## Tłumaczenie obrazów za pomocą Azure OpenAI

Gdy `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`obrazy korzystają z wdrożenia czatu. W przypadku innego modelu tekstowego obrazy domyślnie korzystają z wdrożenia o nazwie `gpt-6.1-terra` w tym samym zasobie Azure. Ustaw `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` aby zastąpić jedną lub obie nazwy. W przypadku ponumerowanych zestawów danych logowania użyj odpowiedniego sufiksu, na przykład `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. To ustawienie nigdy nie zmienia tłumaczenia tekstu. Co-op Translator nie tworzy wdrożeń ani nie przełącza automatycznie dostawców.

Użyj wdrożenia obsługującego dane wejściowe w postaci obrazów, odpowiedzi w formacie obiektu JSON i niskiego poziomu wnioskowania w punkcie końcowym Azure OpenAI v1 Chat Completions. Poniższy przykład używa GPT-6.1 Terra. Zastąp nazwę wdrożenia wybraną nazwą z Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Uruchom `translate -l ko -img --root-dir ./sample-images --concurrency 1` na niewielkim folderze zawierającym nowe obrazy. Istniejące tłumaczenia są buforowane na podstawie źródła, więc samo przełączenie dostawcy ich nie odświeży.

- Ten tryb wysyła pierwszą klatkę w całości do skonfigurowanego wdrożenia Azure OpenAI. Możesz pominąć oddzielną konfigurację OCR i nie podawać `AZURE_AI_SERVICE_*`. Zachowaj wersję API dla standardowej konfiguracji i kontroli stanu Azure OpenAI.
- Po kontrolach podczas uruchamiania, w tym krótkiej próbie na obrazie, jedno żądanie na obraz i język docelowy zwraca tekst źródłowy, tłumaczenie i prostokąty. Awaryjne przejście na ponumerowany zestaw danych logowania może dodać kolejne żądania. Każde wdrożenie musi obsługiwać te same funkcje.
- Renderer pozostawia niezmieniony tekst na miejscu. Brakujące, nieprawidłowe lub scalone prostokąty oraz niekompletne odpowiedzi powodują odrzucenie obrazu przed zapisaniem. Jawnie podana pusta lista zachowuje oryginał.
- Sprawdź wyniki przed publikacją. Małe etykiety, obrócony tekst, zawijane zdania i pobliskie ikony mogą zostać nieprawidłowo umieszczone, nawet jeśli słowa są poprawne.

## Konfiguracja osobnego OCR obrazów

Tłumaczenie obrazu polega na wyodrębnieniu tekstu i wielokątów pikseli, przetłumaczeniu tekstu, a następnie wyrenderowaniu przetłumaczonych wierszy z powrotem na obrazie źródłowym. Nie generuje ponownie całego obrazu.

Jako opcjonalnego, osobnego systemu OCR użyj **Document Intelligence Read** z wersją API `2024-11-30`. Użyj zasobu Document Intelligence lub zasobu/Azure AI Services obsługującego to API. Wybierz go za pomocą `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Dane logowania OCR używają tych samych `AZURE_AI_SERVICE_*` zmiennych poniżej, w tym ponumerowanych zestawów awaryjnych.

Obrazy źródłowe PNG, JPEG i WebP są normalizowane do formatu PNG na potrzeby OCR bez zmiany siatki pikseli renderera. Podobnie jak w istniejącym rendererze, tłumaczona jest tylko pierwsza klatka animowanego obrazu.

Wybranie Document Intelligence powoduje bezpośrednie sprawdzenie łączności z Read.

W projekcie Azure AI znajdź klucz i punkt końcowy Azure AI Services.

![Znajdowanie informacji o usłudze Azure AI](../../../docs/assets/find-azure-ai-info.png)

Zapisz:

- punkt końcowy Azure AI Service
- klucz API Azure AI Service

## Zmienne środowiskowe

Dodaj dane logowania do pliku `.env` lub sekretów CI.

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

Model tekstowy nadal można konfigurować: Terra to przykład, a nie wymóg zakodowany na stałe. Aby użyć Luna, ustaw zmienne modelu i wdrożenia tak, aby wskazywały dostępne wdrożenie Luna. Wybrane wdrożenie musi obsługiwać ustrukturyzowany format tłumaczenia i zachowywać po jednym wyniku dla każdego wiersza OCR.

Możesz też pozostawić wybrane `azure_openai` i skonfigurować te same dane logowania `AZURE_AI_SERVICE_*` jako opcję awaryjną. Jeśli Azure OpenAI zwróci nieprawidłową lub uciętą odpowiedź dotyczącą obrazu, Co-op Translator ponowi próbę tylko dla tego obrazu i języka, korzystając z Document Intelligence Read, a następnie przetłumaczy wyodrębnione wiersze w małych partiach. Jeśli nie podano danych logowania OCR, zostanie zgłoszony pierwotny błąd odpowiedzi.

Najpierw wykonaj tłumaczenie niewielkiej liczby samych obrazów:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Nieudane obrazy są zgłaszane jako błędy, a kod zakończenia CLI sygnalizuje częściowe niepowodzenie wartością różną od zera. Nie są zastępowane kopiami oryginałów, które wyglądają na poprawnie przetworzone, a podczas następnego uruchomienia są ponownie przetwarzane. Udane obrazy, na których nie rozpoznano tekstu, mogą nadal zachować oryginał. Metadane obrazów utworzone przed wprowadzeniem jawnego statusu powodzenia są przetwarzane ponownie jednokrotnie, ponieważ starsze metadane mogą opisywać nieudany powrót do obrazu oryginalnego.

Co-op Translator obsługuje także opcjonalne awaryjne zestawy danych logowania. Powiel kompletny zestaw dostawcy, dodając sufiks, na przykład `_1` lub `_2`; wszystkie zmienne w zestawie awaryjnym muszą mieć ten sam sufiks.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Następne kroki

- Wróć do [konfiguracji](configuration.md) aby ustawić lokalne zmienne środowiskowe lub zmienne dla CI.
- Skorzystaj z [dokumentacji CLI](cli.md) zawierającej polecenia tłumaczenia.
- Użyj [GitHub Actions](github-actions.md) aby zautomatyzować tworzenie pull requestów z tłumaczeniami.