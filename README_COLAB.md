# AEGIS-Vanguard Colab Integration Guide

Panduan ini menjelaskan cara menjalankan runtime `SNR-B VANGUARD-7B` di Google Colab dan menghubungkannya dengan `ICE-FLOWERS-UI`.

## Langkah 1: Startup di Google Colab
1. Buka notebook baru di Google Colab.
2. Pastikan file script `scripts/colab/setup-colab.sh` dapat diakses di notebook (atau salin isi script ke cell notebook).
3. Jalankan script tersebut. Skrip akan menjalankan backend dari `api/server.py` pada port 8000.
4. Salin URL publik yang muncul di output log (contoh: `https://xxxx.trycloudflare.com`).

## Langkah 2: Integrasi ke ICE-FLOWERS-UI
1. Buka folder proyek `ICE-FLOWERS-UI`.
2. Buka file `.env.local` (buat jika belum ada).
3. Tambahkan konfigurasi berikut menggunakan URL dari Colab:
   ```env
   ICE_FLOWERS_BACKEND_URL=https://xxxx.trycloudflare.com
   ```
4. Jalankan aplikasi: `npm run dev`.

## Catatan Penting
- **URL Sementara**: URL tunnel Colab akan berubah setiap kali *session* Colab di-*restart*.
- **CORS**: Jika backend runtime Anda tidak mengizinkan akses cross-origin, pastikan `api/server.py` dikonfigurasi untuk mengizinkan origin frontend Anda.
- **Verifikasi**: Jalankan `curl -I https://<your-tunnel-url>.trycloudflare.com/health` untuk memastikan backend aktif.
- **Keamanan**: Jangan pernah melakukan `git commit` pada file `.env.local` atau script yang berisi token asli.
