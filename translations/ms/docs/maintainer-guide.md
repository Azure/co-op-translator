# Panduan Penyelenggara

Halaman ini merumuskan cara API, CLI dan tapak dokumentasi disepadukan.

## Sempadan API awam

API Python yang stabil dieksport daripada:

```python
co_op_translator.api
```

API awam disusun kepada pembantu penterjemahan kandungan, pembantu penulisan semula laluan, penyelarasan projek dan semakan:

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

`TranslationStateProvider` ialah sempadan kegigihan untuk integrasi terhos.
Ia mesti memisahkan calon yang dijana daripada garis dasar yang diterima supaya
terjemahan yang belum digabungkan tidak boleh menjadi sumber kebenaran.

Apabila menambah API awam baharu, kemas kini:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- ujian API yang berkaitan di bawah `tests/co_op_translator/`, seperti `test_api.py` atau `test_review_api.py`

Elakkan daripada mendokumenkan modul `core` peringkat lebih rendah sebagai API stabil melainkan projek berhasrat untuk menyokongnya secara langsung.

## Titik masuk CLI

Pakej ini mentakrifkan skrip Poetry berikut:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` mengagihkan tugas berdasarkan nama skrip:

- `translate` memanggil `co_op_translator.cli.translate.translate_command`
- `evaluate` memanggil `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` memanggil `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` memanggil `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` memintas `__main__.py` dan memanggil `co_op_translator.mcp.server:main` secara langsung.

Apabila menambah atau mengubah pilihan CLI, kemas kini:

- yang berkaitan `src/co_op_translator/cli/*.py` arahan
- `docs/cli.md`
- ujian berkaitan CLI, jika tingkah laku berubah

## Pelayan MCP

Pelayan MCP dilaksanakan dalam:

```python
co_op_translator.mcp.server
```

Pelayan ini sengaja membalut API Python awam dan bukannya memanggil modul `core` peringkat lebih rendah. Kekalkan sempadan ini supaya klien MCP, pemanggil Python dan CLI berkongsi tingkah laku yang sama.

Apabila menambah atau mengubah alat MCP, kemas kini:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` jika permukaan API awam berubah

Alat penterjemahan repositori boleh dipanggil oleh model melalui MCP dan boleh menulis banyak fail. Kekalkan `dry_run=True` sebagai tetapan lalai dan wajibkan `confirm_write=True` sebelum penterjemahan projek bukan percubaan.

## Aliran penterjemahan

Aliran penterjemahan projek peringkat tinggi adalah seperti berikut:

1. Huraikan argumen CLI atau parameter API.
2. Sahkan konfigurasi LLM dengan `LLMConfig`.
3. Sahkan penyedia imej yang dikonfigurasikan apabila penterjemahan imej dipilih.
4. Seragamkan kod bahasa.
5. Kesan alias folder bahasa legasi.
6. Anggarkan jumlah penterjemahan.
7. Kemas kini bahagian bahasa/kursus README jika berkenaan.
8. Serahkan penterjemahan projek kepada `ProjectTranslator`.
9. `ProjectTranslator` mengagihkan pemprosesan fail kepada `TranslationManager`.

`TranslationManager` dibina daripada mixin jenis fail yang khusus:

- `ProjectMarkdownTranslationMixin` mengendalikan pembacaan fail Markdown, penterjemahan kandungan, penulisan semula laluan, metadata, penafian dan penulisan.
- `ProjectNotebookTranslationMixin` mengendalikan pembacaan fail notebook, penterjemahan sel Markdown, penulisan semula laluan, metadata, penafian dan penulisan.
- `ProjectImageTranslationMixin` mengendalikan pencarian imej, pengekstrakan teks/penterjemahan, penulisan imej terpapar dan metadata.

API kandungan peringkat lebih rendah melangkau aliran kerja projek:

1. `translate_markdown_content` dan `translate_notebook_content` hanya menterjemahkan kandungan dalam memori.
2. `translate_image_content` menterjemahkan teks dalam satu imej dan mengembalikan objek imej terpapar.
3. `rewrite_markdown_paths` dan `rewrite_notebook_paths` ialah pembantu pascapemprosesan yang jelas. Pembantu ini tidak melakukan penterjemahan atau penulisan projek.

## Aliran semakan

Aliran semakan deterministik adalah seperti berikut:

1. Huraikan argumen CLI atau parameter API.
2. Seragamkan kod bahasa yang diminta.
3. Bina satu atau lebih sasaran semakan daripada `root_dir`, `root_dirs`, atau `groups`.
4. Hadkan fail sumber secara pilihan dengan `--changed-from`.
5. Jalankan semakan deterministik untuk struktur, kesegaran terjemahan, integriti Markdown dan laluan pautan/imej.
6. Cetak sama ada output teks atau Markdown berformat GitHub.
7. Keluar dengan kegagalan apabila ralat semakan ditemui.

Aliran semakan tidak memerlukan kunci API dan kekal tersedia untuk semakan setempat atau CI pengguna secara pilihan. Repositori ini tidak menjalankan `co-op-review` secara automatik pada setiap permintaan tarik.

## Mengemas kini kebergantungan yang dipinkan

Selepas mengubah kebergantungan dalam `pyproject.toml`, jalankan `poetry lock` dan jana semula kedua-dua eksport dengan `poetry-plugin-export`. Kekalkan cincangan SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Kekalkan `az-ai-healthcheck[vision]` dan `pyjwt[crypto]` dalam `requirements.txt` jika pengeksport tidak menyertakan nama tambahan. Jalankan `python -m pytest tests/test_dependency_manifests.py` untuk menyemak versi, cincangan dan tambahan berbanding fail kunci.

Persekitaran binaan, dokumentasi dan bootstrap Poetry mempunyai fail `requirements-*.in` yang berasingan. Untuk menyegarkan salah satu daripadanya, jalankan arahan dalam pengepala yang sepadan `.txt` dengan `--upgrade`. Tugas fuzz menggunakan roda Linux x86-64 untuk Python 3.12 dalam `requirements-fuzz.txt`.

## Tapak dokumentasi

Tapak dokumentasi dikonfigurasikan oleh:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Direktori `docs/` ialah sumber dokumentasi kanonik. Jangan tambah panduan pengguna akhir baharu di luar direktori ini melainkan projek sengaja memperkenalkan satu lagi permukaan dokumentasi yang diterbitkan.

Bina secara setempat:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Pratonton secara setempat:

```bash
python -m mkdocs serve
```

Tapak yang dijana ditulis ke `site/`, yang diabaikan oleh git.

## Aliran kerja GitHub Pages

`.github/workflows/docs.yml` membina tapak pada permintaan tarik dan menerbitkannya pada tolakan ke `main`.

Aliran kerja ini memasang:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Aliran kerja dokumentasi hanya memasang rantaian alat dokumentasi. `mkdocs.yml` menunjuk `mkdocstrings` kepada `src/` supaya halaman API awam boleh dipaparkan daripada pepohon sumber tanpa memasang set penuh kebergantungan masa jalan. Jika dokumentasi API pada masa hadapan memerlukan pengimportan penyedia masa jalan pilihan semasa binaan, kemas kini kedua-dua `.github/workflows/docs.yml` dan panduan ini bersama-sama.

## Piawaian kualiti dokumentasi

Sebelum menggabungkan perubahan dokumentasi, jalankan:

```bash
python -m mkdocs build --strict
git diff --check
```

Gunakan binaan ketat supaya pautan rosak, entri navigasi tidak sah dan isu pemaparan API dikesan lebih awal.