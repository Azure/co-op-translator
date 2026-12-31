# GitHub Actions

Değiştirilen belgeleri otomatik olarak çevirmek ve oluşturulan çıktılarla bir çekme isteği açmak için GitHub Actions'ı kullanın.

Standart `GITHUB_TOKEN` kurulumuyla başlayın; kuruluş depoları için de ilke izin veriyorsa bu geçerlidir. Şu bölüme bakın: [GitHub App Kurulumu](#github-app-setup) kuruluşunuz bir App kimliği gerektiriyorsa veya sonraki iş akışlarının otomatik olarak çalıştırılmasına ihtiyacınız varsa.

**İnsan düzenlemeleri:** bu iş akışları, değiştirilen kaynak dosyaları baştan sona yeniden çevirir ve çevirilerinde düzenlenen ifadelerin üzerine yazabilir. Birleştirmeden önce her çekme isteğini inceleyin. Kabul edilen düzenlemelerin Markdown blok düzeyinde korunması için [Python API çeviri durumu sağlayıcısıyla](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## İlk README çeviri çekme isteğiniz

Tek bir kök `README.md` ve bir hedef dille başlayın. Bu iş akışı yalnızca Markdown'ı çevirdiğinden Azure AI Vision gerekmez.

1. Kopyalayın [translate-readme.yml](../../../docs/assets/workflows/translate-readme.yml) ([şablonu GitHub'da görüntüleyin](https://github.com/Azure/co-op-translator/blob/main/docs/assets/workflows/translate-readme.yml)) dosyasını `.github/workflows/translate-readme.yml` çevirmek istediğiniz depoya ekleyin ve deponun varsayılan dalına kaydedin. Şablon, CLI'ı aynı kaynak referansından yükleyen kök Action'ı `Azure/co-op-translator@main`kullanır. Tekrarlanabilir çalıştırmalar için incelenmiş bir commit'i sabitleyin.
2. Açın **Actions > Translate README > Run workflow**, bir dil seçin ve **Yalnızca önizleme** seçeneğini işaretli bırakın. Önizleme adımındaki belirteç tahminini inceleyin. Önizleme, model sağlayıcılarını çağırmaz, çeviri yazmaz veya çekme isteği oluşturmaz.
3. Bir [metin sağlayıcısı](#prerequisites)için gizli dizileri ekleyin ve **GitHub Actions'ın çekme isteği oluşturmasına ve onaylamasına izin ver** seçeneğini **Settings > Actions > General**. Şablon, işi için `contents: write` ve `pull-requests: write` izinlerini ister; her iş akışının varsayılan izinlerini değiştirmeniz gerekmez. Kuruluş ilkesi bu izinleri veya ayarı engelliyorsa, onaylanmış bir [GitHub App](#github-app-setup).
4. İş akışını yeniden çalıştırın ve **Yalnızca önizleme** seçeneğinin işaretini kaldırın. Önizleme yapar, çevirir, `co-op-review --readme-only`çalıştırır ve yalnızca çeviri ile inceleme başarılı olduktan sonra çeviri çekme isteği oluşturur veya günceller. İş akışı özeti, çekme isteğine bağlantı verir.
5. Çekme isteğindeki ifadeleri ve dosya değişikliklerini inceleyin, ardından hazır olduğunuzda birleştirin. İş akışı otomatik olarak birleştirme yapmaz.

Çekme isteği yalnızca `translations/<language>/README.md` ve dil meta verisi dosyasını içerir. Kaynak README değişmeden kalır ve diğer belgelere giden bağlantılar kaynak belgeleri göstermeye devam eder. Çekme isteğinin açıklamasında değiştirilen dosyalar ve yapısal inceleme sonuçları listelenir. Çeviri veya inceleme başarısız olursa iş akışı özetini ve başarısız adım günlüklerini inceleyin; çekme isteği oluşturulmaz. Değişiklik yoksa yeni bir çekme isteğine gerek yoktur.

**Kuruluş ve CI hakkında not:** GitHub App isteğe bağlıdır; kuruluş sahibi olmanın gereği değildir. Şu durumda `GITHUB_TOKEN`çekme isteği açma, güncelleme veya yeniden açmaya yönelik iş akışlarında, yazma erişimi olan bir kullanıcının **İş akışlarının çalıştırılmasını onayla**. seçeneğini belirlemesi gerekir. Bu belirteç, push iş akışlarını tetiklemez. Gözetimsiz sonraki CI çalıştırmaları için şu bölümlere bakın: [GitHub App Kurulumu](#github-app-setup) ve GitHub'ın [iş akışı tetikleme kuralları](https://docs.github.com/en/actions/how-tos/writing-workflows/choosing-when-your-workflow-runs/triggering-a-workflow).

## Ön koşullar

İş akışını oluşturmadan önce, çeviri çalıştırmanızın ihtiyaç duyduğu AI hizmeti gizli dizilerini yapılandırın.

Metin çevirisi için bir dil modeli sağlayıcısı gerekir:

- Azure OpenAI: `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL_NAME`, `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`, `AZURE_OPENAI_API_VERSION`
- OpenAI: `OPENAI_API_KEY`, `OPENAI_CHAT_MODEL_ID`ve isteğe bağlı olarak `OPENAI_ORG_ID` ve `OPENAI_BASE_URL`
- Anthropic: `ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL`ve isteğe bağlı olarak `ANTHROPIC_BASE_URL`

Görüntü çevirisinde varsayılan olarak GPT-6.1 Terra kullanılır. [İş akışlarını](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) içermeyecek şekilde yükseltmeden önce geçiş adımlarını inceleyin. Sağlayıcıyı geçersiz kılmak için `CO_OP_TRANSLATOR_VISION_PROVIDER`çeviri adımının `env` değerini ayarlayın.

- `azure_document_intelligence` şunu kullanır: `AZURE_AI_SERVICE_API_KEY` ve `AZURE_AI_SERVICE_ENDPOINT` gizli dizilerini metin sağlayıcınızınkilerle birlikte kullanın.
- `azure_openai` (varsayılan) yukarıdaki Azure OpenAI gizli dizilerini kullanır. Sohbet modelinden ayrı bir özel Terra dağıtımı için `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` değerini ayarlayın.
- `azure_computer_vision` kullanımdan kaldırılmıştır. Image Analysis 4.0, 25 Eylül 2028'de kullanımdan kalkacaktır.

Yerel yapılandırma ayrıntıları için [Yapılandırma](configuration.md) ve [Azure AI Kurulumu](azure-ai-setup.md) bölümlerine bakın.

## Standart Kurulum

README iş akışını denedikten sonra, bir deponun Markdown dosyalarını birden fazla dile çevirmek için bu kurulumu kullanın. Çekme isteği açmadan önce Markdown incelemesi çalıştırır ve Azure AI Vision gerektirmez.

### 1. Adım: Depo Gizli Dizilerini Ekleyin

Hedef deponuzda **Settings** > **Secrets and variables** > **Actions**, bölümünü açın ve iş akışınızın kullanacağı sağlayıcı gizli dizilerini ekleyin.

![Actions secrets'i seçin](../../../docs/assets/github-actions/select-setting-action.png)

### 2. Adım: İş Akışı İzinlerini Etkinleştirin

Şurayı açın: **Settings** > **Actions** > **General**.

bölümündeki **Workflow permissions**:

1. Şunu etkinleştirin: **GitHub Actions'ın çekme isteği oluşturmasına ve onaylamasına izin ver**.
2. Ayarı kaydedin.

Aşağıdaki iş, açıkça `contents: write` ve `pull-requests: write` izinlerini ister. Deponun varsayılan iş akışı izinlerini değiştirmeyin. Kuruluş ilkesi çekme isteği oluşturmayı engelliyorsa, onaylanmış bir [GitHub App](#github-app-setup).

### 3. Adım: İş Akışını Ekleyin

Oluşturun `.github/workflows/co-op-translator.yml`:

```yaml
name: Co-op Translator

on:
  push:
    branches:
      - main

jobs:
  co-op-translator:
    runs-on: ubuntu-latest
    env:
      TARGET_LANGUAGES: "es fr de"

    permissions:
      contents: write
      pull-requests: write

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: "3.11"

      - name: Install Co-op Translator
        run: |
          python -m pip install --upgrade pip
          pip install co-op-translator

      - name: Run Co-op Translator
        env:
          PYTHONIOENCODING: utf-8
          AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
          AZURE_OPENAI_ENDPOINT: ${{ secrets.AZURE_OPENAI_ENDPOINT }}
          AZURE_OPENAI_MODEL_NAME: ${{ secrets.AZURE_OPENAI_MODEL_NAME }}
          AZURE_OPENAI_CHAT_DEPLOYMENT_NAME: ${{ secrets.AZURE_OPENAI_CHAT_DEPLOYMENT_NAME }}
          AZURE_OPENAI_API_VERSION: ${{ secrets.AZURE_OPENAI_API_VERSION }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          OPENAI_ORG_ID: ${{ secrets.OPENAI_ORG_ID }}
          OPENAI_CHAT_MODEL_ID: ${{ secrets.OPENAI_CHAT_MODEL_ID }}
          OPENAI_BASE_URL: ${{ secrets.OPENAI_BASE_URL }}
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          ANTHROPIC_MODEL: ${{ secrets.ANTHROPIC_MODEL }}
          ANTHROPIC_BASE_URL: ${{ secrets.ANTHROPIC_BASE_URL }}
        run: |
          translate -l "$TARGET_LANGUAGES" -md -y

      - name: Review Markdown translations
        run: |
          python - <<'PY'
          import os
          from co_op_translator.api import run_review

          run_review(
              language_codes=os.environ["TARGET_LANGUAGES"].split(),
              markdown=True,
              notebook=False,
              output_format="github",
          )
          PY

      - name: Create Pull Request with translations
        uses: peter-evans/create-pull-request@v5
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          commit-message: "Update translations via Co-op Translator"
          title: "Update translations via Co-op Translator"
          body: |
            This PR updates translations for recent changes to the main branch.
            Markdown structure, freshness, and local links were reviewed.
            Review translation wording before merging.

            Generated by Co-op Translator.
          branch: update-translations
          base: main
          labels: translation, automated-pr
          delete-branch: true
          add-paths: |
            translations/
```

değerini projenizin ihtiyaç duyduğu dillerle değiştirin. İnceleme, çeviri adımıyla aynı şekilde yalnızca Markdown'ı denetlemek için Python API'sini kullanır. Çeviri veya inceleme hatası, çekme isteği oluşturulmadan önce işi durdurur. İş akışı çekme isteğini otomatik olarak birleştirmez. Büyük depolar için, iş akışının yalnızca belgeler değiştiğinde çalışması amacıyla `TARGET_LANGUAGES` ekleyin. `paths:` altına bir `on.push` filtresi

### İsteğe bağlı: not defterleri ve görüntüler

Not defterleri için çeviri komutuna `-nb` ekleyin ve inceleme adımında `notebook=True` ayarlayın. Görüntü metni için, çeviri adımına [sağlayıcı seçicisini ve gerekli gizli dizileri](#prerequisites) ekleyin; `env`alanına `-img` komutuna `translated_images/` ekleyin ve PR adımının `add-paths`alanına ekleyin. Çevrilmiş görüntüleri görsel olarak inceleyin; belirleyici inceleme, görüntü metnini veya dil doğruluğunu onaylamaz.

## GitHub App Kurulumu

Kuruluşunuz bir App kimliği gerektiriyorsa veya oluşturulan çekme isteğinin sonraki CI süreçlerini tetiklemesi gerekiyorsa, `GITHUB_TOKEN` onay adımı olmadan onaylanmış bir GitHub App kullanın. Bir App, kuruluş ilkelerini geçersiz kılmaz; yöneticiler App'in yüklenmesini ve izinlerini denetlemeye devam eder.

### 1. Adım: GitHub App Oluşturun veya Yükleyin

Varsa kuruluş tarafından sağlanan bir App'i kullanın veya şu izinlerle bir App oluşturun:/okuma/ **Contents** ve **Pull requests**. gerekli kuruluş onaylarını alarak hedef depoya yükleyin.

Şunları kaydedin:

- App ID
- Özel anahtar içeriği

Bunları depo gizli dizileri olarak kaydedin:

- `GH_APP_ID`
- `GH_APP_PRIVATE_KEY`

### 2. Adım: App Belirteci Oluşturun

Bu adımı mevcut çekme isteği adımının hemen öncesine ekleyin. README şablonunda, önizlemelerin ve başarısız çevirilerin App belirteci istememesi için aynı başarı koşulunu kullanın:

```yaml
      - name: Authenticate GitHub App
        id: generate_token
        if: ${{ !inputs.preview && steps.translate.outcome == 'success' && steps.review.outcome == 'success' }}
        uses: actions/create-github-app-token@v2
        with:
          app-id: ${{ secrets.GH_APP_ID }}
          private-key: ${{ secrets.GH_APP_PRIVATE_KEY }}
          permission-contents: write
          permission-pull-requests: write
```

Ardından yalnızca mevcut çekme isteği adımının `token` girdisini `${{ steps.generate_token.outputs.token }}`olarak değiştirin. Başarı koşulunu, dalı, PR açıklamasını ve `add-paths` değiştirmeyin. Belirteç varsayılan olarak geçerli depoyla sınırlandırılır. Standart kurulumu README şablonu yerine uyarlarken yukarıdaki `if` öğesini çıkarın: bu iş akışı varsayılan başarı koşulunu kullanır; dolayısıyla belirteç oluşturma ve PR oluşturma yalnızca çeviri ve inceleme başarılı olduktan sonra çalışır.

Yükleme ve belirteç izinleri için resmi [create-github-app-token Action](https://github.com/actions/create-github-app-token/tree/v2) belgelerine bakın.

## Çalıştırıcı Sınırları

GitHub tarafından barındırılan çalıştırıcıların azami iş süresi sınırlıdır. Büyük depolar veya çok sayıda hedef dil bu sınırı aşabilir.

Büyük çeviri iş yükleri için:

- Her çalıştırmada daha az dil çevirin.
- Şu tür içerik işaretlerini kullanın: `-md`, `-nb`veya `-img`.
- Depo boyutu ya da model gecikmesi, barındırılan çalıştırıcıları güvenilmez kılıyorsa kendi kendine barındırılan bir çalıştırıcı kullanın.

## CI'da İnceleme

Bir çekme isteğinin, LLM veya Vision sağlayıcılarını çağırmadan oluşturulan çevirileri doğrulamasını istediğinizde `co-op-review` kullanın.

```yaml
      - name: Review translated outputs
        run: |
          co-op-review --changed-from "origin/${{ github.base_ref }}" --format github
```

`co-op-review` belirleyici bir beta inceleme komutudur. Denetimleri ve çıktı şeması zaman içinde değişebilir; ancak dosyalara yazmadığı ve model sağlayıcılarını çağırmadığı için CI'da güvenle kullanılacak şekilde tasarlanmıştır.