# Küçük bir projeyi çevirin, düzenleyin ve gözden geçirin

İki kısa Markdown dosyası ve bir hedef dille başlayın. Çevirilerin nereye yazıldığını, kaynak değiştiğinde ne olduğunu ve sonucu nasıl kontrol edeceğinizi göreceksiniz.

## Kaydedilen sonuçlar

Örnek, 19 Eylül 2026 tarihinde Co-op Translator 0.21.0 ve Azure OpenAI ile çalıştırıldı (`gpt-5-mini`). Değiştirilmemiş CLI komutları, Click'in `CliRunner` yöntemiyle, oluşturulmuş wheel ve mevcut Python bağımlılıkları kullanılarak çağrıldı.

| Adım | Sonuç |
| --- | --- |
| Önizleme | Çıkış kodu 0; model çevirisi istenmedi |
| İlk çeviri | Çıkış kodu 0; 27,36 saniye |
| İlk inceleme | Çıkış kodu 0 |
| README'yi düzenleme ve inceleme | Çıkış kodu 1; güncelliğini yitirmiş çeviri algılandı |
| Çeviriyi güncelleme | Çıkış kodu 0; 22,17 saniye |
| Güncelleme sonrası inceleme | Çıkış kodu 0; hata veya uyarı yok |
| Değiştirilmemiş kılavuz | README güncellemesinden önceki ve sonraki baytlar aynı |
| Yeniden çalıştırma | Tüm çeviri dosyalarının özetleri aynı; çıkış kodu 0 |

Bunlar tek tek çalıştırmalardan elde edilen ölçümlerdir; performans garantisi değildir. Kurulum süresi hesaba katılmamıştır ve sağlayıcı ücretleri ölçülmemiştir. Değişiklik olmayan bir çalıştırma yine de sağlayıcı durum denetimi yapabilir.

Şunları inceleyin: [ilk çeviri](../../../docs/assets/demo/before.txt), [güncellenmiş çeviri](../../../docs/assets/demo/after.txt), [çevirinin tamamındaki farklar](../../../docs/assets/demo/update.diff), [güncelliğini yitirmiş inceleme](../../../docs/assets/demo/review-stale.txt), [son inceleme](../../../docs/assets/demo/review-after.txt), ve [çalıştırma ayrıntıları](../../../docs/assets/demo/results.json). Tam dosyanın çevirisi başka ifadeleri de değiştirebilir; alınan fark çıktısı bunu gösteriyor. Her iki metin çıktısında da oluşturulan sorumluluk reddi metni korunuyor.

İnsan incelemesi hâlâ önemlidir: alınan güncellemede `[사용 가이드](guide.md)을`kullanılmış; Korece dilbilgisel parçacık `[사용 가이드](guide.md)를`olmalıdır. Metin çıktıları, düzenlenmiş bir çeviriyi model çıktısıymış gibi sunmak yerine bu çıktıyı olduğu gibi korur. Bu ifade sorununa rağmen yapısal inceleme başarılıdır.

## 1. Küçük bir klasör hazırlayın

Python 3.11–3.14 ve [sanal ortam kurulumunu](configuration.md#local-runtime-setup)kullanın. Aşağıdaki sürüm sabitlemesi, kaydedilen 0.21.0 örneğini yeniden üretir; yeni bir proje için önerilen sürüm değildir. Yeni bir kurulum için yapılandırma kılavuzunu izleyin. [Aracı iş akışları](agents.md) 0.22.0 veya sonraki bir sürümü gerektirir.

Bu örneği yeniden üretmek için kaydedilen sürümü yükleyin:

```bash
python -m pip install co-op-translator==0.21.0
mkdir translation-demo
cd translation-demo
git init
```

İndirin: [README.txt](../../../docs/assets/demo/README.txt) ve [guide.txt](../../../docs/assets/demo/guide.txt) bu klasöre, adlarını sırasıyla `README.md` ve `guide.md`olarak kaydederek. Bunlar kurmaca, küçük proje belgeleridir; herhangi bir uygulama yüklemek gerekmez.

README bir kod bloğu ve şu dosyaya bağlantı içerir: `guide.md`. Son cümlesi şöyledir:

```text
Notes are saved locally.
```

Bu klasörde yalnızca bu iki kaynak belgeyi tutun. Aşağıdaki tüm komutları `translation-demo` içinde çalıştırın; komutlar Bash ve PowerShell'de çalışır.

## 2. Kimlik bilgisi kullanmadan önizleyin

```bash
translate -l "ko" -md --dry-run
```

Önizleme, bir model çağırmadan veya çeviri yazmadan çeviri işini tahmin eder. Belirteç tahminleri, fatura tutarı değildir. İlk çalıştırma, her iki Markdown dosyasını da yeni iş olarak tanımlamalıdır.

## 3. Bir sağlayıcı seçip çeviri yapın

Sağlayıcılardan birini [yapılandırma kılavuzunu](configuration.md)kullanarak yapılandırın: Azure OpenAI, OpenAI veya Anthropic. OpenAI ve Anthropic ile metin çevirisi yapmak için Azure hesabı gerekmez. Bu örnekte görüntü hizmetlerine ihtiyaç yoktur.

Yerel bir `.env` dosya kullanıyorsanız, `.env` bu klasördeki `.gitignore`dosyasına ekleyin. Çeviri çağrıları sağlayıcı hesabınızı kullanır ve ücretlendirmeye neden olabilir.

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Açın: `translations/ko/README.md` ve `translations/ko/guide.md`. Korece ifadeleri, kod bloğunu ve çevrilmiş README'den çevrilmiş kılavuza giden bağlantıyı kontrol edin. Çıktıdaki ifadeler modele göre değişir.

`co-op-review` güncelliği, yapıyı ve yerel bağlantıları denetler. Denetimin başarılı olması dilsel doğruluğu garanti etmez. Devam etmeden önce bildirilen hataları giderin.

Başarılı temel durumu Git ile kaydedin ((gerekirse önce Git kimliğinizi yapılandırın)):

```bash
git add README.md guide.md translations
git commit -m "Record initial Korean translation"
```

## 4. Kaynağı değiştirin

içinde `README.md`, yerine `Notes are saved locally.` şunu yazın:

```text
Notes are saved locally as Markdown files.
```

değiştirmeyin. Ardından şunu çalıştırın: `guide.md` aynı bırakın. Ardından çalıştırın:

```bash
co-op-review -l "ko"
translate -l "ko" -md --dry-run
```

İnceleme, README çevirisinin güncelliğini yitirdiğini bildirmeli ve başarısız çıkış koduyla sonlanmalıdır. Bu, beklenen ara durumdur. Önizleme, değiştirilen README için yapılacak iş olduğunu göstermelidir.

## 5. Güncelleyin ve farkları inceleyin

```bash
translate -l "ko" -md
git diff -- README.md translations/ko/README.md
git diff -- translations/ko/guide.md
co-op-review -l "ko"
```

Gerçek farkları inceleyin: varsayılan CLI, değiştirilen dosyayı yeniden çevirir; bu nedenle model aynı dosyadaki başka ifadeleri de değiştirebilir. Değiştirilmemiş kılavuzda fark olmamalıdır. İnceleme artık README'nin güncelliğini yitirdiğini bildirmemelidir; başka bulgular varsa onları görmezden gelmek yerine araştırın.

İnsanlar tarafından Markdown'da yapılan düzenlemelerin blok düzeyinde korunması, [Python API'sinde](api.md)isteğe bağlı bir çeviri durumu sağlayıcısı gerektirir. Bu CLI komutlarında bu özellik etkin değildir.

## 6. Değişiklik yapmadan yeniden çalıştırın

Güncellenmiş kaynağı ve çeviriyi commit edin:

```bash
git add README.md translations
git commit -m "Update Korean translation after source edit"
translate -l "ko" -md
git diff --exit-code -- translations
```

Çeviriler güncelse ve yapılandırma değişmediyse çevirmen dosyaları atlar. Son Git komutu hiçbir fark göstermemeli ve başarılı çıkış koduyla sonlanmalıdır.

## Sonraki adımlar

- [Yalnızca bir README'yi çevirin ve pull request açın](github-actions.md#your-first-readme-translation-pr).
- [CLI, Python API'si veya MCP'yi seçin](workflows.md).
- [Kod yazmadan bir çeviri sorununu bildirin](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml).