# AGENTS.md

## Gambaran Keseluruhan Projek

Co‑op Translator ialah alat baris perintah Python dan aliran kerja GitHub Actions yang menterjemah fail Markdown, buku nota Jupyter dan teks imej ke dalam berbilang bahasa. Alat ini menyusun output dalam folder khusus bahasa dan memastikan terjemahan disegerakkan dengan kandungan sumber. Projek ini distrukturkan sebagai pustaka yang diuruskan oleh Poetry dengan titik masuk CLI.

### Gambaran keseluruhan seni bina

- Titik masuk CLI (`translate`, `migrate-links`, `evaluate`) memanggil CLI bersepadu yang mengarahkan aliran kerja terjemahan, pemindahan pautan dan penilaian.
- Pemuat konfigurasi membaca `.env` dan mengesan secara automatik penyedia LLM (Azure OpenAI atau OpenAI) serta, jika diminta, penyedia terjemahan imej yang dikonfigurasikan.
- Teras terjemahan mengendalikan Markdown dan buku nota; saluran paip visi mengekstrak teks daripada imej apabila `-img` digunakan.
- Output disusun dalam `translations/<lang>/` untuk teks dan `translated_images/` untuk imej, dengan mengekalkan struktur asal.

### Teknologi dan rangka kerja utama

- Python 3.11–3.14, Poetry untuk pembungkusan
- CLI: `click`
- LLM/SDK AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Visi: Azure AI Vision, Document Intelligence Read atau Azure OpenAI
- HTTP dan data: `httpx`, `pydantic`
- Pengimejan: `pillow`, `opencv-python`, `matplotlib`
- Peralatan: `pytest`, `black`, `ruff`

## Arahan Persediaan

### Prasyarat

- Python 3.11–3.14
- Langganan Azure (pilihan, untuk perkhidmatan Azure AI)
- Akses Internet untuk LLM/API Visi (cth., Azure OpenAI/OpenAI, Azure AI Vision)

### Pilihan A: Poetry (disyorkan)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Pilihan B: pip/venv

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

## Penggunaan Pengguna Akhir

### Docker (imej yang diterbitkan)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Nota:
- Titik masuk lalai ialah `translate`. Gantikan dengan `--entrypoint migrate-links` untuk pemindahan pautan.
- Pastikan keterlihatan pakej GHCR ditetapkan kepada Public untuk muat turun tanpa nama.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfigurasi persekitaran

Cipta fail `.env` di akar repositori dan berikan kelayakan/titik akhir untuk model bahasa yang anda pilih dan (secara pilihan) perkhidmatan visi. Untuk persediaan khusus penyedia, lihat `docs/azure-ai-setup.md`.

### Pemboleh Ubah Persekitaran yang Diperlukan

Sekurang-kurangnya satu penyedia LLM mesti dikonfigurasikan. Untuk terjemahan imej, konfigurasikan penyedia visi.

- Azure OpenAI (terjemahan teks):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (pilihan lain untuk terjemahan teks):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (pilihan)
  - `OPENAI_CHAT_MODEL_ID` (diperlukan apabila menggunakan penyedia OpenAI)
  - `OPENAI_BASE_URL` (pilihan; lalainya ialah `https://api.openai.com/v1`)

- Pilih penyedia terjemahan imej apabila menggunakan `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (lalai) menggunakan GPT-6.1 Terra pada Azure OpenAI untuk pengecaman dan terjemahan. Ia memerlukan input imej, mod JSON dan usaha penaakulan yang rendah. Jangan sertakan kelayakan OCR berasingan dalam mod ini.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` memilih Document Intelligence Read (`2024-11-30`). Hanya `azure_computer_vision` yang dinyatakan secara jelas menggunakan Image Analysis yang tidak lagi disyorkan.
  - `AZURE_AI_SERVICE_API_KEY` (diutamakan) atau yang legasi `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Contoh `.env` petikan:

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

Nota:

- Alat ini mengesan secara automatik penyedia LLM yang tersedia; konfigurasikan sama ada Azure OpenAI atau OpenAI.
- OCR berasingan memerlukan kedua-dua `AZURE_AI_SERVICE_API_KEY` dan `AZURE_AI_SERVICE_ENDPOINT`.
- CLI akan memaparkan ralat yang jelas jika pemboleh ubah yang diperlukan tiada.

## Aliran Kerja Pembangunan

- Kod sumber berada di bawah `src/co_op_translator`; ujian berada di bawah `tests/`.
- CLI Utama (dipasang melalui titik masuk):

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

Lihat dokumentasi penggunaan tambahan dalam `docs/`.

## Arahan Pengujian

Jalankan ujian dari akar repositori. Sesetengah ujian mungkin memerlukan kelayakan API; langkau ujian tersebut jika perlu.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Liputan pilihan (memerlukan `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Garis Panduan Gaya Kod

- Pemformat: Black (dikonfigurasikan dalam `pyproject.toml`, panjang baris 88)
- Penganalisis kod: Ruff (dikonfigurasikan dalam `pyproject.toml`, panjang baris 120)
- Pemeriksaan jenis: mypy (konfigurasi tersedia; dayakan jika dipasang)

Arahan:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Susun kod sumber Python di bawah `src/`, ujian di bawah `tests/`, dan utamakan import eksplisit dalam ruang nama pakej (`co_op_translator.*`).

## Binaan dan Penggunaan

Artifak binaan diterbitkan ke `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Automasi melalui GitHub Actions disokong; lihat:

- `docs/github-actions.md`

### Imej Kontena (GHCR)

- Imej rasmi: `ghcr.io/azure/co-op-translator:<tag>`
- Tag: `latest` (pada main), tag semantik seperti `vX.Y.Z`, dan tag `sha` tag
- Berbilang seni bina: `linux/amd64, linux/arm64` disokong melalui Buildx
- Corak Dockerfile: bina roda kebergantungan dalam pembina (dengan `build-essential` dan `python3-dev`) serta pasang daripada wheelhouse setempat dalam persekitaran masa jalan (`pip install --no-index --find-links=/wheels`)
- Aliran kerja: `.github/workflows/docker-publish.yml` membina dan menolak ke GHCR

## Pertimbangan Keselamatan

- Simpan kunci API dan titik akhir dalam `.env` atau stor rahsia CI anda; jangan sekali-kali komitkan rahsia.
- Untuk terjemahan imej, gunakan kelayakan bagi penyedia visi yang dipilih.
- Sahkan kuota penyedia/dan had kadar semasa menjalankan kelompok terjemahan yang besar.

## Garis Panduan Permintaan Tarik

### Sebelum Menghantar

1. **Uji perubahan anda:**
   - Jalankan buku nota yang terjejas sepenuhnya
   - Sahkan bahawa semua sel dilaksanakan tanpa ralat
   - Pastikan output sesuai

2. **Kemas kini dokumentasi:**
   - Kemas kini `README.md` jika menambah konsep baharu
   - Tambahkan ulasan dalam buku nota untuk kod yang kompleks
   - Pastikan sel Markdown menerangkan tujuannya

3. **Perubahan fail:**
   - Elakkan daripada mengkomitkan `.env` fail (gunakan `.env.example`)
   - Jangan komitkan `venv/` atau `__pycache__/` direktori
   - Kekalkan output buku nota apabila ia menunjukkan konsep
   - Buang fail sementara dan buku nota sandaran (`*-backup.ipynb`)

4. **Gaya dan pemformatan:**
   - Ikuti garis panduan gaya dan pemformatan
   - Jalankan `poetry run black .` dan `poetry run ruff check .` untuk menyemak isu gaya dan pemformatan

5. **Tambah/kemas kini ujian dan bantuan CLI:**
   - Tambah atau kemas kini ujian apabila mengubah tingkah laku
   - Pastikan bantuan CLI selaras dengan perubahan


### Mesej komit dan strategi penggabungan

Kami menggunakan Squash and Merge sebagai kaedah lalai. Mesej komit squash akhir hendaklah mengikut format berikut:

```bash
<type>: <description> (#<PR number>)
```

Jenis yang dibenarkan:
- `Docs` — kemas kini dokumentasi
- `Build` — sistem binaan, kebergantungan, konfigurasi/CI
- `Core` — fungsi teras dan ciri (cth., `src/co_op_translator/core`)

Contoh:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Nota:
- Tajuk PR sering diawali secara automatik berdasarkan label; sahkan bahawa awalan yang dijana adalah betul.

### Format Tajuk PR

Gunakan tajuk yang jelas dan ringkas. Utamakan struktur yang sama seperti komit squash akhir:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Penyahpepijatan dan Penyelesaian Masalah

- Isu lazim dan penyelesaiannya: `docs/troubleshooting.md`
- Bahasa yang disokong dan nota (termasuk fon/isu yang diketahui): `docs/supported-languages.md`
- Untuk isu pautan dalam buku nota, jalankan semula: `migrate-links -l "all" -y`

## Nota untuk Ejen

- Utamakan Poetry untuk persekitaran yang boleh dihasilkan semula; jika tidak, gunakan `requirements.txt`.
- Apabila menggunakan CLI dalam CI, berikan rahsia yang diperlukan melalui pemboleh ubah persekitaran atau `.env` suntikan.
- Bagi pengguna monorepo, repositori ini bertindak sebagai pakej kendiri; penyelarasan subpakej tidak diperlukan.

- Panduan berbilang seni bina: kekalkan `linux/arm64` apabila pengguna ARM (Apple Silicon/pelayan ARM) menjadi sasaran; jika tidak, `linux/amd64` sahaja sudah memadai demi kesederhanaan.
- Arahkan pengguna ke Docker Quick Start dalam `README.md` apabila mereka lebih suka menggunakan kontena; sertakan varian Bash dan PowerShell kerana perbezaan pemetikan.