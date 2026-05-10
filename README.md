# 🖥️ Post Manager — PySide6 REST API CRUD

## 📌 Deskripsi Project

Post Manager merupakan aplikasi desktop berbasis Python menggunakan framework PySide6 yang dibuat untuk mengelola data post melalui REST API. Aplikasi ini mendukung operasi CRUD (Create, Read, Update, Delete) secara lengkap dengan memanfaatkan API dari:

```text id="0n40ko"
https://api.pahrul.my.id/api/posts
```

Pada aplikasi ini, pengguna dapat menampilkan seluruh daftar post dalam bentuk tabel, melihat detail post, menambahkan post baru, mengedit data post, serta menghapus post yang dipilih. Detail post yang ditampilkan meliputi title, body, author, slug, status, dan comments. Aplikasi juga menerapkan fitur auto slug berdasarkan title agar proses input data menjadi lebih mudah dan cepat.

Untuk menjaga aplikasi tetap responsif saat melakukan request API, seluruh proses komunikasi data dijalankan menggunakan QThread sehingga UI tidak mengalami freeze. Selain itu, aplikasi juga memiliki state handling dan error handling seperti loading indicator, timeout handling, connection error, serta validasi slug duplicate dari server.

Project ini disusun menggunakan struktur folder modular agar kode lebih rapi, mudah dipelajari, dan mudah dikembangkan kembali. Teknologi yang digunakan pada project ini meliputi Python, PySide6, Requests, REST API, dan QThread.

---

# Screenshot Program

## Tampilan Utama

![Screenshot](assets/screenshot1.png)

![Screenshot](assets/screenshot2.png)

![Screenshot](assets/screenshot3.png)

![Screenshot](assets/screenshot4.png)

![Screenshot](assets/screenshot5.png)

---

# Identitas

Nama : Syazwani
NIM : F1D02310140
Kelas : D
