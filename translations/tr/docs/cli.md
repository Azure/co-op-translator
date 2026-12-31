# CLI Başvurusu

Co-op Translator şu komut satırı giriş noktalarını yükler:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Şu `translate`, `evaluate`, `migrate-links`, ve `co-op-review` komutları, çağrıları ... üzerinden yönlendirir `co_op_translator.__main__`, çağrılan betik adına göre komut uygulamasını seçer. MCP sunucusu doğrudan `co_op_translator.mcp.server` kullanır.

CLI, Python API ve MCP arasında karar veriyorsanız, şununla başlayın: [İş Akışınızı Seçin](workflows.md).

## Konsol Çıktısı

Etkileşimli terminaller, komut başlığı, ilerleme ve özetler için Rich biçimlendirmesini kullanır. CI ve etkileşimli olmayan çıktı otomatik olarak düz metne geri döner.

Düz çıktı kullanmaya zorlamak için `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` öğesini ayarlayın veya Rich çıktıyı zorlamak için `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` öğesini ayarlayın. Canlı ilerleme çubuklarını gizlerken özetleri korumak için `CO_OP_TRANSLATOR_NO_PROGRESS=1` öğesini ayarlayın.

Başka bir sistemin `translate --json-events progress.ndjson` gerektiğinde
öğesini kullanın. CLI, insanların okuyabileceği çıktıyı oluşturmaya devam ederken
NDJSON dosyası sürümlendirilmiş `co-op.translation.event.v1` olaylarını alır;
kararlı alanlar arasında `type`, `stage_key`, `completed`, `total`ve
`current_path`.

## CLI'yi İlk Kez Kullanma

Co-op Translator'ı terminalden kullanıyorsanız buradan başlayın:

1. bir LLM sağlayıcısını şu bölümde açıklandığı gibi yapılandırın: [Yapılandırma](configuration.md).
2. Çevirmek istediğiniz içerik türünü seçin.
3. Önce yalnızca Markdown çevirisi gibi kapsamı dar bir komut çalıştırın.
4. Büyük depo değişikliklerinden önce `--dry-run` kullanın.
5. Yapıyı ve güncelliği denetlemek için çeviriden sonra `co-op-review` kullanın.

| Amaç | Başlangıç komutu |
| --- | --- |
| Markdown belgelerini çevirme | `translate -l "ko" -md` |
| Not defterlerini çevirme | `translate -l "ko" -nb` |
| Görsel metnini çevirme | `translate -l "ko" -img` |
| Dosyalara yazmadan önce yapılacakları önizleme | `translate -l "ko" -md --dry-run` |
| Mevcut çevirileri gözden geçirme | `co-op-review -l "ko"` |
| Not defteri ve Markdown bağlantılarını güncelleme | `migrate-links -l "ko" --dry-run` |
| Araçları bir MCP istemcisine sunma | Doğrudan CLI komutlarını çalıştırmak yerine [MCP Sunucusu'nu](mcp.md) yapılandırın. |

## translate

Markdown dosyalarını, not defterlerini ve görsel metinlerini bir veya daha fazla hedef dile çevirin.

```bash
translate -l "ko ja fr"
```

### Yaygın örnekler

Yalnızca Markdown'ı çevirin:

```bash
translate -l "de" -md
```

Yalnızca not defterlerini çevirin:

```bash
translate -l "zh-CN" -nb
```

Belgelerin çevirilerini şuraya yazın: `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` öğesi, `--root-dir`için bir diğer addır ve `--output` öğesi,
`--translations-dir`için bir diğer addır. Kaynak altında bulunan bir çıktı yolu, örneğin
`--source docs --output docs/i18n`, doğru şekilde çözümlenir ve otomatik olarak
kaynak keşfinin dışında bırakılır. Aynı yol modeli çeviri, gözden geçirme ve bağlantı geçişi için kullanılır. Görsel çıktısı
altında kalır. Eğer
`<source>/translated_images/`belirtilmezse, metin çıktısı varsayılan olarak `--output`olur.
`<source>/translations/`.

Keşfi sınırlandırın ve UTF-8 bağlam dosyasından proje terminolojisi sağlayın:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Bağlam, Co-op Translator'ın zorunlu Markdown koruma kurallarından sonra eklenir
ve bu nedenle kodun veya bağlantı hedeflerinin korunmasını devre dışı bırakamaz.

Markdown'ı ve görselleri çevirin:

```bash
translate -l "pt-BR" -md -img
```

Mevcut çevirileri silip yeniden oluşturarak güncelleyin:

```bash
translate -l "ko" -u
```

Etkileşimli istemler olmadan çalıştırın:

```bash
translate -l "ko ja" -md -y
```

Günlükleri kaydedin:

```bash
translate -l "ko" -s
```

Yapılandırılmış ilerleme olayları yazın:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Büyük bir çalıştırmadan önce plan oluşturun:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

sırasında `--dry-run`, `--plan-json` istenen tek çıktı dosyası
yazılır. Sağlayıcı kimlik bilgileri gerekmez.

### Metin eşzamanlılığı

Birden fazla metin dosyası `--concurrency` dil çiftini aynı anda işlemek için/kullanın:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Varsayılan değer `1`olup sıralı yürütmeyi korur. Değer pozitif bir
tam sayı olmalıdır. Sınır, her metin aşamasında yeni ve güncelliğini yitirmiş Markdown
ve not defteri çevirileri, biçimlendirme yeniden denemeleri, `--fix`ve yalnızca README dilleri için geçerlidir.
Bir dosya içindeki parçalar ve not defteri hücreleri mevcut işleme sırasını korur.
Görsel çevirisi eşzamanlılığı değişmez.

Sağlayıcınızın istek ve belirteç kotalarına uygun bir değer seçin;
sağlayıcı istekleri sınırlarsa değeri azaltın. Bu ayar etkin dosya/dil işlerinin sayısını sınırlar,
dakika başına istek sayısını değil. `--dry-run` yerel bir tahmin olarak kalır ve herhangi bir
çeviri çalışanı başlatmaz.

### Seçenekler

| Seçenek | Gerekli | Açıklama |
| --- | --- | --- |
| `-l`, `--language-codes` | Evet | Boşlukla ayrılmış dil kodları; örneğin `"es fr de"`veya `"all"`. |
| `-r`, `--root-dir`, `--source` | Hayır | Kaynak kökü. Varsayılanı geçerli dizindir. |
| `--translations-dir`, `--output` | Hayır | Markdown ve not defteri çıktı dizini. Göreli yollar, kaynak önekini zaten içermiyorsa kaynak altında çözümlenir; varsayılanı `translations`. |
| `--include` | Hayır | Bu glob ile eşleşen kaynak yollarını dahil et. Birden fazla desen için yineleyin. |
| `--exclude` | Hayır | Bu glob ile eşleşen kaynak yollarını hariç tut. Birden fazla desen için yineleyin. |
| `--context-file` | Hayır | Zorunlu sözdizimi koruma kurallarından sonra uygulanan UTF-8 terminoloji ve stil talimatları. |
| `--concurrency` | Hayır | Eşzamanlı en fazla metin dosyası/dil çevirisi. Pozitif tam sayı; varsayılan değer `1`. |
| `-u`, `--update` | Hayır | Seçilen diller için mevcut çevirileri silip yeniden oluştur. |
| `-img`, `--images` | Hayır | Yalnızca görsel dosyalarını çevir. |
| `-md`, `--markdown` | Hayır | Yalnızca Markdown dosyalarını çevir. |
| `-nb`, `--notebook` | Hayır | Yalnızca Jupyter not defteri dosyalarını çevir. |
| `-d`, `--debug` | Hayır | Konsolda hata ayıklama günlüklerini etkinleştir. |
| `-s`, `--save-logs` | Hayır | DEBUG düzeyindeki günlükleri şuraya kaydet: `<root-dir>/logs/`. |
| `--json-events` | Hayır | Makine tarafından okunabilir çeviri ilerleme olaylarını NDJSON olarak yaz. |
| `--plan-json` | Hayır | Sürümlendirilmiş JSON çeviri planı yaz. Bu, ... sırasında da etkin kalır `--dry-run`. |
| `-x`, `--fix` | Hayır | Önceki değerlendirme sonuçlarına göre güven düzeyi düşük Markdown dosyalarını yeniden çevir. |
| `-c`, `--min-confidence` | Hayır | için güven eşiği `--fix`. Varsayılan değer `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Hayır | Makine çevirisi sorumluluk reddi bildirimlerini ekle veya bastır. CLI'da varsayılan olarak etkindir. |
| `-f`, `--fast` | Hayır | Kullanımdan kaldırılmış hızlı görsel modu. |
| `-y`, `--yes`, `--non-interactive` | Hayır | İstemleri otomatik olarak onayla; CI ve aracı çalıştırmaları için kullanışlıdır. |
| `--repo-url` | Hayır | README dilleri tablosundaki seyrek ödeme (sparse-checkout) uyarısı için kullanılan depo URL'si. |
| `--migrate-language-folders` | Hayır | gibi eski takma ad klasörlerini `cn` veya `tw`kanonik BCP 47 klasörlerine yeniden adlandır. |
| `--dry-run` | Hayır | Dil klasörü geçişini ve çeviri tahminlerini dosyalara yazmadan önizle. |

Tür belirten hiçbir bayrak verilmezse, `translate` Markdown'ı, not defterlerini ve görselleri işler. Görseller varsayılan olarak Azure OpenAI'de GPT-6.1 Terra'yı kullanır. [Terra'yı yapılandırın veya ayrı OCR seçin](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Çevrilmiş Markdown kalitesini tek bir dil için değerlendirin.

!!! uyarı "Deneysel"
    `evaluate` deneyseldir. Kural tabanlı ve LLM tabanlı kalite denetimlerini kullanabilir, değerlendirme sonuçlarını çeviri meta verilerine yazar; puanlama modeli ve meta veri davranışı değişebilir.

```bash
evaluate -l "ko"
```

### Yaygın örnekler

Daha katı bir düşük güven eşiği kullanın:

```bash
evaluate -l "es" -c 0.8
```

Yalnızca kural tabanlı denetimleri çalıştırın:

```bash
evaluate -l "fr" -f
```

Yalnızca LLM tabanlı denetimleri çalıştırın:

```bash
evaluate -l "ja" -D
```

### Seçenekler

| Seçenek | Gerekli | Açıklama |
| --- | --- | --- |
| `-l`, `--language-code` | Evet | Değerlendirilecek tek dil kodu. Takma ad kodları standartlaştırılır. |
| `-r`, `--root-dir` | Hayır | Proje kökü. Varsayılanı geçerli dizindir. |
| `-c`, `--min-confidence` | Hayır | Güven düzeyi düşük çevirileri listelerken kullanılan eşik. Varsayılan değer `0.7`. |
| `-d`, `--debug` | Hayır | Hata ayıklama günlüklerini etkinleştir. |
| `-s`, `--save-logs` | Hayır | DEBUG düzeyindeki günlükleri şuraya kaydet: `<root-dir>/logs/`. |
| `-f`, `--fast` | Hayır | Yalnızca kural tabanlı değerlendirme. |
| `-D`, `--deep` | Hayır | Yalnızca LLM tabanlı değerlendirme. |

Varsayılan olarak `evaluate` hem kural tabanlı hem de LLM tabanlı değerlendirme kullanır. Sonuçlar çeviri meta verilerine yazılır ve konsolda özetlenir.

## co-op-review

API kimlik bilgileri olmadan deterministik çeviri bakım denetimleri çalıştırın.

!!! not "Beta"
    `co-op-review` beta aşamasında, deterministik bir gözden geçirme komutudur. Model sağlayıcılarını çağırmaz veya dosya yazmaz; ancak denetimleri ve sorun çıktı şeması gelişebilir.

```bash
co-op-review -l "ko"
```

### Yaygın örnekler

Geçerli dizinden Korece ve Japonca çevirileri gözden geçirin:

```bash
co-op-review -l "ko ja"
```

Belirli bir proje kökünü gözden geçirin:

```bash
co-op-review -l "fr" -r ./my-course
```

Yalnızca README çevirisinden sonra README'yi gözden geçirin:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` diğer belgeleri ve iç içe README dosyalarını yoksayar. Kök dizinde
`README.md` eksikse başarısız olur. Şununla birlikte kullanıldığında `--changed-from`, README'yi yalnızca
kaynak dosya değiştiğinde gözden geçirir. Yalnızca README çevirisi, kaynak README'yi
paylaşılan bölüm işaretçileri dahil değiştirmeden bırakır.

Yalnızca bir temel referansa göre değişen kaynak dosyaları gözden geçirin:

```bash
co-op-review -l "ko" --changed-from origin/main
```

CI özetleri için GitHub uyumlu Markdown çıktısı yazdırın:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Sürümlendirilmiş bir doğrulama raporunu JSON olarak oluşturun:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Seçenekler

| Seçenek | Gerekli | Açıklama |
| --- | --- | --- |
| `-l`, `--language-code` | Hayır | Gözden geçirilecek dil kodu. Birden çok kez veya boşlukla ayrılmış değer olarak verilebilir. Varsayılan olarak bulunan tüm çeviri dilleri kullanılır. |
| `-r`, `--root-dir`, `--source` | Hayır | Kaynak kökü. Varsayılanı geçerli dizindir. |
| `--translations-dir`, `--output` | Hayır | Çeviri çıktı dizini. Varsayılanı `translations` kaynak altındadır. |
| `--include` | Hayır | Bu glob ile eşleşen kaynak yollarını dahil et. Birden fazla desen için yineleyin. |
| `--exclude` | Hayır | Bu glob ile eşleşen kaynak yollarını hariç tut. Birden fazla desen için yineleyin. |
| `--changed-from` | Hayır | Gözden geçirmeyi değişen kaynak dosyalarıyla sınırlamak için kullanılan Git referansı. |
| `--readme-only` | Hayır | Yalnızca kök dizindeki `README.md` çevirisini gözden geçir. |
| `--format` | Hayır | Çıktı biçimi: `text`, `github`, veya `json`. Varsayılanı `text`. |

`co-op-review` eksik veya güncelliğini yitirmiş çevirileri, Markdown ve not defteri
yapısını, korunan kod değişmezlerini, yerel bağlantıları, eksik veya yinelenen metin
bloklarını ve şüpheli, değiştirilmemiş İngilizce metni denetler. Eksiksizlik ve çevrilmemiş
metin denetimleri deterministik buluşsal yöntemlerdir; şüpheli çıktıları belirler, ancak
dil kalitesini kanıtlamaz. Eksik bağlantılar ve şüpheli metinler varsayılan olarak uyarıdır; yapısal sorunlar, güncellik, eksik bloklar ve korunan değişmezlerle ilgili sorunlar
varsayılan olarak uyarıdır; yapısal, güncellik, eksik blok ve korunan değişmez sorunları
komutun başarısız olmasına neden olur.

## co-op-translator-mcp

Aracılar, düzenleyiciler ve MCP uyumlu istemciler için Co-op Translator MCP sunucusunu çalıştırın.

```bash
co-op-translator-mcp
```

Varsayılan aktarım `stdio`olup istemci yapılandırması, araçlar, kaynaklar ve güvenlik notları için [MCP Sunucusu](mcp.md) kılavuzuna bakın.

### Seçenekler

| Seçenek | Gerekli | Açıklama |
| --- | --- | --- |
| `--transport` | Hayır | MCP aktarımı: `stdio`, `streamable-http`, ya da `sse`. Varsayılan değer `stdio`. |

## migrate-links

Çevrilmiş Markdown dosyalarını yeniden işleyin ve kullanılabilir olduğunda çevrilmiş not defterlerine işaret etmeleri için not defteri bağlantılarını güncelleyin.

```bash
migrate-links -l "ko ja"
```

### Yaygın örnekler

Bağlantı güncellemelerini önizleyin:

```bash
migrate-links -l "ko" --dry-run
```

Desteklenen tüm dilleri onay istemeden işleyin:

```bash
migrate-links -l "all" -y
```

Bağlantıları yalnızca çevrilmiş not defterleri varsa yeniden yazın:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Seçenekler

| Seçenek | Gerekli | Açıklama |
| --- | --- | --- |
| `-l`, `--language-codes` | Evet | Boşlukla ayrılmış dil kodları veya `"all"`. |
| `-r`, `--root-dir`, `--source` | Hayır | Kaynak kökü. Varsayılan olarak geçerli dizin kullanılır. |
| `--translations-dir`, `--output` | Hayır | Çeviri çıktı dizini. Varsayılan olarak `translations` kaynak altındaki dizin kullanılır. |
| `--include` | Hayır | Bu glob ile eşleşen kaynak yollarını dahil edin. Birden çok desen için yineleyin. |
| `--exclude` | Hayır | Bu glob ile eşleşen kaynak yollarını hariç tutun. Birden çok desen için yineleyin. |
| `--image-dir` | Hayır | Köke göreli çevrilmiş görüntü dizini. Varsayılan olarak `translated_images`. |
| `--dry-run` | Hayır | Güncellenecek dosyaları, değişiklikleri yazmadan gösterin. |
| `--fallback-to-original`, `--no-fallback-to-original` | Hayır | Çevrilmiş not defterleri bulunmadığında özgün not defteri bağlantılarını kullanın. Varsayılan olarak etkindir. |
| `-d`, `--debug` | Hayır | Hata ayıklama günlük kaydını etkinleştirin. |
| `-s`, `--save-logs` | Hayır | DEBUG düzeyindeki günlükleri şuraya kaydedin: `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Hayır | Tüm diller işlenirken istemleri otomatik olarak onaylayın. |

## Makine tarafından okunabilir şemalar

Tüm şema adları sürümlendirilmiştir. Ek alanlar bir
sürüm içinde eklenebilir; tüketiciler tanımadıkları alanları yok saymalıdır.

- `co-op.translation.plan.v1` şunları içerir: `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, ve `api_required`. Her dosya öğesi
  şunları içerir: `file` ve `language`. Çok köklü API planları, tek tek planları bir
  `plans`.
- `co-op.translation.event.v1` her NDJSON satırında bir JSON nesnesidir. Her olay
  şunları içerir: `schema`, `type`, `run_id`, ve `timestamp`. Şuna bağlı olarak `type`, şunları
  içerebilir: `file`, `language`, `block`, `attempt`, aşama ilerlemesi, belirteç
  ve sözcük tahminleri ya da nihai `translated` ve `failed` sayıları. Olaylar hiçbir zaman şunları
  içermez: kimlik bilgileri, sağlayıcı sırları, istemler veya çevrilmiş belge
  içerikleri.
- `co-op.translation.verification.v1` çözümlenmiş kökü, kaynak dosyalarını,
  dilleri, durumu, sorun sayılarını, doğrulama boole değerlerini ve sorun kayıtlarını içerir.
  Doğrulama boole değerleri; kaynak güncelliğini, Markdown yapısını,
  eksiksizlik sezgisellerini, korunan değişmez metinleri ve bağlantıları kapsar.

## Çıkış kodları

Otomasyona yönelik komutlar şu işlem çıkış kodlarını kullanır:

| Kod | Anlamı |
| ---: | --- |
| `0` | Başarılı. |
| `1` | Başarısız bir doğrulama raporu dahil doğrulama bulguları. |
| `2` | Diğer dosyalar tamamlandıktan sonra kısmi çeviri hatası. |
| `3` | Geçersiz yapılandırma veya yollar ya da gerekli sağlayıcı kurulumunun eksik olması. |
| `4` | Önemli yürütme hatası. |

Kaynak karmaları kullanılarak değişmeden başarıyla işlenen dosyalar atlanır; böylece
kesintiye uğrayan bir çalıştırma dosya düzeyinde devam eder. Başarısız dosyalar bir sonraki
çalıştırmada yeniden denenir. Blok düzeyinde kalıcı devam durumu şu anda kullanılamaz.

Markdown çevirisi, model
çağrılarından önce çitli, girintili ve satır içi kodu korur. Ayrıca HTTP(S) URL'lerini, GitHub parça hedeflerini, Markdown
bağlantı ve görsel hedeflerini, ayrıca `href`/`src` HTML özniteliklerini korur. İnsanların okuyabileceği
etiketler ve düzyazı çeviriye açık kalır. Ortam değişkeni
adlarını, komutları, yolları, ürün adlarını ve programlama tanımlayıcılarını kod aralıklarında tutun
ya da açık koruma kurallarını şu seçenekle ekleyin: `--context-file`.

## Ortam

Bir komut sağlayıcı kimlik bilgileri gerektiriyorsa bu sağlayıcı kümelerinden birini yapılandırın. `translate --dry-run` ve `co-op-review` sağlayıcı kimlik bilgileri gerektirmez:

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

Görseller için varsayılan ayar [Azure OpenAI üzerinde GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai). Bunun yerine ayrı OCR kullanmak için Document Intelligence Read'i aşağıdaki gibi yapılandırın.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Çıktı düzeni

Metin çevirileri şu dizine yazılır:

```text
translations/<language-code>/<original-path>
```

Çevrilmiş görsel çıktısı şu dizine yazılır:

```text
translated_images/<language-code>/<original-path>
```

Örneğin, `README.md` ve `docs/setup.md` öğelerini Koreceye çevirmek şu çıktıyı üretir:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Kopyala-Yapıştır CLI Örnekleri

Markdown'ı üç dile çevirin:

```bash
translate -l "ko ja fr" -md
```

Yalnızca not defterlerini çevirin:

```bash
translate -l "zh-CN" -nb
```

Yalnızca görselleri çevirin:

```bash
translate -l "pt-BR" -img
```

Dosyaları yazmadan Markdown çevirisini önizleyin:

```bash
translate -l "de es" -md --dry-run
```

Düşük güvenli Markdown çevirilerini düzeltin:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

CI uyumlu Markdown çevirisini çalıştırın:

```bash
translate -l "ko ja" -md -y -s
```

Çevrilmiş çıktıyı inceleyin:

```bash
co-op-review -l "ko ja"
```

Bağlantı geçişini önizleyin:

```bash
migrate-links -l "ko" --dry-run
```