# Gunakan Co-op Translator dengan agen AI

Terjemahkan dokumentasi repositori, lalu jaga agar tetap mutakhir seiring perubahan sumber.
Skill Co-op Translator memberi agen langkah-langkah untuk memeriksa cakupan, meninjau pratinjau
pekerjaan, menerjemahkan, dan memeriksa hasilnya.

## Kapan menggunakannya

| Permintaan | Gunakan Co-op Translator? |
| --- | --- |
| Terjemahkan pelajaran Markdown yang saling tertaut ke beberapa bahasa | Ya: pertahankan tata letak repositori dan tinjau hasilnya. |
| Perbarui terjemahan yang ada setelah penggabungan | Ya: deteksi file yang hilang atau kedaluwarsa, dan lewati terjemahan yang tidak berubah. |
| Terjemahkan notebook sambil mempertahankan sel kode dan output | Ya: gunakan API konten berbantuan agen atau penyedia yang telah dikonfigurasi. |
| Periksa kemutakhiran terjemahan tanpa memanggil model | Ya: jalankan peninjauan deterministik. |
| Terjemahkan satu kalimat pendek dalam obrolan | Biasanya tidak diperlukan alat. |
| Lokalkan string UI aplikasi dalam bundel sumber daya | Gunakan alur kerja untuk format sumber daya tersebut. |

Tidak ada ambang batas ukuran dokumen yang pasti. Indikasi yang berguna adalah beberapa
file atau bahasa, tautan dan kode yang harus tetap utuh setelah diterjemahkan, serta pembaruan
berulang. Repositori kecil pun tetap dapat memperoleh manfaat dari sinkronisasi.

## Pasang skill

Paket tersedia di
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Paket ini berisi manifes plugin portabel dan satu skill. Paket ini memerlukan agen dengan akses ke
file lokal dan perintah. Paket ini tidak menyertakan Python, kredensial model, atau
server MCP.

### Plugin Codex

Dari checkout yang berisi plugin, daftarkan marketplace-nya dan pasang:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Setelah paket tersedia di cabang default upstream, pemasangan jarak jauh
dapat menggunakan:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Path sparse membatasi checkout hanya pada file marketplace dan plugin. Tambahkan
`--ref <branch-or-tag>` saat menguji paket sebelum tersedia di cabang
default.

Buka sesi agen baru setelah pemasangan. Di klien desktop yang didukung,
marketplace repositori juga menampilkan plugin di peramban plugin.
Jika perubahan tidak muncul, muat ulang klien seperti yang dijelaskan dalam dokumentasi pluginnya.

### Klien lain yang mendukung Agent Skills

Salin seluruh `plugins/co-op-translator/skills/co-op-translator` direktori
ke lokasi skill yang didukung klien Anda. Pertahankan `references/` bersama dengan
`SKILL.md`. Ikuti petunjuk pemasangan klien; menaruh skill
di suatu tempat dalam repositori tidak menjamin klien akan memuatnya.

Untuk klien yang menggunakan MCP, [server MCP yang sudah ada](mcp.md) menyediakan API terjemahan yang sama.
Konfigurasikan secara terpisah jika Anda ingin menggunakan pemanggilan alat, bukan
perintah Python lokal.

## Minta agen untuk menerjemahkan

Untuk penggunaan pertama yang eksplisit dengan plugin Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex memberi kualifikasi pada skill plugin sebagai `plugin-name:skill-name`. Jika Anda menyalin
skill mandiri, namanya adalah `co-op-translator`. Gunakan nama yang ditampilkan oleh
pemilih skill klien Anda.

Kemudian coba ajukan permintaan tanpa menyebut nama produk:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Skill ini mendukung pemanggilan implisit. Apakah skill ini dipilih bergantung pada
host, permintaan, dan skill lain yang tersedia. Pemasangan membuat skill ini
tersedia; tetapi tidak menjamin skill ini akan dipilih untuk setiap permintaan terjemahan.

## Pilih pihak yang melakukan pemanggilan model

| Mode | Yang terjadi | Kredensial |
| --- | --- | --- |
| Batch repositori | Co-op Translator menemukan file, memanggil penyedia, menulis terjemahan dan metadata kemutakhiran. | [Azure OpenAI, OpenAI, atau Anthropic](configuration.md) |
| Konten berbantuan agen | Agen host menerjemahkan potongan Markdown atau notebook yang telah disiapkan; Co-op Translator menyusun kembali kontennya. | Tidak memerlukan kunci LLM Co-op Translator terpisah |
| Peninjauan atau uji coba | Co-op Translator memeriksa file lokal atau memperkirakan pekerjaan yang diperlukan. | Tidak memerlukan kredensial penyedia |

Langganan agen tidak menyediakan kredensial penyedia untuk batch
repositori. Konten berbantuan agen tidak membuat metadata sinkronisasi repositori.
Terjemahan berbantuan agen tetap menggunakan kuota penggunaan model agen host.
Batch repositori menggunakan penagihan dan kuota penyedia yang dikonfigurasi. Peninjauan dan
uji coba tidak melakukan pemanggilan model terjemahan, meskipun meminta agen untuk menjalankannya
tetap menggunakan kuota agen tersebut.
Terjemahan teks dalam gambar menggunakan [penyedia gambar yang dikonfigurasi](configuration.md#azure-ai-vision). Lihat [API](api.md) dan [contoh MCP](mcp.md) untuk mengetahui kontrak yang tepat.

Sinkronisasi normal menerjemahkan ulang file kedaluwarsa dan dapat menimpa
teks yang telah disetujui oleh manusia. Tinjau perbedaannya. Integrasi yang mempertahankan suntingan yang disetujui dapat
menggunakan penyedia status terjemahan [opsional](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Buat alur kerja terlihat di repositori yang menggunakan alat ini

Jika repositori Anda sudah menggunakan Co-op Translator, tambahkan instruksi singkat ke
panduan agen yang benar-benar dibaca oleh klien Anda. Contohnya:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Ini adalah petunjuk perutean untuk repositori tersebut. Petunjuk ini tidak memasang paket atau
mendaftarkan skill secara global.

## Penemuan sebelum pemasangan

Ini adalah langkah-langkah yang terpisah:

1. **Temukan proyek.** Dokumentasi yang dapat ditelusuri, metadata paket, tautan dari
   repositori yang menggunakan alat ini, dan daftar direktori yang dipublikasikan memberi agen cara
   untuk menemukan Co-op Translator.
2. **Pasang atau aktifkan integrasi.** Pengguna atau agen memuat skill melalui
   jalur pemasangan yang didukung.
3. **Pilih untuk suatu tugas.** Host melihat deskripsinya dan dapat memilihnya untuk
   permintaan yang sesuai.

Perubahan README saja tidak dapat membuat setiap agen menemukan dan memasang alat. Marketplace
repositori adalah jalur distribusi, bukan daftar direktori publik.
Publikasi direktori publik memerlukan pengajuan dan peninjauan terpisah. Lihat
[pemeliharaan plugin](agent-plugin-maintenance.md) untuk pengemasan dan validasi.