tasks = []


def tambah_tugas(daftar_tugas, judul):
    judul_bersih = judul.strip()
    if not judul_bersih:
        print("Judul tugas tidak boleh kosong.")
        return
    daftar_tugas.append({"judul": judul_bersih, "selesai": False})
    print(f"Tugas '{judul_bersih}' berhasil ditambahkan.")
