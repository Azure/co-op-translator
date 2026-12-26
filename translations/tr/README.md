# Co-op Translator

Kaynağınız geliştikçe çok dilli GitHub belgelerini güncel tutun.

Co-op Translator, kaynak içeriğindeki değişiklikleri algılar, güncelliğini yitirmiş çevirileri günceller ve Markdown, Jupyter not defterleri ile görsellerin bağlantılarını ve yapısını korur.

**Bir yapay zekâ aracısı kullanma?** Depo belgelerini çevirmek, değişen dosyaları eşitlemek ve sonuçları gözden geçirmek için [Co-op Translator becerisini](./docs/agents.md) yükleyin. Birden çok dil, bağlantılı belgeler veya düzenli güncellemeler için tekrarlanabilir bir iş akışına ihtiyaç duyduğunuzda kullanın.

Markdown ve not defterlerini şu araçlarla çevirin: **Azure OpenAI, OpenAI veya Anthropic**. Görsel çevirisi varsayılan olarak **Azure OpenAI üzerinde GPT-6.1 Terra'yı**. kullanır. Metni tek istekte okur ve çevirir; ardından mevcut görüntü oluşturucu metni özgün görselin üzerine yerleştirir. [Terra'yı yapılandırın veya Document Intelligence Read'i seçin](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Document Intelligence kimlik bilgileri yapılandırıldığında, geçersiz bir Azure OpenAI görsel yanıtı ilgili görsel ve dil için OCR ile metin çevirisi ayrı ayrı kullanılarak yeniden denenir.

> [!WARNING]
> **0.24.x sürümünden yükseltme** — Görsel sağlayıcısı seçilmediğinde, görsel çalıştırmaları artık görselin tamamını Azure OpenAI'ye gönderir. Yükseltmeden önce Terra dağıtımınızı yapılandırın veya ayrı OCR için `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` ayarlayın. Önceki sağlayıcıyı geçici olarak kullanmaya devam etmek için `azure_computer_vision` özellikle ayarlayın. Microsoft, [Image Analysis 4.0'ı 25 Eylül 2028'de kullanımdan kaldıracak](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Yalnızca metin içeren çalıştırmalar etkilenmez.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Python paketi](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kapsayıcı: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lisans: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Aylık indirme sayısı](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Başlayın](#get-started)** · **[Gerçek depoları inceleyin](#see-co-op-translator-in-real-repositories)** · **[Belgeleri okuyun](https://azure.github.io/co-op-translator/)**

## Sonucu görün, ardından deneyin

Co-op Translator'ın kullanımını **AI Agents for Beginners**: projesindeki aynı README bölümünün İngilizce ve Korece sürümlerinde görün.

| İngilizce | Korece |
| --- | --- |
| [![İngilizce README: Başlarken](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![Korece README: Başlarken](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[İngilizce kaynak](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Korece çeviri](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Küçük çeviri örneğini deneyin](./docs/first-translation.md)**: kimlik bilgileri olmadan iki Markdown dosyasını önizleyin, çevirin, kaynağı düzenleyin ve çeviri farkını ve inceleme sonuçlarını gözden geçirin.

CLI, değişen dosyaları günceller ve değişmemiş çevirileri atlar.

**Çevirileri elle düzenleme?** Kaynak değiştiğinde, varsayılan CLI ve Actions iş akışları etkilenen dosyanın tamamını yeniden çevirir ve yazdığınız metnin üzerine yazabilir. Her güncellemeyi birleştirmeden önce gözden geçirin. Markdown blokları düzeyinde kabul edilmiş insan düzenlemelerini korumak için isteğe bağlı bir [Python API çeviri durumu sağlayıcısı](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Python tümleştirmeleri ayrı bir [Markdown kurtarma için Azure dağıtımı](./docs/api.md#configure-markdown-recovery-models).

## Neden Co-op Translator?

Bir modelin metin döndürmesiyle çeviri tamamlanmış olmaz. Depo ölçeğindeki belgelerin her kaynak değişikliğinden sonra eksiksiz, gezinilebilir ve eşitlenmiş kalması gerekir.

| Sorun | Co-op Translator'ın sunduğu çözüm |
| --- | --- |
| Kaynak içerik sürekli değişiyor | Kaynak karmaları ve dile özgü üst veriler, güncelliğini yitirmiş dosyaları belirler ve değişmemiş çevirileri atlar. |
| Uzun belgeler güvenilir tek bir model yanıtına sığmıyor | Markdown, başarısız bölümler için yeniden deneme ve yeniden parçalara ayırma seçenekleriyle yönetilebilir parçalara bölünür. |
| Modeller Markdown yapısını veya hedeflerini değiştirebilir | Yapı denetimleri ve ayrıştırıcı tabanlı koruma, Markdown URL'lerini, kodu ve Markdown yapısını korur. |
| Bağlantılar çevrilmiş depo ağacını izlemeli | Markdown, not defterleri, görseller ve README dosyalarına yönelik göreli bağlantılar `translations/<lang>/...`. |
| Bir depo yalnızca düzyazıdan ibaret değildir | Tek bir iş akışı Markdown'ı, Jupyter not defterlerini, görsel metinlerini ve depo düzeyinde incelemeyi işleyebilir. |

## Co-op Translator'ı gerçek depolarda görün

Co-op Translator; dersleri, kod örneklerini, bağlantıları, not defterlerini ve destekleyici varlıkları bir araya getiren Microsoft açık kaynaklı öğrenme depolarında kullanılmıştır.

| Depo | Çeviriler |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Çevirilere göz atın](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Çevirilere göz atın](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Çevirilere göz atın](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Çok dilli diğer Microsoft öğrenme depolarını keşfedin</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [.NET kullanarak Generative AI for Beginners](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Java kullanarak Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Başlayın

Co-op Translator'ı yükleyin ve sağlayıcı kimlik bilgilerini yapılandırmadan çalışmayı önizleyin:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Yapılandırın [Azure OpenAI, OpenAI veya Anthropic kimlik bilgilerini](./docs/configuration.md)ardından çeviriyi ve deterministik incelemeyi çalıştırın:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

İlk çalıştırmanız için şuradan başlayın: [İş akışınızı seçin](./docs/workflows.md). Yerel çeviriyi, Python otomasyonunu, GitHub Actions'ı, kapsayıcıları ve aracı ya da düzenleyici tümleştirmesini karşılaştırır.

Özel bir çeviri klasörü kullanan belge siteleri için, çıktının şuraya yazılması amacıyla
`translate -r docs --translations-dir i18n -l "ko" -md` kullanın:
`docs/i18n/ko/`. Yol kuralları için [CLI başvurusuna](./docs/cli.md#common-examples) bakın.

Daha büyük metin grupları için `translate -l "ko ja" -md --concurrency 4` aynı anda en fazla dört dosya/dil çevirisini işlemek üzere kullanın. Varsayılan değer birdir. Kapsam ve kullanım için [metin eşzamanlılığına](./docs/cli.md#text-concurrency) bakın.

Önce bir çeviri çekme isteği mi istiyorsunuz? Şu adımları izleyin: [İlk README çeviri PR'niz](./docs/github-actions.md#your-first-readme-translation-pr): bir dil seçin, çalışmayı önizleyin, ardından birleştirmeden önce README çevirisi oluşturup inceleyin. Görsel hizmeti kurmanız gerekmez.

## Nasıl çalışır?

1. **Planlama:** depoyu tarar, dil kodlarını standartlaştırır ve yeni ya da güncelliğini yitirmiş kaynak içeriğini belirler.
2. **Çevirme:** yapılandırılmış sağlayıcılarla Markdown'ı, not defteri hücrelerini ve görsel metinlerini işler. MCP ana bilgisayar aracıları Markdown ve not defteri parçalarını çevirebilir.
3. **Yapıyı koruma:** kodu ve URL hedeflerini korur, ardından çevrilmiş depo ağacı için göreli yolları yeniden yazar.
4. **İzleme ve inceleme:** dile özgü üst verileri kaydeder; böylece sonraki çalıştırmalar değişmemiş dosyaları atlayabilir ve eksik, güncelliğini yitirmiş ya da yapısal açıdan tamamlanmamış çevirileri bildirebilir.

Çevrilmiş içerik depoda kalır; burada gözden geçirilebilir, sürümlendirilebilir ve kaynakla birlikte güncellenebilir.

Kaynak dosyalar ve not defteri hücreleri artık SHA-256 kullanıyor. Yükseltme sırasında eski MD5 üst verileri çevirileri bir kez güncelliğini yitirmiş olarak işaretler. Ücretli bir çeviri grubunu çalıştırmadan önce etkilenen dosyaları şu komutla önizleyin: `translate -l "ko" -md --dry-run` önce.

Dile özgü üst veriler çeviri güncelliğini izler; çevirileri [sürümlendirilmiş yazılım varlıkları olarak yönetme](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## başlığı hakkında daha fazla bilgi edinin.

| Arayüzünüzü seçin | Arayüz | En uygun kullanım |
| --- | --- | --- |
| Kılavuz | CLI | [Yerel depo çalışmaları ve betikler](./docs/cli.md) |
| CLI başvurusu | Python API | [Uygulamalar ve özel otomasyon](./docs/api.md) |
| Python API | MCP sunucusu | [Markdown ve not defteri parçalarının ana bilgisayar aracısıyla çevirisi de dahil olmak üzere aracı ve düzenleyici iş akışları](./docs/mcp.md) |
| MCP sunucusu | GitHub Actions | [CI'da depo çevirisi](./docs/github-actions.md) |
| GitHub Actions | Kapsayıcı | [Yalıtılmış veya tekrarlanabilir CLI çalıştırmaları](#container) |

### Hızlı çalıştırma

Bash veya Zsh ile kapsayıcıda hızlı çalıştırma:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

PowerShell ile kapsayıcıda hızlı çalıştırma:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Microsoft tarafından öne çıkarıldı

- **Microsoft'un The Future of AI serisi:** [Co-op Translator ile Küresel İş Birliğinin Kilidini Açın: Azure AI Foundry Kullanarak Markdown ve Görsel Çevirilerini Otomatikleştirin](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Microsoft'ta açın:** [Co-op Translator ile Çok Dilli Erişilebilirliği Artırma: Phi-3 Cookbook Üzerine Bir Vaka Çalışması](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Çok Dilli Ustalığın Kapılarını Açın: Azure ile Co-op Translator'ı Keşfedin](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Microsoft'ta açın: Co-op Translator ve Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Vaka çalışmaları ve mühendislik incelemeleri

### Vaka çalışmaları

- [Co-op Translator ile Markdown ve Görsel Çevirilerini Otomatikleştirme: Phi-3 Cookbook Vaka Çalışması](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [AI and ML for Beginners Müfredatlarını Bir Günden Kısa Sürede Çevirme](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Mühendislik incelemeleri

- [Belge Çevirisini Yeniden Düşünmek: Çevirileri Sürümlendirilmiş Yazılım Varlıkları Olarak Ele Alma](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Yapay Zekâ Çevirisinde Bozuk Markdown'ı Düzeltme: Üretim Hattını Güçlendirme](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Belgeler

- [Belge sitesi](https://azure.github.io/co-op-translator/)
- [İş akışınızı seçin](./docs/workflows.md)
- [Yapılandırma](./docs/configuration.md)
- [Azure AI kurulumu](./docs/azure-ai-setup.md)
- [CLI başvurusu](./docs/cli.md)
- [Python API](./docs/api.md)
- [MCP sunucusu](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [README dilleri şablonu](./docs/readme-languages-template.md)
- [Desteklenen diller](./docs/supported-languages.md)
- [Sorun giderme](./docs/troubleshooting.md)

### Microsoft'a özel kılavuz

> [!NOTE]
> Yalnızca Microsoft “For Beginners” depolarının bakımını yapanlar içindir.

- [“Diğer kurslar” listesini güncelleme](./docs/microsoft-beginners.md)

## Desteklenen diller ve klonlama

Co-op Translator 50'den fazla dil ve yerel ayar kodunu destekler. Çevrilmiş README dosyalarına göz atmak ve çeviri varlıklarını indirmeden depoyu nasıl klonlayacağınızı görmek için bu bölümü genişletin.

<details>
<summary>Desteklenen dilleri ve seyrek ödeme talimatlarını görüntüleyin</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapça](../ar/README.md) | [Bengalce](../bn/README.md) | [Bulgarca](../bg/README.md) | [Birmanca (Myanmar)](../my/README.md) | [Çince (Basitleştirilmiş)](../zh-CN/README.md) | [Çince (Geleneksel, Hong Kong)](../zh-HK/README.md) | [Çince (Geleneksel, Makao)](../zh-MO/README.md) | [Çince (Geleneksel, Tayvan)](../zh-TW/README.md) | [Hırvatça](../hr/README.md) | [Çekçe](../cs/README.md) | [Danca](../da/README.md) | [Felemenkçe](../nl/README.md) | [Estonca](../et/README.md) | [Fince](../fi/README.md) | [Fransızca](../fr/README.md) | [Almanca](../de/README.md) | [Yunanca](../el/README.md) | [İbranice](../he/README.md) | [Hintçe](../hi/README.md) | [Macarca](../hu/README.md) | [Endonezce](../id/README.md) | [İtalyanca](../it/README.md) | [Japonca](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerce](../km/README.md) | [Korece](../ko/README.md) | [Litvanca](../lt/README.md) | [Malayca](../ms/README.md) | [Malayalamca](../ml/README.md) | [Marathice](../mr/README.md) | [Nepalce](../ne/README.md) | [Nijerya Pidgin İngilizcesi](../pcm/README.md) | [Norveççe](../no/README.md) | [Farsça (Farsça)](../fa/README.md) | [Lehçe](../pl/README.md) | [Portekizce (Brezilya)](../pt-BR/README.md) | [Portekizce (Portekiz)](../pt-PT/README.md) | [Pencapça (Gurmukhi)](../pa/README.md) | [Romence](../ro/README.md) | [Rusça](../ru/README.md) | [Sırpça (Kiril)](../sr/README.md) | [Slovakça](../sk/README.md) | [Slovence](../sl/README.md) | [İspanyolca](../es/README.md) | [Svahili](../sw/README.md) | [İsveççe](../sv/README.md) | [Tagalogca (Filipince)](../tl/README.md) | [Tamilce](../ta/README.md) | [Teluguca](../te/README.md) | [Tayca](../th/README.md) | [Türkçe](./README.md) | [Ukraynaca](../uk/README.md) | [Urduca](../ur/README.md) | [Vietnamca](../vi/README.md)

> **Yerel Olarak Klonlamayı Tercih Ediyor musunuz??**
>
> Bu depoda, indirme boyutunu önemli ölçüde artıran 50'den fazla dil çevirisi bulunur. Çeviriler olmadan klonlamak için seyrek ödeme kullanın:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Bu sayede kursu tamamlamak için gereken her şeye çok daha hızlı bir indirmeyle sahip olursunuz.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Katkıda bulunma

Bir dil biliyor ve çeviride bir sorun mu fark ettiniz? [Kod yazmadan ilk katkınızı yapın](./CONTRIBUTING.md#your-first-contribution-no-coding-required) bir örnek paylaşarak veya önerilen bir düzeltmeyi inceleyerek.

Geliştirme ortamının kurulumu, kodlama kuralları ve çekme isteği yönergeleri için [CONTRIBUTING.md](./CONTRIBUTING.md) dosyasına bakın.

[![co-op-translator katkıda bulunanları](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Davranış Kuralları

Bu proje, [Microsoft Açık Kaynak Davranış Kuralları'nı](https://opensource.microsoft.com/codeofconduct/).
benimsemiştir. Daha fazla bilgi için [Davranış Kuralları SSS'sine](https://opensource.microsoft.com/codeofconduct/faq/) bakın veya [opencode@microsoft.com](mailto:opencode@microsoft.com) adresinden ek soru ya da yorumlarınızı iletin.

## Sorumlu Yapay Zeka

Microsoft, müşterilerimizin yapay zeka ürünlerimizi sorumlu bir şekilde kullanmalarına yardımcı olmayı, öğrendiklerimizi paylaşmayı ve Şeffaflık Notları ile Etki Değerlendirmeleri gibi araçlarla güvene dayalı iş ortaklıkları kurmayı taahhüt eder. Bu kaynakların çoğunu şu adreste bulabilirsiniz: [https://aka.ms/RAI](https://aka.ms/RAI).
Microsoft'un sorumlu yapay zeka yaklaşımı; adalet, güvenilirlik ve emniyet, gizlilik ve güvenlik, kapsayıcılık, şeffaflık ve hesap verebilirlik ilkelerine dayanır.

Bu örnekte kullanılanlar gibi büyük ölçekli doğal dil, görüntü ve konuşma modelleri; adaletsiz, güvenilmez veya rahatsız edici biçimlerde davranarak zarara yol açabilir. Lütfen riskler ve sınırlamalar hakkında bilgi edinmek için [Azure OpenAI hizmeti Şeffaflık Notu'na](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) başvurun.

Bu riskleri azaltmak için önerilen yaklaşım, zararlı davranışları tespit edip önleyebilen bir güvenlik sistemini mimarinize eklemektir. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) uygulamalarda ve hizmetlerde, kullanıcılar veya yapay zeka tarafından oluşturulan zararlı içeriği tespit edebilen bağımsız bir koruma katmanı sağlar. Azure AI Content Safety, zararlı materyalleri tespit etmenize olanak tanıyan metin ve görüntü API'lerini içerir. Ayrıca, farklı kiplerde zararlı içeriği tespit etmeye yönelik örnek kodları görüntülemenize, keşfetmenize ve denemenize olanak tanıyan etkileşimli bir Content Safety Studio da sunuyoruz. Aşağıdaki [hızlı başlangıç belgeleri](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) hizmete nasıl istek göndereceğiniz konusunda size yol gösterir.

Dikkate alınması gereken bir diğer nokta, uygulamanın genel performansıdır. Çok kipli ve çok modelli uygulamalarda performans, sistemin zararlı çıktılar üretmemek de dahil olmak üzere sizin ve kullanıcılarınızın beklentilerine uygun çalışması anlamına gelir. Genel uygulamanızın performansını şu ölçütleri kullanarak değerlendirmek önemlidir: [üretim kalitesi ve risk ile güvenlik ölçütleri](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Yapay zeka uygulamanızı geliştirme ortamınızda [prompt flow SDK'sını](https://microsoft.github.io/promptflow/index.html)kullanarak değerlendirebilirsiniz. Bir test veri kümesi veya hedef belirlendiğinde, üretken yapay zeka uygulamanızın çıktıları yerleşik değerlendiricilerle veya seçtiğiniz özel değerlendiricilerle nicel olarak ölçülür. Sisteminizi değerlendirmek için prompt flow SDK'sını kullanmaya başlamak üzere şu adımları izleyebilirsiniz: [hızlı başlangıç kılavuzu](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk)Değerlendirme çalıştırmasını tamamladıktan sonra [sonuçları Azure AI Studio'da görselleştirebilirsiniz](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Ticari markalar

Bu proje, projelere, ürünlere veya hizmetlere ait ticari markalar ya da logolar içerebilir. Microsoft
ticari markalarının veya logolarının yetkili kullanımı,
[Microsoft Ticari Marka ve Marka Yönergeleri'ne](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
tabidir ve bu yönergelere uygun olmalıdır. Bu projenin değiştirilmiş sürümlerinde Microsoft ticari markalarının veya logolarının kullanılması, karışıklığa yol açmamalı ya da Microsoft'un sponsor olduğu izlenimini vermemelidir.
Üçüncü taraf ticari markalarının veya logolarının her türlü kullanımı, ilgili üçüncü tarafların politikalarına tabidir.

## Yardım alma

Projeyle ilgili sorunlar için bir [GitHub sorunu](https://github.com/Azure/co-op-translator/issues)açın. Yapay zeka uygulamaları oluşturmayla ilgili sorularınız için Microsoft Foundry topluluk kanallarını kullanın:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Microsoft Foundry Geliştirici Forumu](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)