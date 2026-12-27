"""Data resmi 8 Fakultas dan 56 Prodi ITS (47 S1 + 9 D4) TA 2027/2028 dengan penjelasan awam untuk siswa SMA."""

from __future__ import annotations

INTERESTS: list[dict[str, str]] = [
    {"id": "coding", "label": "💻 Coding & AI", "query": "coding"},
    {"id": "hardware", "label": "🤖 Robot & Hardware", "query": "robot"},
    {"id": "desain", "label": "🎨 Desain & Kreatif", "query": "desain"},
    {"id": "bisnis", "label": "💼 Bisnis & Data", "query": "bisnis"},
    {"id": "laut", "label": "🚢 Kapal & Laut", "query": "kapal"},
    {"id": "bangunan", "label": "🏗️ Bangunan & Bumi", "query": "bangunan"},
    {"id": "pabrik", "label": "🏭 Pabrik & Energi", "query": "pabrik"},
    {"id": "dokter", "label": "🩺 Dokter & Medis", "query": "medis"},
    {"id": "riset", "label": "🧪 Sains & Riset", "query": "riset"},
    {"id": "vokasi", "label": "🔧 Praktik D4", "query": "vokasi"},
]

PRESENTER_TIPS: list[tuple[str, str]] = [
    (
        "Buka dengan gambaran besar",
        "ITS punya **8 fakultas** dengan **56 prodi resmi (47 S1 + 9 D4 Vokasi)**—mulai dari sains, teknik, IT, kelautan, desain, bisnis, sampai kedokteran.",
    ),
    (
        "Jelaskan lewat kelompok inti",
        "Sebutkan *nama fakultas → kelompok besarnya → 2–3 contoh prodi* sesuai minat audiens (jangan dibaca semua seperti daftar belanja).",
    ),
    (
        "Pakai kartu Pembeda Cepat saat Q&A",
        "Di halaman setiap fakultas, kotak **Pembeda Cepat** sudah tampil langsung di atas daftar prodi agar mudah menjelaskan prodi mirip (mis. *Informatika vs SI vs TI* atau *Biologi vs Bioteknologi*).",
    ),
    (
        "Pakai analogi & info SNBP seperlunya",
        "Buka jurusan yang ditanyakan siswa untuk membaca bagian **Bayanginnya Gini** sekaligus mengecek **Mapel Pendukung SNBP** dan catatan khusus seperti portofolio desain atau *joint degree*.",
    ),
]

FACULTIES: list[dict] = [
    {
        "id": "fsad",
        "code": "FSAD",
        "aliases": ["fsad", "scientics"],
        "emoji": "🔬",
        "tagline": "Sains Alam, Bioteknologi & Data",
        "nick": "SCIENTICS",
        "name": "Fakultas Sains dan Analitika Data",
        "meta": "6 Dept • 9 Prodi S1",
        "color": "#0369A1",
        "summary": "Fondasi ilmu alam (lab), bioteknologi, matematika, olah data, dan sains aktuaria.",
        "pitch": (
            "Kalau kalian suka sains murni, riset lab, hitung-hitungan, atau pengolahan data, FSAD rumah kalian. "
            "Intinya dibagi 2: ilmu alam & hayati (Fisika, Kimia, Sains Analitik, Biologi, Bioteknologi) "
            "serta matematika & data (Matematika, Statistika, Sains Data, Sains Aktuaria)."
        ),
        "diff": (
            "Biologi mempelajari makhluk hidup & ekosistem secara luas → Bioteknologi fokus merekayasa sel/mikroba/enzim "
            "jadi produk pangan, obat, & energi. Statistika kuat di metode & teori analisis data → Sains Data kuat di "
            "coding & big data → Sains Aktuaria khusus menghitung risiko & keuangan/asuransi."
        ),
        "tags": ["sains", "data", "matematika", "keuangan", "riset"],
        "groups": [
            {
                "title": "A. Sains Alam (Lab & Fenomena)",
                "items": [
                    {
                        "name": "Fisika",
                        "jenjang": "S1",
                        "dept": "Dept. Fisika",
                        "mapel_snbp": "Fisika",
                        "note": "",
                        "desc": "Mempelajari hukum alam, energi, material, optik, sampai instrumentasi fisika untuk riset maupun industri.",
                        "awam": (
                            "Jurusan ini membongkar 'cara kerja alam semesta'—mulai dari listrik, cahaya, panas, "
                            "gelombang, sampai bahan-bahan super canggih—lalu dipakai untuk bikin teknologi baru."
                        ),
                        "analogi": (
                            "Pernah kepikiran gimana panel surya bisa ubah sinar matahari jadi listrik, atau gimana "
                            "laser bisa dipakai di alat medis dan fiber optik WiFi? Anak Fisika yang memahami prinsip dasarnya."
                        ),
                        "belajar": [
                            "Cara kerja energi, cahaya (optik), listrik, dan magnet",
                            "Sifat material unik (semikonduktor, baterai, bahan sensor)",
                            "Eksperimen di laboratorium dan simulasi komputer",
                        ],
                        "cocok": "Kamu yang penasaran 'kenapa sih ini bisa bekerja?' dan suka Fisika serta eksperimen lab.",
                        "karier": "Peneliti (BRIN/industri), engineer energi & semikonduktor, ahli alat ukur medis/industri, dosen.",
                        "kw": "energi optik lab alam riset laser semikonduktor sains",
                    },
                    {
                        "name": "Kimia",
                        "jenjang": "S1",
                        "dept": "Dept. Kimia",
                        "mapel_snbp": "Kimia, Matematika",
                        "note": "",
                        "desc": "Mengolah dan merekayasa zat/molekul untuk farmasi, energi, material baru, dan analisis bahan.",
                        "awam": (
                            "Belajar meracik, menguji, dan menciptakan zat baru di laboratorium—mulai dari bahan obat, "
                            "skincare, baterai ramah lingkungan, sampai bahan bakar alternatif."
                        ),
                        "analogi": (
                            "Kayak 'koki' tapi bahannya molekul dan unsur kimia. Kamu bikin resepnya di lab supaya "
                            "jadi produk yang aman, ampuh, atau lebih ramah lingkungan."
                        ),
                        "belajar": [
                            "Reaksi kimia dan cara merangkai molekul baru",
                            "Analisis kandungan zat dalam makanan, obat, atau air",
                            "Pengembangan material ramah lingkungan & energi baru",
                        ],
                        "cocok": "Kamu yang betah praktik di lab kimia, teliti, dan suka eksperimen mencampur/menguji bahan.",
                        "karier": "R&D perusahaan kosmetik/farmasi/makanan, analis lab, Quality Control (QC), peneliti.",
                        "kw": "molekul zat farmasi lab skincare obat kosmetik riset sains",
                    },
                    {
                        "name": "Sains Analitik dan Instrumentasi Kimia",
                        "jenjang": "S1",
                        "dept": "Dept. Kimia",
                        "mapel_snbp": "Kimia, Matematika",
                        "note": "",
                        "desc": "Versi lebih spesifik dari Kimia—fokus ke alat uji canggih (instrumentasi lab) untuk menganalisis kandungan bahan secara presisi.",
                        "awam": (
                            "Ini cabang Kimia yang fokus jadi 'detektif kandungan zat' menggunakan mesin-mesin lab "
                            "super canggih untuk mengecek apakah suatu produk aman, murni, atau ada racunnya."
                        ),
                        "analogi": (
                            "Kalau ada kasus makanan diduga mengandung zat berbahaya, atau BPOM mau cek kandungan asli "
                            "suatu obat dan kosmetik, lulusan jurusan inilah yang mengoperasikan alat deteksinya."
                        ),
                        "belajar": [
                            "Mengoperasikan alat uji lab modern (spektrometer, kromatografi)",
                            "Mendeteksi kandungan zat super kecil secara akurat",
                            "Standar mutu dan keamanan lab (ISO/BPOM/forensik)",
                        ],
                        "cocok": "Kamu yang suka Kimia, teliti banget terhadap detail, dan tertarik sama alat-alat lab canggih.",
                        "karier": "Analis BPOM/forensik, spesialis Quality Assurance (QA) & lab industri, teknisi instrumen lab.",
                        "kw": "saik alat uji analisis lab kimia bpom forensik qc halal riset sains",
                    },
                    {
                        "name": "Biologi",
                        "jenjang": "S1",
                        "dept": "Dept. Biologi",
                        "mapel_snbp": "Biologi",
                        "note": "",
                        "desc": "Mempelajari makhluk hidup, mikrobiologi, dan ekologi untuk pangan, kesehatan, dan lingkungan.",
                        "awam": (
                            "Bukan cuma menghafal nama latin tumbuhan/hewan! Di ITS, Biologi banyak memanfaatkan "
                            "bakteri, jamur, dan makhluk hidup untuk solusi pangan, obat, serta penyelamatan lingkungan."
                        ),
                        "analogi": (
                            "Misalnya pakai mikroba khusus untuk mengurai tumpahan minyak di laut, atau meneliti "
                            "ekosistem hutan mangrove supaya tetap lestari dan menjaga pantai."
                        ),
                        "belajar": [
                            "Mikrobiologi, fisiologi, dan keanekaragaman makhluk hidup",
                            "Ekologi & konservasi lingkungan (hutan, laut, keanekaragaman hayati)",
                            "Genetika dan biologi molekuler untuk kesehatan & pangan",
                        ],
                        "cocok": "Kamu yang suka Biologi, peduli lingkungan, dan tertarik riset makhluk hidup di lab maupun alam.",
                        "karier": "Peneliti pangan/kesehatan/konservasi, konsultan lingkungan (AMDAL), analis laboratorium hayati.",
                        "kw": "mikrobiologi lingkungan alam genetika hayati riset sains",
                    },
                    {
                        "name": "Bioteknologi",
                        "jenjang": "S1",
                        "dept": "Dept. Biologi",
                        "mapel_snbp": "Biologi",
                        "note": "",
                        "desc": "Merekayasa organisme, sel, mikroba, dan enzim untuk menghasilkan produk pangan, obat/biofarmasi, energi hayati, dan solusi lingkungan.",
                        "awam": (
                            "Kalau Biologi memahami cara kerja makhluk hidup, Bioteknologi langsung memanfaatkannya "
                            "sebagai 'pabrik mini'—merekayasa bakteri, jamur, atau sel untuk bikin vaksin, bahan makanan sehat, atau bioetanol."
                        ),
                        "analogi": (
                            "Insulin buat pasien diabetes sekarang diproduksi lewat bakteri yang direkayasa genetikanya, "
                            "dan tempe/yogurt modern dikembangkan dengan fermentasi presisi—itulah arena main Bioteknologi!"
                        ),
                        "belajar": [
                            "Rekayasa genetika, biologi molekuler, dan kultur jaringan/sel",
                            "Teknologi fermentasi dan pemanfaatan mikroba/enzim untuk industri",
                            "Aplikasi bioteknologi di bidang pangan, biofarmasi, dan energi ramah lingkungan",
                        ],
                        "cocok": "Kamu yang suka Biologi tapi ingin langsung mengubah ilmu hayati jadi produk inovasi obat, pangan, atau energi.",
                        "karier": "Ahli Bioteknologi, R&D biofarmasi/vaksin/pangan, Bioengineer industri, peneliti BRIN/startup biotech.",
                        "kw": "bioteknologi biotech genetika mikroba enzim vaksin biofarmasi pangan riset sains",
                    },
                ],
            },
            {
                "title": "B. Matematika, Data & Risiko",
                "items": [
                    {
                        "name": "Matematika",
                        "jenjang": "S1",
                        "dept": "Dept. Matematika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Belajar logika, pemodelan masalah nyata ke bentuk matematis, optimasi, dan komputasi.",
                        "awam": (
                            "Mengubah masalah dunia nyata (seperti macet, rute kurir, atau prediksi wabah) menjadi rumus "
                            "dan logika komputer supaya bisa ditemukan solusi paling optimal."
                        ),
                        "analogi": (
                            "Gimana caranya kurir paket bisa mengantar 100 barang dengan rute paling hemat bensin dan waktu? "
                            "Anak Matematika bikin rumus optimasinya!"
                        ),
                        "belajar": [
                            "Logika matematika, aljabar, dan kalkulus tingkat lanjut",
                            "Pemodelan masalah nyata & simulasi komputer",
                            "Optimasi, kriptografi (keamanan sandi), dan matematika keuangan",
                        ],
                        "cocok": "Kamu yang suka berpikir logis, menikmati tantangan teka-teki angka, dan suka memecahkan masalah.",
                        "karier": "Data Analyst, Quantitative Analyst (perbankan), Operations Research, Software/AI Engineer.",
                        "kw": "logika hitung komputasi optimasi rumus riset sains",
                    },
                    {
                        "name": "Statistika",
                        "jenjang": "S1",
                        "dept": "Dept. Statistika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Mengumpulkan, mengolah, dan menarik kesimpulan dari data untuk pengambilan keputusan.",
                        "awam": (
                            "Belajar cara membaca pola dari sekumpulan data dan angka supaya perusahaan atau pemerintah "
                            "tidak asal tebak saat mengambil keputusan penting."
                        ),
                        "analogi": (
                            "Pernah lihat hasil 'Quick Count' pemilu yang bisa menebak pemenang padahal suara belum dihitung "
                            "100%? Itu pakai ilmu Statistika!"
                        ),
                        "belajar": [
                            "Cara merancang survei dan mengambil sampel data yang akurat",
                            "Metode analisis data dan uji hipotesis",
                            "Peramalan (forecasting) tren penjualan, ekonomi, atau populasi",
                        ],
                        "cocok": "Kamu yang suka angka, teliti membaca grafik/tabel, dan senang mencari fakta di balik data.",
                        "karier": "Statistician (BPS/lembaga riset), Market Researcher, Business/Data Analyst, Risk Analyst.",
                        "kw": "data survei analisis grafik quick count riset",
                    },
                    {
                        "name": "Sains Data",
                        "jenjang": "S1",
                        "dept": "Dept. Statistika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Fokus mengolah big data menggunakan statistik + pemrograman + machine learning (calon Data Scientist).",
                        "awam": (
                            "Gabungan antara Statistika dan Coding untuk mengolah data super banyak (jutaan baris) "
                            "menggunakan AI/Machine Learning agar menghasilkan prediksi cerdas."
                        ),
                        "analogi": (
                            "Kenapa FYP TikTok atau rekomendasi film Netflix bisa pas banget sama seleramu? "
                            "Karena ada Data Scientist yang melatih algoritma dari jutaan data tontonan pengguna."
                        ),
                        "belajar": [
                            "Pemrograman untuk data (Python, SQL) dan pengolahan Big Data",
                            "Machine Learning & kecerdasan buatan untuk prediksi",
                            "Visualisasi data dan bercerita lewat data untuk bisnis",
                        ],
                        "cocok": "Kamu yang suka data + tertarik coding, tapi tidak melulu ingin bikin aplikasi dari nol.",
                        "karier": "Data Scientist, Machine Learning Engineer, Data Engineer, Business Intelligence Analyst.",
                        "kw": "big data ai coding machine learning python",
                    },
                    {
                        "name": "Sains Aktuaria",
                        "jenjang": "S1",
                        "dept": "Dept. Aktuaria",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": '"Matematikanya dunia keuangan & asuransi"—menghitung risiko finansial, premi asuransi, dana pensiun, dan risiko bencana.',
                        "awam": (
                            "Jurusan 'peramal risiko keuangan' pakai matematika dan peluang. Lulusannya menentukan "
                            "berapa harga asuransi yang adil dan bagaimana perusahaan keuangan aman dari kebangkrutan."
                        ),
                        "analogi": (
                            "Kenapa biaya asuransi kesehatan orang umur 20 tahun beda dengan umur 55 tahun? "
                            "Aktuaris yang menghitung peluang risikonya sampai keluar angka yang pas!"
                        ),
                        "belajar": [
                            "Matematika keuangan, peluang, dan statistika risiko",
                            "Perhitungan premi asuransi, dana pensiun, dan investasi",
                            "Manajemen risiko perbankan dan bencana",
                        ],
                        "cocok": "Kamu yang jago Matematika, tertarik dunia keuangan/bank/asuransi, dan mengincar profesi bergaji tinggi.",
                        "karier": "Aktuaris (profesi bersertifikasi khusus), Risk Manager perbankan, Analis Investasi, Konsultan Keuangan.",
                        "kw": "aktuaria asuransi keuangan finansial risiko bank uang",
                    },
                ],
            },
        ],
    },
    {
        "id": "ftirs",
        "code": "FTIRS",
        "aliases": ["ftirs", "indsys"],
        "emoji": "⚙️",
        "tagline": "Mesin, Pabrik, Energi & Industri",
        "nick": "INDSYS",
        "name": "Fakultas Teknologi Industri dan Rekayasa Sistem",
        "meta": "5 Dept • 7 Prodi S1",
        "color": "#B91C1C",
        "summary": "Segala hal yang bikin pabrik & industri berjalan efisien, aman, dan maju.",
        "pitch": (
            "Bayangkan sebuah pabrik modern. Semua yang bikin pabrik itu jalan ada di FTIRS! "
            "Kita bagi jadi 3: bahan & prosesnya, mesin & sistem kontrolnya, serta manajemen sistem industrinya."
        ),
        "diff": (
            "Kimia (FSAD) di skala lab → Teknik Kimia (FTIRS) di skala pabrik. "
            "Teknik Mesin bikin mesinnya → Teknik Industri mengatur sistem orang + mesin + alur kerjanya."
        ),
        "tags": ["pabrik", "mesin", "energi"],
        "groups": [
            {
                "title": "A. Bahan, Proses Kimia & Pangan",
                "items": [
                    {
                        "name": "Teknik Kimia",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Kimia",
                        "mapel_snbp": "Kimia, Matematika",
                        "note": "",
                        "desc": "Merancang proses pabrik untuk mengubah bahan mentah jadi produk jadi berskala besar (BBM, pupuk, plastik, kosmetik).",
                        "awam": (
                            "Kalau Kimia murni bikin resep di gelas ukur lab, Teknik Kimia merancang pabrik raksasanya "
                            "agar produk itu bisa diproduksi berton-ton setiap hari dengan aman dan hemat biaya."
                        ),
                        "analogi": (
                            "Mengubah minyak bumi mentah jadi bensin Pertamax, atau sawit jadi minyak goreng dan sabun "
                            "dalam skala jutaan botol per bulan—itu kerjaan Insinyur Teknik Kimia."
                        ),
                        "belajar": [
                            "Aliran fluida, perpindahan panas, dan desain alat proses pabrik (reaktor, tangki)",
                            "Cara mengolah bahan mentah jadi produk massal secara efisien",
                            "Pengolahan limbah pabrik dan energi hijau (biofuel, hidrogen)",
                        ],
                        "cocok": "Kamu yang suka Matematika + Fisika + Kimia, dan pengen kerja di industri energi, petrokimia, atau FMCG.",
                        "karier": "Process Engineer (Pertamina, Freeport, Unilever, Petrokimia), Plant Manager, Energy Consultant.",
                        "kw": "pabrik proses minyak petrokimia bbm sabun",
                    },
                    {
                        "name": "Teknik Pangan",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Kimia",
                        "mapel_snbp": "Kimia, Biologi",
                        "note": "",
                        "desc": "Merancang proses produksi, pengawetan, keamanan (food safety), dan inovasi produk pangan skala industri.",
                        "awam": (
                            "Belajar teknologi di balik makanan dan minuman kemasan—gimana cara memproduksi, mengemas, "
                            "dan mengawetkannya secara aman supaya awet berbulan-bulan tanpa hilang gizinya."
                        ),
                        "analogi": (
                            "Kenapa susu UHT bisa awet di suhu ruang tanpa pengawet, atau gimana keripik tetap renyah "
                            "sampai ke tanganmu? Semua dirancang lewat proses Teknik Pangan."
                        ),
                        "belajar": [
                            "Teknologi pengolahan, pengawetan, dan pengemasan makanan",
                            "Keamanan pangan (Food Safety), higienitas, dan standar halal/BPOM",
                            "Inovasi produk makanan sehat dan mesin produksi pangan",
                        ],
                        "cocok": "Kamu yang suka dunia kuliner/makanan tapi dari sisi sains, mesin produksi, dan inovasi produk.",
                        "karier": "R&D/Process Engineer di perusahaan makanan & minuman (Indofood, Nestle, Danone), Food Safety Auditor.",
                        "kw": "makanan minuman food safety pabrik kuliner gizi",
                    },
                    {
                        "name": "Teknik Material",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Material dan Metalurgi",
                        "mapel_snbp": "Fisika",
                        "note": "",
                        "desc": "Memilih, menguji, dan menciptakan bahan/logam/polimer/komposit (bodi pesawat, baterai, logam tahan karat).",
                        "awam": (
                            "Belajar tentang 'bahan pembuat segala benda'—mulai dari logam, plastik super kuat, keramik, "
                            "sampai baterai kendaraan listrik—biar benda itu ringan, kuat, dan nggak gampang rusak/karatan."
                        ),
                        "analogi": (
                            "Kenapa layar HP sekarang tahan gores, atau kenapa badan pesawat ringan tapi kuat banget "
                            "nahan tekanan udara? Karena pemilihan dan rekayasa materialnya tepat!"
                        ),
                        "belajar": [
                            "Sifat logam (metalurgi), plastik/polimer, keramik, dan komposit",
                            "Cara mencegah karat (korosi) dan menganalisis kenapa benda bisa patah",
                            "Teknologi pengolahan tambang (smelter) dan material baterai EV",
                        ],
                        "cocok": "Kamu yang penasaran sama bahan pembuat gadget, pesawat, mobil listrik, atau industri tambang.",
                        "karier": "Metallurgist (tambang/smelter), Material/Corrosion Engineer (migas & otomotif), R&D baterai & manufaktur.",
                        "kw": "metalurgi logam baterai bahan komposit tambang smelter karat pabrik",
                    },
                ],
            },
            {
                "title": "B. Mesin, Kontrol & Keselamatan",
                "items": [
                    {
                        "name": "Teknik Mesin",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Mesin",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "",
                        "desc": "Merancang dan mengoptimalkan mesin, otomotif, pembangkit energi, hingga manufaktur.",
                        "awam": (
                            "Bukan bengkel servis motor! Teknik Mesin belajar merancang segala sesuatu yang bergerak "
                            "dan menghasilkan tenaga—dari mesin mobil, turbin pesawat, robot industri, sampai pembangkit listrik."
                        ),
                        "analogi": (
                            "Kalau kamu lihat mobil listrik, AC gedung, atau lengan robot di pabrik mobil, anak Teknik Mesin "
                            "yang menghitung kekuatan rangka, sistem pendingin, dan mekanisme geraknya."
                        ),
                        "belajar": [
                            "Desain 3D mesin (CAD), mekanika gerak, dan kekuatan struktur mesin",
                            "Termodinamika & energi (mesin bakar, turbin, pembangkit listrik, AC)",
                            "Proses manufaktur dan pembuatan komponen industri",
                        ],
                        "cocok": "Kamu yang suka Fisika mekanika, penasaran sama cara kerja kendaraan/mesin, dan suka merancang alat.",
                        "karier": "Mechanical Engineer (otomotif, alat berat, migas, pembangkit listrik), Product Designer, Maintenance Manager.",
                        "kw": "otomotif mobil motor manufaktur energi mesin pabrik",
                    },
                    {
                        "name": "Rekayasa Keselamatan Proses",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Mesin",
                        "mapel_snbp": "Fisika",
                        "note": "",
                        "desc": "Merancang sistem keamanan & manajemen risiko di industri berisiko tinggi (kilang minyak, petrokimia) agar bebas kecelakaan.",
                        "awam": (
                            "Jurusan spesialis 'pelindung nyawa & aset' di pabrik berisiko tinggi seperti kilang minyak "
                            "dan pabrik kimia supaya tidak terjadi kebakaran, kebocoran gas, atau ledakan."
                        ),
                        "analogi": (
                            "Di kilang minyak, satu kesalahan kecil bisa fatal. Lulusan jurusan ini merancang alarm otomatis, "
                            "katup pengaman, dan prosedur darurat agar pabrik tetap aman 24 jam."
                        ),
                        "belajar": [
                            "Identifikasi bahaya kebakaran, ledakan, dan kebocoran bahan beracun",
                            "Desain sistem pengaman otomatis dan mitigasi risiko industri",
                            "Standar keselamatan kerja (K3/HSE) tingkat internasional",
                        ],
                        "cocok": "Kamu yang teliti, peduli keselamatan, dan tertarik kerja di sektor migas, tambang, atau pabrik besar.",
                        "karier": "Process Safety Engineer, HSE (Health, Safety & Environment) Specialist di perusahaan migas & manufaktur.",
                        "kw": "k3 safety hse kilang minyak risiko kecelakaan pabrik",
                    },
                    {
                        "name": "Teknik Fisika",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Fisika",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "",
                        "desc": "Jembatan fisika ke rekayasa praktis—fokus pada sensor/instrumentasi industri, akustik/pencahayaan bangunan, energi terbarukan, dan kontrol otomatis.",
                        "awam": (
                            "Jurusan teknik yang paling serba bisa: memakai ilmu fisika untuk bikin sensor pintar, "
                            "sistem kontrol otomatis pabrik, gedung hemat energi, sampai tata suara ruangan konser."
                        ),
                        "analogi": (
                            "Gimana suhu ruangan mall bisa otomatis dingin pas rame dan hemat listrik pas sepi, atau gimana "
                            "studio bioskop suaranya jernih tanpa gema? Itu aplikasi Teknik Fisika!"
                        ),
                        "belajar": [
                            "Sensor, alat ukur industri, dan sistem kontrol otomatis",
                            "Fisika bangunan (tata suara/akustik, pencahayaan, gedung hijau)",
                            "Energi terbarukan (panel surya, manajemen energi) dan fotonika",
                        ],
                        "cocok": "Kamu yang suka Fisika terapan tapi pengen ruang lingkup luas—bisa masuk pabrik, energi, maupun smart building.",
                        "karier": "Instrumentation & Control Engineer, Energy Auditor, Acoustic/Building Engineer, Automation Specialist.",
                        "kw": "sensor kontrol otomasi energi akustik smart building pabrik",
                    },
                ],
            },
            {
                "title": "C. Sistem & Manajemen Industri",
                "items": [
                    {
                        "name": "Teknik Industri",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Sistem dan Industri",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": '"Otak efisiensi pabrik"—mengatur alur produksi, rantai pasok (supply chain), ergonomi manusia, dan biaya agar operasional seefisien mungkin.',
                        "awam": (
                            "Campuran antara Teknik dan Manajemen Bisnis! Fokusnya bikin sistem kerja (orang, mesin, "
                            "waktu, dan uang) jadi secepat, semurah, dan senyaman mungkin tanpa banyak pemborosan."
                        ),
                        "analogi": (
                            "Kenapa restoran cepat saji bisa menyajikan burger dalam 2 menit, atau paket e-commerce bisa "
                            "sampai besoknya padahal dari luar kota? Itu hasil rancangan alur kerja & logistik anak Teknik Industri!"
                        ),
                        "belajar": [
                            "Manajemen produksi, rantai pasok (supply chain), dan logistik",
                            "Ergonomi (bikin tempat kerja/produk nyaman dipakai manusia)",
                            "Analisis biaya, kualitas layanan, dan pengambilan keputusan bisnis",
                        ],
                        "cocok": "Kamu yang suka teknik tapi juga suka ngobrol, mengatur orang, bisnis, dan memecahkan masalah efisiensi.",
                        "karier": "Supply Chain Manager, Operations Manager, Management Consultant, Product Manager, Business Analyst.",
                        "kw": "manajemen efisiensi bisnis supply chain logistik pabrik",
                    },
                ],
            },
        ],
    },
    {
        "id": "ftspk",
        "code": "FTSPK",
        "aliases": ["ftspk", "civplan", "f-civplan"],
        "emoji": "🏗️",
        "tagline": "Bangunan, Tata Kota & Kebumian",
        "nick": "CIVPLAN",
        "name": "Fakultas Teknik Sipil, Perencanaan, dan Kebumian",
        "meta": "6 Dept • 7 Prodi S1",
        "color": "#B45309",
        "summary": "Merancang bangunan, menata kota & lingkungan, memetakan bumi, sampai pertambangan berkelanjutan.",
        "pitch": (
            "FTSPK itu urusannya tentang tempat tinggal kita di bumi. Gampangnya dibagi 3: "
            "yang merancang & membangun, yang menata kota & lingkungannya, dan yang memetakan, mengintip isi bumi, serta mengelola tambang."
        ),
        "diff": (
            "Arsitektur fokus desain & estetika bangunan → Sipil fokus kekuatan konstruksinya → "
            "PWK menata satu kota. Di sisi kebumian: Geomatika = peta permukaan; Geofisika = 'USG' isi bawah tanah; "
            "Teknik Pertambangan = proses mengambil & mengelola sumber daya mineralnya secara aman & ramah lingkungan."
        ),
        "tags": ["bangunan", "bumi", "lingkungan", "tambang"],
        "groups": [
            {
                "title": "A. Merancang & Membangun",
                "items": [
                    {
                        "name": "Arsitektur",
                        "jenjang": "S1",
                        "dept": "Dept. Arsitektur",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Merancang bentuk, estetika, fungsi ruang, dan kenyamanan bangunan.",
                        "awam": (
                            "Merancang bangunan—mulai dari rumah, kafe, mall, sampai gedung pencakar langit—supaya "
                            "bentuknya keren, adem, terang alami, dan nyaman dipakai manusia."
                        ),
                        "analogi": (
                            "Kalau bikin rumah impian, Arsitek adalah orang yang menggambar denah ruangan, fasad depan, "
                            "arah matahari masuk, sampai nuansa estetik bangunannya."
                        ),
                        "belajar": [
                            "Sketsa, desain 3D bangunan, dan pembuatan maket",
                            "Tata ruang, pencahayaan, sirkulasi udara, dan estetika bangunan",
                            "Arsitektur berkelanjutan (bangunan ramah lingkungan)",
                        ],
                        "cocok": "Kamu yang punya jiwa seni/desain, suka gambar atau mengamati gedung keren, dan teliti soal ruang.",
                        "karier": "Arsitek profesional, Urban Designer, Developer Properti, Konsultan Bangunan Hijau.",
                        "kw": "desain gambar gedung rumah estetika bangunan",
                    },
                    {
                        "name": "Teknik Sipil",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Sipil",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "",
                        "desc": "Menghitung kekuatan struktur, fondasi, jembatan, gedung, jalan, dan bendungan agar kokoh dan aman.",
                        "awam": (
                            "Kalau Arsitek bikin desainnya cantik, Teknik Sipil yang menghitung tulang-belulangnya "
                            "(beton, baja, fondasi) biar gedung, jembatan, dan jalan tol nggak roboh walau kena gempa!"
                        ),
                        "analogi": (
                            "Lihat Jembatan Suramadu, jalan tol layang, atau stadion megah? Anak Teknik Sipil yang "
                            "menghitung kekuatan tiang, tanah di bawahnya, sampai jadwal pengerjaan proyeknya."
                        ),
                        "belajar": [
                            "Perhitungan kekuatan beton, baja, dan struktur tahan gempa",
                            "Rekayasa fondasi tanah, jalan raya, jembatan, dan bendungan",
                            "Manajemen proyek konstruksi (biaya, waktu, dan pengawasan lapangan)",
                        ],
                        "cocok": "Kamu yang kuat di Matematika/Fisika, suka proyek besar di lapangan, dan bangga lihat bangunan berdiri kokoh.",
                        "karier": "Civil/Structural Engineer, Project Manager (WIKA, Adhi Karya, kontraktor swasta), Konsultan Infrastruktur.",
                        "kw": "konstruksi jembatan jalan gedung proyek bangunan beton",
                    },
                ],
            },
            {
                "title": "B. Menata Kota & Lingkungan",
                "items": [
                    {
                        "name": "Perencanaan Wilayah dan Kota (PWK)",
                        "jenjang": "S1",
                        "dept": "Dept. Perencanaan Wilayah dan Kota",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Mengatur tata ruang skala besar—penempatan permukiman, industri, transportasi umum, dan ruang terbuka hijau.",
                        "awam": (
                            "Jurusan 'perancang kota' (kayak main game Cities: Skylines di dunia nyata!). Kamu mengatur "
                            "di mana area rumah, taman, pabrik, dan rute MRT/bus agar kota nggak macet dan bebas banjir."
                        ),
                        "analogi": (
                            "Pernah kesal lihat kota macet parah atau daerah rumah tiba-tiba kebanjiran? Anak PWK yang "
                            "merancang tata kota jangka panjang supaya kota lebih layak huni."
                        ),
                        "belajar": [
                            "Perencanaan tata ruang kota, desa, dan kawasan wisata",
                            "Sistem transportasi umum, perumahan, dan ruang terbuka hijau",
                            "Pemetaan digital (GIS), kebijakan publik, dan analisis sosial-ekonomi kota",
                        ],
                        "cocok": "Kamu yang tertarik gabungan sosial + teknis, suka mengamati masalah kota, dan peduli transportasi/tata ruang.",
                        "karier": "Urban Planner (pemerintah/Bappenas/swasta), Konsultan Properti & Kawasan, Analis Transportasi.",
                        "kw": "planologi tata ruang kota transportasi macet bangunan",
                    },
                    {
                        "name": "Teknik Lingkungan",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Lingkungan",
                        "mapel_snbp": "Biologi",
                        "note": "",
                        "desc": "Mengatasi masalah air bersih, pengolahan limbah, polusi udara, dan sanitasi lingkungan.",
                        "awam": (
                            "Dokternya lingkungan hidup! Belajar merancang sistem teknis agar air kotor bisa jadi air "
                            "bersih, sampah dan limbah pabrik terkelola, serta udara kota nggak tercemar."
                        ),
                        "analogi": (
                            "Gimana caranya air sungai yang keruh diolah PDAM jadi air bersih di rumahmu, atau limbah cair "
                            "pabrik dibersihkan dulu sebelum dibuang? Itu rancangan anak Teknik Lingkungan."
                        ),
                        "belajar": [
                            "Teknologi pengolahan air bersih dan air limbah (IPAL)",
                            "Manajemen sampah, daur ulang, dan pengendalian polusi udara",
                            "Audit lingkungan (AMDAL) dan prinsip keberlanjutan (ESG)",
                        ],
                        "cocok": "Kamu yang peduli bumi & isu iklim, suka sains/kimia terapan, dan ingin memberi dampak langsung bagi masyarakat.",
                        "karier": "Environmental Engineer, ESG/Sustainability Specialist di perusahaan besar, Konsultan AMDAL, PDAM/KLHK.",
                        "kw": "limbah air bersih polusi hijau sampah lingkungan bumi",
                    },
                ],
            },
            {
                "title": "C. Kebumian, Pemetaan & Pertambangan",
                "items": [
                    {
                        "name": "Teknik Geomatika",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Geomatika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Memetakan permukaan bumi pakai satelit, GPS, drone, dan GIS (peta digital, batas wilayah, pemetaan lahan).",
                        "awam": (
                            "Belajar membuat peta super akurat menggunakan satelit, drone, dan laser 3D—mulai dari peta "
                            "Google Maps, batas tanah resmi, sampai pemetaan kawasan hutan dan laut."
                        ),
                        "analogi": (
                            "Sebelum membangun Ibu Kota baru atau jalan tol, harus diukur dulu bentuk tanah, kemiringan, "
                            "dan batas wilayahnya pakai drone dan satelit. Itu tugas Teknik Geomatika!"
                        ),
                        "belajar": [
                            "Pemetaan pakai satelit (penginderaan jauh), GPS presisi, dan drone",
                            "Sistem Informasi Geografis (GIS) untuk bikin peta digital interaktif",
                            "Pengukuran batas lahan/pertanahan dan pemetaan dasar laut (hidrografi)",
                        ],
                        "cocok": "Kamu yang suka teknologi peta/drone/satelit, senang kombinasi kerja lapangan dan olah data digital.",
                        "karier": "GIS Specialist, Surveyor Pemetaan (BPN, BIG, perusahaan tambang/konstruksi), Analis Geospasial (Gojek/Grab/tech).",
                        "kw": "geodesi peta drone satelit gis bumi maps",
                    },
                    {
                        "name": "Teknik Geofisika",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Geofisika",
                        "mapel_snbp": "Fisika",
                        "note": "",
                        "desc": '"USG-nya bumi"—melihat bawah permukaan bumi pakai gelombang fisika untuk mencari minyak/gas, panas bumi, mineral, atau mitigasi gempa.',
                        "awam": (
                            "Belajar 'mengintip isi perut bumi' tanpa harus menggali dulu, pakai gelombang getaran dan "
                            "magnet—untuk mencari cadangan minyak, panas bumi, tambang, sampai memantau potensi gempa."
                        ),
                        "analogi": (
                            "Sama kayak dokter pakai USG buat lihat isi perut manusia, Geofisika pakai gelombang seismik "
                            "buat lihat ada minyak, gas, atau patahan gempa di kedalaman kilometer bawah tanah."
                        ),
                        "belajar": [
                            "Eksplorasi bawah tanah dengan gelombang seismik, gravitasi, dan magnet",
                            "Pencarian sumber energi (migas, panas bumi/geothermal) dan mineral",
                            "Analisis mitigasi bencana gempa bumi, tsunami, dan gunung berapi",
                        ],
                        "cocok": "Kamu yang suka Fisika + Geografi/Kebumian, berjiwa petualang, dan tertarik dunia energi/tambang/BMKG.",
                        "karier": "Geophysicist (Pertamina, Chevron, Star Energy Geothermal, perusahaan tambang), Analis BMKG/PVMBG.",
                        "kw": "minyak tambang gempa bumi eksplorasi geothermal gunung",
                    },
                    {
                        "name": "Teknik Pertambangan",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Geomatika",
                        "mapel_snbp": "Fisika",
                        "note": "",
                        "desc": "Merancang eksplorasi dan penambangan mineral/energi secara efisien, aman, dan berkelanjutan (green mining) dengan dukungan AI dan sistem otonom.",
                        "awam": (
                            "Kalau Geofisika mencari lokasi mineral di bawah tanah, Teknik Pertambangan merancang cara "
                            "mengambilnya (seperti nikel untuk baterai EV, tembaga, atau batubara) secara aman, modern, dan memulihkan lahannya kembali."
                        ),
                        "analogi": (
                            "Baterai mobil listrik dan kabel HP butuh nikel dan tembaga. Anak Teknik Pertambangan "
                            "merancang tambang modern—bahkan pakai truk otonom dan AI—biar hasil tambang optimal tanpa merusak alam."
                        ),
                        "belajar": [
                            "Metode eksplorasi, penambangan terbuka/bawah tanah, dan geoteknik batuan",
                            "Pertambangan berkelanjutan (green mining), K3 tambang, dan reklamasi lahan",
                            "Pemanfaatan AI, data geospasial, dan autonomous system di dunia tambang",
                        ],
                        "cocok": "Kamu yang suka kerja lapangan berskala besar, tertarik sektor energi & mineral strategis, serta peduli tambang ramah lingkungan.",
                        "karier": "Mining Engineer (Freeport, Antam, Vale, Adaro), Konsultan Tambang, Mining Data Scientist, HSE Tambang.",
                        "kw": "tambang mineral nikel batubara green mining energi bumi ai autonomous",
                    },
                ],
            },
        ],
    },
    {
        "id": "ftk",
        "code": "FTK",
        "aliases": ["ftk", "martech"],
        "emoji": "⚓",
        "tagline": "Kapal, Laut & Logistik Maritim",
        "nick": "MARTECH",
        "name": "Fakultas Teknologi Kelautan",
        "meta": "4 Dept • 5 Prodi S1",
        "color": "#0C4A6E",
        "summary": "Semua teknologi laut: kapal, rig lepas pantai, dan logistik pelayaran.",
        "pitch": (
            "Ini salah satu ciri khas paling ikonik dari ITS! Di FTK ada 3 fokus besar: "
            "kapalnya, bangunan di tengah lautnya, dan bisnis/logistik pelayarannya."
        ),
        "diff": (
            "Perkapalan = bodi/desain kapal; Sistem Perkapalan = mesin/jeroan kapal; "
            "Kelautan & Lepas Pantai = pelabuhan & rig di laut; Transportasi Laut = logistik & bisnis pengirimannya."
        ),
        "tags": ["laut", "kapal", "energi"],
        "groups": [
            {
                "title": "A. Kapal & Mesinnya",
                "items": [
                    {
                        "name": "Teknik Perkapalan",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Perkapalan",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "",
                        "desc": "Merancang badan/struktur kapal, bentuk lambung, stabilitas, dan proses galangan kapalnya.",
                        "awam": (
                            "Arsitek sekaligus perancang bodi kapal! Belajar gimana caranya besi raksasa seberat ribuan "
                            "ton bisa mengapung stabil, nggak gampang terbalik diterjang ombak, dan hemat bahan bakar."
                        ),
                        "analogi": (
                            "Bayangkan kapal pesiar mewah, kapal perang TNI AL, atau kapal kargo raksasa—anak Teknik "
                            "Perkapalan yang mendesain bentuk badan, ruangan, dan cara membangunnya di galangan."
                        ),
                        "belajar": [
                            "Desain bentuk lambung kapal, keseimbangan (stabilitas), dan hidrodinamika",
                            "Perhitungan kekuatan struktur baja/aluminium badan kapal",
                            "Proses pembangunan dan perbaikan kapal di galangan (shipyard)",
                        ],
                        "cocok": "Kamu yang suka desain teknik, Fisika mekanika, dan pengen berkarier di industri maritim global.",
                        "karier": "Naval Architect, Ship Designer, Shipyard Engineer (PT PAL, galangan internasional), Surveyor Klasifikasi Kapal.",
                        "kw": "kapal laut desain bodi galangan naval",
                    },
                    {
                        "name": "Teknik Sistem Perkapalan",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Sistem Perkapalan",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "Tersedia jalur Joint Degree (Gelar Ganda ITS–Wismar University, Jerman)",
                        "desc": 'Merancang "jeroan" kapal—mesin penggerak, sistem kelistrikan, perpipaan, pendingin, dan bahan bakar kapal.',
                        "awam": (
                            "Kalau Perkapalan bikin badannya, Sistem Perkapalan bikin 'organ dalamnya': mesin pendorong, "
                            "pembangkit listrik di atas kapal, sistem AC, pipa air, sampai sistem bahan bakarnya."
                        ),
                        "analogi": (
                            "Kapal di tengah samudra itu seperti kota terapung yang harus punya listrik, air bersih, dan "
                            "mesin sendiri tanpa nyambung ke darat. Jurusan inilah yang merancang semua sistem itu!"
                        ),
                        "belajar": [
                            "Mesin penggerak utama kapal dan baling-baling (propulsi)",
                            "Sistem perpipaan, kelistrikan, pendingin, dan pemadam kebakaran di kapal",
                            "Perawatan mesin kapal dan teknologi kapal ramah lingkungan",
                        ],
                        "cocok": "Kamu yang suka Teknik Mesin/Elektro tapi ingin jalur lebih spesifik ke dunia maritim & energi.",
                        "karier": "Marine Engineer, Superintendent kapal, Engineer di perusahaan pelayaran/migas lepas pantai/pembangkit.",
                        "kw": "mesin kapal marine engineering listrik pipa laut joint degree gelar ganda jerman",
                    },
                ],
            },
            {
                "title": "B. Bangunan Laut & Lepas Pantai",
                "items": [
                    {
                        "name": "Teknik Kelautan",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Kelautan",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "",
                        "desc": "Merancang bangunan di pesisir dan laut (pelabuhan, pemecah gelombang, dermaga, energi laut).",
                        "awam": (
                            "Teknik Sipil versi laut dan pantai! Merancang pelabuhan, dermaga, tembok pemecah ombak "
                            "biar pantai nggak abrasi, sampai pembangkit listrik tenaga gelombang laut."
                        ),
                        "analogi": (
                            "Kenapa kapal besar bisa bersandar tenang di pelabuhan walau di luar ombaknya tinggi? "
                            "Karena ada bangunan pemecah gelombang dan dermaga yang dirancang anak Teknik Kelautan."
                        ),
                        "belajar": [
                            "Karakteristik ombak, arus laut, pasang surut, dan garis pantai",
                            "Desain pelabuhan, dermaga, dan pelindung pantai dari abrasi",
                            "Teknologi energi terbarukan dari laut (ombak, arus, angin laut)",
                        ],
                        "cocok": "Kamu yang suka bangunan/konstruksi tapi tertarik dengan tantangan laut dan pesisir.",
                        "karier": "Coastal/Ocean Engineer, Pelindo, Konsultan Pelabuhan & Reklamasi, Engineer Energi Laut.",
                        "kw": "pelabuhan pesisir dermaga ocean ombak pantai laut kapal",
                    },
                    {
                        "name": "Teknik Lepas Pantai",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Kelautan",
                        "mapel_snbp": "Fisika, Matematika",
                        "note": "",
                        "desc": "Spesialis struktur di tengah laut dalam—anjungan minyak/gas (offshore rig), struktur terapung, dan pipa bawah laut.",
                        "awam": (
                            "Merancang bangunan raksasa yang berdiri atau mengapung di tengah laut dalam—seperti anjungan "
                            "pengeboran minyak/gas (offshore rig), turbin angin lepas pantai, dan pipa bawah laut."
                        ),
                        "analogi": (
                            "Pernah lihat menara pengeboran minyak di tengah lautan lepas yang tetap kokoh diterjang badai? "
                            "Jurusan inilah spesialis yang mendesain struktur dan pipa bawah lautnya!"
                        ),
                        "belajar": [
                            "Desain struktur anjungan minyak & gas (fixed & floating platform)",
                            "Rekayasa pipa bawah laut (subsea pipeline) dan kabel laut",
                            "Analisis beban badai, gelombang ekstrem, dan keselamatan offshore",
                        ],
                        "cocok": "Kamu yang tangguh, suka Fisika/struktur menantang, dan mengincar karier internasional di migas/energi lepas pantai.",
                        "karier": "Offshore Structural Engineer, Subsea Engineer (Pertamina Hulu, Petronas, Shell, McDermott).",
                        "kw": "offshore rig minyak gas laut dalam pipa energi bangunan",
                    },
                ],
            },
            {
                "title": "C. Bisnis & Logistik Pelayaran",
                "items": [
                    {
                        "name": "Teknik Transportasi Laut",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Transportasi Laut",
                        "mapel_snbp": "Matematika, Fisika",
                        "note": "",
                        "desc": "Mengatur manajemen pelabuhan, rute pelayaran, pengiriman kargo/kontainer, dan bisnis maritim.",
                        "awam": (
                            "Belajar sisi bisnis, manajemen, dan logistik dunia laut—bagaimana mengirim jutaan kontainer "
                            "barang antar pulau dan antar negara lewat kapal supaya cepat, lancar, dan untung."
                        ),
                        "analogi": (
                            "Hampir 90% barang impor (sepatu, HP, bahan baku) datang ke Indonesia lewat kapal kontainer. "
                            "Anak Transportasi Laut yang mengatur jadwal kapal, operasional pelabuhan, dan rantai pasoknya."
                        ),
                        "belajar": [
                            "Manajemen operasional pelabuhan dan terminal peti kemas",
                            "Ekonomi maritim, bisnis pelayaran, dan hukum laut/ekspor-impor",
                            "Optimasi rute kapal dan logistik antar pulau (Tol Laut)",
                        ],
                        "cocok": "Kamu yang suka bisnis, manajemen, dan logistik tapi mau punya keahlian spesifik di sektor maritim.",
                        "karier": "Maritime Logistics Manager, Port Operations (Pelindo), Freight Forwarding, Shipping Analyst.",
                        "kw": "logistik kargo pelabuhan bisnis maritim ekspor impor kapal",
                    },
                ],
            },
        ],
    },
    {
        "id": "fteic",
        "code": "FTEIC",
        "aliases": ["fteic", "ft-eic", "electics"],
        "emoji": "💻",
        "tagline": "Elektro, Robot, Software & AI",
        "nick": "ELECTICS",
        "name": "Fakultas Teknologi Elektro dan Informatika Cerdas",
        "meta": "6 Dept • 10 Prodi S1",
        "color": "#4338CA",
        "summary": "Dunia listrik, robot/hardware, software, AI, keamanan siber, sampai bisnis IT.",
        "pitch": (
            "FTEIC ini fakultas dengan prodi S1 terbanyak di ITS: 6 departemen, 10 prodi! "
            "Biar gampang diingat, cukup bagi jadi 2 kubu besar: Hardware & Sinyal (yang kelihatan fisiknya/listriknya) "
            "dan Software, AI & Bisnis Digital (yang main di kode, data, dan sistem)."
        ),
        "diff": (
            "Elektro = listrik/kontrol; Tekkom = hardware + coding alat/IoT. "
            "Informatika = core coding & ilmu komputer; RPL = bikin software end-to-end; RKA = spesialis AI. "
            "Sistem Informasi = IT + bisnis; Teknologi Informasi = infrastruktur IT, cloud & cybersecurity."
        ),
        "tags": ["coding", "hardware", "ai", "kesehatan"],
        "groups": [
            {
                "title": "A. Hardware, Listrik, Sinyal & Medis",
                "items": [
                    {
                        "name": "Teknik Elektro",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Elektro",
                        "mapel_snbp": "Matematika, Fisika",
                        "note": "",
                        "desc": "Induknya kelistrikan—belajar arus kuat (pembangkit/jaringan listrik), elektronika, robotika, hingga sistem kontrol.",
                        "awam": (
                            "Bukan cuma pasang kabel rumah! Teknik Elektro belajar dari skala raksasa (pembangkit & "
                            "jaringan listrik PLN, mobil listrik) sampai skala mikro (chip elektronik dan robot cerdas)."
                        ),
                        "analogi": (
                            "Dari gardu listrik yang bikin kotamu menyala sampai sirkuit otak di dalam drone dan robot "
                            "kompetisi ITS—semuanya berakar dari Teknik Elektro."
                        ),
                        "belajar": [
                            "Sistem tenaga listrik (pembangkit, transmisi, energi terbarukan)",
                            "Rangkaian elektronika, mikrokontroler, dan desain PCB/chip",
                            "Sistem kontrol otomatis dan robotika",
                        ],
                        "cocok": "Kamu yang suka Fisika listrik, oprek barang elektronik, robot, atau tertarik dunia energi listrik.",
                        "karier": "Electrical Engineer (PLN, Siemens, Schneider), Robotics/Control Engineer, Hardware/Semiconductor Engineer.",
                        "kw": "listrik robot elektronika kontrol pln hardware",
                    },
                    {
                        "name": "Teknik Telekomunikasi",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Elektro",
                        "mapel_snbp": "Matematika, Fisika",
                        "note": "",
                        "desc": "Fokus di teknologi komunikasi nirkabel, sinyal, antena, 5G/6G, satelit, dan jaringan telekomunikasi.",
                        "awam": (
                            "Belajar gimana suara, video, dan internet bisa terbang lewat udara (sinyal 5G, WiFi, satelit) "
                            "atau kabel fiber optik dengan super cepat dan nggak putus-putus."
                        ),
                        "analogi": (
                            "Pas kamu video call dari Surabaya ke Jakarta atau pakai internet satelit Starlink di tengah "
                            "hutan, ada insinyur Telekomunikasi yang merancang antena, frekuensi, dan jaringannya."
                        ),
                        "belajar": [
                            "Teknologi jaringan seluler (4G, 5G/6G), WiFi, dan fiber optik",
                            "Desain antena, radar, dan komunikasi satelit",
                            "Pengolahan sinyal suara, gambar, dan transmisi data",
                        ],
                        "cocok": "Kamu yang penasaran gimana sinyal internet & satelit bekerja dan suka Fisika gelombang/elektronika.",
                        "karier": "Telecom/Network Engineer (Telkomsel, Indosat, Huawei, Ericsson), Satellite Engineer, RF Engineer.",
                        "kw": "sinyal 5g jaringan satelit antena wifi internet",
                    },
                    {
                        "name": "Teknik Komputer",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Komputer",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Jembatan hardware dan software—bikin embedded system, mikrokontroler, IoT, robotika, dan arsitektur komputer.",
                        "awam": (
                            "Gabungan Teknik Elektro (alat fisik) dan Informatika (coding)! Fokus bikin perangkat pintar "
                            "(smart device) yang bisa merasakan lingkungan lewat sensor dan bergerak/bereaksi otomatis."
                        ),
                        "analogi": (
                            "Bikin smartwatch yang bisa ukur detak jantung, sistem kunci pintu pakai sidik jari, "
                            "drone otonom, atau mobil tanpa sopir—itu arena mainnya anak Teknik Komputer!"
                        ),
                        "belajar": [
                            "Pemrograman perangkat keras (Arduino, Raspberry Pi, embedded system)",
                            "Internet of Things (IoT), robotika, dan jaringan komputer",
                            "Arsitektur prosesor dan integrasi sensor dengan AI",
                        ],
                        "cocok": "Kamu yang suka ngoding TAPI juga pengen pegang alat fisik, sensor, dan robot (bukan cuma di layar laptop).",
                        "karier": "IoT Engineer, Embedded Systems Engineer, Robotics Engineer, Hardware/Firmware Developer.",
                        "kw": "iot robot hardware mikrokontroler embedded coding",
                    },
                    {
                        "name": "Teknik Biomedik",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Biomedik",
                        "mapel_snbp": "Fisika, Biologi",
                        "note": "",
                        "desc": "Merancang alat kesehatan berbasis elektronika & komputasi (EKG, tangan bionik/prostetik, alat pencitraan medis, sensor kesehatan).",
                        "awam": (
                            "Insinyur di balik alat-alat canggih rumah sakit! Kamu merancang perangkat medis seperti "
                            "alat rekam jantung, tangan robot bionik, hingga AI pembaca hasil rontgen/MRI."
                        ),
                        "analogi": (
                            "Kalau dokter yang memeriksa pasien, anak Teknik Biomedik yang merancang alat USG, ventilator, "
                            "atau kaki palsu canggih yang dipakai dokter untuk menolong pasien."
                        ),
                        "belajar": [
                            "Elektronika medis dan sensor tubuh manusia (detak jantung, otak, otot)",
                            "Pengolahan citra medis (rontgen, CT-Scan, MRI) pakai komputer/AI",
                            "Biomaterial dan desain alat bantu gerak (prostetik/bionik)",
                        ],
                        "cocok": "Kamu yang tertarik dunia kesehatan/medis tapi lebih suka bikin teknologi & alat dibanding jadi dokter.",
                        "karier": "Biomedical Engineer (GE Healthcare, Philips, Siemens Healthineers), R&D Alat Kesehatan, Teknisi Medis RS.",
                        "kw": "medis alat kesehatan rumah sakit bionik robot dokter",
                    },
                ],
            },
            {
                "title": "B. Software, AI, Data & Bisnis IT",
                "items": [
                    {
                        "name": "Teknik Informatika",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Informatika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Ilmu komputer inti—algoritma, pemrograman, jaringan, keamanan siber, hingga pengembangan aplikasi/sistem kompleks.",
                        "awam": (
                            "Jurusan 'inti dunia pemrograman & ilmu komputer'. Kamu belajar cara berpikir seperti komputer, "
                            "bikin algoritma yang cepat, dan membangun aplikasi, web, game, sampai sistem berskala besar."
                        ),
                        "analogi": (
                            "Semua aplikasi yang kamu pakai tiap hari—WhatsApp, Gojek, Mobile Legends, sampai mesin pencari "
                            "Google—dibangun dari fondasi ilmu Teknik Informatika."
                        ),
                        "belajar": [
                            "Algoritma, struktur data, dan berbagai bahasa pemrograman",
                            "Pengembangan aplikasi web, mobile, sistem operasi, dan database",
                            "Dasar kecerdasan buatan (AI), grafika komputer, dan keamanan siber",
                        ],
                        "cocok": "Kamu yang suka logika, penasaran bikin program/aplikasi/game, dan betah memecahkan bug lewat coding.",
                        "karier": "Software Engineer, Full-Stack/Backend Developer, Game Developer, Tech Lead di perusahaan teknologi.",
                        "kw": "coding programmer komputer aplikasi web game",
                    },
                    {
                        "name": "Rekayasa Perangkat Lunak (RPL)",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Informatika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Spesifik ke proses merancang, membangun, menguji, dan mengelola produk software/aplikasi skala besar secara sistematis.",
                        "awam": (
                            "Versi lebih fokus dari Informatika yang khusus mencetak 'arsitek & pembangun aplikasi profesional'—"
                            "bukan cuma bisa ngoding, tapi juga memastikan aplikasi rapi, bebas error, dan tahan jutaan pengguna."
                        ),
                        "analogi": (
                            "Bikin aplikasi untuk 10 orang itu gampang, tapi bikin aplikasi m-banking yang dipakai 20 juta "
                            "orang tanpa crash dan aman? Anak RPL belajar proses rekayasa dan pengujiannya dari nol sampai rilis."
                        ),
                        "belajar": [
                            "Arsitektur software, desain antarmuka (UI/UX), dan manajemen tim developer",
                            "Pengujian otomatis (Software Testing/QA) dan DevOps",
                            "Membangun produk aplikasi skala industri secara terstruktur",
                        ],
                        "cocok": "Kamu yang memang niat jadi pembuat aplikasi/software profesional dan suka kerja tim bikin produk digital.",
                        "karier": "Software Engineer, Mobile/Web App Developer, QA Engineer, Software Architect, Product Engineer.",
                        "kw": "software engineer aplikasi coding web mobile rpl",
                    },
                    {
                        "name": "Rekayasa Kecerdasan Artifisial (RKA)",
                        "jenjang": "S1",
                        "dept": "Dept. Teknik Informatika",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Fokus mendalami AI, machine learning, deep learning, computer vision, dan pembuatan sistem cerdas.",
                        "awam": (
                            "Jurusan khusus untuk mencetak pencipta AI (Kecerdasan Buatan)—mengajari komputer agar bisa "
                            "melihat (deteksi wajah/objek), memahami bahasa manusia (seperti ChatGPT), dan mengambil keputusan."
                        ),
                        "analogi": (
                            "Pernah kagum sama filter wajah, mobil yang bisa nyetir sendiri, atau chatbot pintar? "
                            "Di RKA kamu langsung mendalami cara melatih otak AI di balik semua itu!"
                        ),
                        "belajar": [
                            "Machine Learning, Deep Learning, dan Neural Networks",
                            "Computer Vision (komputer mengenali gambar/video) & NLP (bahasa manusia)",
                            "Matematika AI, pemrograman Python, dan etika penerapan AI",
                        ],
                        "cocok": "Kamu yang terpesona sama perkembangan AI, kuat di logika/Matematika, dan pengen jadi pionir teknologi masa depan.",
                        "karier": "AI Engineer, Machine Learning Scientist, Computer Vision Engineer, NLP Specialist.",
                        "kw": "ai kecerdasan buatan machine learning coding chatgpt rka",
                    },
                    {
                        "name": "Sistem Informasi",
                        "jenjang": "S1",
                        "dept": "Dept. Sistem Informasi",
                        "mapel_snbp": "Matematika Tingkat Lanjut, Bahasa Inggris",
                        "note": "",
                        "desc": "Jembatan antara IT dan Bisnis—menganalisis kebutuhan perusahaan, manajemen proyek IT, analisis data bisnis, dan sistem ERP.",
                        "awam": (
                            "50% IT + 50% Bisnis! Kamu jadi 'penerjemah' antara bos perusahaan yang butuh solusi bisnis "
                            "dengan tim programmer yang bikin aplikasinya, sekaligus mengolah data untuk strategi bisnis."
                        ),
                        "analogi": (
                            "Misalnya bank mau bikin fitur baru di aplikasi m-banking. Anak Sistem Informasi yang riset "
                            "kebutuhan nasabah, merancang alur sistemnya, mengatur proyeknya, dan memastikan bisnisnya cuan."
                        ),
                        "belajar": [
                            "Analisis proses bisnis perusahaan dan perancangan sistem IT",
                            "Manajemen proyek IT, database, dan sistem perusahaan (ERP)",
                            "Business Intelligence (olah data untuk keputusan bisnis) + dasar coding",
                        ],
                        "cocok": "Kamu yang pengen masuk dunia IT/tech tapi nggak mau full ngoding berat—lebih suka strategi, bisnis, dan komunikasi.",
                        "karier": "Business Analyst, Product Manager, IT Consultant (Big 4/Accenture), ERP Consultant, System Analyst.",
                        "kw": "bisnis it manajemen data erp product manager",
                    },
                    {
                        "name": "Inovasi Digital",
                        "jenjang": "S1",
                        "dept": "Dept. Sistem Informasi",
                        "mapel_snbp": "Matematika Tingkat Lanjut, Bahasa Inggris",
                        "note": "",
                        "desc": "Fokus menciptakan produk dan layanan digital baru berbasis teknologi, startup, dan transformasi digital bisnis.",
                        "awam": (
                            "Jurusan untuk calon kreator produk digital & pendiri startup! Belajar memadukan teknologi, "
                            "desain pengalaman pengguna, dan strategi bisnis untuk melahirkan layanan digital baru."
                        ),
                        "analogi": (
                            "Bagaimana ide sederhana seperti 'pesan ojek lewat HP' atau 'belajar online lewat video pendek' "
                            "dirancang jadi produk digital yang disukai jutaan orang? Itu yang dipelajari di Inovasi Digital."
                        ),
                        "belajar": [
                            "Design Thinking & riset kebutuhan pengguna untuk bikin produk digital",
                            "Model bisnis digital, manajemen inovasi, dan pengembangan startup",
                            "Prototyping produk digital dan transformasi digital perusahaan",
                        ],
                        "cocok": "Kamu yang kreatif, punya banyak ide aplikasi/startup, suka dunia teknologi sekaligus bisnis.",
                        "karier": "Digital Product Manager, Startup Founder, Innovation Strategist, UX Researcher, Digital Transformation Consultant.",
                        "kw": "startup produk digital bisnis inovasi kreatif it",
                    },
                    {
                        "name": "Teknologi Informasi",
                        "jenjang": "S1",
                        "dept": "Dept. Teknologi Informasi",
                        "mapel_snbp": "Matematika Tingkat Lanjut",
                        "note": "",
                        "desc": "Fokus ke infrastruktur IT, cloud computing, keamanan siber (cybersecurity), integrasi sistem, dan smart city/IoT.",
                        "awam": (
                            "Penjaga benteng & infrastruktur dunia digital! Fokus bikin jaringan internet, server cloud, "
                            "dan sistem keamanan siber (anti-hacker) supaya data perusahaan dan negara tetap aman."
                        ),
                        "analogi": (
                            "Kalau Informatika membangun gedung aplikasinya, Teknologi Informasi yang memasang listrik, "
                            "jaringan internet, server cloud, CCTV, dan satpam siber biar nggak dibobol hacker!"
                        ),
                        "belajar": [
                            "Keamanan siber (Cybersecurity, ethical hacking, pertahanan jaringan)",
                            "Cloud Computing (AWS, Google Cloud), server, dan jaringan komputer",
                            "Integrasi sistem cerdas (Smart City, IoT) dan tata kelola infrastruktur IT",
                        ],
                        "cocok": "Kamu yang tertarik dunia hacker baik (cybersecurity), jaringan/server, cloud, dan infrastruktur teknologi.",
                        "karier": "Cybersecurity Analyst, Cloud Engineer, DevOps Engineer, Network Architect, IT Infrastructure Manager.",
                        "kw": "cybersecurity cloud jaringan keamanan siber hacker it",
                    },
                ],
            },
        ],
    },
    {
        "id": "fdkbd",
        "code": "FDKBD",
        "aliases": ["fdkbd", "f-dkbd", "creabiz"],
        "emoji": "🎨",
        "tagline": "Desain Kreatif, Bisnis & Komunikasi",
        "nick": "CREABIZ",
        "name": "Fakultas Desain Kreatif dan Bisnis Digital",
        "meta": "6 Dept • 7 Prodi S1",
        "color": "#BE185D",
        "summary": "Gabungan kreativitas desain, bisnis digital, komunikasi, dan sosial.",
        "pitch": (
            "Jangan salah, ITS nggak cuma soal mesin dan ngoding! Di FDKBD ada sisi kreatif, bisnis, dan sosialnya. "
            "Kita bagi 3: Desain Kreatif, Bisnis & Digital, serta Sosial & Komunikasi."
        ),
        "diff": (
            "Desain Produk Industri bikin benda fisiknya → Desain Interior menata ruang dalamnya → "
            "DKV bikin visual/branding/UI-UX-nya. Manajemen Bisnis lebih umum → "
            "Bisnis Digital fokus model bisnis online/e-commerce/fintech."
        ),
        "tags": ["desain", "bisnis", "sosial"],
        "groups": [
            {
                "title": "A. Desain Kreatif",
                "items": [
                    {
                        "name": "Desain Produk Industri",
                        "jenjang": "S1",
                        "dept": "Dept. Desain Produk Industri",
                        "mapel_snbp": "Matematika, Bahasa Indonesia",
                        "note": "Wajib Portofolio Desain (SNBP/SNBT)",
                        "desc": "Merancang bentuk, fungsi, dan kenyamanan produk fisik (kendaraan, gadget, furnitur, alat rumah tangga).",
                        "awam": (
                            "Merancang bentuk dan fungsi benda-benda fisik di sekitar kita—mulai dari botol minum, kursi "
                            "gaming, helm, gadget, sampai bodi motor listrik—biar enak dipakai dan tampilannya keren."
                        ),
                        "analogi": (
                            "Kenapa bentuk AirPods nyaman di telinga dan casing-nya enak digenggam, atau kenapa desain "
                            "sepatu lari makin ergonomis? Itu karya Desainer Produk!"
                        ),
                        "belajar": [
                            "Sketsa produk, pemodelan 3D, dan bikin prototipe/sampel fisik",
                            "Ergonomi (kenyamanan sesuai bentuk tubuh manusia) & pemilihan material",
                            "Desain transportasi, furnitur, mainan, dan produk gaya hidup",
                        ],
                        "cocok": "Kamu yang kreatif, suka gambar/bikin prakarya 3D, dan sering kepikiran 'kok benda ini nggak dibuat begini aja ya?'",
                        "karier": "Industrial/Product Designer (otomotif, furnitur, gadget), 3D Modeler, Brand & Packaging Designer.",
                        "kw": "desain industri produk kreatif gambar 3d despro portofolio",
                    },
                    {
                        "name": "Desain Interior",
                        "jenjang": "S1",
                        "dept": "Dept. Desain Interior",
                        "mapel_snbp": "Matematika, Bahasa Indonesia",
                        "note": "Wajib Portofolio Desain (SNBP/SNBT)",
                        "desc": "Menata ruang bagian dalam (rumah, kafe, kantor, pameran) agar fungsional, estetik, dan nyaman.",
                        "awam": (
                            "Kalau Arsitek merancang bangunannya dari luar, Desain Interior merancang 'isi dalam ruangannya'—"
                            "pilihan furnitur, warna dinding, lampu, sampai tata letak biar betah berlama-lama."
                        ),
                        "analogi": (
                            "Pernah masuk kafe estetik, hotel mewah, atau kantor startup yang bikin betah banget buat "
                            "nongkrong dan foto-foto? Anak Desain Interior yang merancang suasana ruangannya!"
                        ),
                        "belajar": [
                            "Tata letak ruang, warna, pencahayaan, dan pemilihan material interior",
                            "Desain furnitur custom dan gambar 3D visualisasi ruangan",
                            "Merancang ruang hunian, kafe/restoran, kantor, hingga pameran",
                        ],
                        "cocok": "Kamu yang peka sama estetika ruangan, suka menata kamar/dekorasi, dan menikmati visualisasi 3D.",
                        "karier": "Interior Designer, Furniture Designer, Exhibition/Stage Designer, Konsultan Desain Ruang.",
                        "kw": "ruangan rumah kafe dekorasi estetik desain portofolio",
                    },
                    {
                        "name": "Desain Komunikasi Visual (DKV)",
                        "jenjang": "S1",
                        "dept": "Dept. Desain Komunikasi Visual",
                        "mapel_snbp": "Matematika, Bahasa Indonesia",
                        "note": "Wajib Portofolio Desain (SNBP/SNBT)",
                        "desc": "Menyampaikan pesan lewat visual—desain grafis, branding, ilustrasi, animasi, UI/UX, film pendek, dan periklanan.",
                        "awam": (
                            "Belajar bercerita dan menyampaikan pesan lewat visual yang menarik—mulai dari logo brand, "
                            "poster, ilustrasi, animasi, video/film pendek, sampai tampilan aplikasi (UI/UX)."
                        ),
                        "analogi": (
                            "Logo brand favoritmu, desain kemasan snack yang bikin pengen beli, animasi 3D, sampai "
                            "tampilan aplikasi HP yang enak dipandang—semuanya dunia anak DKV!"
                        ),
                        "belajar": [
                            "Desain grafis, tipografi, ilustrasi, dan fotografi/videografi",
                            "Branding identitas perusahaan, periklanan, dan media sosial",
                            "Animasi, motion graphics, dan desain antarmuka aplikasi (UI/UX)",
                        ],
                        "cocok": "Kamu yang hobi gambar, edit video/foto, desain poster, atau tertarik dunia kreatif, animasi, dan UI/UX.",
                        "karier": "Graphic Designer, UI/UX Designer, Creative Director, Animator, Brand Designer, Content Creator.",
                        "kw": "dkv grafis animasi film ui ux branding iklan desain gambar portofolio",
                    },
                ],
            },
            {
                "title": "B. Bisnis & Digital",
                "items": [
                    {
                        "name": "Manajemen Bisnis",
                        "jenjang": "S1",
                        "dept": "Dept. Manajemen Bisnis",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Belajar mengelola perusahaan berbasis teknologi—pemasaran, keuangan, SDM, operasi, dan kewirausahaan.",
                        "awam": (
                            "Belajar cara membangun dan menjalankan perusahaan supaya terus tumbuh dan untung—mulai dari "
                            "strategi jualan (marketing), ngatur keuangan, memimpin tim, sampai bikin bisnis sendiri."
                        ),
                        "analogi": (
                            "Punya produk bagus aja belum cukup kalau nggak tahu cara memasarkan, ngatur modal, dan "
                            "mengelola karyawan. Di ITS, Manajemen Bisnisnya punya ciri khas kuat di teknologi & data!"
                        ),
                        "belajar": [
                            "Strategi pemasaran (marketing), branding, dan perilaku konsumen",
                            "Manajemen keuangan, akuntansi bisnis, dan investasi",
                            "Kewirausahaan (entrepreneurship), manajemen SDM, dan bisnis berbasis teknologi",
                        ],
                        "cocok": "Kamu yang punya jiwa pengusaha, suka berorganisasi, negosiasi, dan pengen jadi pemimpin bisnis/manajer.",
                        "karier": "Management Trainee (MT) perusahaan multinasional, Marketing/Brand Manager, Entrepreneur, Business Consultant.",
                        "kw": "manajemen marketing keuangan usaha bisnis pengusaha",
                    },
                    {
                        "name": "Bisnis Digital",
                        "jenjang": "S1",
                        "dept": "Dept. Manajemen Bisnis",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Fokus merancang dan menjalankan model bisnis di era digital (e-commerce, digital marketing, fintech, analitik bisnis).",
                        "awam": (
                            "Versi modern dari jurusan Bisnis yang fokus di dunia online: jualan di e-commerce, strategi "
                            "iklan digital (TikTok/Meta Ads), dompet digital (fintech), dan membaca data penjualan online."
                        ),
                        "analogi": (
                            "Gimana brand lokal bisa viral dan laku puluhan ribu pcs di live shopping, atau gimana model "
                            "bisnis aplikasi langganan & e-wallet bisa untung? Itu yang dibedah di Bisnis Digital!"
                        ),
                        "belajar": [
                            "Digital Marketing, SEO/SEM, dan strategi pertumbuhan e-commerce",
                            "Model bisnis digital (startup, fintech, marketplace)",
                            "Analitik data pelanggan dan pemanfaatan teknologi untuk bisnis",
                        ],
                        "cocok": "Kamu yang melek tren medsos/e-commerce, suka bisnis tapi pengen jalur yang super relevan sama era digital.",
                        "karier": "Digital Marketing Specialist, E-Commerce Manager, Growth Marketer, Business Development, Founder Bisnis Online.",
                        "kw": "ecommerce startup digital marketing fintech bisnis online",
                    },
                ],
            },
            {
                "title": "C. Sosial & Komunikasi",
                "items": [
                    {
                        "name": "Studi Pembangunan",
                        "jenjang": "S1",
                        "dept": "Dept. Studi Pembangunan",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Mempelajari ekonomi, kebijakan publik, sosial kemasyarakatan, dan strategi pembangunan berkelanjutan.",
                        "awam": (
                            "Belajar gimana caranya bikin masyarakat dan daerah jadi lebih maju, sejahtera, dan adil—"
                            "lewat analisis ekonomi, kebijakan pemerintah, serta program pemberdayaan masyarakat (CSR)."
                        ),
                        "analogi": (
                            "Kenapa suatu daerah bisa maju pesat pariwisatanya sementara daerah lain tertinggal? "
                            "Anak Studi Pembangunan menganalisis faktor sosial-ekonominya lalu merancang solusinya."
                        ),
                        "belajar": [
                            "Ekonomi pembangunan dan kebijakan publik pemerintah",
                            "Sosiologi, riset sosial, dan pemberdayaan masyarakat",
                            "Program keberlanjutan perusahaan (CSR/ESG) dan pembangunan daerah",
                        ],
                        "cocok": "Kamu yang suka pelajaran IPS/Ekonomi/Sosiologi, peka sama isu sosial, dan pengen kerja di kebijakan publik atau CSR.",
                        "karier": "Analis Kebijakan Publik (Kementerian/Pemda), CSR/Community Development perusahaan, Peneliti Sosial-Ekonomi, NGO/UN.",
                        "kw": "sosial ekonomi kebijakan publik csr ips",
                    },
                    {
                        "name": "Sains Komunikasi",
                        "jenjang": "S1",
                        "dept": "Dept. Sains Komunikasi",
                        "mapel_snbp": "Matematika, Bahasa Indonesia",
                        "note": "",
                        "desc": "Mempelajari komunikasi massa, media digital, public relations, dan strategi komunikasi berbasis data & teknologi.",
                        "awam": (
                            "Bukan cuma jago ngomong di depan kamera! Di ITS, Ilmu Komunikasi dipadukan dengan data & "
                            "teknologi digital untuk merancang kampanye medsos, menjaga citra brand (PR), dan analisis media."
                        ),
                        "analogi": (
                            "Kalau sebuah brand lagi kena krisis/viral negatif di medsos, atau mau bikin kampanye yang "
                            "diomongin se-Indonesia, tim Komunikasi/PR yang menyusun strateginya berbasis data audiens."
                        ),
                        "belajar": [
                            "Public Relations (PR), komunikasi korporat, dan manajemen krisis",
                            "Strategi media digital, jurnalisme modern, dan produksi konten",
                            "Analisis data media sosial dan perilaku audiens digital",
                        ],
                        "cocok": "Kamu yang komunikatif, suka dunia media/PR/konten, dan pengen komunikasi yang melek data & digital.",
                        "karier": "Public Relations (PR) Officer, Corporate Communication, Social Media Strategist, Jurnalis, Brand Communicator.",
                        "kw": "komunikasi media pr jurnalistik konten humas",
                    },
                ],
            },
        ],
    },
    {
        "id": "fkk",
        "code": "FKK",
        "aliases": ["fkk", "kedokteran", "kesehatan"],
        "emoji": "🩺",
        "tagline": "Kedokteran & Teknologi Medis",
        "nick": "KEDOKTERAN & KESEHATAN",
        "name": "Fakultas Kedokteran dan Kesehatan",
        "meta": "2 Dept • 2 Prodi S1 (+ Profesi Dokter)",
        "color": "#047857",
        "summary": "Mencetak dokter modern berbasis teknologi dan ahli teknologi medis.",
        "pitch": (
            "Yes, ITS sekarang punya Fakultas Kedokteran! Ciri khasnya adalah kedokteran yang dekat dengan teknologi. "
            "Di sini ada 2 jalur utama: jalur klinis menjadi dokter dan jalur teknologi medis."
        ),
        "diff": (
            "Teknik Biomedik (FTEIC) fokus merekayasa alat/elektronika medis dari sisi teknik; "
            "Teknologi Kedokteran (FKK) fokus ke aplikasi teknologi kesehatan dari sisi ilmu kedokteran & klinis."
        ),
        "tags": ["kesehatan", "dokter"],
        "groups": [
            {
                "title": "A. Jalur Klinis (Dokter)",
                "items": [
                    {
                        "name": "Kedokteran (+ Profesi Dokter)",
                        "jenjang": "S1",
                        "dept": "Dept. Kedokteran",
                        "mapel_snbp": "Biologi, Kimia",
                        "note": "Lanjut Pendidikan Profesi Dokter (dr.)",
                        "desc": "Pendidikan untuk menjadi dokter umum dengan keunggulan penguasaan teknologi kesehatan dan kedokteran maritim/modern.",
                        "awam": (
                            "Jalur resmi untuk menjadi Dokter Umum (gelar dr.)—belajar anatomi tubuh, penyakit, obat, "
                            "hingga praktik langsung merawat pasien di rumah sakit, dengan nilai plus melek teknologi medis ITS."
                        ),
                        "analogi": (
                            "Sama seperti Kedokteran di kampus ternama lain (S1 lalu lanjut koas/Profesi Dokter), "
                            "bedanya di ITS kamu juga dibekali wawasan teknologi kesehatan modern dan kedokteran maritim."
                        ),
                        "belajar": [
                            "Ilmu kedokteran dasar (anatomi, fisiologi, farmakologi, patologi)",
                            "Keterampilan klinis mendiagnosis dan menangani pasien",
                            "Pemanfaatan teknologi kesehatan modern & kedokteran maritim/kelautan",
                        ],
                        "cocok": "Kamu yang bercita-cita jadi dokter, kuat di Biologi, empati tinggi, dan siap belajar panjang + pengabdian.",
                        "karier": "Dokter Umum (RS/klinik/puskesmas), lanjut Dokter Spesialis, Peneliti Medis, Health-Tech Medical Advisor.",
                        "kw": "dokter medis klinis rumah sakit kesehatan fkk",
                    },
                ],
            },
            {
                "title": "B. Jalur Teknologi Medis",
                "items": [
                    {
                        "name": "Teknologi Kedokteran",
                        "jenjang": "S1",
                        "dept": "Dept. Teknologi Kedokteran",
                        "mapel_snbp": "Fisika",
                        "note": "",
                        "desc": "Belajar penerapan teknologi canggih di bidang medis (diagnostik, telemedicine, data klinis, dan rekayasa teknologi layanan kesehatan).",
                        "awam": (
                            "Jurusan masa depan buat kamu yang suka dunia kedokteran DAN teknologi, tapi tidak berniat "
                            "jadi dokter praktik. Fokusnya mengembangkan & menerapkan teknologi canggih untuk layanan kesehatan."
                        ),
                        "analogi": (
                            "Bayangkan aplikasi konsultasi dokter online (telemedicine), sistem rekam medis pintar, "
                            "AI bantu deteksi kanker, sampai teknologi laboratorium diagnostik—itu bidang Teknologi Kedokteran!"
                        ),
                        "belajar": [
                            "Dasar ilmu kedokteran & kesehatan (agar paham bahasa dokter & pasien)",
                            "Teknologi diagnostik modern, data klinis, dan telemedicine",
                            "Inovasi layanan kesehatan digital dan manajemen teknologi rumah sakit",
                        ],
                        "cocok": "Kamu yang tertarik banget sama dunia medis/kesehatan tapi lebih suka bekerja di sisi teknologi & inovasi.",
                        "karier": "Health-Tech Specialist, Clinical Data Analyst, Spesialis Teknologi Diagnostik, Konsultan Teknologi RS.",
                        "kw": "medis kesehatan diagnostik telemedicine teknologi dokter medtech",
                    },
                ],
            },
        ],
    },
    {
        "id": "fv",
        "code": "FV",
        "aliases": ["fv", "vokasi", "vocations", "d4"],
        "emoji": "🛠️",
        "tagline": "Vokasi D4 • Dominan Praktik",
        "nick": "VOCATIONS (D4)",
        "name": "Fakultas Vokasi",
        "meta": "6 Dept • 9 Prodi D4 (Sarjana Terapan)",
        "color": "#6D28D9",
        "summary": "Sarjana Terapan (D4 — setara S1) dengan 60–70% praktik & siap kerja industri.",
        "pitch": (
            "Kalau kalian lebih suka langsung praktik (60–70% praktik di lab/bengkel) dan mau lulus jadi "
            "Sarjana Terapan (D4 — setara S1) yang langsung siap kerja di industri, Fakultas Vokasi jawabannya! "
            "Ada 3 kelompok: Konstruksi, Industri & Otomasi, serta Data Bisnis & Logistik."
        ),
        "diff": (
            "D4 setara S1 (4 tahun, gelar S.Tr.), bedanya porsi praktik lapangan/bengkel jauh lebih besar "
            "dibanding S1 akademik yang lebih banyak teori & perancangan konseptual."
        ),
        "tags": ["vokasi", "praktik", "pabrik", "bangunan", "data"],
        "groups": [
            {
                "title": "A. Infrastruktur & Konstruksi",
                "items": [
                    {
                        "name": "D4 Teknik Sipil",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Infrastruktur Sipil",
                        "mapel_snbp": "Matematika, Fisika/IPA",
                        "note": "Dikenal juga sebagai TRPPBS (Pengelolaan & Pemeliharaan Bangunan Sipil)",
                        "desc": "Praktik langsung pelaksanaan dan pengawasan proyek konstruksi bangunan dan jalan.",
                        "awam": (
                            "Versi 'langsung turun lapangan' dari Teknik Sipil! Lebih banyak praktik menguji beton, "
                            "membaca gambar kerja, menghitung RAB proyek, dan mengawasi pembangunan gedung/jalan."
                        ),
                        "analogi": (
                            "Di proyek pembangunan gedung bertingkat atau jalan tol, lulusan D4 Sipil adalah komandan "
                            "lapangan yang memastikan bangunan dikerjakan sesuai gambar, tepat waktu, dan kuat."
                        ),
                        "belajar": [
                            "Praktik uji bahan bangunan (beton, aspal, tanah) di lab",
                            "Pengawasan proyek lapangan, gambar kerja CAD/BIM, dan estimasi biaya (RAB)",
                            "Keselamatan kerja konstruksi dan manajemen tukang/proyek",
                        ],
                        "cocok": "Kamu yang nggak betah duduk dengar teori doang, pengen langsung praktik proyek bangunan dan siap kerja.",
                        "karier": "Site Engineer, Pelaksana/Pengawas Proyek Konstruksi (BUMN Karya & swasta), Quantity Surveyor.",
                        "kw": "vokasi konstruksi gedung jalan proyek bangunan d4 trppbs pengelolaan pemeliharaan bangunan sipil",
                    },
                    {
                        "name": "D4 Teknologi Rekayasa Konstruksi Bangunan Air",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Infrastruktur Sipil",
                        "mapel_snbp": "Matematika, Fisika/IPA",
                        "note": "",
                        "desc": "Spesialis konstruksi bangunan air (bendungan, irigasi, drainase, pelabuhan).",
                        "awam": (
                            "Teknik Sipil versi praktik yang khusus menangani proyek berhubungan dengan air—seperti "
                            "membangun bendungan, saluran irigasi sawah, sistem pencegah banjir kota, dan dermaga."
                        ),
                        "analogi": (
                            "Indonesia punya banyak bendungan baru dan butuh sistem drainase anti-banjir yang bagus. "
                            "Lulusan jurusan ini ahli praktik membangun dan merawat semua infrastruktur air tersebut."
                        ),
                        "belajar": [
                            "Praktik konstruksi bendungan, tanggul, saluran irigasi, dan drainase",
                            "Pengukuran debit air, pengendalian banjir, dan struktur tepi pantai",
                            "Pengawasan proyek bangunan air di lapangan",
                        ],
                        "cocok": "Kamu yang suka kerja lapangan di alam terbuka dan ingin spesialisasi proyek infrastruktur air yang dicari pemerintah/BUMN.",
                        "karier": "Engineer Proyek Bendungan/Irigasi (Kementerian PUPR, BUMN Karya), Konsultan Sumber Daya Air.",
                        "kw": "vokasi bendungan air irigasi banjir bangunan d4 trkba",
                    },
                ],
            },
            {
                "title": "B. Industri, Energi & Otomasi",
                "items": [
                    {
                        "name": "D4 Teknologi Rekayasa Manufaktur",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Mesin Industri",
                        "mapel_snbp": "Matematika, Fisika/IPA",
                        "note": "",
                        "desc": "Praktik produksi komponen mesin, CNC, CAD/CAM, dan perawatan mesin industri.",
                        "awam": (
                            "Langsung praktik bikin komponen mesin pakai mesin canggih pabrik seperti CNC (mesin bubut/potong "
                            "otomatis berbasis komputer), printer 3D logam, sampai merawat mesin produksi."
                        ),
                        "analogi": (
                            "Suku cadang motor, cetakan plastik, atau komponen logam presisi tinggi di pabrik dibuat "
                            "menggunakan mesin CNC yang diprogram dan dioperasikan oleh lulusan jurusan ini."
                        ),
                        "belajar": [
                            "Desain 3D komponen (CAD/CAM) dan pemrograman mesin CNC",
                            "Praktik bengkel manufaktur, pengelasan, dan pengecoran logam",
                            "Perawatan (maintenance) dan kontrol kualitas komponen mesin",
                        ],
                        "cocok": "Kamu yang suka bengkel/praktik bikin benda fisik presisi, lulusan SMA maupun SMK teknik cocok banget.",
                        "karier": "Manufacturing Engineer, CNC Programmer, Production Supervisor (otomotif, alat berat, pabrik komponen).",
                        "kw": "vokasi mesin cnc pabrik manufaktur bengkel d4 trm",
                    },
                    {
                        "name": "D4 Teknologi Rekayasa Konversi Energi",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Mesin Industri",
                        "mapel_snbp": "Matematika, Fisika/IPA",
                        "note": "",
                        "desc": "Praktik operasional & perawatan sistem pembangkit listrik, pendingin industri, dan energi terbarukan.",
                        "awam": (
                            "Belajar praktik langsung mengoperasikan dan merawat mesin penghasil energi—mulai dari "
                            "pembangkit listrik (PLTU/PLTS), boiler pabrik, sampai sistem pendingin (AC/chiller) gedung raksasa."
                        ),
                        "analogi": (
                            "Supaya pabrik nggak mati lampu dan suhu mesin/ruangan dingin di pabrik makanan atau mall "
                            "tetap stabil 24 jam, teknisi/engineer Konversi Energi yang mengawal sistemnya."
                        ),
                        "belajar": [
                            "Praktik operasional turbin, boiler, genset, dan pembangkit listrik",
                            "Sistem pendingin industri (HVAC/chiller) dan audit hemat energi",
                            "Instalasi & perawatan panel surya dan energi terbarukan",
                        ],
                        "cocok": "Kamu yang tertarik dunia mesin & energi (pembangkit listrik, panel surya, migas) lewat jalur praktik langsung.",
                        "karier": "Power Plant Engineer (PLN/pembangkit swasta), HVAC/Utility Engineer, Energy Technician di pabrik & hotel/mall.",
                        "kw": "vokasi energi listrik pembangkit ac pabrik d4 trke",
                    },
                    {
                        "name": "D4 Teknologi Rekayasa Otomasi",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Elektro Otomasi",
                        "mapel_snbp": "Matematika, Fisika/IPA",
                        "note": "",
                        "desc": "Praktik membuat dan mengoperasikan sistem otomasi pabrik (PLC, robot industri, SCADA).",
                        "awam": (
                            "Belajar praktik bikin pabrik jalan otomatis tanpa banyak tenaga manual—memprogram lengan "
                            "robot industri, ban berjalan (conveyor), dan panel kontrol pintar (PLC)."
                        ),
                        "analogi": (
                            "Pernah lihat video pabrik mobil di mana puluhan lengan robot merakit bodi mobil dengan "
                            "kompak tanpa salah? Anak D4 Otomasi yang memprogram dan merawat sistem otomasinya!"
                        ),
                        "belajar": [
                            "Pemrograman PLC (otak mesin pabrik) dan sistem kontrol SCADA",
                            "Praktik robot industri, sensor, dan aktuator/pneumatik",
                            "Instalasi panel listrik industri dan otomasi berbasis IoT",
                        ],
                        "cocok": "Kamu yang suka robot, kelistrikan, dan pengen punya skill industri 4.0 yang sangat dicari pabrik modern.",
                        "karier": "Automation Engineer, PLC Programmer, Robotics Technician, Control Engineer di manufaktur & FMCG.",
                        "kw": "vokasi robot plc otomasi elektro pabrik d4 tro",
                    },
                    {
                        "name": "D4 Teknologi Rekayasa Kimia Industri",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Kimia Industri",
                        "mapel_snbp": "Fisika/IPA, Kimia",
                        "note": "",
                        "desc": "Praktik pengoperasian alat proses kimia pabrik, kontrol kualitas bahan, dan pengolahan limbah industri.",
                        "awam": (
                            "Versi praktik dari Teknik Kimia! Fokus melatih skill mengoperasikan alat produksi kimia, "
                            "mengecek mutu bahan baku & produk jadi (QC) di lab pabrik, serta mengolah limbahnya."
                        ),
                        "analogi": (
                            "Di pabrik pupuk, sabun, minuman, atau kilang minyak, lulusan ini yang jago mengendalikan "
                            "alat proses di lapangan dan memastikan kualitas produknya lolos standar."
                        ),
                        "belajar": [
                            "Praktik pengoperasian alat proses kimia (distilasi, reaktor, filtrasi)",
                            "Pengujian mutu bahan baku dan produk jadi (Quality Control)",
                            "Keselamatan pabrik kimia dan pengolahan limbah industri",
                        ],
                        "cocok": "Kamu yang suka Kimia dan pengen cepat siap kerja di pabrik petrokimia, kosmetik, pangan, atau farmasi.",
                        "karier": "Production/Process Supervisor, QC/QA Analyst, Utility/Water Treatment Engineer di pabrik besar.",
                        "kw": "vokasi kimia pabrik qc proses d4 trki",
                    },
                    {
                        "name": "D4 Teknologi Rekayasa Instrumentasi",
                        "jenjang": "D4",
                        "dept": "Dept. Teknik Instrumentasi",
                        "mapel_snbp": "Matematika, Fisika/IPA",
                        "note": "",
                        "desc": "Praktik instalasi, kalibrasi, dan perawatan alat ukur/sensor industri.",
                        "awam": (
                            "Spesialis 'indera perasa' di pabrik! Belajar memasang, menyetel (kalibrasi), dan merawat "
                            "sensor pengukur suhu, tekanan, aliran gas/cairan supaya pabrik bekerja akurat dan aman."
                        ),
                        "analogi": (
                            "Bayangkan di kilang minyak kalau pengukur tekanan pipanya meleset sedikit saja—bisa bahaya! "
                            "Anak Instrumentasi memastikan semua sensor dan meteran di pabrik selalu akurat 100%."
                        ),
                        "belajar": [
                            "Instalasi dan kalibrasi berbagai sensor industri (suhu, tekanan, aliran, level)",
                            "Sistem pengukuran elektronik dan kontrol proses otomatis",
                            "Perawatan (troubleshooting) alat ukur di pabrik dan kilang",
                        ],
                        "cocok": "Kamu yang teliti, suka utak-atik alat elektronik/sensor, dan mengincar karier di migas, tambang, atau pabrik.",
                        "karier": "Instrumentation Engineer/Technician (migas, petrokimia, pembangkit), Calibration Specialist.",
                        "kw": "vokasi sensor alat ukur kalibrasi pabrik d4 tri",
                    },
                ],
            },
            {
                "title": "C. Data Bisnis & Logistik",
                "items": [
                    {
                        "name": "D4 Statistika Bisnis",
                        "jenjang": "D4",
                        "dept": "Dept. Statistika Bisnis",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Praktik analisis data untuk riset pasar, survei, perbankan, dan pengambilan keputusan bisnis.",
                        "awam": (
                            "Versi praktik dari Statistika yang langsung diarahkan ke dunia bisnis! Lebih banyak praktik "
                            "mengolah data penjualan, survei pelanggan, dan bikin dashboard laporan untuk bos perusahaan."
                        ),
                        "analogi": (
                            "Toko atau bank mau tahu produk mana yang paling laris bulan depan dan promo apa yang paling "
                            "ampuh—lulusan Statistika Bisnis yang mengolah datanya jadi dashboard siap pakai."
                        ),
                        "belajar": [
                            "Praktik olah data bisnis pakai Excel lanjutan, Python, R, dan SQL",
                            "Pembuatan dashboard visualisasi data (Power BI / Tableau)",
                            "Riset pasar, analisis perilaku pelanggan, dan data keuangan/perbankan",
                        ],
                        "cocok": "Kamu yang suka angka/data dan bisnis, tapi pengen langsung praktik pakai software data dibanding teori rumus berat.",
                        "karier": "Data Analyst, Business Intelligence (BI) Developer, Market Research Analyst, Credit/Risk Analyst bank.",
                        "kw": "vokasi data bisnis survei bank dashboard d4",
                    },
                    {
                        "name": "D4 Analitika Logistik Terapan",
                        "jenjang": "D4",
                        "dept": "Dept. Statistika Bisnis",
                        "mapel_snbp": "Matematika",
                        "note": "",
                        "desc": "Praktik pengelolaan data rantai pasok, pergudangan, distribusi, dan pengiriman barang berbasis analitik.",
                        "awam": (
                            "Menggabungkan ilmu data dengan dunia pengiriman barang & gudang! Kamu belajar mengatur "
                            "stok barang, jadwal truk/kapal, dan rute pengiriman supaya barang sampai cepat dan ongkir hemat."
                        ),
                        "analogi": (
                            "Pernah heran gimana gudang Shopee/Tokopedia bisa menyimpan jutaan barang tanpa tertukar dan "
                            "bisa kirim super cepat? Di jurusan ini kamu praktik langsung mengelola data logistiknya!"
                        ),
                        "belajar": [
                            "Manajemen gudang modern, stok barang (inventory), dan distribusi",
                            "Analitik data untuk menentukan rute pengiriman paling cepat & hemat",
                            "Software logistik & rantai pasok (supply chain analytics)",
                        ],
                        "cocok": "Kamu yang suka kerja teratur, tertarik dunia e-commerce/ekspedisi/gudang modern, dan suka olah data.",
                        "karier": "Logistics/Supply Chain Analyst (e-commerce, JNE/J&T, manufaktur, retail), Warehouse Operations Planner.",
                        "kw": "vokasi logistik gudang supply chain pengiriman bisnis data d4",
                    },
                ],
            },
        ],
    },
]
