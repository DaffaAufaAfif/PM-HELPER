# Panduan Cepat Fakultas ITS — Streamlit App (Presenter Kit & Siswa SMA)

Aplikasi Streamlit interaktif berbasis `panduan_fakultas_its.html` yang dirancang mobile-first (termasuk **iOS Safari**), menjelaskan seluruh **8 Fakultas dan 54 Prodi S1 & D4 ITS secara awam untuk siswa SMA**, serta menerapkan **Progressive Disclosure** sehingga informasi tidak langsung terbuka semua—hanya informasi yang dipilih pengguna yang dibuka.

## Fitur Utama
- **Progressive Disclosure (Anti Wall-of-Text)**: Semua fakultas, kalimat pembuka presenter, pembeda Q&A, detail jurusan, filter minat, dan tips presenter tertutup secara default. Pengguna cukup klik bagian yang diinginkan.
- **Penjelasan Awam untuk Siswa SMA**: Setiap jurusan (54 prodi S1 & D4) dilengkapi:
  - *Bahasa Gampangnya* (tanpa jargon berat)
  - *Bayanginnya Gini* (analogi & contoh nyata sehari-hari)
  - *Belajar Apa Aja?*
  - *Cocok Buat Kamu Yang...*
  - *Lulus Jadi Apa?*
- **Dukungan iOS (iPhone / iPad Safari)**:
  - Input pencarian minimal `16px` agar iOS Safari tidak melakukan auto-zoom saat mengetik.
  - Safe-area inset (`env(safe-area-inset-*)`) untuk notch & home indicator iPhone.
  - Target sentuh minimal `44px` (`@media (pointer: coarse)`) & `touch-action: manipulation` tanpa jeda tap.
- **Pencarian & Filter Cepat**: Cari berdasarkan nama jurusan, kata kunci minat (*AI, kapal, bisnis, dokter, D4, robot, game*), filter minat siswa, atau filter per fakultas.

## Cara Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Struktur Folder
- `app.py` — Aplikasi utama Streamlit
- `data/faculties.py` — Data 8 fakultas & 54 prodi lengkap dengan penjelasan awam siswa SMA
- `.streamlit/config.toml` — Konfigurasi tema ITS & tampilan minimal
- `requirements.txt` — Dependensi Python
