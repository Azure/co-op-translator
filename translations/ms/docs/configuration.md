# Konfigurasi

Co-op Translator memerlukan satu pembekal model bahasa. Terjemahan imej juga memerlukan [pembekal imej](#azure-ai-vision).

Konfigurasi dibaca daripada pemboleh ubah persekitaran. Untuk projek setempat, letakkannya dalam `.env` fail di akar projek.

Untuk persediaan sumber Azure, lihat [Persediaan Azure AI](azure-ai-setup.md).

## Persediaan masa jalan setempat

Gunakan persekitaran maya sebelum menjalankan CLI secara setempat. Co-op Translator menyokong Python 3.11 hingga 3.14.

Untuk penggunaan CLI biasa, pasang pakej yang diterbitkan dalam persekitaran maya:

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

### Pembangunan repositori

Untuk pembangunan repositori, pasang kebergantungan dari akar projek:

```bash
poetry install
poetry run translate --help
```

Selepas CLI tersedia, konfigurasikan satu pembekal model bahasa dalam `.env`.

## Pemilihan pembekal

Alat ini mengesan pembekal secara automatik mengikut susunan berikut:

1. Azure OpenAI
2. OpenAI
3. Anthropic

Terjemahan memerlukan kelayakan pembekal, kecuali untuk pratonton seperti `translate -l "ko" -md --dry-run`. `migrate-links`, `co-op-review`, dan `run_review` ialah operasi penyelenggaraan deterministik yang tidak memerlukan kelayakan pembekal.

## Bahagian belakang klien model

Bermula dengan Co-op Translator 0.22.0, Azure OpenAI, OpenAI dan Anthropic menggunakan Microsoft Agent Framework secara lalai. Tiada tetapan bahagian belakang diperlukan untuk penggunaan biasa.

Semantic Kernel masih tersedia buat sementara waktu demi keserasian. Untuk memilihnya secara jelas, tetapkan:

```bash
CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"
```

Penggunaan Semantic Kernel mengeluarkan amaran penyusutan. Pakej ini dirancang untuk menjadikan Semantic Kernel kebergantungan pilihan dalam 0.23.0 dan membuang penyepaduan dalam 0.24.0, tertakluk pada hasil keserasian dan maklum balas pengguna. Anthropic memerlukan `agent-framework`; pemilihan secara jelas `semantic-kernel` dengan Anthropic akan gagal dengan ralat konfigurasi. Nilai yang tidak sah akan menyebabkan kegagalan semasa pemulaan penterjemah yang menggunakan pembekal, bukannya beralih secara senyap kepada tetapan lalai. Ikuti pelaksanaan berperingkat ini dan laporkan halangan dalam [isu GitHub #543](https://github.com/Azure/co-op-translator/issues/543).

## Azure OpenAI

Gunakan Azure OpenAI apabila model anda digunakan dalam Azure AI Foundry atau Azure OpenAI Service.

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Semakan kesambungan menggunakan titik akhir, kunci API, versi API dan nama deployment sebelum terjemahan bermula.

## OpenAI

Gunakan OpenAI apabila memanggil API OpenAI secara terus.

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

`OPENAI_CHAT_MODEL_ID` diperlukan kerana penterjemah memerlukan model sembang yang dinyatakan secara jelas untuk panggilan API.

Biarkan `OPENAI_ORG_ID` dan `OPENAI_BASE_URL` tidak ditetapkan untuk persediaan lalai. Tambahkan ID organisasi hanya jika akaun anda memerlukannya, atau URL asas hanya apabila menggunakan titik akhir tersuai. Jangan salin nilai pemegang tempat untuk tetapan pilihan.

## Anthropic Claude

Gunakan Anthropic apabila memanggil API Claude secara terus. Cipta [kunci API Anthropic](https://platform.claude.com/docs/en/get-started) dan pilih [ID model Claude](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions).

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_API_KEY` dan `ANTHROPIC_MODEL` diperlukan. Anda tidak perlu menetapkan `CO_OP_TRANSLATOR_MODEL_CLIENT`; Agent Framework ialah bahagian belakang lalai.

Biarkan `ANTHROPIC_BASE_URL` tidak ditetapkan untuk API Anthropic. Tetapkannya hanya apabila menggunakan titik akhir tersuai.

`ANTHROPIC_MAX_TOKENS` lalai kepada `8192`, yang menyediakan ruang untuk skrip padat token seperti Meitei Mayek. Kurangkan nilainya jika model atau titik akhir serasi Anthropic anda mengehadkan output kepada nilai yang lebih rendah.

## Azure AI Vision

Terjemahan imej menggunakan [GPT-6.1 Terra pada Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai)secara lalai. Ia menggunakan deployment sembang Terra atau, untuk model teks yang lain, deployment bernama `gpt-6.1-terra`. Tetapkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` untuk deployment tersuai. Kunci OCR berasingan tidak mengubah tetapan lalai.

Untuk OCR berasingan, konfigurasikan Document Intelligence Read bersama pembekal teks sedia ada anda (Azure OpenAI, OpenAI atau Anthropic).

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

Pembekal legasi memerlukan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision`. Microsoft akan menamatkan Image Analysis 4.0 pada **25 September 2028**. [Semak langkah migrasi](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Jika terjemahan imej dipilih dengan `-img`, `images=True`, atau tanpa penapis jenis kandungan, alat ini mengesahkan konfigurasi Vision sebelum terjemahan bermula.

## Berbilang set kelayakan

Lapisan konfigurasi menyokong berbilang set kelayakan dengan menambahkan akhiran yang mempunyai indeks yang sama pada pemboleh ubah:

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

Setiap set mesti lengkap. Semakan kesihatan memilih set yang berfungsi sebelum terjemahan diteruskan.

OpenAI dan Anthropic menyokong konvensyen akhiran yang sama. Pastikan setiap pemboleh ubah dalam satu set kelayakan menggunakan akhiran yang sama, termasuk nilai pilihan seperti `OPENAI_BASE_URL_1` atau `ANTHROPIC_BASE_URL_1`.

## Keperluan arahan

| Arahan atau API | LLM diperlukan | Vision diperlukan | Nota |
| --- | --- | --- | --- |
| `translate -md` | Ya | Tidak | Menterjemah Markdown sahaja. |
| `translate -nb` | Ya | Tidak | Menterjemah buku nota sahaja. |
| `translate -img` | Ya | Ya | Menterjemah imej sahaja. |
| `translate` tanpa bendera jenis | Ya | Ya | Mod lalai merangkumi Markdown, buku nota dan imej. |
| `evaluate` | Ya | Tidak | Menggunakan penilaian LLM melainkan `--fast` dipilih. |
| `migrate-links` | Tidak | Tidak | Melaksanakan migrasi pautan setempat tanpa panggilan kepada pembekal. |
| `co-op-review` | Tidak | Tidak | Menjalankan semakan deterministik bagi struktur terjemahan, kesegaran, Markdown, buku nota dan pautan setempat. |
| `run_translation(markdown=True)` | Ya | Tidak | Terjemahan Markdown secara programatik. |
| `run_translation(images=True)` | Ya | Ya | Terjemahan imej secara programatik. |
| `run_review(...)` | Tidak | Tidak | Semakan deterministik secara programatik. |

## Direktori output

Output terjemahan teks lalai:

```text
translations/<language-code>/<source-relative-path>
```

Output imej terjemahan lalai:

```text
translated_images/<language-code>/<source-relative-path>
```

API Python boleh mengatasi direktori ini dengan `translations_dir` dan `image_dir`.