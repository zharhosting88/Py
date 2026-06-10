import os

print("<++++++ PROGRAM INPUT DATA SISWA (TXT) ++++++>")

file_txt = "data_siswa_via_python_by_zhar.txt"


if not os.path.exists(file_txt):
    with open(file_txt, "w") as file:
        file.write("NIK SISWA | NAMA | TTL | ALAMAT\n")


def data_sudah_terdaftar(siswa_baru):
    with open(file_txt, "r") as file:
        for row in file.readlines()[0:]:
            data = row.strip().split(" | ")

            if data[0] == siswa_baru:
                return True
    return False


while True:
    print("\n======== Input Data Siswa =========")

    nik = input("Masukan Nik siswa: ")

    if data_sudah_terdaftar(nik):
        print("Nik sudah terdaftar. Mohon masukan nik yang lain!")
        continue

    nama = input("Masukan Nama : ") 
    ttl = input("masukan tempat & tgl lahir :")
    alamat = input("Masukan Alamat : ")

    with open(file_txt, "a") as file:
        file.write(f"{nik} | {nama} | {ttl} | {alamat}\n")

    print("\n======== Data berhasil disimpan ke TXT ========")

    ulang = input("Tambah data lagi? (y/n) : ").lower()

    if ulang != "y":
        break

print("\n======== app data siswa by zhar ========")