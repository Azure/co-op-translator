# İş akışı komutları

Komutları projenin Python ortamıyla ve kaynak kök dizininden çalıştırın,
açıkça başka bir kök dizin belirtilmediği sürece. Örnek dilleri
kullanıcının seçimiyle değiştirin.

## Depo çevirisi ve eşitlemesi

Varsayılan düzende Markdown ve not defterleri için `translations/<lang>/` düzen:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Yalnızca `-md` not defterleri kapsam dışındaysa kullanın. İçerik türü bayrağı olmadan
çeviri, görselleri de kapsar ve Vision yapılandırması gerektirir.
İnceleme CLI'sı Markdown ve not defterlerini birlikte denetler; daha dar kapsamlı bir inceleme gerektiğinde `run_review` şu seçenekle
açık türler belirtin. İncelemede hatalar bulunduğunda sıfır olmayan bir çıkış durumu
bildirilir veya Python üzerinden çalıştırıldığında `RuntimeError` bir istisna oluşturulur. Bildirilen sorunları inceleyin;
bunları çalıştırma hatası olarak değerlendirmeyin.

İkinci komut sağlayıcı çağrıları yapar ve dosyaları yazar. Normal düzenleme
README dil tablolarını güncelleyebilir, eski dil klasörlerini taşıyabilir ve
sahipsiz çevirileri temizleyebilir. Son farkı inceleyin. `-y` etkileşimli istemleri
kaldırır; kullanıcının yetkilendirmesini genişletmez.

Yapılandırılmış ilerleme için `co-op.translation.event.v1`kullanın. Okuyun: `type`, `stage_key`,
`language`, `current_path`, `completed`ve `total` varsa. Sayımlar
aşamaya özeldir. Yalnızca son olayı değil, hataları ve son inceleme sonucunu da gözden geçirin.
`--dry-run` bir olay dosyası yazmaz.

Özel düzenler için genel API'yi kullanın. Bu yöntem, daha yeni
CLI çıktı dizini bayraklarına bağlı olmadan çalışır:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Özel düzenleri dikkatlice inceleyin: bir tanılama, oluşturulan çevirileri
kaynak dosyalar olarak değerlendiriyorsa sayımı yorumlamadan önce keşif ve hariç tutma kurallarını inceleyin.
İncelemenin başarılı olması için çevirileri silmeyin veya tüm bir uyarı sınıfını susturmayın.

Mevcut MCP için, `run_translation` aynı ayarlarla ve
`dry_run=true`zaten yetkilendirilmiş işi yürütmek için `dry_run=false` ve
`confirm_write=true`ayarlarını yapın. Şunları inceleyin: `ok`, `error`ve `events`. Ardından `run_review`
kullanın. Araç adlarında ana makineye özgü bir ad alanı bulunabilir.

## Ajan destekli Markdown

Genel Python API'si ve MCP aynı hazırlama//tamamlama sözleşmesini kullanır. Python ile,
işi ve çevrilmiş parçaları ayrı komutların paylaşması gerekiyorsa bunları
kaynak taramasının dışında UTF-8 JSON olarak kaydedin. İş durumunu kabuk
süreçleri arasında yalnızca bellekte tutmayın.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` ve `completed_translations` yukarıdakiler, ana bilgisayar ajanı tarafından sağlanan kaynak ve gerçek
çevirilerdir. Bunlar otomatik bir sağlayıcı
döngüsü değildir. Hedef, göreli yolları değiştiriyorsa kaydetmeden önce `rewrite_markdown_paths`
çağırın ve yeniden yazılan kod örneklerini inceleyin:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

MCP ile özgün `job` ve çevrilmiş parçaların tümünü
`finish_markdown_agent_translation`gönderin, ardından döndürülen `content`.

## Ajan destekli not defterleri

Bunun yerine `start_notebook_agent_translation(notebook, language_code, source_path)` ve
`finish_notebook_agent_translation(job, translated_chunks)` kullanın. Döndürülen Markdown hücresi parçalarını
çevirin. Hücre kimliklerini, kodu, çıktıları, yürütme sayılarını ve not defteri meta verilerini
koruyun. Değişen yollar için `rewrite_notebook_paths` kullanın.
Tamamlama sonucu JSON dizesini şurada saklar: `result["notebook"]`; Markdown
şunu kullanır: `result["content"]`. Şunları inceleyin: `result["warnings"]`, not defteri JSON'unu ayrıştırın
ve Markdown dışındaki hücreleri kaynakla karşılaştırın.

## Yapılandırma ve güncel başvuru

Mevcut yapılandırmayı kullanın. Depo toplu işlemleri Azure OpenAI, OpenAI veya
Anthropic kimlik bilgilerini gerektirir; görsel metni için ayrıca Azure AI Vision gerekir. Yukarıdaki
ana bilgisayar ajanı modu bu sağlayıcı kimlik bilgilerini kullanmaz.

- [Sağlayıcı yapılandırması](https://azure.github.io/co-op-translator/configuration/)
- [Python API'si](https://azure.github.io/co-op-translator/api/)
- [MCP kurulumu ve araçları](https://azure.github.io/co-op-translator/mcp/)
- [CLI başvurusu](https://azure.github.io/co-op-translator/cli/)

Davranış farklılık gösterdiğinde kurulu sürümün yardımına ve bu başvurulara bakın.