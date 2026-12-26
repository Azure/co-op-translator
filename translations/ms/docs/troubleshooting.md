# Penyelesaian Masalah

Gunakan halaman ini apabila proses terjemahan berjaya tanpa dijangka, gagal semasa konfigurasi atau menghasilkan output yang perlu disemak.

## Mulakan Di Sini

1. Jalankan perintah khusus dahulu, seperti `translate -l "ko" -md`.
2. Tambah `-d` untuk log nyahpepijat konsol.
3. Tambah `-s` untuk menyimpan log nyahpepijat di bawah `<root-dir>/logs/`.
4. Jalankan `co-op-review` selepas terjemahan untuk menyemak kemas kini, struktur dan pautan setempat.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Ralat Konfigurasi

### Tiada Pembekal Model Bahasa

Ralat:

```text
No language model configuration found.
```

Penyelesaian:

- Konfigurasikan Azure OpenAI, OpenAI atau Anthropic.
- Pastikan pemboleh ubah tersedia dalam persekitaran tempat perintah dijalankan.
- Untuk penggunaan setempat, letakkan pemboleh ubah itu dalam `.env` di direktori akar projek.

Lihat [Konfigurasi](configuration.md).

### Amaran pemberhentian Analisis Imej

Amaran ini bermaksud terjemahan imej menggunakan Azure Vision Image Analysis 4.0. Microsoft akan menamatkan perkhidmatan ini pada 25 September 2028. Panggilan sedia ada boleh diteruskan sehingga tarikh tersebut. [Pilih pengganti](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) dalam persekitaran setempat dan aliran kerja CI anda.

### Kredensial pembekal imej tiada

- Untuk Document Intelligence Read, tetapkan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` dan `AZURE_AI_SERVICE_ENDPOINT`.
- Bagi pembekal GPT-6.1 Terra lalai, semak kredensial Azure OpenAI dan penggunaan. Jika penggunaan tiada, sahkan `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pada sumber yang dikonfigurasikan.
- Untuk menterjemah teks sahaja, gunakan `-md`, `-nb` atau kedua-duanya.

### Kunci atau Titik Akhir Tidak Sah

Gejala yang mungkin berlaku termasuk `401`, ralat kebenaran yang dinyahkenal pasti atau ralat akses titik akhir.

Penyelesaian:

- Pastikan kunci itu milik sumber Azure yang sama dengan titik akhir.
- Pastikan sumber tersebut menyokong pembekal imej yang dipilih apabila menggunakan `-img`.
- Pastikan nama penggunaan Azure OpenAI dan versi API sepadan dengan penggunaan anda.
- Jalankan dengan log nyahpepijat: `translate -l "ko" -md -d -s`.

## Tiada Fail Diterjemahkan

Punca lazim:

- Bendera yang dipilih tidak sepadan dengan fail anda.
- Fail terjemahan sedia ada telah pun tersedia.
- Fail sumber berada dalam direktori yang dikecualikan.
- Perintah dijalankan dari direktori akar projek yang salah.

Semakan:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Gunakan `--root-dir` apabila perintah dijalankan di luar direktori akar projek.

## Tingkah Laku Pautan Tidak Dijangka

Penulisan semula pautan bergantung pada jenis kandungan yang dipilih:

- `-nb` disertakan: pautan notebook boleh menghala ke notebook yang diterjemahkan.
- `-nb` dikecualikan: pautan notebook boleh kekal menghala ke notebook sumber.
- `-img` disertakan: pautan imej boleh menghala ke imej yang diterjemahkan.
- `-img` dikecualikan: pautan imej boleh kekal menghala ke imej sumber.

Jalankan terjemahan kandungan penuh apabila semua pautan dalaman sepatutnya mengutamakan output terjemahan:

```bash
translate -l "ko" -md -nb -img
```

Jalankan semakan pautan selepas terjemahan:

```bash
co-op-review -l "ko"
```

## Isu Pemaparan Markdown

Jika Markdown yang diterjemahkan dipaparkan dengan tidak betul:

- Pastikan frontmatter bermula dan berakhir dengan `---`.
- Pastikan bilangan pagar kod sepadan antara fail sumber dengan fail terjemahan.
- Jalankan `co-op-review` untuk mengesan isu struktur yang lazim.
- Terjemahkan semula fail tertentu jika output rosak.

```bash
co-op-review -l "ko" --format github
```

## Tindakan GitHub Berjalan tetapi Tiada Permintaan Tarik Dibuat

Jika `peter-evans/create-pull-request` melaporkan bahawa cabang tidak mendahului cabang asas, aliran kerja tidak menemui fail untuk dikomit.

Punca yang berkemungkinan:

- Proses terjemahan tidak menghasilkan perubahan.
- `.gitignore` mengecualikan `translations/`, `translated_images/`, atau notebook yang diterjemahkan.
- `add-paths` tidak sepadan dengan direktori output yang dijana.
- Langkah terjemahan tamat lebih awal.

Penyelesaian:

1. Pastikan fail yang dijana wujud dalam `translations/` atau `translated_images/`.
2. Pastikan `.gitignore` tidak mengabaikan output yang dijana.
3. Gunakan `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Tambahkan bendera nyahpepijat pada perintah terjemahan buat sementara waktu:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Pastikan kebenaran aliran kerja merangkumi:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kualiti Terjemahan

Terjemahan mesin mungkin memerlukan semakan manusia. Gunakan `evaluate` hanya apabila anda mahukan pemarkahan kualiti eksperimen dan aliran kerja pembaikan keyakinan rendah.

!!! amaran "Eksperimental"
    `evaluate` boleh menggunakan semakan berasaskan peraturan dan LLM, dan model pemarkahan serta tingkah laku metadatanya mungkin berubah. Jangan masukkannya dalam syarat CI wajib melainkan aliran kerja anda bersedia menghadapi perubahan.

Untuk semakan CI yang deterministik, gunakan `co-op-review` sebaliknya.