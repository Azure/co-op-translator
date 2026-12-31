# Co-op Translator

Aktualizuj wielojęzyczną dokumentację GitHub wraz ze zmianami w źródle.

Co-op Translator wykrywa zmiany w treści źródłowej, aktualizuje nieaktualne tłumaczenia oraz zachowuje odnośniki i strukturę plików Markdown, notatników Jupyter oraz obrazów.

**Korzystanie z agenta AI?** Zainstaluj [umiejętność Co-op Translator](./docs/agents.md) aby tłumaczyć dokumentację repozytorium, synchronizować zmienione pliki i weryfikować wyniki. Użyj jej, gdy wiele języków, dokumenty połączone odnośnikami lub regularne aktualizacje wymagają powtarzalnego przepływu pracy.

Tłumacz pliki Markdown i notatniki za pomocą **Azure OpenAI, OpenAI lub Anthropic**. Domyślnie do tłumaczenia obrazów używany jest **GPT-6.1 Terra w Azure OpenAI**. Tekst jest odczytywany i tłumaczony w jednym żądaniu, a następnie istniejący moduł renderujący umieszcza go na oryginalnym obrazie. [Skonfiguruj Terra lub wybierz usługę Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Po skonfigurowaniu poświadczeń Document Intelligence nieprawidłowa odpowiedź Azure OpenAI dotycząca obrazu powoduje ponowienie próby dla tego obrazu i języka z osobnym OCR i tłumaczeniem tekstu.

> [!WARNING]
> **Aktualizacja z wersji 0.24.x** — Jeśli nie wybrano dostawcy obrazów, zadania tłumaczenia obrazów wysyłają teraz cały obraz do Azure OpenAI. Przed aktualizacją skonfiguruj wdrożenie Terra lub ustaw `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` aby używać osobnego OCR. Aby tymczasowo zachować poprzedniego dostawcę, ustaw `azure_computer_vision` jawnie. Firma Microsoft [zakończy obsługę Image Analysis 4.0 25 września 2028 r.](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Zadania obejmujące wyłącznie tekst nie ulegają zmianie.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pakiet Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontener: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Licencja: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Liczba pobrań miesięcznie](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Rozpocznij](#get-started)** · **[Zobacz rzeczywiste repozytoria](#see-co-op-translator-in-real-repositories)** · **[Przeczytaj dokumentację](https://azure.github.io/co-op-translator/)**

## Zobacz efekt, a następnie wypróbuj

Zobacz Co-op Translator w użyciu w repozytorium **Agenci AI dla początkujących**: ta sama sekcja pliku README w języku angielskim i koreańskim.

| Angielski | Koreański |
| --- | --- |
| [![Angielski plik README: Pierwsze kroki](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Koreański plik README: Pierwsze kroki](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Źródło w języku angielskim](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Tłumaczenie na koreański](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Wypróbuj prosty przykład tłumaczenia](./docs/first-translation.md)**: wyświetl podgląd dwóch plików Markdown bez poświadczeń, przetłumacz je, edytuj źródło i sprawdź różnice w tłumaczeniu oraz wyniki weryfikacji.

CLI aktualizuje zmienione pliki i pomija niezmienione tłumaczenia.

**Ręczna edycja tłumaczeń?** Gdy źródło ulegnie zmianie, domyślne przepływy pracy CLI i Actions ponownie tłumaczą cały zmieniony plik, co może nadpisać wprowadzone przez Ciebie sformułowania. Przed scaleniem sprawdź każdą aktualizację. Zachowanie zaakceptowanych zmian wprowadzonych przez człowieka na poziomie bloków Markdown wymaga opcjonalnego [dostawcy stanu tłumaczenia API Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integracje Python mogą wybrać osobne [wdrożenie Azure do odtwarzania plików Markdown](./docs/api.md#configure-markdown-recovery-models).

## Dlaczego Co-op Translator?

Tłumaczenie nie jest gotowe, gdy model zwróci tekst. Dokumentacja na poziomie repozytorium musi pozostać kompletna, łatwa w nawigacji i zsynchronizowana po każdej zmianie źródła.

| Problem | Jak pomaga Co-op Translator |
| --- | --- |
| Treść źródłowa wciąż się zmienia | Skróty źródłowe i metadane dotyczące języków pozwalają identyfikować nieaktualne pliki i pomijać niezmienione tłumaczenia. |
| Długie dokumenty nie mieszczą się w jednej wiarygodnej odpowiedzi modelu | Pliki Markdown są dzielone na łatwe do przetworzenia fragmenty, a nieudane sekcje są ponawiane i dzielone ponownie. |
| Modele mogą zmieniać strukturę Markdown lub miejsca docelowe odnośników | Kontrole struktury i ochrona oparta na parserze zachowują adresy URL, kod i strukturę Markdown. |
| Odnośniki muszą prowadzić do elementów w przetłumaczonym drzewie repozytorium | Odnośniki względne do plików Markdown, notatników, obrazów i plików README są przepisywane zgodnie z `translations/<lang>/...`. |
| Repozytorium zawiera więcej niż sam tekst | Jeden przepływ pracy obsługuje pliki Markdown, notatniki Jupyter, tekst na obrazach i weryfikację na poziomie repozytorium. |

## Zobacz Co-op Translator w rzeczywistych repozytoriach

Co-op Translator był używany w repozytoriach edukacyjnych Microsoft Open Source, które łączą lekcje, przykłady kodu, odnośniki, notatniki i zasoby pomocnicze.

| Repozytorium | Tłumaczenia |
| --- | --- |
| [Agenci AI dla początkujących](https://github.com/microsoft/ai-agents-for-beginners) | [Przeglądaj tłumaczenia](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generatywna AI dla początkujących](https://github.com/microsoft/generative-ai-for-beginners) | [Przeglądaj tłumaczenia](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP dla początkujących](https://github.com/microsoft/mcp-for-beginners) | [Przeglądaj tłumaczenia](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Poznaj inne wielojęzyczne repozytoria edukacyjne Microsoft</summary>

- [LangChain4j dla początkujących](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD dla początkujących](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI dla początkujących](https://github.com/microsoft/edgeai-for-beginners)
- [Tworzenie agentów AI od podstaw po wdrożenie produkcyjne](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [Przykład serwera MCP i PostgreSQL — analiza sprzedaży detalicznej](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generatywna AI dla początkujących z użyciem .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generatywna AI dla początkujących z użyciem Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [Uczenie maszynowe dla początkujących](https://aka.ms/ml-beginners)
- [Nauka o danych dla początkujących](https://aka.ms/datascience-beginners)
- [AI dla początkujących](https://aka.ms/ai-beginners)
- [Cyberbezpieczeństwo dla początkujących](https://github.com/microsoft/Security-101)
- [Tworzenie stron internetowych dla początkujących](https://aka.ms/webdev-beginners)
- [IoT dla początkujących](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Rozpocznij

Zainstaluj Co-op Translator i wyświetl podgląd pracy bez konfigurowania poświadczeń dostawcy:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Skonfiguruj [poświadczenia Azure OpenAI, OpenAI lub Anthropic](./docs/configuration.md), a następnie uruchom tłumaczenie i deterministyczną weryfikację:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Przy pierwszym uruchomieniu zacznij od [Wybierz przepływ pracy](./docs/workflows.md). Porównuje on tłumaczenie lokalne, automatyzację Python, GitHub Actions, kontenery oraz integrację z agentem lub edytorem.

W przypadku witryn z dokumentacją i niestandardowym folderem tłumaczeń użyj
`translate -r docs --translations-dir i18n -l "ko" -md` aby zapisywać w
`docs/i18n/ko/`. Zobacz [dokumentację CLI](./docs/cli.md#common-examples) z opisem reguł ścieżek.

W przypadku większych partii tekstu użyj `translate -l "ko ja" -md --concurrency 4` aby przetwarzać jednocześnie tłumaczenia maksymalnie czterech plików i/języków. Wartość domyślna to jeden. Zobacz [współbieżność tłumaczeń tekstu](./docs/cli.md#text-concurrency) aby poznać zakres i sposób użycia.

Najpierw chcesz utworzyć żądanie ściągnięcia z tłumaczeniem? Skorzystaj z instrukcji [Pierwsze żądanie ściągnięcia z tłumaczeniem pliku README](./docs/github-actions.md#your-first-readme-translation-pr): wybierz jeden język, wyświetl podgląd pracy, a następnie wygeneruj i sprawdź tłumaczenie pliku README przed scaleniem. Konfiguracja usługi obrazów nie jest potrzebna.

## Jak to działa

1. **Zaplanuj:** skanowanie repozytorium, normalizację kodów języków i identyfikację nowej lub nieaktualnej treści źródłowej.
2. **Przetłumacz:** pliki Markdown, komórki notatników i tekst na obrazach za pomocą skonfigurowanych dostawców. Agenci hostowani przez MCP mogą tłumaczyć fragmenty plików Markdown i notatników.
3. **Zachowaj strukturę:** chroń kod i docelowe adresy URL, a następnie przepisz ścieżki względne dla przetłumaczonego drzewa repozytorium.
4. **Śledź i weryfikuj:** zapisuj metadane dotyczące języków, aby kolejne uruchomienia pomijały niezmienione pliki i zgłaszały brakujące, nieaktualne lub niekompletne pod względem struktury tłumaczenia.

Przetłumaczona treść pozostaje w repozytorium, gdzie można ją sprawdzać, wersjonować i aktualizować wraz ze źródłem.

Pliki źródłowe i komórki notatników używają teraz SHA-256. Po aktualizacji starsze metadane MD5 jednorazowo oznaczają tłumaczenia jako nieaktualne. Przed uruchomieniem płatnej partii tłumaczeń wyświetl podgląd plików, których to dotyczy, za pomocą `translate -l "ko" -md --dry-run` przed uruchomieniem płatnej partii tłumaczeń.

Metadane dotyczące języków śledzą aktualność tłumaczeń; więcej informacji znajdziesz na temat [zarządzania tłumaczeniami jako wersjonowanymi artefaktami oprogramowania](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Wybierz interfejs

| Interfejs | Najlepsze zastosowanie | Przewodnik |
| --- | --- | --- |
| CLI | Praca z lokalnym repozytorium i skryptami | [Dokumentacja CLI](./docs/cli.md) |
| API Python | Aplikacje i niestandardowa automatyzacja | [API Python](./docs/api.md) |
| Serwer MCP | Przepływy pracy agentów i edytorów, w tym tłumaczenie fragmentów plików Markdown i notatników przez agenta hosta | [Serwer MCP](./docs/mcp.md) |
| GitHub Actions | Tłumaczenie repozytorium w CI | [GitHub Actions](./docs/github-actions.md) |
| Kontener | Izolowane lub powtarzalne uruchomienia CLI | [Szybkie uruchomienie](#container) |

### Kontener

Szybkie uruchomienie kontenera w Bash lub Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Szybkie uruchomienie kontenera w PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Wyróżnione przez Microsoft

- **Seria Microsoft „Przyszłość AI”:** [Otwórz globalną współpracę z Co-op Translator: automatyzuj tłumaczenia plików Markdown i obrazów za pomocą Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Otwórz w witrynie Microsoft:** [Wielojęzyczna dostępność z Co-op Translator: studium przypadku Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Mistrzowskie tłumaczenia wielojęzyczne: poznaj Co-op Translator z Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Otwórz w witrynie Microsoft: Co-op Translator i Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Studia przypadków i szczegółowe omówienia inżynieryjne

### Studia przypadków

- [Automatyzacja tłumaczeń plików Markdown i obrazów za pomocą Co-op Translator: studium przypadku Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Tłumaczenie programów nauczania AI i uczenia maszynowego dla początkujących w mniej niż jeden dzień](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Szczegółowe omówienia inżynieryjne

- [Nowe podejście do tłumaczenia dokumentacji: traktowanie tłumaczeń jako wersjonowanych zasobów oprogramowania](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Naprawianie uszkodzonego Markdown w tłumaczeniach AI: wzmacnianie potoku produkcyjnego](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentacja

- [Witryna z dokumentacją](https://azure.github.io/co-op-translator/)
- [Wybierz przepływ pracy](./docs/workflows.md)
- [Konfiguracja](./docs/configuration.md)
- [Konfiguracja Azure AI](./docs/azure-ai-setup.md)
- [Dokumentacja CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Serwer MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Szablon języków pliku README](./docs/readme-languages-template.md)
- [Obsługiwane języki](./docs/supported-languages.md)
- [Rozwiązywanie problemów](./docs/troubleshooting.md)

### Przewodnik dotyczący produktów Microsoft

> [!NOTE]
> Tylko dla opiekunów repozytoriów Microsoft „For Beginners”.

- [Aktualizowanie listy „innych kursów”](./docs/microsoft-beginners.md)

## Obsługiwane języki i klonowanie

Co-op Translator obsługuje ponad 50 kodów języków i ustawień regionalnych. Rozwiń tę sekcję, aby przeglądać przetłumaczone pliki README i dowiedzieć się, jak sklonować repozytorium bez zasobów tłumaczeniowych.

<details>
<summary>Wyświetl obsługiwane języki i instrukcje sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bułgarski](../bg/README.md) | [Birmański (Mjanma)](../my/README.md) | [Chiński (uproszczony)](../zh-CN/README.md) | [Chiński (tradycyjny, Hongkong)](../zh-HK/README.md) | [Chiński (tradycyjny, Makau)](../zh-MO/README.md) | [Chiński (tradycyjny, Tajwan)](../zh-TW/README.md) | [Chorwacki](../hr/README.md) | [Czeski](../cs/README.md) | [Duński](../da/README.md) | [Niderlandzki](../nl/README.md) | [Estoński](../et/README.md) | [Fiński](../fi/README.md) | [Francuski](../fr/README.md) | [Niemiecki](../de/README.md) | [Grecki](../el/README.md) | [Hebrajski](../he/README.md) | [Hindi](../hi/README.md) | [Węgierski](../hu/README.md) | [Indonezyjski](../id/README.md) | [Włoski](../it/README.md) | [Japoński](../ja/README.md) | [Kannada](../kn/README.md) | [Khmerski](../km/README.md) | [Koreański](../ko/README.md) | [Litewski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigeryjski pidżyn](../pcm/README.md) | [Norweski](../no/README.md) | [Perski (Farsi)](../fa/README.md) | [Polski](./README.md) | [Portugalski (Brazylia)](../pt-BR/README.md) | [Portugalski (Portugalia)](../pt-PT/README.md) | [Pendżabski (Gurmukhi)](../pa/README.md) | [Rumuński](../ro/README.md) | [Rosyjski](../ru/README.md) | [Serbski (cyrylica)](../sr/README.md) | [Słowacki](../sk/README.md) | [Słoweński](../sl/README.md) | [Hiszpański](../es/README.md) | [Suahili](../sw/README.md) | [Szwedzki](../sv/README.md) | [Tagalski (Filipiński)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajski](../th/README.md) | [Turecki](../tr/README.md) | [Ukraiński](../uk/README.md) | [Urdu](../ur/README.md) | [Wietnamski](../vi/README.md)

> **Wolisz sklonować repozytorium lokalnie??**
>
> To repozytorium zawiera tłumaczenia na ponad 50 języków, co znacznie zwiększa rozmiar pobieranych danych. Aby sklonować repozytorium bez tłumaczeń, użyj częściowego pobierania:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dzięki temu pobierzesz wszystko, czego potrzebujesz, aby ukończyć kurs, a pobieranie będzie znacznie szybsze.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Współtworzenie

Znasz jakiś język i zauważyłeś problem z tłumaczeniem? [Wnieś swój pierwszy wkład bez programowania](./CONTRIBUTING.md#your-first-contribution-no-coding-required) — udostępnij przykład lub sprawdź sugerowaną poprawkę.

Zapoznaj się z plikiem [CONTRIBUTING.md](./CONTRIBUTING.md) aby dowiedzieć się o konfiguracji środowiska programistycznego, konwencjach kodowania i zasadach tworzenia pull requestów.

[![współtwórcy co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kodeks postępowania

W tym projekcie przyjęto [Kodeks postępowania Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Więcej informacji znajdziesz w [FAQ dotyczących kodeksu postępowania](https://opensource.microsoft.com/codeofconduct/faq/) lub skontaktuj się z [opencode@microsoft.com](mailto:opencode@microsoft.com) jeśli masz dodatkowe pytania lub uwagi.

## Odpowiedzialna sztuczna inteligencja

Firma Microsoft angażuje się w pomaganie klientom w odpowiedzialnym korzystaniu z naszych produktów AI, dzieleniu się zdobytymi doświadczeniami i budowaniu opartych na zaufaniu partnerstw za pomocą narzędzi takich jak noty dotyczące przejrzystości i oceny wpływu. Wiele z tych zasobów można znaleźć w [https://aka.ms/RAI](https://aka.ms/RAI).
Podejście firmy Microsoft do odpowiedzialnej sztucznej inteligencji opiera się na naszych zasadach dotyczących AI: sprawiedliwości, niezawodności i bezpieczeństwie, prywatności i ochronie, inkluzywności, przejrzystości oraz odpowiedzialności.

Modele językowe, obrazowe i mowy na dużą skalę — takie jak te używane w tym przykładzie — mogą potencjalnie działać w sposób niesprawiedliwy, zawodny lub obraźliwy, powodując tym samym szkody. Zapoznaj się z [notą dotyczącą przejrzystości usługi Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) aby poznać zagrożenia i ograniczenia.

Zalecanym sposobem ograniczania tych zagrożeń jest uwzględnienie w architekturze systemu bezpieczeństwa, który może wykrywać szkodliwe zachowania i im zapobiegać. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) zapewnia niezależną warstwę ochrony, która może wykrywać szkodliwe treści tworzone przez użytkowników i generowane przez AI w aplikacjach i usługach. Azure AI Content Safety obejmuje interfejsy API do analizy tekstu i obrazów, które umożliwiają wykrywanie szkodliwych materiałów. Dostępne jest również interaktywne środowisko Content Safety Studio, które pozwala przeglądać i eksplorować przykładowy kod oraz wypróbowywać go w celu wykrywania szkodliwych treści w różnych typach danych. Poniższa dokumentacja [szybkiego startu](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) pokazuje, jak wysyłać żądania do usługi.

Kolejnym aspektem, który należy wziąć pod uwagę, jest ogólna wydajność aplikacji. W przypadku aplikacji multimodalnych i wielomodelowych wydajność oznacza, że system działa zgodnie z oczekiwaniami Twoimi i użytkowników, między innymi nie generując szkodliwych treści. Ważne jest, aby ocenić wydajność całej aplikacji za pomocą [metryk jakości generowania oraz ryzyka i bezpieczeństwa](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Aplikację AI można ocenić w środowisku programistycznym za pomocą [zestawu SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Jeśli masz zestaw danych testowych lub określony cel, możesz ilościowo zmierzyć wyniki generowania aplikacji generatywnej AI za pomocą wbudowanych ewaluatorów lub własnych ewaluatorów. Aby rozpocząć ocenę systemu za pomocą zestawu SDK prompt flow, skorzystaj z [przewodnika szybkiego startu](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Po przeprowadzeniu ewaluacji możesz [zwizualizować wyniki w Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Znaki towarowe

Ten projekt może zawierać znaki towarowe lub logotypy dotyczące projektów, produktów lub usług. Autoryzowane użycie znaków towarowych lub logotypów firmy Microsoft
podlega zasadom określonym w
[wytycznych firmy Microsoft dotyczących znaków towarowych i marki](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Użycie znaków towarowych lub logotypów firmy Microsoft w zmodyfikowanych wersjach tego projektu nie może wprowadzać w błąd ani sugerować, że firma Microsoft udziela temu projektowi wsparcia.
Wszelkie użycie znaków towarowych lub logotypów należących do stron trzecich podlega zasadom tych stron.

## Uzyskiwanie pomocy

Jeśli wystąpi problem z projektem, otwórz [zgłoszenie w serwisie GitHub](https://github.com/Azure/co-op-translator/issues). W przypadku pytań dotyczących tworzenia aplikacji AI skorzystaj z kanałów społeczności Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum deweloperów Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)