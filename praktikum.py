# ==========================================
# CHALLENGE PRAKTIKUM 7
# Mengganti Bubble Sort dengan Insertion Sort
# ==========================================

# Input Data
def input_data():
    data = []

    jumlah = 5

    for i in range(jumlah):
        print("\nData Mahasiswa", i + 1)
        nama = input("Nama          : ")
        tugas = float(input("Nilai Tugas   : "))
        uts = float(input("Nilai UTS     : "))
        uas = float(input("Nilai UAS     : "))

        data.append({
            "nama": nama,
            "tugas": tugas,
            "uts": uts,
            "uas": uas,
            "akhir": 0
        })

    return data


# Menghitung Nilai Akhir
def hitung_nilai(data):
    for mhs in data:
        mhs["akhir"] = round(
            (0.3 * mhs["tugas"]) +
            (0.3 * mhs["uts"]) +
            (0.4 * mhs["uas"]), 2
        )
    return data


# Insertion Sort
def insertion_sort(data):
    perbandingan = 0

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0:
            perbandingan += 1

            if data[j]["akhir"] < key["akhir"]:
                data[j + 1] = data[j]
                j -= 1
            else:
                break

        data[j + 1] = key

    return data, perbandingan


# Linear Search
def linear_search(data, target):
    for i in range(len(data)):
        if data[i]["akhir"] == target:
            return i
    return -1


# Menampilkan Data
def tampilkan_data(data):
    print("\n==============================================")
    print("DATA NILAI MAHASISWA")
    print("==============================================")
    print("{:<4} {:<15} {:>10}".format("No", "Nama", "Nilai"))

    for i, mhs in enumerate(data, start=1):
        print("{:<4} {:<15} {:>10.2f}".format(
            i,
            mhs["nama"],
            mhs["akhir"]
        ))


# ==========================
# Program Utama
# ==========================

data = input_data()

data = hitung_nilai(data)

data, jumlah_perbandingan = insertion_sort(data)

tampilkan_data(data)

print("\nJumlah Perbandingan Insertion Sort =", jumlah_perbandingan)

target = float(input("\nMasukkan nilai yang dicari: "))

posisi = linear_search(data, target)

if posisi != -1:
    print("Data ditemukan.")
    print("Nama Mahasiswa :", data[posisi]["nama"])
    print("Peringkat      :", posisi + 1)
else:
    print("Data tidak ditemukan.")