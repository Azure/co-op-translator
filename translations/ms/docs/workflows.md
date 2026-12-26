# Pilih Aliran Kerja Anda

Co-op Translator boleh digunakan dalam tiga cara: CLI, API Python dan pelayan MCP. Ketiga-tiganya berkongsi keupayaan terjemahan yang sama, tetapi setiap satunya sesuai untuk aliran kerja yang berbeza.

Gunakan halaman ini apabila anda menentukan tempat untuk bermula.

**Jika anda menyunting terjemahan secara manual:** aliran kerja CLI dan Actions lalai akan menterjemah semula fail sumber yang berubah sepenuhnya, jadi perkataan anda dalam fail tersebut mungkin ditulis ganti. Semak perbezaan sebelum menerima kemas kini. Untuk mengekalkan suntingan yang diterima pada peringkat blok Markdown, gunakan pilihan [penyedia keadaan terjemahan API Python](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Keputusan Pantas

| Jika anda mahu... | Gunakan | Mulakan di sini |
| --- | --- | --- |
| Terjemah atau semak repositori dari terminal | CLI | [Rujukan CLI](cli.md) |
| Tambahkan terjemahan pada skrip Python, perkhidmatan, notebook atau tugas CI | API Python | [API Python](api.md) |
| Minta ejen AI menterjemah atau menyegerakkan dokumentasi repositori | kemahiran ejen | [aliran kerja ejen AI](agents.md) |
| Benarkan editor atau klien yang serasi dengan MCP memanggil alat terjemahan | Pelayan MCP | [Pelayan MCP](mcp.md) |
| Terjemah satu dokumen Markdown, notebook atau imej yang telah dimuatkan oleh aplikasi anda | API Python atau Pelayan MCP | [API Python](api.md) atau [Pelayan MCP](mcp.md) |
| Terjemah seluruh repositori dengan folder output dan metadata standard | CLI atau `run_translation` | [Rujukan CLI](cli.md) atau [API Python](api.md) |

## Gunakan CLI apabila

Pilih CLI apabila seseorang atau tugas CI mengendalikan terjemahan repositori dari shell.

CLI ialah laluan paling langsung apabila anda mahu Co-op Translator mengesan fail projek, menghasilkan output terjemahan, mengekalkan susun atur projek, mengemas kini metadata dan menjalankan arahan semakan.

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -md -nb
co-op-review -l "ko"
migrate-links -l "ko" --dry-run
```

Contoh ini menterjemah Markdown dan notebook. Tambahkan `-img` hanya selepas mengkonfigurasi [penyedia imej](configuration.md#azure-ai-vision). Untuk larian pertama yang hanya melibatkan Markdown, ikuti [Terjemahan pertama anda](first-translation.md).

Sesuai untuk:

- Anda menterjemah repositori dari terminal.
- Anda mahukan arahan yang boleh diulang untuk aliran kerja CI atau keluaran.
- Anda mahukan pengesanan projek, laluan output, metadata, pembersihan dan semakan terbina dalam.
- Anda lebih suka antara muka arahan berbanding menulis kod Python.

## Gunakan API Python apabila

Pilih API Python apabila kod anda sendiri sepatutnya mengawal aliran kerja.

API ini berguna untuk aplikasi, skrip automasi, notebook, perkhidmatan dan saluran paip tersuai. API ini membolehkan anda memanggil API terjemahan kandungan peringkat rendah untuk fail individu, atau menjalankan orkestrasi peringkat repositori yang sama seperti yang digunakan oleh CLI.

Terjemah satu dokumen Markdown dan tentukan tempat untuk menyimpannya:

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

Jalankan terjemahan repositori daripada Python:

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

Sesuai untuk:

- Aplikasi anda sudah membaca fail, penimbal, notebook atau bait imej.
- Anda memerlukan pengesahan, storan, pengelogan, percubaan semula atau aliran kelulusan tersuai.
- Anda mahu menterjemah satu dokumen, notebook atau imej tanpa memproses seluruh repositori.
- Anda mahu menterjemah repositori, tetapi melalui automasi Python dan bukannya arahan shell.

## Gunakan Pelayan MCP apabila

Pilih pelayan MCP apabila ejen, editor atau klien yang serasi dengan MCP sepatutnya memanggil alat Co-op Translator.

Dalam persediaan tempatan biasa, pengguna tidak perlu menjalankan pelayan secara manual. Klien MCP memulakan `co-op-translator-mcp` melalui `stdio` apabila memerlukan alat tersebut.

Contoh permintaan pengguna yang boleh dikendalikan oleh ejen:

- "Terjemahkan fail Markdown ini ke bahasa Korea dan pastikan pautannya betul."
- "Terjemahkan fail Markdown ini ke bahasa Korea dengan aliran kerja MCP berbantu ejen, menggunakan model anda sendiri untuk cebisan terjemahan."
- "Terjemahkan notebook ini ke bahasa Korea, kekalkan sel kod dan gunakan MCP Co-op Translator untuk membina semula notebook."
- "Terjemahkan teks dalam imej ini ke bahasa Jepun dan simpan hasilnya."
- "Jalankan simulasi terjemahan repositori ke bahasa Sepanyol dan beritahu saya perkara yang akan berubah."
- "Semak sama ada output terjemahan bahasa Korea adalah terkini."

Untuk Markdown dan notebook, MCP boleh berfungsi dalam dua mod:

| Mod | Gunakan apabila | Alat utama |
| --- | --- | --- |
| Berbantu ejen | Ejen hos MCP sepatutnya menterjemah cebisan menggunakan modelnya sendiri, tanpa kelayakan penyedia LLM Co-op Translator. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Disokong penyedia | Co-op Translator sepatutnya memanggil Azure OpenAI, OpenAI atau Anthropic secara langsung. | `translate_markdown_content`, `translate_notebook_content` |

Bentuk panggilan alat Markdown MCP yang disokong penyedia:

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

Bentuk panggilan alat imej MCP:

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

Terjemahan repositori secara lalai dijalankan dalam mod simulasi melalui MCP:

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

Sesuai untuk:

- Anda mahu aliran kerja terjemahan bahasa semula jadi dalam ejen atau editor.
- Anda mahu terjemahan Markdown atau notebook yang cebisan disediakannya diterjemahkan oleh model ejen hos.
- Anda mahu ejen menterjemah kandungan terpilih dan bukannya seluruh repositori.
- Anda mahu langkah kelulusan sebelum perubahan dibuat pada seluruh repositori.
- Anda mahu satu antara muka yang menyediakan alat Markdown, notebook, imej, semakan dan penulisan semula laluan.

## Cara Ketiga-tiganya Saling Melengkapi

CLI ialah pilihan lalai terbaik untuk manusia yang menterjemah repositori. API Python paling sesuai apabila kod anda mengendalikan aliran kerja. Pelayan MCP paling sesuai apabila ejen atau editor mengendalikan aliran kerja.

Ketiga-tiga laluan menggunakan API awam Co-op Translator yang sama, jadi anda boleh bermula dengan CLI, mengautomasikan dengan Python kemudian dan menyediakan keupayaan yang sama kepada klien MCP apabila anda memerlukan aliran kerja yang dikendalikan ejen.