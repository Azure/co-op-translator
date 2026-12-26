# Dil iyileştirmelerine katkıda bulunma

Dil bilginiz Co-op Translator’ı iyileştirmeye yardımcı olabilir. Bir örnek, önerilen bir düzeltme ve açıklamayla başlayın; bunları [çeviri geri bildirim formunu](https://github.com/Azure/co-op-translator/issues/new?template=translation_feedback.yml)kullanarak iletin. Kod yazmanız veya bir model çalıştırması için ödeme yapmanız gerekmez.

## Bir rapordan ortak bir iyileştirmeye

1. Katkıda bulunan kişi kaynak metinden bir alıntı, çevirisini ve bağlamını sağlar.
2. Bir dil incelemecisi anlamı, doğallığı ve önerinin belirli bir yerel ayara veya kursa bağlı olup olmadığını kontrol eder.
3. Bir bakım sorumlusu, düzeltmenin kaynak kursta mı, ortak bir dil talimatında mı, terminoloji yapılandırmasında mı yoksa çeviri kodunda mı yer alması gerektiğine karar verir.
4. Ortak bir kural söz konusuysa bakım sorumlusu, bildirilen örnekte ve ilgisiz örneklerde değişiklik öncesi ve sonrası çıktıları karşılaştırır. Katkıda bulunanlar, aracı kendileri çalıştırmadan bu çıktıları inceleyebilir.
5. Ortaya çıkan PR, rapora bağlantı verir ve örnekleri sağlayan, incelemeye katılan kişilere teşekkür eder. Tüketici depolarında dağıtım veya yeniden oluşturma ayrı bir adımdır.

Bir rapor, istemleri otomatik olarak değiştirmez veya kurs çevirilerini yeniden oluşturmaz. Kursa özgü düzeltmeler kurs deposuyla bağlantılı kalmalıdır. Elle yapılan bir düzenlemenin sonraki çevirilerde korunacağını varsaymayın; bu iş akışındaki davranışı doğrulayın.

## Mevcut örnek: Japonca Markdown bağlantıları

Japonca [talimat dosyası](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/templates/language/ja.md) modele, Markdown sözdizimini ve bağlantı hedefini korurken bağlantı metnini çevirmesini söyler. Örneğin şu şekilde yazılmış bir bağlantı `[text](../../../docs/URL)` şu hâle gelmemelidir `「text」（URL）`.

Bu, doğru ve yanlış çıktıları gösteren bir örnekle desteklenen, belirli bir dil kuralına odaklı bir örnektir. Yalnızca istem talimatlarının doğru Markdown’ı garanti ettiğini kanıtlamaz.

Markdown [istem oluşturucu](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/utils/markdown/prompts.py) dosyayı `templates/language/<language_code>.md` küçük harfe dönüştürülmüş ve başı sonu boşlukları temizlenmiş dil kodunu kullanarak yükler. Dosya yoksa ortak talimatları kullanır. Bu açıklama Markdown istem yoluyla ilgilidir; tüm görsel veya diğer çeviri yollarının aynı talimatları kullandığını varsaymayın.

İstem [testleri](https://github.com/Azure/co-op-translator/blob/main/tests/co_op_translator/utils/markdown/test_prompts.py) Japonca talimatların dahil edildiğini kontrol eder. Bu, istemin oluşturulmasını doğrular; çeviri kalitesini değil.

## Bir dil kuralında neler yer almalı?

Kaynak örneği, beklenen davranışı ve kuralın uygulanmaması gereken bir karşı örneği olan, dar kapsamlı ve tekrarlanabilir bir düzeltme önerin. Anlamı, yer tutucuları, kodu, URL’leri ve belge yapısını koruyun. Tek bir kişinin üslup tercihini veya bir kursun terminolojisini evrensel bir kurala dönüştürmeyin.

Mevcut [sözlük uygulaması](https://github.com/Azure/co-op-translator/blob/main/src/co_op_translator/glossary.py) terimlerin çevrilmesini engeller. Kaynak dilden hedef dile yönelik bir terminoloji sözlüğü değildir. Katkıda bulunanlara yeni terminoloji davranışları vaat etmeden önce bunları görüşün.

## Topluluk örneği: Japonca ürün adı raporu

Raporda [bildirimde #527](https://github.com/Azure/co-op-translator/issues/527), @hyoshioka0128 bir Japonca çeviride ürün adının değiştiğini belirtti `Co-op Translator` olarak `Co-op 翻訳`. Raporda, sorunun kolayca bulunmasını sağlayan, etkilenen belgeye bir bağlantı ve ekran görüntüsü yer alıyordu.

Katkıda bulunan kişi ayrıca [ilgili bir kurs PR’sine](https://github.com/microsoft/AZD-for-beginners/pull/109)bağlantı verdi. Sorun tartışmasında bakım sorumlusu raporu kabul etti ve terminolojinin korunması, sözlük davranışı ve çeviri yolu dahil olmak üzere adın neden değiştiğini araştırmayı önerdi.

Bu, küçük bir raporun tek bir ifade düzeltmesinin ötesinde bir araştırmaya nasıl katkı sağlayabileceğini gösterir. Doğrulanmış bir önce/sonuç karşılaştırması değildir ve yukarıdaki Japonca Markdown bağlantı talimatlarının bu ürün adı sorununu düzelttiğinin kanıtı değildir.

Siz de aynı şekilde katkıda bulunabilirsiniz: özgün metni, mevcut çeviriyi, önerilen düzeltmeyi ve bunun neden önemli olduğunu paylaşın. Yararlı olduğunda belge bağlantısı veya ekran görüntüsü ekleyin. Sorunu bildirmeden önce nedenini teşhis etmeniz ya da istem yazmanız gerekmez.

## Bir kuralı benimsemeden önce doğrulama

Başlangıç ve aday çalıştırmaları için aynı kaynak örneklerini, çevirmen revizyonunu, sağlayıcıyı,/modeli ve oluşturma ayarlarını kullanın; yalnızca önerilen talimatı değiştirin. İstemdeki gerçek değişikliği ve çıktıları kaydedin; tutarlı bir etkiyi çıktı değişkenliğinden ayırt etmek için gerektiğinde örnekleri yineleyin. Bildirilen hatayı, karşıt bağlamları ve zaten doğru çevrilen örnekleri dahil edin.

| Örnek | Kaynak/bağlamı | Başlangıç çıktısı | Aday çıktısı | İncelemeci değerlendirmesi |
| --- | --- | --- | --- | --- |
| Bildirilen hata | Toplanacak | Çalıştırılmadı | Çalıştırılmadı | Beklemede |
| Karşı örnek | Toplanacak | Çalıştırılmadı | Çalıştırılmadı | Beklemede |
| Etkilenmeyen örnek | Toplanacak | Çalıştırılmadı | Çalıştırılmadı | Beklemede |

Yapısal değişmezleri dilsel değerlendirmelerden ayrı olarak kontrol edin. İstemin yüklendiğini doğrulayan başarılı bir test, kalite değerlendirmesi değildir; beklenen tek bir cümle de geçerli tek çeviri değildir. Bağlam, model çalıştırmaları veya dil incelemesi eksikse, sorunun çözüldüğünü iddia etmek yerine öneriyi beklemede tutun.