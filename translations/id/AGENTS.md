# AGENTS.md

## Ikhtisar Proyek

Co‑op Translator adalah alat baris perintah Python dan alur kerja GitHub Actions yang menerjemahkan file Markdown, notebook Jupyter, dan teks dalam gambar ke berbagai bahasa. Alat ini mengatur hasil dalam folder khusus bahasa dan menjaga agar terjemahan tetap selaras dengan konten sumber. Proyek ini disusun sebagai pustaka yang dikelola dengan Poetry dan menyediakan titik masuk CLI.

### Ikhtisar arsitektur

- Titik masuk CLI (`translate`, `migrate-links`, `evaluate`) memanggil CLI terpadu yang mengarahkan proses ke alur penerjemahan, migrasi tautan, dan evaluasi.
- Pemuat konfigurasi membaca `.env` dan mendeteksi penyedia LLM secara otomatis (Azure OpenAI atau OpenAI) serta, jika diminta, penyedia penerjemahan gambar yang dikonfigurasi.
- Inti penerjemahan menangani Markdown dan notebook; alur kerja visi mengekstrak teks dari gambar ketika `-img` digunakan.
- Hasil diatur ke dalam `translations/<lang>/` untuk teks dan `translated_images/` untuk gambar, dengan mempertahankan struktur aslinya.

### Teknologi dan kerangka kerja utama

- Python 3.11–3.14, Poetry untuk pengemasan
- CLI: `click`
- LLM/SDK AI: Azure OpenAI, OpenAI, Semantic Kernel, Microsoft Agent Framework
- Visi: Azure AI Vision, Document Intelligence Read, atau Azure OpenAI
- HTTP dan data: `httpx`, `pydantic`
- Pengolahan gambar: `pillow`, `opencv-python`, `matplotlib`
- Peralatan: `pytest`, `black`, `ruff`

## Perintah Penyiapan

### Prasyarat

- Python 3.11–3.14
- Langganan Azure (opsional, untuk layanan Azure AI)
- Akses internet untuk LLM/API Visi (misalnya, Azure OpenAI/OpenAI, Azure AI Vision)

### Opsi A: Poetry (disarankan)

```bash
# From repository root
pip install poetry
poetry install

# Run any command via Poetry
poetry run translate --help
```

### Opsi B: pip/venv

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

## Penggunaan oleh Pengguna Akhir

### Docker (image yang dipublikasikan)

```bash
# Pull public image from GHCR
docker pull ghcr.io/azure/co-op-translator:latest

# Run with current folder mounted and .env provided (Bash/Zsh)
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "fr es" -md

# PowerShell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "fr es" -md
```

Catatan:
- Titik masuk default adalah `translate`. Ganti dengan `--entrypoint migrate-links` untuk migrasi tautan.
- Pastikan visibilitas paket GHCR disetel ke Public agar dapat diunduh secara anonim.

### CLI (pip)

```bash
pip install co-op-translator
translate -l "fr es" -md
```

### Konfigurasi lingkungan

Buat file `.env` di root repositori dan berikan kredensial/endpoint untuk model bahasa pilihan Anda dan (opsional) layanan visi. Untuk penyiapan khusus penyedia, lihat `docs/azure-ai-setup.md`.

### Variabel Lingkungan yang Wajib

Setidaknya satu penyedia LLM harus dikonfigurasi. Untuk penerjemahan gambar, konfigurasi penyedia visi.

- Azure OpenAI (penerjemahan teks):
  - `AZURE_OPENAI_API_KEY`
  - `AZURE_OPENAI_ENDPOINT`
  - `AZURE_OPENAI_MODEL_NAME`
  - `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME`
  - `AZURE_OPENAI_API_VERSION`

- OpenAI (alternatif penerjemahan teks):
  - `OPENAI_API_KEY`
  - `OPENAI_ORG_ID` (opsional)
  - `OPENAI_CHAT_MODEL_ID` (wajib saat menggunakan penyedia OpenAI)
  - `OPENAI_BASE_URL` (opsional; default-nya adalah `https://api.openai.com/v1`)

- Pilih penyedia penerjemahan gambar saat menggunakan `-img`.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_openai` (default) menggunakan GPT-6.1 Terra di Azure OpenAI untuk pengenalan dan penerjemahan. Mode ini memerlukan masukan gambar, mode JSON, dan upaya penalaran rendah. Jangan sertakan kredensial OCR terpisah dalam mode ini.
  - `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` memilih Document Intelligence Read (`2024-11-30`). Hanya yang eksplisit `azure_computer_vision` menggunakan Image Analysis yang sudah usang.
  - `AZURE_AI_SERVICE_API_KEY` (lebih disarankan) atau yang lama `AZURE_SUBSCRIPTION_KEY`
  - `AZURE_AI_SERVICE_ENDPOINT`

Contoh `.env` cuplikan:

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

Catatan:

- Alat ini mendeteksi penyedia LLM yang tersedia secara otomatis; konfigurasi Azure OpenAI atau OpenAI.
- OCR terpisah memerlukan keduanya `AZURE_AI_SERVICE_API_KEY` dan `AZURE_AI_SERVICE_ENDPOINT`.
- CLI akan menampilkan pesan kesalahan yang jelas jika variabel wajib tidak tersedia.

## Alur Kerja Pengembangan

- Kode sumber berada di `src/co_op_translator`; pengujian berada di `tests/`.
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

Lihat dokumentasi penggunaan tambahan di `docs/`.

## Petunjuk Pengujian

Jalankan pengujian dari root repositori. Beberapa pengujian mungkin memerlukan kredensial API; lewati pengujian tersebut jika perlu.

```bash
# Run full test suite
pytest

# Skip tests that require live API keys
pytest -m "not api_key_required"

# Run a subset
pytest tests/co_op_translator -k "name_substring"
```

Cakupan opsional (memerlukan `coverage`):

```bash
coverage run -m pytest -m "not api_key_required"
coverage html  # outputs to ./htmlcov
```

## Panduan Gaya Kode

- Pemformat: Black (dikonfigurasi di `pyproject.toml`, panjang baris 88)
- Linter: Ruff (dikonfigurasi di `pyproject.toml`, panjang baris 120)
- Pemeriksaan tipe: mypy (konfigurasi tersedia; aktifkan jika terpasang)

Perintah:

```bash
# Via Poetry
poetry run black .
poetry run ruff check .
poetry run ruff check . --fix   # safe auto‑fixes

# Or with global tools
black .
ruff check .
```

Atur kode sumber Python di `src/`, pengujian di `tests/`, dan utamakan impor eksplisit dalam namespace paket (`co_op_translator.*`).

## Build dan Penerapan

Artefak build dipublikasikan ke `dist/`.

```bash
# Build (Poetry)
poetry build

# Local install of the built wheel
pip install dist/*.whl
```

Otomatisasi melalui GitHub Actions didukung; lihat:

- `docs/github-actions.md`

### Image Kontainer (GHCR)

- Image resmi: `ghcr.io/azure/co-op-translator:<tag>`
- Tag: `latest` (di main), tag semantik seperti `vX.Y.Z`, dan tag `sha` tag
- Multiarsitektur: `linux/amd64, linux/arm64` didukung melalui Buildx
- Pola Dockerfile: buat wheel dependensi di tahap builder (dengan `build-essential` dan `python3-dev`) lalu instal dari wheelhouse lokal saat runtime (`pip install --no-index --find-links=/wheels`)
- Alur kerja: `.github/workflows/docker-publish.yml` membangun dan mengirim ke GHCR

## Pertimbangan Keamanan

- Simpan kunci API dan endpoint di `.env` atau penyimpanan rahasia CI Anda; jangan pernah commit rahasia.
- Untuk penerjemahan gambar, gunakan kredensial penyedia visi yang dipilih.
- Validasi kuota penyedia/dan batas laju saat menjalankan penerjemahan dalam jumlah besar.

## Panduan Pull Request

### Sebelum Mengirimkan

1. **Uji perubahan Anda:**
   - Jalankan notebook yang terdampak hingga selesai
   - Pastikan semua sel dijalankan tanpa kesalahan
   - Pastikan hasilnya sesuai

2. **Pembaruan dokumentasi:**
   - Perbarui `README.md` jika menambahkan konsep baru
   - Tambahkan komentar di notebook untuk kode yang kompleks
   - Pastikan sel Markdown menjelaskan tujuannya

3. **Perubahan file:**
   - Hindari melakukan commit terhadap `.env` file (gunakan `.env.example`)
   - Jangan commit `venv/` atau `__pycache__/` direktori
   - Pertahankan keluaran notebook jika menunjukkan konsep
   - Hapus file sementara dan notebook cadangan (`*-backup.ipynb`)

4. **Gaya dan pemformatan:**
   - Ikuti panduan gaya dan pemformatan
   - Jalankan `poetry run black .` dan `poetry run ruff check .` untuk memeriksa masalah gaya dan pemformatan

5. **Tambahkan/perbarui pengujian dan bantuan CLI:**
   - Tambahkan atau perbarui pengujian saat mengubah perilaku
   - Pastikan bantuan CLI selaras dengan perubahan


### Pesan commit dan strategi penggabungan

Kami menggunakan Squash and Merge secara default. Pesan commit squash akhir harus mengikuti format berikut:

```bash
<type>: <description> (#<PR number>)
```

Jenis yang diizinkan:
- `Docs` — pembaruan dokumentasi
- `Build` — sistem build, dependensi, konfigurasi/CI
- `Core` — fungsionalitas inti dan fitur (misalnya, `src/co_op_translator/core`)

Contoh:
- `Docs: Update installation instructions for clarity (#50)`
- `Core: Improve handling of image translation (#60)`

Catatan:
- Judul PR sering diawali secara otomatis berdasarkan label; pastikan awalan yang dihasilkan sudah benar.

### Format Judul PR

Gunakan judul yang jelas dan ringkas. Utamakan struktur yang sama dengan commit squash akhir:
- `Docs: Update installation instructions for clarity`
- `Core: Improve handling of image translation`

## Debugging dan Pemecahan Masalah

- Masalah umum dan solusinya: `docs/troubleshooting.md`
- Bahasa yang didukung dan catatan (termasuk font/masalah yang diketahui): `docs/supported-languages.md`
- Untuk masalah tautan di notebook, jalankan kembali: `migrate-links -l "all" -y`

## Catatan untuk Agen

- Utamakan Poetry untuk lingkungan yang dapat direproduksi; jika tidak, gunakan `requirements.txt`.
- Saat menjalankan CLI di CI, berikan rahasia yang diperlukan melalui variabel lingkungan atau `.env` injeksi.
- Bagi pengguna monorepo, repositori ini berfungsi sebagai paket mandiri; koordinasi subpaket tidak diperlukan.

- Panduan multiarsitektur: pertahankan `linux/arm64` saat pengguna ARM (Apple Silicon/server ARM) menjadi sasaran; jika tidak, `linux/amd64` saja sudah cukup demi kesederhanaan.
- Arahkan pengguna ke Docker Quick Start di `README.md` jika mereka lebih memilih penggunaan kontainer; sertakan varian Bash dan PowerShell karena perbedaan dalam penulisan tanda kutip.