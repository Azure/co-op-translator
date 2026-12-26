# Yapılandırma

Co-op Translator için bir dil modeli sağlayıcısı gerekir. Görsel çevirisi ayrıca bir [görsel sağlayıcısı](#azure-ai-vision).

Yapılandırma ortam değişkenlerinden okunur. Yerel projeler için bunları proje kökündeki bir `.env` dosyaya yerleştirin.

Azure kaynağı kurulumu için bkz. [Azure AI Kurulumu](azure-ai-setup.md).

## Yerel çalışma zamanı kurulumu

CLI'yi yerel olarak çalıştırmadan önce bir sanal ortam kullanın. Co-op Translator, Python 3.11 ile 3.14 arasındaki sürümleri destekler.

CLI'yi normal şekilde kullanmak için yayımlanmış paketi bir sanal ortama yükleyin:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Depo geliştirme

Depoda geliştirme yapmak için bunun yerine bağımlılıkları proje kökünden yükleyin:

```bash
poetry install
poetry run translate --help
```

CLI kullanılabilir olduktan sonra bir dil modeli sağlayıcısını şu bölümde yapılandırın: `.env`.

## Sağlayıcı seçimi

Araç, sağlayıcıları şu sırayla otomatik olarak algılar:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Önizlemeler dışında çeviri için sağlayıcı kimlik bilgileri gerekir; örneğin `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, ayrıca `run_review` deterministik bakım işlemleridir ve sağlayıcı kimlik bilgileri gerektirmez.

## Model istemcisi arka ucu

Co-op Translator 0.22.0 sürümünden itibaren Azure OpenAI, OpenAI ve Anthropic varsayılan olarak Microsoft Agent Framework'ü kullanır. Normal kullanım için arka uç ayarı gerekmez.

Semantic Kernel, uyumluluk amacıyla geçici olarak kullanılabilir. Açıkça seçmek için şunu ayarlayın:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Semantic Kernel kullanımı, kullanımdan kaldırma uyarısı verir. Uyumluluk sonuçlarına ve kullanıcı geri bildirimlerine bağlı olarak Semantic Kernel'in 0.23.0 sürümünde isteğe bağlı bağımlılığa dönüştürülmesi ve tümleştirmenin 0.24.0 sürümünde kaldırılması planlanmaktadır. Anthropic için `agent-framework`gerekir; açıkça `semantic-kernel` seçilirse Anthropic ile yapılandırma hatası oluşur. Geçersiz değerler, sessizce varsayılan ayara dönmek yerine sağlayıcı kullanan çevirmen başlatılırken hata verir. Gelişmeleri takip edin ve engelleri şu adreste bildirin: [GitHub sorunu #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Modeliniz Azure AI Foundry veya Azure OpenAI Service üzerinde dağıtılmışsa Azure OpenAI kullanın.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Bağlantı denetimi, çeviri başlamadan önce uç noktayı, API anahtarını, API sürümünü ve dağıtım adını kullanır.

## OpenAI

OpenAI API'sini doğrudan çağırırken OpenAI kullanın.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` gereklidir; çünkü çevirmenin API çağrıları için açıkça belirtilmiş bir sohbet modeline ihtiyacı vardır.

Varsayılan kurulum için `OPENAI_ORG_ID` ve `OPENAI_BASE_URL` ayarlarını yapmayın. Kuruluş kimliğini yalnızca hesabınız gerektiriyorsa, temel URL'yi ise yalnızca özel bir uç nokta kullanırken ekleyin. İsteğe bağlı ayarlar için yer tutucu değerleri kopyalamayın.

## Anthropic Claude

Claude API'sini doğrudan çağırırken Anthropic kullanın. Bir [Anthropic API anahtarı](https://platform.claude.com/docs/en/get-started) oluşturun ve desteklenen bir [Claude model kimliği](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` ve `ANTHROPIC_MODEL` gereklidir. Şunu ayarlamanız gerekmez: `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework varsayılan arka uçtur.

Anthropic API'si için `ANTHROPIC_BASE_URL` ayarını yapmayın. Yalnızca özel bir uç nokta kullanırken ayarlayın.

`ANTHROPIC_MAX_TOKENS` varsayılan olarak `8192`değerini alır; böylece Meitei Mayek gibi simge yoğun betikler için yer kalır. Modeliniz veya Anthropic uyumlu uç noktanız daha düşük bir çıktı sınırı koyuyorsa bu değeri düşürün.

## Azure AI Vision

Görsel çevirisi varsayılan olarak [Azure OpenAI üzerinde GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)kullanır. Terra sohbet dağıtımını veya farklı bir metin modeli için şu adlı dağıtımı kullanır: `gpt-6.1-terra`Özel bir dağıtım için `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` ayarını yapın. Ayrı OCR anahtarları varsayılanı değiştirmez.

Ayrı OCR kullanmak için, mevcut metin sağlayıcınızın yanı sıra Document Intelligence Read'i yapılandırın (Azure OpenAI, OpenAI veya Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Eski sağlayıcı için `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`gerekir. Microsoft, Image Analysis 4.0'ı şu tarihte kullanımdan kaldıracaktır: **25 Eylül 2028**. [Geçiş adımlarını inceleyin](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Görsel çevirisi şu seçenekle seçilirse `-img`, `images=True`veya içerik türü filtresi olmadan çalıştırılırsa araç, çeviri başlamadan önce Vision yapılandırmasını doğrular.

## Birden çok kimlik bilgisi kümesi

Yapılandırma katmanı, değişkenlere aynı dizin numarasını sonek olarak ekleyerek birden çok kimlik bilgisi kümesini destekler:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Her küme eksiksiz olmalıdır. Çeviri devam etmeden önce sağlık denetimi çalışan bir küme seçer.

OpenAI ve Anthropic de aynı sonek kuralını destekler. İsteğe bağlı değerler de dahil olmak üzere bir kimlik bilgisi kümesindeki tüm değişkenlerde aynı soneki kullanın; örneğin `OPENAI_BASE_URL_1` veya `ANTHROPIC_BASE_URL_1`.

## Komut gereksinimleri

| Komut veya API | LLM gerekli | Vision gerekli | Notlar |
| --- | --- | --- | --- |
| `translate -md` | Evet | Hayır | Yalnızca Markdown'ı çevirir. |
| `translate -nb` | Evet | Hayır | Yalnızca not defterlerini çevirir. |
| `translate -img` | Evet | Evet | Yalnızca görselleri çevirir. |
| `translate` tür işareti olmadan | Evet | Evet | Varsayılan mod Markdown'ı, not defterlerini ve görselleri içerir. |
| `evaluate` | Evet | Hayır | Şu seçenek `--fast` seçilmediği sürece LLM değerlendirmesi kullanır. |
| `migrate-links` | Hayır | Hayır | Sağlayıcı çağrısı yapmadan yerel bağlantı geçişi gerçekleştirir. |
| `co-op-review` | Hayır | Hayır | Deterministik çeviri yapısını, güncelliği, Markdown'ı, not defterlerini ve yerel bağlantıları denetler. |
| `run_translation(markdown=True)` | Evet | Hayır | Programatik Markdown çevirisi. |
| `run_translation(images=True)` | Evet | Evet | Programatik görsel çevirisi. |
| `run_review(...)` | Hayır | Hayır | Programatik deterministik inceleme. |

## Çıktı dizinleri

Varsayılan metin çevirisi çıktısı:

```text
translations/<language-code>/<source-relative-path>
```

Varsayılan çevrilmiş görsel çıktısı:

```text
translated_images/<language-code>/<source-relative-path>
```

Python API'si bu dizinleri şu seçeneklerle geçersiz kılabilir: `translations_dir` ve `image_dir`.