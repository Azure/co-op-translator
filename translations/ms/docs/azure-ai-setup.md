# Persediaan Azure AI

Gunakan panduan ini untuk mengkonfigurasi Azure OpenAI bagi terjemahan teks dan imej atau menambah perkhidmatan OCR berasingan.

## Beralih daripada Azure Vision Image Analysis

!!! warning "Azure Vision Image Analysis 4.0 akan ditamatkan pada 25 September 2028"
    Microsoft telah [menamatkan Image Analysis 4.0](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/overview-image-analysis). Permintaan akan gagal selepas penamatan. Untuk mengekalkan penyedia ini buat sementara waktu, tetapkan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_computer_vision` dan kekalkan kelayakan Azure AI Service.

Bermula dalam 0.25.0, jika penyedia tidak ditetapkan atau kosong, pilihan lalai ialah **GPT-6.1 Terra pada Azure OpenAI**. Ini menghantar imej penuh kepada sumber Azure OpenAI yang anda konfigurasikan, walaupun kunci OCR berasingan disediakan. Semak keperluan pengendalian data dan deployment anda sebelum menaik taraf. Ini menjejaskan `translate -img`, pelaksanaan tanpa bendera jenis kandungan dan aliran kerja API yang menterjemah imej. Pelaksanaan teks sahaja tidak terjejas.

Pilih salah satu pilihan ini dalam `.env` fail projek anda atau langkah terjemahan `env` dalam GitHub Actions.

| Penyedia | Tetapkan `CO_OP_TRANSLATOR_VISION_PROVIDER` kepada | Perkara yang perlu diperiksa |
| --- | --- | --- |
| [GPT-6.1 Terra pada Azure OpenAI](#translate-images-with-azure-openai) | `azure_openai` (lalai) | Konfigurasikan deployment Terra anda. Kunci atau titik akhir OCR berasingan tidak diperlukan. |
| [Document Intelligence Read](#configure-separate-image-ocr) | `azure_document_intelligence` | Kekalkan model teks anda. Sahkan bahawa sumber di sebalik `AZURE_AI_SERVICE_ENDPOINT` menyokong Read dan kunci itu milik sumber tersebut. |


Microsoft [panduan migrasi OCR](https://learn.microsoft.com/en-us/azure/ai-services/computer-vision/migration-options) menyenaraikan Document Intelligence sebagai alternatif. Uji penyedia baharu dengan imej baharu sebelum menukar keseluruhan aliran kerja. Terjemahan sedia ada boleh digunakan semula daripada cache.

## Prasyarat

- Langganan Azure.
- Keizinan untuk mencipta atau menggunakan sumber Azure AI dan deployment model.
- Akses kepada sumber Azure yang diperlukan oleh penyedia pilihan anda.

## Cipta Projek Azure AI

1. Buka [Azure AI Foundry](https://ai.azure.com).
2. Cipta atau pilih projek.
3. Cipta atau pilih hab AI untuk projek.
4. Buka gambaran keseluruhan projek selepas penciptaan.

## Deploy Model Azure OpenAI

1. Dalam projek, buka **Models + endpoints**.
2. Pilih **Deploy model**.
3. Pilih `gpt-6.1-terra` untuk aliran kerja imej lalai, atau model pilihan anda untuk teks.
4. Deploy model.
5. Catat titik akhir, nama deployment, nama model, kunci API dan versi API.

!!! note
    Versi API Azure OpenAI berasingan daripada versi model yang dipaparkan dalam Azure AI Foundry. Pilih versi API yang disokong untuk deployment anda.

## Terjemah imej dengan Azure OpenAI

Apabila `AZURE_OPENAI_MODEL_NAME=gpt-6.1-terra`, imej menggunakan deployment chat anda. Dengan model teks lain, imej menggunakan deployment bernama `gpt-6.1-terra` pada sumber Azure yang sama. Tetapkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` untuk menggantikan mana-mana nama. Untuk set kelayakan bernombor, gunakan akhiran yang sepadan, seperti `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1`. Tetapan ini tidak sekali-kali mengubah terjemahan teks. Co-op Translator tidak menyediakan deployment atau menukar penyedia secara automatik.

Gunakan deployment yang menyokong input imej, respons objek JSON dan usaha penaakulan rendah pada titik akhir Azure OpenAI v1 Chat Completions. Contoh berikut menggunakan GPT-6.1 Terra. Gantikan nama deployment dengan nama yang anda pilih dalam Foundry.

```bash
# Default image provider, no selector required
AZURE_OPENAI_API_KEY="..."
AZURE_OPENAI_ENDPOINT="https://<resource>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME="gpt-6.1-terra"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME="<your-terra-deployment>"
AZURE_OPENAI_API_VERSION="2024-12-01-preview"
```

Jalankan `translate -l ko -img --root-dir ./sample-images --concurrency 1` pada folder kecil yang mengandungi imej baharu. Terjemahan sedia ada disimpan dalam cache berdasarkan sumber, jadi menukar penyedia sahaja tidak akan menyegarkannya.

- Mod ini menghantar keseluruhan bingkai pertama kepada deployment Azure OpenAI yang anda konfigurasikan. Anda boleh melangkau persediaan OCR berasingan dan tidak menyertakan `AZURE_AI_SERVICE_*`. Kekalkan versi API untuk konfigurasi dan pemeriksaan kesihatan Azure OpenAI standard.
- Selepas pemeriksaan permulaan, termasuk ujian imej kecil, satu permintaan bagi setiap imej dan bahasa sasaran akan mengembalikan teks sumber, terjemahan dan segi empat tepat. Penggunaan set kelayakan bernombor sebagai sandaran boleh menambah permintaan. Setiap deployment mesti menyokong keupayaan yang sama.
- Pemapar mengekalkan teks yang tidak berubah pada tempatnya. Segi empat tepat yang hilang, tidak sah atau diruntuhkan serta respons yang tidak lengkap menyebabkan imej gagal sebelum disimpan. Senarai kosong yang dinyatakan secara eksplisit mengekalkan imej asal.
- Periksa hasil sebelum menerbitkan. Label kecil, teks yang diputar, ayat yang terlipat dan ikon berdekatan mungkin tersalah letak walaupun perkataan betul.

## Konfigurasikan OCR imej berasingan

Terjemahan imej mengekstrak teks dan poligon piksel, menterjemahkan teks, kemudian memaparkan semula baris terjemahan pada imej sumber. Ia tidak menjana semula keseluruhan imej.

Untuk OCR berasingan pilihan, gunakan **Document Intelligence Read** dengan versi API `2024-11-30`. Gunakan sumber Document Intelligence atau sumber Foundry/Azure AI Services yang menyokong API ini. Pilihnya dengan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`. Kelayakan OCR menggunakan pemboleh ubah `AZURE_AI_SERVICE_*` yang sama di bawah, termasuk set sandaran bernombor.

Imej sumber PNG, JPEG dan WebP dinormalkan kepada PNG untuk OCR tanpa mengubah grid piksel pemapar. Seperti pemapar sedia ada, hanya bingkai pertama imej animasi diterjemahkan.

Pemilihan Document Intelligence akan menyemak sambungan terus ke Read.

Dalam projek Azure AI anda, cari kunci dan titik akhir Azure AI Services.

![Cari maklumat perkhidmatan Azure AI](../../../docs/assets/find-azure-ai-info.png)

Catat:

- Titik akhir Azure AI Service
- Kunci API Azure AI Service

## Pemboleh Ubah Persekitaran

Tambahkan kelayakan pada `.env` fail atau rahsia CI.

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

Model teks kekal boleh dikonfigurasikan: Terra ialah contoh, bukan keperluan berkod keras. Untuk menggunakan Luna, tetapkan pemboleh ubah model dan deployment kepada deployment Luna yang tersedia untuk anda. Deployment yang dipilih mesti menyokong output terjemahan berstruktur dan mengekalkan satu output bagi setiap baris OCR.

Anda juga boleh mengekalkan `azure_openai` yang dipilih dan mengkonfigurasikan kelayakan `AZURE_AI_SERVICE_*` yang sama sebagai sandaran. Jika Azure OpenAI mengembalikan respons imej yang tidak sah atau terpotong, Co-op Translator hanya mencuba semula imej dan bahasa tersebut dengan Document Intelligence Read lalu menterjemahkan baris yang diekstrak dalam kelompok kecil. Tanpa kelayakan OCR, ralat respons asal dilaporkan.

Jalankan terjemahan kecil imej sahaja dahulu:

```bash
translate -l ko -img --root-dir ./sample-images --concurrency 1
```

Imej yang gagal dilaporkan sebagai kegagalan dengan kod keluar CLI kegagalan separa bukan sifar. Imej tersebut tidak digantikan dengan salinan asal yang kelihatan seperti berjaya dan akan dicuba semula pada pelaksanaan seterusnya. Imej berjaya yang tiada teks dikenali masih boleh mengekalkan imej asal. Metadata imej yang dicipta sebelum status kejayaan eksplisit direkodkan akan diproses semula sekali, kerana metadata lama mungkin menerangkan sandaran imej asal yang gagal.

Co-op Translator juga menyokong set kelayakan sandaran pilihan. Gandakan set penyedia lengkap dengan akhiran seperti `_1` atau `_2`; semua pemboleh ubah dalam set sandaran mesti menggunakan akhiran yang sama.

```bash
AZURE_OPENAI_API_KEY_1="..."
AZURE_OPENAI_ENDPOINT_1="https://<resource-1>.openai.azure.com/"
AZURE_OPENAI_MODEL_NAME_1="gpt-4o"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1="<deployment-1>"
AZURE_OPENAI_API_VERSION_1="2024-12-01-preview"
```

## Langkah seterusnya

- Kembali ke [Konfigurasi](configuration.md) untuk menyediakan pemboleh ubah persekitaran tempatan atau CI.
- Gunakan [Rujukan CLI](cli.md) untuk arahan terjemahan.
- Gunakan [GitHub Actions](github-actions.md) untuk mengautomatikkan permintaan tarik terjemahan.