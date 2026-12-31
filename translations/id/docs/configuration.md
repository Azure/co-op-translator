# Konfigurasi

Co-op Translator memerlukan satu penyedia model bahasa. Terjemahan gambar juga memerlukan penyedia [gambar](#azure-ai-vision).

Konfigurasi dibaca dari variabel lingkungan. Untuk proyek lokal, tempatkan variabel tersebut dalam `.env` berkas di root proyek.

Untuk penyiapan sumber daya Azure, lihat [Penyiapan Azure AI](azure-ai-setup.md).

## Penyiapan runtime lokal

Gunakan lingkungan virtual sebelum menjalankan CLI secara lokal. Co-op Translator mendukung Python 3.11 hingga 3.14.

Untuk penggunaan CLI biasa, instal paket yang dipublikasikan di dalam lingkungan virtual:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install co-op-translator
translate --help
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install co-op-translator
translate --help
```

### Pengembangan repositori

Untuk pengembangan repositori, instal dependensi dari root proyek:

```bash
poetry install
poetry run translate --help
```

Setelah CLI tersedia, konfigurasi satu penyedia model bahasa di `.env`.

## Pemilihan penyedia

Alat ini mendeteksi penyedia secara otomatis dengan urutan berikut:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Penerjemahan memerlukan kredensial penyedia, kecuali untuk pratinjau seperti `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, dan `run_review` adalah operasi pemeliharaan deterministik yang tidak memerlukan kredensial penyedia.

## Backend klien model

Mulai Co-op Translator 0.22.0, Azure OpenAI, OpenAI, dan Anthropic menggunakan Microsoft Agent Framework secara default. Tidak diperlukan pengaturan backend untuk penggunaan biasa.

Semantic Kernel untuk sementara tetap tersedia demi kompatibilitas. Untuk memilihnya secara eksplisit, tetapkan:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Penggunaan Semantic Kernel akan menampilkan peringatan penghentian penggunaan. Paket ini direncanakan menjadikan Semantic Kernel sebagai dependensi opsional pada versi 0.23.0 dan menghapus integrasinya pada versi 0.24.0, bergantung pada hasil kompatibilitas dan masukan pengguna. Anthropic memerlukan `agent-framework`; memilih secara eksplisit `semantic-kernel` dengan Anthropic akan menghasilkan kesalahan konfigurasi. Nilai yang tidak valid akan menyebabkan kegagalan saat inisialisasi penerjemah yang menggunakan penyedia, alih-alih beralih secara diam-diam ke pengaturan lain. Ikuti penerapan bertahap ini dan laporkan kendala di [isu GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Gunakan Azure OpenAI jika model Anda diterapkan di Azure AI Foundry atau Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Pemeriksaan konektivitas menggunakan endpoint, kunci API, versi API, dan nama deployment sebelum penerjemahan dimulai.

## OpenAI

Gunakan OpenAI jika memanggil API OpenAI secara langsung.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` wajib ditetapkan karena penerjemah memerlukan model obrolan eksplisit untuk panggilan API.

Biarkan `OPENAI_ORG_ID` dan `OPENAI_BASE_URL` tidak ditetapkan untuk penyiapan default. Tambahkan ID organisasi hanya jika akun Anda memerlukannya, atau URL dasar hanya jika menggunakan endpoint khusus. Jangan salin nilai placeholder untuk pengaturan opsional.

## Anthropic Claude

Gunakan Anthropic jika memanggil API Claude secara langsung. Buat [kunci API Anthropic](https://platform.claude.com/docs/en/get-started) dan pilih [ID model Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` dan `ANTHROPIC_MODEL` wajib ditetapkan. Anda tidak perlu menetapkan `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework adalah backend default.

Biarkan `ANTHROPIC_BASE_URL` tidak ditetapkan untuk API Anthropic. Tetapkan hanya jika menggunakan endpoint khusus.

`ANTHROPIC_MAX_TOKENS` secara default bernilai `8192`, sehingga menyediakan ruang untuk skrip padat token seperti Meitei Mayek. Kurangi nilainya jika model atau endpoint yang kompatibel dengan Anthropic membatasi keluaran di bawah nilai tersebut.

## Azure AI Vision

Terjemahan gambar menggunakan [GPT-6.1 Terra di Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)secara default. Layanan ini menggunakan deployment obrolan Terra atau, untuk model teks lain, deployment bernama `gpt-6.1-terra`. Tetapkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` untuk deployment khusus. Kunci OCR terpisah tidak mengubah nilai default.

Untuk OCR terpisah, konfigurasi Document Intelligence Read bersama penyedia teks yang sudah ada (Azure OpenAI, OpenAI, atau Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Penyedia lama memerlukan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft akan menghentikan Image Analysis 4.0 pada **25 September 2028**. [Tinjau langkah-langkah migrasi](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Jika terjemahan gambar dipilih bersama `-img`, `images=True`, atau tanpa filter jenis konten, alat akan memvalidasi konfigurasi Vision sebelum penerjemahan dimulai.

## Beberapa set kredensial

Lapisan konfigurasi mendukung beberapa set kredensial dengan menambahkan sufiks bernomor sama pada variabel:

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"

AZURE_OPENAI_API_KEY_2="..."
AZURE_OPENAI_ENDPOINT_2="https://<resource-2>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_2="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_2="<deployment-2>"
AZURE_OPENAI_API_VERSION_2="2024-12-01-preview"
```

Setiap set harus lengkap. Pemeriksaan kesehatan akan memilih set yang berfungsi sebelum penerjemahan dilanjutkan.

OpenAI dan Anthropic mendukung konvensi sufiks yang sama. Pastikan setiap variabel dalam satu set kredensial menggunakan sufiks yang sama, termasuk nilai opsional seperti `OPENAI_BASE_URL_1` atau `ANTHROPIC_BASE_URL_1`.

## Persyaratan perintah

| Perintah atau API | LLM diperlukan | Vision diperlukan | Catatan |
| --- | --- | --- | --- |
| `translate -md` | Ya | Tidak | Hanya menerjemahkan Markdown. |
| `translate -nb` | Ya | Tidak | Hanya menerjemahkan notebook. |
| `translate -img` | Ya | Ya | Hanya menerjemahkan gambar. |
| `translate` tanpa penanda jenis | Ya | Ya | Mode default mencakup Markdown, notebook, dan gambar. |
| `evaluate` | Ya | Tidak | Menggunakan evaluasi LLM kecuali `--fast` dipilih. |
| `migrate-links` | Tidak | Tidak | Melakukan migrasi tautan lokal tanpa memanggil penyedia. |
| `co-op-review` | Tidak | Tidak | Menjalankan pemeriksaan deterministik untuk struktur terjemahan, kebaruan, Markdown, notebook, dan tautan lokal. |
| `run_translation(markdown=True)` | Ya | Tidak | Terjemahan Markdown secara terprogram. |
| `run_translation(images=True)` | Ya | Ya | Terjemahan gambar secara terprogram. |
| `run_review(...)` | Tidak | Tidak | Tinjauan deterministik secara terprogram. |

## Direktori keluaran

Keluaran terjemahan teks default:

```text
translations/<language-code>/<source-relative-path>
```

Keluaran gambar terjemahan default:

```text
translated_images/<language-code>/<source-relative-path>
```

API Python dapat mengganti direktori ini dengan `translations_dir` dan `image_dir`.