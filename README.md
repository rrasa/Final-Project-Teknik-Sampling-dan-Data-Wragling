# Spotify Songs · Final Project Teknik Sampling dan Data Wrangling

**S1 Sains Data, Institut Teknologi Sepuluh Nopember**

[Notebook publik di Kaggle](https://www.kaggle.com/code/someonenew23/final-project-teknik-sampling-dan-data-wragling)

Proyek ini mengolah 32.833 kemunculan lagu dalam playlist Spotify untuk menjawab tiga pertanyaan. Bagaimana popularitas berbeda antar-genre? Seberapa kuat hubungan fitur audio dengan popularitas? Bagaimana profil audio tiap genre? Satu lagu bisa muncul di beberapa playlist. Karena itu, pilihan unit analisis menentukan bobot setiap lagu dalam hasil akhir.

## Dataset dan alur pengolahan

Data mentah terdiri atas satu CSV dengan 23 kolom yang mencakup identitas lagu, album dan playlist, genre, skor popularitas, serta fitur audio. Data berasal dari repositori dataset mata kuliah. [Unduh CSV dari commit sumber](https://raw.githubusercontent.com/neni1705/FinalProject_DataWrangling-DS-ITS/488de37a5a559275194d62baa48812ce69d2307c/Dataset/Spotify%20Genre%20dataset/spotify_songs.csv) · [Kamus data](reports/data_dictionary.csv)

| Tahap | Isi dan hasil |
|---|---|
| [01 · Pemahaman data](notebooks/01_Data_Understanding.ipynb) | Profil variabel, unit observasi, relasi lagu–playlist, dan pertanyaan analitis. |
| [02 · Audit kualitas](notebooks/02_Quality_Assessment.ipynb) | Tujuh kategori pemeriksaan, termasuk pola metadata kosong, duplikasi, dan pencilan. Bukti serta keputusan per masalah tersedia di [log kualitas](reports/quality_issue_log.csv). |
| [03 · Cleaning dan transformasi](notebooks/03_cleaning_transformation.ipynb) | Pipeline mengeluarkan lima baris dengan metadata inti kosong dan satu baris dengan pola kegagalan ekstraksi audio. Untuk setiap kombinasi lagu–playlist–genre, pipeline memilih subgenre dominan sehingga 323 baris berlebih terhapus. Tabel lagu unik lalu digabungkan kembali dengan tabel keanggotaan playlist. |
| [04 · Validasi dan EDA](notebooks/04_Validation_EDA.ipynb) | Pipeline dijalankan ulang dari data mentah. Pemeriksaan mencakup keunikan kunci, domain nilai, fitur turunan, integritas penggabungan, dan kecocokan dengan CSV hasil ekspor. |
| [05 · Notebook publikasi](notebooks/05_kaggle_publication.ipynb) | Versi mandiri yang menyatukan pengolahan data, validasi, grafik, dan interpretasi untuk pembaca Kaggle. |

Dalam eksperimen imputasi, 2.835 nilai *danceability* sengaja disembunyikan pada salinan tabel lagu unik. Regresi linear menghasilkan MAE 0,1075, sedangkan imputasi rata-rata menghasilkan 0,1182. Eksperimen ini mengukur akurasi pada nilai yang diketahui dan tidak mengubah dataset final. [Hasil eksperimen](reports/missing_data_comparison.csv)

## Temuan utama

1. **Popularitas antar-genre.** Dengan satu observasi per pasangan lagu–genre, pop memiliki rata-rata popularitas tertinggi (45,91 dari 100) dan EDM terendah (34,07). Jika setiap kemunculan playlist diberi bobot yang sama, rata-rata Latin naik dari 44,27 menjadi 46,36. [Ringkasan popularitas](reports/eda_genre_popularity.csv) · [Analisis sensitivitas](reports/sensitivity_analysis.csv)
2. **Fitur audio dan popularitas.** Pada 28.351 lagu unik, keempat fitur yang diuji memiliki korelasi linear lemah dengan popularitas. Korelasi absolut terbesar terdapat pada *energy*, dengan Pearson r = −0,104. [Tabel korelasi](reports/eda_audio_correlation.csv)
3. **Profil audio.** EDM memiliki median *energy* tertinggi (0,827), sedangkan R&B terendah (0,599). Rap mencatat median *danceability* tertinggi (0,734). [Profil audio per genre](reports/eda_genre_audio.csv)

Genre mengikuti label playlist, sehingga satu lagu dapat masuk ke beberapa genre. Hasil menggambarkan playlist dalam sampel dan skor popularitas pada waktu pengambilan data. Kelima baris yang kehilangan metadata juga memiliki popularitas nol, sehingga penghapusannya sedikit mengurangi representasi lagu berskor rendah.

## Menjalankan ulang proyek

Gunakan Python 3.10 atau lebih baru. Dari folder utama repositori, pasang dependensi dan buka Jupyter.

Untuk membuat salinan lokal pertama kali, jalankan:

```sh
git clone https://github.com/rrasa/Final-Project-Teknik-Sampling-dan-Data-Wragling.git
cd Final-Project-Teknik-Sampling-dan-Data-Wragling
```

```sh
python -m pip install -r requirements.txt
python -m jupyter notebook
```

1. Untuk mereproduksi dataset final, buka **Notebook 03** dan jalankan seluruh sel. Notebook membaca `data/raw/spotify_songs.csv` jika tersedia. Jika file belum ada, notebook mengunduhnya dari commit sumber di atas. Untuk penggunaan offline, simpan CSV sumber di lokasi tersebut terlebih dahulu.
2. Jalankan seluruh sel **Notebook 04**. Hasil rujukan adalah **32.504 baris × 31 kolom**, **14 pemeriksaan PASS**, dan hasil yang identik saat pipeline diulang. [Dataset final](data/processed/spotify_processed.csv) · [Hasil validasi](reports/validation_results.csv) · [Ringkasan reproduksibilitas](reports/reproducibility_summary.txt)
3. Untuk menjalankan **Notebook 05 di Kaggle**, lampirkan tepat satu file bernama `spotify_songs.csv` melalui panel **Input**, lalu pilih **Run All**. Sel pertama menampilkan lokasi CSV dan ukuran data awal. Notebook ini menyimpan hasil ekspor di folder `spotify_outputs/` pada direktori kerja sesi.

Kode pipeline dapat ditelusuri di [src](src/). Perbandingan kualitas tersedia dalam [tabel sebelum dan sesudah](reports/quality_before_after.csv), sedangkan visualisasi tersimpan di [figures](figures/).

## Anggota dan kontribusi

Ringkasan berikut mengacu pada berkas yang tercatat dalam riwayat commit kelompok.

| Anggota | NIM | Kontribusi yang tercatat |
|---|---|---|
| Stevanus Fisichella Widyanto (`stevanusfsc`) | 5052251006 | Memperbarui Notebook 01–03 yang mencakup pemahaman data, audit kualitas, dan preprocessing. |
| Muhammad Rasya Samrid Pratama (`rrasa`) | 5052251033 | Mengunggah berkas proyek awal, modul Python, Notebook 04, dan hasil validasi serta reproduksibilitas. |

**Penggunaan AI.** Kelompok menggunakan bantuan OpenAI Codex untuk meninjau kelengkapan proyek, menyatukan pipeline, menjalankan pemeriksaan, serta menyusun dan merevisi notebook publikasi dan dokumentasi.

## Penggunaan data

Penggunaan dan distribusi ulang dataset mengikuti ketentuan sumber aslinya. Periksa ketentuan tersebut sebelum membagikan kembali data.
