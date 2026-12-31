# Rujukan CLI

Co-op Translator memasang titik masuk baris perintah ini:

- `translate`
- `evaluate`
- `migrate-links`
- `co-op-review`
- `co-op-translator-mcp`

Perintah `translate`, `evaluate`, `migrate-links`, dan `co-op-review` dihantar melalui `co_op_translator.__main__`, yang memilih pelaksanaan perintah berdasarkan nama skrip yang dipanggil. Pelayan MCP menggunakan `co_op_translator.mcp.server` secara langsung.

Jika anda sedang memilih antara CLI, API Python dan MCP, mulakan dengan [Pilih Aliran Kerja Anda](workflows.md).

## Output Konsol

Terminal interaktif menggunakan pemformatan Rich untuk pengepala perintah, kemajuan dan ringkasan. CI dan output bukan interaktif akan bertukar kepada teks biasa secara automatik.

Tetapkan `CO_OP_TRANSLATOR_OUTPUT_STYLE=plain` untuk memaksa output teks biasa, atau `CO_OP_TRANSLATOR_OUTPUT_STYLE=rich` untuk memaksa output Rich. Tetapkan `CO_OP_TRANSLATOR_NO_PROGRESS=1` untuk mengekalkan ringkasan sambil menyekat bar kemajuan langsung.

Gunakan `translate --json-events progress.ndjson` apabila sistem lain memerlukan kemajuan yang boleh dibaca mesin. CLI terus memaparkan output untuk manusia, manakala
fail NDJSON menerima
peristiwa berversi `co-op.translation.event.v1` dengan medan stabil seperti
seperti `type`, `stage_key`, `completed`, `total`, dan
`current_path`.

## Aliran CLI Kali Pertama

Mulakan di sini jika anda menggunakan Co-op Translator daripada terminal:

1. Konfigurasikan penyedia LLM seperti yang diterangkan dalam [Konfigurasi](configuration.md).
2. Pilih jenis kandungan yang ingin anda terjemahkan.
3. Jalankan perintah yang tertumpu dahulu, seperti terjemahan Markdown sahaja.
4. Gunakan `--dry-run` sebelum membuat perubahan besar pada repositori.
5. Gunakan `co-op-review` selepas penterjemahan untuk menyemak struktur dan kesegaran.

| Matlamat | Perintah untuk dimulakan |
| --- | --- |
| Terjemahkan dokumen Markdown | `translate -l "ko" -md` |
| Terjemahkan buku nota | `translate -l "ko" -nb` |
| Terjemahkan teks dalam imej | `translate -l "ko" -img` |
| Pratonton kerja tanpa menulis fail | `translate -l "ko" -md --dry-run` |
| Semak terjemahan sedia ada | `co-op-review -l "ko"` |
| Kemas kini pautan buku nota dan Markdown | `migrate-links -l "ko" --dry-run` |
| Dedahkan alat kepada klien MCP | Konfigurasikan [Pelayan MCP](mcp.md) dan bukannya menjalankan perintah CLI secara langsung. |

## translate

Terjemahkan fail Markdown, buku nota dan teks imej ke dalam satu atau lebih bahasa sasaran.

```bash
translate -l "ko ja fr"
```

### Contoh lazim

Terjemahkan Markdown sahaja:

```bash
translate -l "de" -md
```

Terjemahkan buku nota sahaja:

```bash
translate -l "zh-CN" -nb
```

Tulis terjemahan dokumentasi ke `docs/i18n/<lang>/`:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md
```

`--source` ialah alias bagi `--root-dir`, dan `--output` ialah alias bagi
`--translations-dir`. Laluan output yang sudah berada di bawah sumber, seperti
`--source docs --output docs/i18n`, akan diselesaikan dengan betul dan dikecualikan secara automatik
daripada penemuan sumber. Model laluan yang sama digunakan oleh penterjemahan,
semakan dan pemindahan pautan. Output imej kekal di bawah
`<source>/translated_images/`. Tanpa `--output`, output teks secara lalai ialah
`<source>/translations/`.

Hadkan penemuan dan bekalkan istilah projek daripada fail konteks UTF-8:

```bash
translate --source docs --output docs/i18n -l "ko" -md \
  --include "guides/**/*.md" --exclude "archive/**" \
  --context-file translation-context.md --non-interactive
```

Konteks disisipkan selepas peraturan perlindungan Markdown wajib Co-op Translator,
jadi ia tidak boleh mematikan pengekalan kod atau destinasi pautan.

Terjemahkan Markdown dan imej:

```bash
translate -l "pt-BR" -md -img
```

Kemas kini terjemahan sedia ada dengan memadamkannya dan menciptanya semula:

```bash
translate -l "ko" -u
```

Jalankan tanpa gesaan interaktif:

```bash
translate -l "ko ja" -md -y
```

Simpan log:

```bash
translate -l "ko" -s
```

Tulis peristiwa kemajuan berstruktur:

```bash
translate -l "ko ja" -md --json-events progress.ndjson
```

Cipta pelan sebelum pelaksanaan besar:

```bash
translate --source docs --output docs/i18n -l "ko ja" -md \
  --include "**/*.md" --dry-run --plan-json plan.json
```

Semasa `--dry-run`, `--plan-json` ialah satu-satunya fail output yang diminta untuk
ditulis. Bukti kelayakan penyedia tidak diperlukan.

### Keserentakan teks

Gunakan `--concurrency` untuk memproses berbilang pasangan fail teks/bahasa sekali gus:

```bash
translate -l "ko ja fr" -md -nb --concurrency 4
```

Nilai lalai ialah `1`, yang mengekalkan pelaksanaan berjujukan. Nilai mestilah integer
positif. Had ini dikenakan dalam setiap peringkat teks untuk terjemahan Markdown
dan buku nota yang baharu serta lapuk, percubaan semula pemformatan, `--fix`, dan bahasa README sahaja.
Pecahan dan sel buku nota dalam satu fail mengekalkan susunan pemprosesan sedia ada.
Keserentakan penterjemahan imej tidak berubah.

Pilih nilai yang sesuai dengan kuota permintaan dan token penyedia anda; kurangkannya jika
penyedia mengehadkan permintaan. Tetapan ini mengehadkan kerja fail/bahasa yang aktif,
bukan bilangan permintaan seminit. `--dry-run` kekal sebagai anggaran setempat dan tidak memulakan pekerja
penterjemahan.

### Pilihan

| Pilihan | Wajib | Perihalan |
| --- | --- | --- |
| `-l`, `--language-codes` | Ya | Kod bahasa yang dipisahkan ruang, seperti `"es fr de"`, atau `"all"`. |
| `-r`, `--root-dir`, `--source` | Tidak | Direktori sumber. Lalai ialah direktori semasa. |
| `--translations-dir`, `--output` | Tidak | Direktori output Markdown dan buku nota. Laluan relatif diselesaikan di bawah sumber melainkan sudah mengandungi awalan sumber; lalai ialah `translations`. |
| `--include` | Tidak | Sertakan laluan sumber yang sepadan dengan glob ini. Ulang untuk berbilang corak. |
| `--exclude` | Tidak | Kecualikan laluan sumber yang sepadan dengan glob ini. Ulang untuk berbilang corak. |
| `--context-file` | Tidak | Arahan istilah dan gaya UTF-8 yang digunakan selepas peraturan pemeliharaan sintaks wajib. |
| `--concurrency` | Tidak | Bilangan maksimum terjemahan fail teks/bahasa yang dijalankan serentak. Integer positif; lalai ialah `1`. |
| `-u`, `--update` | Tidak | Padam terjemahan sedia ada bagi bahasa yang dipilih dan cipta semula. |
| `-img`, `--images` | Tidak | Terjemahkan fail imej sahaja. |
| `-md`, `--markdown` | Tidak | Terjemahkan fail Markdown sahaja. |
| `-nb`, `--notebook` | Tidak | Terjemahkan fail buku nota Jupyter sahaja. |
| `-d`, `--debug` | Tidak | Dayakan pengelogan nyahpepijat dalam konsol. |
| `-s`, `--save-logs` | Tidak | Simpan log tahap DEBUG di bawah `<root-dir>/logs/`. |
| `--json-events` | Tidak | Tulis peristiwa kemajuan penterjemahan yang boleh dibaca mesin sebagai NDJSON. |
| `--plan-json` | Tidak | Tulis pelan penterjemahan JSON berversi. Pilihan ini kekal didayakan semasa `--dry-run`. |
| `-x`, `--fix` | Tidak | Terjemahkan semula fail Markdown berkeyakinan rendah berdasarkan hasil penilaian terdahulu. |
| `-c`, `--min-confidence` | Tidak | Ambang keyakinan untuk `--fix`. Lalai ialah `0.7`. |
| `--add-disclaimer`, `--no-disclaimer` | Tidak | Tambah atau sekat penafian terjemahan mesin. Secara lalai, pilihan ini didayakan dalam CLI. |
| `-f`, `--fast` | Tidak | Mod imej pantas yang telah ditamatkan. |
| `-y`, `--yes`, `--non-interactive` | Tidak | Sahkan gesaan secara automatik, berguna dalam CI dan pelaksanaan ejen. |
| `--repo-url` | Tidak | URL repositori yang digunakan dalam nasihat sparse-checkout bagi jadual bahasa README. |
| `--migrate-language-folders` | Tidak | Namakan semula folder alias legasi, seperti `cn` atau `tw`, kepada folder BCP 47 kanonik. |
| `--dry-run` | Tidak | Pratonton pemindahan folder bahasa dan anggaran penterjemahan tanpa menulis fail. |

Jika tiada bendera jenis diberikan, `translate` memproses Markdown, buku nota dan imej. Secara lalai, imej menggunakan GPT-6.1 Terra pada Azure OpenAI. [Konfigurasikan Terra atau pilih OCR yang berasingan](azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

## evaluate

Nilai kualiti Markdown yang diterjemahkan untuk satu bahasa.

!!! amaran "Eksperimen"
    `evaluate` bersifat eksperimen. Ia boleh menggunakan semakan kualiti berasaskan peraturan dan LLM, menulis hasil penilaian ke dalam metadata terjemahan, dan model pemarkahan serta tingkah laku metadatanya mungkin berubah.

```bash
evaluate -l "ko"
```

### Contoh lazim

Gunakan ambang keyakinan rendah yang lebih ketat:

```bash
evaluate -l "es" -c 0.8
```

Jalankan semakan berasaskan peraturan sahaja:

```bash
evaluate -l "fr" -f
```

Jalankan semakan berasaskan LLM sahaja:

```bash
evaluate -l "ja" -D
```

### Pilihan

| Pilihan | Wajib | Perihalan |
| --- | --- | --- |
| `-l`, `--language-code` | Ya | Kod bahasa tunggal untuk dinilai. Kod alias dinormalkan. |
| `-r`, `--root-dir` | Tidak | Punca projek. Lalai ialah direktori semasa. |
| `-c`, `--min-confidence` | Tidak | Ambang yang digunakan apabila menyenaraikan terjemahan berkeyakinan rendah. Lalai ialah `0.7`. |
| `-d`, `--debug` | Tidak | Dayakan pengelogan nyahpepijat. |
| `-s`, `--save-logs` | Tidak | Simpan log tahap DEBUG di bawah `<root-dir>/logs/`. |
| `-f`, `--fast` | Tidak | Penilaian berasaskan peraturan sahaja. |
| `-D`, `--deep` | Tidak | Penilaian berasaskan LLM sahaja. |

Secara lalai, `evaluate` menggunakan penilaian berasaskan peraturan dan LLM. Hasil ditulis ke dalam metadata terjemahan dan diringkaskan dalam konsol.

## co-op-review

Jalankan semakan penyelenggaraan terjemahan yang deterministik tanpa bukti kelayakan API.

!!! nota "Beta"
    `co-op-review` ialah perintah semakan deterministik beta. Ia tidak memanggil penyedia model atau menulis fail, tetapi semakannya dan skema output isu mungkin berubah.

```bash
co-op-review -l "ko"
```

### Contoh lazim

Semak terjemahan bahasa Korea dan Jepun daripada direktori semasa:

```bash
co-op-review -l "ko ja"
```

Semak punca projek tertentu:

```bash
co-op-review -l "fr" -r ./my-course
```

Semak README sahaja selepas penterjemahan README sahaja:

```bash
translate -l "ko" --readme-only -y
co-op-review -l "ko" --readme-only --format github
```

`--readme-only` mengabaikan dokumen lain dan README bersarang. Ia gagal jika punca
`README.md` tiada. Digabungkan dengan `--changed-from`, ia menyemak README sahaja
apabila fail sumber itu berubah. Penterjemahan README sahaja membiarkan README sumber
tidak berubah, termasuk sebarang penanda bahagian kongsi.

Semak hanya fail sumber yang berubah berbanding ref asas:

```bash
co-op-review -l "ko" --changed-from origin/main
```

Cetak output Markdown berperisa GitHub untuk ringkasan CI:

```bash
co-op-review -l "ko ja" --changed-from origin/main --format github
```

Keluarkan laporan pengesahan JSON berversi:

```bash
co-op-review --source docs --output docs/i18n -l "ko" --format json
```

### Pilihan

| Pilihan | Wajib | Perihalan |
| --- | --- | --- |
| `-l`, `--language-code` | Tidak | Kod bahasa untuk disemak. Boleh diberikan berulang kali atau sebagai nilai yang dipisahkan ruang. Secara lalai, semua bahasa terjemahan yang ditemui akan digunakan. |
| `-r`, `--root-dir`, `--source` | Tidak | Punca sumber. Lalai ialah direktori semasa. |
| `--translations-dir`, `--output` | Tidak | Direktori output terjemahan. Lalai ialah `translations` di bawah sumber. |
| `--include` | Tidak | Sertakan laluan sumber yang sepadan dengan glob ini. Ulang untuk berbilang corak. |
| `--exclude` | Tidak | Kecualikan laluan sumber yang sepadan dengan glob ini. Ulang untuk berbilang corak. |
| `--changed-from` | Tidak | Ref Git yang digunakan untuk mengehadkan semakan kepada fail sumber yang berubah. |
| `--readme-only` | Tidak | Semak hanya terjemahan `README.md` akar. |
| `--format` | Tidak | Format output: `text`, `github`, atau `json`. Lalai ialah `text`. |

`co-op-review` menyemak terjemahan yang tiada atau lapuk, struktur Markdown dan buku nota,
literal kod yang dilindungi, pautan setempat, blok prosa yang tiada atau pendua,
serta prosa bahasa Inggeris yang mencurigakan dan tidak berubah. Semakan kelengkapan dan prosa yang tidak diterjemahkan menggunakan heuristik deterministik;
ia mengenal pasti output yang mencurigakan tetapi tidak membuktikan kualiti linguistik. Pautan yang tiada dan prosa yang mencurigakan ialah amaran
secara lalai; masalah struktur, kesegaran, blok yang tiada dan literal terlindung
akan
menyebabkan perintah gagal.

## co-op-translator-mcp

Jalankan pelayan MCP Co-op Translator untuk ejen, editor dan klien yang serasi dengan MCP.

```bash
co-op-translator-mcp
```

Pengangkutan lalai ialah `stdio`. Lihat panduan [Pelayan MCP](mcp.md) untuk konfigurasi klien, alat, sumber dan nota keselamatan.

### Pilihan

| Pilihan | Wajib | Perihalan |
| --- | --- | --- |
| `--transport` | Tidak | pengangkutan MCP: `stdio`, `streamable-http`, atau `sse`. Lalai kepada `stdio`. |

## migrate-links

Proses semula fail Markdown yang telah diterjemahkan dan kemas kini pautan buku nota supaya menghala ke buku nota terjemahan apabila tersedia.

```bash
migrate-links -l "ko ja"
```

### Contoh lazim

Pratonton kemas kini pautan:

```bash
migrate-links -l "ko" --dry-run
```

Proses semua bahasa yang disokong tanpa pengesahan:

```bash
migrate-links -l "all" -y
```

Tulis semula pautan hanya apabila buku nota terjemahan tersedia:

```bash
migrate-links -l "ko" --no-fallback-to-original
```

### Pilihan

| Pilihan | Wajib | Perihalan |
| --- | --- | --- |
| `-l`, `--language-codes` | Ya | Kod bahasa yang dipisahkan dengan ruang, atau `"all"`. |
| `-r`, `--root-dir`, `--source` | Tidak | Direktori sumber. Lalai kepada direktori semasa. |
| `--translations-dir`, `--output` | Tidak | Direktori output terjemahan. Lalai kepada `translations` di bawah sumber. |
| `--include` | Tidak | Sertakan laluan sumber yang sepadan dengan glob ini. Ulang untuk berbilang corak. |
| `--exclude` | Tidak | Kecualikan laluan sumber yang sepadan dengan glob ini. Ulang untuk berbilang corak. |
| `--image-dir` | Tidak | Direktori imej terjemahan yang relatif kepada akar. Lalai kepada `translated_images`. |
| `--dry-run` | Tidak | Paparkan fail yang akan berubah tanpa menulis kemas kini. |
| `--fallback-to-original`, `--no-fallback-to-original` | Tidak | Gunakan pautan buku nota asal apabila buku nota terjemahan tiada. Didayakan secara lalai. |
| `-d`, `--debug` | Tidak | Dayakan pengelogan nyahpepijat. |
| `-s`, `--save-logs` | Tidak | Simpan log aras DEBUG di bawah `<root-dir>/logs/`. |
| `-y`, `--yes`, `--non-interactive` | Tidak | Sahkan gesaan secara automatik apabila memproses semua bahasa. |

## Skema yang boleh dibaca mesin

Semua nama skema mempunyai versi. Medan tambahan mungkin diperkenalkan dalam
versi; pengguna patut mengabaikan medan yang tidak dikenalinya.

- `co-op.translation.plan.v1` mengandungi `source`, `output`, `include`,
  `exclude`, `languages`, `new_files`, `outdated_files`, `current_files`,
  `estimated_words`, `estimated_tokens`, dan `api_required`. Setiap item fail
  mempunyai `file` dan `language`. Pelan API berbilang akar membungkus setiap pelan dalam
  `plans`.
- `co-op.translation.event.v1` ialah satu objek JSON bagi setiap baris NDJSON. Setiap peristiwa
  mempunyai `schema`, `type`, `run_id`, dan `timestamp`. Bergantung pada `type`, ia
  mungkin menyertakan `file`, `language`, `block`, `attempt`, kemajuan peringkat, token
  dan anggaran perkataan, atau `translated` dan `failed` bilangan akhir. Peristiwa tidak pernah
  menyertakan bukti kelayakan, rahsia pembekal, gesaan atau kandungan dokumen terjemahan
  .
- `co-op.translation.verification.v1` mengandungi akar yang diselesaikan, fail sumber,
  bahasa, status, bilangan isu, nilai boolean pengesahan dan rekod isu.
  Nilai boolean pengesahan merangkumi kemutakhiran sumber, struktur Markdown,
  heuristik kelengkapan, literal yang dilindungi dan pautan.

## Kod keluar

Perintah yang digunakan untuk automasi menggunakan kod keluar proses berikut:

| Kod | Maksud |
| ---: | --- |
| `0` | Berjaya. |
| `1` | Dapatan pengesahan, termasuk laporan pengesahan yang gagal. |
| `2` | Kegagalan terjemahan separa selepas fail lain selesai diproses. |
| `3` | Konfigurasi atau laluan tidak sah, atau persediaan pembekal yang diperlukan tiada. |
| `4` | Kegagalan pelaksanaan yang membawa maut. |

Fail yang tidak berubah dengan jayanya dilangkau menggunakan cincangan sumbernya, jadi
pelaksanaan yang terganggu boleh disambung semula pada peringkat fail. Fail yang gagal akan dicuba semula pada
pelaksanaan seterusnya. Keadaan sambung semula pada peringkat blok yang disimpan belum tersedia pada masa ini.

Terjemahan Markdown melindungi kod berpagar, berinden dan sebaris sebelum
panggilan model. Ia juga melindungi URL HTTP(S) , destinasi fragmen GitHub, destinasi pautan dan imej Markdown,
serta `href`/`src` atribut HTML. Label yang boleh dibaca manusia
dan prosa kekal tersedia untuk diterjemahkan. Kekalkan nama pemboleh ubah persekitaran
, perintah, laluan, nama produk dan pengecam pengaturcaraan dalam rentang kod
atau tambahkan peraturan pengekalan yang jelas dengan `--context-file`.

## Persekitaran

Apabila perintah memerlukan bukti kelayakan pembekal, konfigurasikan salah satu set pembekal ini. `translate --dry-run` dan `co-op-review` tidak memerlukan bukti kelayakan pembekal:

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

Imej secara lalai menggunakan [GPT-6.1 Terra pada Azure OpenAI](azure-ai-setup.md#translate-images-with-azure-openai). Untuk menggunakan OCR berasingan, konfigurasikan Document Intelligence Read seperti berikut.

```bash
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"
```

## Susun atur output

Terjemahan teks ditulis di bawah:

```text
translations/<language-code>/<original-path>
```

Output imej terjemahan ditulis di bawah:

```text
translated_images/<language-code>/<original-path>
```

Contohnya, menterjemahkan `README.md` dan `docs/setup.md` ke dalam bahasa Korea menghasilkan:

```text
translations/ko/README.md
translations/ko/docs/setup.md
```

## Contoh CLI Salin dan Tampal

Terjemahkan Markdown ke dalam tiga bahasa:

```bash
translate -l "ko ja fr" -md
```

Terjemahkan buku nota sahaja:

```bash
translate -l "zh-CN" -nb
```

Terjemahkan imej sahaja:

```bash
translate -l "pt-BR" -img
```

Pratonton terjemahan Markdown tanpa menulis fail:

```bash
translate -l "de es" -md --dry-run
```

Baiki terjemahan Markdown yang kurang yakin:

```bash
evaluate -l "ko" -c 0.8
translate -l "ko" --fix -c 0.8 -md
```

Jalankan terjemahan Markdown yang mesra CI:

```bash
translate -l "ko ja" -md -y -s
```

Semak output terjemahan:

```bash
co-op-review -l "ko ja"
```

Pratonton migrasi pautan:

```bash
migrate-links -l "ko" --dry-run
```