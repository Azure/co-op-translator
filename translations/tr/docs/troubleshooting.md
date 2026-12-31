# Sorun Giderme

Çeviri işlemi beklenmedik biçimde başarılı olduğunda, yapılandırma sırasında başarısız olduğunda veya incelenmesi gereken bir çıktı ürettiğinde bu sayfayı kullanın.

## Buradan Başlayın

1. Önce odaklanmış bir komut çalıştırın; örneğin `translate -l "ko" -md`.
2. Konsol hata ayıklama günlükleri için `-d` ekleyin.
3. Hata ayıklama günlüklerini `-s` altına kaydetmek için `<root-dir>/logs/`.
4. Çeviriden sonra güncelliği, yapıyı ve yerel bağlantıları denetlemek üzere `co-op-review` çalıştırın.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Yapılandırma Hataları

### Dil Modeli Sağlayıcısı Yok

Hata:

```text
No language model configuration found.
```

Düzeltme:

- Azure OpenAI, OpenAI veya Anthropic'i yapılandırın.
- Değişkenlerin komutun çalıştığı ortamda bulunduğunu doğrulayın.
- Yerel kullanım için bunları proje kökündeki `.env` dosyasına ekleyin.

Bkz. [Yapılandırma](configuration.md).

### Görüntü Analizi kullanım ömrü sonu uyarısı

Bu uyarı, görüntü çevirisinde Azure Vision Image Analysis 4.0 kullanıldığı anlamına gelir. Microsoft bu hizmeti 25 Eylül 2028'de kullanımdan kaldıracak. Mevcut çağrılar, kullanımdan kaldırılma tarihine kadar çalışmaya devam edebilir. [Bir alternatif seçin](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) yerel ortamınızda ve CI iş akışlarınızda.

### Görüntü sağlayıcısı kimlik bilgileri eksik

- Document Intelligence Read için `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` ve `AZURE_AI_SERVICE_ENDPOINT`.
- Varsayılan GPT-6.1 Terra sağlayıcısı için Azure OpenAI kimlik bilgilerini ve dağıtımını denetleyin. Dağıtım eksikse, yapılandırılmış kaynakta `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` olduğunu doğrulayın.
- Yalnızca metni çevirmek için `-md`, `-nb` veya her ikisini de kullanın.

### Geçersiz Anahtar veya Uç Nokta

Belirtiler arasında `401`, sansürlenmiş izin hataları veya uç nokta erişim hataları bulunabilir.

Düzeltme:

- Anahtarın, uç noktayla aynı Azure kaynağına ait olduğunu doğrulayın.
- kullanırken kaynağın seçilen görüntü sağlayıcısını desteklediğini doğrulayın. `-img`.
- Azure OpenAI dağıtım adının ve API sürümünün dağıtımınızla eşleştiğini doğrulayın.
- Hata ayıklama günlükleriyle çalıştırın: `translate -l "ko" -md -d -s`.

## Hiçbir Dosya Çevrilmedi

Yaygın nedenler:

- Seçilen bayraklar dosyalarınızla eşleşmiyor.
- Çevrilmiş dosyalar zaten mevcut.
- Kaynak dosyalar hariç tutulan dizinlerin altında bulunuyor.
- Komut yanlış proje kökünden çalıştırılıyor.

Denetlenecekler:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Komut proje kökünün dışında çalıştırıldığında `--root-dir` kullanın.

## Beklenmeyen Bağlantı Davranışı

Bağlantıların yeniden yazılması, seçilen içerik türlerine bağlıdır:

- `-nb` dahil edildiğinde: not defteri bağlantıları çevrilmiş not defterlerine yönlendirilebilir.
- `-nb` hariç tutulduğunda: not defteri bağlantıları kaynak not defterlerini göstermeye devam edebilir.
- `-img` dahil edildiğinde: görüntü bağlantıları çevrilmiş görüntülere yönlendirilebilir.
- `-img` hariç tutulduğunda: görüntü bağlantıları kaynak görüntüleri göstermeye devam edebilir.

Tüm dahili bağlantıların çevrilmiş çıktıları tercih etmesi gerektiğinde tam içerik çevirisi çalıştırın:

```bash
translate -l "ko" -md -nb -img
```

Çeviriden sonra bağlantıları gözden geçirin:

```bash
co-op-review -l "ko"
```

## Markdown Görüntüleme Sorunları

Çevrilmiş Markdown yanlış görüntüleniyorsa:

- Frontmatter'ın `---`.
- ile başlayıp bittiğini denetleyin.
- Kod bloğu ayırıcılarının sayısının kaynak ve çevrilmiş dosyalarda eşleştiğini denetleyin. `co-op-review` Yaygın yapı sorunlarını yakalamak için
- çalıştırın.

```bash
co-op-review -l "ko" --format github
```

## Çıktı bozulduysa ilgili dosyayı yeniden çevirin.

GitHub Actions Çalıştı ancak Pull Request Oluşturulmadı `peter-evans/create-pull-request` komut dalın taban daldan ileride olmadığını bildiriyorsa, iş akışında işlenecek dosya bulunamamıştır.

Olası nedenler:

- Çeviri işlemi herhangi bir değişiklik üretmedi.
- `.gitignore` not defterlerini veya çevrilmiş not defterlerini `translations/`, `translated_images/`hariç tutuyor.
- `add-paths` Oluşturulan çıktı dizinleriyle eşleşmiyor.
- Çeviri adımı erken sonlandı.

Düzeltmeler:

1. Oluşturulan dosyaların `translations/` veya `translated_images/`.
2. içinde bulunduğunu doğrulayın. `.gitignore` oluşturulan çıktıları yok saymadığını doğrulayın.
3. Eşleşen `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. kullanın.

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Geçici olarak çeviri komutuna hata ayıklama bayrakları ekleyin:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## İş akışı izinlerinin şunları içerdiğini doğrulayın:

Çeviri Kalitesi `evaluate` Makine çevirilerinin bir insan tarafından incelenmesi gerekebilir. Deneysel kalite puanlaması ve düşük güvenli sonuçları düzeltme iş akışları istediğinizde yalnızca

!!! uyarısını kullanın.
    `evaluate` kural tabanlı ve LLM tabanlı denetimler kullanabilir; puanlama modeli ve meta veri davranışı değişebilir. İş akışınız değişikliklere hazır değilse bunu zorunlu CI denetimlerine dahil etmeyin.

Belirleyici CI denetimleri için bunun yerine `co-op-review` kullanın.