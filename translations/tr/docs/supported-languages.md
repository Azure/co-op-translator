# Desteklenen Diller

Co-op Translator; metin, not defteri ve görsel çevirisi çıktıları için aşağıdaki dil kodlarını destekler.

Yeni bir dil eklemek istiyorsanız, dil ve yazı tipi eşlemelerini şu konumda güncelleyin: `src/co_op_translator/fonts/` ve pull request açmadan önce dili test edin.

| Dil Kodu | Dil Adı | Yazı Tipi | Sağdan Sola Desteği | Bilinen Sorunlar |
| --- | --- | --- | --- | --- |
| en | İngilizce | NotoSans-Medium.ttf | Hayır | Hayır |
| fr | Fransızca | NotoSans-Medium.ttf | Hayır | Hayır |
| es | İspanyolca | NotoSans-Medium.ttf | Hayır | Hayır |
| de | Almanca | NotoSans-Medium.ttf | Hayır | Hayır |
| ru | Rusça | NotoSans-Medium.ttf | Hayır | Hayır |
| ar | Arapça | NotoSansArabic-Medium.ttf | Evet | Hayır |
| fa | Farsça (Farsça) | NotoSansArabic-Medium.ttf | Evet | Hayır |
| ur | Urduca | NotoSansArabic-Medium.ttf | Evet | Hayır |
| zh-CN | Çince (Basitleştirilmiş) | NotoSansCJK-Medium.ttc | Hayır | Hayır |
| zh-MO | Çince (Geleneksel, Makao) | NotoSansCJK-Medium.ttc | Hayır | Hayır |
| zh-HK | Çince (Geleneksel, Hong Kong) | NotoSansCJK-Medium.ttc | Hayır | Hayır |
| zh-TW | Çince (Geleneksel, Tayvan) | NotoSansCJK-Medium.ttc | Hayır | Hayır |
| ja | Japonca | NotoSansCJK-Medium.ttc | Hayır | Hayır |
| ko | Korece | NotoSansCJK-Medium.ttc | Hayır | Hayır |
| hi | Hintçe | NotoSansDevanagari-Medium.ttf | Hayır | Hayır |
| bn | Bengalce | NotoSansBengali-Medium.ttf | Hayır | Hayır |
| mr | Marathice | NotoSansDevanagari-Medium.ttf | Hayır | Hayır |
| ne | Nepalce | NotoSansDevanagari-Medium.ttf | Hayır | Hayır |
| pa | Pencapça (Gurmukhi) | NotoSansGurmukhi-Medium.ttf | Hayır | Hayır |
| pt-PT | Portekizce (Portekiz) | NotoSans-Medium.ttf | Hayır | Hayır |
| pt-BR | Portekizce (Brezilya) | NotoSans-Medium.ttf | Hayır | Hayır |
| it | İtalyanca | NotoSans-Medium.ttf | Hayır | Hayır |
| lt | Litvanca | NotoSans-Medium.ttf | Hayır | Hayır |
| pl | Lehçe | NotoSans-Medium.ttf | Hayır | Hayır |
| tr | Türkçe | NotoSans-Medium.ttf | Hayır | Hayır |
| el | Yunanca | NotoSans-Medium.ttf | Hayır | Hayır |
| th | Tayca | NotoSansThai-Medium.ttf | Hayır | Hayır |
| sv | İsveççe | NotoSans-Medium.ttf | Hayır | Hayır |
| da | Danca | NotoSans-Medium.ttf | Hayır | Hayır |
| no | Norveççe | NotoSans-Medium.ttf | Hayır | Hayır |
| fi | Fince | NotoSans-Medium.ttf | Hayır | Hayır |
| nl | Felemenkçe | NotoSans-Medium.ttf | Hayır | Hayır |
| he | İbranice | NotoSansHebrew-Medium.ttf | Evet | Hayır |
| vi | Vietnamca | NotoSans-Medium.ttf | Hayır | Hayır |
| id | Endonezce | NotoSans-Medium.ttf | Hayır | Hayır |
| ms | Malayca | NotoSans-Medium.ttf | Hayır | Hayır |
| tl | Tagalogca (Filipince) | NotoSans-Medium.ttf | Hayır | Hayır |
| sw | Svahili | NotoSans-Medium.ttf | Hayır | Hayır |
| hu | Macarca | NotoSans-Medium.ttf | Hayır | Hayır |
| cs | Çekçe | NotoSans-Medium.ttf | Hayır | Hayır |
| sk | Slovakça | NotoSans-Medium.ttf | Hayır | Hayır |
| ro | Romence | NotoSans-Medium.ttf | Hayır | Hayır |
| bg | Bulgarca | NotoSans-Medium.ttf | Hayır | Hayır |
| sr | Sırpça (Kiril) | NotoSans-Medium.ttf | Hayır | Hayır |
| hr | Hırvatça | NotoSans-Medium.ttf | Hayır | Hayır |
| sl | Slovence | NotoSans-Medium.ttf | Hayır | Hayır |
| uk | Ukraynaca | NotoSans-Medium.ttf | Hayır | Hayır |
| my | Birmanca (Myanmar) | NotoSansMyanmar-Medium.ttf | Hayır | Hayır |
| ta | Tamilce | NotoSansTamil-Medium.ttf | Hayır | Hayır |
| et | Estonca | NotoSans-Medium.ttf | Hayır | Hayır |
| pcm | Nijerya Pidgincesi | NotoSans-Medium.ttf | Hayır | Hayır |
| te | Teluguca | NotoSans-Medium.ttf | Hayır | Hayır |
| ml | Malayalamca | NotoSans-Medium.ttf | Hayır | Hayır |
| kn | Kannadaca | NotoSans-Medium.ttf | Hayır | Hayır |
| km | Kmerce | NotoSansKhmer-Medium.ttf | Hayır | Hayır |

## Geçici Olarak Desteklenmeyen Diller

| Dil Kodu | Dil Adı | Durum | Neden |
| --- | --- | --- | --- |
| mni | Manipuri (Meitei Mayek) | Geçici olarak desteklenmiyor | Mevcut model dağıtımları güvenilir biçimde geçerli Meitei Mayek çıktısı üretmiyor. Bu dil, şu çevirilerden çıkarılmıştır: `all` çeviriler; açıkça yapılan istekler ise herhangi bir model çağrısı yapılmadan başarısız olur. Gelecekteki model güncellemelerinden sonra destek yeniden değerlendirilecek ve çeviri kalitesi kontrolleri başarıyla geçildiğinde geri eklenecektir. |

## Yazı Sistemi Kalitesi Doğrulaması

Bazı diller, modellerin güvenilir biçimde üretemediği yazı sistemleriyle yazılır. Zayıf bir model, İngilizce kaynak metni olduğu gibi bırakabilir, hedef dili Latin harfleriyle yazabilir veya başka bir yazı sistemine geçebilir. Bu tür çıktıların başarılı bir çeviri olarak kaydedilmesini önlemek için bir dil `script_quality` ilkesini şu konumda tanımlayabilir: `src/co_op_translator/fonts/font_language_mappings.yml`:

```yaml
mni:
  name: "Manipuri (Meitei Mayek)"
  font: "NotoSansMeeteiMayek-Medium.ttf"
  script_quality:
    required_blocks: ["ABC0-ABFF", "AAE0-AAFF"]   # Meetei Mayek + Extensions
    forbidden_blocks: ["0980-09FF"]               # Bengali script
    min_required_share: 0.6
    max_forbidden_share: 0.02
```

Her parça çevrildikten sonra kod aralıkları, yer tutucular, URL'ler, bağlantı hedefleri ve HTML etiketleri kaldırılır; geriye kalan harfler Unicode bloğuna göre sınıflandırılır. Parça, harflerin yüzde `min_required_share` 'inden azı `required_blocks`bloğunda yer alıyorsa veya yüzde `max_forbidden_share` 'inden fazlası `forbidden_blocks`bloğunda yer alıyorsa reddedilir. Ürün adlarının, tanımlayıcıların ve kısaltmaların Latin alfabesinde kalabilmesi için Latin harflerine kalan paya kadar izin verilir. Şundan daha az sayıda harf içeren parçalar: `min_letters` harf (varsayılan değer 20) değerlendirilmez.

Reddedilen bir parça aynı istemle bir kez daha denenir. Yeniden deneme de başarısız olursa dosya kaydedilmez ve dosya, ölçülen oranları içeren bir `script_quality` hatasıyla başarısız olur; `block_retry` çeviri olayı da ölçülen oranları içerir. Agent Framework işleri aynı kontrolü uygular: `finish_markdown_agent_translation` ve başarısız olan parçaları adlandıran bir `ValueError` hatası oluşturur.

Bloğu olmayan diller `script_quality` bu durumdan etkilenmez.

## Dil Ekleme

Yeni bir dil için destek eklemek üzere:

1. Dil yardımcı programlarına dil kodunu ve görüntülenecek adı ekleyin.
2. Şu konumda bir yazı tipi ekleyin veya eşleyin: `src/co_op_translator/fonts/font_language_mappings.yml`.
3. Markdown ve görsel çevirisi çıktısını test edin.
4. Eşleme ve doğrulama notlarıyla birlikte bir pull request açın.