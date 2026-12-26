# Gunakan Co-op Translator dengan ejen AI

Terjemahkan dokumentasi repositori, kemudian pastikan ia sentiasa terkini apabila sumber berubah.
Kemahiran Co-op Translator memberikan ejen langkah-langkah untuk memeriksa skop, melihat pratonton
kerja, menterjemah dan menyemak hasilnya.

## Bila hendak menggunakannya

| Permintaan | Gunakan Co-op Translator? |
| --- | --- |
| Terjemahkan pelajaran Markdown yang dipautkan ke dalam beberapa bahasa | Ya: kekalkan susun atur repositori dan semak hasilnya. |
| Kemas kini terjemahan sedia ada selepas cantuman | Ya: kesan fail yang tiada atau sudah lapuk, dan langkau terjemahan yang tidak berubah. |
| Terjemahkan buku nota sambil mengekalkan sel kod dan output | Ya: gunakan API kandungan berbantukan ejen atau penyedia yang dikonfigurasikan. |
| Semak kesegaran terjemahan tanpa membuat panggilan model | Ya: jalankan semakan deterministik. |
| Terjemahkan satu ayat pendek dalam sembang | Biasanya tiada alat diperlukan. |
| Lokalkan rentetan UI aplikasi dalam berkas sumber | Gunakan aliran kerja untuk format sumber tersebut. |

Tiada ambang tetap untuk saiz dokumen. Petunjuk yang berguna ialah beberapa
fail atau bahasa, pautan dan kod yang perlu dikekalkan semasa terjemahan, serta
kemas kini berulang. Repositori kecil juga boleh mendapat manfaat daripada penyegerakan.

## Pasang kemahiran

Pakej ini terdapat dalam
[`plugins/co-op-translator`](https://github.com/Azure/co-op-translator/tree/main/plugins/co-op-translator).
Ia mengandungi manifes pemalam mudah alih dan satu kemahiran. Ia memerlukan ejen dengan
akses kepada fail dan arahan setempat. Ia tidak menyertakan Python, kelayakan model atau
pelayan MCP.

### Pemalam Codex

Daripada salinan kerja yang mengandungi pemalam, daftarkan pasaran dan pasangkannya:

```bash
codex plugin marketplace add .
codex plugin add co-op-translator@co-op-translator
codex plugin list --marketplace co-op-translator --json
```

Setelah pakej tersedia pada cawangan lalai huluan, pemasangan jauh
boleh menggunakan:

```bash
codex plugin marketplace add Azure/co-op-translator --sparse .agents/plugins --sparse plugins/co-op-translator
codex plugin add co-op-translator@co-op-translator
```

Laluan sparse mengehadkan salinan kerja kepada fail pasaran dan pemalam. Tambahkan
`--ref <branch-or-tag>` apabila menguji pakej sebelum ia mencapai cawangan lalai
tersebut.

Buka sesi ejen baharu selepas pemasangan. Dalam klien desktop yang disokong,
pasaran repositori juga memaparkan pemalam dalam pelayar pemalam.
Jika perubahan tidak muncul, muat semula klien seperti yang diterangkan dalam dokumentasi pemalamnya.

### Klien lain yang menyokong Agent Skills

Salin keseluruhan `plugins/co-op-translator/skills/co-op-translator` direktori
ke lokasi kemahiran yang disokong oleh klien anda. Kekalkan `references/` bersama
`SKILL.md`. Gunakan arahan pemasangan klien tersebut; meletakkan kemahiran
di suatu tempat dalam repositori tidak menjamin bahawa klien akan memuatkannya.

Bagi klien yang menggunakan MCP, [pelayan MCP](mcp.md) sedia ada menyediakan
API terjemahan yang sama. Konfigurasikannya secara berasingan jika anda mahu panggilan alat dan bukannya
arahan Python setempat.

## Minta ejen menterjemah

Untuk penggunaan pertama yang jelas dengan pemalam Codex:

```text
Use $co-op-translator:co-op-translator to translate this repository's Markdown
docs into Korean and Japanese. Preview the work, run the translation, and check
the results.
```

Codex melayakkan kemahiran pemalam sebagai `plugin-name:skill-name`. Jika anda menyalin
kemahiran kendiri itu, namanya ialah `co-op-translator`. Gunakan nama yang dipaparkan oleh
pemilih kemahiran klien anda.

Kemudian cuba permintaan tanpa nama produk:

```text
The English docs changed after the merge. Sync the existing Korean and Japanese
translations and show any remaining issues.
```

Kemahiran ini membenarkan pemanggilan tersirat. Sama ada kemahiran ini dipilih bergantung pada
hos, permintaan dan kemahiran lain yang tersedia. Pemasangan menjadikan kemahiran ini
tersedia; namun, ia tidak menjamin pemilihan bagi setiap permintaan terjemahan.

## Pilih pihak yang membuat panggilan model

| Mod | Perkara yang berlaku | Kelayakan |
| --- | --- | --- |
| Kelompok repositori | Co-op Translator menemui fail, memanggil penyedia, menulis terjemahan dan metadata kesegaran. | [Azure OpenAI, OpenAI atau Anthropic](configuration.md) |
| Kandungan berbantukan ejen | Ejen hos menterjemah cebisan Markdown atau buku nota yang disediakan; Co-op Translator membina semula kandungan tersebut. | Tiada kunci LLM Co-op Translator yang berasingan |
| Semakan atau larian kering | Co-op Translator menyemak fail setempat atau menganggarkan kerja yang perlu dilakukan. | Tiada kelayakan penyedia |

Langganan ejen tidak membekalkan kelayakan penyedia untuk kelompok
repositori. Kandungan berbantukan ejen tidak menghasilkan metadata penyegerakan repositori.
Terjemahan berbantukan ejen tetap menggunakan kuota penggunaan model ejen hos.
Kelompok repositori menggunakan pengebilan dan kuota penyedia yang dikonfigurasikan. Semakan dan
larian kering tidak membuat panggilan model terjemahan, walaupun meminta ejen menjalankannya
tetap menggunakan kuota ejen tersebut.
Terjemahan teks imej menggunakan [penyedia imej yang dikonfigurasikan](configuration.md#azure-ai-vision). Lihat [API](api.md) dan [contoh MCP](mcp.md) untuk kontrak yang tepat.

Penyegerakan biasa menterjemah semula fail lapuk dan boleh menimpa
teks yang telah diterima hasil suntingan manusia. Semak perbezaannya. Integrasi yang mengekalkan suntingan yang diterima boleh
menggunakan penyedia keadaan terjemahan pilihan [yang tersedia](api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

## Jadikan aliran kerja kelihatan dalam repositori yang menggunakannya

Jika repositori anda sudah menggunakan Co-op Translator, tambahkan arahan ringkas pada
panduan ejen yang benar-benar dibaca oleh klien anda. Contohnya:

```text
For repository documentation translation or synchronization, use the
co-op-translator skill when available. Keep our existing source root, language
selection, and output layout. Preview the work, run the authorized translation,
then review freshness and run our documentation checks.
```

Ini ialah petunjuk penghalaan untuk repositori tersebut. Ia tidak memasang pakej atau
mendaftarkan kemahiran secara global.

## Penemuan sebelum pemasangan

Ini ialah langkah-langkah yang berasingan:

1. **Cari projek.** Dokumentasi yang boleh dicari, metadata pakej, pautan daripada
   repositori yang menggunakannya dan penyenaraian direktori yang diterbitkan memberi ejen cara
   untuk menemukan Co-op Translator.
2. **Pasang atau dayakan integrasi.** Pengguna atau ejen memuatkan kemahiran melalui
   laluan pemasangan yang disokong.
3. **Pilihnya untuk sesuatu tugas.** Hos melihat keterangannya dan boleh memilihnya untuk
   permintaan yang sepadan.

Perubahan README sahaja tidak dapat membuat setiap ejen menemui dan memasang alat. Pasaran
repositori ialah laluan pengedaran, bukannya penyenaraian direktori awam.
Penerbitan direktori awam memerlukan penyerahan dan semakan yang berasingan. Lihat
[penyelenggaraan pemalam](agent-plugin-maintenance.md) untuk pembungkusan dan pengesahan.