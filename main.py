tasks = []


def tambah_tugas(daftar_tugas, judul):
    judul_bersih = judul.strip()
    if not judul_bersih:
        print("Judul tugas tidak boleh kosong.")
        return
    daftar_tugas.append({"judul": judul_bersih, "selesai": False})
    print(f"Tugas '{judul_bersih}' berhasil ditambahkan.")

def lihat_tugas(daftar_tugas):
    if not daftar_tugas:
        print("Belum ada tugas yang tersimpan.")
        return
    print("\n--- Daftar Tugas ---")
    for idx, item in enumerate(daftar_tugas, start=1):
        status = "Selesai" if item["selesai"] else "Belum selesai"
        print(f"{idx}. [{status}] {item['judul']}")


def tandai_selesai(daftar_tugas, nomor):
    if 1 <= nomor <= len(daftar_tugas):
        daftar_tugas[nomor - 1]["selesai"] = True
        print(f"Tugas nomor {nomor} ditandai selesai.")
    else:
        print("Nomor tugas tidak valid.")

def hapus_tugas(daftar_tugas, nomor):
    if 1 <= nomor <= len(daftar_tugas):
        dihapus = daftar_tugas.pop(nomor - 1)
        print(f"Tugas '{dihapus['judul']}' berhasil dihapus.")
    else:
        print("Nomor tugas tidak valid.")


def minta_angka(pesan):
    try:
        return int(input(pesan))
    except ValueError:
        print("Input harus berupa angka.")
        return -1
