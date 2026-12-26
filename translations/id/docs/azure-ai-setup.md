# Penyiapan Azure AI

Gunakan panduan ini untuk mengonfigurasi Azure OpenAI untuk menerjemahkan teks dan gambar, atau menambahkan layanan OCR terpisah.

## Migrasi dari Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 akan dihentikan pada 25 September 2028"
    Microsoft telah [menghentikan Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Permintaan akan gagal setelah penghentian. Untuk sementara tetap menggunakan penyedia ini, tetapkan secara eksplisit `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` dan tetap gunakan kredensial Azure AI Service.

Mulai versi 0.25.0, penyedia yang tidak ditetapkan atau kosong akan memilih **GPT-6.1 Terra di Azure OpenAI**. Ini mengirim seluruh gambar ke sumber daya Azure OpenAI yang Anda konfigurasikan, meskipun kunci OCR terpisah tersedia. Periksa persyaratan penanganan data dan deployment Anda sebelum melakukan peningkatan. Ini memengaruhi `translate -img`, proses tanpa penanda tipe konten dan alur kerja API yang menerjemahkan gambar. Proses teks saja tidak terpengaruh.

Pilih salah satu opsi berikut di file `.env` proyek Anda atau langkah penerjemahan `env` di GitHub Actions.

| Penyedia | Tetapkan `CO_OP_TRANSLATOR_VISION_PROVIDER` ke | Hal yang perlu diperiksa |
| --- | --- | --- |
| [GPT-6.1 Terra di Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (default) | Konfigurasikan deployment Terra Anda. Kunci OCR atau endpoint terpisah tidak diperlukan. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Tetap gunakan model teks Anda. Pastikan bahwa sumber daya di balik `AZURE_AI_SERVICE_ENDPOINT` mendukung Read dan kuncinya milik sumber daya tersebut. |


Panduan migrasi OCR [Microsoft](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) mencantumkan Document Intelligence sebagai alternatif. Uji penyedia baru dengan gambar baru sebelum mengganti seluruh alur kerja. Terjemahan yang sudah ada dapat digunakan kembali dari cache.

## Prasyarat

- Langganan Azure.
- Izin untuk membuat atau menggunakan sumber daya Azure AI dan deployment model.
- Akses ke sumber daya Azure yang diperlukan oleh penyedia pilihan Anda.

## Buat Azure AI Project

1. Buka [Azure AI Foundry](https://ai.azure.com).
2. Buat atau pilih proyek.
3. Buat atau pilih AI hub untuk proyek tersebut.
4. Buka ikhtisar proyek setelah pembuatan.

## Deploy Model Azure OpenAI

1. Di proyek, buka **Models + endpoints**.
2. Pilih **Deploy model**.
3. Pilih `gpt-6.1-terra` untuk alur kerja gambar default, atau model pilihan Anda untuk teks.
4. Deploy model tersebut.
5. Catat endpoint, nama deployment, nama model, kunci API, dan versi API.

!!! note
    Versi API Azure OpenAI terpisah dari versi model yang ditampilkan di Azure AI Foundry. Pilih versi API yang didukung untuk deployment Anda.

## Terjemahkan gambar dengan Azure OpenAI

Jika `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, gambar menggunakan deployment chat Anda. Jika menggunakan model teks lain, gambar secara default menggunakan deployment bernama `gpt-6.1-terra` di sumber daya Azure yang sama. Tetapkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` untuk mengganti salah satu nama. Untuk kumpulan kredensial bernomor, gunakan akhiran yang sesuai, seperti `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Pengaturan ini tidak pernah mengubah penerjemahan teks. Co-op Translator tidak menyediakan deployment atau beralih penyedia secara otomatis.

Gunakan deployment yang mendukung input gambar, respons objek JSON, dan tingkat penalaran rendah pada endpoint Azure OpenAI v1 Chat Completions. Contoh berikut menggunakan GPT-6.1 Terra. Ganti nama deployment dengan nama yang Anda pilih di Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Jalankan `translate -l ko -img --root-dir ./sample-images --concurrency 1` pada folder kecil yang berisi gambar baru. Terjemahan yang sudah ada di-cache berdasarkan sumbernya, jadi beralih penyedia saja tidak akan memperbaruinya.

- Mode ini mengirim seluruh bingkai pertama ke deployment Azure OpenAI yang Anda konfigurasikan. Anda dapat melewati penyiapan OCR terpisah dan tidak menyertakan `AZURE_AI_SERVICE_*`. Tetap gunakan versi API untuk konfigurasi dan pemeriksaan kesehatan Azure OpenAI standar.
- Setelah pemeriksaan saat startup, termasuk uji gambar kecil, satu permintaan per gambar dan bahasa target akan mengembalikan teks sumber, terjemahan, dan persegi panjang. Pengalihan ke kumpulan kredensial bernomor dapat menambah jumlah permintaan. Setiap deployment harus mendukung kemampuan yang sama.
- Perender membiarkan teks yang tidak berubah tetap di tempatnya. Persegi panjang yang hilang, tidak valid, atau menyatu, serta respons yang tidak lengkap, akan menyebabkan gambar gagal sebelum disimpan. Daftar kosong yang diberikan secara eksplisit akan mempertahankan gambar asli.
- Periksa hasilnya sebelum dipublikasikan. Label kecil, teks yang diputar, kalimat yang terbungkus, dan ikon di dekatnya dapat salah ditempatkan meskipun kata-katanya benar.

## Konfigurasikan OCR gambar terpisah

Penerjemahan gambar mengekstrak teks dan poligon piksel, menerjemahkan teks, lalu merender kembali baris terjemahan ke dalam gambar sumber. Proses ini tidak membuat ulang seluruh gambar.

Untuk OCR terpisah opsional, gunakan **Document Intelligence Read** dengan versi API `2024-11-30`. Gunakan sumber daya Document Intelligence atau sumber daya/Azure AI Services di Foundry yang mendukung API ini. Pilih dengan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Kredensial OCR menggunakan variabel `AZURE_AI_SERVICE_*` yang sama di bawah ini, termasuk kumpulan cadangan bernomor.

Gambar sumber PNG, JPEG, dan WebP dinormalisasi menjadi PNG untuk OCR tanpa mengubah kisi piksel perender. Seperti pada perender yang ada, hanya bingkai pertama dari gambar animasi yang diterjemahkan.

Memilih Document Intelligence akan memeriksa konektivitas langsung ke Read.

Di proyek Azure AI Anda, temukan kunci dan endpoint Azure AI Services.

![Temukan informasi Azure AI service](../../../docs/assets/find-azure-ai-info.png)

Catat:

- Endpoint Azure AI Service
- Kunci API Azure AI Service

## Variabel Lingkungan

Tambahkan kredensial ke file `.env` atau rahasia CI Anda.

```bash
# Separate OCR with Document Intelligence Read
CO_OP_TRANSLATOR_VISION_PROVIDER="azure_document_intelligence"
AZURE_AI_SERVICE_API_KEY="..."
AZURE_AI_SERVICE_ENDPOINT="https://<resource>.cognitiveservices.azure.com/"

# Example text provider for translating extracted lines
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Model teks tetap dapat dikonfigurasi: Terra hanyalah contoh, bukan persyaratan yang ditetapkan secara hardcode. Untuk menggunakan Luna, tetapkan variabel model dan deployment ke deployment Luna yang tersedia bagi Anda. Deployment yang dipilih harus mendukung keluaran terjemahan terstruktur dan mempertahankan satu keluaran untuk setiap baris OCR.

Anda juga dapat tetap menggunakan `azure_openai` yang dipilih dan mengonfigurasikan kredensial `AZURE_AI_SERVICE_*` yang sama sebagai cadangan. Jika Azure OpenAI mengembalikan respons gambar yang tidak valid atau terpotong, Co-op Translator hanya akan mencoba ulang gambar dan bahasa tersebut dengan Document Intelligence Read, lalu menerjemahkan baris yang diekstrak dalam kelompok kecil. Tanpa kredensial OCR, kesalahan respons asli akan dilaporkan.

Jalankan penerjemahan khusus gambar dalam skala kecil terlebih dahulu:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Gambar yang gagal dilaporkan sebagai kegagalan dengan kode keluar CLI nonnol untuk kegagalan parsial. Gambar tersebut tidak diganti dengan salinan gambar asli yang seolah-olah berhasil dan akan dicoba lagi pada proses berikutnya. Gambar yang berhasil tanpa teks yang dikenali tetap dapat mempertahankan gambar aslinya. Metadata gambar yang dibuat sebelum status keberhasilan eksplisit dicatat akan diproses ulang satu kali, karena metadata lama mungkin menjelaskan pengalihan ke gambar asli yang gagal.

Co-op Translator juga mendukung kumpulan kredensial cadangan opsional. Gandakan satu set penyedia lengkap dengan akhiran seperti `_1` atau `_2`; semua variabel dalam kumpulan cadangan harus menggunakan akhiran yang sama.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Langkah Berikutnya

- Kembali ke [Konfigurasi](configuration.md) untuk menyiapkan variabel lingkungan lokal atau CI.
- Gunakan [Referensi CLI](cli.md) untuk perintah penerjemahan.
- Gunakan [GitHub Actions](github-actions.md) untuk mengotomatiskan pull request terjemahan.