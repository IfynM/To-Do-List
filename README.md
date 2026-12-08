# Aplikasi Manajemen Tugas (To-Do List)

## Pendahuluan

Aplikasi Manajemen Tugas (**To-Do List**) adalah perangkat lunak berbasis *Command Line Interface* (CLI) yang dikembangkan menggunakan bahasa pemrograman Python. Aplikasi ini dirancang untuk membantu pengguna mencatat, melihat daftar aktivitas, memperbarui status penyelesaian tugas, serta menghapus tugas yang sudah tidak diperlukan secara terstruktur di dalam memori program selama sesi berjalan.

## Fitur Utama

* **Tambah Tugas Baru (`tambah_tugas`):** Memvalidasi input judul agar tidak kosong (menghapus spasi berlebih) dan menyimpannya ke dalam daftar tugas dengan status awal `Belum selesai`.
* **Lihat Daftar Tugas (`lihat_tugas`):** Menampilkan seluruh tugas yang tersimpan beserta nomor urut dan status pengerjaannya (`[Selesai]` atau `[Belum selesai]`).
* **Tandai Tugas Selesai (`tandai_selesai`):** Mengubah status tugas tertentu menjadi selesai berdasarkan nomor urut yang dipilih pengguna, dilengkapi validasi nomor tugas.
* **Hapus Tugas (`hapus_tugas`):** Menghapus tugas tertentu dari daftar berdasarkan nomor urut yang valid dan menampilkan konfirmasi tugas yang dihapus.
* **Validasi Input Angka (`minta_angka`):** Menangani kesalahan input pengguna (*error handling* dengan `try-except ValueError`) agar program tidak berhenti mendadak saat pengguna memasukkan karakter non-angka.

* ## Daftar Kontributor

| No | Nama Lengkap | NIM | Peran | Akun GitHub |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Imanuel Alfa Omega Toar | 260211060088 | Project Maintainer | [@IfynM](https://github.com/IfynM) |
| 2 | Rivaldo Silaban | 260211060100 | Anggota Kelompok | [@rivaldosilaban026](https://github.com/rivaldosilaban026) |
| 3 | Brayen Joel Noventius Palandeng | 260211060103 | Anggota Kelompok | [@brayenpalandeng026-boop](https://github.com/brayenpalandeng026-boop) |
