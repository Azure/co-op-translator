# Pemecahan Masalah

Gunakan halaman ini saat proses penerjemahan berhasil secara tak terduga, gagal saat konfigurasi, atau menghasilkan keluaran yang perlu ditinjau.

## Mulai dari Sini

1. Jalankan perintah terarah terlebih dahulu, seperti `translate -l "ko" -md`.
2. Tambahkan `-d` untuk log debug konsol.
3. Tambahkan `-s` untuk menyimpan log debug di `<root-dir>/logs/`.
4. Jalankan `co-op-review` setelah penerjemahan untuk memeriksa kebaruan, struktur, dan tautan lokal.

```bash
translate -l "ko" -md -d -s
co-op-review -l "ko"
```

## Kesalahan Konfigurasi

### Tidak Ada Penyedia Model Bahasa

Kesalahan:

```text
No language model configuration found.
```

Perbaikan:

- Konfigurasikan Azure OpenAI, OpenAI, atau Anthropic.
- Pastikan variabel tersedia di lingkungan tempat perintah dijalankan.
- Untuk penggunaan lokal, masukkan variabel tersebut ke `.env` di root proyek.

Lihat [Konfigurasi](configuration.md).

### Peringatan penghentian Image Analysis

Peringatan ini berarti penerjemahan gambar menggunakan Azure Vision Image Analysis 4.0. Microsoft akan menghentikannya pada 25 September 2028. Panggilan yang sudah ada dapat terus digunakan hingga penghentian tersebut. [Pilih pengganti](azure-ai-setup.md#migrate-from-azure-vision-image-analysis) di lingkungan lokal dan alur kerja CI.

### Kredensial penyedia gambar tidak ada

- Untuk Document Intelligence Read, tetapkan `CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence`, `AZURE_AI_SERVICE_API_KEY` dan `AZURE_AI_SERVICE_ENDPOINT`.
- Untuk penyedia GPT-6.1 Terra bawaan, periksa kredensial dan deployment Azure OpenAI. Jika deployment tidak ada, verifikasi `AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME` pada sumber daya yang dikonfigurasi.
- Untuk menerjemahkan teks saja, gunakan `-md`, `-nb` atau keduanya.

### Kunci atau Endpoint Tidak Valid

Gejalanya dapat mencakup `401`, kesalahan izin yang disamarkan, atau kesalahan akses endpoint.

Perbaikan:

- Pastikan kunci tersebut berasal dari sumber daya Azure yang sama dengan endpoint.
- Pastikan sumber daya mendukung penyedia gambar yang dipilih saat menggunakan `-img`.
- Pastikan nama deployment Azure OpenAI dan versi API sesuai dengan deployment Anda.
- Jalankan dengan log debug: `translate -l "ko" -md -d -s`.

## Tidak Ada File yang Diterjemahkan

Penyebab umum:

- Flag yang dipilih tidak cocok dengan file Anda.
- File terjemahan yang sudah ada masih tersedia.
- File sumber berada di direktori yang dikecualikan.
- Perintah dijalankan dari root proyek yang salah.

Pemeriksaan:

```bash
translate -l "ko" -md --dry-run
translate -l "ko" -nb --dry-run
translate -l "ko" -img --dry-run
```

Gunakan `--root-dir` ketika perintah dijalankan di luar root proyek.

## Perilaku Tautan Tidak Terduga

Penulisan ulang tautan bergantung pada jenis konten yang dipilih:

- `-nb` disertakan: tautan notebook dapat mengarah ke notebook terjemahan.
- `-nb` dikecualikan: tautan notebook dapat tetap mengarah ke notebook sumber.
- `-img` disertakan: tautan gambar dapat mengarah ke gambar terjemahan.
- `-img` dikecualikan: tautan gambar dapat tetap mengarah ke gambar sumber.

Jalankan penerjemahan konten lengkap jika semua tautan internal seharusnya lebih memilih keluaran terjemahan:

```bash
translate -l "ko" -md -nb -img
```

Jalankan peninjauan tautan setelah penerjemahan:

```bash
co-op-review -l "ko"
```

## Masalah Rendering Markdown

Jika Markdown terjemahan dirender dengan tidak benar:

- Pastikan frontmatter dimulai dan diakhiri dengan `---`.
- Pastikan jumlah pagar kode sama antara file sumber dan file terjemahan.
- Jalankan `co-op-review` untuk mendeteksi masalah struktur yang umum.
- Terjemahkan ulang file tertentu jika keluarannya rusak.

```bash
co-op-review -l "ko" --format github
```

## GitHub Action Berjalan tetapi Pull Request Tidak Dibuat

Jika `peter-evans/create-pull-request` melaporkan bahwa branch tidak berada di depan base, berarti alur kerja tidak menemukan file untuk di-commit.

Kemungkinan penyebab:

- Proses penerjemahan tidak menghasilkan perubahan.
- `.gitignore` mengecualikan `translations/`, `translated_images/`, atau notebook yang diterjemahkan.
- `add-paths` tidak cocok dengan direktori keluaran yang dihasilkan.
- Langkah penerjemahan berakhir lebih awal.

Perbaikan:

1. Pastikan file yang dihasilkan tersedia di `translations/` atau `translated_images/`.
2. Pastikan `.gitignore` tidak mengabaikan keluaran yang dihasilkan.
3. Gunakan `add-paths`:

   ```yaml
   with:
     add-paths: |
       translations/
       translated_images/
   ```

4. Tambahkan flag debug untuk sementara ke perintah translate:

   ```bash
   translate -l "ko" -md -d -s
   ```

5. Pastikan izin alur kerja mencakup:

   ```yaml
   permissions:
     contents: write
     pull-requests: write
   ```

## Kualitas Terjemahan

Terjemahan mesin mungkin perlu ditinjau oleh manusia. Gunakan `evaluate` hanya jika Anda menginginkan penilaian kualitas eksperimental dan alur kerja perbaikan dengan tingkat keyakinan rendah.

!!! warning "Experimental"
    `evaluate` dapat menggunakan pemeriksaan berbasis aturan dan berbasis LLM, dan model penilaian serta perilaku metadatanya dapat berubah. Jangan sertakan ini dalam gerbang CI wajib kecuali alur kerja Anda siap menghadapi perubahan.

Untuk pemeriksaan CI yang deterministik, gunakan `co-op-review` sebagai gantinya.