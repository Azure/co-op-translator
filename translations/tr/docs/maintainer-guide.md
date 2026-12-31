# Bakım Sorumlusu Kılavuzu

Bu sayfada API, CLI ve dokümantasyon sitesinin nasıl birbirine bağlandığı özetlenmektedir.

## Genel API sınırı

Kararlı Python API'si şu konumdan dışa aktarılır:

```python
co_op_translator.api
```

Genel API; içerik çevirisi yardımcıları, yol yeniden yazma yardımcıları, proje düzenleme ve inceleme işlevlerinden oluşur:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` barındırılan entegrasyonlar için kalıcılık sınırıdır.
Oluşturulan adayları kabul edilmiş temel sürümlerden ayrı tutmalıdır; böylece
birleştirilmemiş bir çeviri doğruluk kaynağı hâline gelemez.

Yeni genel API'ler eklerken şunları güncelleyin:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- şu konumda bulunan ilgili API testlerini: `tests/co_op_translator/`örneğin `test_api.py` veya `test_review_api.py`

Daha düşük düzeyli `core` modülleri, proje bunları doğrudan desteklemeyi amaçlamadıkça kararlı API olarak belgelemekten kaçının.

## CLI giriş noktaları

Paket şu Poetry betiklerini tanımlar:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` betik adına göre yönlendirir:

- `translate` çağırır `co_op_translator.cli.translate.translate_command`
- `evaluate` çağırır `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` çağırır `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` çağırır `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` atlayıp `__main__.py` çağırır `co_op_translator.mcp.server:main` doğrudan.

CLI seçenekleri eklerken veya değiştirirken şunları güncelleyin:

- ilgili `src/co_op_translator/cli/*.py` komut
- `docs/cli.md`
- davranış değişirse CLI ile ilgili testler

## MCP sunucusu

MCP sunucusu şu konumda uygulanmıştır:

```python
co_op_translator.mcp.server
```

Sunucu, daha düşük düzeyli modülleri çağırmak yerine özellikle genel Python API'sini sarmalar. `core` Bu sınırı koruyun; böylece MCP istemcileri, Python çağıranları ve CLI aynı davranışı paylaşır.

MCP araçları eklerken veya değiştirirken şunları güncelleyin:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` genel API yüzeyi değişirse

Depo çeviri araçları MCP üzerinden model tarafından çağrılabilir ve çok sayıda dosyaya yazabilir. Varsayılan olarak `dry_run=True` kullanın ve proje çevirisini kuru çalıştırma dışında gerçekleştirmeden önce `confirm_write=True` zorunlu tutun.

## Çeviri akışı

Üst düzey proje çevirisi akışı şöyledir:

1. CLI bağımsız değişkenlerini veya API parametrelerini ayrıştırın.
2. LLM yapılandırmasını şu araçla doğrulayın: `LLMConfig`.
3. Görsel çevirisi seçilmişse yapılandırılmış görsel sağlayıcısını doğrulayın.
4. Dil kodlarını standartlaştırın.
5. Eski dil klasörü diğer adlarını tespit edin.
6. Çeviri hacmini tahmin edin.
7. README dil//kurs bölümlerini gerektiğinde güncelleyin.
8. Proje çevirisini şuna devredin: `ProjectTranslator`.
9. `ProjectTranslator` dosya işlemeyi şuna devreder: `TranslationManager`.

`TranslationManager` odaklanmış dosya türü mixin'lerinden oluşur:

- `ProjectMarkdownTranslationMixin` Markdown dosyalarının okunmasını, içerik çevirisini, yol yeniden yazmayı, meta verileri, sorumluluk reddi bildirimlerini ve yazma işlemlerini yönetir.
- `ProjectNotebookTranslationMixin` Not defteri dosyalarının okunmasını, Markdown hücrelerinin çevrilmesini, yol yeniden yazmayı, meta verileri, sorumluluk reddi bildirimlerini ve yazma işlemlerini yönetir.
- `ProjectImageTranslationMixin` görsellerin bulunmasını, metin çıkarımını/ve çeviriyi, oluşturulan görsellerin yazılmasını ve meta verileri yönetir.

Daha düşük düzeyli içerik API'leri proje iş akışını atlar:

1. `translate_markdown_content` ve `translate_notebook_content` yalnızca bellekteki içeriği çevirir.
2. `translate_image_content` tek bir görseldeki metni çevirir ve oluşturulmuş bir görsel nesnesi döndürür.
3. `rewrite_markdown_paths` ve `rewrite_notebook_paths` açıkça son işleme yardımcılarıdır. Çeviri yapmaz ve projeye yazmazlar.

## İnceleme akışı

Belirleyici inceleme akışı şöyledir:

1. CLI bağımsız değişkenlerini veya API parametrelerini ayrıştırın.
2. İstenen dil kodlarını standartlaştırın.
3. Şunlardan bir veya daha fazla inceleme hedefi oluşturun `root_dir`, `root_dirs`, ya da `groups`.
4. İsteğe bağlı olarak kaynak dosyaları şununla sınırlayın: `--changed-from`.
5. Yapı, çevirilerin güncelliği, Markdown bütünlüğü ve yerel bağlantı/ve görsel yolları için belirleyici denetimleri çalıştırın.
6. Metin çıktısı veya GitHub biçimli Markdown yazdırın.
7. İnceleme hataları bulunursa başarısızlıkla çıkın.

İnceleme akışı API anahtarı gerektirmez ve yerel denetimler ya da isteğe bağlı tüketici CI'si için kullanılabilir. Bu depo, her çekme isteğinde otomatik olarak `co-op-review` çalıştırılmaz.

## Sabitlenmiş bağımlılıkları güncelleme

Şu dosyadaki bir bağımlılığı değiştirdikten sonra `pyproject.toml`, şunu çalıştırın `poetry lock` ve her iki dışa aktarımı da şununla yeniden oluşturun `poetry-plugin-export`. SHA-256 karmalarını koruyun.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Şunları koruyun: `az-ai-healthcheck[vision]` ve `pyjwt[crypto]` içinde `requirements.txt` dışa aktarıcı ek adları atlıyorsa. Şunu çalıştırın: `python -m pytest tests/test_dependency_manifests.py` sürümleri, karmaları ve ek bağımlılıkları kilit dosyasıyla karşılaştırıp denetlemek için.

Derleme, dokümantasyon ve Poetry önyükleme ortamlarının ayrı `requirements-*.in` dosyaları vardır. Bunlardan birini yenilemek için ilgili dosyanın başlığındaki komutu `.txt` ile çalıştırın. Bulanıklaştırma işi, Python 3.12 için Linux x86-64 wheel'ini şu konumda kullanır: `--upgrade`. `requirements-fuzz.txt`.

## Dokümantasyon sitesi

Dokümantasyon sitesi şu dosyayla yapılandırılır:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

şu `docs/` dizini, dokümantasyonun kanonik kaynağıdır. Proje kasıtlı olarak başka bir yayımlanmış dokümantasyon yüzeyi oluşturmadıkça bu dizinin dışında son kullanıcılar için yeni kılavuzlar eklemeyin.

Yerel olarak derleyin:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Yerel olarak önizleyin:

```bash
python -m mkdocs serve
```

Oluşturulan site şuraya yazılır: `site/`, bu dizin git tarafından yok sayılır.

## GitHub Pages iş akışı

`.github/workflows/docs.yml` çekme isteklerinde siteyi derler ve şu dala yapılan gönderimlerde yayımlar: `main`.

İş akışı şunları yükler:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Dokümantasyon iş akışı yalnızca dokümantasyon araç zincirini yükler. `mkdocs.yml` şurayı `mkdocstrings` gösterir `src/` ; böylece genel API sayfaları, çalışma zamanı bağımlılıklarının tümü yüklenmeden kaynak ağacından oluşturulabilir. Gelecekte API belgeleri, derleme sırasında isteğe bağlı çalışma zamanı sağlayıcılarının içe aktarılmasını gerektirirse hem `.github/workflows/docs.yml` hem de bu kılavuzu birlikte güncelleyin.

## Dokümantasyon kalite ölçütleri

Dokümantasyon değişikliklerini birleştirmeden önce şunları çalıştırın:

```bash
python -m mkdocs build --strict
git diff --check
```

Bozuk bağlantıların, geçersiz gezinme girdilerinin ve API oluşturma sorunlarının erken saptanması için katı derlemeler kullanın.