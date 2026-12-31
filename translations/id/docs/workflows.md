# Pilih Alur Kerja Anda

Co-op Translator dapat digunakan dengan tiga cara: CLI, API Python, dan server MCP. Ketiganya memiliki kemampuan terjemahan yang sama, tetapi masing-masing cocok untuk alur kerja yang berbeda.

Gunakan halaman ini saat Anda memutuskan harus mulai dari mana.

**Jika Anda mengedit terjemahan secara manual:** alur kerja CLI dan Actions secara default menerjemahkan ulang seluruh file sumber yang berubah, sehingga kata-kata yang Anda gunakan dalam file tersebut dapat tertimpa. Tinjau perbedaannya sebelum menerima pembaruan. Untuk mempertahankan perubahan yang diterima pada tingkat blok Markdown, gunakan opsi [penyedia status terjemahan API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Keputusan Cepat

| Jika Anda ingin... | Gunakan | Mulai di sini |
| --- | --- | --- |
| Menerjemahkan atau meninjau repositori dari terminal | CLI | [Referensi CLI](cli.md) |
| Menambahkan terjemahan ke skrip Python, layanan, notebook, atau tugas CI | API Python | [API Python](api.md) |
| Meminta agen AI menerjemahkan atau menyinkronkan dokumentasi repositori | Keahlian agen | [Alur kerja agen AI](agents.md) |
| Meminta editor atau klien yang kompatibel dengan MCP memanggil alat terjemahan | Server MCP | [Server MCP](mcp.md) |
| Menerjemahkan satu dokumen Markdown, notebook, atau gambar yang sudah dimuat oleh aplikasi Anda | API Python atau Server MCP | [API Python](api.md) atau [Server MCP](mcp.md) |
| Menerjemahkan seluruh repositori dengan folder keluaran dan metadata standar | CLI atau `run_translation` | [Referensi CLI](cli.md) atau [API Python](api.md) |

## Gunakan CLI jika

Pilih CLI jika seseorang atau tugas CI mengendalikan penerjemahan repositori dari shell.

CLI adalah cara paling langsung jika Anda ingin Co-op Translator menemukan file proyek, membuat keluaran terjemahan, mempertahankan tata letak proyek, memperbarui metadata, dan menjalankan perintah peninjauan.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Contoh ini menerjemahkan Markdown dan notebook. Tambahkan `-img` hanya setelah mengonfigurasi [penyedia gambar](configuration.md#azure-ai-vision). Untuk penerjemahan pertama yang hanya mencakup Markdown, ikuti [Terjemahan pertama Anda](first-translation.md).

Cocok untuk:

- Anda menerjemahkan repositori dari terminal.
- Anda menginginkan perintah yang dapat diulang untuk alur kerja CI atau rilis.
- Anda menginginkan penemuan proyek, jalur keluaran, metadata, pembersihan, dan peninjauan bawaan.
- Anda lebih memilih antarmuka perintah daripada menulis kode Python.

## Gunakan API Python jika

Pilih API Python jika kode Anda sendiri perlu mengendalikan alur kerja.

API ini berguna untuk aplikasi, skrip otomasi, notebook, layanan, dan pipeline khusus. API ini memungkinkan Anda memanggil API penerjemahan konten tingkat rendah untuk masing-masing file, atau menjalankan orkestrasi tingkat repositori yang sama dengan yang digunakan CLI.

Terjemahkan satu dokumen Markdown dan tentukan tempat untuk menyimpannya:

```python
import asyncio
from pathlib import Path

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    source_path = Path("docs/guide.md")
    target_path = Path("translations/ko/docs/guide.md")

    translated = await translate_markdown_content(
        source_path.read_text(encoding="utf-8"),
        "ko",
        {"source_path": source_path},
    )

    rewritten = rewrite_markdown_paths(
        translated,
        source_path=source_path,
        target_path=target_path,
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Jalankan penerjemahan repositori dari Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    notebook=True,
    images=False,
    dry_run=True,
)
```

Cocok untuk:

- Aplikasi Anda sudah membaca file, buffer, notebook, atau byte gambar.
- Anda memerlukan validasi khusus, penyimpanan, pencatatan log, percobaan ulang, atau alur persetujuan.
- Anda ingin menerjemahkan satu dokumen, notebook, atau gambar tanpa memproses seluruh repositori.
- Anda ingin menerjemahkan repositori, tetapi melalui otomasi Python alih-alih perintah shell.

## Gunakan Server MCP jika

Pilih server MCP jika agen, editor, atau klien yang kompatibel dengan MCP perlu memanggil alat Co-op Translator.

Dalam pengaturan lokal yang biasa, pengguna tidak perlu menjalankan server secara manual. Klien MCP memulai `co-op-translator-mcp` melalui `stdio` saat memerlukan alat tersebut.

Contoh permintaan pengguna yang dapat ditangani agen:

- "Terjemahkan file Markdown ini ke bahasa Korea dan pertahankan tautannya."
- "Terjemahkan file Markdown ini ke bahasa Korea dengan alur kerja MCP berbantuan agen, menggunakan model Anda sendiri untuk bagian-bagian terjemahan."
- "Terjemahkan notebook ini ke bahasa Korea, pertahankan sel kode, dan gunakan MCP Co-op Translator untuk menyusun ulang notebook."
- "Terjemahkan teks dalam gambar ini ke bahasa Jepang dan simpan hasilnya."
- "Jalankan simulasi penerjemahan repositori ke bahasa Spanyol dan beri tahu saya apa yang akan berubah."
- "Tinjau apakah keluaran terjemahan bahasa Korea sudah mutakhir."

Untuk Markdown dan notebook, MCP dapat beroperasi dalam dua mode:

| Mode | Gunakan saat | Alat utama |
| --- | --- | --- |
| Berbantuan agen | Agen host MCP seharusnya menerjemahkan bagian-bagian dengan modelnya sendiri, tanpa kredensial penyedia LLM Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Didukung penyedia | Co-op Translator seharusnya memanggil Azure OpenAI, OpenAI, atau Anthropic secara langsung. | `translate_markdown_content`, `translate_notebook_content` |

Bentuk pemanggilan alat Markdown MCP yang didukung penyedia:

```json
{
  "tool": "translate_markdown_content",
  "arguments": {
    "document": "# Setup\n\nInstall Co-op Translator first.",
    "language_code": "ko",
    "options": {
      "source_path": "docs/setup.md"
    }
  }
}
```

Bentuk pemanggilan alat gambar MCP:

```json
{
  "tool": "translate_image_content",
  "arguments": {
    "image_path": "assets/architecture.png",
    "language_code": "ko",
    "output_path": "translated_images/ko/assets/architecture.png"
  }
}
```

Penerjemahan repositori secara default berjalan dalam mode simulasi melalui MCP:

```json
{
  "tool": "run_translation",
  "arguments": {
    "language_codes": ["ko"],
    "translate_markdown": true,
    "translate_notebooks": true,
    "translate_images": false,
    "dry_run": true
  }
}
```

Cocok untuk:

- Anda menginginkan alur kerja penerjemahan bahasa alami di dalam agen atau editor.
- Anda menginginkan penerjemahan Markdown atau notebook dengan model agen host yang menerjemahkan bagian-bagian yang telah disiapkan.
- Anda ingin agen menerjemahkan konten tertentu, bukan seluruh repositori.
- Anda menginginkan tahap persetujuan sebelum penulisan di seluruh repositori.
- Anda menginginkan satu antarmuka yang menyediakan alat Markdown, notebook, gambar, peninjauan, dan penulisan ulang jalur.

## Cara Ketiganya Saling Melengkapi

CLI adalah pilihan bawaan terbaik bagi manusia yang menerjemahkan repositori. API Python paling cocok ketika kode Anda mengendalikan alur kerja. Server MCP paling cocok ketika agen atau editor mengendalikan alur kerja.

Ketiga jalur menggunakan API publik Co-op Translator yang sama, sehingga Anda dapat memulai dengan CLI, mengotomatiskannya dengan Python nanti, dan menyediakan kemampuan yang sama kepada klien MCP saat membutuhkan alur kerja yang dikendalikan agen.