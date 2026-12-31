# Bir yapay zekâ aracısıyla Co-op Translator'ı kullanın

Depo belgelerini çevirin, ardından kaynak değiştikçe güncel tutun.
Co-op Translator becerisi, aracıya kapsamı inceleme, önizleme
işi çevirme ve sonucu kontrol etme adımlarını sunar.

## Ne zaman kullanılmalı?

| İstek | Co-op Translator kullanılsın mı? |
| --- | --- |
| Bağlantılı Markdown derslerini birkaç dile çevirme | Evet: depo düzenini koruyun ve çıktıyı gözden geçirin. |
| Birleştirme sonrasında mevcut çevirileri yenileme | Evet: eksik veya güncelliğini yitirmiş dosyaları tespit edin ve değişmeyen çevirileri atlayın. |
| Kod hücrelerini ve çıktıları koruyarak bir not defterini çevirme | Evet: aracı destekli içerik API'sini veya yapılandırılmış bir sağlayıcıyı kullanın. |
| Model çağrısı yapmadan çevirilerin güncelliğini kontrol etme | Evet: deterministik inceleme çalıştırın. |
| Sohbette tek bir kısa cümleyi çevirme | Genellikle araç gerekmez. |
| Uygulama arayüzü dizelerinin kaynak paketlerinde yerelleştirilmesi | Bu kaynak biçimine uygun bir iş akışı kullanın. |

Sabit bir belge boyutu eşiği yoktur. Yararlı göstergeler; birden fazla
dosya veya dil, çeviri sırasında korunması gereken bağlantı ve kodlar ile yinelenen
güncellemelerdir. Küçük bir depo da eşzamanlamadan yararlanabilir.

## Beceriyi yükleyin

Paket şurada bulunur:
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Taşınabilir bir eklenti bildirimi ve bir beceri içerir. Yerel dosyalara ve komutlara
erişimi olan bir aracı gerektirir. Python, model kimlik bilgileri veya
MCP sunucusu içermez.

### Codex eklentisi

Eklentiyi içeren bir çalışma kopyasından pazar yerini kaydedip yükleyin:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Paket upstream varsayılan dalında kullanılabilir olduğunda, uzak yükleme
şöyle yapılabilir:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Seyrek yollar, çalışma kopyasını pazar yeri ve eklenti dosyalarıyla sınırlar. Varsayılan
`--ref <branch-or-tag>` dala ulaşmadan önce bir paketi test ederken
ekleyin.

Yüklemeden sonra yeni bir aracı oturumu açın. Desteklenen bir masaüstü istemcisinde,
depo pazaryeri eklentiyi eklenti tarayıcısında da gösterir.
Değişiklikler görünmüyorsa istemciyi eklenti belgelerinde açıklandığı gibi yeniden yükleyin.

### Agent Skills'i destekleyen diğer istemciler

Tamamını kopyalayın: `plugins/co-op-translator/skills/co-op-translator` dizini
istemcinizin desteklediği bir beceri konumuna. Şunu `references/` şununla birlikte tutun:
`SKILL.md`İstemcinin yükleme talimatlarını izleyin; bir beceriyi depoda herhangi bir yere koymak
istemcinin onu yükleyeceğini garanti etmez.

MCP kullanan istemciler için mevcut [MCP sunucusu](mcp.md) aynı
çeviri API'lerini sunar. Yerel Python komutları yerine araç çağrıları istiyorsanız
ayrıca yapılandırın.

## Aracıdan çeviri yapmasını isteyin

Codex eklentisini ilk kez kullanırken açıkça şöyle isteyin:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex, eklenti becerilerini `plugin-name:skill-name`olarak adlandırır. Eğer
bağımsız beceriyi kopyaladıysanız, adı `co-op-translator`olur. İstemcinizin beceri seçicisinde gösterilen adı kullanın.
istemcinizin beceri seçicisinde gösterilen adı kullanın.

Ardından ürün adını içermeyen bir istek deneyin:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Beceri örtük çağrılmaya izin verir. Seçilip seçilmeyeceği
ana makineye, isteğe ve kullanılabilir diğer becerilere bağlıdır. Yükleme beceriyi
kullanılabilir hale getirir; her çeviri isteğinde seçilmesini garanti etmez.

## Model çağrılarını kimin yapacağını seçin

| Mod | Ne olur? | Kimlik bilgileri |
| --- | --- | --- |
| Depo toplu işlemi | Co-op Translator dosyaları bulur, bir sağlayıcıyı çağırır, çevirileri ve güncellik meta verilerini yazar. | [Azure OpenAI, OpenAI veya Anthropic](configuration.md) |
| Aracı destekli içerik | Ana makine aracısı hazırlanmış Markdown veya not defteri parçalarını çevirir; Co-op Translator içeriği yeniden oluşturur. | Ayrı bir Co-op Translator LLM anahtarı gerekmez |
| İnceleme veya deneme çalıştırması | Co-op Translator yerel dosyaları kontrol eder veya iş miktarını tahmin eder. | Sağlayıcı kimlik bilgisi gerekmez |

Aracı aboneliği, depo
toplu işlemleri için sağlayıcı kimlik bilgisi sağlamaz. Aracı destekli içerik depo eşzamanlama meta verisi oluşturmaz.
Aracı destekli çeviri yine de ana makine aracısının model kullanım kotasını tüketir.
Depo toplu işlemleri yapılandırılmış sağlayıcının faturalandırma ve kota koşullarına tabidir. İnceleme ve
deneme çalıştırmaları çeviri modeli çağrısı yapmaz; ancak aracıdan bunları çalıştırmasını istemek
yine de aracının kullanım hakkını tüketir.
Görsel metni çevirisi, [yapılandırılmış görsel sağlayıcısını kullanır](configuration.md#azure-ai-vision). Kesin sözleşmeler için [API](api.md) ve [MCP örneklerine](mcp.md) bakın.

Normal eşzamanlama, güncelliğini yitirmiş dosyaları yeniden çevirir ve kabul edilmiş
insan düzenlemesi metinlerinin üzerine yazabilir. Değişiklikleri inceleyin. Kabul edilmiş düzenlemeleri koruyan entegrasyonlar isteğe bağlı
çeviri durumu sağlayıcısını [kullanabilir.](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## İş akışını kullanan depoda görünür hale getirin

Deponuzda zaten Co-op Translator kullanılıyorsa, istemcinizin gerçekten okuduğu aracı yönergelerine
kısa bir talimat ekleyin. Örneğin:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Bu, söz konusu depo için bir yönlendirme ipucudur. Paketi yüklemez veya
beceriyi genel olarak kaydetmez.

## Yüklemeden önce keşif

Bunlar birbirinden ayrı adımlardır:

1. **Projeyi bulun.** Aranabilir belgeler, paket meta verileri,
   kullanan depolardan bağlantılar ve yayımlanmış bir dizin listesi, aracılara
   Co-op Translator'ı keşfetme yolları sunar.
2. **Entegrasyonu yükleyin veya etkinleştirin.** Kullanıcı veya aracı, beceriyi
   desteklenen bir yükleme yolu üzerinden yükler.
3. **Bir görev için seçin.** Ana makine açıklamasını görür ve beceriyi
   uygun bir istek için seçebilir.

Tek başına bir README değişikliği, her aracının bir aracı keşfedip yüklemesini sağlayamaz. Depo
pazar yeri bir dağıtım yoludur; herkese açık bir dizin listesi değildir.
Herkese açık dizinde yayımlamak için ayrı bir başvuru ve inceleme gerekir. Bkz.
[eklenti bakımı](agent-plugin-maintenance.md) paketleme ve doğrulama hakkında bilgi için.