# Panduan Pemelihara

Halaman ini merangkum hubungan antara API, CLI, dan situs dokumentasi.

## Batas API Publik

API Python yang stabil diekspor dari:

```python
co_op_translator.api
```

API publik diatur ke dalam helper penerjemahan konten, helper penulisan ulang jalur, orkestrasi proyek, dan peninjauan:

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

`TranslationStateProvider` adalah batas persistensi untuk integrasi terhosting.
Kandidat yang dihasilkan harus tetap terpisah dari baseline yang diterima agar
terjemahan yang belum digabungkan tidak menjadi sumber kebenaran.

Saat menambahkan API publik baru, perbarui:

- `src/co_op_translator/api/__init__.py`
- `docs/api.md`
- pengujian API terkait di bawah `tests/co_op_translator/`seperti `test_api.py` atau `test_review_api.py`

Hindari mendokumentasikan `core` modul tingkat rendah sebagai API stabil, kecuali proyek bermaksud mendukungnya secara langsung.

## Titik masuk CLI

Paket ini mendefinisikan skrip Poetry berikut:

```toml
[tool.poetry.scripts]
translate = "co_op_translator.__main__:main"
evaluate = "co_op_translator.__main__:main"
migrate-links = "co_op_translator.__main__:main"
co-op-review = "co_op_translator.__main__:main"
co-op-translator-mcp = "co_op_translator.mcp.server:main"
```

`src/co_op_translator/__main__.py` mendispatch berdasarkan nama skrip:

- `translate` memanggil `co_op_translator.cli.translate.translate_command`
- `evaluate` memanggil `co_op_translator.cli.evaluate.evaluate_command`
- `migrate-links` memanggil `co_op_translator.cli.migrate_links.migrate_links_command`
- `co-op-review` memanggil `co_op_translator.cli.review.review_command`

`co-op-translator-mcp` melewati `__main__.py` dan memanggil `co_op_translator.mcp.server:main` secara langsung.

Saat menambahkan atau mengubah opsi CLI, perbarui:

- yang terkait `src/co_op_translator/cli/*.py` perintah
- `docs/cli.md`
- pengujian terkait CLI, jika perilakunya berubah

## Server MCP

Server MCP diimplementasikan di:

```python
co_op_translator.mcp.server
```

Server ini sengaja membungkus API Python publik, bukan memanggil modul tingkat rendah `core` Modul. Pertahankan batas ini agar klien MCP, pemanggil Python, dan CLI memiliki perilaku yang sama.

Saat menambahkan atau mengubah alat MCP, perbarui:

- `src/co_op_translator/mcp/server.py`
- `tests/co_op_translator/test_mcp_server.py`
- `docs/mcp.md`
- `docs/api.md` jika permukaan API publik berubah

Alat penerjemahan repositori dapat dipanggil oleh model melalui MCP dan dapat menulis banyak file. Tetapkan `dry_run=True` sebagai default dan wajibkan `confirm_write=True` sebelum penerjemahan proyek yang tidak berjalan dalam mode dry-run.

## Alur penerjemahan

Alur penerjemahan proyek tingkat tinggi adalah sebagai berikut:

1. Uraikan argumen CLI atau parameter API.
2. Validasi konfigurasi LLM dengan `LLMConfig`.
3. Validasi penyedia gambar yang dikonfigurasi jika penerjemahan gambar dipilih.
4. Normalkan kode bahasa.
5. Deteksi alias folder bahasa lama.
6. Perkirakan volume penerjemahan.
7. Perbarui bagian README tentang bahasa/dan kursus bila berlaku.
8. Serahkan penerjemahan proyek kepada `ProjectTranslator`.
9. `ProjectTranslator` mendelegasikan pemrosesan file kepada `TranslationManager`.

`TranslationManager` tersusun dari mixin tipe file yang berfokus pada tugas tertentu:

- `ProjectMarkdownTranslationMixin` menangani pembacaan file Markdown, penerjemahan konten, penulisan ulang jalur, metadata, penafian, dan penulisan file.
- `ProjectNotebookTranslationMixin` menangani pembacaan file notebook, penerjemahan sel Markdown, penulisan ulang jalur, metadata, penafian, dan penulisan file.
- `ProjectImageTranslationMixin` menangani penemuan gambar, ekstraksi teks/penerjemahan, penulisan gambar hasil render, dan metadata.

API konten tingkat rendah melewati alur kerja proyek:

1. `translate_markdown_content` dan `translate_notebook_content` hanya menerjemahkan konten dalam memori.
2. `translate_image_content` menerjemahkan teks dalam satu gambar dan mengembalikan objek gambar hasil render.
3. `rewrite_markdown_paths` dan `rewrite_notebook_paths` adalah helper pascapemrosesan eksplisit. Helper ini tidak melakukan penerjemahan maupun penulisan proyek.

## Alur peninjauan

Alur peninjauan deterministik adalah sebagai berikut:

1. Uraikan argumen CLI atau parameter API.
2. Normalkan kode bahasa yang diminta.
3. Buat satu atau beberapa target peninjauan dari `root_dir`, `root_dirs`, atau `groups`.
4. Batasi file sumber secara opsional dengan `--changed-from`.
5. Jalankan pemeriksaan deterministik untuk struktur, kemutakhiran terjemahan, integritas Markdown, serta jalur/tautan/gambar lokal.
6. Cetak keluaran dalam teks atau Markdown bergaya GitHub.
7. Keluar dengan status gagal jika ditemukan kesalahan peninjauan.

Alur peninjauan tidak memerlukan kunci API dan tetap tersedia untuk pemeriksaan lokal atau CI konsumen yang diaktifkan secara opsional. Repositori ini tidak menjalankan `co-op-review` secara otomatis pada setiap pull request.

## Memperbarui dependensi yang dipatok

Setelah mengubah dependensi di `pyproject.toml`, jalankan `poetry lock` dan buat ulang kedua ekspor dengan `poetry-plugin-export`. Pertahankan hash SHA-256.

```bash
poetry export --only main -o requirements.txt
echo '-r requirements.txt' > requirements-dev.txt
poetry export --only dev >> requirements-dev.txt
```

Pertahankan `az-ai-healthcheck[vision]` dan `pyjwt[crypto]` di `requirements.txt` jika eksportir tidak menyertakan nama tambahan. Jalankan `python -m pytest tests/test_dependency_manifests.py` untuk memeriksa versi, hash, dan ekstra terhadap file lock.

Lingkungan bootstrap build, dokumentasi, dan Poetry memiliki file `requirements-*.in` terpisah. Untuk menyegarkan salah satunya, jalankan perintah di bagian `.txt` header terkait dengan `--upgrade`. Pekerjaan fuzz menggunakan wheel Linux x86-64 untuk Python 3.12 di `requirements-fuzz.txt`.

## Situs dokumentasi

Situs dokumentasi dikonfigurasi oleh:

```text
mkdocs.yml
requirements-docs.txt
docs/
```

Direktori `docs/` adalah sumber dokumentasi kanonis. Jangan menambahkan panduan baru untuk pengguna akhir di luar direktori ini, kecuali proyek sengaja memperkenalkan permukaan dokumentasi terbitan lainnya.

Bangun secara lokal:

```bash
python -m pip install --require-hashes -r requirements-docs.txt
python -m mkdocs build --strict
```

Pratinjau secara lokal:

```bash
python -m mkdocs serve
```

Situs yang dihasilkan ditulis ke `site/`, yang diabaikan oleh git.

## Alur kerja GitHub Pages

`.github/workflows/docs.yml` membangun situs pada pull request dan menerapkannya saat push ke `main`.

Alur kerja ini memasang:

```bash
pip install --require-hashes -r requirements-docs.txt
```

Alur kerja dokumentasi hanya memasang toolchain dokumentasi. `mkdocs.yml` merujuk `mkdocstrings` ke `src/` agar halaman API publik dapat dirender dari pohon sumber tanpa memasang seluruh rangkaian dependensi runtime. Jika dokumentasi API di masa mendatang memerlukan impor penyedia runtime opsional selama proses build, perbarui keduanya `.github/workflows/docs.yml` dan panduan ini secara bersamaan.

## Standar mutu dokumentasi

Sebelum menggabungkan perubahan dokumentasi, jalankan:

```bash
python -m mkdocs build --strict
git diff --check
```

Gunakan build ketat agar tautan rusak, entri navigasi tidak valid, dan masalah rendering API terdeteksi sejak awal.