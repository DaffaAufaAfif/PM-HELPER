# Panduan Cepat Fakultas ITS — Streamlit App (Presenter Kit & Siswa SMA)

Aplikasi Streamlit interaktif yang dirancang mobile-first (termasuk **iOS Safari**) dan memenuhi standar kontras **WCAG AA**, menjelaskan seluruh **8 Fakultas dan 56 Prodi resmi ITS (47 S1 & 9 D4 Vokasi — TA 2027/2028)** dengan bahasa awam untuk siswa SMA.

## Fitur Utama
- **Data Resmi TA 2027/2028 (56 Prodi)**: Telah disesuaikan dengan laman resmi `its.ac.id/admission/snbp/` dan `its.ac.id/program-studi/`, mencakup seluruh **47 prodi S1** (termasuk *Bioteknologi* di FSAD dan *Teknik Pertambangan* di FTSPK) dan **9 prodi D4 Vokasi**.
- **Info Mapel Pendukung SNBP & Catatan Khusus**: Setiap prodi menampilkan jenjang (`S1`/`D4`), departemen resmi, mata pelajaran pendukung SNBP 2027, serta catatan penting seperti *Wajib Portofolio Desain*, *Joint Degree ITS–Wismar University*, *Pendidikan Profesi Dokter*, dan nama *TRPPBS* untuk D4 Teknik Sipil.
- **Pencarian Multi-Kata Presisi**: Mendukung pencarian gabungan (mis. `s1 sipil`, `d4 sipil`, `teknik material`, `portofolio`, `f-dkbd`, `trppbs`) dengan pencocokan alias fakultas ketat agar tidak memunculkan hasil yang tidak relevan.
- **Progressive Disclosure & Mobile UX**:
  - Kartu 8 fakultas dengan aksen warna berbeda, nama lengkap fakultas, dan tinggi seragam.
  - Pemilihan minat menggunakan `st.pills` ringkas agar daftar prodi tetap mudah terlihat di layar ponsel.
  - Kartu **Pembeda Cepat** tampil langsung di halaman detail fakultas, plus navigasi cepat Fakultas Sebelumnya/Berikutnya.
  - Input pencarian tetap di posisi DOM yang stabil agar fokus mengetik tidak hilang.
- **Aksesibilitas WCAG AA & iOS Ergonomics**:
  - Rasio kontras teks sekunder & warna badge fakultas `>= 4.5:1`.
  - Indikator `:focus-visible` yang jelas dan dukungan `prefers-reduced-motion`.
  - Input minimal `16px` (mencegah auto-zoom iOS Safari), safe-area inset, dan target sentuh minimal `46px`.

## Cara Menjalankan Secara Lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Struktur Folder
- `app.py` — Aplikasi utama Streamlit
- `data/faculties.py` — Data resmi 8 fakultas & 56 prodi (47 S1 + 9 D4) lengkap dengan penjelasan awam & mapel SNBP
- `.streamlit/config.toml` — Konfigurasi tema ITS & tampilan minimal
- `requirements.txt` — Dependensi Python
