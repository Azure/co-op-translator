# Server MCP

Co-op Translator menyertakan server Model Context Protocol untuk agen, editor, dan klien yang kompatibel dengan MCP.

Untuk pengaturan lokal default, pengguna tidak perlu menjalankan server terpisah secara manual. Mereka mengonfigurasi klien MCP, lalu klien tersebut memulai `co-op-translator-mcp` secara otomatis melalui `stdio` saat memerlukan alat Co-op Translator.

Jika Anda sedang memilih antara CLI, Python API, dan MCP, mulailah dengan [Pilih Alur Kerja Anda](workflows.md).

Gunakan MCP saat agen atau editor perlu memanggil Co-op Translator secara langsung:

| Tujuan pengguna | Alat MCP |
| --- | --- |
| Menerjemahkan satu dokumen Markdown, notebook, atau gambar | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Menerjemahkan konten Markdown atau notebook dengan model agen host | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Menulis ulang tautan Markdown atau notebook terjemahan setelah memilih jalur output | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Menerjemahkan seluruh repositori seperti CLI | `run_translation`, `translate_project` |
| Meninjau output terjemahan tanpa kredensial LLM | `run_review` |
| Memeriksa kemampuan dan status lingkungan | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Server MCP membungkus Python API publik yang sama seperti yang didokumentasikan di [Python API](api.md). Alat yang didukung penyedia menggunakan penyedia terkonfigurasi yang sama seperti CLI dan Python API. Alat berbantuan agen menyiapkan potongan untuk diterjemahkan oleh agen host MCP, lalu menggunakan Co-op Translator untuk menyusun kembali Markdown atau notebook final.

## Langkah 1: Instal dan Konfigurasikan Co-op Translator

Instal Co-op Translator di lingkungan Python yang akan digunakan klien MCP Anda:

```bash
pip install co-op-translator
```

Untuk pengembangan lokal dari repositori ini, instal paket dalam mode editable:

```bash
pip install -e .
```

Pilih mode terjemahan yang akan digunakan klien MCP Anda:

| Mode | Gunakan untuk | Kredensial |
| --- | --- | --- |
| Didukung penyedia | Co-op Translator memanggil `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`atau `run_translation`. | Terjemahan memerlukan Azure OpenAI, OpenAI, atau Anthropic. Terjemahan gambar juga memerlukan penyedia gambar. |
| Berbantuan agen | Agen host MCP menerjemahkan potongan yang dikembalikan oleh `start_markdown_agent_translation` atau `start_notebook_agent_translation`. | Potongan Markdown atau notebook tidak memerlukan kredensial penyedia LLM Co-op Translator. Terjemahan gambar belum didukung dalam mode berbantuan agen. |

Jika Anda memulai dengan terjemahan Markdown atau notebook di dalam agen seperti Codex atau Claude Code, mulailah dengan mode berbantuan agen. Gunakan mode didukung penyedia saat Anda ingin Co-op Translator sendiri memanggil penyedia terkonfigurasi, saat menerjemahkan gambar, atau saat menjalankan terjemahan tingkat repositori seperti CLI.

Konfigurasikan satu penyedia untuk alur kerja yang didukung penyedia:

```bash
# Azure OpenAI
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"

# Or OpenAI
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"

# Or Anthropic
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

Gambar secara default menggunakan [GPT-6.1 Terra di Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Untuk menggunakan OCR terpisah, konfigurasikan Document Intelligence Read sebagai berikut.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! catatan
    Mode berbantuan agen saat ini mencakup Markdown dan sel Markdown notebook. Terjemahan gambar tetap menggunakan pipeline gambar yang didukung penyedia dengan penyedia gambar yang dipilih.

## Langkah 2: Konfigurasikan Klien MCP Anda

Untuk `stdio` pengaturan lokal biasa, tambahkan Co-op Translator ke konfigurasi klien MCP Anda. Klien akan memulai dan menghentikan proses secara otomatis.

Konfigurasi paket yang terinstal:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "co-op-translator-mcp",
      "args": []
    }
  }
}
```

Konfigurasi checkout sumber di Windows:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "C:\\Users\\you\\dev\\co-op-translator\\.venv\\Scripts\\python.exe",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "C:\\Users\\you\\dev\\co-op-translator"
    }
  }
}
```

Konfigurasi checkout sumber di macOS atau Linux:

```json
{
  "mcpServers": {
    "co-op-translator": {
      "command": "/Users/you/dev/co-op-translator/.venv/bin/python",
      "args": ["-m", "co_op_translator.mcp.server"],
      "cwd": "/Users/you/dev/co-op-translator"
    }
  }
}
```

Setelah mengubah konfigurasi klien MCP, mulai ulang atau muat ulang klien agar dapat menemukan server baru.

## Langkah 3: Verifikasi Server di Klien

Minta klien MCP mencantumkan alat yang tersedia, atau panggil salah satu pembantu hanya-baca terlebih dahulu:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Pemeriksaan awal yang berguna:

| Alat | Yang perlu diperiksa |
| --- | --- |
| `get_api_overview` | Memastikan server dapat dijangkau dan menampilkan alur kerja yang tersedia. |
| `list_supported_languages` | Memastikan data bahasa yang dikemas dapat dimuat. |
| `get_configuration_status` | Memastikan ketersediaan penyedia LLM dan Vision tanpa memaparkan nilai rahasia. |

## Langkah 4: Pilih Alur Kerja

### Menerjemahkan File atau Dokumen Individual

Gunakan alat konten yang didukung penyedia saat klien MCP sudah memiliki konten dokumen atau jalur gambar dan Co-op Translator perlu memanggil penyedia terjemahan yang dikonfigurasi.

Untuk Markdown:

1. Panggil `translate_markdown_content` dengan `document`, `language_code`dan, opsional, `source_path`.
2. Jika hasil terjemahan akan ditulis ke tata letak output Co-op Translator, panggil `rewrite_markdown_paths`.
3. Minta klien menulis atau mengembalikan hasil akhir `content`.

Untuk notebook:

1. Panggil `translate_notebook_content` dengan JSON notebook dan `language_code`.
2. Panggil `rewrite_notebook_paths` jika tautan notebook terjemahan perlu disesuaikan dengan jalur target.
3. Tulis atau kembalikan JSON notebook final.

Untuk gambar:

1. Panggil `translate_image_content` dengan `image_path`, `language_code`dan, opsional, `root_dir` atau `fast_mode`.
2. Baca hasil yang dikembalikan `data_base64` dan `mime_type`.
3. Jika `output_path` disediakan, gambar terjemahan juga disimpan ke jalur tersebut.

Alat konten tidak melakukan penemuan proyek, pembaruan metadata, penafian, atau penulisan ulang jalur secara otomatis. Jika Anda ingin agen host menerjemahkan potongan Markdown atau notebook tanpa kredensial penyedia LLM Co-op Translator, gunakan alur kerja berbantuan agen di bawah ini.

### Menerjemahkan dengan Model Agen Host

Gunakan alat berbantuan agen saat Anda ingin agen host MCP, seperti asisten pengodean, menghasilkan teks terjemahan alih-alih mengonfigurasi penyedia LLM untuk Co-op Translator.

Di klien MCP berbasis obrolan, biasanya Anda tidak perlu menulis JSON alat sendiri. Minta agen menggunakan alur kerja berbantuan agen:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Untuk notebook, gunakan pola yang sama:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Jika klien MCP Anda mendukung prompt server, gunakan `agent_assisted_markdown_translation_prompt` agar klien memuat instruksi alur kerja yang sama.

Untuk Markdown:

1. Panggil `start_markdown_agent_translation` dengan `document`, `language_code`dan, opsional, `source_path`.
2. Terjemahkan setiap potongan yang dikembalikan melalui agen host dengan mengikuti potongan `prompt`.
3. Panggil `finish_markdown_agent_translation` dengan `job` asli dan potongan terjemahan menggunakan `chunk_id` dan `translated_text`.
4. Jika konten akan ditulis ke jalur target terjemahan, panggil `rewrite_markdown_paths`.

Untuk notebook:

1. Panggil `start_notebook_agent_translation` dengan JSON notebook dan `language_code`.
2. Terjemahkan setiap potongan yang dikembalikan melalui agen host.
3. Panggil `finish_notebook_agent_translation` dengan `job` asli dan potongan terjemahan.
4. Panggil `rewrite_notebook_paths` jika tautan notebook terjemahan perlu disesuaikan dengan jalur target.

Alat berbantuan agen tidak memanggil penyedia LLM yang dikonfigurasi dari Co-op Translator. Agen host bertanggung jawab menerjemahkan potongan yang dikembalikan. Co-op Translator menangani pemotongan Markdown, pemeliharaan placeholder, penyusunan ulang frontmatter, penggantian sel notebook, dan normalisasi pascaterjemahan.

### Menerjemahkan Seluruh Repositori

Gunakan `run_translation` saat pengguna ingin Co-op Translator berfungsi seperti `translate` CLI.

Terjemahan repositori secara default menggunakan `dry_run=true` agar agen dapat memeriksa cakupan sebelum perubahan file:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Hasil `run_translation` mencakup larik `events` dengan versi
`co-op.translation.event.v1` peristiwa progres. Klien MCP sebaiknya menggunakan kolom seperti
seperti `type`, `stage_key`, `completed`, `total`dan `current_path` alih-alih
mengurai teks konsol yang direkam. Berikan `json_events_path` untuk turut menulis peristiwa tersebut
ke file NDJSON.

Untuk mengizinkan penulisan, pemanggil harus menetapkan keduanya `dry_run=false` dan `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` diekspos sebagai alias kompatibilitas untuk `run_translation`.

### Meninjau Output Terjemahan

Gunakan `run_review` untuk pemeriksaan deterministik yang tidak memerlukan kredensial LLM atau Vision:

!!! catatan "Beta"
    MCP mengekspos API beta `run_review` . API ini aman untuk alur kerja peninjauan hanya-baca, tetapi pemeriksaan peninjauan dan skema masalah dapat berubah.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Hasilnya mencakup output teks yang direkam dan ringkasan peninjauan terstruktur jika tersedia.

## Menjalankan Server secara Manual

Pengoperasian manual terutama ditujukan untuk debugging atau transport yang berperilaku seperti server berjalan lama.

Debug server stdio default:

```bash
co-op-translator-mcp
```

Jalankan dari checkout sumber:

```bash
python -m co_op_translator.mcp.server
```

Jalankan server HTTP atau SSE yang berjalan lama:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Untuk integrasi editor dan agen lokal, utamakan konfigurasi `stdio` yang dikelola klien di Langkah 2.

## Alat

| Alat | Tujuan | Menulis file |
| --- | --- | --- |
| `translate_markdown_content` | Menerjemahkan string Markdown. | Tidak |
| `translate_notebook_content` | Menerjemahkan sel Markdown dalam JSON notebook. | Tidak |
| `translate_image_content` | Menerjemahkan teks dalam satu gambar dan mengembalikan data gambar base64. | Opsional, hanya jika `output_path` disediakan |
| `start_markdown_agent_translation` | Menyiapkan potongan Markdown untuk diterjemahkan oleh agen host tanpa kredensial LLM Co-op Translator. | Tidak |
| `finish_markdown_agent_translation` | Menyusun ulang Markdown dari potongan terjemahan agen host. | Tidak |
| `start_notebook_agent_translation` | Menyiapkan potongan sel Markdown notebook untuk diterjemahkan oleh agen host. | Tidak |
| `finish_notebook_agent_translation` | Menyusun ulang JSON notebook dari potongan terjemahan agen host. | Tidak |
| `rewrite_markdown_paths` | Menulis ulang jalur di isi Markdown dan frontmatter untuk target terjemahan. | Tidak |
| `rewrite_notebook_paths` | Menulis ulang jalur di dalam sel Markdown notebook. | Tidak |
| `run_translation` | Menjalankan terjemahan tingkat proyek seperti CLI. | Ya, jika `dry_run=false` dan `confirm_write=true` |
| `translate_project` | Alias kompatibilitas untuk `run_translation`. | Ya, jika `dry_run=false` dan `confirm_write=true` |
| `run_review` | Menjalankan pemeriksaan peninjauan deterministik. | Tidak |
| `get_configuration_status` | Melaporkan penyedia LLM dan Vision yang dikonfigurasi tanpa memaparkan rahasia. | Tidak |
| `list_supported_languages` | Mencantumkan kode bahasa target yang didukung. | Tidak |
| `get_api_overview` | Menjelaskan alur kerja dan alat MCP yang tersedia. | Tidak |

## Sumber daya

| URI sumber daya | Tujuan |
| --- | --- |
| `co-op://api` | Ikhtisar JSON tentang alur kerja dan alat. |
| `co-op://supported-languages` | Daftar JSON kode bahasa yang didukung. |
| `co-op://configuration` | Ringkasan JSON ketersediaan penyedia tanpa rahasia. |

## Prompt

| Prompt | Tujuan |
| --- | --- |
| `translate_markdown_document_prompt` | Memandu klien MCP dalam menerjemahkan konten serta menulis ulang jalur secara opsional. |
| `agent_assisted_markdown_translation_prompt` | Memandu klien MCP dalam menerjemahkan Markdown melalui agen host tanpa kredensial penyedia LLM Co-op Translator. |
| `translate_repository_prompt` | Memandu klien MCP dalam menerjemahkan repositori dengan dry-run terlebih dahulu. |

## Contoh Siap Salin-Tempel

Menerjemahkan konten Markdown:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Hello\n\nWelcome to the course.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Menulis ulang tautan Markdown terjemahan:

```json
{
  "tool": "rewrite_markdown_paths",
  "arguments": {
    "content": "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
    "source_path": "docs/guide.md",
    "target_path": "translations/ko/docs/guide.md",
    "policy": {
      "language_code": "ko",
      "root_dir": ".",
      "translations_dir": "translations",
      "translated_images_dir": "translated_images",
      "translation_types": ["markdown", "images"]
    }
  }
}
```

Menerjemahkan Markdown dengan model agen host:

```json
{
  "tool": "start_markdown_agent_translation",
  "arguments": {
    "document": "# Hello\n\nUse `pip install` to get started.",
    "language_code": "ko",
    "source_path": "docs/guide.md"
  }
}
```

Setelah agen host menerjemahkan setiap potongan yang dikembalikan, selesaikan tugas dengan `job` objek lengkap yang dikembalikan oleh `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Pratinjau terjemahan repositori:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": "ko",
    "root_dir": ".",
    "markdown": true,
    "dry_run": true
  }
}
```

## Pemecahan Masalah

| Masalah | Yang dapat dicoba |
| --- | --- |
| Klien MCP tidak dapat menemukan `co-op-translator-mcp`. | Gunakan jalur absolut executable Python dan `["-m", "co_op_translator.mcp.server"]` konfigurasi checkout sumber. |
| Server tercantum, tetapi terjemahan gagal. | Panggil `get_configuration_status` dan pastikan penyedia LLM tersedia. |
| Anda ingin menerjemahkan Markdown atau notebook tanpa kredensial penyedia. | Gunakan `start_markdown_agent_translation` / `finish_markdown_agent_translation` atau padanan notebook agar agen host menerjemahkan potongannya. |
| Terjemahan gambar gagal. | Periksa kredensial penyedia gambar yang dipilih dan panggil `get_configuration_status`. |
| Terjemahan repositori tidak menulis file. | Tetapkan `dry_run=false` dan `confirm_write=true` hanya setelah persetujuan eksplisit dari pengguna. |
| Perubahan konfigurasi klien tidak muncul. | Mulai ulang atau muat ulang klien MCP. |

## Catatan Keamanan

- Panggilan alat MCP dikendalikan model oleh aplikasi host, sehingga terjemahan repositori secara default berjalan dalam mode dry-run.
- Terjemahan seluruh repositori dapat membuat, memperbarui, atau menghapus banyak file. Minta persetujuan eksplisit dari pengguna sebelum menetapkan `confirm_write=true`.
- Alat status konfigurasi tidak pernah mengembalikan kunci API, endpoint, atau nilai rahasia lainnya.
- Terjemahan gambar mengembalikan data gambar base64. Gambar berukuran besar dapat menghasilkan respons alat yang besar.
- Alat berbantuan agen mengirimkan potongan sumber dan prompt ke host MCP. Gunakan alat tersebut hanya dengan konten yang bersedia dikirimkan pengguna ke model agen host tersebut.