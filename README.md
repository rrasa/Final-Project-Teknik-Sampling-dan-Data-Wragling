# Spotify Songs · Dari playlist ke lagu unik

Final Project Teknik Sampling dan Data Wrangling · S1 Sains Data, Institut Teknologi Sepuluh Nopember

**Berapa rata-rata popularitas lagu Latin?** Dalam sampel ini, jawabannya **46,36** jika setiap kemunculan lagu di playlist dihitung. Ketika setiap lagu Latin dihitung sekali, hasilnya **44,27**. Proyek ini menelusuri bagaimana keputusan saat membersihkan dan menggabungkan data memengaruhi kesimpulan tentang musik di Spotify.

**[Baca analisis lengkap di Kaggle](https://www.kaggle.com/code/someonenew23/final-project-teknik-sampling-dan-data-wragling)** · [Lihat dataset final](data/processed/spotify_processed.csv) · [Periksa hasil validasi](reports/validation_results.csv)

## Dari data mentah ke data analisis

Dataset mata kuliah berisi identitas lagu, album, dan playlist, serta tanggal rilis, popularitas, dan fitur audio. Satu lagu dapat muncul dalam beberapa playlist, bahkan di beberapa genre. Karena itu, kami menggunakan tiga unit observasi sesuai pertanyaannya. [CSV sumber](https://raw.githubusercontent.com/neni1705/FinalProject_DataWrangling-DS-ITS/488de37a5a559275194d62baa48812ce69d2307c/Dataset/Spotify%20Genre%20dataset/spotify_songs.csv) · [Kamus 23 variabel](reports/data_dictionary.csv)

| Yang dihitung | Unit observasi | Kegunaan |
|---|---|---|
| Keanggotaan playlist | Satu kombinasi lagu, playlist, dan genre | Mempertahankan konteks tempat lagu muncul |
| Popularitas dan profil audio per genre | Satu pasangan lagu–genre | Memberi bobot yang sama pada setiap lagu di dalam genre |
| Korelasi fitur audio dengan popularitas | Satu lagu per `track_id` | Menghitung setiap lagu sekali untuk seluruh sampel |

Dari **32.833 baris mentah**, kami mengeluarkan **5** baris yang kehilangan nama lagu, artis, dan album sekaligus, serta **1** baris dengan pola kegagalan ekstraksi audio. Pada kombinasi lagu–playlist–genre yang berulang, kami memilih subgenre yang paling sering muncul dalam playlist dan genre tersebut. Langkah ini mengurangi **323** baris lagi. Hasil integrasi memuat **32.504 baris, 31 kolom, dan 28.351 lagu unik**. [Log keputusan](reports/quality_issue_log.csv) · [Kualitas sebelum dan sesudah](reports/quality_before_after.csv)

## Apa yang ditemukan?

![Boxplot distribusi skor popularitas lagu pada enam genre playlist Spotify](figures/eda_popularity_by_genre.png)

**1. Bagaimana popularitas berbeda antar-genre?** Pop memiliki rata-rata tertinggi (**45,91** dari 100) dan EDM terendah (**34,07**). Grafik memperlihatkan bahwa rentang popularitas antar-genre tetap saling tumpang tindih. Perubahan bobot paling besar terjadi pada Latin, dengan selisih **2,09 poin** antara kedua cara menghitung pada pembuka. [Ringkasan per genre](reports/eda_genre_popularity.csv) · [Analisis sensitivitas](reports/sensitivity_analysis.csv)

**2. Apakah fitur audio berkaitan dengan popularitas?** Pada lagu unik, hubungan linear popularitas dengan *danceability*, *energy*, *valence*, dan tempo sama-sama lemah. Korelasi Pearson terbesar secara absolut terdapat pada *energy* (**r = −0,104**). [Matriks korelasi](reports/eda_audio_correlation.csv)

**3. Bagaimana profil audio berbeda antar-genre?** Median *energy* tertinggi terdapat pada EDM (**0,827**) dan terendah pada R&B (**0,599**). Rap memiliki median *danceability* tertinggi (**0,734**). [Median fitur audio per genre](reports/eda_genre_audio.csv)

**Batas interpretasi.** Genre berasal dari label playlist, sehingga satu lagu dapat berkontribusi pada beberapa genre. Hasil berlaku untuk playlist yang tercakup dan skor popularitas saat data diambil. Lima baris yang kehilangan metadata semuanya memiliki popularitas nol, sehingga penghapusannya sedikit mengurangi representasi skor rendah.

## Menelusuri pekerjaan kelompok

| Notebook | Apa yang bisa diperiksa |
|---|---|
| [01 · Pemahaman data](notebooks/01_Data_Understanding.ipynb) | Struktur data, relasi lagu–playlist, kamus variabel, dan tiga pertanyaan analitis. |
| [02 · Audit kualitas](notebooks/02_Quality_Assessment.ipynb) | Bukti untuk tujuh kategori masalah, termasuk cara membedakan pencilan yang valid dari indikasi kesalahan data. |
| [03 · Cleaning dan transformasi](notebooks/03_cleaning_transformation.ipynb) | Aturan deduplikasi, integrasi tabel, dan sensitivitas. Dalam eksperimen pada 2.835 nilai *danceability* yang sengaja disembunyikan, regresi linear menghasilkan MAE 0,1075, sedangkan imputasi rata-rata menghasilkan 0,1182. |
| [04 · Validasi dan EDA](notebooks/04_Validation_EDA.ipynb) | Pemeriksaan domain, kunci, fitur turunan, hasil integrasi, serta grafik dan tabel untuk menjawab ketiga pertanyaan. |
| [05 · Notebook publikasi](notebooks/05_kaggle_publication.ipynb) | Alur mandiri dari CSV mentah hingga dataset final dan interpretasi hasil. |

## Menjalankan ulang

**Di komputer lokal**, gunakan Python 3.10 atau lebih baru. Jika repositori sudah tersedia, mulai dari perintah instalasi dependensi di folder proyek.

```sh
git clone https://github.com/rrasa/Final-Project-Teknik-Sampling-dan-Data-Wragling.git
cd Final-Project-Teknik-Sampling-dan-Data-Wragling
python -m pip install -r requirements.txt
python -m jupyter notebook
```

1. Jalankan semua sel **Notebook 03** untuk membuat `data/processed/spotify_processed.csv`. Notebook membaca `data/raw/spotify_songs.csv` jika tersedia dan menggunakan CSV dari commit sumber jika file lokal belum ada.
2. Jalankan semua sel **Notebook 04**. Hasil rujukannya **14 PASS, 0 FAIL**. Notebook juga memeriksa bahwa pengulangan pipeline menghasilkan nilai yang identik dan cocok dengan CSV ekspor. [Kode pipeline](src/pipeline.py) · [Bukti reproduksibilitas](reports/reproducibility_summary.txt)

**Di Kaggle**, buka Notebook 05, lampirkan satu file bernama `spotify_songs.csv` melalui panel **Input**, lalu pilih **Run All**. Sel pertama menampilkan lokasi berkas dan ukuran data awal. Hasil ekspor tersimpan di `spotify_outputs/`.

## Tim dan kontribusi

| Anggota | NIM | Kontribusi berdasarkan riwayat Git |
|---|---|---|
| Stevanus Fisichella Widyanto (`stevanusfsc`) | 5052251006 | Membangun Notebook 01–03 untuk pemahaman data, audit kualitas, dan preprocessing. |
| Muhammad Rasya Samrid Pratama (`rrasa`) | 5052251033 | Mengunggah berkas proyek awal, modul Python. Membangun Notebook 04, serta hasil validasi dan reproduksibilitas. |

**Penggunaan AI.** Kelompok menggunakan OpenAI Codex untuk meninjau kelengkapan proyek, menyatukan pipeline, menjalankan pemeriksaan, serta menyusun dan merevisi notebook publikasi dan dokumentasi.

**Penggunaan data.** Penggunaan dan distribusi ulang dataset mengikuti ketentuan sumber aslinya.
](https://github.com/rrasa)](https://github.com/rrasa)
