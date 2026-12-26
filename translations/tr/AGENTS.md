# AGENTS.md

## Proje Genel Bakışı

Co‑op Translator, Markdown dosyalarını, Jupyter not defterlerini ve görsellerdeki metinleri birden çok dile çeviren bir Python komut satırı aracıdır ve GitHub Actions iş akışıdır. Çıktıları dile özgü klasörlerde düzenler ve çevirileri kaynak içerikle eşzamanlı tutar. Proje, Poetry ile yönetilen bir kitaplık ve CLI giriş noktaları olarak yapılandırılmıştır.

### Mimariye genel bakış

- CLI giriş noktaları (`translate`, `migrate-links`, `evaluate`) çeviri, bağlantı taşıma ve değerlendirme akışlarına yönlendiren birleşik bir CLI'yi çağırır.
- Yapılandırma yükleyicisi `.env` okur ve LLM sağlayıcısını otomatik algılar (Azure OpenAI veya OpenAI) ve istenirse yapılandırılmış görüntü çevirisi sağlayıcısını da algılar.
- Çeviri çekirdeği Markdown ve not defterlerini işler; görsellerden metin çıkarmak için görüntü işleme hattı `-img` kullanılır.
- Çıktılar `translations/<lang>/` metin, `translated_images/` görseller için ayrı klasörlerde düzenlenir ve özgün yapı korunur.

### Temel teknolojiler ve çerçeveler

- Python 3.11–3.14, paketleme için Poetry
- CLI: `click`
- LLM/Yapay zekâ SDK'ları: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Görüntü işleme: Azure AI Vision, Document Intelligence Read veya Azure OpenAI
- HTTP ve veri: `httpx`, `pydantic`
- Görüntü işleme: `pillow`, `opencv-python`, `matplotlib`
- Araçlar: `pytest`, `black`, `ruff`

## Kurulum Komutları

### Ön koşullar

- Python 3.11–3.14
- Azure aboneliği (Azure AI hizmetleri için isteğe bağlı)
- LLM için internet erişimi/Görüntü işleme API'leri (ör. Azure OpenAI/OpenAI, Azure AI Vision)

### Seçenek A: Poetry (önerilir)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Seçenek B: pip/venv

```bash
# Create & activate virtual environment
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional) Editable install for local development
pip install -e .
```

## Son Kullanıcı Kullanımı

### Docker (yayımlanmış imaj)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Notlar:
- Varsayılan giriş noktası `translate`ile geçersiz kılınabilir `--entrypoint migrate-links` bağlantı taşıma için.
- Anonim çekme işlemleri için GHCR paket görünürlüğünün Public olduğundan emin olun.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Ortam yapılandırması

Bir `.env` dosyasını depo kökünde oluşturun ve kimlik bilgilerini sağlayın/seçtiğiniz dil modeli için uç noktaları ve (isteğe bağlı olarak) görüntü işleme hizmetini yapılandırın. Sağlayıcıya özgü kurulum için bkz. `docs/azure-ai-setup.md`.

### Gerekli Ortam Değişkenleri

En az bir LLM sağlayıcısı yapılandırılmalıdır. Görüntü çevirisi için bir görüntü işleme sağlayıcısı yapılandırın.

- Azure OpenAI (metin çevirisi):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (metin çevirisi alternatifi):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (isteğe bağlı)
  - `OPENAI_CHAT_MODEL_ID` (OpenAI sağlayıcısı kullanılırken gerekli)
  - `OPENAI_BASE_URL` (isteğe bağlı; varsayılanı `https://api.openai.com/v1`)

- Görüntü çevirisi için sağlayıcı kullanırken bir görüntü çevirisi sağlayıcısı seçin `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (varsayılan) Azure OpenAI üzerinde GPT-6.1 Terra'yı hem tanıma hem de çeviri için kullanır. Görüntü girdisi, JSON modu ve düşük akıl yürütme düzeyi gerektirir. Bu modda ayrı OCR kimlik bilgilerini belirtmeyin.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` Document Intelligence Read'i seçer (`2024-11-30`)Yalnızca açıkça belirtilen `azure_computer_vision` kullanımdan kaldırılmış Image Analysis'i kullanır.
  - `AZURE_AI_SERVICE_API_KEY` (tercih edilir) veya eski `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Örnek `.env` parçası:

```bash
# Custom Terra deployment for image translation
AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME="<your-terra-deployment>"

# Azure OpenAI (primary option)
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<your-azure-openai>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# OpenAI (alternative option)
OPENAI_API_KEY="..."
OPENAI_ORG_ID="..."            # optional
OPENAI_CHAT_MODEL_ID="gpt-4o"   # required when using OpenAI
OPENAI_BASE_URL="https://api.openai.com/v1" # optional
```

Notlar:

- Araç, kullanılabilir LLM sağlayıcısını otomatik algılar; Azure OpenAI veya OpenAI'yi yapılandırın.
- Ayrı OCR için hem `AZURE_AI_SERVICE_API_KEY` hem de `AZURE_AI_SERVICE_ENDPOINT`.
- gerekli değişkenler eksikse CLI anlaşılır bir hata verir.

## Geliştirme İş Akışı

- Kaynak kodu şu konumda bulunur: `src/co_op_translator`; testler şu konumda: `tests/`.
- Birincil CLI'ler (giriş noktaları aracılığıyla yüklenir):

```bash
# Translate content to one or more languages (space‑separated codes)
translate -l "fr es de"

# Restrict by content type
translate -l "ja" -md            # only Markdown
translate -l "ko" -nb            # only notebooks
translate -l "zh" -md -img       # Markdown + images

# Update links in previously translated notebooks/Markdown
migrate-links -l "all" -y
```

Ek kullanım belgeleri için bkz. `docs/`.

## Test Talimatları

Testleri depo kökünden çalıştırın. Bazı testler API kimlik bilgileri gerektirebilir; gerektiğinde bu testleri atlayın.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

İsteğe bağlı kapsam (gerektirir `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Kod Stili Yönergeleri

- Biçimlendirici: Black (şurada yapılandırılmıştır: `pyproject.toml`satır uzunluğu 88)
- Linter: Ruff (şurada yapılandırılmıştır: `pyproject.toml`satır uzunluğu 120)
- Tür denetimleri: mypy (yapılandırması mevcut; yüklüyse etkinleştirin)

Komutlar:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Python kaynaklarını şu konumda düzenleyin: `src/`, testleri şu konumda: `tests/`ve paket ad alanı içinde açık içe aktarmaları tercih edin (`co_op_translator.*`).

## Derleme ve Dağıtım

Derleme yapıtları şu konumda yayımlanır: `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

GitHub Actions üzerinden otomasyon desteklenir; bkz.:

- `docs/github-actions.md`

### Kapsayıcı İmajı (GHCR)

- Resmî imaj: `ghcr.io/azure/co-op-translator:<tag>`
- Etiketler: `latest` (main dalında)şu tür anlamsal etiketler: `vX.Y.Z`ve bir `sha` etiketi
- Çoklu mimari: `linux/amd64, linux/arm64` Buildx aracılığıyla desteklenir
- Dockerfile kalıbı: bağımlılık wheel'larını builder aşamasında derleyin (ile `build-essential` ve `python3-dev`) runtime aşamasında yerel wheelhouse'tan yükleyin (`pip install --no-index --find-links=/wheels`)
- İş akışı: `.github/workflows/docker-publish.yml` GHCR'ye derler ve gönderir

## Güvenlik Hususları

- API anahtarlarını ve uç noktalarını şu konumda tutun: `.env` veya CI gizli bilgiler deposunda; gizli bilgileri asla commit etmeyin.
- Görüntü çevirisi için seçilen görüntü işleme sağlayıcısına ait kimlik bilgilerini kullanın.
- Sağlayıcı kotalarını doğrulayın/büyük çeviri grupları çalıştırırken hız sınırlarını göz önünde bulundurun.

## Pull Request Yönergeleri

### Göndermeden Önce

1. **Değişikliklerinizi test edin:**
   - Etkilenen not defterlerini baştan sona çalıştırın
   - Tüm hücrelerin hatasız çalıştığını doğrulayın
   - Çıktıların uygun olduğunu kontrol edin

2. **Dokümantasyon güncellemeleri:**
   - Güncelleyin `README.md` yeni kavramlar ekliyorsanız
   - Karmaşık kodlar için not defterlerine yorum ekleyin
   - Markdown hücrelerinin amacı açıkladığından emin olun

3. **Dosya değişiklikleri:**
   - commit etmeyin `.env` dosyalarını (kullanın `.env.example`)
   - Commit etmeyin `venv/` veya `__pycache__/` dizinlerini
   - Kavramları gösterdiklerinde not defteri çıktılarını koruyun
   - Geçici dosyaları ve yedek not defterlerini kaldırın (`*-backup.ipynb`)

4. **Stil ve biçimlendirme:**
   - Stil ve biçimlendirme yönergelerine uyun
   - çalıştırın `poetry run black .` ve `poetry run ruff check .` stil ve biçimlendirme sorunlarını denetlemek için

5. **Ekleyin/testleri ve CLI yardımını güncelleyin:**
   - Davranışı değiştirirken test ekleyin veya güncelleyin
   - CLI yardımını değişikliklerle tutarlı tutun


### Commit mesajı ve birleştirme stratejisi

Varsayılan olarak Squash and Merge kullanıyoruz. Son squash commit mesajı şu biçimde olmalıdır:

```bash
<type>: <description> (#<PR number>)
```

İzin verilen türler:
- `Docs` — dokümantasyon güncellemeleri
- `Build` — derleme sistemi, bağımlılıklar, yapılandırma/CI
- `Core` — temel işlevler ve özellikler (ör. `src/co_op_translator/core`)

Örnekler:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Notlar:
- PR başlıklarına etiketlere göre çoğu zaman otomatik önek eklenir; oluşturulan önekin doğru olduğunu doğrulayın.

### PR Başlık Biçimi

Açık ve öz başlıklar kullanın. Son squash commit'iyle aynı yapıyı tercih edin:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Hata Ayıklama ve Sorun Giderme

- Yaygın sorunlar ve çözümleri: `docs/troubleshooting.md`
- Desteklenen diller ve notlar (yazı tipleri dahil/bilinen sorunlar): `docs/supported-languages.md`
- Not defterlerindeki bağlantı sorunları için yeniden çalıştırın: `migrate-links -l "all" -y`

## Temsilcilere Yönelik Notlar

- Tekrarlanabilir ortamlar için Poetry'yi tercih edin; aksi takdirde şunu kullanın: `requirements.txt`.
- CI'da CLI'leri çağırırken gerekli gizli bilgileri ortam değişkenleri veya `.env` enjeksiyonu aracılığıyla sağlayın.
- Monorepo kullanıcıları için bu depo bağımsız bir paket işlevi görür; alt paket koordinasyonu gerekmez.

- Çoklu mimari yönergeleri: şunu koruyun: `linux/arm64` ARM kullanıcıları (Apple Silicon/ARM sunucuları) hedefse; aksi takdirde `linux/amd64` yalnızca kullanmak basitlik açısından kabul edilebilir.
- Konteyner kullanmayı tercih eden kullanıcıları Docker Quick Start'a yönlendirin: `README.md` tırnak işaretleme farklılıkları nedeniyle Bash ve PowerShell varyantlarını ekleyin.