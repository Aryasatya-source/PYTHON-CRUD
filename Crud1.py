hari_list = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]

# Data utama: LIST 2 dimensi
data = [[], [], [], [], []]


# ============================
#         SELECTION SORT
# ============================
def selection_sort_by_sesi(list_jadwal):
    jumlah_item = len(list_jadwal)
    for i in range(jumlah_item - 1):
        min_idx = i
        for j in range(i + 1, jumlah_item):
            if list_jadwal[j][1] < list_jadwal[min_idx][1]:
                min_idx = j

        # Tukar posisi
        list_jadwal[i], list_jadwal[min_idx] = list_jadwal[min_idx], list_jadwal[i]


# ============================
#         CREATE
# ============================
def create(data):
    print("\n=== TAMBAH JADWAL ===")

    # tampilkan hari
    for i, hari in enumerate (hari_list, start=1):
        print(f"{i}. {hari}")

    # pilih hari
    while True:
        try:
            pilih = int(input("Pilih hari (1-5): "))
            if 1 <= pilih <= 5:
                index_hari = pilih - 1
                break
            print("Pilih 1-5.")
        except ValueError:
            print("Masukkan angka!")

    # Cek apakah hari sudah penuh (hanya 4 SESI)
    if len(data[index_hari]) >= 4:
        print(f"\nHari {hari_list[index_hari]} sudah penuh (sesi 1-4 sudah terisi).")
        print("Tidak bisa menambahkan jadwal lagi di hari ini.")
        return data

    # input matkul
    matkul = input("Masukkan Mata Kuliah: ")

    # input sesi dan cek duplikat
    while True:
        try:
            sesi = int(input("Masukkan Sesi (1-4): "))
            if 1 <= sesi <= 4:

                # CEK apakah sesi sudah dipakai di hari tersebut
                sesi_sudah_ada = False
                for item in data[index_hari]:
                    if item[1] == sesi:
                        sesi_sudah_ada = True
                        break

                if sesi_sudah_ada:
                    print("Sesi tersebut sudah dipakai pada hari ini. Pilih sesi lain!")
                    continue

                break  # sesi valid & tidak duplikat

            print("Sesi harus 1 sampai 4.")
        except ValueError:
            print("Input harus angka!")
    # Input nama Dosen
    dosen = input("Masukkan Nama Dosen: ")

    # Input Lokasi
    lokasi = input("Masukkan Lokasi: ")

    # LIST item
    item = [matkul, sesi, dosen, lokasi]
    data[index_hari].append(item)

    print("Jadwal berhasil ditambahkan.")
    return data



# ============================
#         READ
# ============================
def read(data):
    print("\n=== LIHAT JADWAL ===")
    print("1. Lihat Semua")
    print("2. Cari")

    while True:
        try:
            pilihan = int(input("Pilih (1-2): "))
            if pilihan in (1, 2):
                break
            print("Pilih 1 atau 2.")
        except ValueError:
            print("Masukkan angka!")

    # ============= TAMPILKAN SEMUA =============
    if pilihan == 1:
        print("\n=== SEMUA DATA ===")
        for i, hari in enumerate(hari_list):
            print(f"\n{hari}:")
            if len(data[i]) == 0:
                print("  (Tidak ada jadwal)")
                continue

            # Selection sort berdasarkan sesi
            selection_sort_by_sesi(data[i])

            for no, item in enumerate(data[i], start=1):
                print(f"{no}. Mata Kuliah : {item[0]}")
                print(f"   Sesi        : {item[1]}")
                print(f"   Dosen       : {item[2]}")
                print(f"   Lokasi      : {item[3]}\n")

    # ============= SEARCH =============
    else:
        keyword = input("Masukkan keyword pencarian: ").lower()
        found = False

        print("\n=== HASIL PENCARIAN ===")

        for i, hari in enumerate(hari_list):
            for item in data[i]:
                matkul = item[0].lower()
                sesi   = str(item[1])
                dosen  = item[2].lower()
                lokasi = item[3].lower()

                if (keyword in matkul or
                    keyword in dosen or
                    keyword in lokasi or
                    keyword in sesi):

                    print(f"\n{hari}:")
                    print(f"  Mata Kuliah : {item[0]}")
                    print(f"  Sesi        : {item[1]}")
                    print(f"  Dosen       : {item[2]}")
                    print(f"  Lokasi      : {item[3]}")
                    found = True

        if not found:
            print("Tidak ada hasil.")

    return data


# ============================
#         UPDATE
# ============================
def update(data):
    print("\n=== EDIT JADWAL ===")

    # tampilkan hari
    for i, hari in enumerate(hari_list, start=1):
        print(f"{i}. {hari}")

    # pilih hari
    while True:
        try:
            pilih = int(input("Pilih hari (1-5): "))
            if 1 <= pilih <= 5:
                index_hari = pilih - 1
                break
            print("Pilih 1-5.")
        except ValueError:
            print("Masukkan angka!")

    # cek kosong
    if len(data[index_hari]) == 0:
        print("Tidak ada jadwal untuk diedit.")
        return data

    # Sorting berdasarkan sesi
    selection_sort_by_sesi(data[index_hari])


    # tampilkan daftar jadwal
    print(f"\nJadwal di hari {hari_list[index_hari]}:")
    for i, item in enumerate(data[index_hari], start=1):
        print(f"{i}. {item[0]} (Sesi {item[1]})")

    # pilih index jadwal yang akan diedit
    while True:
        try:
            idx = int(input("Pilih nomor jadwal: "))
            if 1 <= idx <= len(data[index_hari]):
                idx -= 1
                break
            print("Nomor tidak valid.")
        except ValueError:
            print("Masukkan angka!")

    item = data[index_hari][idx]
    print("\nTekan ENTER jika tidak ingin mengganti:")

    # --- MATKUL ---
    baru_matkul = input(f"Matkul ({item[0]}): ")
    if baru_matkul:
        item[0] = baru_matkul

    # --- SESI (VALIDASI HARUS KETAT!) ---
    while True:
        baru_sesi = input(f"Sesi ({item[1]}): ")

        if baru_sesi == "":
            break  # tidak diganti

        try:
            baru_sesi = int(baru_sesi)
        except:
            print("Masukkan angka!")
            continue

        if not (1 <= baru_sesi <= 4):
            print("Sesi harus 1-4.")
            continue

        # cek duplikat (tidak boleh sama dengan jadwal lain)
        duplikat = False
        for jadwal_lain in data[index_hari]:
            if jadwal_lain is not item and jadwal_lain[1] == baru_sesi:
                duplikat = True
                break

        if duplikat:
            print("Sesi tersebut sudah dipakai. Pilih sesi lain.")
            continue

        # jika semua valid → update sesi
        item[1] = baru_sesi
        break

    # --- DOSEN ---
    baru_dosen = input(f"Dosen ({item[2]}): ")
    if baru_dosen:
        item[2] = baru_dosen

    # --- LOKASI ---
    baru_lokasi = input(f"Lokasi ({item[3]}): ")
    if baru_lokasi:
        item[3] = baru_lokasi

    print("Data berhasil diedit.")
    return data

# ============================
#         DELETE
# ============================
def delete(data):
    print("\n=== HAPUS JADWAL ===")

    # Tampilkan Hari
    for i, hari in enumerate (hari_list,start=1):
        print(f"{i}. {hari}")

    # Pilih Hari
    while True:
        try:
            pilih = int(input("Pilih hari (1-5): "))
            if 1 <= pilih <= 5:
                index_hari = pilih - 1
                break
            print("Pilih 1-5.")
        except ValueError:
            print("Masukkan angka!")
    
    # Jika Kosong
    if len(data[index_hari]) == 0:
        print("Tidak ada jadwal untuk dihapus.")
        return data

    # Sorting Berdasarkan sesi
    selection_sort_by_sesi(data[index_hari])

    # Menampilkan Matkul dan sesi
    print(f"\nJadwal di hari {hari_list[index_hari]}:")
    for i, item in enumerate(data[index_hari], start=1):
        print(f"{i}. {item[0]} (Sesi {item[1]})")

    # pilih yang akan di hapus
    while True:
        try:
            idx = int(input("Pilih nomor jadwal: "))
            if 1 <= idx <= len(data[index_hari]):
                idx -= 1
                break
            print("Nomor tidak valid.")
        except ValueError:
            print("Masukkan angka!")

    # Data Berhasil di hapus
    del data[index_hari][idx]
    print("Jadwal berhasil dihapus.")

    return data


# ============================
#        PROGRAM UTAMA
# ============================

pilihan = 0

while pilihan != 5:
    print("\n====================================")
    print("===    APLIKASI JADWAL KULIAH    ===")
    print("======== by M. Arya Satya ==========")
    print("====================================")
    print("1. Tambah Jadwal")
    print("2. Lihat Jadwal")
    print("3. Edit Jadwal")
    print("4. Hapus Jadwal")
    print("5. Keluar")

    try:
        pilihan = int(input("Pilih menu (1-5): "))
    except ValueError:
        pilihan = 0

    if pilihan == 1:
        create(data)
    elif pilihan == 2:
        read(data)
        input("Tekan ENTER untuk kembali...")
    elif pilihan == 3:
        update(data)
    elif pilihan == 4:
        delete(data)

print("Program selesai. Terima kasih!")
