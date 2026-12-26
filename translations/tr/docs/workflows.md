# İş Akışınızı Seçin

Co-op Translator üç şekilde kullanılabilir: CLI, Python API ve MCP sunucusu. Hepsi aynı çeviri özelliklerini sunar, ancak her biri farklı bir iş akışına uygundur.

Nereden başlayacağınıza karar verirken bu sayfayı kullanın.

**Çevirileri elle düzenliyorsanız:** varsayılan CLI ve Actions iş akışları, değiştirilen kaynak dosyaları baştan sona yeniden çevirir; bu nedenle bu dosyalardaki ifadelerinizin üzerine yazılabilir. Bir güncellemeyi kabul etmeden önce farkları inceleyin. Kabul edilmiş düzenlemeleri Markdown blok düzeyinde korumak için isteğe bağlı [Python API çeviri durumu sağlayıcısını](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Hızlı Karar

| İstediğiniz şey... | Kullanın | Buradan başlayın |
| --- | --- | --- |
| Bir depoyu terminalden çevirmek veya gözden geçirmek | CLI | [CLI Referansı](cli.md) |
| Python betiğine, hizmetine, not defterine veya CI işine çeviri eklemek | Python API | [Python API](api.md) |
| Bir yapay zekâ aracısının depo belgelerini çevirmesini veya eşitlemesini sağlamak | Aracı becerisi | [Yapay zekâ aracısı iş akışı](agents.md) |
| Bir düzenleyicinin veya MCP uyumlu istemcinin çeviri araçlarını çağırmasını sağlamak | MCP Sunucusu | [MCP Sunucusu](mcp.md) |
| Uygulamanızın zaten yüklemiş olduğu tek bir Markdown belgesini, not defterini veya görseli çevirmek | Python API veya MCP Sunucusu | [Python API](api.md) veya [MCP Sunucusu](mcp.md) |
| Bir depoyu standart çıktı klasörleri ve meta verilerle çevirmek | CLI veya `run_translation` | [CLI Referansı](cli.md) veya [Python API](api.md) |

## CLI'ı şu durumlarda kullanın

Bir kişi veya CI işi, depo çevirisini kabuk üzerinden yönetiyorsa CLI'ı seçin.

Co-op Translator'ın proje dosyalarını bulmasını, çevrilmiş çıktılar oluşturmasını, proje düzenini korumasını, meta verileri güncellemesini ve inceleme komutlarını çalıştırmasını istiyorsanız CLI en doğrudan yoldur.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Bu örnek Markdown ve not defterlerini çevirir. Şunu `-img` ancak yapılandırdıktan [bir görsel sağlayıcısını](configuration.md#azure-ai-vision)sonra ekleyin. Yalnızca Markdown içeren ilk çalıştırma için şu adımları izleyin: [İlk çeviriniz](first-translation.md).

Uygun olduğu durumlar:

- Bir depoyu terminalinizden çeviriyorsunuz.
- CI veya sürüm iş akışları için tekrarlanabilir bir komut istiyorsunuz.
- Yerleşik proje keşfi, çıktı yolları, meta veriler, temizleme ve inceleme özelliklerini istiyorsunuz.
- Python kodu yazmak yerine bir komut arayüzünü tercih ediyorsunuz.

## Python API'yi şu durumlarda kullanın

İş akışını kendi kodunuzun yönetmesini istiyorsanız Python API'yi seçin.

API; uygulamalar, otomasyon betikleri, not defterleri, hizmetler ve özel işlem hatları için kullanışlıdır. Tek tek dosyalar için düşük seviyeli içerik çevirisi API'lerini çağırmanıza veya CLI tarafından kullanılan aynı depo düzeyindeki düzenlemeyi çalıştırmanıza olanak tanır.

Tek bir Markdown belgesini çevirin ve nereye kaydedeceğinize karar verin:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Python'dan bir depo çevirisi çalıştırın:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Uygun olduğu durumlar:

- Uygulamanız zaten dosyaları, arabellekleri, not defterlerini veya görsel baytlarını okuyor.
- Özel doğrulama, depolama, günlük kaydı, yeniden deneme veya onay akışlarına ihtiyacınız var.
- Tüm depoyu işlemeden tek bir belgeyi, not defterini veya görseli çevirmek istiyorsunuz.
- Depo çevirisi istiyorsunuz, ancak bunu kabuk komutu yerine Python otomasyonundan yapmak istiyorsunuz.

## MCP Sunucusunu şu durumlarda kullanın

Bir aracının, düzenleyicinin veya MCP uyumlu istemcinin Co-op Translator araçlarını çağırmasını istiyorsanız MCP sunucusunu seçin.

Normal yerel kurulumda kullanıcı, sunucuyu elle çalışır durumda tutmaz. MCP istemcisi, araçlara ihtiyaç duyduğunda `co-op-translator-mcp` sunucuyu `stdio` başlatır.

Bir aracının yerine getirebileceği örnek kullanıcı istekleri:

- "Bu Markdown dosyasını Koreceye çevir ve bağlantıları doğru tut."
- "Bu Markdown dosyasını, çevrilen parçalar için kendi modelini kullanarak, aracı destekli MCP iş akışıyla Koreceye çevir."
- "Bu not defterini Koreceye çevir, kod hücrelerini koru ve not defterini yeniden oluşturmak için Co-op Translator MCP'yi kullan."
- "Bu görseldeki metni Japoncaya çevir ve sonucu kaydet."
- "Depo çevirisini İspanyolcaya kuru çalıştır ve nelerin değişeceğini söyle."
- "Korece çeviri çıktısının güncel olup olmadığını incele."

Markdown ve not defterleri için MCP iki modda çalışabilir:

| Mod | Kullanım durumu | Temel araçlar |
| --- | --- | --- |
| Aracı destekli | MCP ana makine aracısı, Co-op Translator LLM sağlayıcısı kimlik bilgileri olmadan parçaları kendi modeliyle çevirmelidir. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Sağlayıcı destekli | Co-op Translator, Azure OpenAI, OpenAI veya Anthropic'i doğrudan çağırmalıdır. | `translate_markdown_content`, `translate_notebook_content` |

MCP sağlayıcı destekli Markdown araç çağrısı biçimi:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

MCP görsel araç çağrısı biçimi:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

MCP üzerinden depo çevirisi varsayılan olarak kuru çalıştırılır:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Uygun olduğu durumlar:

- Bir aracı veya düzenleyici içinde doğal dille çeviri iş akışları istiyorsunuz.
- Ana makine aracısı modelinin hazırlanan parçaları çevirdiği Markdown veya not defteri çevirisi istiyorsunuz.
- Aracının tüm depo yerine seçilen içeriği çevirmesini istiyorsunuz.
- Depo genelinde yazma işlemlerinden önce bir onay adımı istiyorsunuz.
- Markdown, not defteri, görsel, inceleme ve yol yeniden yazma araçlarını sunan tek bir arayüz istiyorsunuz.

## Birlikte Nasıl Çalışırlar

Depoları çeviren kişiler için varsayılan olarak en iyi seçenek CLI'dır. İş akışını kodunuz yönetiyorsa Python API en iyi seçenektir. İş akışını bir aracı veya düzenleyici yönetiyorsa MCP sunucusu en iyi seçenektir.

Üç yol da aynı genel Co-op Translator API'sini kullanır. Böylece CLI ile başlayabilir, daha sonra Python ile otomatikleştirebilir ve aracı odaklı iş akışlarına ihtiyaç duyduğunuzda aynı özellikleri MCP istemcilerine sunabilirsiniz.