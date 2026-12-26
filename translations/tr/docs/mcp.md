# MCP Sunucusu

Co-op Translator, aracılar, düzenleyiciler ve MCP uyumlu istemciler için bir Model Context Protocol sunucusu içerir.

Varsayılan yerel kurulumda kullanıcıların ayrı bir sunucuyu elle çalışır durumda tutması gerekmez. MCP istemcilerini yapılandırırlar ve istemci, ihtiyaç duyduğunda Co-op Translator araçlarını kullanmak için `co-op-translator-mcp` üzerinden otomatik olarak `stdio` başlatır.

CLI, Python API ve MCP arasında karar veriyorsanız, şuradan başlayın: [İş Akışınızı Seçin](workflows.md).

Bir aracının veya düzenleyicinin Co-op Translator'ı doğrudan çağırmasını istiyorsanız MCP'yi kullanın:

| Kullanıcı hedefi | MCP araçları |
| --- | --- |
| Bir Markdown belgesini, not defterini veya görseli çevirme | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Markdown veya not defteri içeriğini ana makinenin aracı modeliyle çevirme | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Çıktı yolunu seçtikten sonra çevrilmiş Markdown veya not defteri bağlantılarını yeniden yazma | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| CLI'daki gibi tüm bir depoyu çevirme | `run_translation`, `translate_project` |
| LLM kimlik bilgileri olmadan çevrilmiş çıktıyı inceleme | `run_review` |
| Özellikleri ve ortam durumunu denetleme | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

MCP sunucusu, şu belgede açıklanan genel Python API'sini kullanır: [Python API](api.md). Sağlayıcı destekli araçlar, CLI ve Python API ile aynı yapılandırılmış sağlayıcıları kullanır. Aracı destekli araçlar, parçaları çevirmesi için MCP ana makine aracısına hazırlar ve ardından son Markdown'ı veya not defterini yeniden oluşturmak için Co-op Translator'ı kullanır.

## 1. Adım: Co-op Translator'ı Yükleyip Yapılandırın

Co-op Translator'ı, MCP istemcinizin kullanacağı Python ortamına yükleyin:

```bash
pip install co-op-translator
```

Bu depoda yerel geliştirme yapıyorsanız paketi düzenlenebilir modda yükleyin:

```bash
pip install -e .
```

MCP istemcinizin kullanacağı çeviri modunu seçin:

| Mod | Şunun için kullanın | Kimlik bilgileri |
| --- | --- | --- |
| Sağlayıcı destekli | Co-op Translator çağrıları `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`veya `run_translation`. | Çeviri için Azure OpenAI, OpenAI veya Anthropic gerekir. Görsel çevirisi için ayrıca bir görsel sağlayıcısı gerekir. |
| Aracı destekli | MCP ana makine aracısı, şu araçtan döndürülen parçaları çevirir: `start_markdown_agent_translation` veya `start_notebook_agent_translation`. | Markdown veya not defteri parçaları için Co-op Translator LLM sağlayıcısı kimlik bilgileri gerekmez. Görsel çevirisi henüz aracı destekli moda dahil değildir. |

Codex veya Claude Code gibi bir aracı içinde Markdown ya da not defteri çevirisine başlıyorsanız, aracı destekli modla başlayın. Co-op Translator'ın yapılandırılmış sağlayıcılarınızı çağırmasını istediğinizde, görselleri çevirirken veya CLI'daki gibi depo düzeyinde çeviri yaparken sağlayıcı destekli modu kullanın.

Sağlayıcı destekli iş akışları için bir sağlayıcı yapılandırın:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Görsellerde varsayılan olarak [Azure OpenAI üzerinde GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)kullanılır. Bunun yerine ayrı bir OCR kullanmak için Document Intelligence Read'i aşağıdaki gibi yapılandırın.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! not
    Aracı destekli mod şu anda Markdown'ı ve not defterlerindeki Markdown hücrelerini kapsar. Görsel çevirisi hâlâ seçilen görsel sağlayıcısını kullanan sağlayıcı destekli görsel işleme hattını kullanır.

## 2. Adım: MCP İstemcinizi Yapılandırın

Normal yerel `stdio` kurulum için Co-op Translator'ı MCP istemci yapılandırmanıza ekleyin. İstemci işlemi otomatik olarak başlatıp durdurur.

Yüklü paket yapılandırması:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Windows'ta kaynak kod deposu yapılandırması:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

macOS veya Linux'ta kaynak kod deposu yapılandırması:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

MCP istemci yapılandırmasını değiştirdikten sonra yeni sunucuyu bulabilmesi için istemciyi yeniden başlatın veya yeniden yükleyin.

## 3. Adım: İstemcide Sunucuyu Doğrulayın

MCP istemcisinden kullanılabilir araçları listelemesini isteyin veya önce salt okunur yardımcı araçlardan birini çağırın:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Başlangıçta yararlı denetimler:

| Araç | Denetlenecekler |
| --- | --- |
| `get_api_overview` | Sunucuya erişilebildiğini doğrular ve kullanılabilir iş akışlarını gösterir. |
| `list_supported_languages` | Paketlenmiş dil verilerinin yüklenebildiğini doğrular. |
| `get_configuration_status` | Gizli değerleri açığa çıkarmadan LLM ve Vision sağlayıcılarının kullanılabilirliğini doğrular. |

## 4. Adım: İş Akışı Seçin

### Tekil Dosyaları veya Belgeleri Çevirin

MCP istemcisinde zaten belge içeriği veya bir görsel yolu varsa ve Co-op Translator'ın yapılandırılmış çeviri sağlayıcılarını çağırmasını istiyorsanız, sağlayıcı destekli içerik araçlarını kullanın.

Markdown için:

1. Çağırın `translate_markdown_content` şununla birlikte `document`, `language_code`ve isteğe bağlı olarak `source_path`.
2. Çevrilmiş sonuç bir Co-op Translator çıktı düzenine yazılacaksa, şunu çağırın: `rewrite_markdown_paths`.
3. Son `content`.

İstemcinin yazmasını veya döndürmesini sağlayın

1. Not defterleri için: `translate_notebook_content` Not defteri JSON'ıyla ve `language_code`.
2. Çağırın `rewrite_notebook_paths` çevrilmiş not defteri bağlantılarının hedef yola göre ayarlanması gerekiyorsa.
3. Son not defteri JSON'ını yazın veya döndürün.

Görseller için:

1. Çağırın `translate_image_content` şununla birlikte `image_path`, `language_code`ve isteğe bağlı olarak `root_dir` veya `fast_mode`.
2. Döndürülen `data_base64` öğesini okuyun ve `mime_type`.
3. Eğer `output_path` sağlanmışsa çevrilmiş görsel de bu yola kaydedilir.

İçerik araçları proje keşfi, meta veri güncellemeleri, sorumluluk reddi bildirimleri veya otomatik yol yeniden yazma işlemlerini gerçekleştirmez. Ana makine aracısının Markdown veya not defteri parçalarını Co-op Translator LLM sağlayıcısı kimlik bilgileri olmadan çevirmesini istiyorsanız aşağıdaki aracı destekli iş akışını kullanın.

### Ana Makine Aracı Modeliyle Çevirin

Co-op Translator için bir LLM sağlayıcısı yapılandırmak yerine MCP ana makine aracısının (ör. bir kodlama asistanının) çevrilmiş metni üretmesini istiyorsanız aracı destekli araçları kullanın.

Sohbet tabanlı bir MCP istemcisinde genellikle araç JSON'ını kendiniz yazmanız gerekmez. Aracıdan aracı destekli iş akışını kullanmasını isteyin:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Not defterleri için de aynı düzeni kullanın:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

MCP istemciniz sunucu istemlerini destekliyorsa, istemcinin aynı iş akışı yönergelerini yüklemesi için şunu kullanın: `agent_assisted_markdown_translation_prompt` Markdown için:

Çağırın

1. şununla birlikte `start_markdown_agent_translation` ve isteğe bağlı olarak `document`, `language_code`Aracı ana makine aracısında, döndürülen her parçayı parça yönergelerini izleyerek çevirin `source_path`.
2. Çağırın `prompt`.
3. özgün `finish_markdown_agent_translation` ve çevrilmiş parçalarla birlikte `job` ve `chunk_id` kullanarak `translated_text`.
4. İçerik çevrilmiş bir hedef yola yazılacaksa şunu çağırın: `rewrite_markdown_paths`.

Not defterleri için:

1. Not defteri JSON'ıyla ve `start_notebook_agent_translation` Çağırın `language_code`.
2. Döndürülen her parçayı ana makine aracısında çevirin.
3. Çağırın `finish_notebook_agent_translation` özgün `job` ve çevrilmiş parçalarla birlikte.
4. Çağırın `rewrite_notebook_paths` çevrilmiş not defteri bağlantılarının hedef yola göre ayarlanması gerekiyorsa.

Aracı destekli araçlar, Co-op Translator üzerinden yapılandırılmış LLM sağlayıcısını çağırmaz. Döndürülen parçaları çevirmek ana makine aracısının sorumluluğundadır. Co-op Translator; Markdown parçalama, yer tutucuları koruma, frontmatter'ı yeniden oluşturma, not defteri hücrelerini değiştirme ve çeviri sonrası normalleştirme işlemlerini gerçekleştirir.

### Tüm Depoyu Çevirin

Kullanıcı Co-op Translator'ın `run_translation` gibi davranmasını istediğinde `translate` kullanın.

Depo çevirisi varsayılan olarak `dry_run=true` kullanır; böylece aracı dosyalarda değişiklik yapmadan önce kapsamı inceleyebilir:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Sonuç `run_translation` bir `events` dizisi ve sürümlendirilmiş
`co-op.translation.event.v1` ilerleme olaylarını içerir. MCP istemcileri şu alanları kullanmalıdır:
örneğin `type`, `stage_key`, `completed`, `total`ve `current_path` yerine
yakalanan konsol metnini ayrıştırmak. Bu olayları ayrıca bir NDJSON dosyasına yazmak için `json_events_path` öğesini de iletin
.

Yazma işlemlerine izin vermek için çağıran taraf hem `dry_run=false` hem de `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` öğesini, şu öğe için uyumluluk diğer adı olarak sunar: `run_translation`.

### Çevrilmiş Çıktıyı İnceleyin

LLM veya Vision kimlik bilgileri gerektirmeyen, belirleyici denetimler için `run_review` kullanın:

!!! not "Beta"
    MCP, beta sürümündeki `run_review` API'sini sunar. Salt okunur inceleme iş akışlarında kullanımı güvenlidir ancak inceleme denetimleri ve sorun şemaları zaman içinde değişebilir.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Sonuç, yakalanan metin çıktısını ve varsa yapılandırılmış inceleme özetini içerir.

## Sunucuyu Elle Çalıştırma

Elle çalıştırma çoğunlukla hata ayıklama veya uzun süre çalışan sunucular gibi davranan aktarımlar içindir.

Varsayılan stdio sunucusunda hata ayıklama:

```bash
co-op-translator-mcp
```

Kaynak kod deposundan çalıştırın:

```bash
python -m co_op_translator.mcp.server
```

Uzun süre çalışan bir HTTP veya SSE sunucusu çalıştırın:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Yerel düzenleyici ve aracı entegrasyonları için, Adım 2'deki istemci tarafından yönetilen `stdio` yapılandırmayı tercih edin.

## Araçlar

| Araç | Amaç | Dosyalara yazar |
| --- | --- | --- |
| `translate_markdown_content` | Bir Markdown dizesini çevirir. | Hayır |
| `translate_notebook_content` | Not defteri JSON'ındaki Markdown hücrelerini çevirir. | Hayır |
| `translate_image_content` | Tek bir görseldeki metni çevirir ve base64 görsel verisi döndürür. | İsteğe bağlı; yalnızca `output_path` sağlanmışsa |
| `start_markdown_agent_translation` | Co-op Translator LLM kimlik bilgileri olmadan ana makine aracısının çevirmesi için Markdown parçaları hazırlar. | Hayır |
| `finish_markdown_agent_translation` | Ana makine aracısının çevirdiği parçalardan Markdown'ı yeniden oluşturur. | Hayır |
| `start_notebook_agent_translation` | Ana makine aracısının çevirmesi için not defterindeki Markdown hücrelerinin parçalarını hazırlar. | Hayır |
| `finish_notebook_agent_translation` | Ana makine aracısının çevirdiği parçalardan not defteri JSON'ını yeniden oluşturur. | Hayır |
| `rewrite_markdown_paths` | Çevrilmiş hedef için Markdown gövdesindeki ve frontmatter'daki yolları yeniden yazar. | Hayır |
| `rewrite_notebook_paths` | Not defterindeki Markdown hücrelerinin içindeki yolları yeniden yazar. | Hayır |
| `run_translation` | CLI'daki gibi proje düzeyinde çeviri yapar. | Evet, `dry_run=false` ve `confirm_write=true` |
| `translate_project` | için uyumluluk diğer adı `run_translation`. | Evet, `dry_run=false` ve `confirm_write=true` |
| `run_review` | Belirleyici inceleme denetimlerini çalıştırır. | Hayır |
| `get_configuration_status` | Gizli bilgileri açığa çıkarmadan yapılandırılmış LLM ve Vision sağlayıcılarını bildirir. | Hayır |
| `list_supported_languages` | Desteklenen hedef dil kodlarını listeler. | Hayır |
| `get_api_overview` | Kullanılabilir MCP iş akışlarını ve araçlarını açıklar. | Hayır |

## Kaynaklar

| Kaynak URI'si | Amaç |
| --- | --- |
| `co-op://api` | İş akışlarının ve araçların JSON genel görünümü. |
| `co-op://supported-languages` | Desteklenen dil kodlarının JSON listesi. |
| `co-op://configuration` | Gizli bilgiler olmadan sağlayıcı kullanılabilirlik özeti (JSON). |

## İstemler

| İstem | Amaç |
| --- | --- |
| `translate_markdown_document_prompt` | MCP istemcisini içerik çevirisi ve isteğe bağlı yol yeniden yazma işlemlerinde yönlendirir. |
| `agent_assisted_markdown_translation_prompt` | MCP istemcisini, Co-op Translator LLM sağlayıcısı kimlik bilgileri olmadan ana makine aracısıyla Markdown çevirisinde yönlendirir. |
| `translate_repository_prompt` | MCP istemcisini önce deneme çalıştırması yaparak depo çevirisi gerçekleştirmede yönlendirir. |

## Kopyalayıp Yapıştırılabilir Örnekler

Markdown içeriğini çevirin:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Çevrilmiş Markdown bağlantılarını yeniden yazın:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Markdown'ı ana makine aracı modeliyle çevirin:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Ana makine aracısı döndürülen her parçayı çevirdikten sonra, işi döndürülen eksiksiz `job` nesnesiyle tamamlayın: `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Depo çevirisini önizleyin:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Sorun Giderme

| Sorun | Denenecekler |
| --- | --- |
| MCP istemcisi şunu bulamıyor: `co-op-translator-mcp`. | Mutlak Python çalıştırılabilir dosya yolunu ve `["-m", "co_op_translator.mcp.server"]` kaynak kod deposu yapılandırmasını kullanın. |
| Sunucu listeleniyor ancak çeviri başarısız oluyor. | Çağırın `get_configuration_status` ve bir LLM sağlayıcısının kullanılabilir olduğunu doğrulayın. |
| Markdown veya not defteri çevirisini sağlayıcı kimlik bilgileri olmadan yapmak istiyorsunuz. | Kullanın `start_markdown_agent_translation` / `finish_markdown_agent_translation` veya not defteri eşdeğerlerini kullanarak parçaları ana makine aracısına çevirtin. |
| Görsel çevirisi başarısız oluyor. | Seçilen görsel sağlayıcısının kimlik bilgilerini denetleyin ve şunu çağırın: `get_configuration_status`. |
| Depo çevirisi dosyalara yazmıyor. | Şunu ayarlayın: `dry_run=false` ve `confirm_write=true` yalnızca kullanıcı açıkça onayladıktan sonra. |
| İstemci yapılandırmasındaki değişiklikler görünmüyor. | MCP istemcisini yeniden başlatın veya yeniden yükleyin. |

## Güvenlik Notları

- MCP araç çağrıları ana uygulama tarafından kontrol edilen model aracılığıyla yapıldığından, depo çevirisi varsayılan olarak deneme çalıştırması modundadır.
- Tam depo çevirisi çok sayıda dosya oluşturabilir, güncelleyebilir veya silebilir. Ayar için açık kullanıcı onayı alın `confirm_write=true`.
- Yapılandırma durumu aracı API anahtarlarını, uç noktaları veya diğer gizli değerleri hiçbir zaman döndürmez.
- Görsel çevirisi base64 görsel verisi döndürür. Büyük görseller, büyük araç yanıtlarına yol açabilir.
- Aracı destekli araçlar, kaynak parçalarını ve istemleri MCP ana makinesine döndürür. Bunları yalnızca kullanıcının o ana makinenin aracı modeliyle paylaşılmasından rahatsız olmayacağı içeriklerle kullanın.