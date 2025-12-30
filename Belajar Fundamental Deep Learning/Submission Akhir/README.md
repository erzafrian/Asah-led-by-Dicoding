# Proyek Klasifikasi Gambar: **Prediction Plastic - Paper - Garbage Bag Images**

Proyek ini berfokus pada pembangunan model klasifikasi gambar untuk membedakan tiga jenis objek:

- **Garbage Bag**
- **Paper Bag**
- **Plastic Bag**

Dengan memanfaatkan pendekatan *transfer learning* menggunakan arsitektur **MobileNetV1**, model ini mampu mengelompokkan gambar dengan tingkat akurasi yang tinggi dan proses inferensi yang efisien.

---

## Tujuan Proyek

Proyek ini dikembangkan untuk mendukung proses otomatisasi identifikasi jenis kantong berbasis visual. Pendekatan ini dapat diterapkan dalam berbagai konteks, seperti:

- Sistem pemilahan sampah otomatis berbasis kamera.
- Aplikasi edukasi terkait pengelolaan sampah.
- Integrasi dalam perangkat IoT untuk *smart waste sorting*.
- Mendukung penelitian mengenai klasifikasi objek berbasis citra dalam domain lingkungan dan keberlanjutan.

Dengan kemampuan mendeteksi tiga kategori utama, model ini memberikan pondasi yang relevan untuk pengembangan sistem klasifikasi material yang lebih luas.

---

## Model & Teknologi yang Digunakan

- **Transfer Learning:** MobileNetV1
- **Akurasi Training:** 99%
- **Akurasi Testing:** 96%
- **Bahasa Pemrograman:** Python
- **Framework:** TensorFlow / Keras

MobileNetV1 dipilih karena sifatnya yang ringan, cepat, dan sangat sesuai untuk proyek klasifikasi gambar pada perangkat komputasi terbatas, tanpa mengorbankan performa.

---

## Sumber Dataset

Dataset yang digunakan berasal dari Kaggle:

> Plastic, Paper & Garbage Bag Synthetic Images Dataset

Link dataset: [https://www.kaggle.com/datasets/vencerlanz09/plastic-paper-garbage-bag-synthetic-images](https://www.kaggle.com/datasets/vencerlanz09/plastic-paper-garbage-bag-synthetic-images)

Dataset ini menyediakan 15.000 gambar sintetik dengan variasi pose, warna, dan latar belakang, sehingga sangat mendukung proses pelatihan model yang lebih robust.

---

