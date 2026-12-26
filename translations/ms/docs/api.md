# API Python

API Python awam yang stabil dieksport daripada `co_op_translator.api`. Kebanyakan integrasi menggunakan salah satu aliran kerja ini:

| Senario | Gunakan apabila | API utama |
| --- | --- | --- |
| Terjemahkan fail atau dokumen secara individu | Aplikasi anda membaca kandungan sumber, memanggil Co-op Translator untuk terjemahan dan menentukan tempat menyimpan hasilnya. | `translate_markdown_content`, `translate_notebook_content`, `translate_image_content`, `rewrite_markdown_paths`, `rewrite_notebook_paths` |
| Sediakan kandungan untuk terjemahan oleh ejen hos | Hos MCP atau model aplikasi anda akan menterjemahkan bahagian, sementara Co-op Translator mengendalikan pembahagian dan penyusunan semula. | `start_markdown_agent_translation`, `finish_markdown_agent_translation`, `start_notebook_agent_translation`, `finish_notebook_agent_translation` |
| Terjemahkan seluruh repositori | Anda mahu API Python berfungsi seperti CLI dan mengendalikan penemuan, laluan output, metadata, pembersihan dan penulisan. | `run_translation` |

Kebanyakan modul aras rendah di bawah `core`, `config`, `review`, dan `utils` ialah butiran pelaksanaan yang digunakan oleh titik masuk API ini.

Klien MCP menggunakan API awam yang sama melalui [Pelayan MCP](mcp.md). Gunakan halaman ini apabila memanggil Python secara langsung, dan panduan MCP apabila mendedahkan Co-op Translator kepada ejen atau editor. Jika anda sedang memilih antara CLI, API Python dan MCP, mulakan dengan [Pilih Aliran Kerja Anda](workflows.md).

## Aliran API untuk Penggunaan Kali Pertama

Mulakan di sini jika anda memanggil Co-op Translator daripada kod Python:

1. Konfigurasikan pembekal LLM seperti yang diterangkan dalam [Konfigurasi](configuration.md), kecuali jika anda hanya menyediakan bahagian Markdown atau notebook untuk diterjemahkan oleh ejen hos.
2. Tentukan sama ada aplikasi anda mengendalikan I/O.
3. Gunakan API kandungan apabila aplikasi anda membaca dan menulis fail individu.
4. Gunakan `run_translation` apabila Co-op Translator patut memproses repositori seperti CLI.
5. Gunakan `run_review` selepas terjemahan jika anda memerlukan semakan deterministik dalam automasi.

| Matlamat | API untuk dimulakan |
| --- | --- |
| Terjemahkan satu rentetan atau fail Markdown | `translate_markdown_content` |
| Terjemahkan satu muatan notebook | `translate_notebook_content` |
| Terjemahkan satu imej | `translate_image_content` |
| Minta ejen hos menterjemahkan bahagian Markdown atau notebook | `start_markdown_agent_translation` atau `start_notebook_agent_translation` |
| Tulis semula pautan terjemahan selepas memilih laluan output | `rewrite_markdown_paths` atau `rewrite_notebook_paths` |
| Terjemahkan seluruh repositori | `run_translation` |
| Semak output terjemahan | `run_review` |

## Senario 1: Terjemahkan Fail atau Dokumen Secara Individu

Gunakan aliran kerja ini apabila anda sudah mempunyai fail, penimbal editor, muatan notebook, permintaan MCP atau input saluran paip tersuai. Kod anda mengendalikan I/O:

1. Baca kandungan sumber.
2. Panggil API terjemahan kandungan.
3. Secara pilihan, panggil API penulisan semula laluan jika kandungan terjemahan akan ditulis ke dalam folder terjemahan projek.
4. Simpan atau pulangkan hasilnya daripada aplikasi anda.

API terjemahan kandungan tidak menjalankan penemuan projek, tidak menulis metadata, tidak menambah penafian dan tidak menulis semula pautan secara automatik.

### Fail Markdown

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

Jika Markdown terjemahan tidak akan diletakkan dalam susun atur projek Co-op Translator, abaikan `rewrite_markdown_paths` dan simpan rentetan terjemahan secara langsung.

### Fail Notebook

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

`translate_notebook_content` menterjemahkan sel Markdown dan mengekalkan sel bukan Markdown. Penulisan semula laluan hanya digunakan pada sel Markdown.

### Fail Imej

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

`translate_image_content` membaca imej sumber dan memulangkan `PIL.Image.Image`yang dirender. Ia tidak menulis metadata imej terjemahan.

## Senario 2: Terjemahkan Seluruh Repositori

Gunakan aliran kerja ini apabila anda mahu API Python berfungsi seperti `translate` CLI. `run_translation` menemui fail yang disokong, menterjemahkan jenis kandungan terpilih, menulis semula laluan, menulis fail output, mengemas kini metadata dan melaksanakan tugas penyelenggaraan terjemahan seperti pembersihan.

`run_translation` ialah titik masuk orkestra projek yang disyorkan. `translate_project` dieksport sebagai alias keserasian dengan tingkah laku yang sama.

Terjemahkan fail Markdown dalam repositori semasa ke dalam bahasa Korea dan Jepun:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    markdown=True,
)
```

Terjemahkan notebook sahaja daripada akar projek tertentu:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="fr",
    root_dir="./my-course",
    notebook=True,
)
```

Pratonton jumlah terjemahan tanpa menulis fail:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="es de",
    root_dir="./my-course",
    markdown=True,
    dry_run=True,
)
```

Gunakan tetapan sumber, output, penemuan dan konteks yang jelas untuk pelaksanaan ejen:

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

`source` dan `output` ialah alias bagi `root_dir` dan `translations_dir`.
Penyelesai laluan kongsi mengecualikan direktori output bersarang secara automatik
di dalam sumber. Rentetan konteks atau fail konteks UTF-8 disisipkan selepas
peraturan wajib untuk mengekalkan sintaks dan sebelum kandungan sumber.

Terjemahkan fail teks secara serentak dalam setiap peringkat terjemahan:

```python
run_translation(
    language_codes="ko ja fr",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
    concurrency=4,
)
```

`concurrency` mestilah integer positif dan nilai lalainya ialah `1`. Ia mengehadkan bilangan tugas aktif
fail/bahasa, termasuk terjemahan lapuk dan bahasa yang hanya mempunyai README.
Imej mengekalkan keserentakan sedia ada, manakala akar dan kumpulan tetap dijalankan
secara berurutan. Pilih had yang sesuai dengan kuota pembekal anda; ini bukan
pengehadan kadar permintaan seminit. Hasil kekal dikaitkan dengan pasangan
fail/bahasa inputnya walaupun tugas selesai di luar turutan.

Rekodkan peristiwa kemajuan berstruktur untuk integrasi:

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

Peristiwa menggunakan skema berversi `co-op.translation.event.v1`. Integrasi seharusnya
bergantung pada medan stabil seperti `type` dan `stage_key`, bukannya teks
konsol yang ditujukan kepada pengguna atau `stage_label`. Setiap peristiwa merangkumi `schema`, `type`,
`run_id`, dan `timestamp`; medan khusus jenis merangkumi fail dan bahasa,
blok percubaan semula dan percubaan, kemajuan peringkat, anggaran serta jumlah terjemahan akhir dan
kegagalan. Peristiwa tidak mengandungi kelayakan pembekal, gesaan atau
kandungan dokumen terjemahan.

Apabila `plan_json_path` ditetapkan, pelan menggunakan
`co-op.translation.plan.v1`. Ia merekodkan laluan yang telah diselesaikan, corak sertakan dan kecualikan
, bahasa, pasangan fail baharu/lapuk/semasa, anggaran dan
sama ada akses pembekal diperlukan. Pelan berbilang akar mengandungi `plans`
tatasusunan rekod bagi setiap akar.

Terjemahkan berbilang akar kandungan dalam satu panggilan:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko",
    markdown=True,
    root_dirs=["./docs", "./labs"],
)
```

Tulis terjemahan ke dalam kumpulan output yang ditetapkan secara jelas:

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

Gunakan pemegang tempat bagi setiap bahasa apabila setiap bahasa perlu mempunyai subdirektori bersarang:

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

Jika tiada satu pun daripada `markdown`, `notebook`, atau `images` ditetapkan, API akan menterjemahkan semua jenis yang disokong: Markdown, notebook dan imej.

<a id="configure-markdown-recovery-models"></a>

**Konfigurasikan model pemulihan Markdown**

Berikan nama deployment daripada sumber Azure OpenAI pertama yang dikonfigurasikan untuk memilih
model utama dan model pemulihan bagi pelaksanaan terjemahan Python.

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

Apabila deployment utama gagal dalam semakan output bahagian sebanyak dua kali, Co-op
Translator menggunakan deployment pemulihan sekali untuk bahagian itu. Jika penterjemah
telah mengesahkan permulaan bahagian tersebut, hanya bahagian yang belum lengkap akan dihantar. Bajet
digunakan merentas semua fail dan kumpulan dalam pelaksanaan ini. Apabila berbilang bahasa
diminta, bajet dibahagikan sama rata, dan sebarang panggilan tambahan diperuntukkan mengikut
turutan permintaan. Jika bilangan bahasa melebihi bajet, setiap bahasa
boleh menggunakan satu panggilan selagi pelaksanaan masih mempunyai bajet.

Apabila pengesahan peletakan pautan atau kod gagal, percubaan semula akan menterjemahkan
fragmen teks yang boleh diedit, menyusunnya semula dalam Markdown asal dan mengesahkan
hasilnya. Dengan penghalaan model Markdown yang ditetapkan secara jelas, pengesahan mengekalkan
turutan asal penanda pautan dan kod yang dilindungi pada setiap baris serta menolak Markdown baharu
yang diperkenalkan di luar penanda tersebut.

### Kekalkan suntingan manusia yang diterima dengan pembekal keadaan terjemahan

Secara lalai, Co-op Translator menyambung semula pada peringkat fail. Fail yang selesai dengan
hash sumber yang sepadan akan dilangkau, manakala fail yang gagal akan dicuba semula pada
pelaksanaan seterusnya. Apabila sumber Markdown sudah lapuk, seluruh fail terjemahan dijana semula.
Keadaan sambung semula pada peringkat blok yang disimpan belum tersedia pada masa ini. Integrasi terhos
boleh secara pilihan menghantar `TranslationStateProvider` untuk mengekalkan suntingan manusia
dalam blok sumber yang tidak berubah.

Pembekal membekalkan pasangan sumber/sasaran yang terakhir diterima dan merekodkan setiap
calon baharu. Penerimaan kekal tanggungjawab integrasi—contohnya,
selepas permintaan tarik terjemahan digabungkan:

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

Bagi fail Markdown dengan garis dasar yang diterima dan sah, Co-op Translator menyelaraskan
blok Markdown peringkat teratas. Blok sumber yang tidak berubah menggunakan semula blok terjemahan semasa,
termasuk suntingan yang dibuat oleh pengguna; blok sumber yang berubah atau ditambah dihantar
untuk diterjemahkan; blok sumber yang dipadam akan dibuang. Jika penyelarasan tidak jelas,
struktur sasaran berubah, terjemahan blok tidak sah atau tiada garis dasar
tersedia, Co-op Translator akan kembali dengan selamat kepada laluan terjemahan
seluruh fail yang sedia ada.

API ini menyimpan keadaan terjemahan dokumen, bukan memori terjemahan frasa atau
segmen merentas dokumen. Pada masa ini, ia digunakan untuk terjemahan projek Markdown
. Tingkah laku notebook dan imej tidak berubah. Menghantar `update=True`
masih meminta penjanaan semula sepenuhnya.

Jika satu atau lebih fail tidak dapat diterjemahkan, `run_translation` akan mencetuskan
`PartialTranslationError` selepas aliran kerja projek selesai, bukannya
melaporkan pelaksanaan berjaya dengan output yang tiada. Medan `translated`, `failed`,
dan `errors` menerangkan hasil separa. Integrasi seharusnya mengekalkan
keadaan terjemahan yang diterima sebelum ini bagi fail yang gagal.

## Semak Output Terjemahan

`run_review` menjalankan semakan terjemahan deterministik tanpa kelayakan LLM atau Vision.

!!! nota "Beta"
    `run_review` ialah API semakan deterministik beta. API ini tidak memanggil pembekal model atau menulis fail, tetapi skema semakan dan isu mungkin berubah.

```python
from co_op_translator.api import run_review

run_review(
    language_codes="ko ja",
    root_dir="./my-course",
    markdown=True,
    notebook=True,
)
```

Selepas terjemahan yang hanya melibatkan README, gunakan skop yang sama untuk semakan:

```python
run_review(language_codes="ko", root_dir="./my-course", readme_only=True)
```

`readme_only=True` menyemak `README.md` sahaja di bawah setiap akar sumber yang dikonfigurasikan,
termasuk `groups` tersuai dan direktori output. Dokumen lain serta
README bersarang dikecualikan. README sumber yang tiada akan mencetuskan `ValueError`; semakan
terjemahan yang gagal akan mencetuskan `RuntimeError`.

Semak hanya fail yang berubah berbanding rujukan asas dan cetak output berformat GitHub:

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

## Contoh API untuk Salin dan Tampal

Terjemahkan kandungan Markdown tanpa menulis fail:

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

Terjemahan Markdown melindungi kod berpagar, berinden dan sebaris, HTTP(S) URL,
destinasi fragmen GitHub, destinasi pautan dan imej Markdown serta
`href`/`src` atribut HTML sebelum menghantar teks kepada model. Label pautan yang kelihatan,
teks HTML dan prosa di sekelilingnya kekal boleh diterjemahkan. Letakkan nama pemboleh ubah
persekitaran, arahan shell, laluan fail dan pengecam pengaturcaraan dalam bentangan kod
atau berikan panduan pengekalan yang jelas melalui `context` atau
`context_file`.

Terjemahkan dan tulis semula pautan Markdown:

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

Terjemahkan repositori daripada Python:

```python
from co_op_translator.api import run_translation

run_translation(
    language_codes="ko ja",
    root_dir="./course",
    markdown=True,
    yes=True,
)
```

Terjemahkan berbilang akar:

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

Kekalkan istilah glosari:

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

## Titik Masuk Awam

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

::: co_op_translator.api.rewrite_notebook_paths

::: co_op_translator.api.MarkdownTranslationOptions

::: co_op_translator.api.NotebookTranslationOptions

::: co_op_translator.api.ImageTranslationOptions

::: co_op_translator.api.TranslationBaseline

::: co_op_translator.api.TranslationStateProvider

::: co_op_translator.api.TranslationUpdate

::: co_op_translator.api.run_translation

::: co_op_translator.api.translate_project

::: co_op_translator.api.run_review

## API Terjemahan Kandungan

API terjemahan kandungan ditujukan untuk integrasi yang sudah mempunyai kandungan dalam memori, seperti sambungan editor, alat MCP, pemproses notebook atau saluran paip tersuai.

| Fungsi | Input | Output | Fail I/O | Nota |
| --- | --- | --- | --- | --- |
| `translate_markdown_content` | Markdown `str` | Markdown `str` | Tidak | Asinkron. Menterjemahkan kandungan Markdown sahaja. Ia tidak menulis semula pautan, menulis metadata atau menambah penafian. |
| `translate_notebook_content` | JSON Notebook `str` atau `dict` | JSON Notebook `str` | Tidak | Asinkron. Menterjemahkan sel Markdown dan mengekalkan sel bukan Markdown. Ia tidak menulis semula pautan, menulis metadata atau menambah penafian. |
| `translate_image_content` | Laluan imej | `PIL.Image.Image` | Hanya membaca imej sumber | Segerak. Mengekstrak dan menterjemah teks imej, kemudian memulangkan imej yang telah dirender. Metadata imej terjemahan tidak disimpan. |

`translate_markdown_content` dan `translate_notebook_content` menerima `source_path` melalui pilihan masing-masing. Laluan tersebut dihantar sebagai konteks kepada penterjemah; pemanggil bertanggungjawab untuk sebarang penulisan semula laluan khusus projek selepas terjemahan.

```python
from co_op_translator.api import MarkdownTranslationOptions, translate_markdown_content

translated = await translate_markdown_content(
    document,
    "ko",
    MarkdownTranslationOptions(source_path="docs/guide.md"),
)
```

Pilihan yang sama juga boleh dihantar sebagai kamus:

```python
translated = await translate_markdown_content(
    document,
    "ko",
    {"source_path": "docs/guide.md"},
)
```

## API Terjemahan Berbantukan Ejen

API berbantukan ejen tidak memanggil pembekal LLM yang dikonfigurasikan daripada Co-op Translator. API ini menyediakan bahagian Markdown atau buku nota untuk diterjemahkan oleh ejen hos, kemudian membina semula kandungan akhir daripada bahagian yang telah diterjemahkan.

| Fungsi | Tujuan |
| --- | --- |
| `start_markdown_agent_translation` | Memulangkan tugas Markdown kendiri yang mengandungi bahagian, gesaan dan keadaan pembinaan semula. |
| `finish_markdown_agent_translation` | Membina semula Markdown daripada tugas dan bahagian yang diterjemahkan oleh ejen hos. |
| `start_notebook_agent_translation` | Memulangkan tugas buku nota dengan bahagian sel Markdown untuk diterjemahkan oleh ejen hos. |
| `finish_notebook_agent_translation` | Membina semula JSON buku nota sambil mengekalkan sel kod, output dan metadata. |

Aliran kerja ini terutamanya ditujukan kepada hos MCP. Jika anda memerlukan terjemahan repositori pengeluaran dengan Co-op Translator mengurus panggilan pembekal, gunakan `translate_markdown_content`, `translate_notebook_content`, atau `run_translation`.

## API Penulisan Semula Laluan

API penulisan semula laluan tidak melakukan terjemahan. API ini mengemas kini pautan dan laluan frontmatter selepas pemanggil mengetahui laluan sumber, laluan sasaran terjemahan dan susun atur projek.

| Fungsi | Skop | Nota |
| --- | --- | --- |
| `rewrite_markdown_paths` | Isi Markdown dan frontmatter | Menulis semula pautan Markdown dan medan laluan frontmatter yang disokong untuk sasaran terjemahan. |
| `rewrite_notebook_paths` | Sel Markdown dalam JSON buku nota | Menggunakan penulisan semula laluan Markdown pada setiap sel Markdown dan membiarkan sel bukan Markdown tanpa perubahan. |

Argumen `policy` boleh berupa kamus dengan medan berikut:

| Medan | Wajib | Tujuan |
| --- | --- | --- |
| `language_code` | Ya | Kod bahasa sasaran, seperti `"ko"` atau `"pt-BR"`. |
| `root_dir` | Tidak | Akar projek sumber. Lalai kepada `"."`. |
| `translations_dir` | Tidak | Direktori output terjemahan teks. Lalai kepada `translations` di bawah `root_dir`. |
| `translated_images_dir` | Tidak | Direktori output imej terjemahan. Lalai kepada `translated_images` di bawah `root_dir`. |
| `translation_types` | Tidak | Jenis terjemahan yang didayakan. Lalai kepada Markdown, buku nota dan imej. |
| `lang_subdir` | Tidak | Subdirektori pilihan di dalam setiap folder bahasa. |

## Parameter Terjemahan Projek

| Parameter | Jenis | Lalai | Tujuan |
| --- | --- | --- | --- |
| `language_codes` | `str` | Wajib | Kod bahasa sasaran yang dipisahkan dengan ruang, seperti `"ko ja fr"`, atau `"all"`. Kod alias dinormalkan kepada nilai BCP 47 kanonik. |
| `root_dir` | `str` | `"."` | Akar projek untuk satu sasaran terjemahan. Diabaikan apabila `root_dirs` atau `groups` dibekalkan. |
| `source` | `str \| Path \| None` | `None` | Alias bagi `root_dir` untuk satu sasaran terjemahan. |
| `update` | `bool` | `False` | Padam dan cipta semula terjemahan sedia ada bagi bahasa yang dipilih. |
| `images` | `bool` | `False` | Sertakan terjemahan imej menggunakan [pembekal yang dikonfigurasikan](configuration.md#azure-ai-vision). |
| `markdown` | `bool` | `False` | Sertakan terjemahan Markdown. |
| `notebook` | `bool` | `False` | Sertakan terjemahan buku nota Jupyter. |
| `debug` | `bool` | `False` | Dayakan pengelogan nyahpepijat. |
| `save_logs` | `bool` | `False` | Simpan fail log aras DEBUG di bawah direktori `logs/` akar. |
| `yes` | `bool` | `True` | Sahkan gesaan secara automatik untuk penggunaan terprogram dan CI. |
| `add_disclaimer` | `bool` | `False` | Tambahkan penafian terjemahan mesin pada Markdown dan buku nota yang diterjemahkan. |
| `translations_dir` | `str \| None` | `None` | Direktori output terjemahan teks tersuai. Laluan relatif ditafsirkan berdasarkan setiap akar. |
| `output` | `str \| Path \| None` | `None` | Alias bagi `translations_dir`. |
| `image_dir` | `str \| None` | `None` | Direktori output imej terjemahan tersuai. Laluan relatif ditafsirkan berdasarkan setiap akar. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Berbilang akar yang berkongsi tetapan output yang sama. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pasangan `(root_dir, translations_dir)` yang dinyatakan secara eksplisit. Diutamakan berbanding `root_dirs`. |
| `repo_url` | `str \| None` | `None` | URL repositori yang digunakan semasa memaparkan panduan jadual bahasa README. |
| `glossaries` | `Iterable[str] \| None` | `None` | Istilah glosari yang perlu dikekalkan semasa terjemahan. Istilah pendua dan kosong dinormalkan. |
| `dry_run` | `bool` | `False` | Anggarkan jumlah terjemahan dan pratonton tingkah laku migrasi tanpa menulis fail. |
| `concurrency` | `int` | `1` | Maksimum fail teks serentak/terjemahan bahasa dalam setiap peringkat. Mesti integer positif; tidak mengubah keserentakan imej. |
| `markdown_models` | `MarkdownModelOptions \| None` | `None` | Nama deployment Azure pilihan dan belanjawan seluruh pelaksanaan untuk pemulihan bahagian Markdown. |
| `include` | `Iterable[str] \| None` | `None` | Sertakan laluan sumber yang sepadan dengan mana-mana glob yang dibekalkan. |
| `exclude` | `Iterable[str] \| None` | `None` | Kecualikan laluan sumber yang sepadan dengan mana-mana glob yang dibekalkan. Pepohon output yang telah ditentukan sentiasa dikecualikan apabila bersarang di dalam sumber. |
| `context` | `str \| None` | `None` | Panduan istilah dan gaya yang digunakan selepas peraturan sintaks wajib. |
| `context_file` | `str \| Path \| None` | `None` | Fail UTF-8 yang mengandungi konteks terjemahan. Apabila `context` juga ditetapkan, kandungan fail ditambahkan selepasnya. |
| `progress_callback` | `Callable \| None` | `None` | Menerima objek `co-op.translation.event.v1` . |
| `json_events_path` | `str \| Path \| None` | `None` | Menulis peristiwa kemajuan sebagai NDJSON. Dilumpuhkan semasa pelaksanaan percubaan. |
| `plan_json_path` | `str \| Path \| None` | `None` | Menulis pelan `co-op.translation.plan.v1` , termasuk semasa pelaksanaan percubaan. |
| `translation_state_provider` | `TranslationStateProvider \| None` | `None` | Penyesuai penyimpanan asas diterima dan calon yang pilihan untuk kemas kini Markdown berperingkat. Jika tidak dibekalkan, tingkah laku fail penuh sedia ada dikekalkan. |

## Parameter Semakan

`run_review` sengaja mencerminkan tandatangan `run_translation` apabila boleh supaya automasi boleh bertukar antara aliran kerja terjemahan dan semakan dengan percabangan yang minimum.

| Parameter | Jenis | Lalai | Tujuan |
| --- | --- | --- | --- |
| `language_codes` | `str \| Iterable[str]` | `"all"` | Folder bahasa sasaran untuk disemak. Rentetan dipisahkan ruang dan objek boleh lelar diterima. `"all"` menyemak setiap bahasa terjemahan yang ditemui. |
| `root_dir` | `str` | `"."` | Akar projek untuk satu sasaran semakan. Diabaikan apabila `root_dirs` atau `groups` dibekalkan. |
| `markdown` | `bool` | `False` | Sertakan fail sumber Markdown dan MDX. |
| `notebook` | `bool` | `False` | Sertakan fail sumber buku nota Jupyter. |
| `images` | `bool` | `False` | Dikhaskan untuk kesetaraan dengan pilihan terjemahan. Rujukan pautan kepada imej disemak daripada Markdown. |
| `translations_dir` | `str \| None` | `None` | Direktori output terjemahan teks tersuai. Laluan relatif ditafsirkan berdasarkan setiap akar. |
| `include` | `Iterable[str] \| None` | `None` | Sertakan laluan sumber yang sepadan dengan mana-mana glob yang dibekalkan. |
| `exclude` | `Iterable[str] \| None` | `None` | Kecualikan laluan sumber yang sepadan dengan mana-mana glob yang dibekalkan. Pepohon output bersarang dikecualikan secara automatik. |
| `root_dirs` | `Iterable[str] \| None` | `None` | Berbilang akar yang berkongsi tetapan output yang sama. |
| `groups` | `Iterable[tuple[str, str \| None]] \| None` | `None` | Pasangan `(root_dir, translations_dir)` yang dinyatakan secara eksplisit. Diutamakan berbanding `root_dirs`. |
| `changed_from` | `str \| None` | `None` | Rujukan Git yang digunakan untuk mengehadkan semakan kepada fail sumber yang berubah. |
| `readme_only` | `bool` | `False` | Semak hanya `README.md` di bawah setiap akar sumber. README sumber yang tiada akan mencetuskan `ValueError`. |
| `output_format` | `str` | `"text"` | Format output semakan. Nilai yang disokong ialah `"text"`, `"github"`, dan `"json"`. |
| `fail_on_warnings` | `bool` | `False` | Anggap amaran sebagai kegagalan selain ralat. |
| `debug` | `bool` | `False` | Dayakan pengelogan nyahpepijat. |
| `save_logs` | `bool` | `False` | Simpan fail log aras DEBUG di bawah direktori `logs/` akar. |

Jika tiada satu pun daripada `markdown`, `notebook`, atau `images` ditetapkan, API akan menyemak Markdown, buku nota dan rujukan pautan imej jika berkenaan. Semakan tidak memanggil pembekal LLM dan tidak memerlukan kunci API.

Output semakan JSON menggunakan `co-op.translation.verification.v1`. Output ini melaporkan
fail sumber dan bahasa yang ditentukan, status dan kiraan isu, nilai boolean bagi
kemutakhiran sumber, struktur Markdown, kelengkapan yang dijangka, literal
yang dilindungi dan pautan, diikuti rekod isu berstruktur. Pengesanan blok
yang hilang, blok pendua dan prosa mencurigakan yang tidak diterjemahkan menggunakan
heuristik deterministik. Semakan ini menandakan kemungkinan kerosakan atau keciciran; ia tidak mengukur
ketepatan linguistik atau kualiti gaya.

## Keperluan Konfigurasi

API terjemahan yang menggunakan pembekal memerlukan konfigurasi pembekal sebelum menterjemah:

- Terjemahan Markdown dan buku nota memerlukan pembekal LLM. Konfigurasikan Azure OpenAI, OpenAI atau Anthropic.
- Terjemahan imej menggunakan [pembekal imej yang dikonfigurasikan](configuration.md#azure-ai-vision).
- `run_translation` menjalankan pemeriksaan kesambungan ringkas sebelum terjemahan projek bermula.
- API berbantukan ejen `start_*_agent_translation` dan `finish_*_agent_translation` tidak memanggil pembekal LLM Co-op Translator. Aplikasi hos atau ejen MCP menterjemahkan bahagian yang disediakan.
- `rewrite_markdown_paths`, `rewrite_notebook_paths`, dan `run_review` bersifat deterministik serta tidak memerlukan kelayakan pembekal.

Pemboleh ubah Azure OpenAI yang diperlukan:

```bash
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Pemboleh ubah OpenAI yang diperlukan:

```bash
OPENAI_API_KEY="..."
OPENAI_CHAT_MODEL_ID="gpt-4o"
```

Pemboleh ubah Anthropic yang diperlukan:

```bash
ANTHROPIC_API_KEY="..."
ANTHROPIC_MODEL="claude-..."
```

`ANTHROPIC_BASE_URL` dan `ANTHROPIC_MAX_TOKENS` adalah pilihan. Microsoft Agent Framework ialah klien model lalai untuk semua pembekal bermula dengan Co-op Translator 0.22.0. Semantic Kernel masih boleh dipilih buat sementara menggunakan `CO_OP_TRANSLATOR_MODEL_CLIENT="semantic-kernel"`, tetapi tindakan ini akan mengeluarkan amaran penamatan; lihat [konfigurasi](configuration.md#model-client-backend) untuk pelan penghapusan berperingkat.

Imej menggunakan lalai [GPT-6.1 Terra pada Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Untuk menggunakan OCR berasingan, konfigurasikan Document Intelligence Read seperti berikut.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

`run_review` bersifat deterministik dan tidak memerlukan konfigurasi LLM atau Azure AI Vision.

## Nota Tingkah Laku

- API terjemahan kandungan mengasingkan terjemahan daripada penulisan semula laluan projek. Panggil `rewrite_markdown_paths` atau `rewrite_notebook_paths` secara eksplisit apabila pautan relatif projek dalam kandungan terjemahan perlu diselaraskan untuk lokasi sasaran.
- API orkestrasi projek menambahkan tingkah laku projek pada terjemahan kandungan, termasuk penemuan fail, penulisan, penulisan semula laluan, metadata, pembersihan dan penafian pilihan.
- `run_translation` memaparkan kemajuan dan ringkasan anggaran melalui pelapor berasaskan Rich yang sama seperti yang digunakan oleh CLI. Output bukan interaktif kembali kepada teks biasa.
- `dry_run=True` mengira anggaran menggunakan kemas kini README maya, tetapi tidak menulis README atau fail terjemahan.
- `groups` diproses secara berurutan. Satu anggaran agregat dipaparkan sebelum kerja bermula.
- Apabila terjemahan imej dipilih, konfigurasi Vision yang tiada akan menyebabkan ralat sebelum terjemahan bermula.
- Folder bahasa sedia ada yang berasaskan alias dikesan dan boleh dipindahkan kepada nama folder bahasa kanonik sebagai sebahagian daripada pelaksanaan.
- `run_review` gagal jika fail terjemahan tiada, metadata terjemahan tiada atau lapuk, frontmatter Markdown tidak sah/pagar kod, dan JSON buku nota terjemahan tidak sah.
- `run_review` secara lalai melaporkan sasaran pautan Markdown dan imej setempat yang tiada sebagai amaran.

## Laluan Panggilan Dalaman

API menyerahkan tugas kepada pelaksanaan teras yang sama seperti yang digunakan oleh CLI:

Terjemahan:

1. `co_op_translator.api.translation.translate_markdown_content`, `translate_notebook_content`, atau `translate_image_content` untuk terjemahan dalam memori.
2. `co_op_translator.api.translation.rewrite_markdown_paths` atau `rewrite_notebook_paths` untuk pascapemprosesan laluan secara eksplisit.
3. `co_op_translator.api.translation.run_translation` untuk orkestrasi projek penuh.
4. `co_op_translator.config.Config`, `LLMConfig`, dan `VisionConfig`.
5. `co_op_translator.core.project.ProjectTranslator`.
6. `co_op_translator.core.project.TranslationManager`.
7. Mixin terjemahan projek khusus untuk Markdown, buku nota dan imej.
8. Penterjemah Markdown, buku nota, teks dan imej di bawah `co_op_translator.core`.

Semakan:

1. `co_op_translator.api.review.run_review`
2. `co_op_translator.review.targets.build_review_targets`
3. `co_op_translator.review.runner.ReviewRunner`
4. Pemeriksaan deterministik di bawah `co_op_translator.review.checks`

Kelas berikut berguna untuk penyelenggara, tetapi tidak dieksport sebagai API stabil peringkat pakej.

| Kelas | Modul | Tanggungjawab |
| --- | --- | --- |
| `ProjectTranslator` | `co_op_translator.core.project.project_translator` | Menyelaraskan terjemahan peringkat projek, pengurusan direktori, penormalan metadata bagi setiap bahasa dan penyerahan tugas kepada penterjemah Markdown, buku nota dan imej. |
| `TranslationManager` | `co_op_translator.core.project.translation` | Melaksanakan kerja pemprosesan fail tak segerak untuk Markdown, buku nota, imej, pengesanan kandungan lapuk dan kemas kini metadata terjemahan. |
| `ProjectMarkdownTranslationMixin` | `co_op_translator.core.project.translation.project_markdown_translation` | Menyelaraskan pembacaan fail Markdown, terjemahan kandungan, penulisan semula laluan, metadata, penafian dan penulisan. |
| `ProjectNotebookTranslationMixin` | `co_op_translator.core.project.translation.project_notebook_translation` | Menyelaraskan pembacaan fail buku nota, terjemahan sel Markdown, penulisan semula laluan, metadata, penafian dan penulisan. |
| `ProjectImageTranslationMixin` | `co_op_translator.core.project.translation.project_image_translation` | Menyelaraskan penemuan imej sumber, terjemahan imej, laluan output, metadata dan penulisan. |
| `ProjectEvaluator` | `co_op_translator.core.project.project_evaluator` | Mencari pasangan Markdown terjemahan, menilai kualiti terjemahan dan membaca metadata keyakinan untuk aliran kerja pembaikan keyakinan rendah. |
| `ReviewRunner` | `co_op_translator.review.runner` | Menyelaraskan pemeriksaan semakan deterministik merentas fail sumber, bahasa sasaran dan punca terjemahan yang dikonfigurasikan. |
| `ReviewTarget` | `co_op_translator.review.targets` | Memerihalkan punca sumber dan direktori output terjemahan yang disemak untuk punca tersebut. |
| `LanguageFolderMigrator` | `co_op_translator.core.project.language_migrator` | Mengesan folder bahasa alias lama dan menyediakan pelan pemindahan folder BCP 47 kanonik. |
| `Config` | `co_op_translator.config.base_config` | Memuatkan `.env` fail dan menyemak sama ada penyedia LLM yang diperlukan dan penyedia Vision pilihan telah dikonfigurasikan. |
| `LLMConfig` | `co_op_translator.config.llm_config.config` | Mengesan Azure OpenAI, OpenAI atau Anthropic secara automatik, mengesahkan pemboleh ubah persekitaran yang diperlukan dan menjalankan pemeriksaan kesambungan penyedia. |
| `VisionConfig` | `co_op_translator.config.vision_config.config` | Mengesan penyedia imej yang dipilih dan menjalankan pemeriksaan kesambungan untuk terjemahan imej. |