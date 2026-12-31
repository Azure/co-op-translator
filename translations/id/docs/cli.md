# Referensi CLI

Co-op Translator memasang titik masuk baris perintah berikut:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Perintah `translate`, `evaluate`, `migrate-links`, dan `co-op-review` dijalankan melalui `co_op_translator.__main__`, yang memilih implementasi perintah berdasarkan nama skrip yang dipanggil. Server MCP menggunakan `co_op_translator.mcp.server` secara langsung.

Jika Anda sedang memilih antara CLI, API Python, dan MCP, mulailah dengan [Pilih Alur Kerja Anda](workflows.md).

## Keluaran Konsol

Terminal interaktif menggunakan pemformatan Rich untuk header perintah, progres, dan ringkasan. CI dan keluaran noninteraktif secara otomatis beralih ke teks biasa.

Atur `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` untuk memaksakan keluaran teks biasa, atau `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` untuk memaksakan keluaran Rich. Atur `CO_OP_TRANSLATOR_NO_PROGRESS=1` untuk tetap menampilkan ringkasan sambil menyembunyikan bilah progres langsung.

Gunakan `translate --json-events progress.ndjson` ketika sistem lain memerlukan progres yang
dapat dibaca mesin. CLI tetap menampilkan keluaran yang ditujukan bagi manusia, sedangkan
file NDJSON menerima peristiwa `co-op.translation.event.v1` berversi dengan
kolom stabil seperti `type`, `stage_key`, `completed`, `total`, dan
`current_path`.

## Alur CLI untuk Penggunaan Pertama

Mulailah di sini jika Anda menggunakan Co-op Translator dari terminal:

1. Konfigurasikan penyedia LLM seperti yang dijelaskan dalam [Konfigurasi](configuration.md).
2. Pilih jenis konten yang ingin Anda terjemahkan.
3. Jalankan perintah yang cakupannya terbatas terlebih dahulu, seperti terjemahan khusus Markdown.
4. Gunakan `--dry-run` sebelum membuat perubahan besar pada repositori.
5. Gunakan `co-op-review` setelah penerjemahan untuk memeriksa struktur dan kemutakhiran.

| Tujuan | Perintah untuk memulai |
| --- | --- |
| Menerjemahkan dokumen Markdown | `translate -l "ko" -md` |
| Menerjemahkan notebook | `translate -l "ko" -nb` |
| Menerjemahkan teks dalam gambar | `translate -l "ko" -img` |
| Melihat pratinjau tanpa menulis file | `translate -l "ko" -md --dry-run` |
| Meninjau terjemahan yang ada | `co-op-review -l "ko"` |
| Memperbarui tautan notebook dan Markdown | `migrate-links -l "ko" --dry-run` |
| Menyediakan alat untuk klien MCP | Konfigurasikan [Server MCP](mcp.md) alih-alih menjalankan perintah CLI secara langsung. |

## translate

Terjemahkan file Markdown, notebook, dan teks dalam gambar ke dalam satu atau beberapa bahasa sasaran.

```bash
translate -l "ko ja fr"
```

### Contoh umum

Terjemahkan Markdown saja:

```bash
translate -l "de" -md
```

Terjemahkan notebook saja:

```bash
translate -l "zh-CN" -nb
```

Tulis terjemahan dokumentasi ke `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` adalah alias untuk `--root-dir`, dan `--output` adalah alias untuk
`--translations-dir`. Jalur keluaran yang sudah berada di dalam sumber, seperti
`--source docs --output docs/i18n`, ditangani dengan benar dan otomatis
dikecualikan dari penemuan sumber. Model jalur yang sama digunakan untuk penerjemahan,
peninjauan, dan migrasi tautan. Keluaran gambar tetap berada di bawah
`<source>/translated_images/`. Tanpa `--output`, keluaran teks secara default ditulis ke
`<source>/translations/`.

Batasi penemuan dan berikan istilah khusus proyek melalui file konteks UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Konteks disisipkan setelah aturan perlindungan Markdown wajib milik Co-op Translator,
sehingga tidak dapat menonaktifkan perlindungan kode atau tujuan tautan.

Terjemahkan Markdown dan gambar:

```bash
translate -l "pt-BR" -md -img
```

Perbarui terjemahan yang ada dengan menghapusnya lalu membuatnya kembali:

```bash
translate -l "ko" -u
```

Jalankan tanpa perintah interaktif:

```bash
translate -l "ko ja" -md -y
```

Simpan log:

```bash
translate -l "ko" -s
```

Tulis peristiwa progres terstruktur:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Buat rencana sebelum menjalankan proses besar:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Selama `--dry-run`, `--plan-json` adalah satu-satunya file keluaran yang diminta dan
akan ditulis. Kredensial penyedia tidak diperlukan.

### Konkurensi teks

Gunakan `--concurrency` untuk memproses beberapa pasangan file teks dan/bahasa sekaligus:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Nilai defaultnya adalah `1`, sehingga eksekusi tetap berurutan. Nilainya harus berupa bilangan bulat positif.
Batas ini berlaku di setiap tahap teks untuk terjemahan Markdown dan notebook baru maupun kedaluwarsa, percobaan ulang pemformatan,
, serta bahasa yang hanya digunakan untuk README. `--fix`Potongan dan sel notebook dalam satu file tetap diproses dalam urutan yang sudah ada.
Konkurensi penerjemahan gambar tidak berubah.
Pilih nilai yang sesuai dengan kuota permintaan dan token penyedia Anda; kurangi jika

penyedia membatasi permintaan. Pengaturan ini membatasi jumlah pekerjaan file
bahasa yang aktif,/bukan permintaan per menit.
tetap berupa perkiraan lokal dan tidak memulai pekerja `--dry-run` penerjemahan.
Opsi

### Opsi

| Wajib | Deskripsi | Ya |
| --- | --- | --- |
| `-l`, `--language-codes` | Kode bahasa yang dipisahkan spasi, seperti | , atau `"es fr de"`Tidak `"all"`. |
| `-r`, `--root-dir`, `--source` | Direktori sumber. Defaultnya adalah direktori saat ini. | Tidak |
| `--translations-dir`, `--output` | Direktori keluaran Markdown dan notebook. Jalur relatif diselesaikan di bawah sumber, kecuali jika sudah menyertakan awalan sumber; defaultnya adalah | Tidak `translations`. |
| `--include` | Sertakan jalur sumber yang cocok dengan glob ini. Ulangi untuk beberapa pola. | Tidak |
| `--exclude` | Kecualikan jalur sumber yang cocok dengan glob ini. Ulangi untuk beberapa pola. | Tidak |
| `--context-file` | Instruksi istilah dan gaya UTF-8 yang diterapkan setelah aturan wajib untuk mempertahankan sintaks. | Tidak |
| `--concurrency` | Jumlah maksimum terjemahan file teks dan | bahasa yang berjalan bersamaan. Bilangan bulat positif; defaultnya adalah/Tidak `1`. |
| `-u`, `--update` | Hapus terjemahan yang ada untuk bahasa terpilih, lalu buat ulang. | Tidak |
| `-img`, `--images` | Terjemahkan file gambar saja. | Tidak |
| `-md`, `--markdown` | Terjemahkan file Markdown saja. | Tidak |
| `-nb`, `--notebook` | Terjemahkan file notebook Jupyter saja. | Tidak |
| `-d`, `--debug` | Aktifkan pencatatan debug di konsol. | Tidak |
| `-s`, `--save-logs` | Simpan log tingkat DEBUG di | Tidak `<root-dir>/logs/`. |
| `--json-events` | Tulis peristiwa progres penerjemahan yang dapat dibaca mesin dalam format NDJSON. | Tidak |
| `--plan-json` | Tulis rencana penerjemahan JSON berversi. Opsi ini tetap aktif selama | Tidak `--dry-run`. |
| `-x`, `--fix` | Terjemahkan ulang file Markdown dengan tingkat keyakinan rendah berdasarkan hasil evaluasi sebelumnya. | Tidak |
| `-c`, `--min-confidence` | Ambang keyakinan untuk | . Defaultnya adalah `--fix`Tidak `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Tambahkan atau sembunyikan penafian terjemahan mesin. Secara default, fitur ini diaktifkan di CLI. | Tidak |
| `-f`, `--fast` | Mode gambar cepat yang sudah usang. | Tidak |
| `-y`, `--yes`, `--non-interactive` | Konfirmasikan perintah secara otomatis; berguna dalam CI dan proses agen. | URL repositori yang digunakan dalam pemberitahuan sparse-checkout untuk tabel bahasa README. |
| `--repo-url` | Tidak | Ganti nama folder alias lama, seperti |
| `--migrate-language-folders` | atau | , menjadi folder BCP 47 kanonis. `cn` Tidak `tw`Pratinjau migrasi folder bahasa dan perkiraan penerjemahan tanpa menulis file. |
| `--dry-run` | Tidak | Jika tidak ada tanda tipe yang diberikan, |

memproses Markdown, notebook, dan gambar. Secara default, gambar menggunakan GPT-6.1 Terra di Azure OpenAI. `translate` Konfigurasikan Terra atau pilih OCR terpisah [evaluate](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## Evaluasi kualitas Markdown terjemahan untuk satu bahasa.

peringatan "Eksperimental"

!!! bersifat eksperimental. Fitur ini dapat menggunakan pemeriksaan kualitas berbasis aturan dan LLM, menulis hasil evaluasi ke metadata terjemahan, dan model penilaian serta perilaku metadatanya dapat berubah.
    `evaluate` Contoh umum

```bash
evaluate -l "ko"
```

### Gunakan ambang tingkat keyakinan rendah yang lebih ketat:

Jalankan pemeriksaan berbasis aturan saja:

```bash
evaluate -l "es" -c 0.8
```

Jalankan pemeriksaan berbasis LLM saja:

```bash
evaluate -l "fr" -f
```

Opsi

```bash
evaluate -l "ja" -D
```

### Opsi

| Wajib | Deskripsi | Ya |
| --- | --- | --- |
| `-l`, `--language-code` | Kode bahasa yang akan dievaluasi. Kode alias dinormalisasi. | Tidak |
| `-r`, `--root-dir` | Direktori proyek. Defaultnya adalah direktori saat ini. | Tidak |
| `-c`, `--min-confidence` | Ambang yang digunakan saat mencantumkan terjemahan dengan tingkat keyakinan rendah. Defaultnya adalah | Tidak `0.7`. |
| `-d`, `--debug` | Aktifkan pencatatan debug. | Tidak |
| `-s`, `--save-logs` | Simpan log tingkat DEBUG di | Tidak `<root-dir>/logs/`. |
| `-f`, `--fast` | Evaluasi berbasis aturan saja. | Tidak |
| `-D`, `--deep` | Evaluasi berbasis LLM saja. | Secara default, |

menggunakan evaluasi berbasis aturan dan LLM. Hasilnya ditulis ke metadata terjemahan dan diringkas di konsol. `evaluate` co-op-review

## Jalankan pemeriksaan pemeliharaan terjemahan yang deterministik tanpa kredensial API.

catatan "Beta"

!!! adalah perintah peninjauan deterministik versi beta. Perintah ini tidak memanggil penyedia model atau menulis file, tetapi pemeriksaan dan skema keluaran masalahnya dapat berubah.
    `co-op-review` Contoh umum

```bash
co-op-review -l "ko"
```

### Tinjau terjemahan bahasa Korea dan Jepang dari direktori saat ini:

Tinjau direktori akar proyek tertentu:

```bash
co-op-review -l "ko ja"
```

Tinjau README saja setelah penerjemahan khusus README:

```bash
co-op-review -l "fr" -r ./my-course
```

mengabaikan dokumen lain dan README bertingkat. Perintah akan gagal jika

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` tidak ada. Jika digabungkan dengan
`README.md` , perintah hanya meninjau README `--changed-from`ketika file sumber tersebut berubah. Penerjemahan khusus README tidak mengubah
README sumber, termasuk penanda bagian bersama.
Tinjau hanya file sumber yang berubah dibandingkan dengan ref dasar:

Cetak keluaran Markdown GitHub Flavored untuk ringkasan CI:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Keluarkan laporan verifikasi JSON berversi:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Opsi

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Opsi

| Wajib | Deskripsi | Tidak |
| --- | --- | --- |
| `-l`, `--language-code` | Kode bahasa yang akan ditinjau. Dapat diberikan beberapa kali atau sebagai nilai yang dipisahkan spasi. Defaultnya adalah semua bahasa terjemahan yang ditemukan. | Tidak |
| `-r`, `--root-dir`, `--source` | Direktori sumber. Defaultnya adalah direktori saat ini. | Tidak |
| `--translations-dir`, `--output` | Direktori keluaran terjemahan. Defaultnya adalah | di bawah sumber. `translations` Tidak |
| `--include` | Sertakan jalur sumber yang cocok dengan glob ini. Ulangi untuk beberapa pola. | Tidak |
| `--exclude` | Kecualikan jalur sumber yang cocok dengan glob ini. Ulangi untuk beberapa pola. | Tidak |
| `--changed-from` | Ref Git yang digunakan untuk membatasi peninjauan pada file sumber yang berubah. | Tidak |
| `--readme-only` | Tinjau hanya terjemahan | akar. `README.md` Tidak |
| `--format` | Format keluaran: | , atau `text`, `github`. Defaultnya adalah `json`memeriksa terjemahan yang hilang atau kedaluwarsa, struktur Markdown dan notebook, literal kode yang dilindungi, tautan lokal, blok prosa yang hilang atau duplikat, serta prosa bahasa Inggris yang mencurigakan dan tidak berubah. Pemeriksaan kelengkapan dan prosa yang belum diterjemahkan menggunakan heuristik deterministik; pemeriksaan ini menandai keluaran yang mencurigakan, tetapi tidak membuktikan kualitas linguistik. Tautan yang hilang dan prosa mencurigakan secara default menjadi peringatan; masalah struktur, kemutakhiran, blok yang hilang, dan literal yang dilindungi akan membuat perintah gagal. `text`. |

`co-op-review` co-op-translator-mcp
Jalankan server MCP Co-op Translator untuk agen, editor, dan klien yang kompatibel dengan MCP.
Transport default-nya adalah
. Lihat panduan
Server MCP
untuk konfigurasi klien, alat, sumber daya, dan catatan keselamatan.
Opsi

## Opsi

Wajib

```bash
co-op-translator-mcp
```

Deskripsi `stdio`Tidak [URL repositori yang digunakan dalam pemberitahuan sparse-checkout untuk tabel bahasa README.](mcp.md) Tidak

### Ganti nama folder alias lama, seperti

| atau | , menjadi folder BCP 47 kanonis. | Tidak |
| --- | --- | --- |
| `--transport` | Tidak | transportasi MCP: `stdio`, `streamable-http`, atau `sse`. Defaultnya adalah `stdio`. |

## migrate-links

Proses ulang file Markdown yang telah diterjemahkan dan perbarui tautan notebook agar mengarah ke notebook terjemahan jika tersedia.

```bash
migrate-links -l "ko ja"
```

### Contoh umum

Pratinjau pembaruan tautan:

```bash
migrate-links -l "ko" --dry-run
```

Proses semua bahasa yang didukung tanpa konfirmasi:

```bash
migrate-links -l "all" -y
```

Tulis ulang tautan hanya jika notebook terjemahan tersedia:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Opsi

| Opsi | Wajib | Deskripsi |
| --- | --- | --- |
| `-l`, `--language-codes` | Ya | Kode bahasa yang dipisahkan spasi, atau `"all"`. |
| `-r`, `--root-dir`, `--source` | Tidak | Direktori sumber. Defaultnya adalah direktori saat ini. |
| `--translations-dir`, `--output` | Tidak | Direktori keluaran terjemahan. Defaultnya adalah `translations` di bawah sumber. |
| `--include` | Tidak | Sertakan jalur sumber yang cocok dengan glob ini. Ulangi untuk beberapa pola. |
| `--exclude` | Tidak | Kecualikan jalur sumber yang cocok dengan glob ini. Ulangi untuk beberapa pola. |
| `--image-dir` | Tidak | Direktori gambar terjemahan relatif terhadap root. Defaultnya adalah `translated_images`. |
| `--dry-run` | Tidak | Tampilkan file yang akan berubah tanpa menulis pembaruan. |
| `--fallback-to-original`, `--no-fallback-to-original` | Tidak | Gunakan tautan notebook asli jika notebook terjemahan tidak tersedia. Diaktifkan secara default. |
| `-d`, `--debug` | Tidak | Aktifkan pencatatan debug. |
| `-s`, `--save-logs` | Tidak | Simpan log tingkat DEBUG di `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Tidak | Konfirmasi prompt secara otomatis saat memproses semua bahasa. |

## Skema yang dapat dibaca mesin

Semua nama skema diberi versi. Field tambahan dapat diperkenalkan dalam
versi; konsumen sebaiknya mengabaikan field yang tidak dikenali.

- `co-op.translation.plan.v1` berisi `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, dan `api_required`. Setiap item file
  memiliki `file` dan `language`. Rencana API multi-root membungkus setiap rencana dalam
  `plans`.
- `co-op.translation.event.v1` adalah satu objek JSON per baris NDJSON. Setiap peristiwa
  memiliki `schema`, `type`, `run_id`, dan `timestamp`. Bergantung pada `type`, peristiwa tersebut
  dapat menyertakan `file`, `language`, `block`, `attempt`, progres tahap, token
  dan perkiraan jumlah kata, atau `translated` dan `failed` jumlah. Peristiwa tidak pernah
  menyertakan kredensial, rahasia penyedia, prompt, atau isi dokumen
  terjemahan.
- `co-op.translation.verification.v1` berisi root yang telah diuraikan, file sumber,
  bahasa, status, jumlah masalah, boolean verifikasi, dan catatan masalah.
  Boolean verifikasi mencakup kebaruan sumber, struktur Markdown,
  heuristik kelengkapan, literal yang dilindungi, dan tautan.

## Kode keluar

Perintah yang digunakan oleh otomasi menggunakan kode keluar proses berikut:

| Kode | Arti |
| ---: | --- |
| `0` | Berhasil. |
| `1` | Temuan validasi, termasuk laporan verifikasi yang gagal. |
| `2` | Kegagalan terjemahan parsial setelah file lainnya selesai diproses. |
| `3` | Konfigurasi atau jalur tidak valid, atau penyiapan penyedia wajib tidak tersedia. |
| `4` | Kegagalan eksekusi fatal. |

File yang tidak berubah dan berhasil akan dilewati berdasarkan hash sumbernya, sehingga
eksekusi yang terhenti dapat dilanjutkan per file. File yang gagal akan dicoba lagi pada
eksekusi berikutnya. Status pelanjutan persisten pada tingkat blok saat ini belum tersedia.

Penerjemahan Markdown melindungi kode berpagar, berindentasi, dan sebaris sebelum pemanggilan
model. Penerjemahan juga melindungi HTTP(S) URL, tujuan fragmen GitHub, Markdown
tujuan tautan dan gambar, serta `href`/`src` atribut HTML. Label yang mudah dibaca manusia
dan prosa tetap dapat diterjemahkan. Pertahankan nama variabel lingkungan
perintah, jalur, nama produk, dan identifier pemrograman dalam rentang kode
atau tambahkan aturan perlindungan eksplisit dengan `--context-file`.

## Lingkungan

Jika perintah memerlukan kredensial penyedia, konfigurasikan salah satu rangkaian penyedia berikut. `translate --dry-run` dan `co-op-review` tidak memerlukan kredensial penyedia:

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

## Tata letak keluaran

Terjemahan teks ditulis ke:

```text
translations/<language-code>/<original-path>
```

Keluaran gambar terjemahan ditulis ke:

```text
translated_images/<language-code>/<original-path>
```

Misalnya, menerjemahkan `README.md` dan `docs/setup.md` ke dalam bahasa Korea menghasilkan:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Contoh CLI Salin-Tempel

Terjemahkan Markdown ke dalam tiga bahasa:

```bash
translate -l "ko ja fr" -md
```

Terjemahkan notebook saja:

```bash
translate -l "zh-CN" -nb
```

Terjemahkan gambar saja:

```bash
translate -l "pt-BR" -img
```

Pratinjau terjemahan Markdown tanpa menulis file:

```bash
translate -l "de es" -md --dry-run
```

Perbaiki terjemahan Markdown dengan tingkat keyakinan rendah:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Jalankan terjemahan Markdown yang sesuai untuk CI:

```bash
translate -l "ko ja" -md -y -s
```

Tinjau keluaran terjemahan:

```bash
co-op-review -l "ko ja"
```

Pratinjau migrasi tautan:

```bash
migrate-links -l "ko" --dry-run
```