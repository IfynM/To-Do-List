# Aplikasi Manajemen Tugas (To-Do List)

## Pendahuluan

Aplikasi Manajemen Tugas (**To-Do List**) adalah perangkat lunak berbasis *Command Line Interface* (CLI) yang dikembangkan menggunakan bahasa pemrograman Python. Aplikasi ini dirancang untuk membantu pengguna mencatat, melihat daftar aktivitas, memperbarui status penyelesaian tugas, serta menghapus tugas yang sudah tidak diperlukan secara terstruktur di dalam memori program selama sesi berjalan.

## Fitur Utama

* **Tambah Tugas Baru (`tambah_tugas`):** Memvalidasi input judul agar tidak kosong (menghapus spasi berlebih) dan menyimpannya ke dalam daftar tugas dengan status awal `Belum selesai`.
* **Lihat Daftar Tugas (`lihat_tugas`):** Menampilkan seluruh tugas yang tersimpan beserta nomor urut dan status pengerjaannya (`[Selesai]` atau `[Belum selesai]`).
* **Tandai Tugas Selesai (`tandai_selesai`):** Mengubah status tugas tertentu menjadi selesai berdasarkan nomor urut yang dipilih pengguna, dilengkapi validasi nomor tugas.
* **Hapus Tugas (`hapus_tugas`):** Menghapus tugas tertentu dari daftar berdasarkan nomor urut yang valid dan menampilkan konfirmasi tugas yang dihapus.
* **Validasi Input Angka (`minta_angka`):** Menangani kesalahan input pengguna (*error handling* dengan `try-except ValueError`) agar program tidak berhenti mendadak saat pengguna memasukkan karakter non-angka.

## Panduan Instalasi

Pastikan **Python 3.x** dan **Git** sudah terpasang di perangkat Anda. Ikuti langkah-langkah berikut untuk menyiapkan proyek ini secara lokal:

1. **Clone repositori ini ke komputer lokal:**
   ```bash
   git clone https://github.com/IfynM/To-Do-List.git
   ```

2. **Masuk ke direktori proyek:**
   ```bash
   cd To-Do-List
   ```

3. *(Catatan)* Proyek ini hanya menggunakan pustaka standar bawaan Python (*built-in*), sehingga tidak memerlukan instalasi pustaka eksternal tambahan.

## Panduan Menjalankan

Untuk menjalankan program utama, buka terminal atau Command Prompt pada direktori proyek `To-Do-List`, lalu jalankan perintah berikut (sesuaikan nama file `.py` utama pada repositori, misalnya `main.py` atau `app.py`):

```bash
python main.py
```

Setelah program dijalankan, ikuti instruksi yang muncul di layar terminal untuk memilih menu dan memasukkan judul atau nomor tugas yang ingin dikelola.

## Dokumentasi Teknis

### Flowchart Sistem

Berikut adalah diagram alur kerja dari sistem dan fungsi-fungsi utama dalam aplikasi To-Do List:

```mermaid
flowchart TD
    A([Mulai]) --> B["Inisialisasi list kosong: tasks = []"]
    B --> C[Tampilkan Menu Utama & Minta Input]
    C --> D{Pilihan Aksi Pengguna}

    D -->|Tambah Tugas| E["Input judul tugas"]
    E --> F{"Judul kosong setelah strip()?"}
    F -->|Ya| G["Tampilkan: Judul tugas tidak boleh kosong"]
    F -->|Tidak| H["Tambahkan {judul, selesai: False} ke tasks"]
    G --> C
    H --> C

    D -->|Lihat Tugas| I{"Apakah tasks kosong?"}
    I -->|Ya| J["Tampilkan: Belum ada tugas yang tersimpan"]
    I -->|Tidak| K["Iterasi & cetak nomor, status, dan judul tugas"]
    J --> C
    K --> C

    D -->|Tandai Selesai| L["minta_angka(): Input nomor tugas"]
    L --> M{"1 <= nomor <= jumlah tugas?"}
    M -->|Ya| N["Ubah status selesai = True"]
    M -->|Tidak| O["Tampilkan: Nomor tugas tidak valid"]
    N --> C
    O --> C

    D -->|Hapus Tugas| P["minta_angka(): Input nomor tugas"]
    P --> Q{"1 <= nomor <= jumlah tugas?"}
    Q -->|Ya| R["Hapus tugas dengan pop() & tampilkan konfirmasi"]
    Q -->|Tidak| S["Tampilkan: Nomor tugas tidak valid"]
    R --> C
    S --> C

    D -->|Keluar| T([Selesai])
```

### Penjelasan Alur Sistem

1. **Inisialisasi Data (`tasks = []`):** Saat program dimulai, sistem menyiapkan struktur data berupa `list` kosong bernama `tasks` untuk menampung kumpulan `dictionary` tugas (`{"judul": str, "selesai": bool}`).
2. **Pemilihan Menu & Validasi Input:** Sistem menampilkan pilihan operasi kepada pengguna. Untuk pemilihan menu maupun nomor tugas, fungsi `minta_angka()` memastikan input dapat dikonversi ke bilangan bulat (`int`); jika tidak, program menangkap `ValueError` dan mengembalikan nilai `-1` agar program tetap berjalan aman.
3. **Eksekusi Operasi Modular:**
   * **Penambahan (`tambah_tugas`):** Input judul dibersihkan menggunakan `.strip()`. Jika string kosong, penambahan dibatalkan. Jika valid, data dimasukkan ke akhir `list` menggunakan `.append()`.
   * **Penampilan (`lihat_tugas`):** Mengecek ketersediaan data terlebih dahulu. Jika ada, fungsi melakukan perulangan menggunakan `enumerate(..., start=1)` untuk menampilkan indeks mulai dari 1 beserta label statusnya.
   * **Pembaruan Status (`tandai_selesai`):** Memvalidasi rentang indeks (`1 <= nomor <= len(daftar_tugas)`), lalu mengubah nilai kunci `"selesai"` menjadi `True`.
   * **Penghapusan (`hapus_tugas`):** Memvalidasi rentang indeks yang sama, lalu menghapus elemen pada posisi `nomor - 1` menggunakan metode `.pop()`.
4. **Terminasi:** Siklus interaksi terus berjalan hingga pengguna memilih opsi keluar untuk mengakhiri eksekusi program.

* ## Daftar Kontributor

| No | Nama Lengkap | NIM | Peran | Akun GitHub |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Imanuel Alfa Omega Toar | 260211060088 | Project Maintainer | [@IfynM](https://github.com/IfynM) |
| 2 | Rivaldo Silaban | 260211060100 | Anggota Kelompok | [@rivaldosilaban026](https://github.com/rivaldosilaban026) |
| 3 | Brayen Joel Noventius Palandeng | 260211060103 | Anggota Kelompok | [@brayenpalandeng026-boop](https://github.com/brayenpalandeng026-boop) |
