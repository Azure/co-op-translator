# Perintah alur kerja

Jalankan perintah dengan lingkungan Python proyek dan dari direktori sumber,
kecuali jika direktori root ditentukan secara eksplisit. Ganti bahasa contoh dengan
pilihan pengguna.

## Penerjemahan dan sinkronisasi repositori

Untuk Markdown dan notebook dalam `translations/<lang>/` tata letak default:

```bash
translate -r . -l "ko ja" -md -nb --dry-run
translate -r . -l "ko ja" -md -nb -y --json-events translation-events.ndjson
translate -r . -l "ko ja" -md -nb --dry-run
co-op-review -r . -l "ko ja"
```

Gunakan hanya `-md` jika notebook berada di luar cakupan. Tanpa flag jenis konten,
penerjemahan mencakup gambar dan memerlukan konfigurasi Vision.
CLI peninjauan memeriksa Markdown dan notebook secara bersamaan; gunakan `run_review` dengan
jenis eksplisit jika peninjauan yang lebih terbatas diperlukan. Peninjauan menghasilkan status keluar bukan nol
atau memunculkan `RuntimeError` melalui Python saat menemukan kesalahan. Periksa
masalah yang dilaporkan sebelum menganggapnya sebagai kegagalan eksekusi.

Perintah kedua memanggil penyedia dan menulis file. Orkestrasi normal
juga dapat memperbarui tabel bahasa README, memigrasikan folder bahasa lama, dan
membersihkan terjemahan yatim. Periksa diff akhir. `-y` menghapus
perintah interaktif; ini tidak memperluas otorisasi pengguna.

Kemajuan terstruktur menggunakan `co-op.translation.event.v1`. Baca `type`, `stage_key`,
`language`, `current_path`, `completed`, dan `total` jika tersedia. Jumlahnya khusus untuk tiap tahap. Periksa kesalahan dan hasil peninjauan akhir, bukan hanya peristiwa terakhir.
Periksa kesalahan dan hasil peninjauan akhir, bukan hanya peristiwa terakhir.
`--dry-run` tidak menulis file peristiwa.

Untuk tata letak khusus, gunakan API publik. Ini berfungsi tanpa bergantung pada flag direktori keluaran CLI yang lebih baru:
Untuk tata letak khusus, gunakan API publik. Ini berfungsi tanpa bergantung pada flag direktori keluaran CLI yang lebih baru:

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

Tinjau tata letak khusus dengan cermat: jika diagnostik menganggap terjemahan yang dihasilkan sebagai file sumber, periksa penemuan dan pengecualian sebelum menafsirkan jumlahnya.
Jangan hapus terjemahan atau menekan seluruh kelas peringatan agar peninjauan berhasil.
Jangan hapus terjemahan atau menekan seluruh kelas peringatan agar peninjauan berhasil.

Untuk MCP yang sudah ada, panggil `run_translation` dengan pengaturan yang sama dan
`dry_run=true`Untuk menjalankan pekerjaan yang sudah diotorisasi, tetapkan `dry_run=false` dan
`confirm_write=true`Periksa `ok`, `error`, dan `events`. Gunakan `run_review`
setelahnya. Nama alat mungkin memiliki namespace khusus host.

## Markdown dengan bantuan agen

API Python publik dan MCP menggunakan kontrak persiapan//penyelesaian yang sama. Dengan Python,
simpan pekerjaan dan potongan terjemahan sebagai JSON UTF-8 di luar pemindaian sumber jika
perintah terpisah perlu berbagi status. Jangan hanya menyimpan status pekerjaan di memori
di antara proses shell.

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

`source_text` dan `completed_translations` di atas adalah sumber dan terjemahan aktual yang
diberikan oleh agen host. Keduanya bukan loop penyedia otomatis. Jika tujuan mengubah jalur relatif, panggil
sebelum menyimpan dan periksa contoh kode yang ditulis ulang: `rewrite_markdown_paths`
sebelum menyimpan dan periksa contoh kode yang ditulis ulang:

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

Dengan MCP, kirim seluruh teks asli `job` dan potongan terjemahan ke
`finish_markdown_agent_translation`, lalu tulis hasil yang dikembalikan `content`.

## Notebook dengan bantuan agen

Gunakan `start_notebook_agent_translation(notebook, language_code, source_path)` dan
`finish_notebook_agent_translation(job, translated_chunks)` sebagai gantinya. Terjemahkan
potongan sel Markdown yang dikembalikan. Pertahankan ID sel, kode, keluaran, jumlah eksekusi, dan metadata notebook. Gunakan
potongan sel Markdown yang dikembalikan. Pertahankan ID sel, kode, keluaran, jumlah eksekusi, dan metadata notebook. Gunakan `rewrite_notebook_paths` untuk jalur yang berubah.
Hasil penyelesaian menyimpan string JSON di `result["notebook"]`; Markdown
menggunakan `result["content"]`Periksa `result["warnings"]`, uraikan JSON notebook
dan bandingkan sel non-Markdown dengan sumbernya.

## Konfigurasi dan referensi saat ini

Gunakan konfigurasi yang sudah ada. Batch repositori memerlukan kredensial Azure OpenAI, OpenAI, atau
Anthropic; teks dalam gambar juga memerlukan Azure AI Vision. Mode agen host
di atas tidak menggunakan kredensial penyedia tersebut.

- [Konfigurasi penyedia](https://azure.github.io/co-op-translator/configuration/)
- [API Python](https://azure.github.io/co-op-translator/api/)
- [Penyiapan dan alat MCP](https://azure.github.io/co-op-translator/mcp/)
- [Referensi CLI](https://azure.github.io/co-op-translator/cli/)

Lihat bantuan versi terpasang dan referensi berikut jika perilakunya berbeda.