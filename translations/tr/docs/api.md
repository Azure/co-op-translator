# Python API

Kararlı genel Python API'si şu konumdan dışa aktarılır: `co_op_translator.api`. Bu entegrasyonların çoğu şu iş akışlarından birini kullanır:

| Senaryo | Şu durumlarda kullanın | Temel API'ler |
| --- | --- | --- |
| Tek tek dosyaları veya belgeleri çevirin | Uygulamanız kaynak içeriği okur, çeviri için Co-op Translator'ı çağırır ve sonucun nereye kaydedileceğine karar verir. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| İçeriği ana makine aracısının çevirisine hazırlayın | MCP ana makineniz veya uygulama modeliniz parçaları çevirirken Co-op Translator parçalama ve yeniden oluşturma işlemlerini gerçekleştirir. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Bir deponun tamamını çevirin | Python API'sinin CLI gibi davranmasını; keşif, çıktı yolları, meta veriler, temizleme ve yazma işlemlerini yönetmesini istiyorsunuz. | `run_translation` |

Daha alt düzeydeki modüllerin çoğu `core`, `config`, `review`ve `utils` bu API giriş noktalarının kullandığı uygulama ayrıntılarıdır.

MCP istemcileri aynı genel API'yi şu [MCP Sunucusu](mcp.md)aracılığıyla kullanır. Python'ı doğrudan çağırırken bu sayfayı, Co-op Translator'ı bir aracıya veya düzenleyiciye sunarken MCP kılavuzunu kullanın. CLI, Python API'si ve MCP arasında seçim yapıyorsanız [İş Akışınızı Seçin](workflows.md).

## İlk API İş Akışı

Co-op Translator'ı Python kodundan çağırıyorsanız buradan başlayın:

1. Bir LLM sağlayıcısını şu belgede açıklandığı şekilde yapılandırın: [Yapılandırma](configuration.md), yalnızca Markdown veya not defteri parçalarını ana makine aracısının çevirisine hazırlamıyorsanız.
2. Dosya G/Ç
3. Uygulamanız tek tek dosyaları okuyup yazıyorsa içerik API'lerini kullanın.
4. Şunu kullanın: `run_translation` Co-op Translator'ın bir depoyu CLI gibi işlemesini istiyorsanız.
5. Şunu kullanın: `run_review` Otomasyonda belirleyici denetimlere ihtiyacınız varsa çeviriden sonra.

| Amaç | Başlangıç için API |
| --- | --- |
| Bir Markdown dizesini veya dosyasını çevirme | `translate_markdown_content` |
| Bir not defteri yükünü çevirme | `translate_notebook_content` |
| Bir görseli çevirme | `translate_image_content` |
| Bir ana makine aracısının Markdown veya not defteri parçalarını çevirmesini sağlama | `start_markdown_agent_translation` veya `start_notebook_agent_translation` |
| Çıktı yolu seçtikten sonra çevrilmiş bağlantıları yeniden yazma | `rewrite_markdown_paths` veya `rewrite_notebook_paths` |
| Tüm depoyu çevirme | `run_translation` |
| Çevrilmiş çıktıyı gözden geçirme | `run_review` |

## Senaryo 1: Tek Tek Dosyaları veya Belgeleri Çevirme

Elinizde zaten bir dosya, düzenleyici arabelleği, not defteri yükü, MCP isteği veya özel işlem hattı girdisi varsa bu iş akışını kullanın. Dosya G/Ç sizin kodunuz tarafından yönetilir:

1. Kaynak içeriği okuyun.
2. Bir içerik çeviri API'sini çağırın.
3. Çevrilmiş içerik bir proje çeviri klasörüne yazılacaksa isteğe bağlı olarak bir yol yeniden yazma API'si çağırın.
4. Sonucu uygulamanızdan kaydedin veya döndürün.

İçerik çeviri API'leri proje keşfi yapmaz, meta veri yazmaz, sorumluluk reddi bildirimleri eklemez ve bağlantıları otomatik olarak yeniden yazmaz.

### Markdown Dosyası

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Çevrilmiş Markdown bir Co-op Translator proje düzeninde yer almayacaksa `rewrite_markdown_paths` adımını atlayıp çevrilmiş dizeyi doğrudan kaydedin.

### Not Defteri Dosyası

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` Markdown hücrelerini çevirir ve Markdown olmayan hücreleri korur. Yol yeniden yazma yalnızca Markdown hücrelerine uygulanır.

### Görsel Dosyası

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` kaynak görseli okur ve işlenmiş bir `PIL.Image.Image`döndürür. Çevrilmiş görsel meta verilerini yazmaz.

## Senaryo 2: Tüm Depoyu Çevirme

Python API'sinin `translate` CLI gibi davranmasını istiyorsanız bu iş akışını kullanın. `run_translation` desteklenen dosyaları keşfeder, seçilen içerik türlerini çevirir, yolları yeniden yazar, çıktı dosyalarını oluşturur, meta verileri günceller ve temizleme gibi çeviri bakım görevlerini gerçekleştirir.

`run_translation` tercih edilen proje düzenleme giriş noktasıdır. `translate_project` aynı davranışa sahip bir uyumluluk takma adı olarak dışa aktarılır.

Geçerli depodaki Markdown dosyalarını Koreceye ve Japoncaya çevirin:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Yalnızca belirli bir proje kökündeki not defterlerini çevirin:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Dosyaları yazmadan çeviri hacmini önizleyin:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Bir aracı çalıştırması için açık kaynak, çıktı, keşif ve bağlam ayarları kullanın:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` ve `output` şunların takma adlarıdır: `root_dir` ve `translations_dir`.
Paylaşılan yol çözümleyici, kaynak içine yuvalanmış bir çıktı dizinini otomatik olarak hariç tutar.
Bir bağlam dizesi veya UTF-8 bağlam dosyası,
zorunlu söz dizimi koruma kurallarından sonra ve kaynak içerikten önce eklenir.

Her çeviri aşamasında metin dosyalarını eşzamanlı çevirin:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` pozitif bir tam sayı olmalı ve varsayılan değeri `1`olmalıdır. Bu değer, etkin
dosya/dil işlerinin sayısını sınırlar; buna güncel olmayan çeviriler ve yalnızca README içeren diller de dahildir.
Görseller mevcut eşzamanlılık ayarını korur; kökler ve gruplar yine
sıralı olarak çalıştırılır. Sağlayıcınızın kotalarına uygun bir sınır seçin; bu,
dakika başına istek hız sınırlayıcısı değildir. İşler sırası dışında tamamlandığında
dosya/dil çifti sonuçlarla ilişkilendirilmiş olarak kalır.

Bir entegrasyon için yapılandırılmış ilerleme olaylarını kaydedin:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Olaylar sürümlendirilmiş şemayı kullanır: `co-op.translation.event.v1`Entegrasyonlar, kararlı alanlara (örneğin
ve `type` ) güvenmeli; kullanıcıya gösterilen `stage_key`konsol metnine veya
güvenmemelidir. Her olay şunları içerir: `stage_label`, ve `schema`, `type`,
`run_id`; türe özgü alanlarda dosya ve dil, `timestamp`yeniden deneme bloğu ve deneme sayısı, aşama ilerlemesi, tahminler ile son çevrilen ve
başarısız sayıları bulunur. Olaylarda sağlayıcı kimlik bilgileri, istemler veya
çevrilmiş belge içerikleri bulunmaz.
ne zaman

ayarlanırsa plan şu bilgileri kullanır: `plan_json_path` . Plan; çözümlenen yolları, dahil etme ve hariç tutma
`co-op.translation.plan.v1`örüntülerini, dilleri, yeni
ve güncel olmayan/ve güncel/dosya-dil çiftlerini, tahminleri ve
sağlayıcı erişiminin gerekip gerekmediğini kaydeder. Birden fazla kök içeren plan, `plans`
kök başına kayıtlar dizisi içerir.

Tek bir çağrıda birden fazla içerik kökünü çevirin:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Çevirileri açık çıktı gruplarına yazın:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Her dilin iç içe bir alt dizin içermesi gerektiğinde dil başına yer tutucu kullanın:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Aşağıdakilerden hiçbiri `markdown`, `notebook`veya `images` ayarlanmazsa API desteklenen tüm türleri çevirir: Markdown, not defterleri ve görseller.

<a id="configure-markdown-recovery-models"></a>

**Markdown kurtarma modellerini yapılandırma**

Bir Python çeviri çalıştırması için birincil ve kurtarma modeli seçmek üzere, ilk yapılandırılmış Azure OpenAI kaynağındaki dağıtım adlarını iletin.
Birincil dağıtım, parçanın çıktı denetimlerini iki kez geçemediğinde Co-op

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Translator o parça için kurtarma dağıtımını bir kez kullanır. Çevirmen
parçanın başlangıcını doğrulamışsa yalnızca eksik kısmı gönderir. Bütçe, bu çalıştırmadaki
tüm dosyalar ve gruplar için geçerlidir. Birden fazla dil
istendiğinde bütçe eşit olarak bölünür; ek çağrılar varsa istek
sırasına göre tahsis edilir. Dil sayısı bütçeyi aşarsa her dil
bir çağrı kullanabilir; ancak çalıştırmanın bütçesi hâlâ yeterli olmalıdır.
olur.

Bağlantı veya kod yerleşimi doğrulaması başarısız olduğunda yeniden deneme, düzenlenebilir
metin parçalarını çevirir, bunları özgün Markdown'da yeniden birleştirir ve sonucu
doğrular. Açık Markdown model yönlendirmesi kullanıldığında doğrulama, her satırdaki
korumalı bağlantı ve kod işaretleyicilerinin özgün sırasını korur ve bu işaretleyicilerin dışında
yeni Markdown kodu eklenmesini reddeder.

### Çeviri durumu sağlayıcısıyla kabul edilmiş insan düzenlemelerini koruma

Varsayılan olarak Co-op Translator dosya düzeyinde devam eder. Kaynak karmaları eşleşen tamamlanmış dosyalar
atlanır; başarısız dosyalar sonraki çalıştırmada yeniden denenir. Bir Markdown kaynağı güncelliğini yitirdiğinde
çevrilmiş dosyanın tamamı yeniden oluşturulur.
Blok düzeyinde kalıcı devam durumu şu anda kullanılamaz. Barındırılan
entegrasyonlar, değiştirilmemiş kaynak bloklarındaki insan `TranslationStateProvider` düzenlemelerini korumak için isteğe bağlı olarak bir
iletebilir.

Sağlayıcı son kabul edilen kaynak/hedef çiftini sunar ve her yeni
aday çeviriyi kaydeder. Kabul kararı entegrasyonun sorumluluğundadır; örneğin
çeviri çekme isteği birleştirildikten sonra:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Geçerli bir kabul edilmiş temel sürümü olan Markdown dosyalarında Co-op Translator
üst düzey Markdown bloklarını eşleştirir. Değiştirilmemiş kaynak blokları, kişiler tarafından yapılan düzenlemeler
dahil olmak üzere geçerli çevrilmiş blokları yeniden kullanır; değiştirilmiş veya eklenmiş kaynak blokları
çeviri için gönderilir; silinmiş kaynak blokları kaldırılır. Eşleştirme belirsizse,
hedef yapısı değişmişse, blok çevirisi geçersizse veya temel sürüm
yoksa Co-op Translator güvenli biçimde mevcut tam dosya çevirisi
yoluna geri döner.

Bu API, belgelerin çeviri durumunu saklar; belgeler arası ifade veya
parça çeviri belleği saklamaz. Şu anda Markdown proje çevirilerinde
geçerlidir. Not defteri ve görsel davranışı değişmez. İletilmesi `update=True`
yine de tam yeniden oluşturma ister.

Bir veya daha fazla dosya çevrilemezse, `run_translation` proje iş akışı tamamlandıktan sonra bir
`PartialTranslationError` oluşturur; eksik çıktı olmasına rağmen
çalıştırmanın başarılı olduğunu bildirmez. Bu nesnenin `translated`, `failed`,
ve `errors` alanları kısmi sonucu açıklar. Entegrasyonlar başarısız dosyalar için önceki kabul edilmiş
çeviri durumunu korumalıdır.

## Çevrilmiş Çıktıyı Gözden Geçirme

`run_review` LLM veya Vision kimlik bilgileri olmadan belirleyici çeviri denetimleri yapar.

!!! not "Beta"
    `run_review` beta aşamasında olan belirleyici bir gözden geçirme API'sidir. Model sağlayıcılarını çağırmaz veya dosya yazmaz; ancak denetimler ve sorun şemaları değişebilir.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Yalnızca README çevirisinden sonra gözden geçirme için aynı kapsamı kullanın:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` yalnızca `README.md` yapılandırılmış her kaynak kökündeki dosyaları gözden geçirir;
özel `groups` ve çıktı dizinleri de buna dahildir. Diğer belgeler ve iç içe
README dosyaları hariç tutulur. Kaynak README yoksa `ValueError`oluşturulur; başarısız
çeviri denetimleri hata verir. `RuntimeError`.

Temel referansa göre değişen dosyaları gözden geçirin ve GitHub biçimli çıktıyı yazdırın:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Kopyala-Yapıştır API Örnekleri

Dosya yazmadan Markdown içeriğini çevirin:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Markdown çevirisi; çitli, girintili ve satır içi kodu, HTTP(S) URL'lerini,
GitHub parça hedeflerini, Markdown bağlantı ve görsel hedeflerini ve
`href`/`src` HTML özniteliklerini metni modele göndermeden önce korur. Görünür bağlantı
etiketleri, HTML metni ve çevresindeki düzyazı çevrilebilir durumda kalır. Ortam
değişken adlarını, kabuk komutlarını, dosya yollarını ve programlama tanımlayıcılarını kod
aralıklarına koyun veya `context` ya da
`context_file`.

aracılığıyla açık koruma yönergeleri sağlayın.

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Markdown bağlantılarını çevirin ve yeniden yazın:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Python'dan bir depoyu çevirin:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Birden fazla kökü çevirin:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## Sözlük terimlerini koruyun:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## İçerik Çeviri API'leri

İçerik çeviri API'leri; düzenleyici uzantısı, MCP aracı, not defteri işlemcisi veya özel işlem hattı gibi belleğinde zaten içerik bulunan entegrasyonlar için tasarlanmıştır.

| İşlev | Girdi | Çıktı | Dosya G/Ç | Notlar |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Hayır | Eşzamansız. Yalnızca Markdown içeriğini çevirir. Bağlantıları yeniden yazmaz, meta veri yazmaz veya sorumluluk reddi bildirimleri eklemez. |
| `translate_notebook_content` | Not defteri JSON'u `str` veya `dict` | Not defteri JSON'u `str` | Hayır | Eşzamansız. Markdown hücrelerini çevirir ve Markdown olmayan hücreleri korur. Bağlantıları yeniden yazmaz, meta veri yazmaz veya sorumluluk reddi bildirimleri eklemez. |
| `translate_image_content` | Görsel yolu | `PIL.Image.Image` | Yalnızca kaynak görseli okur | Eşzamanlıdır. Görseldeki metni çıkarıp çevirir, ardından işlenmiş görseli döndürür. Çevrilmiş görsel meta verilerini kaydetmez. |

`translate_markdown_content` ve `translate_notebook_content` isteğe bağlı bir ... kabul eder `source_path` seçenekleri aracılığıyla. Yol, çeviriciye bağlam olarak iletilir; çeviri sonrasında projeye özel yol yeniden yazma işlemlerinden çağıranlar sorumludur.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Aynı seçenekler sözlükler olarak da iletilebilir:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## Aracı Destekli Çeviri API'leri

Aracı destekli API'ler, Co-op Translator içinden yapılandırılmış LLM sağlayıcısını çağırmaz. Çeviri yapması için barındırıcı aracıya Markdown veya not defteri parçaları hazırlar, ardından çevrilmiş parçalardan son içeriği yeniden oluştururlar.

| İşlev | Amaç |
| --- | --- |
| `start_markdown_agent_translation` | Parçaları, istemleri ve yeniden oluşturma durumunu içeren, kendi kendine yeterli bir Markdown işi döndürür. |
| `finish_markdown_agent_translation` | Bir işten ve barındırıcı aracı tarafından çevrilmiş parçalardan Markdown'ı yeniden oluşturur. |
| `start_notebook_agent_translation` | Barındırıcı aracı tarafından çevrilmek üzere Markdown hücresi parçaları içeren bir not defteri işi döndürür. |
| `finish_notebook_agent_translation` | Kod hücrelerini, çıktıları ve meta verileri koruyarak not defteri JSON'unu yeniden oluşturur. |

Bu iş akışı öncelikli olarak MCP ana bilgisayarları için tasarlanmıştır. Co-op Translator'ın sağlayıcı çağrılarını yönettiği üretim ortamında depo çevirisi gerekiyorsa şunu kullanın: `translate_markdown_content`, `translate_notebook_content`, veya `run_translation`.

## Yol Yeniden Yazma API'leri

Yol yeniden yazma API'leri çeviri yapmaz. Çağıranlar kaynak yolunu, çevrilmiş hedef yolu ve proje düzenini öğrendikten sonra bağlantıları ve önbilgi yollarını güncellerler.

| İşlev | Kapsam | Notlar |
| --- | --- | --- |
| `rewrite_markdown_paths` | Markdown gövdesi ve önbilgi | Çevrilmiş hedef için Markdown bağlantılarını ve desteklenen önbilgi yolu alanlarını yeniden yazar. |
| `rewrite_notebook_paths` | Not defteri JSON'undaki Markdown hücreleri | Her Markdown hücresine Markdown yolu yeniden yazma işlemini uygular ve Markdown olmayan hücreleri değiştirmez. |

argümanı `policy` şu alanları içeren bir sözlük olabilir:

| Alan | Gerekli | Amaç |
| --- | --- | --- |
| `language_code` | Evet | gibi hedef dil kodu `"ko"` veya `"pt-BR"`. |
| `root_dir` | Hayır | Kaynak proje kökü. Varsayılanı `"."`. |
| `translations_dir` | Hayır | Metin çevirisinin çıktı dizini. Varsayılanı `translations` altındadır `root_dir`. |
| `translated_images_dir` | Hayır | Çevrilmiş görsel çıktı dizini. Varsayılanı `translated_images` altındadır `root_dir`. |
| `translation_types` | Hayır | Etkin çeviri türleri. Varsayılan olarak Markdown, not defterleri ve görseller kullanılır. |
| `lang_subdir` | Hayır | Her dil klasörünün altındaki isteğe bağlı alt dizin. |

## Proje Çevirisi Parametreleri

| Parametre | Tür | Varsayılan | Amaç |
| --- | --- | --- | --- |
| `language_codes` | `str` | Gerekli | Örneğin boşlukla ayrılmış hedef dil kodları: `"ko ja fr"`, veya `"all"`. Takma ad kodları standart BCP 47 değerlerine dönüştürülür. |
| `root_dir` | `str` | `"."` | Tek bir çeviri hedefi için proje kökü. Şu değerler sağlanırsa yok sayılır: `root_dirs` veya `groups` . |
| `source` | `str \| Path \| None` | `None` | Tek bir çeviri hedefi için `root_dir` takma adı. |
| `update` | `bool` | `False` | Seçilen diller için mevcut çevirileri silip yeniden oluşturur. |
| `images` | `bool` | `False` | Görsel çevirisini etkinleştirir; görsel çevirisi şu yapılandırılmış sağlayıcıyı kullanır: [yapılandırılmış sağlayıcı](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Markdown çevirisini içerir. |
| `notebook` | `bool` | `False` | Jupyter not defteri çevirisini içerir. |
| `debug` | `bool` | `False` | Hata ayıklama günlüklerini etkinleştirir. |
| `save_logs` | `bool` | `False` | DEBUG düzeyindeki günlük dosyalarını kök dizindeki `logs/` dizininin altına kaydeder. |
| `yes` | `bool` | `True` | Programatik kullanım ve CI için istemleri otomatik olarak onaylar. |
| `add_disclaimer` | `bool` | `False` | Çevrilmiş Markdown ve not defterlerine makine çevirisi bildirimleri ekler. |
| `translations_dir` | `str \| None` | `None` | Özel metin çevirisi çıktı dizini. Göreli yollar her köke göre çözümlenir. |
| `output` | `str \| Path \| None` | `None` | Şunun takma adıdır: `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Özel çevrilmiş görsel çıktı dizini. Göreli yollar her köke göre çözümlenir. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Aynı çıktı ayarlarını paylaşan birden çok kök. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Açıkça belirtilen `(root_dir, translations_dir)` çiftleri. Önceliği `root_dirs`. |
| `repo_url` | `str \| None` | `None` | README dil tablosu yönergeleri oluşturulurken kullanılan depo URL'si. |
| `glossaries` | `Iterable[str] \| None` | `None` | Çeviri sırasında korunacak sözlük terimleri. Yinelenen ve boş terimler normalleştirilir. |
| `dry_run` | `bool` | `False` | Çeviri hacmini tahmin eder ve dosyalara yazmadan geçiş davranışını önizler. |
| `concurrency` | `int` | `1` | Her aşamada eşzamanlı işlenecek en fazla metin dosyası/dil çevirisi. Pozitif bir tam sayı olmalıdır; görsel eşzamanlılığını değiştirmez. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Markdown parça kurtarma için isteğe bağlı Azure dağıtım adları ve tüm çalıştırmaya yönelik bir bütçe. |
| `include` | `Iterable[str] \| None` | `None` | Sağlanan glob kalıplarından herhangi biriyle eşleşen kaynak yolları dahil edilir. |
| `exclude` | `Iterable[str] \| None` | `None` | Sağlanan glob kalıplarından herhangi biriyle eşleşen kaynak yolları hariç tutulur. Çözümlenmiş çıktı ağacı kaynak dizinin altında iç içeyse her zaman hariç tutulur. |
| `context` | `str \| None` | `None` | Zorunlu sözdizimi kurallarından sonra uygulanan terminoloji ve üslup yönergeleri. |
| `context_file` | `str \| Path \| None` | `None` | Çeviri bağlamını içeren UTF-8 dosyası. Şu ayar da belirtilmişse: `context` dosya içeriği onun sonuna eklenir. |
| `progress_callback` | `Callable \| None` | `None` | Şu türde `co-op.translation.event.v1` nesneleri alır. |
| `json_events_path` | `str \| Path \| None` | `None` | İlerleme olaylarını NDJSON olarak yazar. Deneme çalıştırması sırasında devre dışıdır. |
| `plan_json_path` | `str \| Path \| None` | `None` | Bir `co-op.translation.plan.v1` planı yazar; deneme çalıştırması sırasında da. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Artımlı Markdown güncellemeleri için isteğe bağlı, kabul edilmiş temel sürüm ve aday kalıcılık bağdaştırıcısı. Belirtilmezse mevcut tam dosya davranışı korunur. |

## İnceleme Parametreleri

`run_review` bilerek şu `run_translation` imzasını mümkün olduğunca yansıtır; böylece otomasyon, çeviri ve inceleme iş akışları arasında çok az dallanmayla geçiş yapabilir.

| Parametre | Tür | Varsayılan | Amaç |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | İncelenecek hedef dil klasörleri. Boşlukla ayrılmış dizeler ve yinelenebilirler kabul edilir. `"all"` bulunan tüm çeviri dillerini inceler. |
| `root_dir` | `str` | `"."` | Tek bir inceleme hedefi için proje kökü. Şu değerler sağlanırsa yok sayılır: `root_dirs` veya `groups` . |
| `markdown` | `bool` | `False` | Markdown ve MDX kaynak dosyalarını içerir. |
| `notebook` | `bool` | `False` | Jupyter not defteri kaynak dosyalarını içerir. |
| `images` | `bool` | `False` | Çeviri seçenekleriyle uyumluluk için ayrılmıştır. Görsellere verilen bağlantı başvuruları Markdown'dan denetlenir. |
| `translations_dir` | `str \| None` | `None` | Özel metin çevirisi çıktı dizini. Göreli yollar her köke göre çözümlenir. |
| `include` | `Iterable[str] \| None` | `None` | Sağlanan glob kalıplarından herhangi biriyle eşleşen kaynak yolları dahil edilir. |
| `exclude` | `Iterable[str] \| None` | `None` | Sağlanan glob kalıplarından herhangi biriyle eşleşen kaynak yolları hariç tutulur. İç içe geçmiş çıktı ağacı otomatik olarak hariç tutulur. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Aynı çıktı ayarlarını paylaşan birden çok kök. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Açıkça belirtilen `(root_dir, translations_dir)` çiftleri. Önceliği `root_dirs`. |
| `changed_from` | `str \| None` | `None` | İncelemeyi değiştirilen kaynak dosyalarla sınırlamak için kullanılan Git başvurusu. |
| `readme_only` | `bool` | `False` | Yalnızca şu dizini incele: `README.md` her kaynak kökünün altındaki. Kaynak README yoksa `ValueError`. |
| `output_format` | `str` | `"text"` | İnceleme çıktı biçimi. Desteklenen değerler: `"text"`, `"github"`, ve `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Uyarıları hatalara ek olarak başarısızlık say. |
| `debug` | `bool` | `False` | Hata ayıklama günlüklerini etkinleştir. |
| `save_logs` | `bool` | `False` | DEBUG düzeyindeki günlük dosyalarını kök dizindeki `logs/` dizininin altına kaydeder. |

Şunlardan hiçbiri `markdown`, `notebook`, veya `images` ayarlanmamışsa API, uygulanabildiği yerlerde Markdown'ı, not defterlerini ve görsel bağlantısı başvurularını inceler. İnceleme bir LLM sağlayıcısını çağırmaz ve API anahtarı gerektirmez.

JSON inceleme çıktısı `co-op.translation.verification.v1`kullanır. Şunları bildirir:
çözümlenmiş kaynak dosyaları ve dilleri, durum ve sorun sayıları,
kaynak güncelliği, Markdown yapısı, görünürdeki bütünlük, korunan
değişmez değerler ve bağlantılar için boole değerleri; ardından yapılandırılmış sorun kayıtları gelir. Eksik blok,
yinelenen blok ve çevrilmemiş gibi görünen düzyazı tespiti belirleyici
sezgiseller kullanır. Bu denetimler olası hasarları veya eksiklikleri işaretler;
dilbilgisi doğruluğunu ya da üslup kalitesini ölçmez.

## Yapılandırma Gereksinimleri

Sağlayıcı kullanan çeviri API'leri çeviri yapmadan önce sağlayıcı yapılandırması gerektirir:

- Markdown ve not defteri çevirisi için bir LLM sağlayıcısı gerekir. Azure OpenAI, OpenAI veya Anthropic'i yapılandırın.
- Görsel çevirisi şu [yapılandırılmış görsel sağlayıcısını](configuration.md#azure-ai-vision).
- `run_translation` proje çevirisi başlamadan önce hafif bağlantı denetimleri gerçekleştirir.
- Aracı destekli `start_*_agent_translation` ve `finish_*_agent_translation` API'ler Co-op Translator LLM sağlayıcılarını çağırmaz. Hazırlanan parçaları barındırıcı uygulama veya MCP aracısı çevirir.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, ve `run_review` belirleyicidir ve sağlayıcı kimlik bilgileri gerektirmez.

Gerekli Azure OpenAI değişkenleri:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Gerekli OpenAI değişkenleri:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Gerekli Anthropic değişkenleri:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` ve `ANTHROPIC_MAX_TOKENS` isteğe bağlıdır. Co-op Translator 0.22.0 sürümünden itibaren Microsoft Agent Framework, tüm sağlayıcılar için varsayılan model istemcisidir. Semantic Kernel geçici olarak yine de `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`ile seçilebilir; ancak bu, kullanımdan kaldırma uyarısı oluşturur. Aşamalı kaldırma planı için bkz. [yapılandırma](configuration.md#model-client-backend) .

Görsellerde varsayılan olarak [Azure OpenAI üzerinde GPT-6.1 Terra](azure-ai-setup.md#translate-images-with-azure-openai)kullanılır. Bunun yerine ayrı OCR kullanmak için Document Intelligence Read'i aşağıdaki gibi yapılandırın.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` deterministiktir ve LLM veya Azure AI Vision yapılandırması gerektirmez.

## Davranış Notları

- İçerik çevirisi API'leri, çeviriyi proje yolu yeniden yazımından ayrı tutar. Şunu çağırın `rewrite_markdown_paths` veya `rewrite_notebook_paths` çevrilmiş içerikteki proje göreli bağlantıların hedef konuma göre ayarlanması gerektiğinde açıkça.
- Proje düzenleme API'leri; dosya keşfi, yazma, yol yeniden yazımı, meta veriler, temizleme ve isteğe bağlı sorumluluk reddi bildirimleri dahil olmak üzere içerik çevirisine proje davranışlarını ekler.
- `run_translation` CLI tarafından kullanılan Rich destekli aynı raporlayıcı aracılığıyla ilerleme ve tahmin özetlerini yazdırır. Etkileşimsiz çıktı, düz metne geri döner.
- `dry_run=True` Sanal README güncellemelerini kullanarak tahminler hesaplar, ancak README'yi veya çeviri dosyalarını yazmaz.
- `groups` sıralı olarak işlenir. İş başlamadan önce tek bir toplam tahmin yazdırılır.
- Görsel çevirisi seçildiğinde, eksik Vision yapılandırması çeviri başlamadan önce hata oluşturur.
- Mevcut takma ad tabanlı dil klasörleri algılanır ve çalıştırma sırasında standart dil klasörü adlarına taşınabilir.
- `run_review` çevrilmiş dosyaların eksik olması, çeviri meta verilerinin eksik veya güncel olmaması, bozuk Markdown önbilgisi/kod çitleri ve çevrilmiş notebook JSON'unun geçersiz olması durumlarında başarısız olur.
- `run_review` eksik yerel Markdown ve görsel bağlantı hedeflerini varsayılan olarak uyarı şeklinde bildirir.

## Dahili Çağrı Yolu

API, CLI tarafından kullanılan aynı temel uygulamaya devreder:

Çeviri:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, veya `translate_image_content` bellek içi çeviri için.
2. `co_op_translator.api.translation.rewrite_markdown_paths` veya `rewrite_notebook_paths` açık yol son işleme için.
3. `co_op_translator.api.translation.run_translation` tam proje düzenlemesi için.
4. `co_op_translator.config.Config`, `LLMConfig`, ve `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Markdown, notebook ve görseller için odaklanmış proje çevirisi mixin'leri.
8. altındaki Markdown, notebook, metin ve görsel çevirmenleri `co_op_translator.core`.

İnceleme:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. altındaki deterministik denetimler `co_op_translator.review.checks`

Aşağıdaki sınıflar bakım yapanlar için yararlıdır ancak paket düzeyindeki kararlı API'nin dışa aktarılan parçaları değildir.

| Sınıf | Modül | Sorumluluk |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Proje düzeyindeki çeviriyi, dizin yönetimini, dil başına meta veri normalleştirmesini ve Markdown, notebook ve görsel çevirmenlerine devretmeyi koordine eder. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Markdown, notebook ve görseller için eşzamansız dosya işleme, eski çeviri tespiti ve çeviri meta verisi güncellemelerini gerçekleştirir. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Markdown dosyalarının okunmasını, içerik çevirisini, yol yeniden yazımını, meta verileri, sorumluluk reddi bildirimlerini ve yazma işlemlerini düzenler. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Notebook dosyalarının okunmasını, Markdown hücrelerinin çevirisini, yol yeniden yazımını, meta verileri, sorumluluk reddi bildirimlerini ve yazma işlemlerini düzenler. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Kaynak görsellerin keşfini, görsel çevirisini, çıktı yollarını, meta verileri ve yazma işlemlerini düzenler. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Çevrilmiş Markdown çiftlerini bulur, çeviri kalitesini değerlendirir ve düşük güvenli onarım iş akışları için güven puanı meta verilerini okur. |
| `ReviewRunner` | `co_op_translator.review.runner` | Kaynak dosyalar, hedef diller ve yapılandırılmış çeviri kökleri genelinde deterministik inceleme denetimlerini koordine eder. |
| `ReviewTarget` | `co_op_translator.review.targets` | Bir kaynak kökünü ve bu kök için incelenen çeviri çıktı dizinini tanımlar. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Eski takma ad dil klasörlerini algılar ve standart BCP 47 klasörlerine geçiş planları hazırlar. |
| `Config` | `co_op_translator.config.base_config` | yükler `.env` dosyalarını ve gerekli LLM ile isteğe bağlı Vision sağlayıcılarının yapılandırılıp yapılandırılmadığını denetler. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Azure OpenAI, OpenAI veya Anthropic'i otomatik algılar, gerekli ortam değişkenlerini doğrular ve sağlayıcı bağlantı denetimlerini çalıştırır. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Seçili görsel sağlayıcısını algılar ve görsel çevirisi için bağlantı denetimlerini çalıştırır. |