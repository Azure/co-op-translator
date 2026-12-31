# Arahan aliran kerja

Jalankan arahan menggunakan persekitaran Python projek dan dari akar sumber,
melainkan akar ditentukan secara eksplisit. Gantikan bahasa contoh dengan pilihan
pengguna.

## Terjemahan dan penyegerakan repositori

Untuk Markdown dan notebook dalam `translations/<lang>/` susun atur lalai:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Gunakan hanya `-md` apabila notebook di luar skop. Tanpa bendera jenis kandungan,
terjemahan merangkumi imej dan memerlukan konfigurasi Vision.
CLI semakan memeriksa Markdown dan notebook bersama-sama; gunakan `run_review` dengan
jenis eksplisit apabila semakan yang lebih khusus diperlukan. Semakan melaporkan kod keluar bukan sifar
status, atau menaikkan `RuntimeError` melalui Python, apabila menemui ralat. Periksa
isu yang dilaporkan sebelum menganggap ini sebagai kegagalan pelaksanaan.

Arahan kedua membuat panggilan kepada penyedia dan menulis fail. Orkestrasi biasa
juga boleh mengemas kini jadual bahasa README, memindahkan folder bahasa legasi, dan
membersihkan terjemahan yatim. Periksa perbezaan akhir. `-y` membuang
gesaan; ia tidak meluaskan kebenaran pengguna.

Kemajuan berstruktur menggunakan `co-op.translation.event.v1`. Baca `type`, `stage_key`,
`language`, `current_path`, `completed`, dan `total` jika tersedia. Kiraan adalah khusus
peringkat. Periksa ralat dan semakan akhir, bukan hanya peristiwa terakhir.
`--dry-run` tidak menulis fail peristiwa.

Untuk susun atur tersuai, gunakan API awam. Ini berfungsi tanpa bergantung pada bendera direktori output CLI yang lebih baharu:
:

```python
from co_op_translator.api import run_review, run_translation

settings = dict(
    language_codes="ko ja",
    root_dir="./docs",
    translations_dir="i18n",
    markdown=True,
)
run_translation(**settings, dry_run=True)
# After checking the preview, run these in the same environment:
run_translation(**settings, json_events_path="translation-events.ndjson")
run_translation(**settings, dry_run=True)
run_review(**settings)
```

Semak susun atur tersuai dengan teliti: jika diagnostik menganggap terjemahan yang dijana
sebagai fail sumber, periksa penemuan dan pengecualian sebelum mentafsir kiraan.
Jangan padam terjemahan atau menyekat seluruh kelas amaran untuk meluluskan semakan.

Untuk MCP sedia ada, panggil `run_translation` dengan tetapan yang sama dan
`dry_run=true`. Untuk melaksanakan kerja yang telah dibenarkan, tetapkan `dry_run=false` dan
`confirm_write=true`. Periksa `ok`, `error`, dan `events`. Gunakan `run_review`
selepas itu. Nama alat mungkin mempunyai ruang nama khusus hos.

## Markdown berbantukan ejen

API Python awam dan MCP menggunakan kontrak prepare/finish yang sama. Dengan Python,
simpan tugasan dan cebisan terjemahan sebagai JSON UTF-8 di luar imbasan sumber jika
arahan berasingan perlu berkongsi keadaan. Jangan simpan keadaan tugasan hanya dalam memori
merentasi proses shell.

```python
from co_op_translator.api import (
    start_markdown_agent_translation,
    finish_markdown_agent_translation,
)

job = start_markdown_agent_translation(
    document=source_text,
    language_code="ko",
    source_path="docs/guide.md",
)
# Read job["chunks"]. Translate each chunk["source"] using chunk["prompt"].
# Keep every placeholder exactly as returned. Use chunk["id"] as chunk_id.
translated_chunks = [
    {"chunk_id": chunk_id, "translated_text": translated_text}
    for chunk_id, translated_text in completed_translations
]
result = finish_markdown_agent_translation(job, translated_chunks)
# Inspect result["warnings"], then use result["content"].
```

`source_text` dan `completed_translations` di atas ialah sumber dan terjemahan sebenar
yang dibekalkan oleh ejen hos. Ia bukan gelung penyedia automatik.
Jika destinasi mengubah laluan relatif, panggil `rewrite_markdown_paths`
sebelum menyimpan dan periksa contoh kod yang ditulis semula:

```python
from co_op_translator.api import rewrite_markdown_paths

content = rewrite_markdown_paths(
    result["content"],
    source_path="docs/guide.md",
    target_path="translations/ko/docs/guide.md",
    policy={
        "language_code": "ko",
        "root_dir": ".",
        "translations_dir": "translations",
        "translation_types": ["markdown"],
    },
)
```

Dengan MCP, hantar yang asal lengkap `job` dan cebisan terjemahan kepada
`finish_markdown_agent_translation`, kemudian tulis yang dipulangkan `content`.

## Notebook berbantukan ejen

Gunakan `start_notebook_agent_translation(notebook, language_code, source_path)` dan
`finish_notebook_agent_translation(job, translated_chunks)` sebagai gantinya. Terjemahkan
cebisan sel Markdown yang dipulangkan. Kekalkan ID sel, kod, output, kiraan pelaksanaan,
dan metadata notebook. Gunakan `rewrite_notebook_paths` untuk laluan yang diubah.
Hasil finish menyimpan rentetan JSON dalam `result["notebook"]`; Markdown
menggunakan `result["content"]`. Periksa `result["warnings"]`, huraikan JSON notebook
dan bandingkan sel bukan Markdown dengan sumber.

## Konfigurasi dan rujukan semasa

Gunakan konfigurasi sedia ada. Kelompok repositori memerlukan kelayakan Azure OpenAI, OpenAI atau
Anthropic; teks imej juga memerlukan Azure AI Vision. Mod ejen hos
di atas tidak menggunakan kelayakan penyedia tersebut.

- [Konfigurasi penyedia](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Persediaan dan alat MCP](https://azure.github.io/co-op-translator/mcp/)
- [Rujukan CLI](https://azure.github.io/co-op-translator/cli/)

Rujuk bantuan versi yang dipasang dan rujukan ini apabila tingkah laku berbeza.