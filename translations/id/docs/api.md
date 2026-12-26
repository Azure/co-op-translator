# API Python

API Python publik yang stabil diekspor dari `co_op_translator.api`. Sebagian besar integrasi menggunakan salah satu alur kerja berikut:

| Skenario | Gunakan ini ketika | API utama |
| --- | --- | --- |
| Menerjemahkan file atau dokumen satu per satu | Aplikasi Anda membaca konten sumber, memanggil Co-op Translator untuk menerjemahkannya, lalu menentukan tempat menyimpan hasilnya. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Menyiapkan konten untuk diterjemahkan oleh agen host | Host MCP atau model aplikasi Anda akan menerjemahkan potongan, sedangkan Co-op Translator menangani pemotongan dan penyusunan ulang. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Menerjemahkan seluruh repositori | Anda ingin API Python berperilaku seperti CLI dan menangani penemuan, jalur keluaran, metadata, pembersihan, dan penulisan. | `run_translation` |

Sebagian besar modul tingkat lebih rendah di bawah `core`, `config`, `review`, dan `utils` merupakan detail implementasi yang digunakan oleh titik masuk API ini.

Klien MCP menggunakan API publik yang sama melalui [Server MCP](mcp.md). Gunakan halaman ini saat memanggil Python secara langsung, dan panduan MCP saat mengekspos Co-op Translator kepada agen atau editor. Jika Anda sedang memilih antara CLI, API Python, dan MCP, mulailah dengan [Pilih Alur Kerja Anda](workflows.md).

## Alur API untuk Pengguna Baru

Mulai di sini jika Anda memanggil Co-op Translator dari kode Python:

1. Konfigurasikan penyedia LLM seperti yang dijelaskan dalam [Konfigurasi](configuration.md), kecuali jika Anda hanya menyiapkan potongan Markdown atau notebook untuk diterjemahkan oleh agen host.
2. Tentukan apakah aplikasi Anda menangani I/O.
3. Gunakan API konten jika aplikasi Anda membaca dan menulis file satu per satu.
4. Gunakan `run_translation` jika Co-op Translator seharusnya memproses repositori seperti CLI.
5. Gunakan `run_review` setelah penerjemahan jika Anda memerlukan pemeriksaan deterministik dalam otomatisasi.

| Tujuan | API untuk memulai |
| --- | --- |
| Menerjemahkan satu string atau file Markdown | `translate_markdown_content` |
| Menerjemahkan satu payload notebook | `translate_notebook_content` |
| Menerjemahkan satu gambar | `translate_image_content` |
| Meminta agen host menerjemahkan potongan Markdown atau notebook | `start_markdown_agent_translation` atau `start_notebook_agent_translation` |
| Menulis ulang tautan terjemahan setelah memilih jalur keluaran | `rewrite_markdown_paths` atau `rewrite_notebook_paths` |
| Menerjemahkan seluruh repositori | `run_translation` |
| Meninjau hasil terjemahan | `run_review` |

## Skenario 1: Menerjemahkan File atau Dokumen Satu per Satu

Gunakan alur kerja ini jika Anda sudah memiliki file, buffer editor, payload notebook, permintaan MCP, atau input pipeline khusus. Kode Anda menangani I/O:

1. Baca konten sumber.
2. Panggil API penerjemahan konten.
3. Opsional, panggil API penulisan ulang jalur jika konten terjemahan akan ditulis ke folder terjemahan proyek.
4. Simpan atau kembalikan hasil dari aplikasi Anda.

API penerjemahan konten tidak menjalankan penemuan proyek, tidak menulis metadata, tidak menambahkan penafian, dan tidak menulis ulang tautan secara otomatis.

### File Markdown

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_markdown_paths,
    translate_markdown_content,
)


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
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten, encoding="utf-8")


asyncio.run(main())
```

Jika Markdown terjemahan tidak akan ditempatkan dalam tata letak proyek Co-op Translator, lewati `rewrite_markdown_paths` dan simpan string terjemahan secara langsung.

### File Notebook

```python
import asyncio
from pathlib import Path

from co_op_translator.api import (
    rewrite_notebook_paths,
    translate_notebook_content,
)


async def main() -> None:
    source_path = Path("docs/tutorial.ipynb")
    target_path = Path("translations/ja/docs/tutorial.ipynb")

    translated_json = await translate_notebook_content(
        source_path.read_text(encoding="utf-8"),
        "ja",
        {"source_path": source_path},
    )

    rewritten_json = rewrite_notebook_paths(
        translated_json,
        source_path=source_path,
        target_path=target_path,
        policy={
            "language_code": "ja",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["notebook", "images"],
        },
    )

    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(rewritten_json, encoding="utf-8")


asyncio.run(main())
```

`translate_notebook_content` menerjemahkan sel Markdown dan mempertahankan sel non-Markdown. Penulisan ulang jalur hanya diterapkan pada sel Markdown.

### File Gambar

```python
from pathlib import Path

from co_op_translator.api import translate_image_content

source_path = Path("docs/images/hero.png")
target_path = Path("translated_images/fr/hero.png")

translated_image = translate_image_content(
    source_path,
    "fr",
    {
        "root_dir": ".",
        "fast_mode": False,
    },
)

target_path.parent.mkdir(parents=True, exist_ok=True)
translated_image.save(target_path)
```

`translate_image_content` membaca gambar sumber dan mengembalikan `PIL.Image.Image`. Fungsi ini tidak menulis metadata gambar terjemahan.

## Skenario 2: Menerjemahkan Seluruh Repositori

Gunakan alur kerja ini jika Anda ingin API Python berperilaku seperti `translate` CLI. `run_translation` menemukan file yang didukung, menerjemahkan jenis konten yang dipilih, menulis ulang jalur, menulis file keluaran, memperbarui metadata, dan melakukan tugas pemeliharaan terjemahan seperti pembersihan.

`run_translation` adalah titik masuk orkestrasi proyek yang direkomendasikan. `translate_project` diekspor sebagai alias kompatibilitas dengan perilaku yang sama.

Terjemahkan file Markdown dalam repositori saat ini ke bahasa Korea dan Jepang:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Terjemahkan hanya notebook dari root proyek tertentu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Pratinjau volume terjemahan tanpa menulis file:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Gunakan pengaturan sumber, keluaran, penemuan, dan konteks eksplisit untuk menjalankan agen:

```python
run_translation(
    language_codes="ko ja",
    source="docs",
    output="docs/i18n",
    include=["guides/**/*.md"],
    exclude=["archive/**"],
    markdown=True,
    context_file="translation-context.md",
    dry_run=True,
    plan_json_path="artifacts/translation-plan.json",
)
```

`source` dan `output` adalah alias untuk `root_dir` dan `translations_dir`.
Resolver jalur bersama secara otomatis mengecualikan direktori keluaran yang berada di dalam
direktori sumber. String konteks atau file konteks UTF-8 disisipkan setelah
aturan wajib untuk mempertahankan sintaks dan sebelum konten sumber.

Terjemahkan file teks secara bersamaan dalam setiap tahap penerjemahan:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` harus berupa bilangan bulat positif dan nilai bawaannya adalah `1`. Ini membatasi jumlah aktif
file/pasangan bahasa, termasuk terjemahan usang dan bahasa yang hanya menggunakan README.
Gambar tetap menggunakan konkurensi yang ada, sementara root dan grup tetap berjalan
secara berurutan. Pilih batas yang sesuai dengan kuota penyedia Anda; ini bukan
pembatas laju permintaan per menit. Hasil tetap dikaitkan dengan pasangan
file/dan bahasa inputnya meskipun tugas selesai tidak berurutan.

Catat peristiwa progres terstruktur untuk integrasi:

```python
from co_op_translator.api import TranslationEvent, run_translation


def on_event(event: TranslationEvent) -> None:
    payload = event.to_dict()
    # Store payload in your job-event table or stream it to your UI.


run_translation(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    progress_callback=on_event,
)
```

Peristiwa menggunakan skema berversi `co-op.translation.event.v1`. Integrasi sebaiknya
bergantung pada kolom stabil seperti `type` dan `stage_key`, bukan pada teks
konsol yang ditujukan kepada pengguna atau `stage_label`. Setiap peristiwa menyertakan `schema`, `type`,
`run_id`, dan `timestamp`; kolom khusus jenis peristiwa mencakup file dan bahasa,
blok percobaan ulang dan jumlah percobaan, progres tahap, estimasi, serta jumlah akhir yang berhasil diterjemahkan dan
gagal. Peristiwa tidak memuat kredensial penyedia, prompt, atau
konten dokumen terjemahan.

Jika `plan_json_path` ditetapkan, rencana menggunakan
`co-op.translation.plan.v1`. Rencana mencatat jalur yang telah diresolusikan, pola penyertaan dan pengecualian,
bahasa, pasangan file baru/usang/dan terkini, estimasi, serta
apakah akses penyedia diperlukan. Rencana multi-root berisi `plans`
larik catatan untuk setiap root.

Terjemahkan beberapa root konten dalam satu pemanggilan:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Tulis terjemahan ke dalam grup keluaran yang ditentukan secara eksplisit:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ja",
    markdown=True,
    groups=[
        ("./course-a", "./localized/course-a"),
        ("./course-b", "./localized/course-b"),
    ],
)
```

Gunakan placeholder per bahasa jika setiap bahasa harus memiliki subdirektori bersarang:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    groups=[
        ("./course", "./translations/<lang>/course"),
    ],
)
```

Jika tidak satu pun dari `markdown`, `notebook`, atau `images` ditetapkan, API akan menerjemahkan semua jenis yang didukung: Markdown, notebook, dan gambar.

<a id="configure-markdown-recovery-models"></a>

**Konfigurasikan model pemulihan Markdown**

Teruskan nama deployment dari resource Azure OpenAI pertama yang dikonfigurasikan untuk memilih
model utama dan model pemulihan untuk proses penerjemahan Python.

```python
from co_op_translator.api import MarkdownModelOptions, run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    markdown_models=MarkdownModelOptions(
        primary_deployment="markdown-primary",
        recovery_deployment="markdown-recovery",
        max_recovery_calls=20,
    ),
)
```

Jika deployment utama gagal dalam pemeriksaan keluaran potongan sebanyak dua kali, Co-op
Translator akan menggunakan deployment pemulihan satu kali untuk potongan tersebut. Jika penerjemah
telah memverifikasi bagian awal potongan, hanya bagian yang belum lengkap yang dikirim. Anggaran
berlaku untuk semua file dan grup dalam proses ini. Jika beberapa bahasa
diminta, anggaran dibagi rata, dengan panggilan tambahan apa pun dialokasikan sesuai
urutan permintaan. Jika jumlah bahasa melebihi anggaran, setiap bahasa
dapat menggunakan satu panggilan selama proses tersebut masih memiliki anggaran.

Jika validasi penempatan tautan atau kode gagal, percobaan ulang menerjemahkan
fragmen teks yang dapat diedit, menyusunnya kembali dalam Markdown asli, lalu memvalidasi
hasilnya. Dengan perutean model Markdown eksplisit, validasi mempertahankan
urutan penanda tautan dan kode yang dilindungi pada setiap baris, serta menolak
kode Markdown baru yang disisipkan di luar penanda tersebut.

### Pertahankan perubahan manusia yang diterima dengan penyedia status terjemahan

Secara bawaan, Co-op Translator melanjutkan proses pada tingkat file. File yang selesai dengan
hash sumber yang cocok akan dilewati, dan file yang gagal akan dicoba kembali pada proses
berikutnya. Jika sumber Markdown sudah usang, seluruh file terjemahan akan dibuat ulang.
Status kelanjutan yang tersimpan pada tingkat blok saat ini belum tersedia. Integrasi yang dihosting
dapat secara opsional meneruskan `TranslationStateProvider` untuk mempertahankan perubahan manusia
pada blok sumber yang belum berubah.

Penyedia menyediakan pasangan sumber/dan target terakhir yang diterima, serta mencatat setiap kandidat
baru. Penerimaan tetap menjadi tanggung jawab integrasi—misalnya,
setelah permintaan pull terjemahan digabungkan:

```python
from pathlib import Path

from co_op_translator.api import (
    TranslationBaseline,
    TranslationUpdate,
    run_translation,
)


class DatabaseTranslationState:
    def load_baseline(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
    ) -> TranslationBaseline | None:
        row = load_accepted_translation(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
        )
        if row is None:
            return None
        return TranslationBaseline(
            source_text=row.source_text,
            target_text=row.target_text,
            revision=row.accepted_revision,
        )

    def record_candidate(
        self,
        *,
        source_path: Path,
        translation_path: Path,
        language_code: str,
        source_text: str,
        target_text: str,
        update: TranslationUpdate,
    ) -> None:
        save_translation_candidate(
            source_path=source_path,
            translation_path=translation_path,
            language_code=language_code,
            source_text=source_text,
            target_text=target_text,
            mode=update.mode,
            fallback_reason=update.fallback_reason,
        )


run_translation(
    language_codes="ko",
    root_dir="./course",
    markdown=True,
    translation_state_provider=DatabaseTranslationState(),
)
```

Untuk file Markdown dengan dasar acuan yang diterima dan valid, Co-op Translator menyelaraskan
blok Markdown tingkat teratas. Blok sumber yang tidak berubah menggunakan kembali blok terjemahan
saat ini, termasuk perubahan yang dibuat orang; blok sumber yang berubah atau ditambahkan dikirim
untuk diterjemahkan; blok sumber yang dihapus akan dihapus. Jika penyelarasan ambigu,
struktur target berubah, terjemahan blok tidak valid, atau tidak ada dasar acuan yang
tersedia, Co-op Translator akan dengan aman kembali ke jalur penerjemahan
seluruh file yang sudah ada.

API ini menyimpan status terjemahan dokumen, bukan memori terjemahan frasa atau
segmen lintas dokumen. Saat ini, API ini berlaku untuk penerjemahan proyek
Markdown. Perilaku notebook dan gambar tidak berubah. Meneruskan `update=True`
tetap meminta pembuatan ulang seluruh file.

Jika satu atau beberapa file tidak dapat diterjemahkan, `run_translation` akan memunculkan
`PartialTranslationError` setelah alur kerja proyek selesai, alih-alih
melaporkan proses berhasil padahal keluarannya tidak lengkap. Kolom `translated`, `failed`,
dan `errors` menjelaskan hasil parsial. Integrasi sebaiknya mempertahankan
status terjemahan yang sebelumnya diterima untuk file yang gagal.

## Meninjau Hasil Terjemahan

`run_review` menjalankan pemeriksaan terjemahan deterministik tanpa kredensial LLM atau Vision.

!!! catatan "Beta"
    `run_review` adalah API tinjauan deterministik beta. API ini tidak memanggil penyedia model atau menulis file, tetapi pemeriksaan dan skema masalahnya dapat berubah.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Setelah menerjemahkan README saja, gunakan cakupan yang sama untuk peninjauan:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` meninjau hanya `README.md` di bawah setiap root sumber yang dikonfigurasikan,
termasuk `groups` khusus dan direktori keluaran. Dokumen lain serta
README bersarang tidak disertakan. Jika README sumber tidak ada, akan muncul `ValueError`; pemeriksaan
terjemahan yang gagal akan memunculkan `RuntimeError`.

Tinjau hanya file yang berubah dibandingkan dengan ref dasar dan tampilkan keluaran berformat GitHub:

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    changed_from="origin/main",
    output_format="github",
)
```

## Contoh API Siap Salin-Tempel

Terjemahkan konten Markdown tanpa menulis file:

```python
import asyncio

from co_op_translator.api import translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "# Hello\n\nWelcome to the course.",
        "ko",
    )
    print(translated)


asyncio.run(main())
```

Penerjemahan Markdown melindungi kode berpagar, berindentasi, dan sebaris,(S) URL HTTP,
tujuan fragmen GitHub, tujuan tautan dan gambar Markdown, serta atribut
`href`/`src` HTML sebelum mengirim teks ke model. Label tautan yang terlihat, teks HTML, dan prosa di sekitarnya tetap dapat diterjemahkan. Letakkan nama variabel lingkungan,
perintah shell, jalur file, dan pengenal pemrograman di dalam rentang kode,
atau berikan panduan eksplisit tentang hal yang harus dipertahankan melalui
atau `context` Terjemahkan dan tulis ulang tautan Markdown:
`context_file`.

Terjemahkan repositori dari Python:

```python
import asyncio

from co_op_translator.api import rewrite_markdown_paths, translate_markdown_content


async def main() -> None:
    translated = await translate_markdown_content(
        "[Setup](../setup.md)\n\n![Hero](images/hero.png)",
        "ko",
        {"source_path": "docs/guide.md"},
    )
    rewritten = rewrite_markdown_paths(
        translated,
        source_path="docs/guide.md",
        target_path="translations/ko/docs/guide.md",
        policy={
            "language_code": "ko",
            "root_dir": ".",
            "translations_dir": "translations",
            "translated_images_dir": "translated_images",
            "translation_types": ["markdown", "images"],
        },
    )
    print(rewritten)


asyncio.run(main())
```

Terjemahkan beberapa root:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Pertahankan istilah glosarium:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=[
        "./docs",
        "./labs",
    ],
)
```

Titik Masuk Publik

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    markdown=True,
    glossaries=[
        "Co-op Translator",
        "Azure AI Foundry",
        "GitHub Actions",
    ],
)
```

## .api.

```python
from co_op_translator.api import (
    ImageTranslationOptions,
    MarkdownTranslationOptions,
    NotebookTranslationOptions,
    TranslationBaseline,
    TranslationStateProvider,
    TranslationUpdate,
    finish_markdown_agent_translation,
    finish_notebook_agent_translation,
    run_review,
    run_translation,
    rewrite_markdown_paths,
    rewrite_notebook_paths,
    start_markdown_agent_translation,
    start_notebook_agent_translation,
    translate_image_content,
    translate_markdown_content,
    translate_notebook_content,
    translate_project,
)
```

::: co_op_translator.api.translate_markdown_content

::: co_op_translator.api.translate_notebook_content

::: co_op_translator.api.translate_image_content

::: co_op_translator.api.start_markdown_agent_translation

::: co_op_translator.api.finish_markdown_agent_translation

::: co_op_translator.api.start_notebook_agent_translation

::: co_op_translator.api.finish_notebook_agent_translation

::: co_op_translator.api.rewrite_markdown_paths

::: co_op_translator.api.MarkdownTranslationOptionsrewrite_notebook_paths

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## API Penerjemahan Konten

API penerjemahan konten ditujukan bagi integrasi yang sudah memiliki konten dalam memori, seperti ekstensi editor, alat MCP, pemroses notebook, atau pipeline khusus.

| Fungsi | Input | Output | File I/O | Catatan |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Tidak | Asinkron. Hanya menerjemahkan konten Markdown. Tidak menulis ulang tautan, menulis metadata, atau menambahkan penafian. |
| `translate_notebook_content` | JSON Notebook `str` atau `dict` | JSON Notebook `str` | Tidak | Asinkron. Menerjemahkan sel Markdown dan mempertahankan sel non-Markdown. Tidak menulis ulang tautan, menulis metadata, atau menambahkan penafian. |
| `translate_image_content` | Jalur gambar | `PIL.Image.Image` | Hanya membaca gambar sumber | Sinkron. Mengekstrak dan menerjemahkan teks gambar, lalu mengembalikan gambar yang telah dirender. Metadata gambar terjemahan tidak disimpan. |

`translate_markdown_content` dan `translate_notebook_content` menerima `source_path` opsional melalui opsinya. Jalur tersebut diteruskan sebagai konteks kepada penerjemah; pemanggil tetap bertanggung jawab atas penyesuaian jalur khusus proyek setelah penerjemahan.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Opsi yang sama juga dapat diteruskan sebagai kamus:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API Penerjemahan dengan Bantuan Agen

API dengan bantuan agen tidak memanggil penyedia LLM yang dikonfigurasi dari Co-op Translator. API ini menyiapkan potongan Markdown atau notebook untuk diterjemahkan oleh agen host, lalu menyusun kembali konten akhir dari potongan yang telah diterjemahkan.

| Fungsi | Tujuan |
| --- | --- |
| `start_markdown_agent_translation` | Mengembalikan tugas Markdown mandiri yang berisi potongan, prompt, dan status rekonstruksi. |
| `finish_markdown_agent_translation` | Merekonstruksi Markdown dari tugas dan potongan yang diterjemahkan oleh agen host. |
| `start_notebook_agent_translation` | Mengembalikan tugas notebook dengan potongan sel Markdown untuk diterjemahkan oleh agen host. |
| `finish_notebook_agent_translation` | Merekonstruksi JSON notebook dengan mempertahankan sel kode, keluaran, dan metadata. |

Alur kerja ini terutama ditujukan untuk host MCP. Jika Anda memerlukan penerjemahan repositori produksi dengan Co-op Translator yang mengelola pemanggilan penyedia, gunakan `translate_markdown_content`, `translate_notebook_content`, atau `run_translation`.

## API Penulisan Ulang Jalur

API penulisan ulang jalur tidak melakukan penerjemahan. API ini memperbarui tautan dan jalur frontmatter setelah pemanggil mengetahui jalur sumber, jalur target terjemahan, dan tata letak proyek.

| Fungsi | Cakupan | Catatan |
| --- | --- | --- |
| `rewrite_markdown_paths` | Isi dan frontmatter Markdown | Menulis ulang tautan Markdown dan bidang jalur frontmatter yang didukung untuk target terjemahan. |
| `rewrite_notebook_paths` | Sel Markdown dalam JSON notebook | Menerapkan penulisan ulang jalur Markdown ke setiap sel Markdown dan membiarkan sel non-Markdown tetap seperti semula. |

Argumen `policy` dapat berupa kamus dengan bidang berikut:

| Bidang | Wajib | Tujuan |
| --- | --- | --- |
| `language_code` | Ya | Kode bahasa target, seperti `"ko"` atau `"pt-BR"`. |
| `root_dir` | Tidak | Direktori root proyek sumber. Nilai default-nya adalah `"."`. |
| `translations_dir` | Tidak | Direktori keluaran terjemahan teks. Nilai default-nya adalah `translations` di dalam `root_dir`. |
| `translated_images_dir` | Tidak | Direktori keluaran gambar terjemahan. Nilai default-nya adalah `translated_images` di dalam `root_dir`. |
| `translation_types` | Tidak | Jenis terjemahan yang diaktifkan. Nilai default-nya adalah Markdown, notebook, dan gambar. |
| `lang_subdir` | Tidak | Subdirektori opsional di dalam setiap folder bahasa. |

## Parameter Penerjemahan Proyek

| Parameter | Jenis | Default | Tujuan |
| --- | --- | --- | --- |
| `language_codes` | `str` | Wajib | Kode bahasa target dipisahkan spasi, seperti `"ko ja fr"`, atau `"all"`. Kode alias dinormalisasi menjadi nilai BCP 47 kanonis. |
| `root_dir` | `str` | `"."` | Root proyek untuk satu target terjemahan. Diabaikan jika `root_dirs` atau `groups` ditentukan. |
| `source` | `str \| Path \| None` | `None` | Alias untuk `root_dir` untuk satu target terjemahan. |
| `update` | `bool` | `False` | Menghapus dan membuat ulang terjemahan yang sudah ada untuk bahasa yang dipilih. |
| `images` | `bool` | `False` | Sertakan penerjemahan gambar dengan penyedia [yang dikonfigurasi](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Sertakan penerjemahan Markdown. |
| `notebook` | `bool` | `False` | Sertakan penerjemahan notebook Jupyter. |
| `debug` | `bool` | `False` | Aktifkan pencatatan log debug. |
| `save_logs` | `bool` | `False` | Simpan file log tingkat DEBUG di bawah direktori root `logs/` . |
| `yes` | `bool` | `True` | Konfirmasi otomatis untuk penggunaan terprogram dan CI. |
| `add_disclaimer` | `bool` | `False` | Tambahkan penafian terjemahan mesin ke Markdown dan notebook terjemahan. |
| `translations_dir` | `str \| None` | `None` | Direktori keluaran terjemahan teks khusus. Jalur relatif ditafsirkan terhadap setiap root. |
| `output` | `str \| Path \| None` | `None` | Alias untuk `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Direktori keluaran gambar terjemahan khusus. Jalur relatif ditafsirkan terhadap setiap root. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Beberapa root yang menggunakan pengaturan keluaran yang sama. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pasangan `(root_dir, translations_dir)` eksplisit. Diprioritaskan daripada `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL repositori yang digunakan saat merender panduan tabel bahasa README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Istilah glosarium yang harus dipertahankan selama penerjemahan. Istilah duplikat dan kosong dinormalisasi. |
| `dry_run` | `bool` | `False` | Memperkirakan volume terjemahan dan melihat pratinjau perilaku migrasi tanpa menulis file. |
| `concurrency` | `int` | `1` | Jumlah maksimum terjemahan file teks yang berjalan bersamaan/per bahasa dalam setiap tahap. Harus berupa bilangan bulat positif; tidak mengubah konkurensi gambar. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nama deployment Azure opsional dan anggaran seluruh proses untuk pemulihan potongan Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Sertakan jalur sumber yang cocok dengan glob yang diberikan. |
| `exclude` | `Iterable[str] \| None` | `None` | Kecualikan jalur sumber yang cocok dengan glob yang diberikan. Pohon keluaran yang telah diatasi selalu dikecualikan jika berada di dalam sumber. |
| `context` | `str \| None` | `None` | Panduan terminologi dan gaya yang diterapkan setelah aturan sintaks wajib. |
| `context_file` | `str \| Path \| None` | `None` | File UTF-8 yang berisi konteks terjemahan. Jika `context` juga ditetapkan, konten file ditambahkan setelahnya. |
| `progress_callback` | `Callable \| None` | `None` | Menerima objek `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Menulis peristiwa progres sebagai NDJSON. Dinonaktifkan selama proses uji coba. |
| `plan_json_path` | `str \| Path \| None` | `None` | Menulis rencana `co-op.translation.plan.v1` , termasuk selama proses uji coba. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Adaptor opsional untuk menyimpan baseline yang diterima dan kandidat bagi pembaruan Markdown inkremental. Jika tidak disertakan, perilaku pemrosesan seluruh file yang ada tetap digunakan. |

## Parameter Peninjauan

`run_review` sengaja meniru `run_translation` signature jika memungkinkan agar otomatisasi dapat beralih antara alur kerja penerjemahan dan peninjauan dengan percabangan minimal.

| Parameter | Jenis | Default | Tujuan |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Folder bahasa target yang akan ditinjau. String yang dipisahkan spasi dan iterable dapat diterima. `"all"` meninjau setiap bahasa terjemahan yang ditemukan. |
| `root_dir` | `str` | `"."` | Root proyek untuk satu target peninjauan. Diabaikan jika `root_dirs` atau `groups` ditentukan. |
| `markdown` | `bool` | `False` | Sertakan file sumber Markdown dan MDX. |
| `notebook` | `bool` | `False` | Sertakan file sumber notebook Jupyter. |
| `images` | `bool` | `False` | Dicadangkan agar selaras dengan opsi penerjemahan. Referensi tautan ke gambar diperiksa dari Markdown. |
| `translations_dir` | `str \| None` | `None` | Direktori keluaran terjemahan teks khusus. Jalur relatif ditafsirkan terhadap setiap root. |
| `include` | `Iterable[str] \| None` | `None` | Sertakan jalur sumber yang cocok dengan glob yang diberikan. |
| `exclude` | `Iterable[str] \| None` | `None` | Kecualikan jalur sumber yang cocok dengan glob yang diberikan. Pohon keluaran di dalam direktori akan dikecualikan secara otomatis. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Beberapa root yang menggunakan pengaturan keluaran yang sama. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pasangan `(root_dir, translations_dir)` eksplisit. Diprioritaskan daripada `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Ref Git yang digunakan untuk membatasi peninjauan pada file sumber yang berubah. |
| `readme_only` | `bool` | `False` | Tinjau hanya `README.md` di bawah setiap root sumber. README sumber yang tidak ditemukan akan memunculkan `ValueError`. |
| `output_format` | `str` | `"text"` | Format keluaran peninjauan. Nilai yang didukung adalah `"text"`, `"github"`, dan `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Perlakukan peringatan sebagai kegagalan selain kesalahan. |
| `debug` | `bool` | `False` | Aktifkan pencatatan log debug. |
| `save_logs` | `bool` | `False` | Simpan file log tingkat DEBUG di bawah direktori root `logs/` . |

Jika tidak satu pun dari `markdown`, `notebook`, atau `images` ditetapkan, API akan meninjau Markdown, notebook, dan referensi tautan gambar jika berlaku. Peninjauan tidak memanggil penyedia LLM dan tidak memerlukan kunci API.

Keluaran peninjauan JSON menggunakan `co-op.translation.verification.v1`. Keluaran ini melaporkan
file sumber dan bahasa yang telah diatasi, jumlah status dan masalah, nilai boolean untuk
kemutakhiran sumber, struktur Markdown, kelengkapan yang tampak, literal yang dilindungi
dan tautan, lalu catatan masalah terstruktur. Deteksi blok yang hilang,
blok duplikat, dan prosa mencurigakan yang tidak diterjemahkan menggunakan
heuristik deterministik. Pemeriksaan ini menandai kemungkinan kerusakan atau kelalaian; pemeriksaan tersebut tidak mengukur
ketepatan bahasa atau kualitas gaya.

## Persyaratan Konfigurasi

API penerjemahan yang menggunakan penyedia memerlukan konfigurasi penyedia sebelum menerjemahkan:

- Penerjemahan Markdown dan notebook memerlukan penyedia LLM. Konfigurasikan Azure OpenAI, OpenAI, atau Anthropic.
- Penerjemahan gambar menggunakan penyedia gambar [yang dikonfigurasi](configuration.md#azure-ai-vision).
- `run_translation` menjalankan pemeriksaan konektivitas ringan sebelum penerjemahan proyek dimulai.
- API dengan bantuan agen `start_*_agent_translation` dan `finish_*_agent_translation` tidak memanggil penyedia LLM Co-op Translator. Aplikasi host atau agen MCP menerjemahkan potongan yang telah disiapkan.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, dan `run_review` bersifat deterministik serta tidak memerlukan kredensial penyedia.

Variabel Azure OpenAI yang wajib:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Variabel OpenAI yang wajib:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Variabel Anthropic yang wajib:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` dan `ANTHROPIC_MAX_TOKENS` bersifat opsional. Microsoft Agent Framework menjadi klien model default untuk semua penyedia mulai Co-op Translator 0.22.0. Semantic Kernel masih dapat dipilih sementara dengan `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, tetapi tindakan ini akan mengeluarkan peringatan penghentian penggunaan; lihat [konfigurasi](configuration.md#model-client-backend) untuk rencana penghapusan bertahap.

Gambar secara default menggunakan [GPT-6.1 Terra di Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Untuk menggunakan OCR terpisah, konfigurasikan Document Intelligence Read sebagai berikut.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` bersifat deterministik dan tidak memerlukan konfigurasi LLM atau Azure AI Vision.

## Catatan Perilaku

- API penerjemahan konten memisahkan penerjemahan dari penulisan ulang jalur proyek. Panggil `rewrite_markdown_paths` atau `rewrite_notebook_paths` secara eksplisit saat tautan relatif proyek dalam konten terjemahan perlu disesuaikan dengan lokasi tujuan.
- API orkestrasi proyek menambahkan perilaku proyek pada penerjemahan konten, termasuk penemuan file, penulisan, penulisan ulang jalur, metadata, pembersihan, dan penafian opsional.
- `run_translation` menampilkan ringkasan progres dan estimasi melalui pelapor berbasis Rich yang sama dengan yang digunakan CLI. Keluaran noninteraktif menggunakan teks biasa sebagai alternatif.
- `dry_run=True` menghitung estimasi menggunakan pembaruan README virtual, tetapi tidak menulis README atau file terjemahan.
- `groups` diproses secara berurutan. Satu estimasi agregat ditampilkan sebelum pekerjaan dimulai.
- Jika penerjemahan gambar dipilih, konfigurasi Vision yang tidak tersedia akan menimbulkan galat sebelum penerjemahan dimulai.
- Folder bahasa yang sudah ada dan menggunakan alias akan terdeteksi dan dapat dimigrasikan ke nama folder bahasa kanonis sebagai bagian dari proses.
- `run_review` gagal jika file terjemahan tidak ditemukan, metadata terjemahan tidak ada atau sudah usang, frontmatter Markdown tidak valid/pagar kode, atau JSON notebook terjemahan tidak valid.
- `run_review` secara default melaporkan target tautan Markdown dan gambar lokal yang tidak ditemukan sebagai peringatan.

## Alur Pemanggilan Internal

API mendelegasikan tugas ke implementasi inti yang sama dengan yang digunakan CLI:

Penerjemahan:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, atau `translate_image_content` untuk penerjemahan dalam memori.
2. `co_op_translator.api.translation.rewrite_markdown_paths` atau `rewrite_notebook_paths` untuk pascapemrosesan jalur secara eksplisit.
3. `co_op_translator.api.translation.run_translation` untuk orkestrasi proyek penuh.
4. `co_op_translator.config.Config`, `LLMConfig`, dan `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixin penerjemahan proyek terfokus untuk Markdown, notebook, dan gambar.
8. Penerjemah Markdown, notebook, teks, dan gambar di bawah `co_op_translator.core`.

Peninjauan:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Pemeriksaan deterministik di bawah `co_op_translator.review.checks`

Kelas berikut berguna bagi pengelola, tetapi tidak diekspor sebagai API stabil tingkat paket.

| Kelas | Modul | Tanggung jawab |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Mengoordinasikan penerjemahan tingkat proyek, pengelolaan direktori, normalisasi metadata per bahasa, serta pendelegasian tugas kepada penerjemah Markdown, notebook, dan gambar. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Melakukan pemrosesan file asinkron untuk Markdown, notebook, gambar, deteksi konten usang, dan pembaruan metadata terjemahan. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Mengorkestrasi pembacaan file Markdown, penerjemahan konten, penulisan ulang jalur, metadata, penafian, dan penulisan file. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Mengorkestrasi pembacaan file notebook, penerjemahan sel Markdown, penulisan ulang jalur, metadata, penafian, dan penulisan file. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Mengorkestrasi penemuan gambar sumber, penerjemahan gambar, jalur keluaran, metadata, dan penulisan file. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Menemukan pasangan Markdown terjemahan, mengevaluasi kualitas terjemahan, dan membaca metadata tingkat keyakinan untuk alur kerja perbaikan dengan tingkat keyakinan rendah. |
| `ReviewRunner` | `co_op_translator.review.runner` | Mengoordinasikan pemeriksaan peninjauan deterministik pada file sumber, bahasa target, dan akar terjemahan yang dikonfigurasi. |
| `ReviewTarget` | `co_op_translator.review.targets` | Menjelaskan akar sumber dan direktori keluaran terjemahan yang ditinjau untuk akar tersebut. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Mendeteksi folder bahasa alias lama dan menyiapkan rencana migrasi folder BCP 47 kanonis. |
| `Config` | `co_op_translator.config.base_config` | Memuat `.env` file dan memeriksa apakah penyedia LLM yang wajib serta penyedia Vision opsional telah dikonfigurasi. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Mendeteksi Azure OpenAI, OpenAI, atau Anthropic secara otomatis, memvalidasi variabel lingkungan yang diperlukan, dan menjalankan pemeriksaan konektivitas penyedia. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Mendeteksi penyedia gambar yang dipilih dan menjalankan pemeriksaan konektivitas untuk penerjemahan gambar. |