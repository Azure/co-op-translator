# Co-op Translator

Pastikan dokumentasi GitHub berbilang bahasa sentiasa terkini apabila sumber anda berubah.

Co-op Translator mengesan kandungan sumber yang berubah, mengemas kini terjemahan yang lapuk dan mengekalkan pautan serta struktur Markdown, buku nota Jupyter dan imej.

**Menggunakan ejen AI?** Pasang [kemahiran Co-op Translator](./docs/agents.md) untuk menterjemah dokumentasi repositori, menyegerakkan fail yang berubah dan menyemak hasilnya. Gunakannya apabila berbilang bahasa, dokumen berpaut atau kemas kini berulang memerlukan aliran kerja yang boleh diulang.

Terjemahkan Markdown dan buku nota dengan **Azure OpenAI, OpenAI atau Anthropic**. Terjemahan imej secara lalai menggunakan **GPT-6.1 Terra pada Azure OpenAI**. Ia membaca dan menterjemahkan teks dalam satu permintaan, kemudian pemapar sedia ada meletakkannya pada imej asal. [Konfigurasikan Terra atau pilih Document Intelligence Read](docs/azure-ai-setup.md#migrate-from-azure-vision-image-analysis).

Dengan kelayakan Document Intelligence yang dikonfigurasikan, respons imej Azure OpenAI yang tidak sah akan dicuba semula untuk imej dan bahasa tersebut menggunakan OCR dan terjemahan teks secara berasingan.

> [!WARNING]
> **Menaik taraf daripada 0.24.x** — Jika tiada penyedia imej dipilih, kerja imej kini menghantar imej penuh kepada Azure OpenAI. Konfigurasikan penggunaan Terra anda sebelum menaik taraf, atau tetapkan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence` untuk OCR berasingan. Untuk mengekalkan penyedia terdahulu buat sementara waktu, tetapkan `azure_computer_vision` secara eksplisit. Microsoft akan [menamatkan Image Analysis 4.0 pada 25 September 2028](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options). Kerja teks sahaja tidak terjejas.

![Python 3.11–3.14](https://img.shields.io/badge/python-3.11--3.14-blue)
[![Pakej Python](https://img.shields.io/pypi/v/co-op-translator?color=4BA3FF)](https://pypi.org/project/co-op-translator/)
[![Kontena: GHCR](https://img.shields.io/badge/Container-GHCR-2496ED?logo=docker&logoColor=fff)](https://github.com/azure/co-op-translator/pkgs/container/co-op-translator)
[![Lesen: MIT](https://img.shields.io/github/license/azure/co-op-translator?color=4BA3FF)](https://github.com/azure/co-op-translator/blob/main/LICENSE)
[![Muat turun bulanan](https://static.pepy.tech/badge/co-op-translator/month)](https://pepy.tech/project/co-op-translator)

**[Mulakan](#get-started)** · **[Lihat repositori sebenar](#see-co-op-translator-in-real-repositories)** · **[Baca dokumentasi](https://azure.github.io/co-op-translator/)**

## Lihat hasilnya, kemudian cuba

Lihat Co-op Translator digunakan dalam **AI Agents for Beginners**: bahagian README yang sama dalam bahasa Inggeris dan Korea.

| Bahasa Inggeris | Bahasa Korea |
| --- | --- |
| [![README Bahasa Inggeris: Bermula](../../docs/assets/demo/ai-agents-english.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) | [![README Bahasa Korea: Bermula](../../docs/assets/demo/ai-agents-korean.jpg)](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0) |

[Sumber bahasa Inggeris](https://github.com/microsoft/ai-agents-for-beginners/blob/main/README.md#-getting-started) · [Terjemahan bahasa Korea](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/ko/README.md#-%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0)

**[Cuba contoh terjemahan ringkas](./docs/first-translation.md)**: pratonton dua fail Markdown tanpa kelayakan, terjemahkannya, edit sumber dan periksa perbezaan terjemahan serta hasil semakan.

CLI mengemas kini fail yang berubah dan melangkau terjemahan yang tidak berubah.

**Mengedit terjemahan secara manual?** Apabila sumber berubah, CLI dan aliran kerja Actions lalai akan menterjemah semula keseluruhan fail yang terjejas dan mungkin menimpa ayat anda. Semak setiap kemas kini sebelum menggabungkannya. Untuk mengekalkan suntingan manusia yang telah diterima pada peringkat blok Markdown, gunakan pilihan [penyedia keadaan terjemahan API Python](./docs/api.md#preserve-accepted-human-edits-with-a-translation-state-provider).

Integrasi Python boleh memilih penyedia berasingan [penggunaan Azure untuk pemulihan Markdown](./docs/api.md#configure-markdown-recovery-models).

## Mengapa Co-op Translator?

Terjemahan belum selesai apabila model memulangkan teks. Dokumentasi pada skala repositori perlu kekal lengkap, mudah dilayari dan disegerakkan selepas setiap perubahan sumber.

| Masalah | Cara Co-op Translator membantu |
| --- | --- |
| Kandungan sumber sentiasa berubah | Hash sumber dan metadata khusus bahasa mengenal pasti fail yang lapuk serta melangkau terjemahan yang tidak berubah. |
| Dokumen panjang tidak muat dalam satu respons model yang boleh diharap | Markdown dibahagikan kepada cebisan yang mudah diurus, dengan percubaan semula dan pembahagian semula untuk bahagian yang gagal. |
| Model boleh mengubah struktur atau destinasi Markdown | Pemeriksaan struktur dan perlindungan berasaskan penghurai mengekalkan URL Markdown, kod dan struktur Markdown. |
| Pautan perlu mengikut pepohon repositori yang diterjemahkan | Pautan relatif untuk Markdown, buku nota, imej dan fail README ditulis semula untuk `translations/<lang>/...`. |
| Repositori mengandungi lebih daripada prosa | Satu aliran kerja boleh mengendalikan Markdown, buku nota Jupyter, teks imej dan semakan peringkat repositori. |

## Lihat Co-op Translator digunakan dalam repositori sebenar

Co-op Translator telah digunakan dalam repositori pembelajaran sumber terbuka Microsoft yang menggabungkan pelajaran, sampel kod, pautan, buku nota dan aset sokongan.

| Repositori | Terjemahan |
| --- | --- |
| [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) | [Lihat terjemahan](https://github.com/microsoft/ai-agents-for-beginners/tree/main/translations) |
| [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | [Lihat terjemahan](https://github.com/microsoft/generative-ai-for-beginners/tree/main/translations) |
| [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) | [Lihat terjemahan](https://github.com/microsoft/mcp-for-beginners/tree/main/translations) |

<details>
<summary>Terokai lebih banyak repositori pembelajaran Microsoft berbilang bahasa</summary>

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

## Mulakan

Pasang Co-op Translator dan pratonton kerja tanpa mengkonfigurasikan kelayakan penyedia:

```bash
pip install co-op-translator
translate -l "ko" -md --dry-run
```

Konfigurasikan [kelayakan Azure OpenAI, OpenAI atau Anthropic](./docs/configuration.md), kemudian jalankan terjemahan dan semakan deterministik:

```bash
translate -l "ko" -md
co-op-review -l "ko"
```

Untuk pelaksanaan pertama, mulakan dengan [Pilih aliran kerja anda](./docs/workflows.md). Ia membandingkan terjemahan setempat, automasi Python, GitHub Actions, kontena dan integrasi ejen atau editor.

Untuk laman dokumentasi dengan folder terjemahan tersuai, gunakan
`translate -r docs --translations-dir i18n -l "ko" -md` untuk menulis ke
`docs/i18n/ko/`. Lihat [rujukan CLI](./docs/cli.md#common-examples) untuk peraturan laluan.

Untuk kelompok teks yang lebih besar, gunakan `translate -l "ko ja" -md --concurrency 4` untuk memproses sehingga empat terjemahan fail/bahasa serentak. Nilai lalai ialah satu. Lihat [keserentakan teks](./docs/cli.md#text-concurrency) untuk skop dan penggunaan.

Mahukan permintaan tarik terjemahan terlebih dahulu? Ikuti [PR terjemahan README pertama anda](./docs/github-actions.md#your-first-readme-translation-pr): pilih satu bahasa, pratonton kerja, kemudian jana dan semak terjemahan README sebelum menggabungkannya. Persediaan perkhidmatan imej tidak diperlukan.

## Cara ia berfungsi

1. **Rancang:** imbas repositori, normalkan kod bahasa dan kenal pasti kandungan sumber baharu atau lapuk.
2. **Terjemahkan:** proses Markdown, sel buku nota dan teks imej menggunakan penyedia yang dikonfigurasikan. Ejen hos MCP boleh menterjemah cebisan Markdown dan buku nota.
3. **Kekalkan struktur:** lindungi kod dan destinasi URL, kemudian tulis semula laluan relatif untuk pepohon repositori yang diterjemahkan.
4. **Jejak dan semak:** simpan metadata khusus bahasa supaya pelaksanaan seterusnya boleh melangkau fail yang tidak berubah dan melaporkan terjemahan yang tiada, lapuk atau tidak lengkap dari segi struktur.

Kandungan yang diterjemahkan kekal dalam repositori, tempat kandungan itu boleh disemak, diberikan versi dan dikemas kini bersama sumber.

Fail sumber dan sel buku nota kini menggunakan SHA-256. Selepas naik taraf, metadata MD5 yang lebih lama akan menandakan terjemahan sebagai lapuk sekali. Pratonton fail yang terjejas dengan `translate -l "ko" -md --dry-run` sebelum menjalankan kelompok terjemahan berbayar.

Metadata khusus bahasa menjejaki kesegaran terjemahan; baca lebih lanjut tentang [mengurus terjemahan sebagai artifak perisian berversi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755).

## Pilih antara muka anda

| Antara muka | Paling sesuai untuk | Panduan |
| --- | --- | --- |
| CLI | Kerja dan skrip repositori setempat | [Rujukan CLI](./docs/cli.md) |
| API Python | Aplikasi dan automasi tersuai | [API Python](./docs/api.md) |
| Pelayan MCP | Aliran kerja ejen dan editor, termasuk terjemahan cebisan Markdown dan buku nota oleh ejen hos | [Pelayan MCP](./docs/mcp.md) |
| GitHub Actions | Terjemahan repositori dalam CI | [GitHub Actions](./docs/github-actions.md) |
| Kontena | Pelaksanaan CLI terpencil atau boleh diulang | [Pelaksanaan pantas](#container) |

### Kontena

Pelaksanaan pantas kontena dengan Bash atau Zsh:

```bash
docker run --rm -it --env-file .env -v "${PWD}:/work" ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

Pelaksanaan pantas kontena dengan PowerShell:

```powershell
docker run --rm -it --env-file .env -v ${PWD}:/work ghcr.io/azure/co-op-translator:latest -l "ko" -md
```

## Disorot oleh Microsoft

- **Siri The Future of AI oleh Microsoft:** [Membuka Kerjasama Global dengan Co-op Translator: Mengautomatikkan Terjemahan Markdown dan Imej menggunakan Azure AI Foundry](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/the-future-of-ai-unleashing-the-potential-of-ai-translation/4394200)
- **Diterbitkan di Microsoft:** [Membuka Kebolehcapaian Berbilang Bahasa dengan Co-op Translator: Kajian Kes tentang Phi-3 Cookbook](https://www.youtube.com/watch?v=jX_swfH_KNU)
- **Microsoft Reactor:** [Menguasai Pelbagai Bahasa: Terokai Co-op Translator dengan Azure](https://www.youtube.com/watch?v=boTtKVPBLAc)

[![Diterbitkan di Microsoft: Co-op Translator dan Phi-3 Cookbook](../../imgs/open-ms-thumbnail.jpg)](https://www.youtube.com/watch?v=jX_swfH_KNU)

## Kajian kes dan kupasan mendalam kejuruteraan

### Kajian kes

- [Mengautomatikkan Terjemahan Markdown dan Imej menggunakan Co-op Translator: Kajian Kes Phi-3 Cookbook](https://techcommunity.microsoft.com/blog/educatordeveloperblog/automate-markdown-and-image-translations-using-co-op-translator-phi-3-cookbook-c/4263474)
- [Menterjemah Kurikulum AI dan ML for Beginners dalam Kurang daripada Sehari](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/translating-ai-and-ml-for-beginners-curriculums-in-less-than-a-day/4381854)

### Kupasan mendalam kejuruteraan

- [Memikirkan Semula Terjemahan Dokumentasi: Menganggap Terjemahan sebagai Aset Perisian Berversi](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/rethinking-documentation-translation-treating-translations-as-versioned-software/4491755)
- [Membaiki Markdown yang Rosak dalam Terjemahan AI: Memperkukuh Saluran Pengeluaran](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/fixing-broken-markdown-in-ai-translation-hardening-a-production-pipeline/4511378)

## Dokumentasi

- [Laman dokumentasi](https://azure.github.io/co-op-translator/)
- [Pilih aliran kerja anda](./docs/workflows.md)
- [Konfigurasi](./docs/configuration.md)
- [Persediaan Azure AI](./docs/azure-ai-setup.md)
- [Rujukan CLI](./docs/cli.md)
- [API Python](./docs/api.md)
- [Pelayan MCP](./docs/mcp.md)
- [GitHub Actions](./docs/github-actions.md)
- [Templat bahasa README](./docs/readme-languages-template.md)
- [Bahasa yang disokong](./docs/supported-languages.md)
- [Penyelesaian masalah](./docs/troubleshooting.md)

### Panduan khusus Microsoft

> [!NOTE]
> Khas untuk penyelenggara repositori “For Beginners” Microsoft sahaja.

- [Mengemas kini senarai “kursus lain”](./docs/microsoft-beginners.md)

## Bahasa yang disokong dan pengklonan

Co-op Translator menyokong lebih daripada 50 kod bahasa dan tempat. Luaskan bahagian ini untuk menyemak imbas fail README yang diterjemahkan dan melihat cara mengklon repositori tanpa aset terjemahan.

<details>
<summary>Lihat bahasa yang disokong dan arahan sparse-checkout</summary>

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Bahasa Arab](../ar/README.md) | [Bahasa Bengali](../bn/README.md) | [Bahasa Bulgaria](../bg/README.md) | [Bahasa Burma (Myanmar)](../my/README.md) | [Bahasa Cina (Ringkas)](../zh-CN/README.md) | [Bahasa Cina (Tradisional, Hong Kong)](../zh-HK/README.md) | [Bahasa Cina (Tradisional, Macau)](../zh-MO/README.md) | [Bahasa Cina (Tradisional, Taiwan)](../zh-TW/README.md) | [Bahasa Croatia](../hr/README.md) | [Bahasa Czech](../cs/README.md) | [Bahasa Denmark](../da/README.md) | [Bahasa Belanda](../nl/README.md) | [Bahasa Estonia](../et/README.md) | [Bahasa Finland](../fi/README.md) | [Bahasa Perancis](../fr/README.md) | [Bahasa Jerman](../de/README.md) | [Bahasa Yunani](../el/README.md) | [Bahasa Ibrani](../he/README.md) | [Bahasa Hindi](../hi/README.md) | [Bahasa Hungary](../hu/README.md) | [Bahasa Indonesia](../id/README.md) | [Bahasa Itali](../it/README.md) | [Bahasa Jepun](../ja/README.md) | [Bahasa Kannada](../kn/README.md) | [Bahasa Khmer](../km/README.md) | [Bahasa Korea](../ko/README.md) | [Bahasa Lithuania](../lt/README.md) | [Bahasa Melayu](./README.md) | [Bahasa Malayalam](../ml/README.md) | [Bahasa Marathi](../mr/README.md) | [Bahasa Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Bahasa Norway](../no/README.md) | [Bahasa Parsi (Farsi)](../fa/README.md) | [Bahasa Poland](../pl/README.md) | [Bahasa Portugis (Brazil)](../pt-BR/README.md) | [Bahasa Portugis (Portugal)](../pt-PT/README.md) | [Bahasa Punjabi (Gurmukhi)](../pa/README.md) | [Bahasa Romania](../ro/README.md) | [Bahasa Rusia](../ru/README.md) | [Bahasa Serbia (Sirilik)](../sr/README.md) | [Bahasa Slovak](../sk/README.md) | [Bahasa Slovenia](../sl/README.md) | [Bahasa Sepanyol](../es/README.md) | [Bahasa Swahili](../sw/README.md) | [Bahasa Sweden](../sv/README.md) | [Bahasa Tagalog (Filipina)](../tl/README.md) | [Bahasa Tamil](../ta/README.md) | [Bahasa Telugu](../te/README.md) | [Bahasa Thai](../th/README.md) | [Bahasa Turki](../tr/README.md) | [Bahasa Ukraine](../uk/README.md) | [Bahasa Urdu](../ur/README.md) | [Bahasa Vietnam](../vi/README.md)

> **Lebih suka mengklon secara setempat?**
>
> Repositori ini merangkumi lebih daripada 50 terjemahan bahasa, yang meningkatkan saiz muat turun dengan ketara. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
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
> Ini memberikan anda semua yang diperlukan untuk menamatkan kursus dengan muat turun yang jauh lebih pantas.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

</details>

## Menyumbang

Tahu sesuatu bahasa dan perasan masalah terjemahan? [Buat sumbangan pertama anda tanpa menulis kod](./CONTRIBUTING.md#your-first-contribution-no-coding-required) dengan berkongsi contoh atau menyemak pembetulan yang dicadangkan.

Lihat [CONTRIBUTING.md](./CONTRIBUTING.md) untuk persediaan pembangunan, konvensyen pengekodan dan panduan permintaan tarik.

[![penyumbang co-op-translator](https://contrib.rocks/image?repo=Azure/co-op-translator)](https://github.com/Azure/co-op-translator/graphs/contributors)

## Tata Kelakuan

Projek ini telah menerima pakai [Tata Kelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/).
Untuk maklumat lanjut, lihat [Soalan Lazim Tata Kelakuan](https://opensource.microsoft.com/codeofconduct/faq/) atau hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika anda mempunyai soalan atau komen tambahan.

## AI Bertanggungjawab

Microsoft komited untuk membantu pelanggan kami menggunakan produk AI kami secara bertanggungjawab, berkongsi pembelajaran kami dan membina perkongsian berasaskan kepercayaan melalui alat seperti Nota Ketelusan dan Penilaian Impak. Banyak sumber ini boleh didapati di [https://aka.ms/RAI](https://aka.ms/RAI).
Pendekatan Microsoft terhadap AI yang bertanggungjawab berasaskan prinsip AI kami, iaitu keadilan, kebolehpercayaan dan keselamatan, privasi dan sekuriti, keterangkuman, ketelusan dan akauntabiliti.

Model bahasa semula jadi, imej dan pertuturan berskala besar — seperti yang digunakan dalam contoh ini — berpotensi berkelakuan secara tidak adil, tidak boleh dipercayai atau menyinggung perasaan, lalu menyebabkan kemudaratan. Sila rujuk [Nota ketelusan perkhidmatan Azure OpenAI](https://learn.microsoft.com/legal/cognitive-services/openai/transparency-note?tabs=text) untuk mengetahui risiko dan batasannya.

Pendekatan yang disyorkan untuk mengurangkan risiko ini adalah dengan menyertakan sistem keselamatan dalam seni bina anda yang dapat mengesan dan mencegah tingkah laku berbahaya. [Keselamatan Kandungan Azure AI](https://learn.microsoft.com/azure/ai-services/content-safety/overview) menyediakan lapisan perlindungan bebas yang dapat mengesan kandungan berbahaya yang dijana pengguna dan AI dalam aplikasi serta perkhidmatan. Keselamatan Kandungan Azure AI merangkumi API teks dan imej yang membolehkan anda mengesan bahan berbahaya. Kami juga menyediakan Content Safety Studio interaktif yang membolehkan anda melihat, meneroka dan mencuba kod sampel untuk mengesan kandungan berbahaya merentas pelbagai modaliti. Dokumentasi berikut [panduan mula pantas](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?tabs=visual-studio%2Clinux&pivots=programming-language-rest) membimbing anda membuat permintaan kepada perkhidmatan tersebut.

Aspek lain yang perlu dipertimbangkan ialah prestasi keseluruhan aplikasi. Bagi aplikasi berbilang modal dan berbilang model, prestasi bermaksud sistem berfungsi seperti yang dijangkakan oleh anda dan pengguna anda, termasuk tidak menghasilkan output yang berbahaya. Penting untuk menilai prestasi keseluruhan aplikasi anda dengan menggunakan [metrik kualiti penjanaan serta risiko dan keselamatan](https://learn.microsoft.com/azure/ai-studio/concepts/evaluation-metrics-built-in).

Anda boleh menilai aplikasi AI anda dalam persekitaran pembangunan menggunakan [SDK prompt flow](https://microsoft.github.io/promptflow/index.html). Sama ada menggunakan set data ujian atau sasaran, output aplikasi AI generatif anda diukur secara kuantitatif menggunakan penilai terbina dalam atau penilai tersuai pilihan anda. Untuk mula menggunakan SDK prompt flow bagi menilai sistem anda, ikuti [panduan mula pantas](https://learn.microsoft.com/azure/ai-studio/how-to/develop/flow-evaluate-sdk). Selepas menjalankan penilaian, anda boleh [memvisualisasikan hasilnya dalam Azure AI Studio](https://learn.microsoft.com/azure/ai-studio/how-to/evaluate-flow-results).

## Tanda dagangan

Projek ini mungkin mengandungi tanda dagangan atau logo untuk projek, produk atau perkhidmatan. Penggunaan tanda dagangan atau logo Microsoft yang dibenarkan
tertakluk kepada dan mesti mematuhi
[Garis Panduan Tanda Dagangan dan Jenama Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Penggunaan tanda dagangan atau logo Microsoft dalam versi projek ini yang telah diubah suai tidak boleh mengelirukan atau membayangkan tajaan Microsoft.
Sebarang penggunaan tanda dagangan atau logo pihak ketiga tertakluk kepada dasar pihak ketiga tersebut.

## Mendapatkan bantuan

Untuk masalah projek, buka [isu GitHub](https://github.com/Azure/co-op-translator/issues). Untuk soalan tentang membina aplikasi AI, gunakan saluran komuniti Microsoft Foundry:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

[![Forum Pembangun Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)