# Global Supply Chain Analytics & Predictive Modeling 📊🚛

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.2.2-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.5.0-F7931E?logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org)
[![Kaggle](https://img.shields.io/badge/Kaggle-Dataset-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com)
[![License](https://img.shields.io/badge/License-MIT-green)](https://opensource.org/licenses/MIT)

Proyek analisis data komprehensif menggunakan **Python** dan **Jupyter Notebook** untuk melakukan pemodelan prediktif dan ekstraksi wawasan finansial operasional pada dataset **DataCo Smart Supply Chain**. Proyek ini dirancang secara modular, tangguh, dan siap dijalankan baik pada data tiruan simulasi maupun dataset produksi asli berskala besar.

---

## 🎯 Ringkasan Dashboard & Dampak Bisnis

Model prediktif utama dirancang khusus untuk mendeteksi resiko keterlambatan pengiriman sebelum pesanan keluar dari gudang, memberikan dampak finansial langsung kepada efisiensi operasional logistik:

| Metrik Evaluasi | Skor Model (Data Riil) | Nilai Signifikansi Bisnis |
| :--- | :---: | :--- |
| **Akurasi Keseluruhan** | **70%** | Kemampuan klasifikasi yang seimbang untuk 180.000+ data transaksi global. |
| **Precision Kelas Keterlambatan** | **83%** 🚀 | **Terpenting secara bisnis.** Prediksi model bahwa pengiriman akan terlambat akurat sebesar 83%. Tim operasional dapat melakukan intervensi logistik terarah dengan tingkat kepastian sangat tinggi (nol pemborosan biaya untuk *false alarms*). |
| **ROC AUC Score** | **0.74** | Kemampuan pemisahan kelas logistik yang solid dan teruji secara statistik. |

---

## 🛠️ Desain Arsitektur Machine Learning (Anti-Data Leakage)

Banyak pemula melakukan kesalahan fatal berupa kebocoran data (*data leakage*) dalam proyek rantai pasok. Repositori ini menerapkan **desain teknik ML yang sangat ketat**:
* **Fitur yang Dihapus**: `Days for shipping (real)` dan `Delivery Status`.
* **Rasionalisasi**: Kedua fitur tersebut merekam informasi masa depan yang baru diketahui *setelah* barang sampai di tujuan. Menyertakannya dalam model prediktif pra-pengiriman adalah kecurangan logis. Penghapusan fitur ini memastikan model siap diintegrasikan pada sistem real-time (*Order Management System*) sebelum proses distribusi dilakukan.

---

## 📂 Struktur Repositori

```text
Gawe/DataScience/Kaggle/DataCo/
├── .gitignore                    # Konfigurasi pengabaian file data besar & temporary Jupyter
├── README.md                     # Dokumentasi komprehensif proyek (file ini)
├── generate_mock_data.py         # Simulator dataset 5.000 baris dengan 52 kolom identik
├── DataCoSupplyChainDataset.csv  # Dataset (tiruan otomatis atau data produksi asli dari Kaggle)
└── dataco_analytics.ipynb        # Jupyter Notebook utama (Pembersihan, EDA, Visualisasi & ML)
```

---

## 📋 Kamus Data Utama (Core Data Dictionary)

Analisis difokuskan pada pemetaan performa logistik dan keuangan global melalui variabel-variabel kunci berikut:

| Nama Kolom | Tipe | Deskripsi Fungsional |
| :--- | :---: | :--- |
| `Type` | Categorical | Metode pembayaran transaksi (`DEBIT`, `TRANSFER`, `PAYMENT`, `CASH`). |
| `Days for shipping (real)` | Integer | Durasi pengiriman barang aktual (dalam hari). |
| `Days for shipment (scheduled)` | Integer | Durasi pengiriman yang dijanjikan ke konsumen. |
| `Late_delivery_risk` | Binary | **Target Model** (1 = Beresiko terlambat, 0 = Tepat waktu/awal). |
| `Sales` | Float | Nilai total penjualan kotor sebelum diskon. |
| `Sales per customer` | Float | Nilai penjualan bersih (Net Sales) setelah dikurangi diskon. |
| `Order Item Discount Rate` | Float | Persentase diskon yang diberikan pada barang belanjaan. |
| `Order Item Profit Ratio` | Float | Rasio keuntungan margin bersih per barang pesanan. |
| `Customer Segment` | Categorical | Klasifikasi pembeli (`Consumer`, `Corporate`, `Home Office`). |
| `Market` | Categorical | Wilayah pasar global tujuan (`LATAM`, `Europe`, `USCA`, `Pacific Asia`, `Africa`). |

---

## 📈 Wawasan Utama & Rekomendasi Bisnis

Berdasarkan analisis visualisasi data pada **180.519 transaksi riil**, diperoleh temuan penting dan rekomendasi kebijakan operasional berikut:

### 1. Performa Pengiriman & Resiko Keterlambatan (*Logistics Performance*)
* **Bottleneck Utama**: Metode pengiriman `Standard Class` memiliki tingkat kerentanan keterlambatan tertinggi secara global.
* **Wilayah Kritis**: Wilayah pasar `LATAM` dan `Pacific Asia` menunjukkan tingkat resiko keterlambatan pengiriman tertinggi yang memerlukan evaluasi serta audit jalur distribusi logistik secara intensif.

<p align="center">
  <img src="reports/images/late_by_mode.png" width="48%" alt="Late Delivery by Shipping Mode" />
  <img src="reports/images/late_by_market.png" width="48%" alt="Late Delivery by Market" />
</p>

### 2. Kinerja Finansial & Kebijakan Diskon (*Financial Optimization*)
* **Total Penjualan vs Keuntungan**: Grafik di bawah menggambarkan perbandingan total penjualan kotor (*Total Sales*) dengan laba bersih (*Total Profit*) untuk 10 kategori produk teratas.
* **Pembatasan Diskon Aman**: Analisis regresi membuktikan adanya korelasi negatif linear yang sangat kuat antara pemberian diskon dengan profit ratio barang. Perusahaan **wajib membatasi diskon maksimal di bawah 20%** per pesanan. Pemberian diskon di atas 20% menunjukkan lonjakan tajam ke arah kerugian bersih (*negative profit ratio*).

<p align="center">
  <img src="reports/images/product_profitability.png" width="48%" alt="Product Profitability" />
  <img src="reports/images/discount_vs_profit_ratio.png" width="48%" alt="Discount vs Profit Ratio" />
</p>

### 3. Evaluasi Model Machine Learning & Kontribusi Fitur (*Model Performance*)
* **Kemampuan Pemisahan Kelas**: Model Random Forest Classifier menghasilkan performa pemisahan kelas logistik yang solid (ROC-AUC `0.74`) dengan **Precision deteksi keterlambatan mencapai 83%** (sangat minim alarm palsu).
* **Faktor Penentu Terbesar**: Fitur `Scheduled Days for Shipment` dan `Shipping Mode` merupakan kontributor utama yang menentukan apakah suatu paket beresiko terlambat atau tidak.

<p align="center">
  <img src="reports/images/model_evaluation.png" width="48%" alt="Model Evaluation" />
  <img src="reports/images/feature_importance.png" width="48%" alt="Feature Importance" />
</p>

---

## 🚀 Cara Menjalankan Proyek di Lokal Anda

### 1. Prasyarat Sistem
Pastikan Anda memiliki environment Python 3 dan pustaka inti yang sudah terpasang:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### 2. Opsi A: Uji Coba Cepat (Menggunakan Data Tiruan)
Jika Anda ingin menguji seluruh alur kerja program tanpa mengunduh file 95.9 MB terlebih dahulu, jalankan generator data tiruan:
```bash
python generate_mock_data.py
```
Ini akan membuat file `DataCoSupplyChainDataset.csv` simulasi berisi **5.000 baris** yang logikanya 100% kompatibel dengan notebook utama.

### 3. Opsi B: Menggunakan Data Produksi Riil (Rekomendasi Portofolio)
Untuk mereproduksi visualisasi asli skala besar:
1. Unduh dataset resmi dari Kaggle: [DataCo Smart Supply Chain for Big Data Analysis](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis).
2. Ekstrak zip, ambil file `DataCoSupplyChainDataset.csv` (ukuran ~95.9 MB).
3. Pindahkan file tersebut ke folder root repositori ini, menimpa file tiruan sebelumnya.

### 4. Menjalankan Notebook
Buka Jupyter Notebook atau VS Code:
```bash
jupyter notebook
```
Jalankan file **`dataco_analytics.ipynb`**. Seluruh pembersihan data, visualisasi interaktif, dan pemodelan prediktif Random Forest akan ter-render secara otomatis dengan aman.

---

## 📄 Lisensi

Proyek ini dilisensikan di bawah Lisensi MIT. Detail selengkapnya dapat dilihat pada file [LICENSE](LICENSE) jika tersedia.
