# Azure AI Kurulumu

Azure OpenAI'ı metin ve görsel çevirisi için yapılandırmak veya ayrı bir OCR hizmeti eklemek için bu kılavuzu kullanın.

## Azure Vision Image Analysis'tan Geçiş

!!! warning "Azure Vision Image Analysis 4.0, 25 Eylül 2028'de kullanım ömrünü tamamlıyor"
    Microsoft [Image Analysis 4.0'ı kullanımdan kaldırdı](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Kullanım ömrü sona erdikten sonra istekler başarısız olur. Bu sağlayıcıyı geçici olarak kullanmaya devam etmek için açıkça şunu ayarlayın `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` ve Azure AI Service kimlik bilgilerini kullanmaya devam edin.

0.25.0 sürümünden itibaren, ayarlanmamış veya boş bir sağlayıcı seçildiğinde **Azure OpenAI'da GPT-6.1 Terra**. Bu işlem, ayrı OCR anahtarları mevcut olsa bile görselin tamamını yapılandırılmış Azure OpenAI kaynağına gönderir. Yükseltmeden önce veri işleme gereksinimlerinizi ve dağıtımınızı kontrol edin. Bu durum şunları etkiler: `translate -img`, içerik türü bayrağı olmayan çalıştırmalar ve görselleri çeviren API iş akışları. Yalnızca metin içeren çalıştırmalar etkilenmez.

Projenizin `.env` dosyasında veya çeviri adımının `env` dosyasında, GitHub Actions'ta ayarlayın.

| Sağlayıcı | Ayarlanacak değer `CO_OP_TRANSLATOR_VISION_PROVIDER` olarak | Kontrol edilecekler |
| --- | --- | --- |
| [Azure OpenAI'da GPT-6.1 Terra](#translate-images-with-azure-openai) | `azure_openai` (varsayılan) | Terra dağıtımınızı yapılandırın. Ayrı bir OCR anahtarı veya uç noktası gerekmez. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Metin modelinizi koruyun. Arkasındaki kaynağın `AZURE_AI_SERVICE_ENDPOINT` Read'i desteklediğini ve anahtarın bu kaynağa ait olduğunu doğrulayın. |


Microsoft'un [OCR geçiş kılavuzu](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) Document Intelligence'ı alternatif olarak listeliyor. Tüm iş akışını değiştirmeden önce yeni sağlayıcıyı yeni bir görselle test edin. Mevcut çeviriler önbellekten yeniden kullanılabilir.

## Ön koşullar

- Bir Azure aboneliği.
- Azure AI kaynakları ve model dağıtımları oluşturma veya kullanma izni.
- Seçtiğiniz sağlayıcının gerektirdiği Azure kaynaklarına erişim.

## Azure AI Projesi Oluşturma

1. Şurayı açın: [Azure AI Foundry](https://ai.azure.com).
2. Bir proje oluşturun veya seçin.
3. Proje için bir AI hub'ı oluşturun veya seçin.
4. Oluşturma işleminden sonra projenin genel bakışını açın.

## Azure OpenAI Modeli Dağıtma

1. Projede şurayı açın: **Modeller + uç noktalar**.
2. Şunu seçin: **Model dağıt**.
3. Varsayılan görsel iş akışı için `gpt-6.1-terra` seçeneğini, metin içinse tercih ettiğiniz modeli seçin.
4. Modeli dağıtın.
5. Uç noktayı, dağıtım adını, model adını, API anahtarını ve API sürümünü kaydedin.

!!! note
    Azure OpenAI API sürümü, Azure AI Foundry'de gösterilen model sürümünden ayrıdır. Dağıtımınız için desteklenen bir API sürümü seçin.

## Azure OpenAI ile görselleri çevirme

Şu durumda `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, görseller sohbet dağıtımınızı kullanır. Başka bir metin modeli kullanıldığında görseller varsayılan olarak aynı Azure kaynağında şu adlı dağıtımı kullanır: `gpt-6.1-terra` . Her iki adı da geçersiz kılmak için şunu ayarlayın: `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` . Numaralı kimlik bilgisi kümeleri için, örneğin, uygun soneki kullanın: `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Bu ayar metin çevirisini hiçbir zaman değiştirmez. Co-op Translator dağıtımları sağlamaz veya sağlayıcıları otomatik olarak değiştirmez.

Azure OpenAI v1 Chat Completions uç noktasında görsel girdisini, JSON nesne yanıtlarını ve düşük akıl yürütme düzeyini destekleyen bir dağıtım kullanın. Aşağıdaki örnekte GPT-6.1 Terra kullanılmıştır. Dağıtım adını Foundry'de seçtiğiniz adla değiştirin.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Küçük bir klasörde `translate -l ko -img --root-dir ./sample-images --concurrency 1` komutunu yeni görsellerle çalıştırın. Mevcut çeviriler kaynağa göre önbelleğe alınır; bu nedenle yalnızca sağlayıcıyı değiştirmek önbelleği yenilemez.

- Bu mod, ilk karenin tamamını yapılandırılmış Azure OpenAI dağıtımınıza gönderir. Ayrı OCR kurulumunu atlayabilir ve `AZURE_AI_SERVICE_*`ögesini eklemeyebilirsiniz. Standart Azure OpenAI yapılandırması ve sistem durumu denetimi için API sürümünü koruyun.
- Küçük bir görsel denemesi de dahil olmak üzere başlangıç denetimlerinden sonra, her görsel ve hedef dil için tek bir istek kaynak metni, çeviriyi ve dikdörtgenleri döndürür. Numaralı bir kimlik bilgisi kümesine geri dönüş, ek istekler doğurabilir. Her dağıtım aynı özellikleri desteklemelidir.
- İşleyici, değiştirilmemiş metni olduğu gibi bırakır. Eksik, geçersiz veya çökmüş dikdörtgenler ve tamamlanmamış yanıtlar, kaydedilmeden önce görselin başarısız olmasına neden olur. Açıkça belirtilen boş bir liste, orijinal metni korur.
- Yayımlamadan önce sonuçları inceleyin. Sözcükler doğru olsa bile küçük etiketler, döndürülmüş metinler, satırlara bölünmüş cümleler ve yakındaki simgeler yanlış yerlere konabilir.

## Ayrı görsel OCR'sini yapılandırma

Görsel çevirisi metni ve piksel çokgenlerini çıkarır, metni çevirir ve ardından çevrilmiş satırları kaynak görsele geri işler. Görselin tamamını yeniden oluşturmaz.

İsteğe bağlı ayrı OCR için **Document Intelligence Read** kullanımını API sürümüyle birlikte yapılandırın: `2024-11-30`. Bir Document Intelligence kaynağı veya bu API'yi destekleyen bir Foundry/Azure AI Services kaynağı kullanın. Şununla seçin: `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. OCR kimlik bilgileri, aşağıdakiler de dahil olmak üzere aynı `AZURE_AI_SERVICE_*` değişkenleri ve numaralı yedek kümelerini kullanır.

Kaynak PNG, JPEG ve WebP görselleri, işleyicinin piksel ızgarası değiştirilmeden OCR için PNG'ye dönüştürülür. Mevcut işleyicide olduğu gibi, animasyonlu görsellerin yalnızca ilk karesi çevrilir.

Document Intelligence'ı seçmek, Read bağlantısını doğrudan denetler.

Azure AI projenizde Azure AI Services anahtarını ve uç noktasını bulun.

![Azure AI Service bilgilerini bulma](../../../docs/assets/find-azure-ai-info.png)

Şunları kaydedin:

- Azure AI Service uç noktası
- Azure AI Service API anahtarı

## Ortam Değişkenleri

Kimlik bilgilerini `.env` dosyanıza veya CI gizli dizilerinize ekleyin.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Metin modeli yapılandırılabilir olmaya devam eder: Terra bir örnektir, sabit kodlanmış bir gereklilik değildir. Luna kullanmak için model ve dağıtım değişkenlerini kullanabileceğiniz Luna dağıtımına göre ayarlayın. Seçilen dağıtım, yapılandırılmış çeviri çıktısını desteklemeli ve her OCR satırı için bir çıktı sunmalıdır.

Ayrıca `azure_openai` seçili bırakıp aynı `AZURE_AI_SERVICE_*` kimlik bilgilerini yedek olarak yapılandırabilirsiniz. Azure OpenAI geçersiz veya kesilmiş bir görsel yanıtı döndürürse Co-op Translator yalnızca ilgili görsel ve dil için Document Intelligence Read ile yeniden dener ve çıkarılan satırları küçük gruplar hâlinde çevirir. OCR kimlik bilgileri yoksa özgün yanıt hatası bildirilir.

Önce yalnızca görsellerden oluşan küçük bir çeviri çalıştırması yapın:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Başarısız görseller, sıfırdan farklı bir kısmi hata CLI çıkış koduyla hata olarak bildirilir. Başarılı görünen orijinal kopyalarla değiştirilmezler ve sonraki çalıştırmada yeniden denenirler. Metin tanınmayan başarılı görsellerde orijinal görsel korunabilir. Açık başarı durumu kaydedilmeden önce oluşturulmuş görsel meta verileri bir kez yeniden işlenir; çünkü eski meta veriler başarısız bir orijinal görsel yedeğini tanımlıyor olabilir.

Co-op Translator ayrıca isteğe bağlı yedek kimlik bilgisi kümelerini de destekler. Tam bir sağlayıcı kümesini şu örneklerdeki gibi soneklerle çoğaltın: `_1` veya `_2`; bir yedek kümesindeki tüm değişkenler aynı soneki kullanmalıdır.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Sonraki Adımlar

- Yerel veya CI ortam değişkenlerini ayarlamak için [Yapılandırma](configuration.md) bölümüne dönün.
- Çeviri komutları için [CLI Başvurusu](cli.md) bölümünü kullanın.
- Çeviri çekme isteklerini otomatikleştirmek için [GitHub Actions](github-actions.md) kullanın.