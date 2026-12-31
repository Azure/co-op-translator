# Pelayan MCP

Co-op Translator menyertakan pelayan Model Context Protocol untuk agen, editor dan klien yang serasi dengan MCP.

Untuk persediaan setempat lalai, pengguna tidak perlu menjalankan pelayan berasingan secara manual. Mereka mengkonfigurasi klien MCP mereka, dan klien tersebut memulakan `co-op-translator-mcp` secara automatik melalui `stdio` apabila memerlukan alat Co-op Translator.

Jika anda sedang memilih antara CLI, Python API dan MCP, mulakan dengan [Pilih Aliran Kerja Anda](workflows.md).

Gunakan MCP apabila agen atau editor perlu memanggil Co-op Translator secara langsung:

| Matlamat pengguna | Alat MCP |
| --- | --- |
| Terjemahkan satu dokumen Markdown, buku nota atau imej | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content` |
| Terjemahkan kandungan Markdown atau buku nota dengan model agen hos | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Tulis semula pautan Markdown atau buku nota yang diterjemahkan selepas memilih laluan output | `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Terjemahkan keseluruhan repositori seperti CLI | `run_translation`, `translate_project` |
| Semak output terjemahan tanpa kelayakan LLM | `run_review` |
| Periksa keupayaan dan status persekitaran | `get_api_overview`, `list_supported_languages`, `get_configuration_status` |

Pelayan MCP membalut Python API awam yang sama seperti yang didokumenkan dalam [Python API](api.md). Alat yang disokong penyedia menggunakan penyedia terkonfigurasi yang sama seperti CLI dan Python API. Alat bantuan agen menyediakan cebisan untuk diterjemahkan oleh agen hos MCP, kemudian menggunakan Co-op Translator untuk membina semula Markdown atau buku nota akhir.

## Langkah 1: Pasang dan Konfigurasikan Co-op Translator

Pasang Co-op Translator dalam persekitaran Python yang akan digunakan oleh klien MCP anda:

```bash
pip install co-op-translator
```

Untuk pembangunan setempat daripada repositori ini, pasang pakej dalam mod boleh sunting:

```bash
pip install -e .
```

Pilih mod terjemahan yang akan digunakan oleh klien MCP anda:

| Mod | Gunakan ini untuk | Kelayakan |
| --- | --- | --- |
| Disokong penyedia | Co-op Translator memanggil `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`atau `run_translation`. | Terjemahan memerlukan Azure OpenAI, OpenAI atau Anthropic. Terjemahan imej juga memerlukan penyedia imej. |
| Dibantu agen | Agen hos MCP menterjemahkan cebisan yang dikembalikan oleh `start_markdown_agent_translation` atau `start_notebook_agent_translation`. | Tiada kelayakan penyedia LLM Co-op Translator diperlukan untuk cebisan Markdown atau buku nota. Terjemahan imej belum disokong dalam mod bantuan agen. |

Jika anda memulakan terjemahan Markdown atau buku nota dalam agen seperti Codex atau Claude Code, mulakan dengan mod bantuan agen. Gunakan mod disokong penyedia apabila anda mahu Co-op Translator memanggil penyedia terkonfigurasi anda sendiri, apabila menterjemahkan imej atau apabila menjalankan terjemahan pada peringkat repositori seperti CLI.

Konfigurasikan satu penyedia untuk aliran kerja disokong penyedia:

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

Imej menggunakan tetapan lalai [GPT-6.1 Terra pada Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Untuk menggunakan OCR berasingan, konfigurasikan Document Intelligence Read seperti berikut.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

!!! nota
    Mod bantuan agen pada masa ini menyokong Markdown dan sel Markdown buku nota. Terjemahan imej masih menggunakan saluran paip imej disokong penyedia dengan penyedia imej yang dipilih.

## Langkah 2: Konfigurasikan Klien MCP Anda

Untuk persediaan setempat `stdio` biasa, tambahkan Co-op Translator pada konfigurasi klien MCP anda. Klien akan memulakan dan menghentikan proses secara automatik.

Konfigurasi pakej yang dipasang:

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

Konfigurasi checkout sumber pada Windows:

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

Konfigurasi checkout sumber pada macOS atau Linux:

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

Selepas menukar konfigurasi klien MCP, mulakan semula atau muat semula klien supaya ia dapat mengesan pelayan baharu.

## Langkah 3: Sahkan Pelayan dalam Klien

Minta klien MCP menyenaraikan alat yang tersedia, atau panggil salah satu pembantu baca sahaja terlebih dahulu:

```json
{
  "tool": "get_api_overview",
  "arguments": {}
}
```

Semakan awal yang berguna:

| Alat | Perkara yang perlu disemak |
| --- | --- |
| `get_api_overview` | Mengesahkan bahawa pelayan boleh dicapai dan memaparkan aliran kerja yang tersedia. |
| `list_supported_languages` | Mengesahkan bahawa data bahasa berpakej boleh dimuatkan. |
| `get_configuration_status` | Mengesahkan ketersediaan penyedia LLM dan Vision tanpa mendedahkan nilai rahsia. |

## Langkah 4: Pilih Aliran Kerja

### Terjemahkan Fail atau Dokumen Individu

Gunakan alat kandungan disokong penyedia apabila klien MCP sudah mempunyai kandungan dokumen atau laluan imej dan Co-op Translator perlu memanggil penyedia terjemahan yang dikonfigurasikan.

Untuk Markdown:

1. Panggil `translate_markdown_content` dengan `document`, `language_code`dan, secara pilihan, `source_path`.
2. Jika hasil terjemahan akan ditulis ke dalam susun atur output Co-op Translator, panggil `rewrite_markdown_paths`.
3. Minta klien menulis atau mengembalikan `content`.

Untuk buku nota:

1. Panggil `translate_notebook_content` dengan JSON buku nota dan `language_code`.
2. Panggil `rewrite_notebook_paths` jika pautan buku nota yang diterjemahkan perlu diselaraskan dengan laluan sasaran.
3. Tulis atau kembalikan JSON buku nota akhir.

Untuk imej:

1. Panggil `translate_image_content` dengan `image_path`, `language_code`dan, secara pilihan, `root_dir` atau `fast_mode`.
2. Baca nilai yang dikembalikan `data_base64` dan `mime_type`.
3. Jika `output_path` disediakan, imej terjemahan turut disimpan ke laluan tersebut.

Alat kandungan tidak melakukan penemuan projek, kemas kini metadata, penafian atau penulisan semula laluan secara automatik. Jika anda mahu agen hos menterjemahkan cebisan Markdown atau buku nota tanpa kelayakan penyedia LLM Co-op Translator, gunakan aliran kerja bantuan agen di bawah.

### Terjemahkan dengan Model Agen Hos

Gunakan alat bantuan agen apabila anda mahu agen hos MCP, seperti pembantu pengekodan, menghasilkan teks terjemahan dan bukannya mengkonfigurasi penyedia LLM untuk Co-op Translator.

Dalam klien MCP berasaskan sembang, biasanya anda tidak perlu menulis JSON alat sendiri. Minta agen menggunakan aliran kerja bantuan agen:

```text
Translate this Markdown file to Korean with Co-op Translator MCP.
Use agent-assisted mode: call start_markdown_agent_translation, translate the returned chunks with your own model, then call finish_markdown_agent_translation.
Keep Markdown formatting, code blocks, and links intact.
```

Untuk buku nota, gunakan corak yang sama:

```text
Translate this notebook to Korean with Co-op Translator MCP.
Use start_notebook_agent_translation, translate the returned Markdown-cell chunks with your own model, then call finish_notebook_agent_translation.
Preserve code cells, outputs, and notebook metadata.
```

Jika klien MCP anda menyokong gesaan pelayan, gunakan `agent_assisted_markdown_translation_prompt` supaya klien memuatkan arahan aliran kerja yang sama.

Untuk Markdown:

1. Panggil `start_markdown_agent_translation` dengan `document`, `language_code`dan, secara pilihan, `source_path`.
2. Terjemahkan setiap cebisan dalam agen hos dengan mengikuti cebisan `prompt`.
3. Panggil `finish_markdown_agent_translation` dengan yang asal `job` dan cebisan terjemahan menggunakan `chunk_id` dan `translated_text`.
4. Jika kandungan akan ditulis ke laluan sasaran terjemahan, panggil `rewrite_markdown_paths`.

Untuk buku nota:

1. Panggil `start_notebook_agent_translation` dengan JSON buku nota dan `language_code`.
2. Terjemahkan setiap cebisan dalam agen hos.
3. Panggil `finish_notebook_agent_translation` dengan yang asal `job` dan cebisan terjemahan.
4. Panggil `rewrite_notebook_paths` jika pautan buku nota yang diterjemahkan perlu diselaraskan dengan laluan sasaran.

Alat bantuan agen tidak memanggil penyedia LLM terkonfigurasi daripada Co-op Translator. Agen hos bertanggungjawab menterjemahkan cebisan yang dikembalikan. Co-op Translator mengendalikan pemecahan Markdown, pemeliharaan ruang letak, pembinaan semula frontmatter, penggantian sel buku nota dan penyeragaman selepas terjemahan.

### Terjemahkan Keseluruhan Repositori

Gunakan `run_translation` apabila pengguna mahu Co-op Translator berfungsi seperti `translate` CLI.

Terjemahan repositori menggunakan tetapan lalai `dry_run=true` supaya agen boleh memeriksa skop sebelum fail diubah:

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "dry_run": true
}
```

Hasil `run_translation` mengandungi tatasusunan `events` dengan peristiwa kemajuan berversi. Klien MCP patut menggunakan medan seperti
`co-op.translation.event.v1` dan bukannya
seperti `type`, `stage_key`, `completed`, `total`dan `current_path` untuk menggantikan
penghuraian teks konsol yang dirakam. Hantar `json_events_path` untuk turut menulis peristiwa tersebut
ke fail NDJSON.

Untuk membenarkan penulisan, pemanggil mesti menetapkan kedua-dua `dry_run=false` dan `confirm_write=true`:

```json
{
  "language_codes": "ko",
  "root_dir": ".",
  "markdown": true,
  "dry_run": false,
  "confirm_write": true
}
```

`translate_project` disediakan sebagai alias keserasian untuk `run_translation`.

### Semak Output Terjemahan

Gunakan `run_review` untuk semakan deterministik yang tidak memerlukan kelayakan LLM atau Vision:

!!! nota "Beta"
    MCP mendedahkan API beta `run_review` . Ia selamat untuk aliran kerja semakan baca sahaja, tetapi semakan dan skema isu mungkin berubah.

```json
{
  "language_codes": "ko ja",
  "root_dir": ".",
  "markdown": true,
  "notebook": true
}
```

Hasilnya mengandungi output teks yang dirakam dan ringkasan semakan berstruktur apabila tersedia.

## Jalankan Pelayan Secara Manual

Pelaksanaan manual biasanya untuk penyahpepijatan atau pengangkutan yang berfungsi seperti pelayan yang berjalan lama.

Nyahpepijat pelayan stdio lalai:

```bash
co-op-translator-mcp
```

Jalankan daripada checkout sumber:

```bash
python -m co_op_translator.mcp.server
```

Jalankan pelayan HTTP atau SSE yang berjalan lama:

```bash
co-op-translator-mcp --transport streamable-http
co-op-translator-mcp --transport sse
```

Untuk integrasi editor dan agen setempat, utamakan konfigurasi `stdio` yang diurus klien dalam Langkah 2.

## Alat

| Alat | Tujuan | Menulis fail |
| --- | --- | --- |
| `translate_markdown_content` | Terjemahkan rentetan Markdown. | Tidak |
| `translate_notebook_content` | Terjemahkan sel Markdown dalam JSON buku nota. | Tidak |
| `translate_image_content` | Terjemahkan teks dalam satu imej dan kembalikan data imej base64. | Pilihan, hanya apabila `output_path` disediakan |
| `start_markdown_agent_translation` | Sediakan cebisan Markdown untuk diterjemahkan oleh agen hos tanpa kelayakan LLM Co-op Translator. | Tidak |
| `finish_markdown_agent_translation` | Bina semula Markdown daripada cebisan yang diterjemahkan oleh agen hos. | Tidak |
| `start_notebook_agent_translation` | Sediakan cebisan sel Markdown buku nota untuk diterjemahkan oleh agen hos. | Tidak |
| `finish_notebook_agent_translation` | Bina semula JSON buku nota daripada cebisan yang diterjemahkan oleh agen hos. | Tidak |
| `rewrite_markdown_paths` | Tulis semula laluan badan Markdown dan frontmatter untuk sasaran terjemahan. | Tidak |
| `rewrite_notebook_paths` | Tulis semula laluan dalam sel Markdown buku nota. | Tidak |
| `run_translation` | Jalankan terjemahan pada peringkat projek seperti CLI. | Ya, apabila `dry_run=false` dan `confirm_write=true` |
| `translate_project` | Alias keserasian untuk `run_translation`. | Ya, apabila `dry_run=false` dan `confirm_write=true` |
| `run_review` | Jalankan semakan deterministik. | Tidak |
| `get_configuration_status` | Laporkan penyedia LLM dan Vision yang dikonfigurasikan tanpa mendedahkan rahsia. | Tidak |
| `list_supported_languages` | Senaraikan kod bahasa sasaran yang disokong. | Tidak |
| `get_api_overview` | Huraikan aliran kerja dan alat MCP yang tersedia. | Tidak |

## Sumber

| URI sumber | Tujuan |
| --- | --- |
| `co-op://api` | Gambaran keseluruhan aliran kerja dan alat dalam JSON. |
| `co-op://supported-languages` | Senarai kod bahasa yang disokong dalam JSON. |
| `co-op://configuration` | Ringkasan ketersediaan penyedia dalam JSON tanpa rahsia. |

## Gesaan

| Gesaan | Tujuan |
| --- | --- |
| `translate_markdown_document_prompt` | Panduan untuk membimbing klien MCP menterjemahkan kandungan serta menulis semula laluan secara pilihan. |
| `agent_assisted_markdown_translation_prompt` | Panduan untuk membimbing klien MCP menterjemahkan Markdown menggunakan agen hos tanpa kelayakan penyedia LLM Co-op Translator. |
| `translate_repository_prompt` | Panduan untuk membimbing klien MCP menjalankan terjemahan repositori dengan percubaan kering dahulu. |

## Contoh Salin dan Tampal

Terjemahkan kandungan Markdown:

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

Tulis semula pautan Markdown yang diterjemahkan:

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

Terjemahkan Markdown dengan model agen hos:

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

Selepas agen hos menterjemahkan setiap cebisan yang dikembalikan, selesaikan tugas menggunakan objek lengkap `job` yang dikembalikan oleh `start_markdown_agent_translation`:

```text
tool: finish_markdown_agent_translation
arguments:
  job: <the full job object returned by start_markdown_agent_translation>
  translated_chunks:
    - chunk_id: body:1
      translated_text: "# 안녕하세요\n\n시작하려면 `pip install`을 사용하세요."
```

Pratonton terjemahan repositori:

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

## Penyelesaian Masalah

| Masalah | Perkara yang boleh dicuba |
| --- | --- |
| Klien MCP tidak dapat mencari `co-op-translator-mcp`. | Gunakan laluan mutlak boleh laku Python dan konfigurasi `["-m", "co_op_translator.mcp.server"]` checkout sumber. |
| Pelayan disenaraikan tetapi terjemahan gagal. | Panggil `get_configuration_status` dan sahkan bahawa penyedia LLM tersedia. |
| Anda mahu menterjemahkan Markdown atau buku nota tanpa kelayakan penyedia. | Gunakan `start_markdown_agent_translation` / `finish_markdown_agent_translation` atau padanan buku notanya supaya agen hos menterjemahkan cebisan tersebut. |
| Terjemahan imej gagal. | Semak kelayakan penyedia imej yang dipilih dan panggil `get_configuration_status`. |
| Terjemahan repositori tidak menulis fail. | Tetapkan `dry_run=false` dan `confirm_write=true` hanya selepas mendapat kelulusan nyata daripada pengguna. |
| Perubahan pada konfigurasi klien tidak kelihatan. | Mulakan semula atau muat semula klien MCP. |

## Nota Keselamatan

- Panggilan alat MCP dikawal oleh model aplikasi hos, jadi terjemahan repositori menggunakan percubaan kering secara lalai.
- Terjemahan seluruh repositori boleh mencipta, mengemas kini atau membuang banyak fail. Wajibkan kelulusan jelas daripada pengguna sebelum menetapkan `confirm_write=true`.
- Alat status konfigurasi tidak pernah memulangkan kunci API, titik akhir atau nilai rahsia lain.
- Terjemahan imej memulangkan data imej base64. Imej besar boleh menghasilkan respons alat yang besar.
- Alat berbantukan ejen memulangkan cebisan sumber dan gesaan kepada hos MCP. Gunakannya hanya dengan kandungan yang pengguna selesa untuk dihantar kepada model ejen hos tersebut.