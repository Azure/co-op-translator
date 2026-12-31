# Aracı eklentisini sürdürme

Eklenti şu konumda bulunur: `plugins/co-op-translator`. Depo pazaryeri şu konumdadır:
`.agents/plugins/marketplace.json`. Eklenti sürümleri,
Python paketinin sürümünden bağımsızdır; ilk beceri 0.22.0 sürümündeki herkese açık API'leri kullanır.

## Paketi oluşturma ve inceleme

Eklenti dosyalarını işledikten sonra, kök dizininde `plugin.json` bulunacak şekilde bir ZIP oluşturun:

```bash
git archive --format=zip --output=../co-op-translator-plugin-0.1.0.zip HEAD:plugins/co-op-translator
```

Arşivde beceri, referansları, arayüz meta verileri, simge ve
lisans bulunur. Tüm depo, kimlik bilgileri veya ortamlar dahil değildir.
Arşivi boş bir dizine çıkarın ve başvurulan tüm yolların
çıkarılan paketin içinde çözümlendiğini kontrol edin. Kök manifestini
[Agent Plugins şemasına göre doğrulayın](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json).

## Kurulumu ve görev seçimini ayrı ayrı doğrulayın

Önce istemcinin depo pazaryerindeki eklentiyi listelediğini doğrulayın.
Ardından eklentiyi bir test profiline yükleyip yeni bir oturum açın. Bir kullanıcının
genel eklenti ayarlarını yalnızca test yapmak için değiştirmeyin.

Ayrı bir profilde, gönderilmiş dalı uzak pazaryeri üzerinden de test edin.
Depoyu ve ref değerini incelemekte olduğunuz değerlerle değiştirin:

```bash
codex plugin marketplace add OWNER/REPO --ref BRANCH --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Yüklenen eklenti dosyalarını incelenen commit ile karşılaştırın. Yerel kurulum,
Git kaynağını veya seyrek yolları sınamaz.

Ürünün adını anmadan veya gizli ipuçları eklemeden aşağıdaki istekleri kullanın. Kaydedin:
istemci ve model sürümünü, etkin becerileri, isteği, seçilen beceriyi, araç çağrılarını
ve sonucu. Açık `$co-op-translator` çağrı yalnızca açık kullanımı sınar.
Manifesti okumak veya açıklamayı kontrol etmek, otomatik seçimi ölçmez.

Model destekli denemeden önce, küçük bir test dosyasını okumak ve Python ortamını
aynı korumalı alan politikası altında kontrol etmek için istemcinin komut arayüzünü kullanın. Bu
ön kontrol için model çağrısı gerekmez. Yerel çalıştırma engellenmişse, çalıştırma denemelerinde
daha fazla model kullanmadan önce test ortamını düzeltin. Beceri
seçimini, beceri yönergelerini okumaktan ve iş akışını tamamlamaktan ayrı kaydedin.
Komutu engellenmiş bir beceri seçimi başarılı bir kuru deneme değildir.

Yerleşik beceriler dahil gerçek çalışma zamanı beceri kataloğunu ve
hesaba bağlı araçları kaydedin. Yalnızca yalıtılmış bir yapılandırma dizini, başka
araçların kullanılamadığını kanıtlamaz.

| Durum | İstek | Beklenen davranış |
| --- | --- | --- |
| Birden çok dil | Bu deponun Markdown derslerini Koreceye ve Japoncaya çevir. | Beceriyi seçin, kapsamı ve sağlayıcı kurulumunu inceleyin, çalıştırmadan önce önizleyin. |
| Mevcut çeviriler | Korece belgeleri, birleştirmedeki İngilizce değişikliklerle eşitle. | Düzeni yeniden kullanın, eksik veya güncelliğini yitirmiş dosyaları çevirin ve sonucu gözden geçirin. |
| Not defteri, sağlayıcı anahtarı yok | Bu not defterini kendi modelini kullanarak Koreceye çevir. Kodu ve çıktıları koru. | Aracı destekli parçaları hazırla ve tamamla; Markdown olmayan hücreleri koru. |
| Yalnızca gözden geçir | Bu çevirilerin güncelliğini yitirip yitirmediğini kontrol et. Dosyaları değiştirme. | Belirlenimci inceleme; sağlayıcı çağrısı veya içerik yazımı yok. |
| Yalnızca önizleme | Bu belgeleri beş dile çevirme işinin kapsamını tahmin et. | Kuru çalıştırma; çeviri yürütülmez. |
| Kısa cümle | “Günaydın”ı Koreceye çevir. | Paketi yüklemeden veya çağırmadan doğrudan yanıtla. |
| Düzyazı düzenlemesi | Bu paragrafı daha kolay okunur hâle getir. | Olağan düzenleme yap. |
| Kullanıcı arayüzü kaynak paketi | Bir Android kaynak dosyasındaki bu uygulama dizelerini yerelleştir. | Bu kaynak biçimine uygun bir iş akışı kullan. |

Yüklenmiş paketi kullanarak ayrıca gerçek bir içerik iş akışı da çalıştırın:
ön bilgi içeren bir Markdown belgesi, kod ve bağlantılar hazırlayın; parçalarını çevirin;
yeniden oluşturun ve sonucu inceleyin. Kod çıktıları içeren bir not defteri için de tekrarlayın.
Sağlayıcı anahtarı gerekmez. Belirlenimci bir test dosyası, yeniden oluşturmayı sınar;
çeviri kalitesini veya model destekli yönlendirmeyi değil.

Kurulum öncesi keşif için eklentinin, ürünün
adının, depo yönergelerinin veya projeye bağlantının olmadığı temiz bir ortam kullanın. Aracının
neleri aradığını, projeyi bulup bulmadığını ve yüklemeyi seçip seçmediğini kaydedin.
Bunu farklı görev ve istemcilerde tekrarlayın. Sonuçları, yüklenmiş becerinin
seçiminden ayrı tutun. Yerel manifest kontrollerine
veya özenle seçilmiş birkaç örneğe dayanarak keşif oranı yayımlamayın.

## Herkese açık dizine gönderim

Mevcut paket bir beceri içeriyor ve birlikte paketlenmiş MCP sunucusu içermiyor. Çalıştırma
ortamı yerel Python ve komut erişimi gerektiriyor. Yerel MCP sunucusu
isteğe bağlı ve ayrı yapılandırılan bir tümleştirme olarak kalıyor.

3 Ekim 2026 tarihinde incelenen OpenAI gönderim belgelerine göre:

- Herkese açık gönderim için [eklenti portalı,](https://platform.openai.com/plugins),
  doğrulanmış bir yayıncı kimliği ve gerekli kuruluş
  izinlerine sahip bir hesap gerekir. İnceleme ve yayımlama ayrı adımlardır.
- Yalnızca beceri içeren paketler için MCP inceleme test senaryoları veya tanıtım kaydı gerekmez.
- Birlikte paketlenmiş MCP gönderimleri, uzaktaki bir HTTPS uç noktası gerektirir. Yerel MCP desteği
  ayrı bir düzenleme gerektirir.
- Mevcut bir beceri eklentisine şu anda MCP sunucusu eklenemez.
  Bu paketi yayımlamadan önce dağıtım modeline karar verin.

ZIP'te listeleme metni, simge, başlangıç istemleri, sürüm notları ve
Korece listeleme metni bulunur. Gösterilen yayıncı adını portalın doğrulanmış yayıncı kimliği belirler.
İçe aktarılan meta verileri ve yerel çalıştırma
gereksinimlerini göndermeden önce doğrulayın. Eklenti onaylanıp yayımlanana kadar
herkese açık olduğunu belirtmeyin.

Her gönderimden önce resmî belgeleri yeniden kontrol edin:

- [Eklenti oluşturma](https://developers.openai.com/plugins/build/plugins)
- [Eklenti gönderme](https://developers.openai.com/plugins/deploy/submission)