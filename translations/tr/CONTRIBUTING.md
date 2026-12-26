# Co-op Translator'a katkıda bulunma

## İlk katkınız: kodlama gerekmez

Bir dil biliyor ve çeviriyle ilgili bir sorun mu fark ettiniz? Python yüklemeden, API yapılandırmadan veya istem yazmadan yardımcı olabilirsiniz.

Bir [çeviri geri bildirimi raporu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml) açın ve şunları paylaşın:

1. Hangi dili inceliyorsunuz?
2. Sorunu nerede buldunuz? Belge bağlantısını ve bölümü ekleyin.
3. Kaynak metinde ve mevcut çeviride ne yazıyor?
4. Neyi, neden değiştirmek isterdiniz? Emin değilseniz, neyin kafa karıştırıcı olduğunu açıklayın.

Başka birinin önerisini de inceleyebilirsiniz: anlamı koruyup korumadığını açıklayın, bağlam sağlayın ve bölgesel ya da terminolojik farklılıklardan bahsedin. Başlamak için küçük bir örnek yeterlidir. Herkese açık alıntılar kullanın; kimlik bilgilerini veya özel belgeleri eklemeyin.

Bir kursa özgü ifade düzeltmesi için o kursun katkı sürecini kullanın. Tekrarlanan çeviri davranışlarını, bozuk yapıyı veya yeniden kullanılabilir bir dil kuralını bildirmek için, tartışmanın tamamını kopyalamak yerine sorunu burada bildirin ve ilgili kurs sorununa bağlantı verin. Emin değilseniz bunu belirtin; bakım sorumluları kapsamı belirlemenize yardımcı olabilir.

Şuraya bakın: [Dil iyileştirmelerine katkıda bulunma](docs/language-contributions.md) Japonca topluluk raporu ve mevcut dil kuralı örneği için. Kod değişikliği göndermeseniz bile örnekleri bildirmek ve incelemek değerli katkılardır. Bakım sorumluları, ortaya çıkan düzeltmeleri açıklarken bildirimde bulunanlara ve inceleyenlere teşekkür etmelidir.

## Çekme isteği sözleşmesi

Bu proje katkıları ve önerileri memnuniyetle karşılar. Katkıların çoğu, aşağıdaki belgeyi kabul etmenizi gerektirir:
Katkıda Bulunan Lisans Sözleşmesi (CLA) bu sözleşmede, katkınızı kullanma hakkına sahip olduğunuzu ve bu hakkı bize gerçekten verdiğinizi beyan edersiniz. Ayrıntılar için şu adresi ziyaret edin:
katkınızı kullanma hakları. Ayrıntılar için şu adresi ziyaret edin: https://cla.opensource.microsoft.com.

Bir çekme isteği gönderdiğinizde, bir CLA botu, aşağıdakileri sağlamanız gerekip gerekmediğini otomatik olarak belirler:
bir CLA sunar ve PR'yi uygun şekilde işaretler (ör. durum denetimi, yorum). Botun sağladığı
talimatları uygulamanız yeterlidir. CLA'mızı kullanan tüm depolar için bunu yalnızca bir kez yapmanız gerekir.

## Geliştirme ortamını kurma

Bu proje için geliştirme ortamını kurarken bağımlılıkları yönetmek üzere Poetry kullanmanızı öneririz. Proje bağımlılıklarını yönetmek için `pyproject.toml` kullanıyoruz; dolayısıyla bağımlılıkları yüklemek için Poetry kullanmalısınız.

### Sanal ortam oluşturma

#### pip kullanarak

```bash
python -m venv .venv
```

#### Poetry kullanarak

Bağımlılıklar yüklenirken Poetry, projenin sanal ortamını oluşturur ve yönetir:

```bash
poetry install
```

### Sanal ortamı etkinleştirme

#### Hem pip hem de Poetry için

- Windows:

    ```bash
    .venv\Scripts\activate.bat
    ```

- Mac/Linux:

    ```bash
    source .venv/bin/activate
    ```

#### Poetry kullanarak

```bash
poetry shell
```

### Paketi ve gerekli paketleri yükleme

#### Poetry kullanarak (pyproject.toml dosyasından)

```bash
poetry install
```

### Elle test etme

Bir PR göndermeden önce, çeviri işlevselliğini gerçek belgelerle test etmek önemlidir:

1. Kök dizinde bir test dizini oluşturun:
    ```bash
    mkdir test_docs
    ```

2. Çevirmek istediğiniz bazı Markdown belgelerini ve görselleri test dizinine kopyalayın. Örneğin:
    ```bash
    cp /path/to/your/docs/*.md test_docs/
    cp /path/to/your/images/*.png test_docs/
    ```

3. Paketi yerel olarak yükleyin:
    ```bash
    pip install -e .
    ```

4. Co-op Translator'ı test belgelerinizde çalıştırın:
    ```bash
    python -m co_op_translator --language-codes ko --root-dir test_docs
    ```

5. Çevrilen dosyaları `test_docs/translations` ve `test_docs/translated_images` konumlarında kontrol ederek şunları doğrulayın:
   - Çeviri kalitesi
   - Meta veri yorumlarının doğru olması
   - Orijinal Markdown yapısının korunması
   - Bağlantıların ve görsellerin düzgün çalışması

Bu elle yapılan test, değişikliklerinizin gerçek kullanım senaryolarında iyi çalışmasını sağlamaya yardımcı olur.

### Ortam değişkenleri

1. Kök dizinde bir `.env` dosyası oluşturun ve sağlanan `.env.template` dosyasını kopyalayın.
1. Ortam değişkenlerini verilen yönergeleri izleyerek doldurun.

> [!TIP]
>
> ### Geliştirme ortamı için ek seçenekler
>
> Projeyi yerel olarak çalıştırmanın yanı sıra alternatif bir geliştirme ortamı kurmak için GitHub Codespaces veya VS Code Dev Containers da kullanabilirsiniz.
>
> #### GitHub Codespaces
>
> Bu örnekleri GitHub Codespaces kullanarak sanal ortamda çalıştırabilirsiniz; ek ayar veya kurulum gerekmez.
>
> Düğme, tarayıcınızda web tabanlı bir VS Code örneği açar:
>
> 1. Şablonu açın (bu işlem birkaç dakika sürebilir):
>
>     [![GitHub Codespaces'te aç](https://github.com/codespaces/badge.svg)](https://codespaces.new/azure/co-op-translator)
>
> #### VS Code Dev Containers kullanarak yerel olarak çalıştırma
>
> ⚠️ Bu seçenek yalnızca Docker Desktop'a en az 16 GB RAM ayrılmışsa çalışır. 16 GB'tan az RAM'iniz varsa, [GitHub Codespaces seçeneğini](#github-codespaces) veya [yerel olarak kurmayı](#development-environment-setup).
>
> deneyebilirsiniz. İlgili bir diğer seçenek de projeyi yerel VS Code'unuzda açan VS Code Dev Containers'tır. Bunun için şu uzantıyı kullanır: [Dev Containers uzantısı](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers):
>
> 1. Docker Desktop'ı başlatın (henüz yüklemediyseniz yükleyin)
> 2. Projeyi açın:
>
>    [![Dev Containers'ta aç](https://img.shields.io/static/v1?style=for-the-badge&label=Dev%20Containers&message=Open&color=blue&logo=visualstudiocode)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/azure/co-op-translator)


### Kod stili

Proje genelinde tutarlı bir kod stili sağlamak için Python kod biçimlendiricisi olarak [Black](https://github.com/psf/black) kullanıyoruz. Black, Python kodunu Black kod stiline uygun olacak şekilde otomatik olarak yeniden biçimlendiren, tavizsiz bir kod biçimlendiricisidir.

gibi paketi yeniden dışa aktaran modüllerde `__init__.py`, joker karakterli içe aktarmalar yerine açık içe aktarmaları ve açık bir `__all__` listesini tercih edin.

#### Yapılandırma

Black yapılandırması şu dosyada belirtilmiştir: `pyproject.toml`:

```toml
[tool.black]
line-length = 88
target-version = ['py311']
include = '\.pyi?$'
```

#### Black'i yükleme

Black'i Poetry (önerilen yöntem) veya pip kullanarak yükleyebilirsiniz:

##### Poetry kullanarak

Geliştirme ortamını kurduğunuzda Black otomatik olarak yüklenir:
```bash
poetry install
```

##### pip kullanarak

pip kullanıyorsanız Black'i doğrudan yükleyebilirsiniz:
```bash
pip install black
```

#### Black'i kullanma

##### Poetry ile

1. Projede bulunan tüm Python dosyalarını biçimlendirin:
    ```bash
    poetry run black .
    ```

2. Belirli bir dosyayı veya dizini biçimlendirin:
    ```bash
    poetry run black path/to/file_or_directory
    ```

##### pip ile

1. Projede bulunan tüm Python dosyalarını biçimlendirin:
    ```bash
    black .
    ```

2. Belirli bir dosyayı veya dizini biçimlendirin:
    ```bash
    black path/to/file_or_directory
    ```

> [!TIP]
> Düzenleyicinizi, kaydederken kodu Black ile otomatik olarak biçimlendirecek şekilde ayarlamanızı öneririz. Çoğu modern düzenleyici bunu uzantılar veya eklentiler aracılığıyla destekler.

## Co-op Translator'ı çalıştırma

Ortamınızda Co-op Translator'ı Poetry kullanarak çalıştırmak için şu adımları izleyin:

1. Çeviri testlerini yapmak istediğiniz dizine gidin veya test amacıyla geçici bir klasör oluşturun.

2. Aşağıdaki komutu çalıştırın. Şunu, çeviri yapmak istediğiniz dilin koduyla değiştirin: `-l ko` çevirmek istediğiniz dil koduyla değiştirin. Şu `-d` bayrağı hata ayıklama modunu belirtir.

    ```bash
    poetry run co-op-translator translate -l ko -d
    ```

> [!NOTE]
> Poetry ortamınızın etkin olduğundan emin olun (poetry shell) komutu çalıştırmadan önce.

## Yeni bir dil eklemeye katkıda bulunma

Yeni diller için destek ekleyen katkıları memnuniyetle karşılıyoruz. Sorunsuz bir inceleme süreci için lütfen PR açmadan önce aşağıdaki adımları tamamlayın.

1. Dili yazı tipi eşlemesine ekleyin
   - Düzenleyin: `src/co_op_translator/fonts/font_language_mappings.yml`
   - Şu bilgileri içeren bir girdi ekleyin:
     - `code`: ISO benzeri dil kodu (ör. `vi`)
     - `name`: Kullanıcı dostu görünen ad
     - `font`: Şurada sağlanan bir yazı tipi `src/co_op_translator/fonts/` ve yazı sistemini destekleyen
     - `rtl`: `true` sağdan sola yazılıyorsa; aksi durumda `false`

2. Gerekli yazı tipi dosyalarını ekleyin (gerekirse)
   - Yeni bir yazı tipi gerekiyorsa açık kaynak dağıtımı için lisans uyumluluğunu doğrulayın
   - Yazı tipi dosyasını şuraya ekleyin: `src/co_op_translator/fonts/`

3. Yerel doğrulama
   - Küçük bir örnek üzerinde çevirileri çalıştırın (uygun olduğunda Markdown, görseller ve not defterleriyle)
   - Yazı tipleri ve varsa RTL düzeni de dahil olmak üzere çıktının doğru görüntülendiğini doğrulayın

4. Belgeleri güncelleyin
   - Dilin şu yerde göründüğünden emin olun: `docs/supported-languages.md`
   - dosyasında değişiklik yapılması `docs/readme-languages-template.md` gerekmez; bu dosya desteklenen diller listesinden oluşturulur

5. Bir PR açın
   - Eklenen dili ve varsa yazı tipiyle ilgili/lisanslama hususlarını açıklayın
   - Mümkünse görüntülenen çıktıların ekran görüntülerini ekleyin

Örnek YAML girdisi:

```yaml
new_lang(code):
  name: "New Language"
  font: "NotoSans-Medium.ttf"
  rtl: false
```

### Yeni dili test edin

Yeni dili aşağıdaki komutu çalıştırarak test edebilirsiniz:

```bash
# Create and activate a virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
# Install the development package
pip install -e .
# Run the translation
translate -l "new_lang"
```

## Bakım sorumluları

### Commit mesajı ve birleştirme stratejisi

Projemizin commit geçmişinde tutarlılık ve açıklık sağlamak için belirli bir commit mesajı biçimi kullanıyoruz **son commit mesajı için** şu strateji kullanıldığında: **Squash and Merge** .

Bir çekme isteği (PR) birleştirildiğinde, tek tek commit'ler tek bir commit altında birleştirilir. Temiz ve tutarlı bir geçmiş sağlamak için son commit mesajı aşağıdaki biçime uymalıdır.

#### Commit mesajı biçimi (squash and merge için)

Commit mesajlarında şu biçimi kullanıyoruz:

```bash
<type>: <description> (#<PR number>)
```

- **tür**: Commit kategorisini belirtir. Şu türleri kullanıyoruz:
  - `Docs`: Belge güncellemeleri için.
  - `Build`: Yapı sistemi veya bağımlılıklarla ilgili değişiklikler için; yapılandırma dosyaları, CI iş akışları veya Dockerfile güncellemeleri buna dahildir.
  - `Core`: Projenin temel işlevselliği veya özelliklerinde yapılan değişiklikler için; özellikle `src/co_op_translator/core` dizinindeki dosyaları içerenler.

- **açıklama**: Değişikliğin kısa bir özeti.
- **PR numarası**: Commit ile ilişkili çekme isteğinin numarası.

**Örnekler**:

- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

> [!NOTE]
> Şu anda **`Docs`**, **`Core`**, ve **`Build`** önekleri, değiştirilen kaynak koda uygulanan etiketlere göre PR başlıklarına otomatik olarak eklenir. Doğru etiket uygulandığı sürece genellikle PR başlığını elle güncellemeniz gerekmez. Yalnızca her şeyin doğru olduğunu ve önekin uygun şekilde oluşturulduğunu doğrulamanız yeterlidir.

#### Birleştirme stratejisi

Varsayılan çekme isteği birleştirme stratejimiz olarak **Squash and Merge** kullanıyoruz. Bu strateji, tek tek commit'ler biçime uymasa bile commit mesajlarının belirlediğimiz biçime uymasını sağlar.

**Nedenleri**:

- Temiz ve doğrusal bir proje geçmişi.
- Commit mesajlarında tutarlılık.
- Küçük commit'lerden kaynaklanan gürültünün azaltılması (ör. "yazım hatasını düzelt").

Birleştirirken son commit mesajının yukarıda açıklanan commit mesajı biçimine uyduğundan emin olun.

**Squash and Merge örneği**
Bir PR'de aşağıdaki commit'ler varsa:

- `fix typo`
- `update README`
- `adjust formatting`

Bunlar şu commit altında birleştirilmelidir:
`Docs: Improve documentation clarity and formatting (#65)`

### Sürüm yayımlama süreci

Bu bölümde, bakım sorumlularının Co-op Translator'ın yeni bir sürümünü yayımlaması için en basit yöntem açıklanmaktadır.

#### 1. Sürümü şu dosyada artırın: `pyproject.toml`

1. Sonraki sürüm numarasına karar verin (anlamsal sürüm oluşturma kurallarını izliyoruz: `MAJOR.MINOR.PATCH`).
2. Düzenleyin: `pyproject.toml` ve `version` altındaki `[tool.poetry]`.
3. Yalnızca sürümü değiştiren özel bir çekme isteği açın (ve varsa otomatik olarak güncellenen kilit/meta veri dosyalarını).
4. İncelemeden sonra **Squash and Merge** kullanın ve son commit mesajının yukarıda açıklanan biçime uyduğundan emin olun.

#### 2. GitHub Release oluşturun

Bu depodan ilk güvenilir yayımlamadan önce, GitHub Actions iş akışının GitHub OIDC kimliğini PyPI yüklemesi için kullanabilmesi amacıyla proje için PyPI Trusted Publishing'i yapılandırın. Böylece yayımlama iş akışında depo kapsamlı API belirteçleri kullanma gereği ortadan kalkar.

1. GitHub depo sayfasına gidin ve şunu açın: **Releases** → **Yeni sürüm taslağı oluştur**.
2. Yeni bir etiket oluşturun (örneğin, `v0.13.0`) dalından `main` .
3. Sürüm başlığını aynı sürüm numarası olarak ayarlayın (örneğin, `v0.13.0`).
4. Şuna tıklayın: **Sürüm notları oluştur** değişiklik günlüğünü otomatik doldurmak için.
5. İsteğe bağlı olarak metni düzenleyin (örneğin, yeni desteklenen dilleri veya önemli değişiklikleri vurgulamak için).
6. Sürümü yayımlayın.
7. PyPI yayımlama iş akışının başarıyla tamamlandığını ve yeni paketin proje sayfasında göründüğünü doğrulayın.