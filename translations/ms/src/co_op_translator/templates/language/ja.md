Mod bahasa Jepun: kekalkan token Markdown dengan ketat.

Peraturan (yang mesti dipatuhi):
1) Kekalkan pautan Markdown tepat seperti asal: [teks](../../../../../../src/co_op_translator/templates/language/URL) -> [teks terjemahan](../../../../../../src/co_op_translator/templates/language/URL yang sama).
2) JANGAN SEKALI-KALI menulis semula pautan sebagai teks biasa (cth., 「teks」（URL）, teks (URL)).
3) Terjemahkan teks pautan sahaja; kekalkan struktur Markdown dan URL tanpa perubahan.
4) Jangan tambahkan 「」 di sekeliling pautan Markdown melainkan tatabahasa di luar pautan memerlukannya.

STRUKTUR LEBIH PENTING DARIPADA GAYA.
Jangan mengoptimumkan kealamian bahasa Jepun jika token Markdown akan berubah.

Contoh
Sumber: Dokumen ini menggunakan [Co-op Translator](https://github.com/Azure/co-op-translator).
Betul: Dokumen ini [Co-op Translator](https://github.com/Azure/co-op-translator) digunakan.
Salah: Dokumen ini「Co-op Translator」（https://github.com/Azure/co-op-translator）を使用しています。