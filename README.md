# Mini Project 1 — Image Restoration

Nama: Atika Najwa Azzahra

NRP: 5024241091

---

## Pipeline Restorasi

Saya melakukan proses secara bertahap dengan urutan :

---

### 🔹 1. Median Filter (2x)

Saya menggunakan ini untuk menghilangkan salt-and-pepper noise. Median filter mengganti nilai piksel dengan nilai tengah dari tetangganya. Median filter dilakukan 2 kali untuk hasil yang lebih bersih namun saya memiliki asumsi kalau di aplikasikan berkali-kali mungkin dapat menghasilkan citra yang lebih baik tetapi terlalu berat untuk laptop saya.

---

### 🔹 2. Gaussian Filter

Saya menggunakan ini untuk mengurangi Gaussian noise, menghaluskan citra dan membantu smoothing tanpa terlalu merusak struktur. Saya juga memiliki asumsi jika hal ini dilakukan berkali-kali, maka hasil akan lebih baik tetapi proses terlalu lama.

---

### 🔹 3. Histogram Matching (Histogram Specification)

Saya menggunakan ini untuk memperbaiki kontras citra berdasarkan citra referensi. Dengan menggunakan CDF dari citra source dan citra target/referensi lalu mapping dilakukan dengan LUT. Hal ini dilakukan karena lebih stabil dibanding histogram equalization dan warna mendekati warna target/referensi.
Contoh apabila menggunakan histogram equalization biasanya : 
![Perbandingan warna citra input dan ketika dilakukan histogram equalization](image.png)

---

### 🔹 4. Gaussian Filter Lagi

Setelah histogram matching, saya melakukan smoothing ulang untuk mengurangi noise.

---

### 🔹 5. Sharpening (Kombinasi Unsharp + Laplacian)

Saya menggunakan ini untuk meningkatkan ketajaman citra.

---

## Urutan Pipeline

1. Median Filter
2. Median Filter 
3. Gaussian Filter
4. Histogram Matching
5. Gaussian Filter
6. Sharpen 

---

## Perbandingan Hasil

### Sebelum:
![gambar input](image-1.png)

1. Banyak noise
2. Low contrast
3. Detail tidak jelas

### Sesudah:
![gambar output](image-2.png)

1. Noise berkurang signifikan
2. Kontras mengikuti citra referensi
3. Detail lebih tajam
4. Warna lebih natural

#### Notes :
Hasilnya memang hanya sebatas mendekati citra referensi karena asumsi saya butuh filtering berkali-kali agar noise dapat berkurang lebih banyak. Namun hal itu cukup sulit dikarenakan codingan menjadi berat.

---

## 📊 Analisis Histogram

1. Histogram awal cenderung sempit ini menunjukkan low contrast
2. Histogram hasil lebih menyebar ini menunjukkan peningkatan kontras 
3. Distribusi mengikuti citra referensi (hasil histogram matching)

### Yang berhasil:
1. Penggunaan median filter (2x) cukup efektif dalam mengurangi salt-and-pepper noise tanpa merusak bentuk objek secara signifikan.
2. Gaussian filter membantu menghaluskan citra dan mengurangi noise halus sehingga hasil terlihat lebih bersih.
3. Histogram matching berhasil memperbaiki kontras dan membuat warna citra lebih mendekati citra referensi, sehingga tampilan menjadi lebih natural dibandingkan histogram equalization.
4. Kombinasi unsharp masking dan Laplacian mampu meningkatkan ketajaman citra, terutama pada bagian edge dan detail wajah.

### Yang bisa ditingkatkan:
1. Masih terdapat noise halus yang terlihat setelah proses sharpening, karena sharpening juga memperkuat noise yang tersisa.
2. Penggunaan filter yang berulang (median dan gaussian) memang dapat meningkatkan kualitas, namun membuat proses menjadi lebih berat dan lama terutama karena masih menggunakan looping pixel.
3. Hasil sharpening pada beberapa area membuat citra terlihat sedikit lebih kasar, terutama di bagian yang memiliki kontras tinggi.
4. Pada beberapa bagian, citra terlihat sedikit terlalu smooth akibat proses filtering yang berulang, sehingga beberapa detail kecil menjadi kurang terlihat.


## ▶️ Cara Menjalankan

1. Install dependency:

```bash
pip install numpy opencv-python matplotlib
```

2. Jalankan program:

```bash
python main.py
```

3. Output akan:

* Ditampilkan di window
* Disimpan sebagai:

```bash
hasil.png
```
---
