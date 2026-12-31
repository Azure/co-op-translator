# Co-op Translator

Jaga agar dokumentasi GitHub multibahasa tetap mutakhir seiring berkembangnya sumber Anda.

Co-op Translator mendeteksi perubahan pada konten sumber, memperbarui terjemahan yang kedaluwarsa, serta mempertahankan tautan dan struktur Markdown, notebook Jupyter, dan gambar.

**Menggunakan agen AI?** Instal [skill Co-op Translator](./docs/agents.md) untuk menerjemahkan dokumentasi repositori, menyinkronkan file yang berubah, dan meninjau hasilnya. Gunakan alur ini saat Anda memerlukan proses berulang untuk menangani beberapa bahasa, dokumen bertautan, atau pembaruan rutin.

Terjemahkan Markdown dan notebook dengan **Azure OpenAI, OpenAI, atau Anthropic**. Terjemahan gambar secara default menggunakan **GPT-6.1 Terra di Azure OpenAI**. Layanan ini membaca dan menerjemahkan teks dalam satu permintaan, lalu perender yang ada menempatkan teks tersebut pada gambar aslinya. [Konfigurasikan Terra atau pilih Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Jika kredensial Document Intelligence telah dikonfigurasikan, respons gambar Azure OpenAI yang tidak valid akan dicoba ulang untuk gambar dan bahasa tersebut dengan OCR dan penerjemahan teks terpisah.

> [!WARNING]
> **Memutakhirkan dari 0.24.x** — Jika tidak ada penyedia gambar yang dipilih, proses gambar kini mengirimkan gambar lengkap ke Azure OpenAI. Konfigurasikan deployment Terra Anda sebelum memutakhirkan, atau atur `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` untuk menggunakan OCR terpisah. Untuk sementara menggunakan penyedia sebelumnya, atur `azure_computer_vision` secara eksplisit. Microsoft akan [menghentikan Image Analysis 4.0 pada 25 September 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Proses yang hanya menggunakan teks tidak terpengaruh.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Paket Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontainer: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lisensi: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Unduhan bulanan](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Mulai](#get-started)** · **[Lihat repositori nyata](#see-co-op-translator-in-real-repositories)** · **[Baca dokumentasi](https://azure.github.io/co-op-translator/)**

## Lihat hasilnya, lalu coba sendiri

Lihat penggunaan Co-op Translator di **AI Agents for Beginners**: bagian README yang sama dalam bahasa Inggris dan Korea.

| Bahasa Inggris | Bahasa Korea |
| --- | --- |
| [![README bahasa Inggris: Memulai](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README bahasa Korea: Memulai](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Sumber bahasa Inggris](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Terjemahan bahasa Korea](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Coba contoh penerjemahan sederhana](./docs/first-translation.md)**: pratinjau dua file Markdown tanpa kredensial, terjemahkan keduanya, edit sumbernya, lalu periksa perbedaan terjemahan dan hasil peninjauan.

CLI memperbarui file yang berubah dan melewati terjemahan yang tidak berubah.

**Mengedit terjemahan secara manual?** Saat sumber berubah, alur kerja CLI dan Actions default menerjemahkan ulang seluruh file yang terdampak dan dapat menimpa susunan kata Anda. Tinjau setiap pembaruan sebelum menggabungkannya. Untuk mempertahankan suntingan manusia yang telah disetujui pada tingkat blok Markdown, diperlukan [penyedia status terjemahan Python API](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integrasi Python dapat memilih [deployment Azure terpisah untuk pemulihan Markdown](./docs/api.md#configure-markdown-recovery-models).

## Mengapa Co-op Translator?

Penerjemahan belum selesai saat model menghasilkan teks. Dokumentasi berskala repositori harus tetap lengkap, mudah dinavigasi, dan tersinkronisasi setiap kali sumber berubah.

| Masalah | Cara Co-op Translator membantu |
| --- | --- |
| Konten sumber terus berubah | Hash sumber dan metadata khusus bahasa mengidentifikasi file yang kedaluwarsa dan melewati terjemahan yang tidak berubah. |
| Dokumen panjang tidak dapat ditangani dengan baik dalam satu respons model | Markdown dipecah menjadi beberapa bagian yang mudah dikelola, dengan percobaan ulang dan pemecahan ulang untuk bagian yang gagal. |
| Model dapat mengubah struktur atau tujuan tautan Markdown | Pemeriksaan struktur dan perlindungan berbasis parser mempertahankan URL, kode, dan struktur Markdown. |
| Tautan harus mengikuti pohon repositori yang diterjemahkan | Tautan relatif untuk Markdown, notebook, gambar, dan file README ditulis ulang agar sesuai dengan `translations/<lang>/...`. |
| Repositori berisi lebih dari sekadar prosa | Satu alur kerja dapat menangani Markdown, notebook Jupyter, teks dalam gambar, dan peninjauan tingkat repositori. |

## Lihat penggunaan Co-op Translator di repositori nyata

Co-op Translator telah digunakan di repositori pembelajaran sumber terbuka Microsoft yang menggabungkan pelajaran, contoh kode, tautan, notebook, dan aset pendukung.

| Repositori | Terjemahan |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Jelajahi terjemahan](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Jelajahi terjemahan](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Jelajahi terjemahan](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Jelajahi repositori pembelajaran multibahasa Microsoft lainnya</summary>

- [LangChain4j for Beginners](https://github.com/microsoft/LangChain4j-for-Beginners)
- [AZD for Beginners](https://github.com/microsoft/AZD-for-beginners)
- [Edge AI for Beginners](https://github.com/microsoft/edgeai-for-beginners)
- [Building AI Agents from Zero to Production](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)
- [MCP Server and PostgreSQL Sample - Retail Sales Analysis](https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail)
- [Generative AI for Beginners using .NET](https://github.com/microsoft/Generative-AI-for-beginners-dotnet)
- [Generative AI for Beginners using Java](https://github.com/microsoft/generative-ai-for-beginners-java)
- [ML for Beginners](https://aka.ms/ml-beginners)
- [Data Science for Beginners](https://aka.ms/datascience-beginners)
- [AI for Beginners](https://aka.ms/ai-beginners)
- [Cybersecurity for Beginners](https://github.com/microsoft/Security-101)
- [Web Dev for Beginners](https://aka.ms/webdev-beginners)
- [IoT for Beginners](https://aka.ms/iot-beginners)
- [PhiCookBook](https://github.com/microsoft/PhiCookBook)

</details>

## Mulai

Instal Co-op Translator dan pratinjau hasilnya tanpa mengonfigurasikan kredensial penyedia:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurasikan [kredensial Azure OpenAI, OpenAI, atau Anthropic](./docs/configuration.md), lalu jalankan penerjemahan dan peninjauan deterministik:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Untuk proses pertama, mulai dengan [Pilih alur kerja Anda](./docs/workflows.md). Bandingkan penerjemahan lokal, otomatisasi Python, GitHub Actions, kontainer, serta integrasi agen atau editor.

Untuk situs dokumentasi dengan folder terjemahan khusus, gunakan
`translate -r docs --translations-dir i18n -l "ko" -md` untuk menulis ke
`docs/i18n/ko/`. Lihat [referensi CLI](./docs/cli.md#common-examples) untuk aturan jalur.

Untuk kumpulan teks yang lebih besar, gunakan `translate -l "ko ja" -md --concurrency 4` untuk memproses hingga empat terjemahan file/bahasa sekaligus. Nilai defaultnya adalah satu. Lihat [konkurensi teks](./docs/cli.md#text-concurrency) untuk cakupan dan penggunaan.

Ingin membuat pull request terjemahan terlebih dahulu? Ikuti [Pull request terjemahan README pertama Anda](./docs/github-actions.md#your-first-readme-translation-pr): pilih satu bahasa, pratinjau hasilnya, lalu buat dan tinjau terjemahan README sebelum menggabungkannya. Tidak perlu menyiapkan layanan gambar.

## Cara kerjanya

1. **Rencanakan:** pindai repositori, normalkan kode bahasa, dan identifikasi konten sumber yang baru atau kedaluwarsa.
2. **Terjemahkan:** proses Markdown, sel notebook, dan teks gambar menggunakan penyedia yang dikonfigurasikan. Agen host MCP dapat menerjemahkan bagian Markdown dan notebook.
3. **Pertahankan struktur:** lindungi kode dan tujuan URL, lalu tulis ulang jalur relatif agar sesuai dengan pohon repositori yang diterjemahkan.
4. **Lacak dan tinjau:** simpan metadata khusus bahasa agar proses berikutnya dapat melewati file yang tidak berubah dan melaporkan terjemahan yang hilang, kedaluwarsa, atau tidak lengkap secara struktural.

Konten yang diterjemahkan tetap berada di repositori, sehingga dapat ditinjau, diberi versi, dan diperbarui bersama sumbernya.

File sumber dan sel notebook kini menggunakan SHA-256. Saat pemutakhiran, metadata MD5 lama akan menandai terjemahan sebagai kedaluwarsa satu kali. Pratinjau file yang terdampak dengan `translate -l "ko" -md --dry-run` sebelum menjalankan batch penerjemahan berbayar.

Metadata khusus bahasa melacak kemutakhiran terjemahan; baca selengkapnya tentang [mengelola terjemahan sebagai artefak perangkat lunak berversi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Pilih antarmuka Anda

| Antarmuka | Cocok untuk | Panduan |
| --- | --- | --- |
| CLI | Pekerjaan dan skrip repositori lokal | [Referensi CLI](./docs/cli.md) |
| Python API | Aplikasi dan otomatisasi khusus | [Python API](./docs/api.md) |
| Server MCP | Alur kerja agen dan editor, termasuk penerjemahan bagian Markdown dan notebook oleh agen host | [Server MCP](./docs/mcp.md) |
| GitHub Actions | Penerjemahan repositori di CI | [GitHub Actions](./docs/github-actions.md) |
| Kontainer | Proses CLI yang terisolasi atau dapat diulang | [Proses cepat](#container) |

### Kontainer

Proses cepat kontainer dengan Bash atau Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Proses cepat kontainer dengan PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Ditampilkan oleh Microsoft

- **Seri The Future of AI dari Microsoft:** [Membuka Kolaborasi Global dengan Co-op Translator: Mengotomatiskan Penerjemahan Markdown dan Gambar menggunakan Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Baca di Microsoft:** [Membuka Aksesibilitas Multibahasa dengan Co-op Translator: Studi Kasus Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Menguasai Berbagai Bahasa: Jelajahi Co-op Translator dengan Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Baca di Microsoft: Co-op Translator dan Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Studi kasus dan pembahasan mendalam tentang rekayasa

### Studi kasus

- [Mengotomatiskan Penerjemahan Markdown dan Gambar dengan Co-op Translator: Studi Kasus Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Menerjemahkan Kurikulum AI dan ML for Beginners dalam Waktu Kurang dari Sehari](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Pembahasan mendalam tentang rekayasa

- [Meninjau Ulang Penerjemahan Dokumentasi: Memperlakukan Terjemahan sebagai Aset Perangkat Lunak Berversi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Memperbaiki Markdown yang Rusak dalam Penerjemahan AI: Memperkuat Alur Produksi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentasi

- [Situs dokumentasi](https://azure.github.io/co-op-translator/)
- [Pilih alur kerja Anda](./docs/workflows.md)
- [Konfigurasi](./docs/configuration.md)
- [Penyiapan Azure AI](./docs/azure-ai-setup.md)
- [Referensi CLI](./docs/cli.md)
- [Python API](./docs/api.md)
- [Server MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Templat bahasa README](./docs/readme-languages-template.md)
- [Bahasa yang didukung](./docs/supported-languages.md)
- [Pemecahan masalah](./docs/troubleshooting.md)

### Panduan khusus Microsoft

> [!NOTE]
> Khusus bagi para pengelola repositori Microsoft “For Beginners”.

- [Memperbarui daftar “kursus lainnya”](./docs/microsoft-beginners.md)

## Bahasa yang didukung dan kloning

Co-op Translator mendukung lebih dari 50 kode bahasa dan lokal. Buka bagian ini untuk menjelajahi file README yang telah diterjemahkan dan melihat cara mengkloning repositori tanpa aset terjemahan.

<details>
<summary>Lihat bahasa yang didukung dan petunjuk sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Myanmar (Myanmar)](../my/README.md) | [Tionghoa (Sederhana)](../zh-CN/README.md) | [Tionghoa (Tradisional, Hong Kong)](../zh-HK/README.md) | [Tionghoa (Tradisional, Makau)](../zh-MO/README.md) | [Tionghoa (Tradisional, Taiwan)](../zh-TW/README.md) | [Kroasia](../hr/README.md) | [Ceko](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finlandia](../fi/README.md) | [Prancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungaria](../hu/README.md) | [Indonesia](./README.md) | [Italia](../it/README.md) | [Jepang](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lituania](../lt/README.md) | [Melayu](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norwegia](../no/README.md) | [Persia (Farsi)](../fa/README.md) | [Polandia](../pl/README.md) | [Portugis (Brasil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Sirilik)](../sr/README.md) | [Slowakia](../sk/README.md) | [Slovenia](../sl/README.md) | [Spanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedia](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih suka mengklon secara lokal?**
>
> Repositori ini mencakup terjemahan dalam lebih dari 50 bahasa sehingga ukuran unduhannya jauh lebih besar. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/Azure/co-op-translator.git
> cd co-op-translator
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dengan demikian, Anda mendapatkan semua yang diperlukan untuk menyelesaikan kursus dengan unduhan yang jauh lebih cepat.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Berkontribusi

Menguasai suatu bahasa dan melihat masalah dalam terjemahan? [Buat kontribusi pertama Anda tanpa menulis kode](./CONTRIBUTING.md#your-first-contribution-no-coding-required) dengan membagikan contoh atau meninjau usulan koreksi.

Lihat [CONTRIBUTING.md](./CONTRIBUTING.md) untuk panduan penyiapan pengembangan, konvensi penulisan kode, dan pull request.

[![kontributor co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Kode Etik

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/).
Untuk informasi selengkapnya, lihat [FAQ Kode Etik](https://opensource.microsoft.com/codeofconduct/faq/) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika memiliki pertanyaan atau komentar tambahan.

## AI yang Bertanggung Jawab

Microsoft berkomitmen untuk membantu pelanggan menggunakan produk AI kami secara bertanggung jawab, membagikan pembelajaran kami, dan membangun kemitraan yang dilandasi kepercayaan melalui alat seperti Catatan Transparansi dan Penilaian Dampak. Banyak sumber daya ini dapat ditemukan di [https://aka.ms/RAI](https://aka.ms/RAI).
Pendekatan Microsoft terhadap AI yang bertanggung jawab berlandaskan prinsip AI kami: keadilan, keandalan dan keamanan, privasi dan keselamatan, inklusivitas, transparansi, serta akuntabilitas.

Model bahasa alami, gambar, dan ucapan berskala besar—seperti yang digunakan dalam contoh ini—berpotensi berperilaku tidak adil, tidak andal, atau menyinggung, sehingga dapat menimbulkan dampak buruk. Silakan lihat [Catatan transparansi layanan Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) untuk memahami risiko dan keterbatasannya.

Pendekatan yang disarankan untuk mengurangi risiko ini adalah menyertakan sistem keselamatan dalam arsitektur Anda yang dapat mendeteksi dan mencegah perilaku berbahaya. [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview) menyediakan lapisan perlindungan independen yang mampu mendeteksi konten berbahaya yang dibuat pengguna maupun AI dalam aplikasi dan layanan. Azure AI Content Safety mencakup API teks dan gambar yang memungkinkan Anda mendeteksi materi berbahaya. Kami juga menyediakan Content Safety Studio interaktif yang memungkinkan Anda melihat, menjelajahi, dan mencoba kode contoh untuk mendeteksi konten berbahaya dalam berbagai modalitas. Dokumentasi [mulai cepat](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) berikut memandu Anda mengirim permintaan ke layanan.

Aspek lain yang perlu dipertimbangkan adalah kinerja aplikasi secara keseluruhan. Pada aplikasi multimodal dan multimodel, kinerja berarti sistem bekerja sesuai harapan Anda dan pengguna, termasuk tidak menghasilkan keluaran yang berbahaya. Penting untuk menilai kinerja aplikasi Anda secara keseluruhan menggunakan metrik [kualitas generasi, risiko, dan keselamatan](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Anda dapat mengevaluasi aplikasi AI di lingkungan pengembangan menggunakan [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Dengan menggunakan set data pengujian atau target, keluaran aplikasi AI generatif Anda diukur secara kuantitatif menggunakan evaluator bawaan atau evaluator khusus pilihan Anda. Untuk mulai menggunakan SDK prompt flow guna mengevaluasi sistem, ikuti [panduan mulai cepat](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Setelah menjalankan evaluasi, Anda dapat [memvisualisasikan hasilnya di Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Merek dagang

Proyek ini mungkin memuat merek dagang atau logo untuk proyek, produk, atau layanan. Penggunaan merek dagang atau logo Microsoft yang diizinkan
tunduk pada dan harus mematuhi
[Panduan Merek Dagang & Merek Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Penggunaan merek dagang atau logo Microsoft dalam versi proyek ini yang telah dimodifikasi tidak boleh menimbulkan kebingungan atau menyiratkan adanya dukungan dari Microsoft.
Setiap penggunaan merek dagang atau logo pihak ketiga tunduk pada kebijakan pihak ketiga tersebut.

## Mendapatkan bantuan

Untuk masalah terkait proyek, buat [issue GitHub](https://github.com/Azure/co-op-translator/issues). Untuk pertanyaan tentang pembuatan aplikasi AI, gunakan kanal komunitas Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum Pengembang Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)